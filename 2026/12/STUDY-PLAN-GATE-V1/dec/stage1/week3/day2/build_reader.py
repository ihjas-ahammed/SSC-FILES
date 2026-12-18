"""Build reader/index.html: the interactive phone edition of Week 3, Day 2 (served at /gate/today/).

Same text as day2_textbook.pdf: the four readings (z-score.md, select-join.md, seams.md, halving.md)
and index.md are translated into the Week 2 review dialect, then rendered by
../../week2-review/build_review_html.py, so the page has the same design and mechanics as /review/gate/:
accordion topics, tappable checks with their answers, cue cards, stars, progress, themes, offline maths.

Day 2 dialect -> review dialect:
  ## Previous-year question        :::exam (key from the GATE answer key in index.md)
  > [check N]                      :::check, followed by :::ans with answer N from "#### Check answers"
  > [look] / [see] / [card] Title  :::look / :::see / :::card   (see: parts split by <-> and <==>)
  ![..](assets/term-cues/x.jpg)    :::cue around the paragraph that defines the term
  ![..](assets/x.png)              assets/x.pdf when the TikZ PDF exists
  ## Practice                      one :::prob per problem
  !!text!!                         coral mark
Run: python3 build_reader.py      (writes reader/index.html, manifest, service worker and icons)
"""
import re
import shutil
import sys
from pathlib import Path

DAY = Path(__file__).resolve().parent
REVIEW = DAY.parent.parent / "week2-review"
OUTDIR = DAY / "reader"
sys.path.insert(0, str(REVIEW))

import build_review as BR          # noqa: E402
import build_review_html as BRH    # noqa: E402

# (file, course, GATE question, paper page) in book order, as in build_textbooks.py and index.md
LESSONS = (
    ("z-score", "Database Management & Warehousing", "GATE DA 2024 · Q.27", 17),
    ("select-join", "Database Management & Warehousing", "GATE DA 2025 · Q.17", 12),
    ("seams", "Calculus & Optimization", "GATE DA 2024 · Q.37", 22),
    ("halving", "Programming, Data Structures & Algorithms", "GATE DA 2024 · Q.40", 25),
)
BRAND = "Week 3 · Day 2"
STORE_KEY = "gate_w3d2_v1"
CLOUD_PATH = "gate_week3_day2"
SCOPE = "/gate/today/"


# ------------------------------------------------------------------ index.md
def h2_chunks(text):
    """{h2 title: [lines]} plus '' for the lines before the first ##."""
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
    """[(head, letter, body)] from '## GATE answer key', in lesson order."""
    keys = []
    for line in INDEX["GATE answer key"]:
        m = re.match(r"- \*\*(.+?)\*\*\s*(.*)$", line)
        if m:
            letter = re.search(r"·\s*([A-D])\b", m[1])[1]
            keys.append((m[1].rstrip("."), letter, m[2]))
    if len(keys) != len(LESSONS):
        sys.exit("index.md: expected %d answer keys, found %d" % (len(LESSONS), len(keys)))
    return keys


# ------------------------------------------------------------------ one reading
def check_answers(lines):
    """Pull out every '#### Check answers' block; return (other lines, {n: answer text})."""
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
    """A TikZ diagram compiled to assets/<name>.pdf is sharper than its PNG preview."""
    if src.startswith("assets/") and src.endswith(".png") and (DAY / src[:-4]).with_suffix(".pdf").exists():
        return src[:-4] + ".pdf"
    return src


def quote_box(body, answers, seen):
    """body: the lines of one '>' block without the '> '. Returns review-dialect lines."""
    tag = re.match(r"\[(check (\d+)|look|see|card)\]\s*(.*)", body[0])
    if not tag:
        return [l for l in body]          # a plain quotation: keep the text
    rest = body[1:]
    if tag[2]:
        n = int(tag[2])
        seen.append(n)
        if n not in answers:
            sys.exit("check %d has no answer" % n)
        return [":::check"] + rest + [":::", "", ":::ans Check", answers[n], ":::"]
    kind = tag[1]
    out = [":::%s %s" % (kind, tag[3].strip())]
    for l in rest:
        if l.strip() in ("<->", "<==>"):
            out += ["", l.strip(), ""]
        else:
            out.append(l)
    return out + [":::"]


