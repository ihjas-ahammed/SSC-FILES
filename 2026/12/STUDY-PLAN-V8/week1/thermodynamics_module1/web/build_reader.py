"""Build reader/index.html: Thermodynamics Module 1 as an interactive web reader.

Served at /physics/thermodynamics/module-1/ on flow-research-26 (2026/12/deploy-december.sh).
The web edition of ../thermodynamics_module1.pdf, made by the web-edition rules of the create-day files
(../../../task_createday.md, which points to the GATE file's "The web edition" section). Same text:

  ../readings.md          the 16 readings (FYUG dialect: @ cue, @ example, @ wide, @ point, @ just, @ check)
  ../index.md             the 127 past-paper questions in 54 groups, read through ../build_textbooks.py
  ../stems.py             exam data shown in expression boxes
  quiz.md                 web only: the options of every check (MCQ), and for every practice problem the
                          self-evaluation MCQs and a model answer
  assets/fig/             the book's figures with their typeset labels (make_figures.py)

The page engine is the GATE Week 2 review renderer (STUDY-PLAN-GATE-V1/dec/stage1/week2-review/
build_review_html.py) with the GATE Week 3 Day 4 reader script (reader_day.js, copied here and changed). The
shared renderer is only patched from here, so /review/gate/ and the GATE days do not change.

Web rules for this book (user, 2026-12-20): check questions are MCQs, graded per topic by an Evaluate
button. Practice problems are asked as they are, with an answer box; after the student taps Evaluate at the
end of Practice, self-evaluation MCQs for each problem appear, and after they are checked the model answers open.
Past-paper questions are printed in full with a month-and-year label and no answer (answers stay in the index).

Run: python build_reader.py      (writes reader/index.html, manifest, service worker and icons)
"""
import html
import re
import subprocess
import sys
from pathlib import Path

DAY = Path(__file__).resolve().parent            # web/
BOOKDIR = DAY.parent                             # thermodynamics_module1/
REVIEW = DAY.parents[3] / "STUDY-PLAN-GATE-V1" / "dec" / "stage1" / "week2-review"
OUTDIR = DAY / "reader"
sys.path.insert(0, str(REVIEW))
sys.path.insert(0, str(BOOKDIR))

import build_review as BR          # noqa: E402
import build_review_html as BRH    # noqa: E402
import build_textbooks as BT       # noqa: E402
from bs4 import Comment, NavigableString  # noqa: E402
from plots import SCHEMATICS       # noqa: E402
from stems import STEMS            # noqa: E402

PART = "thermo"
BRAND = "Thermodynamics · Module 1"
STORE_KEY = "fyug_thermo_m1_v2"
CLOUD_PATH = "fyug_thermo_module1_v2"   # v1 holds a test run's answers: never reuse it
SCOPE = "/physics/thermodynamics/module-1/"
SW_VERSION = "phys-thermo-m1-v2"
MATH = r"(\\\(.*?\\\)|\\\[.*?\\\]|\$[^$]+\$)"


# ------------------------------------------------------------------ quiz.md
def read_quiz():
    """{reading: {"C": {k: (key, [opts])}, "P": {k: {"q": [(key, stem, [opts])], "model": str}}}}"""
    quiz, cur, prob = {}, None, None
    for ln in (DAY / "quiz.md").read_text().split("\n"):
        m = re.match(r"## (\d+)\s*$", ln)
        if m:
            cur = quiz.setdefault(int(m[1]), {"C": {}, "P": {}})
            prob = None
            continue
        if cur is None or not ln.strip():
            continue
        m = re.match(r"C(\d+) ([a-d]) \| (.*)$", ln)
        if m:
            opts = [o.strip() for o in m[3].split(" | ")]
            if not 2 <= len(opts) <= 4 or "abcd".index(m[2]) >= len(opts):
                sys.exit("quiz.md: bad check line %r" % ln)
            cur["C"][int(m[1])] = (m[2], opts)
            continue
        m = re.match(r"P(\d+)\s*$", ln)
        if m:
            prob = cur["P"].setdefault(int(m[1]), {"q": [], "model": ""})
            continue
        m = re.match(r"\? ([a-d]) \| (.*)$", ln)
        if m and prob is not None:
            parts = [o.strip() for o in m[2].split(" | ")]
            stem, opts = parts[0], parts[1:]
            if not 2 <= len(opts) <= 4 or "abcd".index(m[1]) >= len(opts):
                sys.exit("quiz.md: bad self-check line %r" % ln)
            prob["q"].append((m[1], stem, opts))
            continue
        if ln.startswith("= ") and prob is not None:
            prob["model"] = ln[2:].strip()
            continue
        sys.exit("quiz.md: cannot read %r" % ln)
    return quiz


# ------------------------------------------------------------------ past-paper questions
PYQ = {}      # id -> (kind, payload, dates)


