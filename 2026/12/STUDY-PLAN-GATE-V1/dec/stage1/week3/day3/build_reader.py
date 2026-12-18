"""Build reader/index.html: Week 3, Day 3 as an interactive web reader (served at /gate/today/).

From Day 3 the web page is the book (the PDFs are built only on request). The four readings
(fk-safe.md, division.md, combine-diff.md, ball-plane.md) and index.md are translated into the
Week 2 review dialect and rendered by ../../week2-review/build_review_html.py. That shared renderer
is only patched from here, so /review/gate/ does not change.

Day 3 changes (from day2/day2_review.md):
  * only the four readings: no introduction block and no plan / page-map / editions part;
  * one Evaluate button per topic (the GATE question is evaluated in the last topic, GATE answer key),
    and after evaluation the wrong and blank questions of that topic are listed under the button;
  * opening a topic closes the other topics; opening a section closes the other sections;
  * long-press (or right click) on a figure, cue picture, table or displayed equation pins it on screen;
  * a Casio fx-100 style scientific calculator with no text field (no soft keyboard on phones);
  * figure, cue and table sizes capped for desktop; one reading column;
  * the Day 3 identity (textbook-designs/web-phone.png, web-desktop.png) and its own logo.

Dialect translation (as Day 2):
  ## Previous-year question        :::exam (key from the GATE answer key in index.md: letters or a number)
  > [check N]                      :::check, followed by :::ans with answer N from "#### Check answers"
  > [look] / [see] / [card] Title  :::look / :::see / :::card   (see: parts split by <-> and <==>)
  ![..](assets/term-cues/x.jpg)    :::cue around the paragraph that defines the term
  ![..](assets/x.png)              assets/x.pdf when the TikZ PDF exists
  ## Practice                      one :::prob per problem (tables inside a problem are kept)
  !!text!!                         warning mark
Run: python3 build_reader.py      (writes reader/index.html, manifest, service worker and icons)
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

DAY = Path(__file__).resolve().parent
REVIEW = DAY.parent.parent / "week2-review"
OUTDIR = DAY / "reader"
sys.path.insert(0, str(REVIEW))

import build_review as BR          # noqa: E402
import build_review_html as BRH    # noqa: E402

# (file, course, GATE question, paper page) in reading order, as in index.md
LESSONS = (
    ("fk-safe", "Database Management & Warehousing", "GATE DA 2026 · Q.26", 18),
    ("division", "Database Management & Warehousing", "GATE DA 2025 · Q.62", 32),
    ("combine-diff", "Calculus & Optimization", "GATE DA 2025 · Q.24", 15),
    ("ball-plane", "Linear Algebra", "GATE DA 2026 · Q.22", 14),
)
DAYNAME = "day3"
BRAND = "Week 3 · Day 3"
STORE_KEY = "gate_w3d3_v1"
CLOUD_PATH = "gate_week3_day3"
SCOPE = "/gate/today/"
SW_VERSION = "gate-today-w3d3-v1"


# ------------------------------------------------------------------ index.md
def h2_chunks(text):
    out, cur = {"": []}, ""
    for line in text.split("\n"):
        if line.startswith("## "):
            cur = line[3:].strip()
            out[cur] = []
        else:
            out[cur].append(line)
    return out


INDEX = h2_chunks((DAY / "index.md").read_text())


def answer_keys():
    """[(head, key, body)] from '## GATE answer key'; key is 'A', 'A, B' or a number."""
    keys = []
    for line in INDEX["GATE answer key"]:
        m = re.match(r"- \*\*(.+?)\*\*\s*(.*)$", line)
        if m:
            k = re.search(r"·\s*([A-D](?:\s*,\s*[A-D])*|-?\d+(?:\.\d+)?)\.?$", m[1])
            if not k:
                sys.exit("index.md: cannot read the key in %r" % m[1])
            keys.append((m[1].rstrip("."), k[1], m[2]))
    if len(keys) != len(LESSONS):
        sys.exit("index.md: expected %d answer keys, found %d" % (len(LESSONS), len(keys)))
    return keys


# ------------------------------------------------------------------ one reading
def check_answers(lines):
    keep, answers, i = [], {}, 0
    while i < len(lines):
        if lines[i].startswith("#### Check answers"):
            i += 1
            while i < len(lines) and not lines[i].startswith("#"):
                m = re.match(r"(\d+)\.\s+(.*)$", lines[i])
                if m:
                    answers[int(m[1])] = m[2]
                    last = int(m[1])
                elif lines[i].strip() and answers:
                    answers[last] += " " + lines[i].strip()
                i += 1
            continue
        keep.append(lines[i])
        i += 1
    return keep, answers


def figure_path(src):
    if src.startswith("assets/") and src.endswith(".png") and (DAY / src[:-4]).with_suffix(".pdf").exists():
        return src[:-4] + ".pdf"
    return src


def quote_box(body, answers, seen):
    tag = re.match(r"\[(check (\d+)|look|see|card)\]\s*(.*)", body[0])
    if not tag:
        return list(body)
    rest = body[1:]
    if tag[2]:
        n = int(tag[2])
        seen.append(n)
        if n not in answers:
            sys.exit("check %d has no answer" % n)
        return [":::check"] + rest + [":::", "", ":::ans Check", answers[n], ":::"]
    kind = tag[1]
    out = [":::%s %s" % (kind, tag[3].strip())]
    for line in rest:
        if line.strip() in ("<->", "<==>"):
            out += ["", line.strip(), ""]
        else:
            out.append(line)
    return out + [":::"]


def practice(lines):
    """'1. text' with '   a) part' lines (and tables) -> one :::prob per problem."""
    probs = []
    for line in lines:
        m = re.match(r"(\d+)\.\s+(.*)$", line)
        if m:
            probs.append([m[2]])
        elif probs and line.strip():
            s = line.strip()
            sub = re.match(r"([a-z])\)\s+(.*)$", s)
            if sub:
                probs[-1].append("**%s)** %s" % (sub[1], sub[2]))
            elif s.startswith("|"):
                if probs[-1][-1].startswith("|"):
                    probs[-1][-1] += "\n" + s
                else:
                    probs[-1].append(s)
            else:
                probs[-1][-1] += " " + s
    if len(probs) != 4:
        sys.exit("expected 4 practice problems, found %d" % len(probs))
    out = []
    for k, p in enumerate(probs, 1):
        out += [":::prob Practice %d" % k, p[0]]
        for part in p[1:]:
            out += [""] + part.split("\n")
        out += [":::", ""]
    return out


def stacked(tex):
    """A derivation 'step && reason' as rows 'step' then a small grey 'reason' under it (phone layout)."""
    m = re.fullmatch(r"\$\$\\begin\{aligned\}(.*)\\end\{aligned\}\$\$", tex.strip())
    rows = []
    for row in re.split(r"\\\\", m[1]):
        step, _, why = row.partition("&&")
        rows.append(step.strip())
        if why.strip():
            rows.append(r"&\qquad\class{rsn}{\scriptstyle %s}" % why.strip())
    return "$$\\begin{aligned}%s\\end{aligned}$$" % r"\\ ".join(rows)


def web_math(lines):
    """Web layout of displayed maths: \\tag{n} as a plain (n); a derivation with a reasons column
    gets a stacked phone version next to the wide one (CSS shows one of them)."""
    out = []
    for line in lines:
        line = re.sub(r"\s*\\tag\{(\w+)\}", r"\\qquad(\1)", line)
        st = line.strip()
        if st.startswith("$$\\begin{aligned}") and st.endswith("\\end{aligned}$$") and "&&" in st:
            out += ["", ":::wdm", st, ":::", ":::ndm", stacked(st), ":::", ""]
        else:
            out.append(line)
    return out


def reading(name, course, q, page, key):
    lines = (DAY / f"{name}.md").read_text().split("\n")
    title = lines[0][2:].strip()
    lines, answers = check_answers(lines[1:])
    out, seen, i, where = [], [], 0, ""
    out.append("## %s {disc=%s | q=%s}" % (title, course, q))
    while i < len(lines):
        line = lines[i]
        if line.startswith("## "):
            if where == "exam":
                out.append(":::")
            where = line[3:].strip()
            if where == "Previous-year question":
                where = "exam"
                out.append(":::exam %s · paper p. %d" % (q, page))
            elif where == "Practice":
                out.append("### Practice")
                j = i + 1
                while j < len(lines) and not lines[j].startswith("#"):
                    j += 1
                block = lines[i + 1:j]
                # a rules card at the head of Practice stays a card
                k = 0
                while k < len(block) and (block[k].startswith(">") or not block[k].strip()):
                    k += 1
                if k:
                    body = [re.sub(r"^> ?", "", ln) for ln in block[:k] if ln.startswith(">")]
                    out += quote_box(body, answers, seen) + [""]
                out += practice(block[k:])
                i = j
                continue
            i += 1
            continue
        if line.startswith(">"):
            body = []
            while i < len(lines) and lines[i].startswith(">"):
                body.append(re.sub(r"^> ?", "", lines[i]))
                i += 1
            out += quote_box(body, answers, seen)
            continue
        m = re.match(r"!\[(.*?)\]\((.*?)\)\s*$", line.strip())
        if m:
            src = m[2]
            out.append("![%s](%s)%s" % (m[1], figure_path(src), "{cue}" if src.startswith("assets/term-cues/") else ""))
            i += 1
            continue
        out.append(line)
        i += 1
    out = web_math(out)
    if where == "exam":
        out.append(":::")
    if seen != list(range(1, len(seen) + 1)) or sorted(answers) != seen:
        sys.exit("%s: checks %s do not match the answers %s" % (name, seen, sorted(answers)))
    head, k, body = key
    body = re.sub(r"\s*\[Official[^\]]*\]\([^)]*\)", "", body).strip()
    if re.fullmatch(r"-?\d+(?:\.\d+)?", k):
        ans = "Answer **%s**." % k
    else:
        ans = "Answer **%s**." % ", ".join("(%s)" % x.strip() for x in k.split(","))
    out += ["", "### GATE answer key", ":::solution %s" % head, body, "", ans, ":::", ""]
    return out, len(seen)


# ------------------------------------------------------------------ cues
def is_term_para(item):
    if item[0] != "para":
        return False
    for b in re.findall(r"\*\*(.+?)\*\*", " ".join(item[1])):
        if not b.strip().endswith((".", ":", ")")):
            return True
    return False


def make_cues(items):
    """A term-cue image becomes a cue box around the nearest paragraph above it that defines a term."""
    out = []
    for it in items:
        if it[0] == "box":
            kind, args, sub = it[1]
            it = ("box", (kind, args, make_cues(sub)))
        if it[0] == "image" and it[1][2] == "cue":
            alt, path, _ = it[1]
            if out and out[-1][0] == "box" and out[-1][1][0] == "cue":
                kind, args, sub = out[-1][1]
                out[-1] = ("box", (kind, args + "\x1f%s|%s" % (path, alt), sub))
                continue
            k = len(out) - 1
            while k >= 0:
                kind = out[k][0]
                if kind == "h3" or (kind == "box" and out[k][1][0] in ("check", "ans", "cue", "exam")):
                    k = -1
                    break
                if is_term_para(out[k]):
                    break
                k -= 1
            if k < 0:
                out.append(("image", (alt, path, "")))
                continue
            end = k + 1
            while end < len(out) and out[end][0] == "math":
                end += 1
            out[k:end] = [("box", ("cue", "%s|%s" % (path, alt), out[k:end]))]
            continue
        out.append(it)
    return out


# ------------------------------------------------------------------ the page source: the four readings only
def day_source():
    keys = answer_keys()
    theme = next(l for l in INDEX[""] if l.startswith("**Theme**"))
    lines = ["# %s {tab=WEEK 3 · DAY 3 · FOUR READINGS}" % theme.split("·", 1)[1].strip(), ""]
    total = 0
    for (name, course, q, page), key in zip(LESSONS, keys):
        body, n = reading(name, course, q, page, key)
        lines += body + [""]
        total += n
    return "\n".join(lines), total


SOURCES = {}


def parse_source(name):
    src = SOURCES[name]
    tmp = OUTDIR / ".src"
    tmp.mkdir(parents=True, exist_ok=True)
    (tmp / f"{name}.md").write_text(src)
    old = BR.SRC
    BR.SRC = tmp
    try:
        part = BR_parse_source(name)
    finally:
        BR.SRC = old
    part["intro"] = make_cues(part["intro"])
    for sec in part["sections"]:
        sec["items"] = make_cues(sec["items"])
    return part


BR_parse_source = BR.parse_source


# ------------------------------------------------------------------ renderer additions
def link(mm):
    text, url = mm[1], mm[2]
    if url.startswith("http") or (url.endswith(".pdf") and not url.startswith("http")):
        return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, text)
    return text


class DayBook(BRH.Book):
    def inline(self, text, plain=False):
        s = super().inline(text, plain)
        s = re.sub(r"!!(.+?)!!", r'<b class="warnm">\1</b>', s)
        return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)

    def box(self, kind, args, items, ans=None):
        if kind == "see":
            rows, row, cur = [], [], []
            for it in items:
                mark = it[1] if it[0] == "para" else None
                if mark == ["<->"]:
                    row.append(cur)
                    cur = []
                elif mark == ["<==>"]:
                    row.append(cur)
                    rows.append(row)
                    row, cur = [], []
                else:
                    cur.append(it)
            row.append(cur)
            rows.append(row)
            body = "".join('<div class="seerow">%s</div>' % "".join(
                '<div class="seep">%s</div>' % self.render(p) for p in r if p) for r in rows)
            return '<div class="note see"><div class="nh">See it · %s</div>%s</div>' % (self.inline(args), body)
        if kind in ("wdm", "ndm"):
            return '<div class="%s">%s</div>' % (kind, self.render(items))
        if kind == "card":
            return '<div class="note card"><div class="nh">Rules card · %s</div>%s</div>' % (self.inline(args), self.render(items))
        if kind == "cue":
            text = self.render(items)
            imgs, cids = [], []
            for one in args.split("\x1f"):
                path, _, alt = one.partition("|")
                r = BRH.img_ref(path, "cue")
                if r is None:
                    self.missing.add(path)
                    continue
                cid = Path(path).stem
                cids.append(cid)
                imgs.append('<div class="cimg" data-zoom><img data-i="%s" width="%d" height="%d" alt="%s" decoding="async"></div>'
                            % (r[0], r[1], r[2], BRH.html.escape(alt)))
                self.cues.append(dict(id=cid, sid=self.sid, sec=self.sec_title, img=r[0], alt=alt, html=text))
            if not imgs:
                return text
            if len(imgs) > 1:
                imgs = ['<div class="cimgs">%s</div>' % "".join(imgs)]
            return '<div class="cue" id="cue-%s">%s<div class="ctext">%s</div></div>' % (cids[0], "".join(imgs), text)
        return super().box(kind, args, items, ans)

    def olist(self, data, plain):
        """Rules-card items: '**Name.** text. Example: ...' -> the example on its own line."""
        out = []
        for t in data:
            m = re.match(r"(.*?)\s*Example:\s*(.*)$", t)
            if m:
                out.append('<li>%s<span class="ex1"><b>Example</b> %s</span></li>' % (self.inline(m[1], plain), self.inline(m[2], plain)))
            else:
                out.append("<li>%s</li>" % self.inline(t, plain))
        return "<ol>%s</ol>" % "".join(out)

    def block(self, kind, data, ctx, plain, ans=None):
        if kind == "olist" and ctx != "solution" and any("Example:" in t for t in data):
            return self.olist(data, plain)
        return super().block(kind, data, ctx, plain, ans)


# ------------------------------------------------------------------ theme: Day 3 identity
# From textbook-designs/web-phone.png and web-desktop.png: warm oatmeal page, deep forest-green title
# bands and section heads, ochre progress and underlines, terracotta check rules and warnings,
# slate-blue terms and question panels, sage "See it", pale ochre "Just look", forest-framed rules card.
# Fraunces headings, Source Serif 4 body, IBM Plex Mono labels and code.
FONTS = ("https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,650"
         "&family=IBM+Plex+Mono:wght@400;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap")
LIGHT_BAR, DARK_BAR = "#F4ECDF", "#16140F"

LIGHT = """
  --red-rgb:178,72,38; --blue-rgb:31,77,46; --green-rgb:31,77,46; --amber-rgb:191,132,24;
  --slate-rgb:63,95,132; --terra-rgb:192,82,45; --ochre-rgb:201,143,30;
  --forest:#1F4D2E; --on-forest:#FBF6EC; --forest-hi:#E9B949;
  --ink-rgb:42,38,32;
  --void:#F4ECDF; --paper:#FBF6EC; --bench:#FFFCF6; --panel:#EFE5D3; --panel2:#E7DBC5;
  --rule:#D5C7AE; --rule-soft:#E6DAC5;
  --ink:#2A2620; --dim:#6B6253; --faint:#988D7A;
  --code-bg:#F6EFE2; --code-line:#ECE2CF; --plate:#F7F0E3;
  --slatebg:#DCE5EE; --sagebg:#E1E7D2; --sagehd:#BFCBA5; --ochrebg:#F4E3BC; --peachbg:#F6E0D3;
  --shadow:0 1px 2px rgba(60,45,20,.06),0 6px 18px rgba(60,45,20,.07);
  --on-accent:#FFFFFF;
  color-scheme:light;
