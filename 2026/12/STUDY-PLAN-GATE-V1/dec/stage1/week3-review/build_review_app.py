"""Build app/index.html: the Week 3 review as an interactive web app (served at /review/gate/).

Sources: review_sources/w3d1.md ... w3d4.md (Part A, one section per reading), w2-repair.md (Part B, the Week 2
practice-paper repair), spaced.md (Part C), written in the Week 2 review dialect (see ../week2-review/build_review.py)
plus the day-reader boxes (:::pq, :::see, :::card, :::cue path|alt, :::check msq). practice.md holds the 100-question
practice paper (6 sets, MCQ, answer key and worked solution), shown in the Practice tab.

The renderer is ../week2-review/build_review_html.py, patched only from here (so /review/gate-2/, the Week 2 review,
does not change). The reader mechanics are those of the newest day reader (week4/day3): topic Evaluate buttons, twins
of wrong answers, the attempt log, notes with drawn formulas and terms, one study timer for all devices, the coloured
code editor, progress with a forecast, the GATE calculator, pins and the side view.

  twins.md         for each check and practice question the same question with new values (:::twin / :::twinpq), hidden in
                   the page until the original was evaluated and was not right; the id is <original>t
  verify_keys.py   works out every key by code (originals, twins, the paper); one difference stops the build
  TERMS            the definition a tap on a term puts into the notes
  :::look          <-> splits the steps from the picture, <#> starts the line with numbers, the last paragraph is the
                   closing sentence; \\qa{..} .. \\qd{..} and [[a:..]] give one quantity its colour
The builder also stops when one letter holds more than 40 percent of the single-answer keys of a part, of its twins or
of a practice set, and when a reading names a source or a source number.

Run: python3 make_figs.py && python3 build_review_app.py     (writes app/: index.html, manifest, service worker, icons)
Test: NODE_PATH=~/.cache/review-html/node_modules node test_review_app.js
"""
import json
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

sys.path.insert(0, str(HERE))

import build_review as BR          # noqa: E402
import questions                   # noqa: E402
import verify_keys                 # noqa: E402
import build_review_html as BRH    # noqa: E402

PARTS = [p for p in ("w3d1", "w3d2", "w3d3", "w3d4", "w2-repair", "spaced") if (SRC / f"{p}.md").exists()]
DAYNAME = "week3"
BRAND = "Week 3 Review"
DAYLABEL = "W3R"
STORE_KEY = "gate_w3rev_v1"
CLOUD_PATH = "gate_week3_review"
SCOPE = "/review/gate/"
SW_VERSION = "w3rev-gate-v2"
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


# a reading never sends the reader to a book: sources stand only in the task files
SOURCE_WORDS = re.compile(r"Thomas|Strang|Cormen|CLRS|Goodrich|\bRoss\b|\bRice\b|Deisenroth|Bishop|Korth|Silberschatz|Rosen|Boyd|\bHan\b|textbook|§|"
                          r"\b(?:Theorem|Lemma|Corollary|Section|Chapter|Exercise|Figure|Example|Eq\.|Equation|Remark)\s*\(?\d", re.I)


def no_sources(path):
    for k, line in enumerate(path.read_text().split("\n"), 1):
        m = SOURCE_WORDS.search(line)
        if m:
            sys.exit("%s:%d names a source or a source number (%r): show the result here instead" % (path.name, k, m[0]))


TWINS = questions.twins()
ORIG = questions.originals()
TWINS_USED = []


def twin_keys():
    """The key spread of the twins of each part."""
    for part in PARTS:
        key_spread("twins of " + part, [w["key"].upper() for q, w in TWINS.items()
                                        if ORIG[q]["type"] != "NAT" and re.fullmatch(re.escape(part) + r"-\d+-\d+", q)])


def quantities(tex):
    r"""\\qa{..} -> \\class{qa}{..}: one colour for one quantity, set by the page's CSS (light and dark)."""
    return re.sub(r"\\q([abcd])\{", r"\\class{q\1}{", tex)