def practice(lines):
    """'1. text' with '   a) part' lines -> one :::prob per problem."""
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
            else:
                probs[-1][-1] += " " + s
    if len(probs) != 4:
        sys.exit("expected 4 practice problems, found %d" % len(probs))
    out = []
    for k, p in enumerate(probs, 1):
        out += [":::prob Practice %d" % k, p[0]]
        for part in p[1:]:
            out += ["", part]
        out += [":::", ""]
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
                out += practice(lines[i + 1:j])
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
    if where == "exam":
        out.append(":::")
    if seen != list(range(1, len(seen) + 1)) or sorted(answers) != seen:
        sys.exit("%s: checks %s do not match the answers %s" % (name, seen, sorted(answers)))
    head, letter, body = key
    body = re.sub(r"\s*\[Official[^\]]*\]\([^)]*\)", "", body).strip()
    out += ["", "### GATE answer key", ":::solution %s" % head, body, "", "Answer **(%s)**." % letter, ":::", ""]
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
    """A term-cue image becomes a cue box around the nearest paragraph above it that defines a term
    (with the display maths right after that paragraph). It never reaches past a topic, a check or another cue."""
    out = []
    for it in items:
        if it[0] == "box":
            kind, args, sub = it[1]
            it = ("box", (kind, args, make_cues(sub)))
        if it[0] == "image" and it[1][2] == "cue":
            alt, path, _ = it[1]
            if out and out[-1][0] == "box" and out[-1][1][0] == "cue":
                # two terms defined in one paragraph (floor and ceiling): one box, one card per image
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
            cue = ("box", ("cue", "%s|%s" % (path, alt), out[k:end]))
            out[k:end] = [cue]
            continue
        out.append(it)
    return out


# ------------------------------------------------------------------ sources for the review parser
def day_source():
    keys = answer_keys()
    pre = INDEX[""]
    theme = next(l for l in pre if l.startswith("**Theme**"))
    intro = [l for l in pre if l.strip() and not l.startswith(("# ", "**Theme**"))]
    why = INDEX["Why these questions are together"]
    cut = next((k for k, l in enumerate(why) if l.startswith("**Week 3 quota")), len(why))
    lines = ["# %s {tab=WEEK 3 · DAY 2}" % theme.split("·", 1)[1].strip(), ""] + intro + [""]
    lines += ["### Why these questions are together"] + why[:cut] + [""]
    total = 0
    for (name, course, q, page), key in zip(LESSONS, keys):
        body, n = reading(name, course, q, page, key)
        lines += body + [""]
        total += n
    return "\n".join(lines), total


def guide_source():
    why = INDEX["Why these questions are together"]
    cut = next((k for k, l in enumerate(why) if l.startswith("**Week 3 quota")), len(why))
    checklist = INDEX["Study checklist and page map"]
    where = next((k for k, l in enumerate(checklist) if l.startswith("**Where to find")), len(checklist))
    keyl = [l for l in INDEX["GATE answer key"]]
    edits = [l for l in INDEX["Editions"] if "task.md" not in l]
    lines = ["# Plan, page map and editions {tab=GUIDE}", "",
             "## Study checklist and page map {disc=Plan}", "",
             "### Week 3 quota and today's choices"] + why[cut:] + [""]
    lines += ["### Page map"] + checklist[:where] + [""]
    lines += ["### GATE answer key"] + keyl + [""]
    lines += ["### Editions", "Both printed editions hold the same text as this page."] + edits + [""] + checklist[where:]
    return "\n".join(lines)


SOURCES = {}