"""
DARK = """
  --red-rgb:236,140,104; --blue-rgb:140,196,152; --green-rgb:140,196,152; --amber-rgb:233,185,73;
  --slate-rgb:150,180,214; --terra-rgb:236,140,104; --ochre-rgb:233,185,73;
  --forest:#244A31; --on-forest:#F4EEDF; --forest-hi:#F1C661;
  --ink-rgb:238,231,216;
  --void:#16140F; --paper:#1D1A14; --bench:#221F18; --panel:#2B271F; --panel2:#332E24;
  --rule:#433D31; --rule-soft:#332E25;
  --ink:#EEE7D8; --dim:#B4AA97; --faint:#857B69;
  --code-bg:#1E1B15; --code-line:#28241C; --plate:#F2EADB;
  --slatebg:#1E2833; --sagebg:#212A1E; --sagehd:#3A4A33; --ochrebg:#33291A; --peachbg:#33231C;
  --shadow:0 1px 2px rgba(0,0,0,.45);
  --on-accent:#16140F;
  color-scheme:dark;
"""
THEME_CSS = (":root{%s}\n@media (prefers-color-scheme:dark){:root:not([data-theme=\"light\"]){%s}}\n"
             ":root[data-theme=\"dark\"]{%s}\n") % (LIGHT, DARK, DARK) + r"""