# ------------------------------------------------------------------ term definitions for the notes
TERMS_ = {
    "many to many": r"A relationship in which one entity of each set can be linked to many entities of the other set. It always needs its own table",
    "one-to-many": r"A relationship in which one entity of the first set can have many partners, and each entity of the second set has at most one",
    "many to one": r"A relationship in which each entity of the first set has at most one partner in the second set. The key of the partner can stand as a column in the table of the \"many\" side",
    "total participation of": r"Every entity of $E$ takes part in the relationship at least once",
    "trivial": r"A dependency $\alpha\to\beta$ with $\beta\subseteq\alpha$: the right side is already in the left side, so it always holds",
    "superkey": r"A set of columns whose values are different in any two rows. It gives every other column",
    "candidate key": r"A superkey with no column too many: without any one of its columns it is no longer a superkey",
    "orthonormal": r"Vectors of length 1 that are perpendicular to each other: $q_i^Tq_j=0$ for $i\ne j$ and $q_i^Tq_i=1$",
    "linearly independent": r"Vectors of which none can be made from the others: $c_1v_1+\dots+c_kv_k=0$ holds only when all $c_i=0$",
    "orthonormal basis of": r"$n$ orthonormal vectors in $\mathbb{R}^n$. Every vector of the space is a combination of them",
    "deviation": r"A value minus the mean: $x_i-\bar x$. The deviations of a data set add up to 0",
    "select": r"$\sigma_{condition}(r)$ keeps the rows of $r$ that satisfy the condition",
    "project": r"$\Pi_{columns}(r)$ keeps the listed columns. Equal rows become one row",
    "cartesian product": r"$r\times s$ pairs every row of $r$ with every row of $s$: $n_r\cdot n_s$ rows",
    "natural join": r"$r\bowtie s$ pairs the rows that agree on every column the two tables share. The shared columns stand once in the result",
    "left-hand derivative": r"The slope from the left at $a$: $f'_-(a)=\lim_{h\to0^-}\frac{f(a+h)-f(a)}{h}$",
    "right-hand derivative": r"The slope from the right at $a$: $f'_+(a)=\lim_{h\to0^+}\frac{f(a+h)-f(a)}{h}$",
    "referencing": r"The referencing table holds the foreign key. Each of its values must be there in the table it points to",
    "referenced": r"The referenced table holds the key that a foreign key points to",
    "on delete cascade": r"When a row of the referenced table is deleted, the rows that point to it are deleted too, and so on",
    "dividend": r"In $r\div s$ the table $r$: pairs of a candidate and a value",
    "divisor": r"In $r\div s$ the table $s$: the list of values each candidate must have",
    "checklist": r"The divisor $s$ of a division: the values each candidate must have",
    "quotient": r"The result of $r\div s$: the candidates that are paired in $r$ with every value of $s$",
    "local minimum": r"A point $c$ with $f(c)\le f(x)$ for every $x$ near $c$",
    "global": r"A global minimum at $c$ means $f(c)\le f(x)$ for every $x$ of the domain, not only near $c$",
    "strictly convex": r"A strictly convex function lies below each of its chords, except at the two ends. It has at most one minimum point",
    "mutate": r"To change the object itself. Every name that points to the object sees the change",
    "rebinds": r"$=$ makes a name point to another object. The old object and its other names stay as they are",
    "admissible": r"A heuristic $h$ that never says more than the true remaining cost: $h(n)\le h^*(n)$",
}
TERMS_["many-to-many"] = TERMS_["many to many"]
TERM_NAMES = {"total participation of": "Total participation", "orthonormal basis of": "Orthonormal basis"}    # in the text a formula follows
TERMS = {}


def terms_ready():
    """TERMS_ -> what the page needs: {term as the page shows it, in small letters: [Name, definition]}."""
    for k, dfn in TERMS_.items():
        if dfn.count("$") % 2 or "**" in dfn:
            sys.exit("the definition of %r is not clean" % k)
        TERMS[k] = [TERM_NAMES.get(k, k[0].upper() + k[1:]), dfn if dfn.endswith((".", "$")) else dfn + "."]


