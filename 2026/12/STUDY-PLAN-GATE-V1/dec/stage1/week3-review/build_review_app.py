"""Build app/index.html: the Week 3 review as an interactive web app (served at /review/gate/).

Sources: review_sources/w3d1.md ... w3d4.md (Part A, one section per reading), w2-repair.md (Part B, the Week 2
practice-paper repair), spaced.md (Part C), written in the Week 2 review dialect (see ../week2-review/build_review.py)
plus the day-reader boxes (:::pq, :::see, :::card, :::cue path|alt, :::check msq). practice.md holds the 100-question
practice paper (6 sets, MCQ, answer key and worked solution), shown in the Practice tab.

The renderer is ../week2-review/build_review_html.py, patched only from here (so /review/gate-2/, the Week 2 review,
does not change). The reader mechanics are those of the newest day reader (week4/day1): topic Evaluate buttons, the
GATE calculator, pins, the side view with notes, the study timer, square corners. The builder stops when one letter
holds more than 40 percent of the single-answer keys of a part or of a practice set.

Run: python3 make_figs.py && python3 build_review_app.py     (writes app/: index.html, manifest, service worker, icons)
Test: NODE_PATH=~/.cache/review-html/node_modules node test_review_app.js
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DAY = HERE
REVIEW = HERE.parent / "week2-review"
OUTDIR = HERE / "app"
SRC = HERE / "review_sources"
sys.path.insert(0, str(REVIEW))

import build_review as BR          # noqa: E402
import build_review_html as BRH    # noqa: E402

PARTS = [p for p in ("w3d1", "w3d2", "w3d3", "w3d4", "w2-repair", "spaced") if (SRC / f"{p}.md").exists()]
DAYNAME = "week3"
BRAND = "Week 3 Review"
DAYLABEL = "W3R"
STORE_KEY = "gate_w3rev_v1"
CLOUD_PATH = "gate_week3_review"
SCOPE = "/review/gate/"
SW_VERSION = "w3rev-gate-v1"
KEY_SHARE_MAX = 0.40
PRACTICE = HERE / "practice.md"


def unique_keys():
    """Every key names the Week 3 review, and no earlier page under stage1/ uses it."""
    mine = {"STORE_KEY": STORE_KEY, "CLOUD_PATH": CLOUD_PATH, "SW_VERSION": SW_VERSION}
    want = {"STORE_KEY": "w3rev", "CLOUD_PATH": "week3_review", "SW_VERSION": "w3rev"}
    for k, v in mine.items():
        if want[k] not in v:
            raise SystemExit("%s = %r does not name the Week 3 review" % (k, v))
    stage1 = HERE.parent
    for f in list(stage1.glob("week*/day*/build_reader.py")) + [REVIEW / "build_review_html.py"]:
        t = f.read_text()
        for k, v in mine.items():
            if ("'%s'" % v) in t or ('"%s"' % v) in t:
                raise SystemExit("%s = %r is already used by %s" % (k, v, f))


# ------------------------------------------------------------------ key spread
def key_spread(where, keys):
    """Stop when one letter holds more than KEY_SHARE_MAX of the single-answer keys, or every MSQ key holds A."""
    single = [k for k in keys if len(k) == 1]
    multi = [k for k in keys if len(k) > 1]
    for letter in "ABCD":
        n = sum(1 for k in single if k == letter)
        if len(single) >= 5 and n / len(single) > KEY_SHARE_MAX:
            sys.exit("%s: %d of %d single-answer keys are (%s)" % (where, n, len(single), letter))
    if len(multi) >= 3 and all("A" in k for k in multi):
        sys.exit("%s: every MSQ key includes (A)" % where)


def collect_keys(text):
    """Keys of the checks (first bold of the answer), the pq boxes and the exam, per part."""
    keys = []
    for m in re.finditer(r":::pq (MCQ|MSQ)\|([A-D,]+)\|", text):
        keys.append(m[2].replace(",", ""))
    for m in re.finditer(r":::check(?: msq)?\n.*?:::\n\n:::ans\n\*\*((?:\([a-d]\)(?:, )?)+)\*\*", text, re.S):
        keys.append("".join(re.findall(r"\(([a-d])\)", m[1])).upper())
    return keys


def parse_source(name):
    text = (SRC / f"{name}.md").read_text()
    key_spread(name, collect_keys(text))
    old = BR.SRC
    BR.SRC = SRC
    try:
        part = BR_parse_source(name)
    finally:
        BR.SRC = old
    return part


BR_parse_source = BR.parse_source


# ------------------------------------------------------------------ the 100-question practice paper
def parse_practice_md():
    """practice.md: '## S1 · title' per set; '1. [MCQ] stem' (always MCQ, four options), indented setup lines,
    '(A) ..' options, 'Answer: B', 'Solution: ..'. Numbers run 1-100 through the sets."""
    sets, cur, q = [], None, None
    for raw in PRACTICE.read_text().split("\n"):
        line = raw.rstrip()
        if line.startswith("## "):
            cur = dict(title=line[3:].strip(), qs=[])
            sets.append(cur)
            q = None
            continue
        m = re.match(r"(\d+)\.\s+\[MCQ\]\s+(.*)$", line)
        if m:
            q = dict(n=int(m[1]), stem=[m[2]], opts=[], key=None, sol=[], where="stem")
            cur["qs"].append(q)
            continue
        if q is None or not line.strip():
            continue
        st = line.strip()
        o = re.match(r"\(([A-D])\)\s+(.*)$", st)
        if o and q["where"] == "stem":
            q["opts"].append([o[1], o[2]])
        elif st.startswith("Answer:"):
            q["key"] = st[7:].strip()
            q["where"] = "answer"
        elif st.startswith("Solution:"):
            q["sol"].append(st[9:].strip())
            q["where"] = "sol"
        elif q["where"] == "sol":
            q["sol"].append(st)
        else:
            q["stem"].append(raw[3:] if raw.startswith("   ") else st)   # keep code indentation
    n = 0
    for s in sets:
        for q in s["qs"]:
            n += 1
            if q["n"] != n:
                sys.exit("practice.md: question %d is numbered %d" % (n, q["n"]))
            if [o[0] for o in q["opts"]] != list("ABCD") or q["key"] not in list("ABCD") or not q["sol"]:
                sys.exit("practice.md: Q%d needs options (A)-(D), one key letter and a Solution" % n)
        key_spread("practice " + s["title"][:12], [q["key"] for q in s["qs"]])
    return sets


# ------------------------------------------------------------------ renderer additions
def link(mm):
    text, url = mm[1], mm[2]
    if url.startswith("http") or (url.endswith(".pdf") and not url.startswith("http")):
        return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, text)
    return text


CAPTABLE = re.compile(r'<p>\s*<b[^>]*>([^<]{1,40})</b>\s*</p>\s*(<div class="tblwrap">.*?</table></div>)', re.S)
TCAPRUN = re.compile(r'(?:<figure class="tcap">.*?</figure>\s*){1,}', re.S)


def group_tables(h):
    """A bold caption line and its table become one block; neighbouring captioned tables stand side by side."""
    h = CAPTABLE.sub(lambda m: '<figure class="tcap"><figcaption>%s</figcaption>%s</figure>' % (m[1], m[2]), h)
    return TCAPRUN.sub(lambda m: '<div class="tblrow">%s</div>' % m[0].strip(), h)


class DayBook(BRH.Book):
    def inline(self, text, plain=False):
        s = super().inline(text, plain)
        s = re.sub(r"!!(.+?)!!", r'<b class="warnm">\1</b>', s)
        return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)

    def render(self, items, ctx="", plain=False):
        """As the review renderer, and a practice question (pq) takes the Solution box after it."""
        out, k = [], 0
        while k < len(items):
            kind, data = items[k]
            nxt = items[k + 1] if k + 1 < len(items) else None
            ans = None
            if kind == "box" and nxt and nxt[0] == "box" and nxt[1][0] == "ans" and (
                    data[0] in ("check", "try", "new", "pq")):
                ans = nxt[1]
                k += 1
            elif kind == "box" and data[0] == "prob" and nxt and nxt[0] == "box" and nxt[1][0] == "sol":
                ans = nxt[1]
                k += 1
            out.append(self.block(kind, data, ctx, plain, ans))
            k += 1
        return "".join(out)

    def section_html(self, sec):
        html_ = super().section_html(sec)
        return html_.replace('data-next>Next: ', 'data-next>✓ Done · next: ')

    @staticmethod
    def as_msq(html_, tag_from, tag_to):
        html_ = html_.replace('<div class="opts">', '<div class="opts multi">', 1)
        html_ = html_.replace('<span class="tag">%s</span>' % tag_from, '<span class="tag">%s</span>' % tag_to, 1)
        return html_

    def box(self, kind, args, items, ans=None):
        if kind == "check":
            out = super().box(kind, "", items, ans)
            if args.strip() == "msq":
                m = re.search(r'<span class="tag">(Check \d+ / \d+)</span>', out)
                out = self.as_msq(out, m[1], m[1] + " · MSQ")
                out = out.replace('class="wg q check"', 'class="wg q check msq"', 1)
            return out
        if kind == "exam":
            out = super().box(kind, args, items, ans)
            if " · MSQ · " in args:
                out = out.replace('<div class="opts">', '<div class="opts multi">', 1)
            return group_tables(out)
        if kind == "pq":
            qtype, key, label = args.split("|")
            ans_items = ans[2] if ans else None
            listnat = qtype == "NAT" and "," in key
            if listnat:
                k = ("nat", key)
            elif qtype == "NAT":
                m = re.fullmatch(r"(-?[\d.]+)(?:\((-?[\d.]+)to(-?[\d.]+)\))?", key)
                k = ("nat", m[1])
                lo, hi = (m[2], m[3]) if m[2] else (m[1], m[1])
            else:
                k = ("mcq", key.split(","))
            self.counts["prob"] += 1
            out = self.quiz("pq", "", items, ans_items, k, "%s · %s" % (label, qtype), "check prac")
            out = out.replace("<span>Show answer</span>", "<span>Worked solution</span>", 1)
            if qtype == "MSQ":
                out = out.replace('<div class="opts">', '<div class="opts multi">', 1)
            if listnat:
                if out.count(' data-nat="%s"' % key) != 1:
                    sys.exit("%s: list NAT key not found in the page" % label)
                out = out.replace(' data-nat="%s"' % key, ' data-nat="%s" data-list="1"' % key, 1)
                out = out.replace('<input inputmode="decimal" autocomplete="off" placeholder="your answer"',
                                  '<input inputmode="text" autocomplete="off" placeholder="for example 1,2"', 1)
            elif qtype == "NAT":
                out = out.replace(' data-nat="%s"' % m[1], ' data-nat="%s" data-lo="%s" data-hi="%s"' % (m[1], lo, hi), 1)
                out = out.replace('<span class="sc"></span>', '<button type="button" class="minibtn calcbtn" data-open-calc="1">Calc</button>'
                                  '<span class="sc"></span>', 1)
            return group_tables(out)
        if kind == "graph":
            gid, _, title = args.partition("|")
            return ('<div class="igraph" data-g="%s" data-title="%s"><div class="ig-h"><b>%s</b></div>'
                    '<div class="ig-leg"></div><canvas class="ig-c" aria-label="%s"></canvas></div>'
                    % (gid, BRH.html.escape(title), self.inline(title, True), BRH.html.escape(title)))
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
            return group_tables('<div class="note see"><div class="nh">See it · %s</div>%s</div>' % (self.inline(args), body))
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

    @staticmethod
    def md_lines(lines):
        """Stem lines -> Markdown blocks: table rows stay together, every other line is its own paragraph."""
        out, code = [], False
        for ln in lines:
            if ln.startswith("```"):
                if not code and out:
                    out.append("")
                out.append(ln)
                code = not code
                continue
            if out and not code and not (ln.startswith("|") and out[-1].startswith("|")):
                out.append("")
            out.append(ln)
        return out

    def parse_practice(self):
        sets = []
        for i, s in enumerate(parse_practice_md()):
            qs = []
            for q in s["qs"]:
                stem = group_tables(self.render(BR.parse_blocks(self.md_lines(q["stem"]))))
                sol = self.render(BR.parse_blocks([" ".join(q["sol"])]))
                qs.append(dict(n=q["n"], stem=stem, opts=[[l, self.inline(t, True)] for l, t in q["opts"]],
                               key=q["key"], pl=True, calc=True, sol=sol))
            sets.append(dict(id="s%d" % (i + 1), title=s["title"], qs=qs))
        return sets


# ------------------------------------------------------------------ theme: Week 3 review identity
# A cyanotype drawing office: warm drafting paper, a Prussian-blue title band and open section heads, a deep
# teal GATE panel with white cards, signal-yellow progress, vermilion warnings, plain ruled frames, square corners.
# Bricolage Grotesque headings, Source Serif 4 body, IBM Plex Mono labels.
# (Week 4, Day 1 identity below was the starting point; only the tokens and fonts changed.)
# From textbook-designs/web-phone.png and web-desktop.png: a hand-tinted natural-history plate. Pale grey-green
# paper, an oxblood title band and open section heads, a deep verdigris GATE panel with ivory cards inside,
# champagne-gold progress and double-rule ledger frames, square corners. Playfair Display headings, Crimson Pro
# body, Space Mono labels.
FONTS = ("https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800"
         "&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&family=IBM+Plex+Mono:wght@400;600&display=swap")
LIGHT_BAR, DARK_BAR = "#EEEAE1", "#0C1219"

LIGHT = """
  --red-rgb:182,58,36; --blue-rgb:20,58,90; --green-rgb:22,104,112; --amber-rgb:150,104,12;
  --teal-rgb:31,122,140; --coral-rgb:200,70,43; --mustard-rgb:226,166,28; --navy-rgb:20,58,90;
  --navy:#143A5A; --on-navy:#F7F5EF; --navy-hi:#F2B632;
  --exam-bg:#1E5866; --exam-ink:#F3F6F4; --exam-rule:rgba(242,182,50,.55);
  --ink-rgb:28,32,38;
  --void:#EEEAE1; --paper:#F7F4ED; --bench:#FFFFFF; --panel:#ECE7DC; --panel2:#E2DCCE;
  --rule:#C5C2B8; --rule-soft:#DEDAD0;
  --ink:#1C2026; --dim:#555B63; --faint:#8A8F95;
  --code-bg:#F3F1EA; --code-line:#E7E4DB; --plate:#F5F2EA;
  --tealbg:#DDECEF; --mustbg:#FBF0D3; --coralbg:#F7E0DA; --navybg:#E0E7EE;
  --shadow:0 1px 2px rgba(20,30,45,.07),0 6px 18px rgba(20,30,45,.08);
  --on-accent:#FFFFFF;
  color-scheme:light;