:root{
  --slate:rgb(var(--slate-rgb)); --terra:rgb(var(--terra-rgb)); --ochre:rgb(var(--ochre-rgb));
  --accent-rgb:var(--blue-rgb); --accent:var(--blue);
  --f-d:'Fraunces','Iowan Old Style',Georgia,serif;
  --f-b:'Source Serif 4','Source Serif Pro','Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif;
  --f-m:'IBM Plex Mono','JetBrains Mono',Consolas,'SF Mono',Menlo,monospace;
}
body{font-size:calc(1.03rem*var(--fs))}
.mod.m1,.mod.m2,.mod.m3,.mod.m4{--accent-rgb:var(--blue-rgb);--accent:var(--blue)}
/* top bar: forest logo, ochre reading progress */
#top{border-bottom:0;box-shadow:0 1px 0 var(--rule)}
.brand{font-weight:650;color:var(--blue);font-family:var(--f-d);display:flex;align-items:center;gap:.5rem}
.brand .logo{width:1.75rem;height:1.75rem;border-radius:50%;flex:none;display:block}
.progbar{height:3px} .progbar i{background:var(--ochre)}
#ringp{stroke:var(--ochre)}
/* masthead: terracotta tab, forest band with an ochre underline */
.masthead .kick{display:inline-block;background:var(--terra);color:#fff;padding:.28rem .7rem;border-radius:.4rem;
  font-family:var(--f-m);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;font-weight:600;margin:0 0 .6rem}
.masthead h1{position:relative;background:var(--forest);color:var(--on-forest);font-family:var(--f-d);font-weight:650;letter-spacing:-.01em;
  padding:.6rem .9rem .85rem;border-radius:.7rem;margin:0 0 1.2rem;font-size:clamp(1.7rem,6.5vw,2.5rem)}
.masthead h1::after{content:'';position:absolute;left:.9rem;right:.9rem;bottom:.42rem;height:3px;border-radius:2px;background:var(--ochre)}
.masthead h1 em{font-style:normal;color:var(--forest-hi)}
.hero{border-radius:.8rem}
/* part, sections, topics */
.mod{border-radius:.8rem}
.mh .mt b{font-family:var(--f-d);font-weight:650;color:var(--blue)}
.unit{border-radius:.7rem}
.unit>.uh{background:var(--forest);color:var(--on-forest);border-radius:.7rem}
.unit>.uh h3{font-family:var(--f-d);font-weight:600;color:var(--on-forest)}
.unit>.uh h3 small{color:var(--forest-hi)}
.unit>.uh .star,.unit>.uh .tick{color:var(--on-forest);border-color:rgba(255,255,255,.5)}
.unit.open>.uh{border-radius:.7rem .7rem 0 0}
.tunit{border-radius:.6rem}
.tunit>.th{border-left:5px solid var(--forest);border-radius:.6rem;background:var(--bench)}
.tunit.open>.th{background:rgba(var(--blue-rgb),.09);border-radius:.6rem .6rem 0 0}
.th h4{font-family:var(--f-d);font-weight:600;color:var(--blue)}
h5{display:inline-block;font-family:var(--f-d);font-weight:600;font-size:.98rem;background:var(--forest);color:var(--on-forest);
  padding:.22rem .7rem;border-radius:.35rem}
b.term{color:var(--slate)} b.lab{color:var(--blue)} b.warnm{color:var(--terra)}
/* GATE question: slate panel with a forest rule, option pills */
.wg.exam{border:0;border-left:7px solid var(--forest);background:var(--slatebg);box-shadow:none;border-radius:.6rem}
.wg.exam .wh{background:transparent;border-bottom:1px solid rgba(var(--slate-rgb),.25)}
.wg.exam .wh .tag{color:var(--blue)}
.wg .opt{border-radius:999px}
.wg.exam .opt{background:var(--bench)}
.wg .opt .bub{border-radius:50%}
/* check: white card, terracotta top rule, forest label */
.wg.check{border:1px solid var(--rule);border-top:5px solid var(--terra);border-radius:.6rem;background:var(--bench)}
.wg.check .wh{background:transparent;border-bottom:0}
.wg.check .wh .tag{background:var(--forest);color:var(--on-forest);padding:.12rem .5rem;border-radius:.35rem}
/* See it: sage */
.note.see{border-left:0;background:var(--sagebg);border-radius:.6rem}
.note.see .nh{color:rgb(var(--green-rgb))}
.note.see table.ref th{background:var(--sagehd);color:var(--ink)}
.note.see .tblwrap{background:var(--bench)}
table.ref th{background:var(--forest);color:var(--on-forest)}
/* Just look: pale ochre with an ochre edge */
.note.look{background:var(--ochrebg);border-left:5px solid var(--ochre);border-radius:.6rem}
.note.look .nh{color:rgb(var(--amber-rgb))}
/* rules card: forest frame, numbered rules, an example under each */
.note.card{border:2px solid var(--forest);background:var(--bench);border-radius:.6rem;padding-top:0;overflow:hidden}
.note.card .nh{background:var(--forest);color:var(--on-forest);margin:0 -.85rem .45rem;padding:.42rem .85rem}
.note.card li{margin:.35rem 0}
.note.card li::marker{color:var(--blue);font-weight:700;font-family:var(--f-d)}
.note.card .ex1{display:block;margin-top:.15rem;font-size:.92em;color:var(--dim)}
.note.card .ex1 b{font-family:var(--f-m);font-size:.66rem;letter-spacing:.1em;text-transform:uppercase;color:var(--terra);margin-right:.3rem}
/* practice: pale terracotta panel, forest tab */
.prob{background:var(--peachbg);border:0;border-radius:.6rem}
.prob .ph .tag{background:var(--forest);color:var(--on-forest);padding:.14rem .55rem;border-radius:.35rem}
details.reveal.ans>summary{color:var(--slate)}
details.reveal.sol{border-left:4px solid var(--slate);background:var(--slatebg)}
details.reveal.sol>summary{color:var(--slate)}
.btn.tosol{color:var(--slate);border-color:rgba(var(--slate-rgb),.45);background:rgba(var(--slate-rgb),.08)}
.cue{border-left:4px solid var(--slate);border-radius:.6rem}
.cue .cimg{background:var(--plate)}
.btn{border-radius:.55rem}
.btn.primary{background:var(--forest);color:var(--on-forest)}
#nav button.on{color:var(--blue)} #nav button.on::before{background:var(--ochre)}
.btn,#nav button span,.wg .wh .ttl,.ph b,.set-card h3,.seg button{font-family:var(--f-m)}
"""

EXTRA_CSS = r"""
/* ===== Day 3 boxes and mechanics ===== */
.seerow{display:flex;flex-wrap:wrap;gap:.3rem 1rem;align-items:flex-start}
.seerow+.seerow{margin-top:.45rem;padding-top:.45rem;border-top:1px dashed var(--rule)}
.seep{flex:1 1 9.5rem;min-width:0}
.seep:has(>.dm){flex:0 1 auto;max-width:100%}
.seep>.dm{margin:.3rem 0}
.note.card .mj-w svg{max-width:100%;height:auto}
.note.card ol{padding-left:1.25rem;margin:.3rem 0}
.cue .cimgs{display:flex;flex-direction:column;gap:.35rem;flex:none}
.cue .cimgs .cimg{margin:0}
.rb a,.tbody a,.lead a{color:var(--slate);text-decoration:underline;text-underline-offset:2px}
#nav button[hidden],.modebar,.set-card[hidden],.set-row[hidden],.mintro,.donebar .btn.bm{display:none!important}
.wg.q [data-multigo],.wg.q [data-natgo]{display:none!important}
/* derivations: wide form with a reasons column, stacked form on phones */
.ndm{display:none}
@media (max-width:640px){.wdm{display:none}.ndm{display:block}}
.ndm .rsn,.ndm [class~="rsn"]{fill:var(--dim);color:var(--dim)}
.dm>svg,.mj-w>svg{max-width:100%;height:auto}
/* cue boxes on phones: picture floats left, the text (and its maths) wraps and gets the full width */
@media (max-width:640px){
  .cue{display:block}
  .cue>.cimg,.cue>.cimgs{float:left;width:6.6rem;margin:.1rem .75rem .35rem 0}
  .cue .ctext .dm,.cue .ctext .tblwrap{clear:left}
  .cue::after{content:'';display:block;clear:both}
}
/* sizes: one reading column; pictures and tables never larger than they need to be */
body[data-view="read"].reading-wide main#app{max-width:min(50rem,calc(100vw - 2rem))}
.fig{max-width:min(100%,33rem)}
.fig.diagram img{width:auto;max-width:100%;max-height:22rem}
.fig.photo img{width:auto;max-width:100%;max-height:22rem;margin:0 auto}
.tblwrap{display:block;width:fit-content;max-width:100%}
table.ref{width:auto;min-width:12rem}
.cue{grid-template-columns:min(38%,7.6rem) minmax(0,1fr)}
@media (min-width:900px){.cue{grid-template-columns:9.5rem minmax(0,1fr)}.fig{max-width:32.5rem}}
.wg.exam .tblwrap{display:inline-block;vertical-align:top;margin-right:.6rem}
img,svg{-webkit-touch-callout:none}
/* evaluation, per topic */
.evalbar{margin:1.2rem 0 .4rem;border:2px solid var(--forest);border-top:5px solid var(--ochre);border-radius:.6rem;
  background:var(--bench);padding:.75rem .9rem .9rem}