def parse_source(name):
    no_sources(SRC / f"{name}.md")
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
    # "in": already in a row, so a second pass over the same page part changes nothing
    return TCAPRUN.sub(lambda m: '<div class="tblrow">%s</div>' % m[0].strip().replace('class="tcap"', 'class="tcap in"'), h)


class DayBook(BRH.Book):
    def inline(self, text, plain=False):
        s = super().inline(text, plain)
        s = re.sub(r"!!(.+?)!!", r'<b class="warnm">\1</b>', s)
        s = re.sub(r"\[\[([abcd]):(.+?)\]\]", r'<span class="q\1">\2</span>', s)
        # the shared renderer takes "Line.." for a line label and a question in bold for a term
        s = s.replace('<b class="lab">Linear', '<b class="term">Linear')
        s = re.sub(r'<b class="term">([^<]*\?)</b>', r'<b class="lab">\1</b>', s)
        return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)

    def m(self, tex, display=False):
        return super().m(quantities(tex), display)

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
        html_ = group_tables(super().section_html(sec))
        return html_.replace('data-next>Next: ', 'data-next>✓ Done · next: ')

    @staticmethod
    def as_msq(html_, tag_from, tag_to):
        html_ = html_.replace('<div class="opts">', '<div class="opts multi">', 1)
        html_ = html_.replace('<span class="tag">%s</span>' % tag_from, '<span class="tag">%s</span>' % tag_to, 1)
        return html_

    def twin(self, qid, kind, args):
        """The twin of question qid, drawn as its original. It takes the id <qid>t and no number, and waits in a hidden
        home until the original was evaluated and was not right."""
        w = TWINS[qid]
        TWINS_USED.append(qid)
        keep = (self.qn, self.sec_check, dict(self.counts))
        opts = ["%s(%s) %s" % ("- " if kind == "pq" else "", l, t) for l, t in w["opts"]]
        items = BR.parse_blocks(w["stem"].split("\n") + opts)
        key = ", ".join("(%s)" % l for l in w["key"]) if w["opts"] else ""
        ans = ("ans", "Solution" if kind == "pq" else "Check",
               BR.parse_blocks([("**%s** " % key if kind == "check" else "") + w["sol"]]))
        if kind == "pq":
            args = "|".join([args.split("|")[0], ",".join(w["key"]) if w["opts"] else w["key"], "twin"])
        out = self.draw(kind, args, items, ans)
        old = "%s-%d" % (self.sid, keep[0])
        self.qn, self.sec_check = keep[0], keep[1]
        self.counts.clear()
        self.counts.update(keep[2])
        if out.count(' id="%s"' % old) != 1:
            sys.exit("twin of %s: id not found" % qid)
        out = out.replace(' id="%s"' % old, ' id="%st" data-twin="%s"' % (qid, qid), 1)
        out = out.replace('<div class="wg q ', '<div class="wg q twin ', 1)
        out = re.sub(r'<span class="tag">[^<]*</span>', '<span class="tag">Same question, new values%s</span>' % (
            " · MSQ" if "opts multi" in out else ""), out, count=1)
        return '<div class="twinhome" data-for="%s">%s</div>' % (qid, out)

    def box(self, kind, args, items, ans=None):
        qid = "%s-%d" % (self.sid, self.qn)
        out = self.draw(kind, args, items, ans)
        if kind in ("check", "pq"):
            if ' id="%s"' % qid not in out:
                sys.exit("%s: the page gives this question another id" % qid)
            if qid in TWINS:
                out += self.twin(qid, kind, args)
        return out

    def draw(self, kind, args, items, ans=None):
        if kind == "check":
            out = super().box(kind, "", items, ans)
            if args.strip() == "msq":
                m = re.search(r'<span class="tag">(Check \d+ / \d+)</span>', out)
                out = self.as_msq(out, m[1], m[1] + " · MSQ")
                out = out.replace('class="wg q check"', 'class="wg q check msq"', 1)
            return group_tables(out)
        if kind == "exam":
            # the review renderer marks an MSQ exam question as multi itself
            return group_tables(super().box(kind, args, items, ans))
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
        if kind == "look":
            parts, cur = {"steps": [], "pic": [], "num": []}, "steps"
            for it in items:
                mark = it[1] if it[0] == "para" else None
                if mark == ["<->"]:
                    cur = "pic"
                elif mark == ["<#>"]:
                    cur = "num"
                else:
                    parts[cur].append(it)
            if not parts["steps"] or len(parts["num"]) < 2:
                sys.exit("%s: a Just look box needs steps, a line with numbers and a closing sentence (%s)" % (self.sec_title, args))
            pic = '<div class="lkp">%s</div>' % self.render(parts["pic"]) if parts["pic"] else ""
            return ('<div class="note look"><div class="nh">Just look · %s</div><div class="lookrow"><div class="lks">%s</div>%s</div>'
                    '<div class="lookex"><b class="lkl">With numbers</b>%s</div><div class="lkend">%s</div></div>'
                    % (self.inline(args), self.render(parts["steps"]), pic, self.render(parts["num"][:-1]), self.render(parts["num"][-1:])))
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

    def table(self, rows):
        """A narrow table with long heads stays a table on the phone (the heads wrap); cards only for long cells."""
        out = super().table(rows)
        if 'class="ref cards"' in out and len(rows[0]) <= 4 and all(len(c) <= 12 for r in rows[1:] for c in r) and all(len(w) <= 12 for c in rows[0] for w in c.split()):
            out = re.sub(r' data-lbl="[^"]*"', "", out.replace('class="ref cards"', 'class="ref matrix wraph"'))
        return out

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
        if kind == "math" and "&&" in data and data.strip().startswith(r"\begin{aligned}") and data.strip().endswith(r"\end{aligned}"):
            # a derivation with a reasons column: on the phone each reason stands under its step, so the letters stay large
            st = re.sub(r"\s*\\tag\{(\w+)\}", r"\\qquad(\1)", data.strip())
            return ('<div class="wdm"><div class="dm">%s</div></div><div class="ndm"><div class="dm">%s</div></div>'
                    % (self.m(st, True), self.m(BRH._stacked_aligned(st), True)))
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
  --lead:#C5C2B8; --qa:#1B4F8A; --qb:#B03A1E; --qc:#7B2F8E; --qd:#1F6B3A;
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
  --lead:#34424F; --qa:#9CC4F5; --qb:#FF9E85; --qc:#E0A6F0; --qd:#8FD9A8;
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
.cue .cimg{background:var(--plate);aspect-ratio:auto}
.cue .cimg img{height:auto;object-fit:contain}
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