"""
DARK = """
  --red-rgb:240,136,112; --blue-rgb:150,190,230; --green-rgb:110,196,206; --amber-rgb:236,190,90;
  --teal-rgb:96,180,198; --coral-rgb:236,124,100; --mustard-rgb:236,190,90; --navy-rgb:150,190,230;
  --navy:#12324E; --on-navy:#EEF2F6; --navy-hi:#F2B632;
  --exam-bg:#123E48; --exam-ink:#EAF1F2; --exam-rule:rgba(242,182,50,.4);
  --ink-rgb:228,232,236;
  --void:#0C1219; --paper:#111921; --bench:#16202A; --panel:#1E2A35; --panel2:#26333F;
  --rule:#34424F; --rule-soft:#25313C;
  --ink:#E4E8EC; --dim:#AEB6BE; --faint:#7E8892;
  --code-bg:#0F161D; --code-line:#1A242E; --plate:#F5F2EA;
  --tealbg:#12303A; --mustbg:#2E2712; --coralbg:#35201B; --navybg:#16283A;
  --shadow:0 1px 2px rgba(0,0,0,.45);
  --on-accent:#0C1219;
  color-scheme:dark;
"""
THEME_CSS = (":root{%s}\n@media (prefers-color-scheme:dark){:root:not([data-theme=\"light\"]){%s}}\n"
             ":root[data-theme=\"dark\"]{%s}\n") % (LIGHT, DARK, DARK) + r"""