def parse_source(name):
    """Replacement for build_review.parse_source: same output, from the translated Day 2 text."""
    src = SOURCES[name]
    tmp = OUTDIR / ".src"
    tmp.mkdir(parents=True, exist_ok=True)
    (tmp / f"{name}.md").write_text(src)          # kept for inspection; ignored by git and hosting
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
    if url.endswith(".pdf") and not url.startswith("http"):
        return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, text)
    if url.startswith("http"):
        return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, text)
    return text                                   # links to other notes in the repo are plain text here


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


EXTRA_CSS = r"""
/* Week 3 Day 2 boxes */
.note.see{border-left-color:var(--green);background:rgba(var(--green-rgb),.07)}
.note.see .nh{color:var(--green)}
.seerow{display:flex;flex-wrap:wrap;gap:.3rem 1rem;align-items:flex-start}
.seerow+.seerow{margin-top:.45rem;padding-top:.45rem;border-top:1px dashed var(--rule)}
.seep{flex:1 1 9.5rem;min-width:0}
.seep:has(>.dm){flex:0 1 auto;max-width:100%}
.seep>.dm{margin:.3rem 0}
.note.card .mj-w svg{max-width:100%;height:auto}
.note.card{border:1px solid rgba(var(--blue-rgb,46,84,140),.45);border-left:3px solid var(--blue);background:var(--paper)}
.note.card .nh{color:var(--blue)}
.note.card ol{padding-left:1.2rem;margin:.3rem 0}
b.warnm{color:var(--red)}
.cue .cimgs{display:flex;flex-direction:column;gap:.35rem;flex:none}
.cue .cimgs .cimg{margin:0}
.rb a,.tbody a,.lead a{color:var(--blue);text-decoration:underline;text-underline-offset:2px}
#nav button[hidden],.modebar,.set-card[hidden]{display:none!important}
"""

# The Day 2 identity, from textbook-designs/interior-single.png and interior-two-column.png:
# pale cool-grey page, plum title bars, sky-blue terms and question panels, tangerine checks and rules,
# olive top rule and labels, sage "See it" panels, peach "Just look", plum-framed rules card, lavender practice.
# Libertinus Serif body, Inter headings, Inconsolata labels and code (as in the printed editions).
# The review tokens are reused: --blue is plum, --red and --amber are tangerine, --green is olive.
FONTS = ("https://fonts.googleapis.com/css2?family=Inconsolata:wght@400;600"
         "&family=Inter:wght@500;600;700&family=Libertinus+Serif:ital,wght@0,400;0,600;1,400&display=swap")