/* ===== the parts of the newest day readers: twins, terms, notes, progress, quantities, the editor ===== */
table.wraph th{max-width:7.5rem;white-space:normal}
.seep:has(>.tblwrap){flex:0 1 auto;max-width:100%}
.ua span svg{max-height:1.5em;width:auto;vertical-align:middle}
/* a term with a definition: tap it to put it into the notes */
b.term.tt{cursor:pointer;text-decoration:underline dotted 1.5px;text-underline-offset:3px;touch-action:manipulation}
b.term.tt.in{text-decoration-style:solid}
/* twins: hidden at home, shown inside a wrong-answer card */
.twinhome{display:none}
.wrong>.wg.twin{margin:.7rem 0 .1rem;border:1.5px solid var(--mustard);background:var(--bench)}
.wrong>.wg.twin .wh .tag{background:rgb(var(--mustard-rgb));color:var(--on-accent);padding:.12rem .5rem}
.wg.twin:not(.graded) details.reveal{display:none!important}
.wg.twin.graded details.reveal{display:block!important}
.twinbar{display:flex;gap:.45rem;flex-wrap:wrap;margin-top:.5rem}
/* Python boxes can be edited and reset */
.ex textarea{display:block;width:100%;box-sizing:border-box;border:0;border-top:2px solid var(--mustard);background:var(--bench);color:var(--ink);padding:.6rem .8rem;
  font-family:var(--f-m);line-height:1.55;tab-size:4;white-space:pre;overflow:auto;resize:vertical}