.evalbar .evh{font-family:var(--f-m);font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;color:var(--blue);font-weight:600}
.evalbar p{margin:.35rem 0 .7rem}
.evalbar .evscore b{font-family:var(--f-d);font-size:1.5rem;color:var(--blue)}
.evalbar .evwarn{color:var(--terra);font-weight:600}
.evalbar .btn{margin-right:.4rem}
.wronglist{margin-top:.8rem;display:flex;flex-direction:column;gap:.55rem}
.wronglist .wl-h{font-family:var(--f-m);font-size:.68rem;letter-spacing:.12em;text-transform:uppercase;color:var(--terra);font-weight:600}
.wrong{border:1px solid rgba(var(--terra-rgb),.55);border-left:5px solid var(--terra);border-radius:.55rem;padding:.5rem .7rem;background:var(--paper)}
.wrong .wq{margin:.15rem 0 .35rem}.wrong .wq p{margin:.2rem 0}
.wrong .wa{display:flex;flex-direction:column;gap:.15rem;font-size:.93em}
.wrong .wa span b{font-family:var(--f-m);font-size:.66rem;letter-spacing:.08em;text-transform:uppercase;margin-right:.35rem}
.wrong .wa .you b{color:var(--terra)} .wrong .wa .key b{color:rgb(var(--green-rgb))}
.wrong .wgo{margin-top:.35rem;font-size:.82rem;padding:.25rem .6rem}
.wrong .wl-lab{font-family:var(--f-m);font-size:.7rem;color:var(--dim)}
.tunit:not(.evald) .wg.q details.reveal,.tunit:not(.evald) details[data-sol],.unit:not(.exev) .wg.exam [data-tosol]{display:none!important}
.tunit:not(.evald):has(details[data-sol])>.tbody>.in::before{content:'The worked solution opens after you evaluate your GATE answer below.';
  display:block;color:var(--dim);font-style:italic;margin:.4rem 0}
.wg.q .opt.sel{border-color:var(--blue);background:rgba(var(--blue-rgb),.12)}
.wg.q .opt.sel .bub{background:var(--forest);border-color:var(--forest);color:var(--on-forest)}
.qmsg.saved{color:var(--dim);font-style:italic}
/* long-press pins */
#pins{position:fixed;right:.5rem;top:calc(var(--toph) + .5rem);z-index:95;display:flex;flex-direction:column;gap:.45rem;align-items:flex-end;pointer-events:none}
.pin{pointer-events:auto;width:min(46vw,17rem);max-height:34vh;overflow:auto;background:var(--bench);border:2px solid var(--forest);
  border-radius:.6rem;box-shadow:0 6px 22px rgba(0,0,0,.22);font-size:.82rem}
.pin.big{width:min(94vw,40rem);max-height:70vh;font-size:.95rem}
.pin .pinh{position:sticky;top:0;display:flex;align-items:center;gap:.3rem;background:var(--forest);color:var(--on-forest);padding:.2rem .35rem .2rem .55rem;z-index:1}
.pin .pinh span{flex:1;font-family:var(--f-m);font-size:.62rem;letter-spacing:.1em;text-transform:uppercase}
.pin .pinh button{border:0;background:rgba(255,255,255,.16);color:var(--on-forest);border-radius:.35rem;width:1.7rem;height:1.5rem;font-size:.85rem;line-height:1}
.pin .pinb{padding:.35rem;cursor:zoom-in}
.pin .pinb img{display:block;max-width:100%;height:auto;margin:0 auto}
.pin .pinb .tblwrap,.pin .pinb .fig{margin:0;max-width:none;width:auto}
.pin .pinb .dm{margin:0}
.pin .pinb .cimg{max-width:9rem;margin:0 auto}
.pressing{outline:3px solid rgba(var(--ochre-rgb),.7);outline-offset:2px;transition:outline-color .2s}
@media (min-width:1100px){#pins{right:1rem}.pin{width:15rem}}
/* calculator: Casio fx-100 style */
#fx{position:fixed;z-index:120;left:50%;transform:translateX(-50%);bottom:calc(var(--navh) + .45rem);width:min(23rem,calc(100vw - .8rem));
  display:none;background:#2E3236;border-radius:1.1rem 1.1rem .9rem .9rem;padding:.55rem .55rem .6rem;box-shadow:0 14px 40px rgba(0,0,0,.4);
  user-select:none;-webkit-user-select:none;touch-action:manipulation;font-family:'IBM Plex Mono',ui-monospace,monospace}