:root{
  --teal:rgb(var(--teal-rgb)); --coral:rgb(var(--coral-rgb)); --mustard:rgb(var(--mustard-rgb));
  --accent-rgb:var(--blue-rgb); --accent:var(--blue);
  --f-d:'Bricolage Grotesque','Avenir Next','Segoe UI',system-ui,sans-serif;
  --f-b:'Source Serif 4','Iowan Old Style','Palatino Linotype',Georgia,serif;
  --f-m:'IBM Plex Mono',Consolas,'SF Mono',Menlo,monospace;
}
/* square corners everywhere; a round dot only for a single-choice option */
*,*::before,*::after{border-radius:0!important}
.wg .opts:not(.multi) .opt .bub{border-radius:50%!important}
body{font-size:calc(1.1rem*var(--fs))}
.mod.m1,.mod.m2,.mod.m3,.mod.m4{--accent-rgb:var(--blue-rgb);--accent:var(--blue)}
#top{border-bottom:0;box-shadow:0 1px 0 var(--rule),0 3px 0 var(--void),0 4px 0 var(--rule)}
.brand{font-weight:700;color:var(--blue);font-family:var(--f-d);display:flex;align-items:center;gap:.5rem;letter-spacing:0}
.brand .logo{width:1.7rem;height:1.7rem;flex:none;display:block}
.progbar{display:none}
#ringp{stroke:var(--mustard)}
.masthead .kick{display:inline-block;background:var(--exam-bg);color:var(--exam-ink);padding:.26rem .65rem;
  font-family:var(--f-m);font-size:.68rem;letter-spacing:.14em;text-transform:uppercase;font-weight:700;margin:0 0 .55rem}
.masthead h1{position:relative;background:var(--navy);color:var(--on-navy);font-family:var(--f-d);font-weight:800;letter-spacing:.01em;
  padding:.6rem .9rem .8rem;margin:0 0 1.1rem;font-size:clamp(1.45rem,5.6vw,2.4rem);border:3px solid var(--navy-hi);outline:2px solid var(--navy)}