.ex .exh{flex-wrap:wrap}
@media (max-width:1099px){.ex textarea{font-size:16px}}
/* pins in the side view: small ones side by side, then the next row */
#side-pins{flex-direction:row;flex-wrap:wrap;align-items:flex-start}
#side-pins .pin{flex:0 1 auto;width:auto;max-width:100%;min-width:9rem}
#side-pins .pin.gpin{flex:1 1 100%;width:100%}
#side-pins .sd-empty{flex:1 1 100%}
#side-pins .pin .pinh{contain:inline-size}   /* the title never makes a small pin wide */
#side-pins .pin .pinb .cimg{max-width:9.5rem}
@media(max-width:700px){.pin:not(.sized){max-height:56vh}}   /* a new pin leaves room to read under it; the grip makes it larger */
/* titles and table heads hold maths (ax² + bx + c, x): never in capitals */
.note .nh,table.ref th,table.ref.cards td::before,.pin .pinh span{text-transform:none;letter-spacing:.02em;font-size:.76rem}
table.ref.cards td::before{font-family:var(--f-b);font-size:.74rem;letter-spacing:0}
/* notes: sort, place, terms */
.nl-top{display:flex;align-items:center;gap:.5rem;margin:.7rem 0 .1rem}
.nl-top b{flex:1;font-family:var(--f-m);font-size:.66rem;letter-spacing:.05em;text-transform:uppercase;color:var(--dim)}
.nl-top select{font-family:var(--f-b);font-size:16px;border:1px solid var(--rule);background:var(--paper);color:var(--ink);min-height:2.2rem;padding:0 .4rem}
.nitem .npos{display:block;border:0;background:none;color:rgb(var(--green-rgb));font:inherit;font-size:.78rem;text-align:left;padding:.2rem 0 0;cursor:pointer;text-decoration:underline;text-underline-offset:2px}
.nitem .nt.term{background:rgb(var(--mustard-rgb));color:var(--on-accent)}
.nitem .ndef{cursor:text;touch-action:manipulation}
.nitem textarea{display:block;width:100%;box-sizing:border-box;min-height:4.5rem;font-family:var(--f-b);font-size:16px;border:1px solid var(--teal);background:var(--bench);color:var(--ink);padding:.35rem .45rem}
.nitem .nreset{margin-top:.3rem;min-height:2rem}
#nstrip .chip.term b{color:rgb(var(--mustard-rgb))}
/* Settings > Progress and forecast */
.prog-line{margin:.1rem 0 .5rem}
.prog-line b{font-family:var(--f-b);font-size:1.35rem;color:var(--ink)}
.prog-plot{position:relative;background:var(--bench);border:1px solid var(--rule-soft);touch-action:pan-y}
.prog-plot svg{display:block;width:100%;height:auto;overflow:visible}
.prog-plot text{font-family:var(--f-b);font-size:11px;fill:var(--dim)}
.prog-plot .gl{stroke:var(--rule-soft);stroke-width:1;fill:none} .prog-plot .ax{stroke:var(--rule);stroke-width:1;fill:none}
.prog-plot .m{stroke:var(--teal);stroke-width:2;fill:none;stroke-linejoin:round} .prog-plot .f{stroke:var(--mustard);stroke-width:2;fill:none;stroke-dasharray:6 5}
.prog-plot .pt{fill:var(--teal);stroke:var(--bench);stroke-width:2} .prog-plot .pf{fill:var(--mustard);stroke:var(--bench);stroke-width:2}
.prog-plot .xh{stroke:var(--faint);stroke-width:1}
.prog-tip{position:absolute;pointer-events:none;background:var(--navy);color:var(--on-navy);font-size:.78rem;padding:.25rem .5rem;white-space:nowrap;transform:translate(-50%,-130%)}
.prog-leg{display:flex;gap:1.1rem;flex-wrap:wrap;font-size:.82rem;color:var(--dim);margin:.1rem 0 .4rem}
.prog-leg i{display:inline-block;width:1.4rem;height:0;border-top:2px solid var(--teal);vertical-align:middle;margin-right:.35rem}
.prog-leg i.f{border-top:2px dashed var(--mustard)}
#progcard details{margin-top:.5rem} #progcard summary{cursor:pointer;color:var(--dim);font-size:.85rem}
#progcard .tblwrap{max-height:14rem;overflow:auto}
/* one colour for one quantity, in formulas and in words */
.qa{color:var(--qa);fill:var(--qa)} .qb{color:var(--qb);fill:var(--qb)} .qc{color:var(--qc);fill:var(--qc)} .qd{color:var(--qd);fill:var(--qd)}
span.qa,span.qb,span.qc,span.qd{font-weight:700}
/* Just look: the steps, the picture, a line with numbers, the closing sentence */
.lookrow{display:flex;flex-wrap:wrap;gap:.4rem 1.1rem;align-items:center}
.lks{flex:1 1 21rem;min-width:0} .lkp{flex:0 1 15rem;min-width:0;margin:0 auto}
.lkp .fig{margin:.2rem auto}
.lookex{margin:.55rem 0 0;padding:.45rem .7rem;background:var(--bench);border:1.5px solid var(--lead)}
.lookex .lkl{display:block;font-family:var(--f-m);font-size:.66rem;letter-spacing:.03em;color:rgb(var(--amber-rgb))}
.lookex p{margin:.2rem 0} .lkend{margin:.5rem 0 0;font-weight:700} .lkend p{margin:0}
@media (max-width:640px){.lks{flex-basis:100%}.lkp{flex-basis:15rem}}
code{font-family:var(--f-m);font-size:.84em}
.wg .opt .ot code,.wg p code{overflow-wrap:anywhere}
.nb:has(code){white-space:normal}
/* a note: the text has the full width; tag, time, place and icons stand in one line under it */
.nitem{display:block}
.nitem .nx{display:block}
.nmeta{display:flex;align-items:center;gap:.45rem;margin-top:.25rem;min-width:0}
.nmeta time{flex:none;font-family:var(--f-m);font-size:.66rem;color:var(--faint)}
.nitem .npos{flex:1 1 0;min-width:0;padding:.3rem 0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;touch-action:manipulation}
.nmeta .gap{flex:1}
.nitem .ndel,.nitem .nreset{flex:none;width:2.1rem;height:2.1rem;min-height:0;margin:0;padding:0;border:0;background:none;color:var(--dim);font-size:1.05rem;line-height:1;cursor:pointer;touch-action:manipulation}
#note-list.noplace .npos{display:none} #note-list.noplace .gap{display:block} .nmeta .npos+.gap{display:none}
#note-place.on{background:var(--navy);color:var(--on-navy);border-color:var(--navy)}
.nl-top .btn{min-height:2.2rem}
.ntex svg{display:inline-block;max-width:100%;overflow:visible} .chip .ntex svg{max-height:1.3em}
.nprev{border:1.5px dashed var(--rule);background:var(--bench);padding:.35rem .5rem;margin:.3rem 0 .45rem;font-size:.95em;word-break:break-word;white-space:pre-wrap}
.nprev:empty{display:none}
/* the code editor: the coloured script lies under a text field with clear letters */
.ex textarea,.edwrap .edhl{border:0;font-size:.74rem}
.edwrap{position:relative;border-top:2px solid var(--mustard);background:var(--bench);overflow:hidden}
.edwrap .edhl{position:absolute;inset:0;overflow:hidden;pointer-events:none}
.edwrap .edhl code{display:block;font:inherit;white-space:pre;will-change:transform}
.edwrap textarea{position:relative;background:transparent;color:transparent;caret-color:var(--ink);-webkit-text-fill-color:transparent}
.edwrap textarea::selection{background:rgba(var(--blue-rgb),.28)}
.edwrap .edhl,.edwrap textarea{margin:0;padding:.6rem .8rem;box-sizing:border-box;font-family:var(--f-m);font-weight:400;font-style:normal;line-height:1.55;letter-spacing:0;tab-size:4}
.edwrap .edhl *{font-weight:400!important;font-style:normal!important}   /* a bold or slanted letter would move the text away from the cursor */
@media (max-width:1099px){.edwrap textarea,.edwrap .edhl{font-size:16px}}
/* "What does it print?": Run and Edit only after the answer was graded */
.tunit:not(.evald) .wg.q:not(.twin) .ex .minibtn,.wg.twin:not(.graded) .ex .minibtn,.prac-qcard .prac-qstem .ex .minibtn{display:none!important}
.wg.exam .qa,.wg.exam .qb,.wg.exam .qc,.wg.exam .qd{color:inherit;fill:currentColor}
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