LIGHT_BAR, DARK_BAR = "#F3F6FA", "#15131B"
THEME_CSS = r"""
/* ===== Week 3 Day 2 theme ===== */
:root{
  --red-rgb:214,98,22; --blue-rgb:91,31,94; --green-rgb:110,139,42; --amber-rgb:222,108,24;
  --sky-rgb:31,95,176; --tang-rgb:246,111,20; --plum:#5E1555; --on-plum:#FFFFFF; --plum-hi:#FFB27A;
  --ink-rgb:31,29,38;
  --void:#F3F6FA; --paper:#FAFBFD; --bench:#FFFFFF; --panel:#E8EDF5; --panel2:#DDE4EF;
  --rule:#C9CBD6; --rule-soft:#E0E4ED;
  --ink:#1F1D26; --dim:#5C6170; --faint:#8A8F9A;
  --code-bg:#F3F5F9; --code-line:#E9EDF4; --plate:#F3F6FA;
  --skybg:#E1EDFC; --sagebg:#E3EAD0; --sagehd:#C9D19C; --peachbg:#FDE6CC; --lavbg:#ECE2F2;
  --shadow:0 1px 2px rgba(40,30,60,.05),0 6px 18px rgba(40,30,60,.06);
  --on-accent:#FFFFFF;
  color-scheme:light;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --red-rgb:246,150,84; --blue-rgb:214,158,218; --green-rgb:176,200,98; --amber-rgb:246,150,84;
    --sky-rgb:126,178,240; --tang-rgb:246,140,60; --plum:#5A2556; --on-plum:#FBEFFA; --plum-hi:#FFB27A;
    --ink-rgb:236,234,242;
    --void:#15131B; --paper:#1B1922; --bench:#201E29; --panel:#292633; --panel2:#2F2B3A;
    --rule:#3B3747; --rule-soft:#2C2936;
    --ink:#ECEAF2; --dim:#ADA8BA; --faint:#7C7789;
    --code-bg:#1C1A23; --code-line:#25222E; --plate:#EEF1F6;
    --skybg:#1D2738; --sagebg:#232A1C; --sagehd:#3A4426; --peachbg:#33251A; --lavbg:#2A2133;
    --shadow:0 1px 2px rgba(0,0,0,.45);
    --on-accent:#15131B;
    color-scheme:dark;
  }
}
:root[data-theme="dark"]{
  --red-rgb:246,150,84; --blue-rgb:214,158,218; --green-rgb:176,200,98; --amber-rgb:246,150,84;
  --sky-rgb:126,178,240; --tang-rgb:246,140,60; --plum:#5A2556; --on-plum:#FBEFFA; --plum-hi:#FFB27A;
  --ink-rgb:236,234,242;
  --void:#15131B; --paper:#1B1922; --bench:#201E29; --panel:#292633; --panel2:#2F2B3A;
  --rule:#3B3747; --rule-soft:#2C2936;
  --ink:#ECEAF2; --dim:#ADA8BA; --faint:#7C7789;
  --code-bg:#1C1A23; --code-line:#25222E; --plate:#EEF1F6;
  --skybg:#1D2738; --sagebg:#232A1C; --sagehd:#3A4426; --peachbg:#33251A; --lavbg:#2A2133;
  --shadow:0 1px 2px rgba(0,0,0,.45);
  --on-accent:#15131B;
  color-scheme:dark;
}
:root{
  --sky:rgb(var(--sky-rgb)); --tang:rgb(var(--tang-rgb));
  --accent-rgb:var(--blue-rgb); --accent:var(--blue);
  --f-d:'Inter',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;
  --f-b:'Libertinus Serif','Linux Libertine','Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif;
  --f-m:'Inconsolata','JetBrains Mono',Consolas,'SF Mono',Menlo,monospace;
}
body{font-size:calc(1.04rem*var(--fs))}
.mod.m1,.mod.m2,.mod.m3,.mod.m4{--accent-rgb:var(--blue-rgb);--accent:var(--blue)}
.mod.m2{--accent-rgb:var(--green-rgb);--accent:var(--green)}
/* header: olive rule over the bar, tangerine reading progress */
#top{border-bottom:0;box-shadow:inset 0 3px 0 rgb(var(--green-rgb)),0 1px 0 var(--rule)}
.brand{font-weight:700;color:var(--blue)}
.progbar{height:3px} .progbar i{background:var(--tang)}
#ringp{stroke:var(--tang)}
/* masthead: tangerine tab, plum title bar, tangerine rule */
.masthead .kick{display:inline-block;background:var(--tang);color:#fff;padding:.28rem .6rem;border-radius:2px;letter-spacing:.16em;font-weight:600}
.masthead h1{position:relative;background:var(--plum);color:var(--on-plum);font-weight:700;letter-spacing:-.01em;
  padding:.55rem .8rem .6rem;border-radius:3px;margin:0 0 1.3rem;font-size:clamp(1.8rem,7vw,2.6rem)}
.masthead h1::after{content:'';position:absolute;left:0;right:0;bottom:-.6rem;height:3px;background:var(--tang)}
.masthead h1 em{font-style:normal;color:var(--plum-hi)}
.hero{border-radius:.6rem}
/* parts, sections, topics */
.mod{border-radius:.7rem;border-top:3px solid rgb(var(--green-rgb))}
.mh{border-radius:.7rem}
.mh .mt b{font-weight:700;color:var(--blue)}
.unit{border-radius:.6rem}
.unit>.uh{border-left:5px solid var(--plum);border-radius:.6rem}
.unit.open>.uh{background:var(--plum);color:var(--on-plum);border-radius:.6rem .6rem 0 0}
.unit.open>.uh h3 small{color:var(--plum-hi)}
.unit.open>.uh .star,.unit.open>.uh .tick{color:var(--on-plum);border-color:rgba(255,255,255,.55)}
.uh h3{font-family:var(--f-d);font-weight:600}
.tunit{border-radius:.5rem}
.tunit>.th{border-left:4px solid var(--plum);border-radius:.5rem}
.tunit.open>.th{background:rgba(var(--blue-rgb),.08);border-radius:.5rem .5rem 0 0}
.th h4{font-family:var(--f-d);font-weight:600;color:var(--blue)}
h5{display:inline-block;font-family:var(--f-d);font-weight:600;font-size:.98rem;background:var(--plum);color:var(--on-plum);
  padding:.22rem .65rem;border-radius:2px}
b.term{color:var(--sky)} b.lab{color:var(--blue)} b.warnm{color:var(--tang)}
/* GATE question: sky panel with a plum bar and square boxes */
.wg.exam{border:0;border-left:7px solid var(--plum);background:var(--skybg);box-shadow:none;border-radius:.2rem}
.wg.exam .wh{background:transparent;border-bottom:1px solid rgba(var(--sky-rgb),.25)}
.wg.exam .wh .tag{color:var(--blue)}
.wg.exam .opt{background:var(--bench)}
.wg.exam .opt .bub,.wg.check .opt .bub{border-radius:3px}
/* check: white, tangerine top rule, olive label */
.wg.check{border:1px solid var(--rule);border-top:4px solid var(--tang);border-radius:.2rem;background:var(--bench)}
.wg.check .wh{background:transparent;border-bottom:0}
.wg.check .wh .tag{background:rgb(var(--green-rgb));color:#fff;padding:.12rem .45rem;border-radius:2px}
/* See it: sage panel, sage table heads */
.note.see{border-left:0;background:var(--sagebg);border-radius:.2rem}
.note.see .nh{color:rgb(var(--green-rgb))}
.note.see table.ref th{background:var(--sagehd);color:var(--ink)}
.note.see .tblwrap{background:var(--bench)}
/* tables elsewhere: plum heads, as in the two-column layout */
table.ref th{background:var(--plum);color:var(--on-plum)}
/* Just look: peach panel, tangerine edge */
.note.look{background:var(--peachbg);border-left:5px solid var(--tang);border-radius:.2rem}
.note.look .nh{color:rgb(var(--red-rgb))}
/* rules card: plum frame, plum title bar, plum numbers */
.note.card{border:2px solid var(--plum);background:var(--bench);border-radius:.2rem;padding-top:0}
.note.card .nh{background:var(--plum);color:var(--on-plum);margin:0 -.85rem .45rem;padding:.4rem .85rem}
.note.card li::marker{color:var(--blue);font-weight:700;font-family:var(--f-d)}
/* practice: lavender panel, plum tab */
.prob{background:var(--lavbg);border:0;border-radius:.2rem}
.prob .ph .tag{background:var(--plum);color:var(--on-plum);padding:.14rem .5rem;border-radius:2px}
/* answers and solutions: sky-blue panel with a blue label */
details.reveal.ans>summary{color:var(--sky)}
details.reveal.sol{border-left:4px solid var(--sky);background:var(--skybg)}
details.reveal.sol>summary{color:var(--sky)}
.btn.tosol{color:var(--sky);border-color:rgba(var(--sky-rgb),.45);background:rgba(var(--sky-rgb),.08)}
.cue{border-left:4px solid var(--sky)}
.cue .cimg{background:var(--plate)}
.btn.primary{background:var(--plum);color:var(--on-plum)}
#nav button.on{color:var(--blue)} #nav button.on::before{background:var(--tang)}
.btn,#nav button span,.wg .wh .ttl,.ph b,.set-card h3,.seg button{font-family:var(--f-d)}
/* evaluate at the end of a section */
.evalbar{margin:1.4rem 0 .4rem;border:2px solid var(--plum);border-top:5px solid var(--tang);border-radius:.25rem;
  background:var(--bench);padding:.7rem .9rem .85rem}
.evalbar .evh{font-family:var(--f-m);font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;color:var(--blue);font-weight:600}
.evalbar p{margin:.35rem 0 .7rem}
.evalbar .evscore b{font-family:var(--f-d);font-size:1.5rem;color:var(--blue)}
.evalbar .evwarn{color:rgb(var(--red-rgb));font-weight:600}
.evalbar .btn{margin-right:.4rem}
.unit:not(.evald) .wg.q details.reveal,.unit:not(.evald) details[data-sol],.unit:not(.evald) [data-tosol]{display:none!important}
.unit:not(.evald) .tunit:has(details[data-sol]) .in::before{content:'The answer key opens after you evaluate this section (at its end).';
  display:block;color:var(--dim);font-style:italic;margin:.4rem 0}
.wg.q .opt.sel{border-color:var(--blue);background:rgba(var(--blue-rgb),.10)}
.wg.q .opt.sel .bub{background:var(--plum);border-color:var(--plum);color:var(--on-plum)}
.qmsg.saved{color:var(--dim);font-style:italic}
"""