.masthead h1 em{font-style:italic;color:var(--navy-hi)}
.mh .mt b{font-family:var(--f-d);font-weight:700;color:var(--blue)}
.unit>.uh{background:var(--bench);color:var(--ink);border:2px solid var(--rule);border-left:6px solid var(--teal)}
.unit>.uh h3{font-family:var(--f-d);font-weight:700;color:var(--blue)}
.unit>.uh h3 small{color:rgb(var(--green-rgb));font-family:var(--f-m);letter-spacing:.04em}
.unit.open>.uh{background:var(--navy);border-color:var(--navy-hi);border-left-color:var(--navy-hi)}
.unit.open>.uh h3{color:var(--on-navy)} .unit.open>.uh h3 small{color:var(--navy-hi)}
.unit.open>.uh .star,.unit.open>.uh .tick{color:var(--on-navy);border-color:rgba(255,255,255,.5)}
.tunit>.th{border-left:5px solid var(--teal);background:var(--bench)}
.tunit.open>.th{background:var(--tealbg)}
.th h4{font-family:var(--f-d);font-weight:700;color:var(--blue)}
h5{display:inline-block;font-family:var(--f-d);font-weight:700;font-size:.98rem;background:var(--navy);color:var(--on-navy);padding:.2rem .65rem;border-bottom:2px solid var(--navy-hi)}
b.term{color:rgb(var(--green-rgb))} b.lab{color:var(--blue)} b.warnm{color:rgb(var(--red-rgb))}
/* the GATE question: a deep verdigris plate with ivory cards inside */
.wg.exam{border:2px solid var(--exam-rule);outline:3px solid var(--exam-bg);background:var(--exam-bg);color:var(--exam-ink);box-shadow:none}
.wg.exam .wh{background:transparent;border-bottom:1px solid var(--exam-rule)}
.wg.exam .wh .tag,.wg.exam .wh .ttl{color:var(--navy-hi)}
.wg.exam .wb>p,.wg.exam .wb>.dm{color:var(--exam-ink)}
.wg.exam .opt{background:var(--bench);color:var(--ink)}
.wg.exam .tblwrap{background:var(--bench);color:var(--ink)}
.wg.exam .qmsg{color:var(--exam-ink)}
.wg.exam .nat input{background:var(--bench);color:var(--ink)}
.wg.exam.q .opt.sel{background:color-mix(in srgb,var(--bench) 80%,rgb(var(--blue-rgb)))}
.wg.exam.q .opt.right{background:color-mix(in srgb,var(--bench) 76%,var(--teal))}
.wg.exam.q .opt.wrong{background:color-mix(in srgb,var(--bench) 78%,var(--coral))}
.wg.exam.q .opt.miss{background:color-mix(in srgb,var(--bench) 86%,var(--teal))}
.wg.exam figcaption{color:var(--exam-ink)}
.wg.check{border:2px solid var(--rule);border-top:4px solid var(--navy);background:var(--bench)}
.wg.check .wh{background:transparent;border-bottom:0}
.wg.check .wh .tag{background:var(--navy);color:var(--on-navy);padding:.12rem .5rem}
.wg.check.msq .wh .tag{background:rgb(var(--teal-rgb));color:#fff}
.wg.prac{border:2px solid var(--rule);border-top:4px solid var(--teal);background:var(--bench)}
.wg.prac .wh .tag{background:var(--exam-bg);color:var(--exam-ink);padding:.12rem .5rem}
.wg .opts.multi .opt .bub{border-radius:0!important}
.note.see{border:2px solid rgba(var(--teal-rgb),.55);border-left:6px solid var(--teal);background:var(--tealbg)}
.note.see .nh{color:rgb(var(--green-rgb))}
.note.see table.ref th{background:rgba(var(--teal-rgb),.28);color:var(--ink)}
.note.see .tblwrap{background:var(--bench)}
table.ref th{background:var(--exam-bg);color:var(--exam-ink)}
.note.look{background:var(--mustbg);border:2px solid rgba(var(--mustard-rgb),.8);border-left:6px solid var(--mustard)}
.note.look .nh{color:rgb(var(--amber-rgb))}
.note.card{border:3px solid rgb(var(--mustard-rgb));background:var(--bench);padding-top:0;overflow:hidden}
.note.card .nh{background:var(--exam-bg);color:var(--exam-ink);margin:0 -.85rem .45rem;padding:.42rem .85rem}
.note.card li{margin:.35rem 0}
.note.card li::marker{color:var(--blue);font-weight:700;font-family:var(--f-d)}
.note.card .ex1{display:block;margin-top:.15rem;font-size:.92em;color:var(--dim)}
.note.card .ex1 b{font-family:var(--f-m);font-size:.64rem;letter-spacing:.1em;text-transform:uppercase;color:rgb(var(--red-rgb));margin-right:.3rem}
details.reveal.ans>summary{color:rgb(var(--green-rgb))}
details.reveal.sol{border-left:4px solid var(--teal);background:var(--tealbg)}
details.reveal.sol>summary{color:rgb(var(--green-rgb))}
.btn.tosol{color:rgb(var(--green-rgb));border-color:rgba(var(--teal-rgb),.5);background:rgba(var(--teal-rgb),.08)}
.wg.exam .btn.tosol{color:var(--exam-ink);border-color:var(--exam-rule);background:rgba(255,255,255,.08)}
.cue{border-left:4px solid var(--teal)}
.cue .cimg{background:var(--plate)}
.btn.primary{background:var(--navy);color:var(--on-navy)}
#nav{border-top:2px solid var(--rule)}
#nav button.on{color:var(--blue)} #nav button.on::before{background:var(--mustard)}
.btn,#nav button span,.wg .wh .ttl,.ph b,.set-card h3,.seg button{font-family:var(--f-m)}
"""

EXTRA_CSS = r"""
/* ===== Day 4 boxes and mechanics ===== */
.seerow{display:flex;flex-wrap:wrap;gap:.3rem 1rem;align-items:flex-start}
.seerow+.seerow{margin-top:.45rem;padding-top:.45rem;border-top:1px dashed var(--rule)}
.seep{flex:1 1 9.5rem;min-width:0}
.seep:has(>.dm){flex:0 1 auto;max-width:100%}
.seep>.dm{margin:.3rem 0}
.note.card .mj-w svg{max-width:100%;height:auto}
.note.card ol{padding-left:1.25rem;margin:.3rem 0}
.cue .cimgs{display:flex;flex-direction:column;gap:.35rem;flex:none}
.cue .cimgs .cimg{margin:0}
.rb a,.tbody a,.lead a{color:rgb(var(--green-rgb));text-decoration:underline;text-underline-offset:2px}
#nav button[hidden],.modebar,.set-card[hidden],.set-row[hidden],.mintro,.donebar .btn.bm{display:none!important}
.wg.q [data-multigo],.wg.q [data-natgo]{display:none!important}
.ndm{display:none}
@media (max-width:640px){.wdm{display:none}.ndm{display:block}}
.ndm .rsn,.ndm [class~="rsn"]{fill:var(--dim);color:var(--dim)}
.dm>svg,.mj-w>svg{max-width:100%;height:auto}
.dm{overflow-x:auto;overflow-y:hidden;scrollbar-width:thin}
/* sizes: one reading column; pictures and tables never larger than they need to be */
body[data-view="read"].reading-wide main#app{max-width:min(50rem,calc(100vw - 2rem))}
.fig{max-width:min(100%,33rem)}
.fig.diagram img{width:auto;max-width:100%;max-height:22rem}
.fig.photo img{width:auto;max-width:100%;max-height:22rem;margin:0 auto}
.tblwrap{display:block;width:fit-content;max-width:100%}
table.ref{width:auto;min-width:10rem}
.cue{grid-template-columns:min(38%,7.6rem) minmax(0,1fr)}
@media (min-width:900px){.cue{grid-template-columns:9.5rem minmax(0,1fr)}.fig{max-width:32.5rem}}
.wg.exam .tblwrap,.wg.prac .tblwrap{display:inline-block;vertical-align:top;margin-right:.6rem;width:auto;max-width:100%}
.wg table.ref,.note table.ref,.wrong table.ref{width:auto!important}
table.ref.twocol td:first-child{width:auto}
img,svg{-webkit-touch-callout:none}
/* segmented progress: one segment per topic */
#tsegs{display:flex;gap:4px;padding:0 .75rem .4rem;max-width:62rem;margin:0 auto}
#tsegs .sg{flex:1;display:flex;gap:2px}
#tsegs .sg i{flex:1;height:5px;background:var(--rule-soft);border:1px solid var(--rule)}
#tsegs .sg i.on{background:var(--mustard);border-color:var(--mustard)}
.uh .segs{display:flex;gap:2px;margin:.35rem 0 0;width:100%;max-width:12rem}
.uh .segs i{flex:1;height:5px;background:var(--rule-soft);border:1px solid var(--rule)}
.uh .segs i.on{background:var(--mustard);border-color:var(--mustard)}
.unit.open>.uh .segs i{background:rgba(255,255,255,.18);border-color:rgba(255,255,255,.35)}
.unit.open>.uh .segs i.on{background:var(--navy-hi);border-color:var(--navy-hi)}
.unit>.uh h3{flex:1;min-width:0}
/* evaluation, per topic */
.evalbar{margin:1.2rem 0 .4rem;border:2px solid var(--navy);border-top:5px solid var(--mustard);background:var(--bench);padding:.75rem .9rem .9rem}
.evalbar .evh{font-family:var(--f-m);font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;color:var(--blue);font-weight:600}
.evalbar p{margin:.35rem 0 .7rem}
.evalbar .evscore b{font-family:var(--f-d);font-size:1.5rem;color:var(--blue)}
.evalbar .evwarn{color:rgb(var(--red-rgb));font-weight:600}
.evalbar .btn{margin:0 .4rem .3rem 0}
.unans{margin-top:.7rem;border-top:1px solid var(--rule);padding-top:.5rem;display:flex;flex-direction:column;gap:.3rem}
.unans .ua-h{font-family:var(--f-m);font-size:.68rem;letter-spacing:.12em;text-transform:uppercase;color:rgb(var(--red-rgb));font-weight:600}
.unans button.ua{display:flex;align-items:center;gap:.5rem;text-align:left;width:100%;border:1px solid var(--rule);background:var(--paper);
  color:var(--ink);padding:.4rem .6rem;font:inherit;font-size:.9em;cursor:pointer}
.unans button.ua b{font-family:var(--f-m);font-size:.72rem;color:var(--blue);flex:none}
.unans button.ua span{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:var(--dim)}
.unans button.ua i{font-style:normal;color:rgb(var(--green-rgb));flex:none}
.wronglist{margin-top:.8rem;display:flex;flex-direction:column;gap:.7rem}
.wronglist .wl-h{font-family:var(--f-m);font-size:.68rem;letter-spacing:.12em;text-transform:uppercase;color:rgb(var(--red-rgb));font-weight:600}
.wrong{border:1px solid rgba(var(--coral-rgb),.55);border-left:5px solid var(--coral);padding:.55rem .75rem .65rem;background:var(--paper)}
.wrong .wl-lab{font-family:var(--f-m);font-size:.7rem;color:var(--dim);margin-bottom:.2rem}
.wrong .wq>p{margin:.25rem 0}
.wrong .wq .tblwrap{display:inline-block;vertical-align:top;margin:.2rem .5rem .2rem 0}
.wrong .wopts{display:flex;flex-direction:column;gap:.25rem;margin:.45rem 0}
.wrong .wo{display:flex;gap:.5rem;align-items:flex-start;border:1px solid var(--rule-soft);padding:.3rem .45rem;background:var(--bench)}
.wrong .wo .bub{flex:none;width:1.45rem;height:1.45rem;display:grid;place-items:center;border:1.5px solid var(--rule);font-family:var(--f-m);font-size:.75rem}
.wrong .wo .ot{flex:1;min-width:0}
.wrong .wo .wtag{flex:none;font-family:var(--f-m);font-size:.62rem;letter-spacing:.06em;text-transform:uppercase;color:var(--dim);align-self:center}
.wrong .wo.k{border-color:rgba(var(--teal-rgb),.7);background:rgba(var(--teal-rgb),.1)}
.wrong .wo.k .bub{background:var(--teal);border-color:var(--teal);color:#fff}
.wrong .wo.c:not(.k){border-color:rgba(var(--coral-rgb),.7);background:rgba(var(--coral-rgb),.08)}
.wrong .wo.c:not(.k) .bub{background:var(--coral);border-color:var(--coral);color:#fff}
.wrong .wo.k .wtag{color:rgb(var(--green-rgb))} .wrong .wo.c:not(.k) .wtag{color:rgb(var(--red-rgb))}
.wrong .wnat{display:flex;flex-direction:column;gap:.15rem;margin:.4rem 0;font-size:.93em}
.wrong .wnat b{font-family:var(--f-m);font-size:.66rem;letter-spacing:.08em;text-transform:uppercase;margin-right:.35rem}
.wrong .wnat .you b{color:rgb(var(--red-rgb))} .wrong .wnat .key b{color:rgb(var(--green-rgb))}
.wrong .wblank{font-family:var(--f-m);font-size:.7rem;color:rgb(var(--red-rgb));letter-spacing:.06em;text-transform:uppercase}
.wrong .wsol{margin-top:.45rem;border-left:4px solid var(--teal);background:var(--tealbg);padding:.4rem .65rem}
.wrong .wsol .wl-lab{color:rgb(var(--green-rgb));text-transform:uppercase;letter-spacing:.1em}
.wrong .wsol p{margin:.25rem 0}
.tunit:not(.evald) .wg.q details.reveal,.tunit:not(.evald) details[data-sol],.unit:not(.exev) .wg.exam [data-tosol]{display:none!important}
.tunit:not(.evald):has(details[data-sol])>.tbody>.in::before{content:'The worked solution opens after you evaluate your GATE answer below.';
  display:block;color:var(--dim);font-style:italic;margin:.4rem 0}
.wg.q .opt.sel{border-color:var(--blue);background:rgba(var(--blue-rgb),.12)}
.wg.q .opt.sel .bub{background:var(--navy);border-color:var(--navy);color:var(--on-navy)}
.qmsg.saved{color:var(--dim);font-style:italic}
.wg.prac .nat{margin-top:.4rem}
/* long-press pins: drag by the title bar, resize from the corner */
#pins{position:fixed;right:.5rem;top:calc(var(--toph) + .5rem);z-index:95;display:flex;flex-direction:column;gap:.45rem;align-items:flex-end;pointer-events:none}
.pin{pointer-events:auto;position:relative;width:max-content;max-width:min(calc(100vw - 1rem),44rem);max-height:calc(100vh - var(--toph) - var(--navh) - 1.5rem);
  display:flex;flex-direction:column;background:var(--bench);border:2px solid var(--navy);box-shadow:0 6px 22px rgba(0,0,0,.22);font-size:.86rem;min-width:9rem}
.pin.free{position:fixed;z-index:96;max-width:calc(100vw - .5rem)}
.pin .pinh{display:flex;align-items:center;gap:.3rem;background:var(--navy);color:var(--on-navy);padding:.2rem .35rem .2rem .55rem;cursor:grab;touch-action:none;user-select:none;-webkit-user-select:none;flex:none}
.pin .pinh:active{cursor:grabbing}
.pin .pinh span{flex:1;min-width:0;font-family:var(--f-b);font-size:.86rem;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pin .pinh button{border:0;background:rgba(255,255,255,.16);color:var(--on-navy);width:1.7rem;height:1.5rem;font-size:.85rem;line-height:1}
.pin .pinb{padding:.4rem;overflow:auto;flex:1;min-height:0}
.pin .pinz{width:max-content;max-width:100%}
.pin .pinz:has(table),.pin .pinz:has(.dm){max-width:none}
.pin .pinb img{display:block;max-width:100%;height:auto;margin:0 auto;max-height:calc(100vh - var(--toph) - var(--navh) - 5rem)}
.pin .pinb .tblwrap,.pin .pinb .fig{margin:0;max-width:none;width:auto}
.pin .pinb .dm{margin:0;overflow:visible}
.pin .pinb .cimg{max-width:12rem;margin:0 auto}
.pin .pingrip{position:absolute;right:0;bottom:0;width:1.35rem;height:1.35rem;cursor:nwse-resize;touch-action:none;
  background:linear-gradient(135deg,transparent 0 50%,var(--navy) 50% 58%,transparent 58% 68%,var(--navy) 68% 76%,transparent 76%)}
.pin.sized .pinz{max-width:none}
.pressing{outline:3px solid rgba(var(--mustard-rgb),.8);outline-offset:2px;transition:outline-color .2s}
/* interactive graphs: only the graph and its legend */
.igraph{margin:.9rem 0;border:3px double var(--rule);border-top:4px solid var(--teal);background:var(--bench);padding:.5rem .65rem .6rem;max-width:34rem}
.igraph .ig-h b{font-family:var(--f-d);font-weight:700;color:var(--blue);font-size:1rem}
.igraph .ig-leg{display:flex;flex-wrap:wrap;gap:.3rem;margin:.4rem 0 0}
.pin .igraph .ig-h{display:none}
.igraph .ig-leg button{border:1px solid var(--rule);background:var(--paper);color:var(--ink);font-family:var(--f-m);font-size:.78rem;padding:.22rem .55rem;cursor:pointer;min-height:2rem;touch-action:manipulation}
.igraph .ig-leg button.on{background:var(--exam-bg);color:var(--exam-ink);border-color:var(--exam-bg)}
.igraph canvas{display:block;width:100%;height:15.5rem;margin:.45rem 0 0;touch-action:pan-y;cursor:crosshair;background:var(--paper);border:1px solid var(--rule-soft)}
.pin .igraph{margin:0;border:0;padding:0;max-width:none;width:100%}
.pin .igraph canvas{height:13rem}
/* the GATE virtual scientific calculator (TCS iON layout) */
#gcalc{position:fixed;z-index:120;display:none;background:#ECEDEF;border:1px solid #8C939E;box-shadow:0 14px 40px rgba(0,0,0,.35);
  font-family:Arial,'Helvetica Neue',sans-serif;color:#111;user-select:none;-webkit-user-select:none;touch-action:manipulation;width:31rem;
  right:1.25rem;bottom:1.25rem}
#gcalc.show{display:block}
#gcalc .gc-title{display:flex;align-items:center;gap:.35rem;background:#2B5AA6;color:#fff;padding:.3rem .45rem .3rem .6rem;cursor:move;touch-action:none}
#gcalc .gc-title b{flex:1;font-size:.86rem;font-weight:700;letter-spacing:.02em}
#gcalc .gc-title button{border:1px solid rgba(255,255,255,.55);background:rgba(255,255,255,.12);color:#fff;font-size:.74rem;padding:.15rem .45rem;cursor:pointer}
#gcalc .gc-use{display:none}#gcalc.target .gc-use{display:inline-block}
#gcalc .gc-body{padding:.45rem}
#gcalc .gc-disp{background:#fff;border:1px solid #9AA1AB;padding:.25rem .45rem;margin-bottom:.4rem}
#gcalc .gc-expr{font-size:.78rem;color:#444;min-height:1.05rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;direction:rtl;text-align:right}
#gcalc .gc-expr bdi{direction:ltr;unicode-bidi:isolate}
#gcalc .gc-val{font-size:1.35rem;font-weight:700;text-align:right;min-height:1.7rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#gcalc .gc-row1{display:flex;align-items:center;gap:.3rem;margin-bottom:.35rem;flex-wrap:wrap}
#gcalc .gc-radio{display:flex;align-items:center;gap:.25rem;font-size:.78rem;border:0;background:none;padding:.1rem .25rem;cursor:pointer;color:#111}
#gcalc .gc-radio i{width:.8rem;height:.8rem;border:1.5px solid #555;border-radius:50%!important;display:inline-block;position:relative}
#gcalc .gc-radio.on i::after{content:'';position:absolute;inset:2px;background:#2B5AA6;border-radius:50%!important}
#gcalc .gc-m{font-size:.72rem;font-weight:700;color:#2B5AA6;visibility:hidden;margin-left:auto;padding:0 .2rem}
#gcalc .gc-m.on{visibility:visible}
#gcalc .gc-keys{display:grid;grid-template-columns:6fr 5fr;gap:.45rem}
#gcalc .gc-fn,#gcalc .gc-num{display:grid;gap:3px}
#gcalc .gc-fn{grid-template-columns:repeat(6,1fr)}
#gcalc .gc-num{grid-template-columns:repeat(5,1fr)}
#gcalc button.k{border:1px solid #A6ACB5;background:linear-gradient(#FDFDFD,#E3E5E8);color:#111;font:inherit;font-size:.74rem;padding:.42rem 0;
  min-height:1.95rem;cursor:pointer;line-height:1.05;white-space:nowrap}
#gcalc button.k:active{background:#D3D7DD}
#gcalc button.k sup,#gcalc button.k sub{font-size:.62em}
#gcalc .gc-num button.k{font-size:.86rem;font-weight:600}
#gcalc button.k.red{color:#fff;background:linear-gradient(#E0584A,#C23B2C);border-color:#9E2D21}
#gcalc button.k.eq{color:#fff;background:linear-gradient(#3FA35B,#2C8546);border-color:#226B37;grid-row:span 2}
#gcalc button.k.w2{grid-column:span 2}
#gcalc .gc-row1 button.k{min-height:1.6rem;padding:.2rem .45rem;font-size:.72rem}
@media (max-width:640px){
  #gcalc{left:0!important;right:0!important;top:auto!important;bottom:var(--navh)!important;width:100%}
  #gcalc .gc-title{cursor:default}
  #gcalc .gc-keys{grid-template-columns:1fr;gap:.3rem}
  #gcalc button.k{min-height:1.85rem;padding:.3rem 0;font-size:.7rem}
  #gcalc .gc-num button.k{font-size:.85rem;min-height:2.05rem}
}
/* ===== the phone layout ===== */
@media (max-width:640px){
  html{font-size:15px}
  body{font-size:.97rem;line-height:1.5}
  main#app{padding-left:.5rem!important;padding-right:.5rem!important}
  .masthead h1{font-size:1.45rem;padding:.45rem .65rem .6rem;margin-bottom:.7rem;border-bottom-width:4px}
  .masthead .kick{font-size:.62rem;padding:.2rem .5rem;margin-bottom:.4rem}
  .hero{max-height:9rem;overflow:hidden}
  .hero img{object-fit:cover;max-height:9rem;width:100%}
  .unit>.uh{padding:.5rem .6rem}
  .unit>.uh h3{font-size:.98rem;line-height:1.25}
  .unit>.uh h3 small{font-size:.66rem}
  .tunit>.th{padding:.45rem .55rem!important}
  .th h4{font-size:.93rem;line-height:1.25}
  .mod.has-open .unit.open .tunit.open>.tbody{padding:.2rem .5rem .8rem!important}
  .mod.has-open .unit.open>.ubody>.in>:not(.tunit):not(.tblwrap){margin-left:.4rem;margin-right:.4rem}
  p{margin:.45rem 0}
  .wg{margin:.6rem 0}
  .wg .wh{padding:.35rem .55rem}
  .wg .wb{padding:.4rem .55rem .55rem}
  .wg .opt{padding:.38rem .5rem;gap:.45rem;font-size:.93rem}
  .wg .opt .bub{width:1.35rem;height:1.35rem;font-size:.72rem}
  .note{padding:.5rem .6rem;margin:.6rem 0}
  .note .nh{font-size:.64rem}
  .note.card .nh{margin:0 -.6rem .35rem;padding:.32rem .6rem}
  .note.card ol{padding-left:1.05rem}
  .seerow{gap:.25rem .6rem}
  .seep{flex-basis:8rem}
  table.ref{font-size:.8rem;min-width:0}
  table.ref th,table.ref td{padding:.22rem .4rem}
  .cue{display:block;padding:.45rem .55rem}
  .cue>.cimg,.cue>.cimgs{float:left;width:5.8rem;margin:.1rem .6rem .3rem 0}
  .cue .ctext .dm,.cue .ctext .tblwrap{clear:left}
  .cue::after{content:'';display:block;clear:both}
  .fig{margin:.6rem auto}
  .fig.diagram img,.fig.photo img{max-height:15rem}
  .evalbar{padding:.55rem .6rem .65rem}
  .wrong{padding:.45rem .55rem .55rem}
  .igraph{padding:.4rem .45rem .5rem}
  .igraph canvas{height:13rem}
  h5{font-size:.88rem}
  .dm{font-size:.95em}
  #tsegs{padding:0 .5rem .35rem;gap:3px}
  .pin{font-size:.8rem}
}
""" + r"""
/* ===== Week 4, Day 1 ===== */
/* the GATE question as in the paper: caption and table are one block; the tables of a question side by side */
figure.tcap{margin:0;display:flex;flex-direction:column;align-items:center;flex:none}
figure.tcap figcaption{font-family:var(--f-b);font-weight:700;font-size:1em;margin:0 0 .15rem}
figure.tcap .tblwrap{margin:0!important;display:block}
.tblrow{display:flex;flex-wrap:wrap;gap:.4rem 1.4rem;align-items:flex-start;margin:.35rem 0 .45rem}
.wg.exam .tblrow{flex-wrap:nowrap;overflow-x:auto;justify-content:flex-start;padding-bottom:2px}
.wg.exam .wb>p{margin:.3rem 0}
.wg.exam .wb>.dm{margin:.35rem 0}
.wg.exam .opts{gap:.3rem;margin-top:.35rem}
.wg.exam table.ref{min-width:0}
.wg.exam table.ref th,.wg.exam table.ref td{padding:.2rem .6rem;text-align:center}
/* Week 3 review: paper tables stay tables on a phone; a pair that does not fit side by side goes one above the other */
.wg.exam .tblrow,.wg.try .tblrow,.prac-qstem .tblrow{flex-wrap:wrap;overflow-x:visible}
@media (max-width:620px){
  :is(.wg.exam,.wg.try,.prac-qstem) table.ref.cards{display:table;width:auto}
  :is(.wg.exam,.wg.try,.prac-qstem) table.ref.cards thead{display:table-header-group}
  :is(.wg.exam,.wg.try,.prac-qstem) table.ref.cards tbody{display:table-row-group}
  :is(.wg.exam,.wg.try,.prac-qstem) table.ref.cards tr{display:table-row;padding:0;background:transparent}
  :is(.wg.exam,.wg.try,.prac-qstem) table.ref.cards td{display:table-cell;width:auto;padding:.2rem .5rem;text-align:center;border:1px solid var(--rule-soft);font-weight:inherit;margin:0}
  :is(.wg.exam,.wg.try,.prac-qstem) table.ref.cards td::before{content:none}
  :is(.wg.exam,.wg.try,.prac-qstem) .tblwrap:has(table.ref.cards){width:fit-content;max-width:100%}
}
/* the top bar: column switch, notes, timer */
.tbtn{display:inline-flex;align-items:center;gap:.3rem;border:1px solid var(--rule);background:var(--bench);color:var(--ink);height:2.1rem;padding:0 .5rem;cursor:pointer;font-family:var(--f-m);font-size:.78rem;touch-action:manipulation}
.tbtn svg{width:1.15rem;height:1.15rem;flex:none}
.tbtn.on{background:var(--navy);color:var(--on-navy);border-color:var(--navy)}
#timerbtn.run{background:var(--exam-bg);color:var(--exam-ink);border-color:var(--exam-bg)}
#timerbtn b{font-weight:700;font-variant-numeric:tabular-nums}
#timerbtn b:empty{display:none}
#laysw{display:none;border:1px solid var(--rule)}
#laysw button{border:0;background:var(--bench);color:var(--dim);width:2.1rem;height:2.1rem;cursor:pointer;display:grid;place-items:center}
#laysw button+button{border-left:1px solid var(--rule)}
#laysw button.on{background:var(--navy);color:var(--on-navy)}
#laysw svg{width:1.1rem;height:1.1rem}
.topwrap{gap:.4rem}
@media (min-width:1100px){#laysw{display:inline-flex}}
/* the side view (desktop) */
#side{display:none}
@media (min-width:1100px){
  body.lay-left main#app,body.lay-right main#app{margin-left:1rem!important;margin-right:auto!important}
  body.lay-right main#app{margin-left:auto!important;margin-right:1rem!important}
  body.lay-left #side,body.lay-right #side{display:flex;flex-direction:column;gap:.8rem;position:fixed;top:calc(var(--toph) + .6rem);bottom:calc(var(--navh) + .6rem);
    width:calc(100vw - min(50rem,calc(100vw - 2rem)) - 3.2rem);overflow-y:auto;overscroll-behavior:contain;z-index:60;padding:.1rem .2rem .6rem}
  body.lay-left #side{right:.9rem} body.lay-right #side{left:.9rem}
  body.lay-left #pins,body.lay-right #pins{display:none}
}
.sd-sec{border:3px double var(--rule);background:var(--bench);padding:.55rem .65rem .65rem}
.sd-h{display:flex;align-items:center;gap:.5rem;font-family:var(--f-m);font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:var(--blue);font-weight:700;margin:0 0 .45rem}
.sd-h small{font-family:var(--f-b);letter-spacing:0;text-transform:none;font-size:.85rem;color:var(--dim);font-weight:400;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.sd-empty{color:var(--faint);font-style:italic;margin:.2rem 0}
#side-pins{display:flex;flex-direction:column;gap:.55rem}
#side-pins:has(.pin) .sd-empty{display:none}
body.strip #pins{top:calc(var(--toph) + 12.5vh + .5rem)}
#side-pins .pin{position:static;width:auto;max-width:none;max-height:none;box-shadow:none;border:2px solid var(--navy)}
#side-pins .pin .pingrip{display:none}
#side-pins .pin .pinh{cursor:default}
#side-pins .pin .pinb{max-height:26rem}
/* notes */
.ntag{display:inline-flex;border:1px solid var(--rule)}
.ntag button{border:0;background:var(--paper);color:var(--dim);font-family:var(--f-m);font-size:.74rem;padding:.3rem .6rem;cursor:pointer;min-height:2rem;touch-action:manipulation}
.ntag button+button{border-left:1px solid var(--rule)}
.ntag button.on[data-ntag="createday"]{background:var(--navy);color:var(--on-navy)}
.ntag button.on[data-ntag="review"]{background:var(--exam-bg);color:var(--exam-ink)}
#note-in{display:block;width:100%;box-sizing:border-box;margin:.45rem 0;min-height:5.5rem;resize:vertical;border:1px solid var(--rule);background:var(--paper);color:var(--ink);
  font-family:var(--f-b);font-size:16px;line-height:1.4;padding:.45rem .55rem}
.nb-row{display:flex;flex-wrap:wrap;gap:.4rem;align-items:center}
.nb-st{flex:1;font-family:var(--f-m);font-size:.7rem;color:var(--faint);min-width:5rem}
#note-list{display:flex;flex-direction:column;gap:.4rem;margin-top:.6rem}
.nl-g{font-family:var(--f-d);font-weight:700;color:var(--blue);font-size:.92rem;margin:.35rem 0 0}
.nitem{display:flex;gap:.45rem;align-items:flex-start;border:1px solid var(--rule-soft);background:var(--paper);padding:.35rem .45rem;cursor:pointer}
.nitem.cur{border-color:var(--navy);box-shadow:inset 3px 0 0 var(--navy)}
.nitem .nt{flex:none;font-family:var(--f-m);font-size:.6rem;letter-spacing:.06em;text-transform:uppercase;padding:.12rem .35rem;color:#fff;background:var(--navy)}
.nitem .nt.review{background:var(--exam-bg)}
.nitem .nx{flex:1;min-width:0}
.nitem .nx p{margin:0;white-space:pre-wrap;word-break:break-word}
.nitem .nx small{display:block;color:var(--faint);font-size:.78rem}
.nitem .ndel{flex:none;border:0;background:none;color:var(--faint);cursor:pointer;font-size:.9rem;width:1.8rem;height:1.8rem}
/* the phone: the notes strip (one eighth of the screen) while a Reading topic is open; notes as a sheet */
#nstrip{display:none}
@media (max-width:1099px){
  body.strip #nstrip{display:flex;flex-direction:column;gap:.25rem;position:fixed;left:0;right:0;top:var(--toph);height:12.5vh;min-height:5.6rem;z-index:70;
    background:var(--bench);border-bottom:3px double var(--rule);padding:.3rem .5rem;box-sizing:border-box}
  body.strip main#app{padding-top:calc(12.5vh + .2rem)}
  #nstrip .ns-row{display:flex;gap:.35rem;align-items:center}
  #nstrip input{flex:1;min-width:0;font-size:16px;font-family:var(--f-b);border:1px solid var(--rule);background:var(--paper);color:var(--ink);height:2.1rem;padding:0 .5rem}
  #nstrip .ntag button{padding:.25rem .45rem;min-height:2.1rem}
  #nstrip .ns-chips{display:flex;gap:.35rem;overflow-x:auto;overflow-y:hidden;flex:1;min-height:0;align-items:center;scrollbar-width:none}
  #nstrip .ns-chips::-webkit-scrollbar{display:none}
  #nstrip .chip{flex:none;max-width:14rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;border:1px solid var(--rule);background:var(--paper);font-size:.85rem;padding:.15rem .45rem;cursor:pointer}
  #nstrip .chip b{font-family:var(--f-m);font-size:.6rem;margin-right:.3rem;color:var(--blue)}
  #nstrip .chip.review b{color:rgb(var(--green-rgb))}
  #nstrip .chip.cur{border-color:var(--navy)}
  #nstrip .ns-empty{color:var(--faint);font-size:.82rem;font-style:italic}
  body.side-sheet #side{display:flex;flex-direction:column;gap:.7rem;position:fixed;left:0;right:0;top:var(--toph);bottom:var(--navh);z-index:110;overflow-y:auto;
    background:var(--void);padding:.6rem .6rem 1rem;overscroll-behavior:contain}
  body.side-sheet #side .sd-pins{display:none}
}
#notesbtn.on{background:var(--navy);color:var(--on-navy)}
/* the study timer */
#gtimer{position:fixed;z-index:121;display:none;right:1rem;top:calc(var(--toph) + .5rem);width:17rem;background:var(--bench);border:3px double var(--navy);box-shadow:0 12px 34px rgba(0,0,0,.28)}
#gtimer.show{display:block}
#gtimer .gt-h{display:flex;align-items:center;background:var(--navy);color:var(--on-navy);padding:.3rem .45rem .3rem .65rem;cursor:move;touch-action:none}
#gtimer .gt-h b{flex:1;font-family:var(--f-m);font-size:.74rem;letter-spacing:.12em;text-transform:uppercase}
#gtimer .gt-h button{border:0;background:rgba(255,255,255,.15);color:var(--on-navy);width:1.8rem;height:1.6rem;cursor:pointer}
#gtimer .gt-b{padding:.7rem .8rem .8rem;text-align:center}
#gtimer .gt-t{font-family:var(--f-m);font-size:2.2rem;font-weight:700;font-variant-numeric:tabular-nums;color:var(--ink);letter-spacing:.02em}
#gtimer .gt-go{margin:.45rem 0 .3rem;width:100%;min-height:2.6rem;font-size:.9rem}
#gtimer .gt-go.stop{background:var(--coral);color:#fff;border-color:var(--coral)}
#gtimer .gt-day{font-family:var(--f-m);font-size:.74rem;color:var(--dim)}
@media (max-width:640px){#gtimer{left:.5rem;right:.5rem;width:auto}}
/* Settings > Sessions: a day view */
.sess-nav{display:flex;align-items:center;gap:.5rem;margin:.2rem 0 .5rem}
.sess-nav b{flex:1;text-align:center;font-family:var(--f-d);font-size:1.02rem}
.sess-nav button{min-width:2.4rem;min-height:2.2rem}
.sess-sum{font-family:var(--f-m);font-size:.76rem;color:var(--dim);margin:0 0 .5rem;text-align:center}
.sess-cal{position:relative;height:26rem;overflow-y:auto;border:1px solid var(--rule);background:var(--paper)}
.sess-grid{position:relative;height:calc(24 * 3rem);margin-left:3.3rem;border-left:1px solid var(--rule)}
.sess-hr{position:absolute;left:-3.3rem;right:0;height:0;border-top:1px solid var(--rule-soft)}
.sess-hr span{position:absolute;left:.3rem;top:-.55rem;font-family:var(--f-m);font-size:.66rem;color:var(--faint);background:var(--paper);padding:0 .15rem}
.sess-ev{position:absolute;left:.3rem;right:.4rem;background:rgba(var(--teal-rgb),.22);border:1px solid var(--teal);border-left:4px solid var(--teal);
  padding:.1rem .4rem;font-family:var(--f-m);font-size:.68rem;color:var(--ink);overflow:hidden;min-height:1.1rem;box-sizing:border-box}
.sess-ev.live{background:rgba(var(--coral-rgb),.18);border-color:var(--coral)}
.sess-now{position:absolute;left:0;right:0;border-top:2px solid var(--coral)}
.sess-now::before{content:'';position:absolute;left:-5px;top:-5px;width:8px;height:8px;background:var(--coral);border-radius:50%!important}
"""

# ------------------------------------------------------------------ the logo (an icon of the day's theme)
# A Prussian-blue drafting grid with a signal-yellow return arrow around a white tick: come back, and check again.
ICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" fill="#143A5A"/>
<path d="M8 16h48M8 32h48M8 48h48M16 8v48M32 8v48M48 8v48" stroke="#2C5A80" stroke-width="1"/>
<path d="M45.5 18.5 A17 17 0 1 0 49 32" fill="none" stroke="#F2B632" stroke-width="4" stroke-linecap="square"/>
<path d="M41 13.5 L49.5 17.5 L45 25.5" fill="none" stroke="#F2B632" stroke-width="4" stroke-linecap="square" stroke-linejoin="miter"/>
<path d="M23.5 32.5 l6 6 l11 -12.5" fill="none" stroke="#F7F5EF" stroke-width="4.2" stroke-linecap="square"/>
</svg>"""


def write_icons():
    (OUTDIR / "icon.svg").write_text(ICON_SVG)
    for size, name, pad in ((192, "icon-192.png", 0), (512, "icon-512.png", 0),
                            (192, "icon-maskable-192.png", 1), (512, "icon-maskable-512.png", 1)):
        out = OUTDIR / name
        if pad:
            subprocess.run(["magick", "-background", "#143A5A", "-density", "600", str(OUTDIR / "icon.svg"),
                            "-resize", "%dx%d" % (int(size * .8), int(size * .8)), "-gravity", "center",
                            "-extent", "%dx%d" % (size, size), str(out)], check=True)
        else:
            subprocess.run(["magick", "-background", "none", "-density", "600", str(OUTDIR / "icon.svg"),
                            "-resize", "%dx%d" % (size, size), str(out)], check=True)


# ------------------------------------------------------------------ scripts
# Declarations here come later in the same IIFE as the review's own, so they replace pick(), restoreIn(),
# gradeMulti(), gradeNat(), fill(), paint(), openCalc() and closeCalc().
DAY_JS = ((DAY / "reader_day.js").read_text().replace("__DAYLABEL__", DAYLABEL).replace("__DAYNAME__", DAYNAME)
          .replace("__BRAND__", BRAND))

LAY_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="4" width="19" height="16" fill="none" stroke="currentColor" stroke-width="1.6"/>'
            '<rect x="%s" y="6.5" width="8" height="11" fill="currentColor"/></svg>')
TOP_TOOLS = (
    '<div id="laysw" role="group" aria-label="Reading column">'
    '<button type="button" data-lay="left" title="Column at the left, side view at the right">%s</button>'
    '<button type="button" data-lay="centre" title="Column in the centre">%s</button>'
    '<button type="button" data-lay="right" title="Column at the right, side view at the left">%s</button></div>'
    '<button type="button" class="tbtn" id="notesbtn" title="Notes" aria-label="Notes"><svg viewBox="0 0 24 24" aria-hidden="true">'
    '<path d="M4 20h4l10.5-10.5-4-4L4 16v4zM13.5 7l4 4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg></button>'
    '<button type="button" class="tbtn" id="timerbtn" title="Study timer" aria-label="Study timer"><svg viewBox="0 0 24 24" aria-hidden="true">'
    '<circle cx="12" cy="13.5" r="7.5" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M12 13.5V9.5M10 2.8h4M18.2 6.6l1.4-1.4" '
    'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="square"/></svg><b id="timert"></b></button>'
) % (LAY_ICON % "4.5", LAY_ICON % "8", LAY_ICON % "11.5")
SESS_CARD = (
    '<div class="set-card" id="sesscard">\n    <h3>Sessions</h3>\n'
    '    <div class="sess-nav"><button type="button" class="btn" data-sday="-1" aria-label="Previous day">‹</button><b id="sess-date"></b>'
    '<button type="button" class="btn" data-sday="1" aria-label="Next day">›</button></div>\n'
    '    <p class="sess-sum" id="sess-sum"></p>\n    <div class="sess-cal" id="sess-cal"></div>\n   </div>\n   ')


def patch_page():
    """Point the review page template at this day: brand and logo, headline, storage, sync path, theme,
    the day-reader scripts, the practice paper with worked solutions; no study-mode and topic settings, no old calculator."""
    old_fonts = re.search(r'href="(https://fonts\.googleapis\.com/css2[^"]*)"', BRH.TEMPLATE)[1]
    old_calc = re.search(r'<div id="calc-dock".*?\n</div>\n(?=<div id="lb")', BRH.TEMPLATE, re.S)[0]
    logo = '<img class="logo" src="icon.svg" alt="" width="28" height="28">'
    reps = [
        (BRH.TEMPLATE, "TEMPLATE", [
            ("localStorage.getItem('w2rev_v1'", "localStorage.getItem('%s'" % STORE_KEY),
            ("<h1>Week 2 <em>Review</em></h1>",
             '<p class="kick">GATE DA · weekly review</p><h1>Week 3 <em>Review</em></h1>'),
            ('<button class="iconbtn" id="calcbtn"', TOP_TOOLS + '<button class="iconbtn" id="calcbtn"'),
            ('<div class="set-card">\n    <h3>Cloud sync &amp; app</h3>', SESS_CARD + '<div class="set-card">\n    <h3>Cloud sync &amp; app</h3>'),
            ('<span class="brand" id="brand"><span>', '<span class="brand" id="brand">%s<span>' % logo),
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
            ("Week 2 Cumulative Assessment", "Week 3 Cumulative Practice"),
            ("h.push('</div><div class=\"prac-revstatus '+stCls+'\">'+stTxt+'</div></div></div>');",
             "h.push('</div><div class=\"prac-revstatus '+stCls+'\">'+stTxt+'</div>'+(q.sol?'<details class=\"reveal sol\"'+(isOk?'':' open')+"
             "'><summary><span>Worked solution</span></summary><div class=\"rb\">'+q.sol+'</div></details>':'')+'</div></div>');"),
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
  "name": "GATE Review · Week 3",
  "short_name": "GATE Review",
  "description": "GATE DA Week 3 review: sixteen worked previous-year questions, new GATE-level problems, the Week 2 practice repair, spaced practice and a 100-question practice paper.",
  "start_url": "%(scope)s",
  "scope": "%(scope)s",
  "display": "standalone",
  "background_color": "#EEEAE1",
  "theme_color": "#143A5A",
  "icons": [
    { "src": "icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any" },
    { "src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any" },
    { "src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any" },
    { "src": "icon-maskable-192.png", "sizes": "192x192", "type": "image/png", "purpose": "maskable" },
    { "src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ],
  "shortcuts": [
    { "name": "Read", "url": "%(scope)s#read" },
    { "name": "Practice paper", "url": "%(scope)s#practice" },
    { "name": "Cue cards", "url": "%(scope)s#cards" },
    { "name": "Saved for later", "url": "%(scope)s#saved" }
  ]
}
"""


def write_shell():
    (OUTDIR / "manifest.webmanifest").write_text(MANIFEST % dict(scope=SCOPE))
    sw = (REVIEW / "sw.js").read_text()
    sw = re.sub(r"var VERSION = 'w2rev-gate-v\d+';", "var VERSION = '%s';" % SW_VERSION, sw)
    for a, b_ in (("Week 2 Review app shell service worker (scoped to /review/gate/)",
                   "Week 3 Review app shell service worker (scoped to %s)" % SCOPE),
                  ("k.indexOf('w2rev-gate-') === 0 && k !== VERSION",
                   "(k.indexOf('w3rev-gate-') === 0 || k.indexOf('w2rev-gate-') === 0) && k !== VERSION")):
        if sw.count(a) != 1:
            sys.exit("sw.js: expected one '%s'" % a)
        sw = sw.replace(a, b_)
    (OUTDIR / "sw.js").write_text(sw)
    write_icons()


def patch_main():
    """The review's main() puts the rendered maths into stems and options; do the same for the solutions."""
    import inspect
    src = inspect.getsource(BRH.main)
    a = 'q["opts"] = [[l, put(h)] for l, h in q["opts"]]'
    if src.count(a) != 1:
        sys.exit("build_review_html.main changed: cannot add practice solutions")
    ind = src[:src.index(a)].split("\n")[-1]
    src = src.replace(a, a + "\n" + ind + 'q["sol"] = put(q.get("sol", ""))')
    exec(compile(src, "build_review_html.main", "exec"), BRH.__dict__)


def main():
    OUTDIR.mkdir(exist_ok=True)
    unique_keys()
    BR.parse_source = parse_source
    BRH.HERE = HERE
    BRH.OUT = OUTDIR / "index.html"
    BRH.BRAND = BRAND
    BRH.PARTS = PARTS
    BRH.Book = DayBook
    patch_page()
    patch_main()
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
    print("parts:", ", ".join(PARTS))


if __name__ == "__main__":
    main()