def day_js():
    """The day's script with the term definitions of TERMS_."""
    if DAY_JS.count("__TERMS__") != 1:
        sys.exit("reader_day.js: __TERMS__ is missing")
    return DAY_JS.replace("__TERMS__", json.dumps(TERMS, ensure_ascii=False).replace("</", "<\\/"))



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


PROG_CARD = (
    '<div class="set-card" id="progcard">\n    <h3>Progress and forecast</h3>\n    <p class="prog-line" id="prog-line"></p>\n'
    '    <div class="prog-leg"><span><i></i>Topics done</span><span><i class="f"></i>Forecast</span></div>\n'
    '    <div class="prog-plot" id="prog-plot"></div>\n    <details><summary>The numbers</summary><div id="prog-table"></div></details>\n   </div>\n   ')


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
            ('<div class="set-card">\n    <h3>Cloud sync &amp; app</h3>', PROG_CARD + SESS_CARD + '<div class="set-card">\n    <h3>Cloud sync &amp; app</h3>'),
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
            ("/* ---------------- cue cards (Leitner", day_js() + "/* ---------------- cue cards (Leitner"),
            # a graded paper set goes to the attempt log too
            ("  pracWarn=false;pracFilter='all';pracConfirmRetake=null;\n  save(true,true);\n  renderPractice();\n  window.scrollTo(0,0);\n  toast('Evaluated",
             "  pracWarn=false;pracFilter='all';pracConfirmRetake=null;\n  logPaper(sid,ps.ans,now,false);\n  save(true,true);\n  renderPractice();\n  window.scrollTo(0,0);\n  toast('Evaluated"),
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