def wording(q):
    return re.sub(r"[^a-z0-9]", "", " ".join(f.get_text(" ") for f in q.fragments).lower())


def pyq_entries(questions, groups):
    """Every question of a reading, identical wording printed once with each date (as in the PDF)."""
    entries = {}
    for g in groups:
        for q in questions[g]:
            entries.setdefault(wording(q), []).append(q)
    ids = []
    for same in entries.values():
        q = same[0]
        pid = "q%s-%s" % (q.paper.replace(" ", "").replace("-", ""), q.number)
        key = (q.paper, q.number)
        PYQ[pid] = (("stem", STEMS[key]) if key in STEMS else ("html", q.fragments), [x.date for x in same])
        ids.append(pid)
    return ids


def tex_text(s, m):
    """LaTeX text from stems.py -> HTML (math through the page's MathJax pass)."""
    keep = []

    def stash(v):
        keep.append(v)
        return "\x02%d\x02" % (len(keep) - 1)
    s = re.sub(r"\\\((.*?)\\\)", lambda mm: stash(m(mm[1])), s)
    s = s.replace(r"\ensuremath{{}^\circ}", "°").replace(r"\ensuremath{-}", "−").replace(r"\ensuremath{\times}", "×")
    s = re.sub(r"\\ensuremath\{(.*?)\}", lambda mm: stash(m(mm[1])), s)
    s = html.escape(s, quote=False)
    s = re.sub(r"\\textsuperscript\{(.*?)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"\\textsubscript\{(.*?)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"\\textit\{(.*?)\}", r"<i>\1</i>", s)
    s = s.replace(r"\,", "\u2009").replace(r"\%", "%").replace("--", "–")
    if "\\" in s:
        sys.exit("stems.py: unconverted TeX in %r" % s)
    return re.sub(r"\x02(\d+)\x02", lambda mm: keep[int(mm[1])], s)


def exam_text(s, m):
    out = []
    for part in re.split(MATH, s, flags=re.S):
        if part.startswith(r"\(") and part.endswith(r"\)"):
            out.append(m(part[2:-2]))
        elif part.startswith(r"\[") and part.endswith(r"\]"):
            out.append('<span class="xdm">%s</span>' % m(part[2:-2], True))
        elif len(part) > 1 and part.startswith("$") and part.endswith("$"):
            out.append(m(part[1:-1]))
        else:
            out.append(html.escape(re.sub(r"\s+", " ", part), quote=False))
    return "".join(out)


def exam_html(node, m):
    if isinstance(node, Comment):
        return ""
    if isinstance(node, NavigableString):
        return exam_text(str(node), m)
    if node.name in ("svg", "img"):
        sys.exit("a thermodynamics paper question has a picture: redraw it before building")
    if node.name == "br":
        return "<br>"
    cls = set(node.get("class", []))
    if "nuc" in cls:
        a, z = (p.get_text(strip=True) for p in node.find_all("span", recursive=False))
        return m("{}^{%s}_{%s}" % (a, z))
    if "blank" in cls:
        return '<span class="blank"></span>'
    body = "".join(exam_html(c, m) for c in node.children)
    if node.name in ("sub", "sup"):
        return "<%s>%s</%s>" % (node.name, body.strip(), node.name)
    if node.name in ("b", "strong"):
        return "<b>%s</b>" % body.strip()
    if node.name in ("i", "em"):
        return "<i>%s</i>" % body.strip()
    if "opts-grid" in cls:
        return '<div class="xopts">%s</div>' % body
    if "sub-item" in cls:
        return '<div class="xsub">%s</div>' % body
    if node.name in ("div", "p", "li", "tr", "td", "th") and body.strip():
        return "<div>%s</div>" % body.strip()
    return body


# ------------------------------------------------------------------ one reading -> review dialect
NOTE = re.compile(
    r"^(?:@ just\n(?P<just>.*?)\n@ end"
    r"|@ (?P<kind>cue|example|wide|point) (?P<name>[\w-]+) \| (?P<prose>[^\n]+)(?P<checks>(?:\n@ check \| [^\n]+)*))$",
    re.M | re.S)


ZOOM = {}     # assets path -> served zoom file


def zoom_file(path):
    """Write reader/z/<name>.webp (up to 1400 px wide) once; return its served path."""
    if path in ZOOM:
        return ZOOM[path]
    src = DAY / path
    dst = OUTDIR / "z" / (src.stem + ".webp")
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
        if src.suffix == ".pdf":
            png = dst.with_suffix(".png")
            subprocess.run(["pdftoppm", "-r", "260", "-png", "-singlefile", str(src), str(png)[:-4]], check=True)
            subprocess.run(["magick", str(png), "-resize", "1400x>", "-quality", "82", str(dst)], check=True)
            png.unlink()
        else:
            subprocess.run(["magick", str(src), "-resize", "1400x>", "-quality", "74", str(dst)], check=True)
    ZOOM[path] = "z/" + dst.name
    return ZOOM[path]


def fig_path(name):
    ext = ".pdf" if name in SCHEMATICS else ".png"
    p = "assets/fig/%s%s" % (name, ext)
    if not (DAY / p).exists():
        sys.exit("missing figure %s (run make_figures.py)" % p)
    return p


def split_display(prose):
    """A $$..$$ inside a one-line paragraph goes on its own line, so it renders as a display."""
    return re.sub(r"\s*\$\$(.+?)\$\$\s*", lambda mm: "\n\n$$%s$$\n\n" % mm[1], prose).strip().split("\n")


def alt_text(prose, fallback):
    terms = [re.sub(r"\$|\\", "", t) for t in re.findall(r"\*\*([^*]+)\*\*", prose)]
    return ("Picture: " + ", ".join(terms)) if terms else fallback


def web_math(lines):
    """\\why{..} -> \\text{..}; a Just look with a reasons column gets a stacked phone version."""
    out = []
    for line in lines:
        line = re.sub(r"\\why\{", r"\\text{", line)
        st = line.strip()
        if st.startswith("$$\\begin{aligned}") and st.endswith("\\end{aligned}$$") and "&&" in st:
            out += ["", ":::wdm", st, ":::", ":::ndm", stacked(st), ":::", ""]
        else:
            out.append(line)
    return out


def stacked(tex):
    m = re.fullmatch(r"\$\$\\begin\{aligned\}(.*)\\end\{aligned\}\$\$", tex.strip())
    rows = []
    for row in re.split(r"\\\\", m[1]):
        step, _, why = row.partition("&&")
        rows.append(step.strip())
        if why.strip():
            rows.append(r"&\qquad\class{rsn}{\scriptstyle %s}" % why.strip())
    return "$$\\begin{aligned}%s\\end{aligned}$$" % r"\\ ".join(rows)


def strip_inline_options(stem):
    stem = re.sub(r"\s*\((?:yes or no|true or false)\)\s*$", "", stem)
    return re.split(r":?\s+\(a\)\s", stem)[0].rstrip(":") if re.search(r"\(a\)\s.*\(b\)\s", stem) else stem


def check_block(n, stem, answer, quiz_c, where):
    if n not in quiz_c:
        sys.exit("%s: check %d has no options in quiz.md" % (where, n))
    key, opts = quiz_c[n]
    out = [":::check Check %d" % n, strip_inline_options(stem), ""]
    out += ["(%s) %s" % ("abcd"[i], o) for i, o in enumerate(opts)]
    out += [":::", "", ":::ans Check", "**(%s)** %s" % (key, answer), ":::", ""]
    return out


def reading_body(notes, answers, quiz_c, where):
    """The Reading part: #### headings become topics; @ blocks become boxes; checks become MCQs."""
    out, pos, n = [], 0, 0

    def plain(text):
        res = []
        for line in text.split("\n"):
            if line.startswith("#### "):
                res.append("### " + line[5:].strip())
            elif line.startswith("**See it.**"):
                res += ["", ":::see", line[len("**See it.**"):].strip(), ":::", ""]
            else:
                res.append(line)
        return res

    for mm in NOTE.finditer(notes):
        out += plain(notes[pos:mm.start()])
        pos = mm.end()
        if mm["just"] is not None:
            out += ["", ":::look"] + web_math(mm["just"].split("\n")) + [":::", ""]
            continue
        kind, name, prose = mm["kind"], mm["name"], mm["prose"]
        checks = re.findall(r"^@ check \| (.+)$", mm["checks"] or "", re.M)
        if kind == "point":
            out += ["", ":::point %s" % name] + split_display(prose) + [":::", ""]
        elif kind == "wide":
            out += ["", ":::wide %s|%s" % (fig_path(name), alt_text(prose, "Figure"))] + split_display(prose) + [":::", ""]
        elif kind == "cue":
            out += ["", ":::cue %s|%s" % (fig_path(name), alt_text(prose, "Definition picture"))] + split_display(prose) + [":::", ""]
        else:
            out += ["", ":::example Example · check yourself", "![%s](%s){side}" % (alt_text(prose, "Set-up picture"), fig_path(name))] + split_display(prose) + [":::", ""]
        for stem in checks:
            n += 1
            if n not in answers:
                sys.exit("%s: check %d has no answer" % (where, n))
            out += check_block(n, stem, answers[n], quiz_c, where)
    out += plain(notes[pos:])
    if n != len(answers):
        sys.exit("%s: %d checks but %d answers" % (where, n, len(answers)))
    return web_math(out), n


def practice_part(text, quiz_p, where):
    out, k = [], 0
    for mm in re.finditer(r"^@ point (\w+) \| (.+)$", text, re.M):
        out += [":::point %s" % mm[1]] + split_display(mm[2]) + [":::", ""]
    for mm in re.finditer(r"^(\d+)\. (.+)$", text, re.M):
        k += 1
        if int(mm[1]) != k:
            sys.exit("%s: practice numbering" % where)
        if k not in quiz_p or not quiz_p[k]["q"] or not quiz_p[k]["model"]:
            sys.exit("%s: practice %d needs self-check MCQs and a model answer in quiz.md" % (where, k))
        out += [":::frp Practice %d" % k, mm[2], ""]
        for j, (key, stem, opts) in enumerate(quiz_p[k]["q"], 1):
            out += [":::check Self-check %d.%d" % (k, j), stem, ""]
            out += ["(%s) %s" % ("abcd"[i], o) for i, o in enumerate(opts)]
            out += [":::", "", ":::ans Answer", "**(%s)** %s" % (key, opts["abcd".index(key)]), ":::", ""]
        out += [":::model", quiz_p[k]["model"], ":::", ":::", ""]
    if k != len(quiz_p):
        sys.exit("%s: %d practice problems, quiz.md has %d" % (where, k, len(quiz_p)))
    return out, k


def reading(idx, r, questions, quiz):
    where = "reading %d (%s)" % (idx, r.title)
    q = quiz.get(idx) or sys.exit("quiz.md has no section ## %d" % idx)
    notes = r.notes
    body, rest = notes.split("### Check answers", 1)
    block, prac = rest.split("### Practice", 1)
    body = body.split("### Reading", 1)[1]
    answers = {}
    for ln in block.strip().split("\n"):
        mm = re.match(r"(\d+)\.\s+(.*)$", ln)
        if mm:
            answers[int(mm[1])] = mm[2]
    head = re.sub(r"\$(.*?)\$", lambda mm: mm[1].replace("\\", ""), BT.UNITS[r.unit])
    out = ["## %s {disc=%s}" % (r.title, head), "", "### Previous-year questions"]
    for pid in pyq_entries(questions, r.groups):
        out += [":::pyq %s" % pid, "x", ":::", ""]
    rb, nchecks = reading_body(body, answers, q["C"], where)
    if not rb or not next((l for l in rb if l.strip()), "").startswith("### "):
        rb = ["### Reading"] + rb
    out += rb + ["", "### Practice"]
    pp, nprac = practice_part(prac, q["P"], where)
    out += pp
    return out, nchecks, nprac


def book_source():
    questions = BT.read_questions()
    readings = BT.read_readings()
    quiz = read_quiz()
    if sorted(quiz) != list(range(1, len(readings) + 1)):
        sys.exit("quiz.md sections %s do not match %d readings" % (sorted(quiz), len(readings)))
    lines = ["# Heat, work and the first law {tab=THERMODYNAMICS · MODULE 1}", ""]
    tot = [0, 0]
    for i, r in enumerate(readings, 1):
        body, c, p = reading(i, r, questions, quiz)
        lines += body + [""]
        tot[0] += c
        tot[1] += p
    npyq = sum(len(d) for _, d in PYQ.values())
    return "\n".join(lines), tot, npyq


SOURCES = {}


def parse_source(name):
    tmp = OUTDIR / ".src"
    tmp.mkdir(parents=True, exist_ok=True)
    (tmp / f"{name}.md").write_text(SOURCES[name])
    old = BR.SRC
    BR.SRC = tmp
    try:
        return BR_parse_source(name)
    finally:
        BR.SRC = old


BR_parse_source = BR.parse_source


# ------------------------------------------------------------------ renderer additions
POINT = {"method": "Method", "check": "Watch out", "prerequisite": "Background"}


class ThermoBook(BRH.Book):
    def image(self, alt, path, opts, cls=""):
        out = super().image(alt, path, opts, cls)
        return out.replace("<img data-i=", '<img data-z="%s" data-i=' % zoom_file(path), 1) if path.startswith("assets/") else out

    def render(self, items, ctx="", plain=False):
        out, k = [], 0
        while k < len(items):
            kind, data = items[k]
            nxt = items[k + 1] if k + 1 < len(items) else None
            ans = None
            if kind == "box" and data[0] == "check" and nxt and nxt[0] == "box" and nxt[1][0] == "ans":
                ans = nxt[1]
                k += 1
            out.append(self.block(kind, data, ctx, plain, ans))
            k += 1
        return "".join(out)

    def section_html(self, sec):
        return super().section_html(sec).replace('data-next>Next: ', 'data-next>✓ Done · next: ')

    def box(self, kind, args, items, ans=None):
        if kind == "check":
            self.counts["check"] += 1
            ans_items = ans[2] if ans else None
            cls = "check evq" if args.startswith("Self-check") else "check"
            return self.quiz("check", "", items, ans_items, None, html.escape(args), cls)
        if kind == "pyq":
            src, dates = PYQ[args.strip()]
            self.counts["exam"] += 1
            if src[0] == "stem":
                parts = []
                for part in src[1]:
                    if isinstance(part, str):
                        parts.append("<p>%s</p>" % tex_text(part, self.m))
                    else:
                        parts.append('<table class="xbox">%s</table>' % "".join(
                            "<tr><td>%s</td><td>=</td><td>%s</td></tr>" % (tex_text(a, self.m), tex_text(b, self.m)) for a, b in part))
                body = "".join(parts)
            else:
                body = "".join(exam_html(f, self.m) for f in src[1])
            self.pyqn += 1
            return ('<div class="pyq" id="%s-%s"><span class="pyqn">%d</span><div class="pyqb">%s<span class="pyqd">%s</span></div></div>'
                    % (self.sid, args.strip(), self.pyqn, body, " · ".join(html.escape(d) for d in dates)))
        if kind == "cue":
            path, _, alt = args.partition("|")
            text = self.render(items)
            r = BRH.img_ref(path, "cue")
            if r is None:
                sys.exit("cannot read " + path)
            cid = Path(path).stem
            self.cues.append(dict(id=cid, sid=self.sid, sec=self.sec_title, img=r[0], alt=alt, html=text))
            return ('<div class="cue" id="cue-%s"><div class="cimg" data-zoom><img data-i="%s" data-z="%s" width="%d" height="%d" alt="%s" decoding="async"></div>'
                    '<div class="ctext">%s</div></div>' % (cid, r[0], zoom_file(path), r[1], r[2], html.escape(alt), text))
        if kind == "wide":
            path, _, alt = args.partition("|")
            return '<figure class="widefig">%s<figcaption>%s</figcaption></figure>' % (self.image(alt, path, ""), self.render(items))
        if kind == "point":
            name = args.strip()
            return '<div class="note pt pt-%s"><div class="nh">%s</div>%s</div>' % (name, POINT.get(name, name), self.render(items))
        if kind == "look":
            return '<div class="note look"><div class="nh">Just look</div>%s</div>' % self.render(items)
        if kind == "see":
            return '<div class="note see"><div class="nh">See it</div>%s</div>' % self.render(items)
        if kind in ("wdm", "ndm"):
            return '<div class="%s">%s</div>' % (kind, self.render(items))
        if kind == "model":
            return '<div class="model"><div class="nh">Model answer</div>%s</div>' % self.render(items)
        if kind == "frp":
            k = 0
            while k < len(items) and items[k][0] != "box":
                k += 1
            stem, rest = items[:k], items[k:]
            fid = "%s-fr%s" % (self.sid, args.split()[-1])
            model = [it for it in rest if it[1][0] == "model"]
            checks = [it for it in rest if it[1][0] != "model"]
            return ('<div class="frp" id="%s"><div class="frh"><span class="tag">%s</span></div><div class="frs">%s</div>'
                    '<div class="fra"><textarea data-fra="%s" rows="4" placeholder="Write your answer here (or on paper), then tap Evaluate at the end of Practice." '
                    'aria-label="Your answer to %s"></textarea></div>'
                    '<div class="frq"><div class="frqh">Check your answer</div>%s</div>%s</div>'
                    % (fid, html.escape(args), self.render(stem), fid, html.escape(args), self.render(checks), self.render(model)))
        return super().box(kind, args, items, ans)

    def build(self):
        self.pyqn = 0
        return super().build()


# ------------------------------------------------------------------ theme: from textbook-designs/web-*.png
# Warm ivory page, deep crimson title band and section heads with a mustard underline, mustard progress segments,
# olive for methods and right answers, rust for checks and warnings, pale rose past-paper panels, pale mustard
# Just look, olive-ruled model answers. Square corners. Chivo headings and labels, Source Serif 4 body.
FONTS = ("https://fonts.googleapis.com/css2?family=Chivo:wght@500;700&family=Chivo+Mono:wght@400;600"
         "&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap")
LIGHT_BAR, DARK_BAR = "#FAF5EC", "#171312"

LIGHT = """
  --red-rgb:160,58,30; --blue-rgb:142,36,51; --green-rgb:79,107,37; --amber-rgb:150,104,14;
  --teal-rgb:79,107,37; --coral-rgb:176,72,32; --mustard-rgb:200,146,32; --navy-rgb:142,36,51;
  --navy:#7E1E2C; --on-navy:#FBF6EE; --navy-hi:#F0C24B;
  --ink-rgb:38,34,31;
  --void:#FAF5EC; --paper:#FDF9F2; --bench:#FFFFFF; --panel:#F1EADD; --panel2:#E8DFCF;
  --rule:#D3C8B6; --rule-soft:#E8E0D2;
  --ink:#26221F; --dim:#5F5850; --faint:#8F877C;
  --code-bg:#F6F0E5; --code-line:#ECE4D6; --plate:#FBF7F0;
  --tealbg:#EEF3E4; --mustbg:#FBF0CF; --coralbg:#F8E5DC; --navybg:#F7E6E8;
  --shadow:0 1px 2px rgba(60,30,20,.06),0 6px 18px rgba(60,30,20,.07);
  --on-accent:#FFFFFF;
  color-scheme:light;
"""
DARK = """
  --red-rgb:255,150,118; --blue-rgb:240,150,160; --green-rgb:170,205,120; --amber-rgb:240,196,90;
  --teal-rgb:170,205,120; --coral-rgb:255,150,118; --mustard-rgb:240,196,90; --navy-rgb:240,150,160;
  --navy:#5A1A24; --on-navy:#FBF1F0; --navy-hi:#F0C24B;
  --ink-rgb:238,232,224;
  --void:#171312; --paper:#1D1817; --bench:#241E1C; --panel:#2E2624; --panel2:#372E2B;
  --rule:#4A3F3B; --rule-soft:#332A28;
  --ink:#EEE8E0; --dim:#BDB2A6; --faint:#8C8178;
  --code-bg:#1A1514; --code-line:#2A2220; --plate:#F7F2EA;
  --tealbg:#222A1A; --mustbg:#33290F; --coralbg:#3A2219; --navybg:#33191D;
  --shadow:0 1px 2px rgba(0,0,0,.45);
  --on-accent:#171312;
  color-scheme:dark;
"""
THEME_CSS = (":root{%s}\n@media (prefers-color-scheme:dark){:root:not([data-theme=\"light\"]){%s}}\n"
             ":root[data-theme=\"dark\"]{%s}\n") % (LIGHT, DARK, DARK) + r"""
:root{
  --teal:rgb(var(--teal-rgb)); --coral:rgb(var(--coral-rgb)); --mustard:rgb(var(--mustard-rgb));
  --accent-rgb:var(--blue-rgb); --accent:var(--blue);
  --f-d:'Chivo','Helvetica Neue',Arial,sans-serif;
  --f-b:'Source Serif 4','Source Serif Pro','Iowan Old Style',Georgia,serif;
  --f-m:'Chivo Mono','JetBrains Mono',Consolas,'SF Mono',Menlo,monospace;
}
*,*::before,*::after{border-radius:0!important}
.wg .opts:not(.multi) .opt .bub{border-radius:50%!important}
body{font-size:calc(1.02rem*var(--fs))}
.mod.m1,.mod.m2,.mod.m3,.mod.m4{--accent-rgb:var(--blue-rgb);--accent:var(--blue)}
#top{border-bottom:0;box-shadow:0 1px 0 var(--rule)}
.brand{font-weight:700;color:var(--blue);font-family:var(--f-d);display:flex;align-items:center;gap:.5rem;letter-spacing:-.01em}
.brand .logo{width:1.7rem;height:1.7rem;flex:none;display:block}
.progbar{display:none}
#ringp{stroke:var(--mustard)}
.masthead .kick{display:inline-block;background:rgb(var(--green-rgb));color:#fff;padding:.26rem .65rem;
  font-family:var(--f-m);font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;font-weight:600;margin:0 0 .55rem}
:root[data-theme="dark"] .masthead .kick{color:#171312}
.masthead h1{position:relative;background:var(--navy);color:var(--on-navy);font-family:var(--f-d);font-weight:700;letter-spacing:-.02em;
  padding:.6rem .9rem .9rem;margin:0 0 1.1rem;font-size:clamp(1.45rem,5.6vw,2.4rem);border-bottom:6px solid var(--mustard)}
.masthead h1 em{font-style:normal;color:var(--navy-hi)}
.mh .mt b{font-family:var(--f-d);font-weight:700;color:var(--blue)}
.unit>.uh{background:var(--bench);color:var(--ink);border:1px solid var(--rule);border-left:6px solid var(--mustard)}
.unit>.uh h3{font-family:var(--f-d);font-weight:700;color:var(--blue)}
.unit>.uh h3 small{color:rgb(var(--green-rgb))}
.unit.open>.uh{background:var(--navy);border-color:var(--navy);border-left-color:var(--mustard)}
.unit.open>.uh h3{color:var(--on-navy)} .unit.open>.uh h3 small{color:var(--navy-hi)}
.unit.open>.uh .star,.unit.open>.uh .tick{color:var(--on-navy);border-color:rgba(255,255,255,.5)}
.tunit>.th{border-left:5px solid var(--navy);background:var(--bench)}
.tunit.open>.th{background:var(--navybg)}
.th h4{font-family:var(--f-d);font-weight:700;color:var(--blue)}
h5{display:inline-block;font-family:var(--f-d);font-weight:700;font-size:.95rem;background:var(--navy);color:var(--on-navy);padding:.2rem .65rem}
b.term{color:var(--blue)} b.lab{color:rgb(var(--green-rgb))} b.warnm{color:rgb(var(--red-rgb))}
.wg.check{border:1px solid var(--rule);border-top:5px solid var(--coral);background:var(--bench)}
.wg.check .wh{background:transparent;border-bottom:0}
.wg.check .wh .tag{background:var(--navy);color:var(--on-navy);padding:.12rem .5rem}
.wg.check.evq{border-top-color:rgb(var(--green-rgb))}
.wg.check.evq .wh .tag{background:rgb(var(--green-rgb));color:#fff}
:root[data-theme="dark"] .wg.check.evq .wh .tag{color:#171312}
.note.see{border-left:5px solid rgb(var(--green-rgb));background:var(--tealbg)}
.note.see .nh{color:rgb(var(--green-rgb))}
table.ref th{background:var(--navy);color:var(--on-navy)}
.note.look{background:var(--mustbg);border-left:5px solid var(--mustard)}
.note.look .nh{color:rgb(var(--amber-rgb))}
details.reveal.ans>summary{color:rgb(var(--green-rgb))}
.cue{border-left:4px solid var(--mustard)}
.cue .cimg{background:var(--plate)}
.btn.primary{background:var(--navy);color:var(--on-navy)}
#nav button.on{color:var(--blue)} #nav button.on::before{background:var(--mustard)}
.btn,#nav button span,.wg .wh .ttl,.ph b,.set-card h3,.seg button{font-family:var(--f-m)}
"""

EXTRA_CSS = (DAY / "reader.css").read_text()


# ------------------------------------------------------------------ the logo
# A crimson square with a mustard isotherm and a steeper ivory adiabat crossing it, and an olive piston block.
ICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" fill="#7E1E2C"/>
<path d="M11 8 L11 54 L56 54" fill="none" stroke="#FBF6EE" stroke-width="3" stroke-linecap="square"/>
<path d="M16 14 C22 34 34 44 54 47" fill="none" stroke="#F0C24B" stroke-width="5" stroke-linecap="square"/>
<path d="M18 10 C22 30 28 42 50 50" fill="none" stroke="#FBF6EE" stroke-width="3.2" stroke-linecap="square"/>
<rect x="40" y="9" width="16" height="16" fill="#6E8B3D"/>
<rect x="40" y="9" width="16" height="4" fill="#FBF6EE"/>
</svg>"""


def write_icons():
    (OUTDIR / "icon.svg").write_text(ICON_SVG)
    for size, name, pad in ((192, "icon-192.png", 0), (512, "icon-512.png", 0),
                            (192, "icon-maskable-192.png", 1), (512, "icon-maskable-512.png", 1)):
        out = OUTDIR / name
        if pad:
            subprocess.run(["magick", "-background", "#7E1E2C", "-density", "600", str(OUTDIR / "icon.svg"),
                            "-resize", "%dx%d" % (int(size * .8), int(size * .8)), "-gravity", "center",
                            "-extent", "%dx%d" % (size, size), str(out)], check=True)
        else:
            subprocess.run(["magick", "-background", "none", "-density", "600", str(OUTDIR / "icon.svg"),
                            "-resize", "%dx%d" % (size, size), str(out)], check=True)


DAY_JS = (DAY / "reader_day.js").read_text()


def patch_page():
    old_fonts = re.search(r'href="(https://fonts\.googleapis\.com/css2[^"]*)"', BRH.TEMPLATE)[1]
    old_calc = re.search(r'<div id="calc-dock".*?\n</div>\n(?=<div id="lb")', BRH.TEMPLATE, re.S)[0]
    logo = '<img class="logo" src="icon.svg" alt="" width="28" height="28">'
    reps = [
        (BRH.TEMPLATE, "TEMPLATE", [
            ("localStorage.getItem('w2rev_v1'", "localStorage.getItem('%s'" % STORE_KEY),
            ("<h1>Week 2 <em>Review</em></h1>",
             '<p class="kick">CU-FYUGP Physics · Semester VI</p><h1>Thermodynamics · <em>Module 1</em></h1>'),
            ('<span class="brand" id="brand"><span>', '<span class="brand" id="brand">%s<span>' % logo),
            ('<button data-view="practice">', '<button data-view="practice" hidden>'),
            ('<div class="set-card">\n    <h3>Study mode</h3>', '<div class="set-card" hidden>\n    <h3>Study mode</h3>'),
            ('<div class="set-row"><span>Topics</span>', '<div class="set-row" hidden><span>Topics</span>'),
            (old_fonts, FONTS),
            ('<meta name="theme-color" content="#F3EEE5"', '<meta name="theme-color" content="%s"' % LIGHT_BAR),
            ("dark?'#111013':'#F3EEE5'", "dark?'%s':'%s'" % (DARK_BAR, LIGHT_BAR)),
            (old_calc, ""),
        ]),
        (BRH.JS, "JS", [
            ("var KEY='w2rev_v1';", "var KEY='%s';" % STORE_KEY),
            ("/gate_week2_review/universal.json", "/%s/universal.json" % CLOUD_PATH),
            ("dark?'#111013':'#F3EEE5'", "dark?'%s':'%s'" % (DARK_BAR, LIGHT_BAR)),
            ("/* ---------------- cue cards (Leitner", DAY_JS + "/* ---------------- cue cards (Leitner"),
            ("zoom(z.src);return;", "zoom(z.dataset.z||z.src);return;"),
            ("function zoom(src){var lb=$('#lb');$('img',lb).src=src;lb.classList.add('show');}",
             "function zoom(src){var lb=$('#lb'),im=$('img',lb);im.removeAttribute('src');im.src=src;lb.classList.add('show');}"),
        ]),
    ]
    for src, name, pairs in reps:
        for a, b in pairs:
            if src.count(a) != 1:
                sys.exit("%s: expected one '%s', found %d" % (name, a[:50], src.count(a)))
            src = src.replace(a, b)
        setattr(BRH, name, src)
    BRH.CSS = BRH.CSS + THEME_CSS + EXTRA_CSS
    BRH.TEMPLATE = BRH.TEMPLATE.replace('<link rel="manifest" href="manifest.webmanifest">',
                                        '<link rel="manifest" href="manifest.webmanifest">\n<link rel="icon" href="icon.svg" type="image/svg+xml">', 1)


MANIFEST = """{
  "id": "%(scope)s",
  "name": "Thermodynamics · Module 1",
  "short_name": "Thermo M1",
  "description": "Interactive CU-FYUGP Semester VI Thermodynamics, Module 1: 16 readings, 127 past-paper questions, check questions and practice with self-evaluation.",
  "start_url": "%(scope)s",
  "scope": "%(scope)s",
  "display": "standalone",
  "background_color": "#FAF5EC",
  "theme_color": "#7E1E2C",
  "icons": [
    { "src": "icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any" },
    { "src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any" },
    { "src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any" },
    { "src": "icon-maskable-192.png", "sizes": "192x192", "type": "image/png", "purpose": "maskable" },
    { "src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ],
  "shortcuts": [
    { "name": "Read", "url": "%(scope)s#read" },
    { "name": "Cue cards", "url": "%(scope)s#cards" },
    { "name": "Saved for later", "url": "%(scope)s#saved" }
  ]
}
"""


def write_shell():
    (OUTDIR / "manifest.webmanifest").write_text(MANIFEST % dict(scope=SCOPE))
    used = set(ZOOM.values())
    extra = [f.name for f in (OUTDIR / "z").glob("*.webp") if "z/" + f.name not in used]
    if extra:
        sys.exit("reader/z has unused files: %s" % extra[:5])
    sw = (REVIEW / "sw.js").read_text()
    sw = re.sub(r"var VERSION = 'w2rev-gate-v\d+';", "var VERSION = 'w2rev-gate-v3';", sw)
    for a, b in (("Week 2 Review app shell service worker (scoped to /review/gate/)",
                  "Thermodynamics Module 1 app shell service worker (scoped to %s)" % SCOPE),
                 ("var VERSION = 'w2rev-gate-v3';", "var VERSION = '%s';" % SW_VERSION),
                 ("k.indexOf('w2rev-gate-') === 0", "k.indexOf('phys-thermo-m1-') === 0")):
        if sw.count(a) != 1:
            sys.exit("sw.js: expected one '%s'" % a)
        sw = sw.replace(a, b)
    (OUTDIR / "sw.js").write_text(sw)
    write_icons()


def main():
    OUTDIR.mkdir(exist_ok=True)
    SOURCES[PART], (nchk, nprac), npyq = book_source()
    BR.parse_source = parse_source
    BRH.HERE = DAY
    BRH.OUT = OUTDIR / "index.html"
    BRH.BRAND = BRAND
    BRH.PARTS = [PART]
    BRH.Book = ThermoBook
    patch_page()
    errs = []
    old_render = BRH.render_math

    def render_math(items):
        svgs, defs = old_render(items)
        errs.extend(i for i, s in enumerate(svgs) if s is None)
        return svgs, defs
    BRH.render_math = render_math
    BRH.main()
    write_shell()
    if errs:
        sys.exit("%d formulas failed to render (see TeX errors above)" % len(errs))
    print("checks: %d · practice problems: %d · paper questions: %d printed in %d entries" % (nchk, nprac, npyq, len(PYQ)))
    if (nchk, nprac, npyq) != (172, 54, 127):
        sys.exit("expected 172 checks, 54 practice problems and 127 paper questions")


if __name__ == "__main__":
    main()