# Questions are answered while reading and graded together at the end of the section.
# These declarations replace the review's pick() and restoreIn() (same IIFE scope, declared later).
# A section is evaluated when S.q['ev-<section>'] holds c:'ev'; "try again" writes empty entries
# instead of deleting, so the cloud merge (local keys win) cannot bring old answers back.
EVAL_JS = r"""
/* ---------------- Day reader: answer now, evaluate at the end of the section ---------------- */
function evKey(sid){return 'ev-'+sid;}
function evaluated(sid){var r=S.q[evKey(sid)];return !!(r&&r.c==='ev');}
function gradedQs(root){return $$('.wg.q',root).filter(function(w){return !!keyOf(w);});}
function pick(opt){
  var w=opt.closest('.wg');if(!w||w.classList.contains('marked'))return;
  var unit=w.closest('.unit');if(unit&&evaluated(unit.dataset.s))return;
  var box=opt.closest('.opts');
  if(box.classList.contains('multi'))opt.classList.toggle('sel');
  else $$('.opt',box).forEach(function(o){o.classList.toggle('sel',o===opt);});
  var c=$$('.opt.sel',box).map(function(o){return o.dataset.o;}).join('');
  S.q[w.id]={c:c};save();
  msg(w,c?'Answer saved. It is checked when you evaluate this section.':'','saved');
  evalBar(unit);
}
function restoreIn(root){
  $$('.wg.q',root).forEach(function(w){
    var r=S.q[w.id],sid=secOf(w.id),ev=sid&&evaluated(sid);
    w.classList.remove('marked');
    $$('.opt',w).forEach(function(o){o.classList.remove('sel','right','wrong','miss');});
    var mb=$('[data-multigo]',w);if(mb)mb.hidden=true;
    var qm=$('.qmsg',w);if(qm){qm.textContent='';qm.className='qmsg';}
    var sc=$('.wh .sc',w);if(sc){sc.textContent='';sc.className='sc';}
    if(ev&&keyOf(w)){
      grade(w,(r&&r.c?r.c:'').split(''),true);
      if(!(r&&r.c))msg(w,'✗ Not answered. The answer is '+keyOf(w).split('').map(function(x){return '('+x+')';}).join(' and ')+'.','badc');
      return;
    }
    if(r&&r.c){$$('.opt',w).forEach(function(o){o.classList.toggle('sel',r.c.indexOf(o.dataset.o)>=0);});
      msg(w,'Answer saved. It is checked when you evaluate this section.','saved');}
  });
  $$('.trynew',root).forEach(paintSelf);
  var units=root.classList&&root.classList.contains('in')?[root.closest('.unit')]:$$('.unit',root);
  units.forEach(evalBar);
}
function evalBar(unit){
  if(!unit)return;var inn=$('.ubody>.in',unit);if(!inn||!inn.dataset.ok)return;
  var sid=unit.dataset.s,qs=gradedQs(inn),ev=evaluated(sid);
  unit.classList.toggle('evald',ev||!qs.length);
  if(!qs.length)return;
  var bar=$('.evalbar',inn);
  if(!bar){bar=document.createElement('div');bar.className='evalbar';inn.insertBefore(bar,$('.donebar',inn));}
  var ans=qs.filter(function(w){var r=S.q[w.id];return r&&r.c;}).length;
  if(!ev){
    bar.innerHTML='<div class="evh">Evaluate this section</div><p>'+ans+' of '+qs.length+
      ' questions answered (the GATE question and the checks). Answers and solutions open after you evaluate.</p>'+
      '<button type="button" class="btn primary" data-eval="'+sid+'">Evaluate section</button>';
  }else{
    var ok=qs.filter(function(w){var r=S.q[w.id];return r&&r.ok===1;}).length;
    bar.innerHTML='<div class="evh">Section score</div><p class="evscore"><b>'+ok+' / '+qs.length+'</b> correct'+
      (ans<qs.length?' · '+(qs.length-ans)+' not answered':'')+'</p>'+
      '<button type="button" class="btn" data-reeval="'+sid+'">Clear my answers and try again</button>';
  }
}
function evaluateSec(sid,btn){
  var unit=document.getElementById(sid),inn=$('.ubody>.in',unit),qs=gradedQs(inn);
  var left=qs.filter(function(w){var r=S.q[w.id];return !(r&&r.c);}).length;
  if(left&&!btn.dataset.sure){btn.dataset.sure='1';btn.textContent='Evaluate anyway';
    var p=document.createElement('p');p.className='evwarn';p.textContent=left+(left===1?' question is':' questions are')+' not answered yet.';
    btn.parentNode.insertBefore(p,btn);return;}
  qs.forEach(function(w){var r=S.q[w.id],c=r&&r.c?r.c:'',k=keyOf(w);
    S.q[w.id]={c:c,ok:c.split('').sort().join('')===k.split('').sort().join('')?1:0};S.lab[w.id]=label(w);});
  S.q[evKey(sid)]={c:'ev',t:Date.now()};
  save(true);restoreIn(inn);paint();
  setTimeout(function(){scrollTo_($('.evalbar',inn));},40);
}
function retrySec(sid,btn){
  if(!btn.dataset.sure){btn.dataset.sure='1';btn.textContent='Tap again to clear this section';return;}
  var inn=$('.ubody>.in',document.getElementById(sid));
  gradedQs(inn).forEach(function(w){S.q[w.id]={c:''};delete S.lab[w.id];});
  S.q[evKey(sid)]={c:''};
  save(true);restoreIn(inn);paint();
}
document.addEventListener('click',function(e){
  var b=e.target.closest('[data-eval]');if(b){evaluateSec(b.dataset.eval,b);return;}
  var r=e.target.closest('[data-reeval]');if(r){retrySec(r.dataset.reeval,r);}
});

"""