TEX_JS = Path.home() / ".cache/review-html/node_modules/mathjax-full/es5/tex-svg.js"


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
    a = "var isShell = SHELL.some("
    if sw.count(a) != 1:
        sys.exit("sw.js: expected one '%s'" % a)
    sw = sw.replace(a, "var isShell = rel === 'tex-svg.js' || SHELL.some(")      # 2 MB: kept after its first use only
    (OUTDIR / "sw.js").write_text(sw)
    shutil.copyfile(TEX_JS, OUTDIR / "tex-svg.js")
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
    bad = verify_keys.check(True)
    if bad:
        sys.exit("answer keys that do not agree with the worked-out answers:\n  " + "\n  ".join(bad))
    no_sources(PRACTICE)
    no_sources(HERE / "twins.md")
    twin_keys()
    terms_ready()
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
    if sorted(TWINS_USED) != sorted(TWINS):
        sys.exit("twins without a home, or drawn twice: %s" % sorted(set(TWINS) ^ set(TWINS_USED) or TWINS_USED))
    write_shell()
    if errs:
        sys.exit("%d formulas failed to render (see TeX errors above)" % len(errs))
    page = json.loads(re.search(r'id="bookdata"[^>]*>(.*?)</script>', BRH.OUT.read_text(), re.S)[1])
    marks = [(k, m) for k, s in page["secs"].items() for m in re.findall(r"&lt;(?:-|==|#)&gt;|\[\[[abcd]:|\\\\q[abcd]\{|:::\w*", s)]
    if marks:
        sys.exit("layout marks printed as text (a mark needs an empty line before and after it): %s" % marks[:5])
    shown = {re.sub(r"<[^>]+>", "", BRH.html.unescape(re.sub(r"<title>.*?</title>", "", w))).strip().lower()
             for s in page["secs"].values() for w in re.findall(r'<b class="term">(.*?)</b>', s, re.S)}
    print("parts:", ", ".join(PARTS), "| twins:", len(TWINS), "| terms with a definition:", len(TERMS))
    if set(TERMS) - shown:
        sys.exit("terms with a definition that the page does not show: %s" % sorted(set(TERMS) - shown))


if __name__ == "__main__":
    main()