#fx.show{display:block}
@media (min-width:900px){#fx{left:auto;right:1.25rem;transform:none;bottom:1.25rem}}
#fx .fx-top{display:flex;align-items:center;gap:.4rem;color:#C9CDD2;font-size:.62rem;letter-spacing:.12em;padding:0 .2rem .35rem}
#fx .fx-top b{flex:1;font-weight:600}
#fx .fx-top button{border:0;background:#454A50;color:#fff;border-radius:.4rem;padding:.2rem .5rem;font-size:.75rem}
#fx .fx-lcd{background:#C7D2B8;color:#1B2016;border-radius:.45rem;padding:.3rem .55rem .35rem;min-height:4.1rem;box-shadow:inset 0 2px 5px rgba(0,0,0,.35)}
#fx .fx-ind{display:flex;gap:.6rem;font-size:.6rem;min-height:.8rem;font-weight:600}
#fx .fx-ind span{opacity:.18}#fx .fx-ind span.on{opacity:1}
#fx .fx-expr{font-size:.95rem;white-space:nowrap;overflow-x:auto;overflow-y:hidden;min-height:1.3rem;scrollbar-width:none}
#fx .fx-expr::-webkit-scrollbar{display:none}
#fx .fx-expr i{display:inline-block;width:2px;height:1rem;background:#1B2016;vertical-align:-2px;animation:fxb 1s steps(1) infinite}
@keyframes fxb{50%{opacity:0}}
#fx .fx-res{font-size:1.45rem;text-align:right;font-weight:600;min-height:1.8rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#fx .fx-res.err{font-size:1rem}
#fx .fx-fn{display:grid;grid-template-columns:repeat(6,1fr);gap:.32rem .3rem;margin:.55rem 0 .45rem}
#fx .fx-num{display:grid;grid-template-columns:repeat(5,1fr);gap:.36rem}
#fx button.k{position:relative;border:0;border-radius:.45rem;color:#fff;background:#4A4F55;font:inherit;font-size:.78rem;
  padding:.95rem 0 .3rem;line-height:1;box-shadow:0 2px 0 #1F2225}
#fx button.k sup{position:absolute;top:.17rem;left:0;right:0;text-align:center;font-size:.55rem;color:#F0B43C;font-weight:600}
#fx .fx-num button.k{background:#E6E3DA;color:#222;font-size:1.05rem;padding:.75rem 0 .5rem;font-weight:600;box-shadow:0 2px 0 #9C978B}
#fx .fx-num button.k.op{background:#D9D5CA}
#fx .fx-num button.k.del,#fx .fx-num button.k.ac{background:#C2522D;color:#fff;box-shadow:0 2px 0 #7D3019}
#fx .fx-num button.k.eq{background:#1F4D2E;color:#fff;box-shadow:0 2px 0 #0E2615}
#fx button.k.shift{background:#C98F1E;color:#1B1405}
#fx.sh button.k.shift{box-shadow:0 0 0 2px #fff inset}
#fx button.k:active{transform:translateY(1px);box-shadow:none}
#fx .fx-use{display:none}#fx.target .fx-use{display:inline-block}
"""

# ------------------------------------------------------------------ the logo (an icon of the day's theme)
# A forest-green disc with an ochre plane cutting a terracotta ball through its centre (the widest disk),
# and a slate arrow landing on it (every reference lands): "what is promised every time".
ICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<circle cx="32" cy="32" r="32" fill="#1F4D2E"/>
<circle cx="32" cy="34" r="15" fill="#C2522D"/>
<ellipse cx="32" cy="34" rx="21" ry="5.2" fill="#E9B949"/>
<path d="M17 34a15 15 0 0 0 30 0" fill="#C2522D" opacity=".0"/>
<ellipse cx="32" cy="34" rx="15" ry="3.4" fill="#F4D27A"/>
<path d="M14 14 C22 11 30 14 31 23" fill="none" stroke="#DCE5EE" stroke-width="3.2" stroke-linecap="round"/>
<path d="M26.5 20.5 L31.4 25.4 L34.8 19.4" fill="none" stroke="#DCE5EE" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""


def write_icons():
    (OUTDIR / "icon.svg").write_text(ICON_SVG)
    for size, name, pad in ((192, "icon-192.png", 0), (512, "icon-512.png", 0),
                            (192, "icon-maskable-192.png", 1), (512, "icon-maskable-512.png", 1)):
        out = OUTDIR / name
        if pad:
            # maskable: the disc on a full forest square, with the safe zone kept
            subprocess.run(["magick", "-background", "#1F4D2E", "-density", "600", str(OUTDIR / "icon.svg"),
                            "-resize", "%dx%d" % (int(size * .8), int(size * .8)), "-gravity", "center",
                            "-extent", "%dx%d" % (size, size), str(out)], check=True)
        else:
            subprocess.run(["magick", "-background", "none", "-density", "600", str(OUTDIR / "icon.svg"),
                            "-resize", "%dx%d" % (size, size), str(out)], check=True)


# ------------------------------------------------------------------ scripts
# Declarations here come later in the same IIFE as the review's own, so they replace pick(), restoreIn(),
# gradeMulti(), gradeNat(), openCalc() and closeCalc().
DAY_JS = r"""
/* ================= Day reader: evaluate each topic ================= */
function lastTopic(unit){var ts=$$('.tunit',unit);return ts.length?ts[ts.length-1]:null;}
function scopeOf(w){var tu=w.closest('.tunit');if(tu)return tu;var u=w.closest('.unit');return u?lastTopic(u):null;}
function topicKey(tu){var u=tu.closest('.unit');return 'ev-'+u.dataset.s+'-t'+tu.dataset.t;}
function evaluatedT(tu){var r=tu&&S.q[topicKey(tu)];return !!(r&&r.c==='ev');}
function hasKey(w){return !!(w.dataset.key||w.dataset.nat);}
function topicQs(tu){
  var qs=$$('.wg.q',tu).filter(hasKey);
  var u=tu.closest('.unit');
  if(u&&tu===lastTopic(u))qs=$$('.lead .wg.q',u).filter(hasKey).concat(qs);
  return qs;
}
function answerOf(w){var r=S.q[w.id];return r&&r.c?String(r.c):'';}
function isRight(w,c){
  if(w.dataset.nat){var key=num(w.dataset.nat),got=num(c);return isFinite(got)&&Math.abs(got-key)<=Math.max(1e-9,Math.abs(key)*0.005+0.0051);}
  return c.split('').sort().join('')===keyOf(w).split('').sort().join('');
}
function pick(opt){
  var w=opt.closest('.wg');if(!w)return;
  var tu=scopeOf(w);if(tu&&evaluatedT(tu))return;
  var box=opt.closest('.opts');
  if(box.classList.contains('multi'))opt.classList.toggle('sel');
  else $$('.opt',box).forEach(function(o){o.classList.toggle('sel',o===opt);});
  var c=$$('.opt.sel',box).map(function(o){return o.dataset.o;}).join('');
  S.q[w.id]={c:c};save();
  msg(w,c?'Answer saved. It is checked when you evaluate this topic.':'','saved');
  if(tu)evalBar(tu);
}
function gradeMulti(w){}
function gradeNat(w){var inp=$('.nat input',w);if(inp)natSave(w,inp.value);}
function natSave(w,v){
  var tu=scopeOf(w);if(tu&&evaluatedT(tu))return;
  S.q[w.id]={c:String(v||'').trim()};save();
  msg(w,String(v||'').trim()?'Answer saved. It is checked when you evaluate.':'','saved');
  if(tu)evalBar(tu);
}
document.addEventListener('input',function(e){if(e.target.matches('.wg.q .nat input')){natSave(e.target.closest('.wg'),e.target.value);}});
function showNat(w,c){
  var inp=$('.nat input',w),ok=isRight(w,c);
  if(inp){inp.value=c;inp.disabled=true;inp.classList.toggle('ok',ok);inp.classList.toggle('no',!ok);}
  w.classList.add('marked');
  msg(w,ok?'✓ Correct':(c?'✗ Not quite. The answer is '+w.dataset.nat+'.':'✗ Not answered. The answer is '+w.dataset.nat+'.'),ok?'good':'badc');
  score(w,ok);openReveal(w);
}
function restoreIn(root){
  $$('.wg.q',root).forEach(function(w){
    var c=answerOf(w),tu=scopeOf(w),ev=tu&&evaluatedT(tu)&&hasKey(w);
    w.classList.remove('marked');
    $$('.opt',w).forEach(function(o){o.classList.remove('sel','right','wrong','miss');});
    var inp=$('.nat input',w);if(inp){inp.disabled=false;inp.classList.remove('ok','no');inp.value=c;}
    var qm=$('.qmsg',w);if(qm){qm.textContent='';qm.className='qmsg';}
    var sc=$('.wh .sc',w);if(sc){sc.textContent='';sc.className='sc';}
    if(ev){
      if(w.dataset.nat){showNat(w,c);return;}
      grade(w,c?c.split(''):[],true);
      if(!c)msg(w,'✗ Not answered. The answer is '+keyOf(w).split('').map(function(x){return '('+x+')';}).join(' and ')+'.','badc');
      return;
    }
    if(c){$$('.opt',w).forEach(function(o){o.classList.toggle('sel',c.indexOf(o.dataset.o)>=0);});
      msg(w,'Answer saved. It is checked when you evaluate'+(w.classList.contains('exam')?' your GATE answer.':' this topic.'),'saved');}
  });
  $$('.trynew',root).forEach(paintSelf);
  var tus=root.classList&&root.classList.contains('tunit')?[root]:$$('.tunit',root);
  tus.forEach(evalBar);
  var u=root.closest&&root.closest('.unit');if(u)syncExam(u);
}
function syncExam(u){var t=lastTopic(u);u.classList.toggle('exev',!!(t&&evaluatedT(t)));}
function optText(w,letter){var o=$('.opt[data-o="'+letter+'"] .ot',w);return o?o.innerHTML:'';}
function choiceHtml(w,c){
  if(!c)return '<i>not answered</i>';
  if(w.dataset.nat)return esc(c);
  return c.split('').map(function(x){return '('+x+') '+optText(w,x);}).join('; ');
}
function wrongCard(w){
  var c=answerOf(w),key=w.dataset.nat||keyOf(w);
  var stem=$$('.wb>p,.wb>.dm,.wb>.tblwrap',w).slice(0,3).map(function(n){return n.outerHTML;}).join('');
  return '<div class="wrong"><div class="wl-lab">'+esc(label(w))+'</div><div class="wq">'+stem+'</div>'+
    '<div class="wa"><span class="you"><b>Yours</b>'+choiceHtml(w,c)+'</span><span class="key"><b>Answer</b>'+choiceHtml(w,key)+'</span></div>'+
    '<button type="button" class="btn wgo" data-gotoq="'+w.id+'">Go to the question ▴</button></div>';
}
function evalBar(tu){
  if(!tu)return;var inn=$('.tbody>.in',tu);if(!inn)return;
  var qs=topicQs(tu),ev=evaluatedT(tu);
  tu.classList.toggle('evald',ev||!qs.length);
  if(!qs.length)return;
  var isGate=!!$('details[data-sol]',tu);
  var bar=$('.evalbar',inn);
  if(!bar){bar=document.createElement('div');bar.className='evalbar';
    var nx=$('.nexttopic',inn);
    if(isGate){inn.insertBefore(bar,inn.firstChild);}else if(nx)inn.insertBefore(bar,nx);else inn.appendChild(bar);}
  var ans=qs.filter(function(w){return !!answerOf(w);}).length;
  var what=isGate?'your answer to the GATE question at the top of this section':ans+' of '+qs.length+' checks answered in this topic';
  if(!ev){
    bar.innerHTML='<div class="evh">'+(isGate?'Evaluate the GATE question':'Evaluate this topic')+'</div><p>'+
      (isGate?(ans?'Your answer is saved: ':'Not answered yet: ')+what+'.':what+'. The answers open after you evaluate.')+'</p>'+
      '<button type="button" class="btn primary" data-evalt="'+topicKey(tu)+'">'+(isGate?'Evaluate my GATE answer':'Evaluate topic')+'</button>';
  }else{
    var ok=qs.filter(function(w){return isRight(w,answerOf(w));}).length;
    var bad=qs.filter(function(w){return !isRight(w,answerOf(w));});
    bar.innerHTML='<div class="evh">'+(isGate?'GATE question':'Topic score')+'</div><p class="evscore"><b>'+ok+' / '+qs.length+'</b> correct'+
      (ans<qs.length?' · '+(qs.length-ans)+' not answered':'')+'</p>'+
      '<button type="button" class="btn" data-reevalt="'+topicKey(tu)+'">Clear my answers and try again</button>'+
      (bad.length?'<div class="wronglist"><div class="wl-h">'+(bad.length===1?'1 question to look at again':bad.length+' questions to look at again')+'</div>'+
        bad.map(wrongCard).join('')+'</div>':'');
    schedule(bar);
  }
}
function topicByKey(k){var m=k.match(/^ev-(.+)-t(\d+)$/);if(!m)return null;var u=document.getElementById(m[1]);return u?$('.tunit[data-t="'+m[2]+'"]',u):null;}
function evaluateTopic(k,btn){
  var tu=topicByKey(k);if(!tu)return;var qs=topicQs(tu);
  var left=qs.filter(function(w){return !answerOf(w);}).length;
  if(left&&!btn.dataset.sure){btn.dataset.sure='1';btn.textContent='Evaluate anyway';
    var p=document.createElement('p');p.className='evwarn';p.textContent=left+(left===1?' question is':' questions are')+' not answered yet.';
    btn.parentNode.insertBefore(p,btn);return;}
  qs.forEach(function(w){var c=answerOf(w);S.q[w.id]={c:c,ok:isRight(w,c)?1:0};S.lab[w.id]=label(w);});
  S.q[k]={c:'ev',t:Date.now()};
  save(true);var u=tu.closest('.unit');restoreIn($('.ubody>.in',u));paint();
  setTimeout(function(){var b=$('.evalbar',tu);if(b)scrollTo_(b);},40);
}
function retryTopic(k,btn){
  if(!btn.dataset.sure){btn.dataset.sure='1';btn.textContent='Tap again to clear this topic';return;}
  var tu=topicByKey(k);if(!tu)return;
  topicQs(tu).forEach(function(w){S.q[w.id]={c:''};delete S.lab[w.id];});
  S.q[k]={c:''};
  save(true);var u=tu.closest('.unit');restoreIn($('.ubody>.in',u));paint();
}
document.addEventListener('click',function(e){
  var b=e.target.closest('[data-evalt]');if(b){evaluateTopic(b.dataset.evalt,b);return;}
  var r=e.target.closest('[data-reevalt]');if(r){retryTopic(r.dataset.reevalt,r);return;}
  var g=e.target.closest('[data-gotoq]');if(g){var q=document.getElementById(g.dataset.gotoq);if(q){var tu=q.closest('.tunit');
    if(tu&&!tu.classList.contains('open')){tu.classList.add('open');}scrollTo_(q);q.classList.add('pressing');setTimeout(function(){q.classList.remove('pressing');},1400);}return;}
});

/* ================= one topic and one section open at a time ================= */
document.addEventListener('click',function(e){
  var th=e.target.closest('.th');
  if(th){var tu=th.parentNode;if(tu.classList.contains('open')){
      $$('.tunit.open',tu.parentNode).forEach(function(o){if(o!==tu)o.classList.remove('open');});
      syncOpenUI(tu);setTimeout(function(){scrollTo_(tu,true);},30);}return;}
  var uh=e.target.closest('.uh');
  if(uh&&!e.target.closest('.star,.tick')){var u=uh.parentNode;if(u.classList.contains('open')){
      $$('.unit.open').forEach(function(o){if(o!==u)toggle(o,false);});}}
});

/* ================= long-press to pin a figure, table or equation ================= */
var PIN_SEL='.fig:not(.pending),.cue .cimg,.tblwrap,.dm,.pin-me';
var pressT=null,pressEl=null,pressX=0,pressY=0,pressFired=false;
function pinnable(t){if(!t||t.closest('#pins,#fx,#lb,.card3d'))return null;return t.closest(PIN_SEL);}
function pinIt(el){
  var box=$('#pins');if(!box){box=document.createElement('div');box.id='pins';document.body.appendChild(box);}
  var c=el.cloneNode(true);c.removeAttribute('id');
  $$('img[data-i]',c).forEach(function(im){var d=BOOK.imgs[im.dataset.i];if(d)im.src=d;});
  $$('[id]',c).forEach(function(n){n.removeAttribute('id');});
  var kind=el.matches('.tblwrap')?'table':el.matches('.dm')?'equation':'figure';
  var p=document.createElement('div');p.className='pin';
  p.innerHTML='<div class="pinh"><span>pinned '+kind+'</span><button type="button" data-pinbig aria-label="Enlarge">⤢</button>'+
    '<button type="button" data-pinx aria-label="Remove pin">✕</button></div><div class="pinb"></div>';
  $('.pinb',p).appendChild(c);
  box.insertBefore(p,box.firstChild);
  while(box.children.length>3)box.removeChild(box.lastChild);
  toast('Pinned. Tap ✕ on the pin to remove it.');
}
function pressEnd(){clearTimeout(pressT);pressT=null;if(pressEl)pressEl.classList.remove('pressing');pressEl=null;}
document.addEventListener('pointerdown',function(e){
  if(e.button&&e.button!==0)return;var el=pinnable(e.target);if(!el)return;
  pressEl=el;pressX=e.clientX;pressY=e.clientY;pressFired=false;
  setTimeout(function(){if(pressEl===el&&pressT)el.classList.add('pressing');},170);
  pressT=setTimeout(function(){pressFired=true;var x=pressEl;pressEnd();if(x)pinIt(x);if(navigator.vibrate)navigator.vibrate(18);},520);
},{passive:true});
document.addEventListener('pointermove',function(e){if(pressT&&(Math.abs(e.clientX-pressX)>9||Math.abs(e.clientY-pressY)>9))pressEnd();},{passive:true});
['pointerup','pointercancel','scroll'].forEach(function(ev){document.addEventListener(ev,function(){if(pressT)pressEnd();},{passive:true,capture:true});});
document.addEventListener('contextmenu',function(e){var el=pinnable(e.target);if(!el)return;e.preventDefault();
  if(!pressFired){pressEnd();pinIt(el);}pressFired=false;});
document.addEventListener('click',function(e){
  if(pressFired&&pinnable(e.target)){e.preventDefault();e.stopPropagation();pressFired=false;return;}
  var x=e.target.closest('[data-pinx]');if(x){x.closest('.pin').remove();return;}
  var bg=e.target.closest('[data-pinbig]');if(bg){bg.closest('.pin').classList.toggle('big');return;}
  var pb=e.target.closest('.pin .pinb');if(pb){pb.parentNode.classList.toggle('big');e.stopPropagation();return;}
},true);

/* ================= Casio fx-100 style calculator ================= */
var FX={tok:[],shift:false,deg:true,ans:0,res:null,frac:false,target:null};
var FXK={
  'shift':{a:'shift'},'inv':{t:'⁻¹',s:{t:'!'}},'ncr':{t:'C',s:{t:'P'}},'sqrt':{t:'√(',s:{t:'∛('}},
  'sq':{t:'²',s:{t:'³'}},'pow':{t:'^(',s:{t:'ˣ√('}},'log':{t:'log(',s:{t:'10^('}},'ln':{t:'ln(',s:{t:'e^('}},
  'neg':{t:'−'},'sin':{t:'sin(',s:{t:'sin⁻¹('}},'cos':{t:'cos(',s:{t:'cos⁻¹('}},'tan':{t:'tan(',s:{t:'tan⁻¹('}},
  'lp':{t:'('},'rp':{t:')'},'pi':{t:'π',s:{t:'e'}},'fact':{t:'!',s:{t:'%'}},'sd':{a:'sd'},'drg':{a:'drg'},
  'del':{a:'del'},'ac':{a:'ac'},'mul':{t:'×'},'div':{t:'÷'},'add':{t:'+'},'sub':{t:'−'},
  'dot':{t:'.'},'exp':{t:'×10^('},'ansk':{t:'Ans'},'eq':{a:'eq'}
};
function fxPaint(){
  var f=$('#fx');if(!f)return;
  f.classList.toggle('sh',FX.shift);f.classList.toggle('target',!!(FX.target&&document.body.contains(FX.target)&&FX.res!=null));
  $('#fx-ind-s').classList.toggle('on',FX.shift);$('#fx-ind-d').classList.toggle('on',FX.deg);$('#fx-ind-r').classList.toggle('on',!FX.deg);
  $('#fx-ind-f').classList.toggle('on',FX.frac);
  var ex=$('#fx-expr');ex.innerHTML=esc(FX.tok.join(''))+'<i></i>';ex.scrollLeft=ex.scrollWidth;
  var r=$('#fx-res');
  if(FX.res==null){r.textContent=FX.err||'';r.classList.toggle('err',!!FX.err);}
  else{r.classList.remove('err');r.textContent=FX.frac?fxFrac(FX.res):fxFmt(FX.res);}
}
function fxFmt(v){if(!isFinite(v))return 'Math ERROR';if(v===0)return '0';var a=Math.abs(v);
  if(a>=1e10||a<1e-9){return v.toExponential(9).replace(/\.?0+e/,'e').replace('e','×10^');}
  return String(+v.toPrecision(10));}
function fxFrac(v){if(!isFinite(v))return 'Math ERROR';if(Number.isInteger(v))return String(v);
  var s=v<0?-1:1,x=Math.abs(v),h1=1,h0=0,k1=0,k0=1,b=x;
  for(var i=0;i<30;i++){var a=Math.floor(b),h2=a*h1+h0,k2=a*k1+k0;h0=h1;h1=h2;k0=k1;k1=k2;
    if(Math.abs(x-h1/k1)<1e-10*Math.max(1,x)||k1>1e6)break;b=1/(b-a);}
  if(k1>1e6||Math.abs(x-h1/k1)>1e-9*Math.max(1,x))return fxFmt(v);
  var w=Math.floor(h1/k1);return (s<0?'−':'')+(k1===1?h1:h1+'⁄'+k1);}
function fxEval(src){
  var s=src.replace(/×10\^\(/g,'E(').replace(/sin⁻¹\(/g,'A(').replace(/cos⁻¹\(/g,'B(').replace(/tan⁻¹\(/g,'T(')
    .replace(/ˣ√\(/g,'R(').replace(/10\^\(/g,'X(').replace(/e\^\(/g,'Y(').replace(/∛\(/g,'Q(').replace(/√\(/g,'S(')
    .replace(/log\(/g,'L(').replace(/ln\(/g,'N(').replace(/sin\(/g,'s(').replace(/cos\(/g,'c(').replace(/tan\(/g,'t(')
    .replace(/Ans/g,'@').replace(/⁻¹/g,'~').replace(/×/g,'*').replace(/÷/g,'/').replace(/−/g,'-');
  var i=0,ang=FX.deg?Math.PI/180:1;
  function peek(){return s[i];}
  function fact(n){if(n<0||!Number.isInteger(n)||n>170)throw 0;var r=1;for(var k=2;k<=n;k++)r*=k;return r;}
  function prim(){
    var ch=peek();
    if(ch==='('){i++;var v=expr();if(peek()===')')i++;return v;}
    if(ch==='-'){i++;return -power();}
    if(ch==='+'){i++;return power();}
    if(/[0-9.]/.test(ch||'')){var j=i;while(/[0-9.]/.test(s[i]||''))i++;var t=s.slice(j,i);if((t.match(/\./g)||[]).length>1)throw 0;return parseFloat(t);}
    if(ch==='π'){i++;return Math.PI;} if(ch==='e'){i++;return Math.E;} if(ch==='@'){i++;return FX.ans;}
    var fns={s:function(x){return Math.sin(x*ang);},c:function(x){return Math.cos(x*ang);},t:function(x){return Math.tan(x*ang);},
      A:function(x){return Math.asin(x)/ang;},B:function(x){return Math.acos(x)/ang;},T:function(x){return Math.atan(x)/ang;},
      S:Math.sqrt,Q:Math.cbrt,L:Math.log10,N:Math.log,X:function(x){return Math.pow(10,x);},Y:Math.exp};
    if(fns[ch]){i++;if(peek()==='(')i++;var a=expr();if(peek()===')')i++;var r=fns[ch](a);return r;}
    if(ch==='R'){throw 0;}
    throw 0;
  }
  function post(){var v=prim();
    for(;;){var ch=peek();
      if(ch==='²'){i++;v=v*v;}else if(ch==='³'){i++;v=v*v*v;}else if(ch==='~'){i++;v=1/v;}
      else if(ch==='!'){i++;v=fact(v);}else if(ch==='%'){i++;v=v/100;}
      else if(ch==='E'){i++;if(peek()==='(')i++;var e=expr();if(peek()===')')i++;v=v*Math.pow(10,e);}
      else break;}
    return v;}
  function power(){var b=post();
    if(peek()==='^'){i++;if(peek()==='(')i++;var e=expr();if(peek()===')')i++;return Math.pow(b,e);}
    if(peek()==='R'){i++;if(peek()==='(')i++;var x=expr();if(peek()===')')i++;return Math.pow(x,1/b);}
    return b;}
  function implicit(){var v=power();
    while(i<s.length&&/[0-9.(πe@sctABTSQLNXY]/.test(peek())){v*=power();}
    return v;}
  function perm(){var v=implicit();
    while(peek()==='C'||peek()==='P'){var op=s[i++],k=implicit();
      if(!Number.isInteger(v)||!Number.isInteger(k)||k<0||k>v)throw 0;
      v=op==='C'?fact(v)/(fact(k)*fact(v-k)):fact(v)/fact(v-k);}
    return v;}
  function term(){var v=perm();
    while(peek()==='*'||peek()==='/'){var op=s[i++],r=perm();v=op==='*'?v*r:v/r;}
    return v;}
  function expr(){var v=term();
    while(peek()==='+'||peek()==='-'){var op=s[i++],r=term();v=op==='+'?v+r:v-r;}
    return v;}
  var v=expr();if(i<s.length)throw 0;if(!isFinite(v))throw 0;return v;
}
function fxPress(id){
  var k=FXK[id];if(!k)return;
  if(k.a==='shift'){FX.shift=!FX.shift;fxPaint();return;}
  var useShift=FX.shift&&k.s;FX.shift=false;
  if(k.a==='ac'){FX.tok=[];FX.res=null;FX.err='';FX.frac=false;fxPaint();return;}
  if(k.a==='del'){FX.tok.pop();fxPaint();return;}
  if(k.a==='drg'){FX.deg=!FX.deg;fxPaint();return;}
  if(k.a==='sd'){if(FX.res!=null){FX.frac=!FX.frac;}fxPaint();return;}
  if(k.a==='eq'){
    if(!FX.tok.length){fxPaint();return;}
    try{var v=fxEval(FX.tok.join(''));FX.res=v;FX.ans=v;FX.err='';FX.frac=false;FX.done=true;}
    catch(e){FX.res=null;FX.err='Syntax ERROR';}
    fxPaint();return;}
  var t=(useShift?k.s.t:k.t);
  if(FX.done){FX.done=false;if(/^[+×÷^²³⁻¹!%−]|^C$|^P$|^×10/.test(t))FX.tok=['Ans'];else FX.tok=[];}
  FX.tok.push(t);fxPaint();
}
function fxBuild(){
  if($('#fx'))return;
  var fn=[['shift','SHIFT',''],['inv','x⁻¹','x!'],['ncr','nCr','nPr'],['sqrt','√','∛'],['sq','x²','x³'],['pow','xʸ','ˣ√'],
          ['log','log','10ˣ'],['ln','ln','eˣ'],['neg','(−)',''],['sin','sin','sin⁻¹'],['cos','cos','cos⁻¹'],['tan','tan','tan⁻¹'],
          ['lp','(',''],['rp',')',''],['pi','π','e'],['fact','n!','%'],['sd','S⇔D',''],['drg','DRG','']];
  var nm=[['7','7'],['8','8'],['9','9'],['del','DEL'],['ac','AC'],['4','4'],['5','5'],['6','6'],['mul','×'],['div','÷'],
          ['1','1'],['2','2'],['3','3'],['add','+'],['sub','−'],['0','0'],['dot','.'],['exp','×10ˣ'],['ansk','Ans'],['eq','=']];
  for(var d=0;d<10;d++)FXK[String(d)]={t:String(d)};
  var h='<div class="fx-top"><b>fx-100 · scientific</b><button type="button" class="fx-use" id="fx-use">Use in answer</button>'+
    '<button type="button" id="fx-x" aria-label="Close calculator">✕</button></div>'+
    '<div class="fx-lcd" aria-live="polite"><div class="fx-ind"><span id="fx-ind-s">S</span><span id="fx-ind-d">D</span><span id="fx-ind-r">R</span><span id="fx-ind-f">a/b</span></div>'+
    '<div class="fx-expr" id="fx-expr"></div><div class="fx-res" id="fx-res"></div></div><div class="fx-fn">'+
    fn.map(function(k){return '<button type="button" class="k'+(k[0]==='shift'?' shift':'')+'" data-fx="'+k[0]+'">'+(k[2]?'<sup>'+k[2]+'</sup>':'')+k[1]+'</button>';}).join('')+
    '</div><div class="fx-num">'+
    nm.map(function(k){var c=/^[0-9]$|^dot$/.test(k[0])?'':k[0]==='del'?' del':k[0]==='ac'?' ac':k[0]==='eq'?' eq':' op';
      return '<button type="button" class="k'+c+'" data-fx="'+k[0]+'">'+k[1]+'</button>';}).join('')+'</div>';
  var f=document.createElement('div');f.id='fx';f.setAttribute('role','dialog');f.setAttribute('aria-label','Scientific calculator');f.innerHTML=h;
  document.body.appendChild(f);
  f.addEventListener('pointerdown',function(e){var b=e.target.closest('button');if(b)e.preventDefault();});
  f.addEventListener('click',function(e){
    var b=e.target.closest('[data-fx]');if(b){fxPress(b.dataset.fx);return;}
    if(e.target.closest('#fx-x')){closeCalc();return;}
    if(e.target.closest('#fx-use')){if(FX.target&&FX.res!=null){FX.target.value=fxFmt(FX.res).replace('×10^','e');
      FX.target.dispatchEvent(new Event('input',{bubbles:true}));toast('Put into your answer');}return;}
  });
}
function openCalc(target){
  fxBuild();FX.target=target||null;
  if(document.activeElement&&document.activeElement.blur)document.activeElement.blur();
  $('#fx').classList.add('show');if($('#calcbtn'))$('#calcbtn').classList.add('on');fxPaint();
}
function closeCalc(){var f=$('#fx');if(f)f.classList.remove('show');if($('#calcbtn'))$('#calcbtn').classList.remove('on');}
document.addEventListener('keydown',function(e){
  var f=$('#fx');if(!f||!f.classList.contains('show'))return;
  if(e.target.matches&&e.target.matches('input,textarea'))return;
  var m={'Enter':'eq','=':'eq','Backspace':'del','Delete':'ac','+':'add','-':'sub','*':'mul','/':'div','.':'dot','(':'lp',')':'rp','^':'pow','!':'fact','p':'pi'};
  var id=/^[0-9]$/.test(e.key)?e.key:m[e.key];
  if(id){e.preventDefault();fxPress(id);}
});

"""


def patch_page():
    """Point the review page template at this day: brand and logo, headline, storage, sync path, theme,
    the Day 3 scripts; no OMR practice tab, no study-mode and topic settings, no old calculator."""
    old_fonts = re.search(r'href="(https://fonts\.googleapis\.com/css2[^"]*)"', BRH.TEMPLATE)[1]
    old_calc = re.search(r'<div id="calc-dock".*?\n</div>\n(?=<div id="lb")', BRH.TEMPLATE, re.S)[0]
    logo = '<img class="logo" src="icon.svg" alt="" width="28" height="28">'
    reps = [
        (BRH.TEMPLATE, "TEMPLATE", [
            ("localStorage.getItem('w2rev_v1'", "localStorage.getItem('%s'" % STORE_KEY),
            ("<h1>Week 2 <em>Review</em></h1>",
             '<p class="kick">GATE DA · today</p><h1>Week 3 · <em>Day 3</em></h1>'),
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
        ]),
    ]
    for src, name, pairs in reps:
        for a, b in pairs:
            if src.count(a) != 1:
                sys.exit("%s: expected one '%s', found %d" % (name, a[:50], src.count(a)))
            src = src.replace(a, b)
        setattr(BRH, name, src)
    BRH.CSS = BRH.CSS + THEME_CSS + EXTRA_CSS
    # the review page links a favicon? keep the day's own
    BRH.TEMPLATE = BRH.TEMPLATE.replace('<link rel="manifest" href="manifest.webmanifest">',
                                        '<link rel="manifest" href="manifest.webmanifest">\n<link rel="icon" href="icon.svg" type="image/svg+xml">', 1)


MANIFEST = """{
  "id": "%(scope)s",
  "name": "GATE Today · Week 3 Day 3",
  "short_name": "GATE Today",
  "description": "Interactive GATE DA reading for Week 3, Day 3: foreign keys, relational division, differentiable combinations, a ball cut by a subspace.",
  "start_url": "%(scope)s",
  "scope": "%(scope)s",
  "display": "standalone",
  "background_color": "#F4ECDF",
  "theme_color": "#1F4D2E",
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
    sw = (REVIEW / "sw.js").read_text()
    for a, b in (("Week 2 Review app shell service worker (scoped to /review/gate/)",
                  "GATE Today app shell service worker (scoped to %s)" % SCOPE),
                 ("var VERSION = 'w2rev-gate-v3';", "var VERSION = '%s';" % SW_VERSION),
                 ("k.indexOf('w2rev-gate-') === 0", "k.indexOf('gate-today-') === 0")):
        if sw.count(a) != 1:
            sys.exit("sw.js: expected one '%s'" % a)
        sw = sw.replace(a, b)
    (OUTDIR / "sw.js").write_text(sw)
    write_icons()


def main():
    OUTDIR.mkdir(exist_ok=True)
    SOURCES[DAYNAME], total = day_source()
    BR.parse_source = parse_source
    BRH.HERE = DAY
    BRH.OUT = OUTDIR / "index.html"
    BRH.BRAND = BRAND
    BRH.PARTS = [DAYNAME]
    BRH.Book = DayBook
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
    print("checks in the readings:", total)


if __name__ == "__main__":
    main()