def patch_page():
    """Point the review page template at this day: brand, headline, storage, sync path, Day 2 theme,
    end-of-section evaluation; no OMR practice tab."""
    old_fonts = re.search(r'href="(https://fonts\.googleapis\.com/css2[^"]*)"', BRH.TEMPLATE)[1]
    reps = [
        (BRH.TEMPLATE, "TEMPLATE", [
            ("localStorage.getItem('w2rev_v1'", "localStorage.getItem('%s'" % STORE_KEY),
            ("<h1>Week 2 <em>Review</em></h1>",
             '<p class="kick">GATE DA · today</p><h1>Week 3 · <em>Day 2</em></h1>'),
            ('<button data-view="practice">', '<button data-view="practice" hidden>'),
            ('<div class="set-card">\n    <h3>Study mode</h3>', '<div class="set-card" hidden>\n    <h3>Study mode</h3>'),
            (old_fonts, FONTS),
            ('<meta name="theme-color" content="#F3EEE5"', '<meta name="theme-color" content="%s"' % LIGHT_BAR),
            ("dark?'#111013':'#F3EEE5'", "dark?'%s':'%s'" % (DARK_BAR, LIGHT_BAR)),
        ]),
        (BRH.JS, "JS", [
            ("var KEY='w2rev_v1';", "var KEY='%s';" % STORE_KEY),
            ("/gate_week2_review/universal.json", "/%s/universal.json" % CLOUD_PATH),
            ("dark?'#111013':'#F3EEE5'", "dark?'%s':'%s'" % (DARK_BAR, LIGHT_BAR)),
            ("/* ---------------- cue cards", EVAL_JS + "/* ---------------- cue cards"),
        ]),
    ]
    for src, name, pairs in reps:
        for a, b in pairs:
            if src.count(a) != 1:
                sys.exit("%s: expected one '%s', found %d" % (name, a[:50], src.count(a)))
            src = src.replace(a, b)
        setattr(BRH, name, src)
    BRH.CSS = BRH.CSS + EXTRA_CSS + THEME_CSS


MANIFEST = """{
  "id": "%(scope)s",
  "name": "GATE Today · Week 3 Day 2",
  "short_name": "GATE Today",
  "description": "Interactive GATE DA reading for today: Week 3, Day 2 (z-score, relational algebra, piecewise seams, binary search).",
  "start_url": "%(scope)s",
  "scope": "%(scope)s",
  "display": "standalone",
  "background_color": "#F3F6FA",
  "theme_color": "#5E1555",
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
    """Manifest, service worker (the review one, with its own cache names) and icons."""
    (OUTDIR / "manifest.webmanifest").write_text(MANIFEST % dict(scope=SCOPE))
    sw = (REVIEW / "sw.js").read_text()
    for a, b in (("Week 2 Review app shell service worker (scoped to /review/gate/)",
                  "GATE Today app shell service worker (scoped to %s)" % SCOPE),
                 ("var VERSION = 'w2rev-gate-v3';", "var VERSION = 'gate-today-w3d2-v1';"),
                 ("k.indexOf('w2rev-gate-') === 0", "k.indexOf('gate-today-') === 0")):
        if sw.count(a) != 1:
            sys.exit("sw.js: expected one '%s'" % a)
        sw = sw.replace(a, b)
    (OUTDIR / "sw.js").write_text(sw)
    for f in ("icon.svg", "icon-192.png", "icon-512.png", "icon-maskable-192.png", "icon-maskable-512.png"):
        shutil.copyfile(REVIEW / f, OUTDIR / f)


def main():
    OUTDIR.mkdir(exist_ok=True)
    SOURCES["day2"], total = day_source()
    SOURCES["guide"] = guide_source()
    BR.parse_source = parse_source
    BRH.HERE = DAY                    # images (assets/..., textbook-designs/cover.png) resolve from this folder
    BRH.OUT = OUTDIR / "index.html"
    BRH.BRAND = BRAND
    BRH.PARTS = ["day2", "guide"]
    BRH.Book = DayBook
    patch_page()
    BRH.main()
    write_shell()
    print("checks in the readings:", total)


if __name__ == "__main__":
    main()
