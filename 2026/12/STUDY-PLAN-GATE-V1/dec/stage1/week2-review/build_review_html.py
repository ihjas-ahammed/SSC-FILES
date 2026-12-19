"""Build review_material.html: the interactive phone edition of the Week 2 review book.

Same text as week2_review.pdf: it reads review_sources/*.md through build_review.py's parser
(ORDER, parse_source), so a change to a source file changes both editions.

Design and mechanics come from SSC-V7 (cp3.html): Module > Section > Topic accordion tree,
light and dark themes, progress ring, stars and a Bookmarks view, OMR bubble checks,
3-D flip cards (Leitner boxes), and runnable Python (Pyodide, loaded only when you tap Run).

Loading: nothing on the page needs the network.
  * Maths is rendered to SVG here, at build time (MathJax in node, one shared glyph cache).
  * Images are embedded as small WebP files.
  * Each section's HTML is kept as a string and put into the page only when the section opens.
  * Web fonts load without blocking; the system fonts are used until they arrive or when offline.
  * Python is the only optional download, and only after a tap on Run.

Run: python3 build_review_html.py
Needs: node + mathjax-full 3.2.2 in ~/.cache/review-html/node_modules (installed on first run),
       pdftoppm, magick (ImageMagick with WebP), python3 pygments + Pillow.
"""
import base64
import hashlib
import html
import json
from html.parser import HTMLParser
import os
import re
import subprocess
import sys
from pathlib import Path

import build_review as BR

HERE = Path(__file__).resolve().parent
OUT = HERE / "review_material.html"
CACHE = Path.home() / ".cache" / "review-html"
IMG_CACHE = CACHE / "img"
TEX2SVG = HERE / "tex2svg.js"
BRAND = "Week 2 Review"
PARTS = [n for n in BR.ORDER if n != "front"]

PAPER_HEAVY_READ = {
    "w2d1-1-0", "w2d1-1-1", "w2d1-1-3", "w2d1-1-4", "w2d1-2-9", "w2d1-3-6",
    "w2d2-1-4", "w2d2-1-5", "w2d2-1-7", "w2d2-1-8", "w2d2-1-9", "w2d2-1-10",
    "w2d2-2-5", "w2d2-4-0", "w2d2-4-3", "w2d2-4-5", "w2d2-4-6", "w2d2-4-7", "w2d2-4-9",
    "w2d3-1-5", "w2d3-1-6", "w2d3-1-7", "w2d3-1-8", "w2d3-3-7", "w2d3-3-10",
    "w2d4-1-5", "w2d4-3-3", "w2d4-4-0", "w2d4-4-4",
    "w1-repair-2-6", "w1-repair-2-7", "w1-repair-5-1", "w1-repair-6-3", "w1-repair-7-4",
    "spaced-2-1",
}
CALC_READ = {
    "w2d1-1-2", "w2d1-1-5", "w2d1-1-6",
    "w2d2-1-1", "w2d2-3-4", "w2d2-4-1", "w2d2-4-2", "w2d2-4-4", "w2d2-4-8", "w2d2-4-10",
    "w2d3-1-1", "w2d3-1-2", "w2d3-1-3", "w2d3-1-4", "w2d3-3-8", "w2d3-3-9", "w2d3-3-11",
    "w2d4-1-0", "w2d4-1-1", "w2d4-1-3", "w2d4-1-4", "w2d4-2-2", "w2d4-2-3",
    "w2d4-2-4", "w2d4-4-1", "w2d4-4-2", "w2d4-4-3", "w2d4-4-5",
    "w1-repair-4-0", "w1-repair-4-1", "w1-repair-4-2", "w1-repair-4-3", "w1-repair-4-4",
    "w1-repair-4-5", "w1-repair-5-2", "w1-repair-6-5",
    "w1-repair-8-2", "w1-repair-8-3", "w1-repair-8-4", "w1-repair-8-5", "w1-repair-8-6",
    "w1-repair-8-7", "w1-repair-8-10", "w1-repair-8-11", "w1-repair-8-13", "w1-repair-8-14",
    "w1-repair-8-15", "w1-repair-8-16", "w1-repair-8-17",
    "spaced-2-7", "spaced-2-11", "spaced-3-1", "spaced-3-2", "spaced-3-3", "spaced-3-5",
    "spaced-3-6", "spaced-3-7",
}
PAPER_HEAVY_PRAC = {
    1, 3,
    19, 31, 33, 34, 35,
    39, 50, 51, 54,
    69, 70,
    77, 83,
    98,
}
CALC_PRAC = {
    2, 9, 18,
    24, 29, 36,
    41, 49,
    55, 56, 57, 59, 61, 64, 71, 72,
    80, 81, 82, 84, 85, 86, 89, 90,
    92, 93, 94, 95, 97,
}


PAPER_HEAVY_PROB = {
    ("w2d1-1", 2), ("w2d1-1", 3),
    ("w2d1-2", 5),
    ("w2d1-3", 4),
    ("w2d2-1", 3), ("w2d2-1", 4),
    ("w2d2-2", 2), ("w2d2-2", 3),
    ("w2d2-4", 2), ("w2d2-4", 3), ("w2d2-4", 4),
    ("w2d3-1", 1), ("w2d3-1", 2),
    ("w2d3-3", 3),
    ("w2d3-4", 1),
    ("w2d4-1", 4),
    ("w2d4-3", 2),
    ("w2d4-4", 1), ("w2d4-4", 3),
}
CALC_PROB = {
    ("w2d1-1", 4), ("w2d1-1", 5),
    ("w2d2-4", 1),
    ("w2d3-3", 4),
    ("w2d4-1", 1), ("w2d4-1", 2), ("w2d4-1", 3),
    ("w2d4-4", 2), ("w2d4-4", 4),
}


def _all_paper_blocks(fragment):
    """Return True if fragment has at least one top-level tag and all carry data-paper="1"."""
    VOID = {"br", "hr", "img", "input", "meta", "link"}
    class Scan(HTMLParser):
        def __init__(self):
            super().__init__()
            self.depth = 0
            self.total = 0
            self.paper = 0
        def handle_starttag(self, tag, attrs):
            if self.depth == 0:
                self.total += 1
                if dict(attrs).get("data-paper") == "1":
                    self.paper += 1
            if tag not in VOID:
                self.depth += 1
        def handle_endtag(self, tag):
            if tag not in VOID and self.depth > 0:
                self.depth -= 1
        def handle_startendtag(self, tag, attrs):
            if self.depth == 0:
                self.total += 1
                if dict(attrs).get("data-paper") == "1":
                    self.paper += 1
    sc = Scan()
    sc.feed(fragment)
    return sc.total > 0 and sc.paper == sc.total


def gate_label(args):
    m = re.search(r"(\d{4}).*?Q\.?\s*(\d+)", args or "")
    if m:
        return "Q.%s, %s" % (m.group(2), m.group(1))
    return args

# ------------------------------------------------------------------ tools
def ensure_mathjax():
    if (CACHE / "node_modules" / "mathjax-full").is_dir():
        return
    CACHE.mkdir(parents=True, exist_ok=True)
    print("installing mathjax-full into", CACHE)
    subprocess.run(["npm", "init", "-y"], cwd=CACHE, capture_output=True)
    subprocess.run(["npm", "install", "mathjax-full@3.2.2"], cwd=CACHE, check=True, capture_output=True)


def render_math(items):
    """items: [(tex, display)] -> (svgs, defs)."""
    ensure_mathjax()
    env = dict(os.environ, NODE_PATH=str(CACHE / "node_modules"))
    run = subprocess.run(["node", str(TEX2SVG)], input=json.dumps(items), capture_output=True, text=True, env=env)
    if run.returncode:
        sys.exit("tex2svg failed:\n" + run.stderr[-3000:])
    res = json.loads(run.stdout)
    for i, t, e in res["errs"]:
        print("  TeX error:", e, "in", t[:80])
    return res["svgs"], res["defs"]


SVG_TRIM = [
    (re.compile(r' data-mml-node="[^"]*"'), ""),
    (re.compile(r' data-c="[^"]*"'), ""),
    (re.compile(r' data-mjx-texclass="[^"]*"'), ""),
    (re.compile(r' role="img" focusable="false"'), ""),
    (re.compile(r' xmlns="http://www.w3.org/2000/svg"'), ""),
    (re.compile(r' xmlns:xlink="http://www.w3.org/1999/xlink"'), ""),
    (re.compile(r' stroke="currentColor" fill="currentColor" stroke-width="0"'), ' class="mj"'),
    (re.compile(r'<g>(<use [^>]*></use>)</g>'), r"\1"),
    (re.compile(r"(\d+\.\d)\d+"), r"\1"),
    (re.compile(r'style="vertical-align: (-?)0?(\.\d+|\d+\.\d+)ex;"'), r'style="vertical-align:\1\2ex"'),
]


GLYPH_IDS = {}


def short_id(mm):
    k = mm[1]
    if k not in GLYPH_IDS:
        GLYPH_IDS[k] = "g%x" % len(GLYPH_IDS)
    return GLYPH_IDS[k]


def trim_svg(s):
    for rx, rep in SVG_TRIM:
        s = rx.sub(rep, s)
    s = re.sub(r'xlink:href="#(MJX-[^"]+)"', lambda mm: 'href="#%s"' % short_id(mm), s)
    s = re.sub(r"(<use [^>]*)></use>", r"\1/>", s)
    s = re.sub(r'<path id="(MJX-[^"]+)"', lambda mm: '<path id="%s"' % short_id(mm), s)
    s = re.sub(r"<g>(<use [^>]*/>)</g>", r"\1", s)
    s = re.sub(r"<g>((?:<use [^>]*/>)+)</g>", r"\1", s)
    return s


IMGS = {}      # path -> id ; the page keeps each picture once in BOOK.imgs
IMG_DATA = {}  # id -> data URI


def img_ref(path, kind):
    """Register a picture once; return (id, w, h) or None."""
    if path in IMGS:
        return IMGS[path]
    r = webp_data(path, kind)
    if r is None:
        return None
    iid = "i%d" % len(IMG_DATA)
    IMG_DATA[iid] = r[0]
    IMGS[path] = (iid, r[1], r[2])
    return IMGS[path]


def webp_data(path, kind):
    """Encode one image as a data: URI (cached by content hash)."""
    p = HERE / path
    if not p.exists():
        return None
    IMG_CACHE.mkdir(parents=True, exist_ok=True)
    h = hashlib.sha1(p.read_bytes() + kind.encode()).hexdigest()[:16]
    dst = IMG_CACHE / f"{h}.webp"
    if not dst.exists():
        src = p
        if p.suffix == ".pdf":
            png = IMG_CACHE / f"{h}.png"
            subprocess.run(["pdftoppm", "-r", "190", "-png", "-singlefile", str(p), str(png)[:-4]], check=True)
            src = png
        if kind == "diagram":
            args = ["-define", "webp:lossless=false", "-quality", "86"]
        elif kind == "cover":
            args = ["-resize", "760x", "-quality", "70"]
        elif kind == "cue":
            args = ["-resize", "300x>", "-quality", "62"]
        else:
            args = ["-resize", "560x>", "-quality", "64"]
        subprocess.run(["magick", str(src)] + args + [str(dst)], check=True)
    from PIL import Image
    with Image.open(dst) as im:
        w, hgt = im.size
    return "data:image/webp;base64," + base64.b64encode(dst.read_bytes()).decode(), w, hgt


# ------------------------------------------------------------------ code highlighting
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import CLexer, PythonLexer, TextLexer


def code_html(lang, body):
    lexer = {"python": PythonLexer(), "c": CLexer()}.get(lang, TextLexer())
    return highlight(body, lexer, HtmlFormatter(nowrap=True))


# ------------------------------------------------------------------ the converter
class Book:
    def __init__(self):
        self.math = []          # [(tex, display)]
        self.missing = set()
        self.cues = []          # flashcards: dict(id, img, html, sec, sid)
        self.exam_keys = []     # (section, key) printed for checking
        self.counts = dict(check=0, try_=0, exam=0, new=0, prob=0)

    # ---------- inline
    def m(self, tex, display=False):
        self.math.append((tex.strip(), display))
        return "\x00M%d\x00" % (len(self.math) - 1)

    def inline(self, text, plain=False):
        keep = []

        def stash(v):
            keep.append(v)
            return "\x02%d\x02" % (len(keep) - 1)

        text = re.sub(r"`([^`]+)`", lambda mm: stash("<code>%s</code>" % html.escape(mm[1], quote=False)), text)
        text = re.sub(r"(?<!\\)\$([^$]+)\$", lambda mm: stash(self.m(mm[1])), text)
        text = html.escape(text, quote=False).replace("\\_", "_").replace("\\$", "$")
        # keep a full stop or comma on the same line as the formula before it
        text = re.sub(r"(\x02\d+\x02)([.,;:)]+)", r'<span class="nb">\1\2</span>', text)

        def bold(mm):
            body = mm[1]
            if plain:
                return "<b>%s</b>" % body
            b = body.strip()
            if b.endswith((".", ":", ")")) or b.startswith(("(", "Step", "Round", "Run", "Line", "Call")) or ("\x02" in b and len(b) < 8):
                return '<b class="lab">%s</b>' % body
            return '<b class="term">%s</b>' % body

        text = re.sub(r"\*\*(.+?)\*\*", bold, text)
        text = re.sub(r"==(.+?)==", lambda mm: '<b class="lab">%s</b>' % mm[1], text)
        text = re.sub(r"(?<![\w*\\])\*(?!\s)(.+?)(?<!\s)\*", lambda mm: "<em>%s</em>" % mm[1], text)
        text = text.replace("✓", '<span class="okm">✓</span>').replace("✔", '<span class="okm">✓</span>')
        text = text.replace("✗", '<span class="nom">✗</span>')
        for _ in range(3):
            text = re.sub(r"\x02(\d+)\x02", lambda mm: keep[int(mm[1])], text)
        return text

    # ---------- blocks
    def image(self, alt, path, opts, cls=""):
        kind = "diagram" if path.endswith(".pdf") else "photo"
        r = img_ref(path, kind)
        if r is None:
            self.missing.add(path)
            return '<div class="fig pending"><b>Image pending</b><span>%s</span></div>' % self.inline(alt)
        uri, w, h = r
        mw = re.search(r"w=([\d.]+)", opts or "")
        style = ' style="--w:%d%%"' % round(float(mw[1]) * 100) if mw else ""
        return ('<figure class="fig %s %s"%s><img data-i="%s" width="%d" height="%d" alt="%s" decoding="async"></figure>'
                % (kind, cls, style, uri, w, h, html.escape(alt), ))

    def table(self, rows):
        ncol = max(len(r) for r in rows)
        rows = [r + [""] * (ncol - len(r)) for r in rows]
        def plain_text(c):
            return re.sub(r"\*\*|`|\\text\{([^}]*)\}|\\", lambda m: m.group(1) or "", c).replace("$", "").strip()
        # Transpose wide 2-row lookup tables (e.g. entropy p vs H(p)) so they read vertically on phones
        if len(rows) == 2 and ncol >= 6:
            rows = [[rows[0][j], rows[1][j]] for j in range(ncol)]
            ncol = 2
        headers = [plain_text(c) for c in rows[0]]
        max_len = max((len(plain_text(c)) for r in rows for c in r), default=0)
        has_code = any("`" in c for r in rows[1:] for c in r)
        if ncol == 2:
            cls = "ref twocol"
        elif max_len <= 12 and not has_code:
            cls = "ref matrix"
        else:
            cls = "ref cards"
        head = "".join("<th>%s</th>" % self.inline(c, True) for c in rows[0])
        def td(c, j):
            lbl = html.escape(headers[j] or ("Col %d" % (j + 1)), quote=True)
            attr = (' data-lbl="%s"' % lbl) if cls == "ref cards" else ""
            return "<td%s>%s</td>" % (attr, self.inline(c))
        body = "".join("<tr>%s</tr>" % "".join(td(c, j) for j, c in enumerate(r)) for r in rows[1:])
        wrap = '<div class="tblwrap"><table class="%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
        return wrap % (cls, head, body)

    def code(self, lang, body):
        run = ('<button type="button" class="minibtn go" data-run>▶ Run</button>' if lang == "python" else "")
        src = ('<script type="text/plain" class="src">%s</script>' % body.replace("</", "<\\/")) if lang == "python" else ""
        return ('<div class="ex" data-lang="%s"><div class="exh"><span class="lbl">%s</span>%s</div>'
                '<pre class="hl"><code>%s</code></pre>%s<div class="out" hidden></div></div>'
                % (lang, {"python": "Python", "c": "C"}.get(lang, "text"), run, code_html(lang, body), src))

    def split_opts(self, line):
        return re.split(r"\s+(?=\([b-e]\)\s)", line)

    def para(self, lines, plain=False):
        chunks, cur = [], []
        for ln in lines:
            if re.match(r"^\([a-e]\)\s", ln):
                if cur:
                    chunks.append("<p>%s</p>" % self.inline(" ".join(cur), plain))
                    cur = []
                chunks.append('<p class="optline">%s</p>' % " ".join(
                    re.sub(r"^\(([a-e])\)", r'<b class="ol">\1</b>', self.inline(o, plain)) for o in self.split_opts(ln)))
                continue
            cur.append(ln)
        if cur:
            chunks.append("<p>%s</p>" % self.inline(" ".join(cur), plain))
        return "".join(chunks)

    def render(self, items, ctx="", plain=False):
        out = []
        k = 0
        while k < len(items):
            kind, data = items[k]
            nxt = items[k + 1] if k + 1 < len(items) else None
            ans = None
            if kind == "box" and ((data[0] in ("check", "try", "new") and nxt and nxt[0] == "box" and nxt[1][0] == "ans") or
                                  (data[0] == "prob" and nxt and nxt[0] == "box" and nxt[1][0] == "sol")):
                ans = nxt[1]
                k += 1
            out.append(self.block(kind, data, ctx, plain, ans))
            k += 1
        return "".join(out)

    def block(self, kind, data, ctx, plain, ans=None):
        if kind == "para":
            return self.para(data, plain)
        if kind == "h3":
            return "<h5>%s</h5>" % self.inline(data)
        if kind == "math":
            return '<div class="dm">%s</div>' % self.m(data, True)
        if kind == "code":
            return self.code(*data)
        if kind == "table":
            return self.table(data)
        if kind == "image":
            return self.image(*data)
        if kind == "ulist":
            if all(re.match(r"^\([A-D]\)", t) for t in data):
                return self.optlist(data, None)
            return '<ul>%s</ul>' % "".join("<li>%s</li>" % self.inline(t, plain) for t in data)
        if kind == "olist":
            cls = ' class="steps"' if ctx == "solution" else ""
            return "<ol%s>%s</ol>" % (cls, "".join("<li>%s</li>" % self.inline(t, plain) for t in data))
        if kind == "box":
            return self.box(*data, ans=ans)
        return ""

    # ---------- answer keys
    @staticmethod
    def key_from(text):
        """Read a key from the first bold of an answer, or the last fitting bold of a solution."""
        bolds = re.findall(r"\*\*(.+?)\*\*", text)
        for b in bolds:
            b = b.strip().rstrip(".")
            m = re.match(r"^(?:option\s*)?((?:\([A-Ea-e]\)(?:\s*,\s*|\s+and\s+|,\s*and\s+)?)+)", b)
            if m:
                return ("mcq", re.findall(r"\(([A-Ea-e])\)", m[1]))
            if re.fullmatch(r"[−-]?\d+(?:\.\d+)?", b):
                return ("nat", b.replace("−", "-"))
            return None
        return None

    @staticmethod
    def flat(items):
        out = []
        for kind, data in items:
            if kind == "para":
                out.append(" ".join(data))
            elif kind in ("olist", "ulist"):
                out.extend(data)
            elif kind == "box":
                out.append(Book.flat(data[2]))
        return "\n".join(out)

    def optlist(self, its, key, multi=False):
        opts = []
        for t in its:
            m = re.match(r"^\(([A-D])\)\s*(.*)$", t)
            opts.append((m[1], m[2]) if m else ("", t))
        return '<div class="opts%s">%s</div>' % (" multi" if multi else "", "".join(
            '<button type="button" class="opt" data-o="%s"><span class="bub">%s</span><span class="ot">%s</span></button>'
            % (a, a, self.inline(b, True)) for a, b in opts))

    def quiz(self, kind, label, items, ans_items, key, tag, cls):
        """A question with tappable options (or a number box) graded against key."""
        qid = "%s-%d" % (self.sid, self.qn)
        self.qn += 1
        if key is None and ans_items:
            key = self.key_from(self.flat(ans_items))
        if key and key[0] == "mcq":
            key = ("mcq", [x.lower() if kind == "check" else x.upper() for x in key[1]])
        body, opts_html, has_opts = [], "", False
        for it in items:
            if it[0] == "ulist" and all(re.match(r"^\([A-D]\)", t) for t in it[1]):
                opts_html = self.optlist(it[1], key, multi=bool(key and key[0] == "mcq" and len(key[1]) > 1))
                has_opts = True
            elif it[0] == "para" and any(re.match(r"^\([a-e]\)\s", ln) for ln in it[1]):
                qlines, olines = [], []
                for ln in it[1]:
                    (olines if (re.match(r"^\([a-e]\)\s", ln) or olines) else qlines).append(ln)
                if qlines:
                    body.append("<p>%s</p>" % self.inline(" ".join(qlines)))
                opts = []
                for ln in olines:
                    opts += self.split_opts(ln)
                pairs = [re.match(r"^\(([a-e])\)\s*(.*)$", o.strip()) for o in opts]
                opts_html = '<div class="opts">%s</div>' % "".join(
                    '<button type="button" class="opt" data-o="%s"><span class="bub">%s</span><span class="ot">%s</span></button>'
                    % (p[1], p[1], self.inline(p[2].strip())) for p in pairs if p)
                has_opts = True
            else:
                body.append(self.block(it[0], it[1], "", kind in ("exam", "try")))
        ans_html = self.render(ans_items) if ans_items else ""
        data_key = ""
        if key and key[0] == "mcq" and has_opts:
            data_key = ' data-key="%s"' % "".join(key[1])
        elif key and key[0] == "nat":
            data_key = ' data-nat="%s"' % key[1]
        if key and key[0] == "nat" and not has_opts:
            opts_html = ('<div class="nat"><input inputmode="decimal" autocomplete="off" placeholder="your answer" aria-label="Your answer">'
                         '<button type="button" class="btn primary" data-natgo>Check</button></div>')
        multi_btn = ('<button type="button" class="btn primary" data-multigo>Check</button>'
                     if 'class="opts multi"' in opts_html else "")
        reveal = ""
        if ans_html:
            reveal = ('<details class="reveal ans"><summary><span>Show answer</span></summary><div class="rb">%s</div></details>' % ans_html)
        if kind == "exam":
            reveal = ""
        p_attr = ' data-paper="1"' if qid in PAPER_HEAVY_READ else ""
        c_btn = ('<button type="button" class="minibtn calcbtn" data-open-calc="1">Calc</button>' if qid in CALC_READ else "")
        return ('<div class="wg q %s" id="%s"%s%s><div class="wh"><span class="tag">%s</span><span class="ttl">%s</span>'
                '%s<span class="sc"></span></div><div class="wb">%s%s<div class="qmsg" aria-live="polite"></div>%s%s</div></div>'
                % (cls, qid, data_key, p_attr, tag, label, c_btn, "".join(body), opts_html, multi_btn, reveal))

    def box(self, kind, args, items, ans=None):
        ans_items = ans[2] if ans else None
        if kind == "ans":
            label = args or "Answer"
            return ('<details class="reveal ans"><summary><span>Show %s</span></summary><div class="rb">%s</div></details>'
                    % (html.escape(label.lower() if label == "Answer" else label), self.render(items)))
        if kind == "exam":
            self.counts["exam"] += 1
            return self.quiz("exam", self.inline(gate_label(args), True), items, None, None, "GATE question", "exam")
        if kind == "try":
            self.counts["try_"] += 1
            return self.quiz("try", self.inline(gate_label(args), True), items, ans_items, None, "Similar GATE", "try")
        if kind == "check":
            self.counts["check"] += 1
            self.sec_check += 1
            return self.quiz("check", "", items, ans_items, None, "Check %d / %d" % (self.sec_check, self.sec_checks), "check")
        if kind == "theorem":
            return '<div class="note thm"><div class="nh">%s</div>%s</div>' % (self.inline(args), self.render(items))
        if kind == "look":
            return '<div class="note look"><div class="nh">Just look · %s</div>%s</div>' % (self.inline(args), self.render(items))
        if kind == "warn":
            return '<div class="note pitfall"><div class="nh">%s</div>%s</div>' % (self.inline(args), self.render(items))
        if kind == "solution":
            self.solutions.append(self.flat(items))
            return ('<details class="reveal sol big" data-sol><summary><span>Worked solution</span><small>%s</small></summary>'
                    '<div class="rb">%s</div></details>' % (self.inline(args), self.render(items, "solution")))
        if kind == "example":
            return '<div class="example"><div class="eh">%s</div>%s</div>' % (self.inline(args), self.with_side(items, "solution"))
        if kind == "cue":
            cid, _, alt = args.partition("|")
            cid = cid.strip()
            r = img_ref("cues/%s.jpg" % cid, "cue")
            text = self.render(items)
            img = ('<img data-i="%s" width="%d" height="%d" alt="%s" decoding="async">' % (r[0], r[1], r[2], html.escape(alt.strip()))
                   if r else '<span class="pend">%s</span>' % html.escape(alt.strip()))
            if r is None:
                self.missing.add("cues/%s.jpg" % cid)
            self.cues.append(dict(id=cid, sid=self.sid, sec=self.sec_title, img=r[0] if r else "", alt=alt.strip(), html=text))
            return '<div class="cue" id="cue-%s"><div class="cimg" data-zoom>%s</div><div class="ctext">%s</div></div>' % (cid, img, text)
        if kind == "prob":
            label = args.split("·")[0].strip() if "flagged" in args else args
            self.counts["prob"] += 1
            self.pbn += 1
            p_attr = ' data-paper="1"' if (self.sid, self.pbn) in PAPER_HEAVY_PROB else ""
            c_btn = ('<button type="button" class="minibtn calcbtn" data-open-calc="1">Calc</button>'
                     if (self.sid, self.pbn) in CALC_PROB else "")
            sol = ('<details class="reveal sol"><summary><span>Show solution</span></summary><div class="rb">%s</div></details>'
                   % self.with_side(ans_items)) if ans_items else ""
            return ('<div class="prob"%s><div class="ph"><span class="tag">Practice</span><b>%s</b>%s</div>%s%s</div>'
                    % (p_attr, self.inline(label, True), c_btn, self.render(items), sol))
        if kind == "sol":
            return ('<details class="reveal sol"><summary><span>Show solution</span></summary><div class="rb">%s</div></details>'
                    % self.with_side(items))
        if kind == "new":
            self.counts["new"] += 1
            qid = "%s-%d" % (self.sid, self.qn)
            self.qn += 1
            p_attr = ' data-paper="1"' if qid in PAPER_HEAVY_READ else ""
            c_btn = ('<button type="button" class="minibtn calcbtn" data-open-calc="1">Calc</button>' if qid in CALC_READ else "")
            reveal = ('<details class="reveal ans"><summary><span>Show answer</span></summary><div class="rb">%s'
                      '<div class="self"><span>Did you get it?</span><button type="button" class="btn" data-self="y">✓ Got it</button>'
                      '<button type="button" class="btn" data-self="n">✗ Missed</button></div></div></details>'
                      % self.render(ans_items)) if ans_items else ""
            return ('<div class="trynew" id="%s"%s><div class="ph"><span class="tag">Try it</span><b>%s</b>%s<span class="sc"></span></div>%s%s</div>'
                    % (qid, p_attr, self.inline(args, True), c_btn, self.render(items), reveal))
        return self.render(items)

    def with_side(self, items, ctx=""):
        for k, (kind, data) in enumerate(items):
            if kind == "image" and "side" in data[2]:
                rest = items[:k] + items[k + 1:]
                return '<div class="side">%s<div class="sidetext">%s</div></div>' % (
                    self.image(data[0], data[1], "", "sidefig"), self.render(rest, ctx))
        return self.render(items, ctx)

    # ---------- structure
    def section_html(self, sec):
        """Items before the first ### go first; each ### starts a topic (an accordion)."""
        groups, cur = [], ("", [])
        for it in sec["items"]:
            if it[0] == "h3":
                groups.append(cur)
                cur = (it[1], [])
            else:
                cur[1].append(it)
        groups.append(cur)
        out = []
        topics = [g for g in groups if g[0]]
        lead = groups[0] if not groups[0][0] else None
        if lead and lead[1]:
            out.append('<div class="lead">%s</div>' % self.render(lead[1]))
        for ti, (title, items) in enumerate(topics):
            self.topic_title = title
            body = self.render(items)
            is_paper_topic = ((title.strip().lower() == "worked solution" and ("%s-0" % self.sid) in PAPER_HEAVY_READ)
                              or _all_paper_blocks(body))
            tp_attr = ' data-paper="1"' if is_paper_topic else ""
            nxt = ('<button type="button" class="btn nexttopic" data-next>Next: %s</button>' % self.inline(topics[ti + 1][0])
                   if ti + 1 < len(topics) else "")
            out.append('<div class="tunit%s" data-t="%d"%s><div class="th" role="button" tabindex="0">'
                       '<h4>%s</h4></div><div class="tbody"><div class="in">%s%s</div></div></div>'
                       % (" open" if (ti == 0 and not is_paper_topic) else "", ti, tp_attr, self.inline(title), body, nxt))
        return "".join(out)

    def build(self):
        parts = [BR.parse_source(n) for n in PARTS]
        model = []
        secs = {}
        for pi, (name, part) in enumerate(zip(PARTS, parts)):
            self.sid = "p%d" % pi
            self.qn = 0
            self.pbn = 0
            self.sec_title = part["title"]
            self.sec_check, self.sec_checks = 0, BR.count_checks(part["intro"])
            self.solutions = []
            if name == "w1-repair":
                intro = ""
            else:
                intro = self.render(part["intro"]).replace(" Answers are at the back of the book.", "")
            pm = dict(id=name, title=self.inline(part["title"]), tab=part["tab"], intro=intro, secs=[])
            for si, sec in enumerate(part["sections"]):
                sid = "%s-%d" % (name, si + 1)
                self.sid, self.qn, self.pbn = sid, 0, 0
                self.sec_title = re.sub(r"\$(.*?)\$", r"\1", sec["title"]).replace("\\", "")
                self.sec_check, self.sec_checks = 0, BR.count_checks(sec["items"])
                self.solutions = []
                body = self.section_html(sec)
                # exam key: read from the worked solution of this section
                key = None
                for s in reversed(self.solutions):
                    last = s.strip().split("\n")[-1]
                    bolds = re.findall(r"\*\*(.+?)\*\*", last)
                    for b in reversed(bolds):
                        k = self.key_from("**%s**" % b)
                        if k:
                            key = k
                            break
                    if key:
                        break
                attr = ""
                if key and key[0] == "mcq":
                    attr = ' data-key="%s"' % "".join(key[1])
                    if len(key[1]) > 1:
                        body = body.replace('<div class="opts">', '<div class="opts multi">', 1)
                        body = body.replace('<div class="qmsg" aria-live="polite"></div>',
                                            '<div class="qmsg" aria-live="polite"></div><button type="button" class="btn primary" data-multigo>Check</button>', 1)
                elif key and key[0] == "nat":
                    attr = ' data-nat="%s"' % key[1]
                    body = body.replace('<div class="qmsg" aria-live="polite"></div>',
                                        '<div class="nat"><input inputmode="decimal" autocomplete="off" placeholder="your answer" aria-label="Your answer">'
                                        '<button type="button" class="btn primary" data-natgo>Check</button></div><div class="qmsg" aria-live="polite"></div>', 1)
                body = body.replace('class="wg q exam" id="%s-0"' % sid,
                                                                      'class="wg q exam" id="%s-0"%s' % (sid, attr), 1)
                self.exam_keys.append((sec["title"][:44], key))
                secs[sid] = body
                raw_disc = sec["meta"].get("disc", "")
                disc = "" if raw_disc in ("Plan", "Mixed") else raw_disc
                pm["secs"].append(dict(id=sid, title=self.inline(sec["title"]), plain=self.sec_title, disc=disc))
            model.append(pm)
        return model, secs

    def omr_frag(self, frag, qnum):
        """Convert an HTML fragment from week2_cumulative_omr.html into book-compatible HTML + math tokens."""
        blocks = []

        def stash(val):
            blocks.append(val)
            return "\x03%d\x03" % (len(blocks) - 1)

        def repl_svg(mm):
            svg = mm.group(0)
            svg = svg.replace('class="fig"', 'class="prac-svg"')
            svg = svg.replace('id="arr"', 'id="prac-arr-%d"' % qnum)
            svg = svg.replace('url(#arr)', 'url(#prac-arr-%d)' % qnum)
            svg = svg.replace('fill="#000"', 'fill="var(--ink)"')
            svg = svg.replace('stroke="#000"', 'stroke="var(--ink)"')
            svg = svg.replace('fill="#fff"', 'fill="var(--bench)"')
            return stash('<div class="prac-fig">%s</div>' % svg)

        def repl_pre(mm):
            raw = html.unescape(mm.group(1)).strip("\r\n")
            lang = "c" if ("void f(" in raw or "printf(" in raw) else "python"
            lbl = "C" if lang == "c" else "Python"
            return stash('<div class="ex prac-ex"><div class="exh"><span class="lbl">%s</span></div>'
                         '<pre class="hl"><code>%s</code></pre></div>' % (lbl, code_html(lang, raw)))

        def repl_code(mm):
            inner = html.unescape(mm.group(1))
            return stash("<code>%s</code>" % html.escape(inner, quote=False))

        frag = re.sub(r'<svg\b.*?</svg>', repl_svg, frag, flags=re.S)
        frag = re.sub(r'<pre class="code">(.*?)</pre>', repl_pre, frag, flags=re.S)
        frag = re.sub(r'<code>(.*?)</code>', repl_code, frag, flags=re.S)
        frag = re.sub(r'<strong>(.*?)</strong>', r'<b>\1</b>', frag, flags=re.S)

        math_stash = []

        def stash_math(mm):
            math_stash.append(self.m(mm.group(1)))
            return "\x02%d\x02" % (len(math_stash) - 1)

        frag = re.sub(r'(?<!\\)\$([^$]+)\$', stash_math, frag)
        frag = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', frag)
        frag = re.sub(r'(\x02\d+\x02)([.,;:)]+)', r'<span class="nb">\1\2</span>', frag)
        frag = re.sub(r'[ \t\r\n]+', ' ', frag).strip()
        frag = re.sub(r'\x02(\d+)\x02', lambda mm: math_stash[int(mm[1])], frag)
        frag = re.sub(r'\x03(\d+)\x03', lambda mm: blocks[int(mm[1])], frag)
        return frag

    def parse_practice(self):
        omr_path = HERE / "week2_cumulative_omr.html"
        if not omr_path.exists():
            return []
        src = omr_path.read_text()
        km = re.search(r'VERIFIED ANSWER KEY.*?-->(?=\s*</body>)', src, re.S)
        if not km:
            sys.exit("Missing VERIFIED ANSWER KEY in week2_cumulative_omr.html")
        key_map = {int(k): v for k, v in re.findall(r'(\d+)\s*:\s*([A-D])', km.group(0))}
        chunks = re.split(r'<div class="sec-head">(.*?)</div>', src)
        sections = []
        for idx, i in enumerate(range(1, len(chunks), 2)):
            title = html.unescape(chunks[i].strip())
            body = chunks[i + 1]
            if i + 2 >= len(chunks):
                body = body.split('</div><!-- /.paper -->')[0]
            qs = []
            matches = re.findall(
                r'<div class="q">\s*<span class="q-num">(\d+)\.</span>\s*(.*?)\s*<div class="opts(?:-\d+)?">(.*?)</div>\s*</div>',
                body, re.S,
            )
            for qnum_s, stem, opts_html in matches:
                qnum = int(qnum_s)
                opts = []
                for letter, ohtml in re.findall(r'<span><span class="opt-l">\(([A-D])\)</span>\s*(.*?)</span>', opts_html, re.S):
                    opts.append([letter, self.omr_frag(ohtml, qnum)])
                if [o[0] for o in opts] != ["A", "B", "C", "D"]:
                    sys.exit("Bad options in OMR Q%d" % qnum)
                if qnum not in key_map:
                    sys.exit("Missing answer key for OMR Q%d" % qnum)
                qs.append(dict(n=qnum, stem=self.omr_frag(stem, qnum), opts=opts, key=key_map[qnum],
                               pl=(qnum not in PAPER_HEAVY_PRAC), calc=(qnum in CALC_PRAC)))
            sections.append(dict(id="s%d" % (idx + 1), title=title, qs=qs))
        return sections


# ------------------------------------------------------------------ page
def page(model, secs, cues, practice, defs, cover):
    css = (HERE / "review_material.css").read_text() if (HERE / "review_material.css").exists() else CSS
    data = json.dumps(dict(parts=model, secs=secs, cues=cues, practice=practice, imgs=IMG_DATA), ensure_ascii=False, separators=(",", ":"))
    data = data.replace("</", "<\\/")
    nsec = sum(len(p["secs"]) for p in model)
    tpl = TEMPLATE
    for k, v in dict(CSS=css, JS=JS, DATA=data, DEFS=defs, COVER=cover or "", BRAND=BRAND, NSEC=str(nsec)).items():
        tpl = tpl.replace("{{%s}}" % k, v)
    return tpl


CSS = r"""
/* palette: SSC-V7 (cp3) tokens; light base, dark redefines */
:root{
  --red-rgb:181,69,47; --blue-rgb:43,62,110; --green-rgb:62,120,70; --amber-rgb:168,112,16;
  --ink-rgb:28,26,23;
  --void:#F3EEE5; --paper:#FBF8F2; --bench:#FFFFFF; --panel:#EFE9DF; --panel2:#E6DED1;
  --rule:#DCD3C5; --rule-soft:#EAE3D8;
  --ink:#1C1A17; --dim:#5D574D; --faint:#8C8477;
  --code-bg:#FFFFFF; --code-line:#F5F1EA; --plate:#FBF8F2;
  --shadow:0 1px 2px rgba(40,30,15,.05),0 6px 18px rgba(40,30,15,.06);
  --shadow-lift:0 2px 8px rgba(40,30,15,.10),0 18px 40px rgba(40,30,15,.12);
  --on-accent:#FFFFFF;
  color-scheme:light;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --red-rgb:240,128,98; --blue-rgb:146,170,236; --green-rgb:116,198,138; --amber-rgb:230,184,96;
    --ink-rgb:236,232,225;
    --void:#111013; --paper:#161519; --bench:#1B1A1E; --panel:#222126; --panel2:#2A2930;
    --rule:#34323A; --rule-soft:#27262C;
    --ink:#ECE8E1; --dim:#A8A296; --faint:#77726A;
    --code-bg:#1A1A1D; --code-line:#232227; --plate:#EDE8DE;
    --shadow:0 1px 2px rgba(0,0,0,.45); --shadow-lift:0 10px 34px rgba(0,0,0,.55);
    --on-accent:#111013;
    color-scheme:dark;
  }
}
:root[data-theme="dark"]{
  --red-rgb:240,128,98; --blue-rgb:146,170,236; --green-rgb:116,198,138; --amber-rgb:230,184,96;
  --ink-rgb:236,232,225;
  --void:#111013; --paper:#161519; --bench:#1B1A1E; --panel:#222126; --panel2:#2A2930;
  --rule:#34323A; --rule-soft:#27262C;
  --ink:#ECE8E1; --dim:#A8A296; --faint:#77726A;
  --code-bg:#1A1A1D; --code-line:#232227; --plate:#EDE8DE;
  --shadow:0 1px 2px rgba(0,0,0,.45); --shadow-lift:0 10px 34px rgba(0,0,0,.55);
  --on-accent:#111013;
  color-scheme:dark;
}
:root{
  --red:rgb(var(--red-rgb)); --blue:rgb(var(--blue-rgb)); --green:rgb(var(--green-rgb)); --amber:rgb(var(--amber-rgb));
  --accent-rgb:var(--red-rgb); --accent:var(--red);
  --f-d:'Newsreader','Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif;
  --f-b:'Source Sans 3','Segoe UI',system-ui,-apple-system,Roboto,'Noto Sans',sans-serif;
  --f-m:'JetBrains Mono','Cascadia Code',Consolas,'SF Mono',Menlo,'Roboto Mono',monospace;
  --col:50rem; --prose:46rem; --fs:1;
  --sp:clamp(.75rem,3vw,1.5rem);
  --ease:cubic-bezier(.2,.7,.2,1);
  --toph:3.2rem; --navh:calc(3.6rem + env(safe-area-inset-bottom));
}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-padding-top:4.4rem}
body{margin:0;background:var(--void);color:var(--ink);font-family:var(--f-b);
  font-size:calc(var(--fs) * clamp(16px,.5vw + 14px,17.5px));line-height:1.62;-webkit-font-smoothing:antialiased;overflow-x:hidden;
  padding-bottom:var(--navh);overscroll-behavior-y:contain}
::selection{background:rgba(var(--accent-rgb),.22)}
a{color:var(--blue)}
button{font:inherit;color:inherit;-webkit-tap-highlight-color:transparent}
code{font-family:var(--f-m);font-size:.84em;background:var(--panel);border:1px solid var(--rule-soft);border-radius:.3rem;padding:.02em .3em;
  overflow-wrap:anywhere}
pre code{background:none;border:0;padding:0;font-size:inherit;overflow-wrap:normal}
img{max-width:100%;height:auto}

/* header */
#top{position:sticky;top:0;z-index:40;padding-top:env(safe-area-inset-top);border-bottom:1px solid var(--rule);background:var(--void);
  background:color-mix(in srgb,var(--void) 88%,transparent);
  -webkit-backdrop-filter:saturate(1.3) blur(12px);backdrop-filter:saturate(1.3) blur(12px)}
.topwrap{max-width:var(--col);margin:0 auto;padding:.45rem var(--sp);display:flex;align-items:center;gap:.45rem;min-height:var(--toph)}
.brand{font-family:var(--f-d);font-size:1.1rem;font-weight:500;white-space:nowrap;display:flex;align-items:baseline;gap:.4rem;min-width:0;
  overflow:hidden;cursor:pointer}
.brand small{font-family:var(--f-b);font-size:.72rem;color:var(--dim);font-weight:600;overflow:hidden;text-overflow:ellipsis}
.hspace{flex:1}
.iconbtn{flex:none;width:2.3rem;height:2.3rem;border-radius:.6rem;border:1px solid var(--rule);background:var(--bench);
  display:grid;place-items:center;cursor:pointer;font-size:.95rem;line-height:1;transition:border-color .2s,transform .15s;padding:0}
.iconbtn:active{transform:scale(.94)}
.iconbtn.on{border-color:var(--accent);color:var(--accent)}
.iconbtn[hidden]{display:none}
.ring{position:relative;width:34px;height:34px;flex:none}
.ring svg{transform:rotate(-90deg);display:block}
.ring .pct{position:absolute;inset:0;display:grid;place-items:center;font-family:var(--f-m);font-size:.56rem;color:var(--dim)}
.progbar{height:2px}
.progbar i{display:block;height:100%;width:0;background:var(--accent);transition:width .25s linear}

/* page */
main#app{max-width:var(--col);margin:0 auto;padding:0 var(--sp) 3rem}
.masthead{padding:1.4rem 0 1rem}
.hero{border-radius:1rem;overflow:hidden;background:#F6F1E4;margin:0 0 1rem;aspect-ratio:760/420;box-shadow:var(--shadow)}
.hero img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 78%}
.masthead .kick{font-family:var(--f-m);font-size:.66rem;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin:0 0 .35rem}
.masthead h1{font-family:var(--f-d);font-weight:500;font-size:clamp(2rem,7vw,3rem);line-height:1.05;margin:0 0 .5rem}
.masthead h1 em{font-style:italic;color:var(--accent)}
.masthead p{color:var(--dim);margin:0;max-width:var(--prose)}
.resume{display:flex;align-items:center;gap:.7rem;width:100%;margin:1rem 0 0;padding:.7rem .9rem;border:1px solid rgba(var(--accent-rgb),.35);
  border-radius:.85rem;background:rgba(var(--accent-rgb),.07);cursor:pointer;text-align:left}
.resume b{display:block;font-size:.95rem}
.resume small{display:block;color:var(--dim);font-size:.75rem;font-family:var(--f-m);letter-spacing:.06em;text-transform:uppercase}
.resume .go{margin-left:auto;font-size:1.2rem;color:var(--accent)}
.foot{color:var(--faint);font-size:.78rem;text-align:center;margin:2rem 0 0}

/* tree: Part > Section > Topic */
.mod{margin:0 0 .8rem;border:1px solid var(--rule);border-radius:1rem;background:var(--paper);box-shadow:var(--shadow);scroll-margin-top:4.4rem}
.mod.m1{--accent-rgb:var(--red-rgb);--accent:var(--red)}
.mod.m2{--accent-rgb:var(--blue-rgb);--accent:var(--blue)}
.mod.m3{--accent-rgb:var(--green-rgb);--accent:var(--green)}
.mod.m4{--accent-rgb:var(--amber-rgb);--accent:var(--amber)}
.mh,.uh,.th{display:flex;align-items:center;gap:.6rem;cursor:pointer;user-select:none;-webkit-user-select:none}
.mh{padding:.85rem 1rem;border-radius:1rem}
.mh .mt{flex:1;min-width:0}
.mh .mt small{display:block;font-family:var(--f-m);font-size:.62rem;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
.mh .mt b{display:block;font-family:var(--f-d);font-size:1.18rem;font-weight:500;line-height:1.25}
.mbody,.ubody,.tbody{display:none}
.open>.mbody,.open>.ubody,.open>.tbody{display:block}
.mbody{padding:.1rem .6rem .7rem}
.mintro{padding:0 .4rem .3rem}
.unit{margin:.45rem 0;border:1px solid var(--rule);border-radius:.8rem;background:var(--bench);scroll-margin-top:4.2rem}
.uh{padding:.62rem .75rem;border-radius:.8rem;align-items:flex-start}
.uh h3{flex:1;min-width:0;margin:0;font-size:1rem;font-weight:600;line-height:1.35}
.uh h3 small{display:block;font-family:var(--f-m);font-size:.6rem;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:500}
.uh h3 .qq{display:block;font-size:.76rem;color:var(--dim);font-weight:400;margin-top:.1rem}
.ubody{padding:.2rem .85rem 1rem;border-top:1px dashed var(--rule)}
.tunit{margin:.55rem 0;border:1px solid var(--rule-soft);border-radius:.65rem;background:var(--paper);scroll-margin-top:4.2rem}
.th{padding:.6rem .7rem;border-radius:.65rem}
.th h4{flex:1;min-width:0;margin:0;font-size:.95rem;font-weight:600;line-height:1.35}
.tbody{padding:.2rem .85rem 1rem}
.done>.uh h3{color:var(--dim)}
.tick{flex:none;width:1.5rem;height:1.5rem;border-radius:.4rem;border:1.5px solid var(--rule);background:var(--bench);
  display:grid;place-items:center;cursor:pointer;font-size:.75rem;color:transparent;padding:0;margin-top:.1rem}
.tick.on{background:var(--accent);border-color:var(--accent);color:var(--on-accent)}
.tick.on::after{content:'✓'}
.star{flex:none;width:1.6rem;height:1.6rem;border:0;background:transparent;cursor:pointer;font-size:1.05rem;color:var(--faint);padding:0;line-height:1;margin-top:.05rem}
.star.on{color:var(--amber)}
.cnt{font-family:var(--f-m);font-size:.66rem;color:var(--faint);white-space:nowrap;align-self:center}
@media (max-width:760px){
  .mod.has-open{margin:0 calc(-1 * var(--sp)) .8rem;border-left:0;border-right:0;border-radius:0;box-shadow:none;background:transparent}
  .mod.has-open>.mh{padding:.75rem var(--sp);background:var(--paper);border-radius:0;border-bottom:1px solid var(--rule-soft)}
  .mod.has-open>.mbody{padding:0}
  .mod.has-open .unit{margin:.35rem 0;border-left:0;border-right:0;border-radius:0}
  .mod.has-open .unit.open>.ubody{padding:.2rem 0 .85rem}
  .mod.has-open .unit.open>.ubody>.in>:not(.tunit):not(.tblwrap){margin-left:.65rem;margin-right:.65rem}
  .mod.has-open .unit.open .tunit{margin:.38rem 0;border-left:0;border-right:0;border-radius:0}
  .mod.has-open .unit.open .tunit>.th{padding:.6rem .7rem}
  .mod.has-open .unit.open .tunit.open>.tbody{padding:.25rem .7rem 1rem}
  .mod.has-open .ubody p,.mod.has-open .ubody li{max-width:none}
}
@media (min-width:761px){
  body[data-view="read"].reading-wide main#app{max-width:min(70rem,calc(100vw - 6.5rem))}
  body[data-view="read"].reading-wide .mod.has-open>.mbody{padding:.1rem .25rem .7rem}
  body[data-view="read"].reading-wide .mod.has-open .unit.open>.ubody{padding:.2rem .55rem 1rem}
  body[data-view="read"].reading-wide .mod.has-open .tunit.open>.tbody{padding:.25rem .75rem 1rem}
  body[data-view="read"].reading-wide .ubody p,body[data-view="read"].reading-wide .ubody li{max-width:none}
}

/* reading */
.ubody p,.ubody li{max-width:var(--prose)}
.ubody p{margin:.55rem 0}
h5{font-family:var(--f-d);font-weight:600;font-size:1.05rem;margin:1.2rem 0 .4rem}
b.term{color:var(--red)} b.lab{color:var(--blue)}
.okm{color:var(--green);font-weight:700} .nom{color:var(--red);font-weight:700}
ul,ol{padding-left:1.35rem;margin:.5rem 0} li{margin:.25rem 0}
ol.steps{list-style:none;padding-left:0;counter-reset:st}
ol.steps>li{counter-increment:st;position:relative;padding-left:2rem;margin:.55rem 0}
ol.steps>li::before{content:counter(st);position:absolute;left:0;top:.08rem;width:1.45rem;height:1.45rem;border-radius:50%;
  background:var(--amber);color:#1F2A44;font:700 .72rem/1.45rem var(--f-b);text-align:center}
.optline{font-size:.95rem}
.optline .ol{font-family:var(--f-m);color:var(--blue);margin:0 .2rem 0 .5rem}
.optline .ol:first-child{margin-left:0}
.dm{overflow-x:auto;overflow-y:hidden;-webkit-overflow-scrolling:touch;margin:.6rem 0;padding:.15rem 0;text-align:center}
.dm svg{max-width:none}
svg.mjx-i,mjx-i svg{display:inline}
.mj-i,.nb{white-space:nowrap}
.mj{fill:currentColor;stroke:currentColor;stroke-width:0}
.mj-w{display:inline-block;max-width:100%;overflow-x:auto;overflow-y:hidden;vertical-align:middle;-webkit-overflow-scrolling:touch;
  scrollbar-width:thin;padding:.1rem 0}
.mj-i svg,.dm svg{display:inline-block}
mjx-c{display:none}
svg[style*="vertical-align"]{overflow:visible}
.tblwrap{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:.75rem 0;border:1px solid var(--rule-soft);border-radius:.65rem;background:var(--bench)}
table.ref{border-collapse:collapse;font-size:.88rem;width:100%;line-height:1.45}
table.ref th,table.ref td{border-bottom:1px solid var(--rule-soft);padding:.48rem .6rem;text-align:left;vertical-align:top}
table.ref th{font-family:var(--f-m);font-size:.66rem;letter-spacing:.06em;text-transform:uppercase;color:var(--dim);background:var(--panel);white-space:normal;line-height:1.25}
table.ref tbody tr:nth-child(even) td{background:rgba(var(--ink-rgb),.022)}
table.ref tr:last-child td{border-bottom:0}
table.ref.matrix th,table.ref.matrix td{text-align:center;padding:.34rem .35rem;border-right:1px solid var(--rule-soft);font-size:.82rem;font-variant-numeric:tabular-nums}
table.ref.matrix th:last-child,table.ref.matrix td:last-child{border-right:0}
table.ref.twocol td:first-child{font-weight:600;white-space:nowrap;width:1%}
table.ref td code{white-space:nowrap}
table.ref tr.today td{background:rgba(var(--accent-rgb),.12);font-weight:600}
table.ref tr.past td{color:var(--faint)}
@media (max-width:620px){
  table.ref.cards thead{display:none}
  table.ref.cards,table.ref.cards tbody,table.ref.cards tr,table.ref.cards td{display:block;width:100%}
  table.ref.cards tr{padding:.52rem .72rem;border-bottom:1px solid var(--rule);background:transparent}
  table.ref.cards tr:nth-child(even){background:rgba(var(--ink-rgb),.02)}
  table.ref.cards tr:last-child{border-bottom:0}
  table.ref.cards td{border:0;padding:.18rem 0;background:transparent!important;display:flex;gap:.65rem;align-items:baseline;justify-content:space-between;text-align:right}
  table.ref.cards td::before{content:attr(data-lbl);font-family:var(--f-m);font-size:.63rem;letter-spacing:.06em;text-transform:uppercase;color:var(--dim);text-align:left;flex:0 0 auto;max-width:44%}
  table.ref.cards td:first-child{font-weight:600;color:var(--ink);padding-bottom:.24rem;border-bottom:1px dashed var(--rule-soft);margin-bottom:.16rem}
}
.note{border-left:3px solid var(--amber);background:var(--panel);border-radius:.45rem;padding:.6rem .85rem;margin:.9rem 0}
.note .nh{font-family:var(--f-m);font-size:.64rem;letter-spacing:.12em;text-transform:uppercase;color:var(--amber);margin-bottom:.2rem;font-weight:600}
.note.thm{background:linear-gradient(180deg,rgba(var(--amber-rgb),.10),rgba(var(--amber-rgb),.04))}
.note.thm .nh{font-family:var(--f-d);font-size:1rem;letter-spacing:0;text-transform:none;color:var(--ink)}
.note.look{background:rgba(var(--amber-rgb),.08);border-left-width:2px}
.note.pitfall{border-left-color:var(--red);background:rgba(var(--red-rgb),.06)} .note.pitfall .nh{color:var(--red)}
.note p:first-of-type{margin-top:.2rem}.note p:last-child{margin-bottom:.1rem}
.example{border:1px solid rgba(var(--green-rgb),.45);border-left:3px solid var(--green);border-radius:.6rem;padding:.6rem .85rem;margin:1rem 0;background:var(--bench)}
.example .eh{font-family:var(--f-d);font-weight:600;color:var(--green);font-size:1rem;margin-bottom:.2rem}
.side{display:block}
.side .fig.sidefig{max-width:min(100%,20rem);margin:.3rem auto .5rem}
@media (min-width:700px){
  .side{display:grid;grid-template-columns:minmax(0,34%) minmax(0,1fr);gap:1rem;align-items:start}
  .side .fig.sidefig{margin:.3rem 0}
}
.fig{margin:.7rem auto;max-width:100%;background:var(--plate);border-radius:.6rem;padding:.35rem;text-align:center;cursor:zoom-in}
.fig img{display:block;margin:0 auto;border-radius:.35rem}
.fig.diagram img{width:100%}
@media (min-width:700px){.fig{max-width:var(--w,100%)}}
.fig.photo{padding:0;overflow:hidden}
.fig.photo img{border-radius:.6rem;width:100%}
.fig.pending{border:1px dashed var(--amber);padding:.8rem;font-size:.8rem;color:var(--dim);cursor:default}
.fig.pending b{display:block;color:var(--amber)}

/* cue cards */
.cue{display:grid;grid-template-columns:7.2rem minmax(0,1fr);gap:.8rem;align-items:start;margin:.9rem 0;padding:.6rem;
  border:1px solid var(--rule-soft);border-radius:.8rem;background:var(--bench)}
.cue .cimg{border-radius:.55rem;overflow:hidden;background:#F6F1E4;cursor:zoom-in;aspect-ratio:1}
.cue .cimg img{display:block;width:100%;height:100%;object-fit:cover}
.cue .ctext p:first-child{margin-top:0}.cue .ctext p:last-child{margin-bottom:0}
@media (max-width:380px){.cue{grid-template-columns:5.6rem minmax(0,1fr)}}

/* widgets: OMR question cards */
.wg{margin:1rem 0;border:1px solid var(--rule);border-radius:.85rem;background:var(--bench);box-shadow:var(--shadow);overflow:hidden;scroll-margin-top:4.4rem}
.wg .wh{display:flex;align-items:baseline;gap:.1rem .5rem;padding:.5rem .8rem;border-bottom:1px solid var(--rule-soft);background:var(--panel);flex-wrap:wrap;position:relative}
.wg .wh .ttl:not(:empty){flex-basis:100%;order:3;color:var(--ink)}
.wg .wh .tag{font-family:var(--f-m);font-size:.6rem;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);white-space:nowrap;font-weight:600}
.wg .wh .ttl{flex:1;min-width:0;font-weight:600;font-size:.84rem;color:var(--dim)}
.wg .wh .sc{font-family:var(--f-m);font-size:.7rem;margin-left:auto}
.wg .wb{padding:.2rem .85rem .8rem}
.wg.exam{border-left:4px solid var(--blue)} .wg.exam .wh .tag{color:var(--blue)}
.wg.exam .wh{background:rgba(var(--blue-rgb),.08)}
.wg.try{border-left:4px solid var(--green)} .wg.try .wh .tag{color:var(--green)}
.wg.check{border-left:3px solid var(--red);box-shadow:none}
.wg.check .wb{font-size:.95rem}
.opts{display:grid;gap:.35rem;margin:.6rem 0 .2rem}
.opt{display:flex;gap:.6rem;align-items:flex-start;width:100%;text-align:left;cursor:pointer;border:1px solid var(--rule-soft);
  border-radius:.6rem;padding:.45rem .55rem;background:var(--paper);transition:background .15s,border-color .15s;min-height:2.6rem;
  touch-action:manipulation}
.opt:hover{border-color:var(--rule)}
.opt .bub{flex:none;width:1.55rem;height:1.55rem;border-radius:50%;border:1.6px solid var(--faint);display:grid;place-items:center;
  font-family:var(--f-m);font-size:.7rem;color:var(--dim);transition:all .18s var(--ease);margin-top:.02rem}
.opt .ot{flex:1;min-width:0;overflow-x:auto;padding-top:.08rem}
.opt .ot p{margin:0}
.opt.sel .bub{background:var(--ink);border-color:var(--ink);color:var(--void)}
.opt.right{border-color:rgba(var(--green-rgb),.6);background:rgba(var(--green-rgb),.08)}
.opt.right .bub{background:var(--green);border-color:var(--green);color:#fff}
.opt.wrong{border-color:rgba(var(--red-rgb),.55);background:rgba(var(--red-rgb),.06)}
.opt.wrong .bub{background:var(--red);border-color:var(--red);color:#fff}
.opt.miss .bub{border-color:var(--green);color:var(--green);box-shadow:0 0 0 3px rgba(var(--green-rgb),.22)}
.marked .opt{cursor:default}
.qmsg{font-size:.86rem;font-weight:600;min-height:0;margin:.3rem 0 0}
.qmsg:empty{display:none}
.nat{display:flex;gap:.5rem;margin:.6rem 0 .2rem}
.nat input{flex:1;min-width:0;font:inherit;font-family:var(--f-m);font-size:16px;padding:.45rem .65rem;border:1.5px solid var(--rule);border-radius:.55rem;
  background:var(--paper);color:var(--ink);outline:none}
.nat input:focus{border-color:var(--accent)}
.nat input.ok{border-color:var(--green)} .nat input.no{border-color:var(--red)}
.btn{font-family:var(--f-b);font-weight:600;font-size:.84rem;border:1px solid var(--rule);background:var(--bench);color:var(--ink);
  border-radius:.55rem;padding:.48rem .9rem;cursor:pointer;touch-action:manipulation}
.btn:active{transform:scale(.97)}
.btn.primary{background:var(--accent);color:var(--on-accent);border-color:transparent}
.btn[data-multigo]{margin-top:.5rem}
.btn.tosol{display:block;margin-top:.6rem;color:var(--green);border-color:rgba(var(--green-rgb),.45);background:rgba(var(--green-rgb),.07)}
.good{color:var(--green)!important} .badc{color:var(--red)!important}

/* reveal blocks (solutions and answers) */
details.reveal{margin:.6rem 0;border:1px solid var(--rule-soft);border-radius:.65rem;background:var(--paper);overflow:hidden}
details.reveal>summary{list-style:none;cursor:pointer;display:flex;align-items:baseline;gap:.5rem;flex-wrap:wrap;padding:.5rem .75rem;
  font-weight:600;font-size:.86rem;color:var(--green);user-select:none;-webkit-user-select:none}
details.reveal>summary::-webkit-details-marker{display:none}
details.reveal>summary small{font-weight:400;color:var(--dim);font-size:.82rem}
details.reveal[open]>summary span{opacity:.8}
details.reveal .rb{padding:.1rem .85rem .7rem;border-top:1px dashed var(--rule-soft)}
details.reveal.sol{border-left:3px solid var(--green);background:rgba(var(--green-rgb),.05)}
details.reveal.big{margin:1rem 0}
details.reveal.big>summary{font-size:.95rem;padding:.7rem .85rem;font-family:var(--f-d)}
details.reveal.ans>summary{color:var(--amber)}
.self{display:flex;gap:.4rem;align-items:center;flex-wrap:wrap;margin-top:.7rem;padding-top:.6rem;border-top:1px dashed var(--rule-soft);font-size:.82rem;color:var(--dim)}
.self span{flex-basis:100%}
.self .btn.on[data-self="y"]{background:rgba(var(--green-rgb),.14);color:var(--green);border-color:rgba(var(--green-rgb),.5)}
.self .btn.on[data-self="n"]{background:rgba(var(--red-rgb),.1);color:var(--red);border-color:rgba(var(--red-rgb),.45)}

/* practice problems and try-its */
.prob,.trynew{margin:1rem 0;border:1px solid var(--rule);border-radius:.8rem;padding:.55rem .85rem .2rem;background:var(--bench);scroll-margin-top:4.4rem}
.trynew{border-color:rgba(var(--amber-rgb),.45);background:rgba(var(--amber-rgb),.06);margin-top:-.2rem}
.prob+.trynew{border-top-left-radius:0;border-top-right-radius:0}
.ph{display:flex;gap:.5rem;align-items:baseline;flex-wrap:wrap}
.ph .tag{font-family:var(--f-m);font-size:.6rem;letter-spacing:.12em;text-transform:uppercase;color:var(--blue);font-weight:600}
.trynew .ph .tag{color:var(--amber)}
.ph .sc{margin-left:auto;font-family:var(--f-m);font-size:.7rem}
.flag{font-family:var(--f-m);font-size:.58rem;letter-spacing:.1em;text-transform:uppercase;background:var(--red);color:#fff;border-radius:.3rem;padding:.05rem .35rem}
.prob>p:first-of-type,.trynew>p:first-of-type{margin-top:.3rem}

/* code */
.ex{margin:.9rem 0;border:1px solid var(--rule);border-radius:.7rem;background:var(--code-bg);overflow:hidden}
.ex .exh{display:flex;align-items:center;gap:.4rem;padding:.3rem .5rem .3rem .75rem;background:var(--panel);border-bottom:1px solid var(--rule-soft)}
.ex .lbl{flex:1;font-family:var(--f-m);font-size:.66rem;letter-spacing:.1em;text-transform:uppercase;color:var(--dim)}
.ex pre{margin:0;padding:.6rem .8rem;overflow-x:auto;font-family:var(--f-m);font-size:.8rem;line-height:1.55;tab-size:4}
.ex .out{border-top:1px dashed var(--rule);padding:.5rem .8rem;font-family:var(--f-m);font-size:.78rem;white-space:pre-wrap;background:var(--code-line);max-height:20rem;overflow:auto}
.ex .out.err{color:var(--red)}
.ex .out .meta{display:block;color:var(--faint);font-size:.68rem;margin-top:.3rem}
.minibtn{font-family:var(--f-m);font-size:.7rem;border:1px solid var(--rule);background:var(--bench);border-radius:.45rem;padding:.28rem .65rem;cursor:pointer;color:var(--dim)}
.minibtn.go{color:var(--on-accent);background:var(--accent);border-color:transparent}
.minibtn[disabled]{opacity:.6}
.hl .k,.hl .kn,.hl .kc,.hl .kd,.hl .ow{color:#0000C8;font-weight:600}
.hl .s,.hl .s1,.hl .s2,.hl .sa,.hl .sd{color:#A31515}
.hl .mi,.hl .mf,.hl .m{color:#098658}
.hl .c,.hl .c1,.hl .cm,.hl .cp{color:#6A8A55;font-style:italic}
.hl .nb,.hl .bp{color:#795E26}
.hl .nf,.hl .fm{color:#795E26}
:root[data-theme="dark"] .hl .k,:root[data-theme="dark"] .hl .kn,:root[data-theme="dark"] .hl .kc,:root[data-theme="dark"] .hl .kd,:root[data-theme="dark"] .hl .ow{color:#79A8F0}
:root[data-theme="dark"] .hl .s,:root[data-theme="dark"] .hl .s1,:root[data-theme="dark"] .hl .s2,:root[data-theme="dark"] .hl .sa{color:#E3A17F}
:root[data-theme="dark"] .hl .mi,:root[data-theme="dark"] .hl .mf,:root[data-theme="dark"] .hl .m{color:#B5CEA8}
:root[data-theme="dark"] .hl .c,:root[data-theme="dark"] .hl .c1,:root[data-theme="dark"] .hl .cm{color:#7FA37A}
:root[data-theme="dark"] .hl .nb,:root[data-theme="dark"] .hl .nf,:root[data-theme="dark"] .hl .bp{color:#DCDCAA}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]) .hl .k,:root:not([data-theme="light"]) .hl .kn,:root:not([data-theme="light"]) .hl .kc,:root:not([data-theme="light"]) .hl .kd,:root:not([data-theme="light"]) .hl .ow{color:#79A8F0}
  :root:not([data-theme="light"]) .hl .s,:root:not([data-theme="light"]) .hl .s1,:root:not([data-theme="light"]) .hl .s2,:root:not([data-theme="light"]) .hl .sa{color:#E3A17F}
  :root:not([data-theme="light"]) .hl .mi,:root:not([data-theme="light"]) .hl .mf,:root:not([data-theme="light"]) .hl .m{color:#B5CEA8}
  :root:not([data-theme="light"]) .hl .c,:root:not([data-theme="light"]) .hl .c1,:root:not([data-theme="light"]) .hl .cm{color:#7FA37A}
  :root:not([data-theme="light"]) .hl .nb,:root:not([data-theme="light"]) .hl .nf,:root:not([data-theme="light"]) .hl .bp{color:#DCDCAA}
}

/* end-of-section bar */
.donebar{display:flex;gap:.5rem;flex-wrap:wrap;align-items:center;margin:1.2rem 0 .2rem;padding-top:.9rem;border-top:1px dashed var(--rule)}
.donebar .btn.completed{background:rgba(var(--green-rgb),.12);color:var(--green);border-color:rgba(var(--green-rgb),.4)}
.donebar .btn.bm.on{background:rgba(var(--amber-rgb),.13);color:var(--amber);border-color:rgba(var(--amber-rgb),.45)}
.donebar .grow{flex:1}
body.allopen .nexttopic{display:none}
.nexttopic{display:block;width:100%;margin:1.1rem 0 .2rem;text-align:left;background:var(--panel)}

/* bottom bar (phone) / left rail (desktop) */
#nav{position:fixed;z-index:80;display:flex;left:0;right:0;bottom:0;height:var(--navh);padding-bottom:env(safe-area-inset-bottom);
  border-top:1px solid var(--rule);background:var(--void);background:color-mix(in srgb,var(--void) 92%,transparent);
  -webkit-backdrop-filter:saturate(1.3) blur(12px);backdrop-filter:saturate(1.3) blur(12px)}
#nav button{flex:1;border:0;background:transparent;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;
  gap:.14rem;color:var(--dim);position:relative;padding:.2rem .1rem;min-width:0}
#nav button svg{width:22px;height:22px;display:block;flex:none}
#nav button span{font-size:.61rem;font-weight:600;white-space:nowrap}
#nav button.on{color:var(--accent)}
#nav button.on::before{content:'';position:absolute;top:0;left:28%;right:28%;height:3px;background:var(--accent);border-radius:3px}
#nav .badge[hidden]{display:none}
#nav .badge{position:absolute;top:.25rem;left:calc(50% + .4rem);min-width:1.05rem;height:1.05rem;padding:0 .28rem;border-radius:1rem;
  background:var(--accent);color:var(--on-accent);font-size:.58rem;display:grid;place-items:center;font-family:var(--f-m)}
@media (min-width:900px){
  :root{--navh:0px}
  #nav{top:var(--toph);bottom:0;right:auto;width:5.2rem;height:auto;flex-direction:column;justify-content:flex-start;padding-top:.9rem;gap:.3rem;
    border-top:0;border-right:1px solid var(--rule)}
  #nav button{flex:none;height:4rem;margin:0 .45rem;border-radius:.8rem}
  #nav button.on{background:rgba(var(--accent-rgb),.1)}
  #nav button.on::before{left:-.45rem;right:auto;top:22%;bottom:22%;width:3px;height:auto}
  body{padding-left:5.2rem}
}
.view{display:none}
.view.on{display:block}

/* paperless mode + quick bar */
body.paperless [data-paper="1"]{display:none!important}
.modebar{display:flex;align-items:center;gap:.5rem;flex-wrap:wrap;margin:.75rem 0 0;padding:.45rem .72rem;border:1px solid var(--rule);border-radius:.75rem;background:var(--bench);font-size:.82rem;color:var(--dim)}
.modebar .sp{flex:1;min-width:0}
.modechip{display:inline-flex;align-items:center;gap:.35rem;border:1px solid var(--rule);border-radius:2rem;padding:.24rem .7rem;font-family:var(--f-m);font-size:.68rem;font-weight:600;background:var(--paper);color:var(--dim);cursor:pointer}
.modechip.on{border-color:var(--accent);background:rgba(var(--accent-rgb),.12);color:var(--accent)}
.paper-note{margin:.6rem 0;padding:.42rem .7rem;border-left:2px solid var(--blue);background:rgba(var(--blue-rgb),.07);border-radius:.4rem;font-size:.8rem;color:var(--dim);display:none;align-items:center;gap:.5rem;flex-wrap:wrap}
body.paperless .paper-note{display:flex}
.calcbtn{margin-left:auto;color:var(--blue);border-color:rgba(var(--blue-rgb),.38);background:rgba(var(--blue-rgb),.07)}
.wh .calcbtn+.sc,.ph .calcbtn+.sc{margin-left:.2rem}

/* flashcards */
.deckwrap{max-width:32rem;margin:0 auto}
.deck{perspective:1100px;padding:.4rem 0}
.card3d{position:relative;height:min(30rem,calc(100dvh - 15rem));min-height:20rem;cursor:pointer;transform-style:preserve-3d;
  transition:transform .55s cubic-bezier(.3,1.3,.45,1)}
.card3d.flip{transform:rotateY(180deg)}
.card3d .face{position:absolute;inset:0;-webkit-backface-visibility:hidden;backface-visibility:hidden;border-radius:1rem;border:1px solid var(--rule);
  box-shadow:var(--shadow-lift);display:flex;flex-direction:column;align-items:center;justify-content:center;padding:1rem 1.1rem 2rem;
  overflow:auto;background:linear-gradient(160deg,rgba(var(--accent-rgb),.10),transparent 45%),var(--bench)}
.card3d .back{transform:rotateY(180deg);justify-content:flex-start;background:linear-gradient(160deg,rgba(var(--blue-rgb),.12),transparent 50%),var(--bench)}
.card3d .face .k{position:absolute;top:.55rem;left:.8rem;right:.8rem;font-family:var(--f-m);font-size:.58rem;letter-spacing:.12em;text-transform:uppercase;color:var(--faint);
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.card3d .face img{width:min(16rem,70%);border-radius:.7rem;background:#F6F1E4}
.card3d .face .q{margin-top:.8rem;font-family:var(--f-d);font-size:1.1rem;text-align:center}
.card3d .back .ctext{margin-top:1.2rem;font-size:.95rem}
.card3d .face .hint{position:absolute;bottom:.55rem;font-size:.7rem;color:var(--faint)}
.deckbar{display:flex;justify-content:center;gap:.5rem;margin-top:.9rem;flex-wrap:wrap}
.boxes{display:flex;gap:.35rem;justify-content:center;margin-top:.6rem;flex-wrap:wrap}
.boxes span{font-family:var(--f-m);font-size:.64rem;color:var(--faint);border:1px solid var(--rule);border-radius:.35rem;padding:.1rem .4rem}
.boxes span b{color:var(--ink)}

/* saved view */
.svgroup{margin:1.3rem 0 .4rem;font-family:var(--f-m);font-size:.64rem;letter-spacing:.12em;text-transform:uppercase;color:var(--faint)}
.svitem{display:flex;gap:.6rem;align-items:center;width:100%;text-align:left;border:1px solid var(--rule);border-radius:.7rem;background:var(--bench);
  padding:.6rem .8rem;margin:.4rem 0;cursor:pointer}
.svitem b{display:block;font-size:.92rem;font-weight:600}
.svitem small{display:block;color:var(--dim);font-size:.76rem}
.svitem .go{margin-left:auto;color:var(--accent)}
.empty{border:1.5px dashed var(--rule);border-radius:1rem;padding:1.6rem 1.2rem;text-align:center;color:var(--dim)}

/* settings view, calculator drawer, lightbox, toast */
.set-list{display:grid;gap:.8rem}
.set-card{border:1px solid var(--rule);border-radius:.95rem;background:var(--paper);padding:.8rem .95rem;box-shadow:var(--shadow)}
.set-card h3{margin:0 0 .5rem;font-family:var(--f-d);font-weight:500;font-size:1.1rem}
.set-row{display:flex;align-items:center;gap:.6rem;margin:.6rem 0;flex-wrap:wrap}
.set-row:last-child{margin-bottom:0}
.set-row[hidden],.set-card .btn[hidden]{display:none}
.set-row>span{flex:1;min-width:8rem;font-size:.9rem}
.set-sub{display:block;font-size:.76rem;color:var(--dim);margin-top:.1rem}
.seg{display:flex;border:1px solid var(--rule);border-radius:.6rem;overflow:hidden}
.seg button{border:0;background:transparent;padding:.42rem .68rem;font-size:.8rem;font-weight:600;cursor:pointer;color:var(--dim)}
.seg button.on{background:var(--accent);color:var(--on-accent)}
.btn.danger{color:var(--red);border-color:rgba(var(--red-rgb),.4)}
#calc-dock{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(var(--navh) + .55rem);width:min(24rem,calc(100vw - 1rem));
  z-index:125;border:1px solid var(--rule);border-radius:1rem;background:var(--bench);box-shadow:var(--shadow-lift);display:none;overflow:hidden}
#calc-dock.show{display:block}
@media (min-width:900px){#calc-dock{left:auto;right:1.25rem;transform:none;bottom:1.25rem}}
.calc-head{display:flex;align-items:center;gap:.45rem;padding:.45rem .75rem;background:var(--panel);border-bottom:1px solid var(--rule-soft)}
.calc-head b{font-family:var(--f-m);font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;color:var(--dim);flex:1}
.calc-disp{padding:.4rem .7rem .32rem;background:var(--paper);border-bottom:1px solid var(--rule-soft)}
.calc-disp input{width:100%;border:0;background:transparent;color:var(--ink);font-family:var(--f-m);font-size:1rem;text-align:right;outline:none;padding:0}
.calc-resrow{display:flex;align-items:center;gap:.45rem;min-height:1.25rem;margin-top:.12rem}
.calc-res{flex:1;text-align:right;font-family:var(--f-m);font-size:.86rem;font-weight:600;color:var(--blue);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.calc-res.err{color:var(--red)}
.calc-sci{display:grid;grid-template-columns:repeat(7,1fr);gap:.22rem;padding:.35rem .5rem .18rem}
.calc-keys{display:grid;grid-template-columns:repeat(4,1fr);gap:.26rem;padding:.2rem .5rem .48rem}
.calc-sci button,.calc-keys button{border:1px solid var(--rule-soft);background:var(--paper);color:var(--ink);border-radius:.48rem;
  font-family:var(--f-m);font-weight:600;cursor:pointer;touch-action:manipulation}
.calc-sci button{padding:.28rem .1rem;font-size:.71rem;color:var(--dim)}
.calc-keys button{padding:.42rem .2rem;font-size:.92rem}
.calc-keys button.op{background:var(--panel);color:var(--blue)}
.calc-keys button.eq{background:var(--accent);color:var(--on-accent);border-color:transparent}
.calc-keys button.clr{color:var(--red)}
.calc-sci button:active,.calc-keys button:active{transform:scale(.95)}
#lb{position:fixed;inset:0;z-index:130;display:none;background:rgba(10,9,8,.88);align-items:center;justify-content:center;padding:1rem;touch-action:pinch-zoom}
#lb.show{display:flex}
#lb img{max-width:100%;max-height:100%;background:#FBF8F2;border-radius:.5rem}
#lb .x{position:absolute;top:calc(.7rem + env(safe-area-inset-top));right:.8rem;width:2.6rem;height:2.6rem;border-radius:50%;border:0;background:rgba(255,255,255,.15);color:#fff;font-size:1.1rem}
#toast{position:fixed;left:50%;bottom:calc(var(--navh) + 1rem);transform:translateX(-50%) translateY(1rem);opacity:0;pointer-events:none;z-index:140;
  background:var(--ink);color:var(--void);padding:.5rem .9rem;border-radius:2rem;font-size:.84rem;transition:all .25s var(--ease);max-width:90vw}
#toast.show{opacity:1;transform:translateX(-50%)}
/* practice view */
.prac-syncbar{display:flex;align-items:center;gap:.5rem;flex-wrap:wrap;margin:.85rem 0 0;padding:.48rem .75rem;border:1px solid var(--rule);border-radius:.75rem;background:var(--bench);font-size:.8rem;color:var(--dim)}
.prac-dot{width:.52rem;height:.52rem;border-radius:50%;flex:none;background:var(--faint)}
.prac-dot.ok{background:var(--green)} .prac-dot.sync{background:var(--blue);box-shadow:0 0 0 3px rgba(var(--blue-rgb),.22)}
.prac-dot.err{background:var(--red)} .prac-dot.off{background:var(--amber)}
.prac-syncbar .sp{flex:1;min-width:0}
.prac-sumgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.5rem;margin:.9rem 0 1rem}
@media (max-width:560px){.prac-sumgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
.prac-stat{border:1px solid var(--rule);border-radius:.8rem;background:var(--paper);padding:.6rem .75rem;box-shadow:var(--shadow)}
.prac-stat b{display:block;font-family:var(--f-d);font-size:1.3rem;line-height:1.15;font-weight:600;color:var(--ink)}
.prac-stat small{display:block;font-family:var(--f-m);font-size:.6rem;letter-spacing:.1em;text-transform:uppercase;color:var(--dim);margin-top:.15rem}
.prac-seclist{display:grid;gap:.65rem}
.prac-sec-card{border:1px solid var(--rule);border-radius:.95rem;background:var(--paper);padding:.8rem .95rem;box-shadow:var(--shadow)}
.prac-sec-card.m1{border-left:4px solid var(--red)} .prac-sec-card.m2{border-left:4px solid var(--blue)}
.prac-sec-card.m3{border-left:4px solid var(--green)} .prac-sec-card.m4{border-left:4px solid var(--amber)}
.prac-sec-top{display:flex;align-items:flex-start;gap:.6rem;flex-wrap:wrap}
.prac-sec-top .ttl{flex:1;min-width:12rem}
.prac-sec-top .ttl small{display:block;font-family:var(--f-m);font-size:.62rem;letter-spacing:.12em;text-transform:uppercase;color:var(--dim)}
.prac-sec-top .ttl b{display:block;font-family:var(--f-d);font-size:1.12rem;font-weight:500;line-height:1.25}
.prac-pill{font-family:var(--f-m);font-size:.68rem;border:1px solid var(--rule);border-radius:2rem;padding:.18rem .58rem;background:var(--bench);color:var(--dim);white-space:nowrap}
.prac-pill.done{border-color:rgba(var(--green-rgb),.45);background:rgba(var(--green-rgb),.1);color:var(--green);font-weight:600}
.prac-pill.prog{border-color:rgba(var(--blue-rgb),.4);background:rgba(var(--blue-rgb),.08);color:var(--blue);font-weight:600}
.prac-bar{height:5px;border-radius:4px;background:var(--panel2);overflow:hidden;display:flex;margin:.6rem 0 .45rem}
.prac-bar i{display:block;height:100%}
.prac-bar i.ans{background:var(--blue)} .prac-bar i.ok{background:var(--green)} .prac-bar i.no{background:var(--red)}
.prac-sec-meta{font-size:.82rem;color:var(--dim);display:flex;flex-wrap:wrap;gap:.35rem .8rem;align-items:center}
.prac-sec-acts{display:flex;gap:.45rem;flex-wrap:wrap;margin-top:.65rem;align-items:center}
.prac-top{display:flex;align-items:center;gap:.5rem;flex-wrap:wrap;padding:.9rem 0 .5rem}
.prac-top .ttl{flex:1;min-width:11rem}
.prac-top .ttl small{display:block;font-family:var(--f-m);font-size:.62rem;letter-spacing:.12em;text-transform:uppercase;color:var(--accent)}
.prac-top .ttl b{display:block;font-family:var(--f-d);font-size:1.15rem;font-weight:500;line-height:1.2}
.prac-navgrid{display:flex;flex-wrap:wrap;gap:.32rem;margin:.35rem 0 .85rem}
.prac-npill{min-width:2.05rem;height:2rem;padding:0 .38rem;border-radius:.5rem;border:1px solid var(--rule);background:var(--bench);
  font-family:var(--f-m);font-size:.72rem;color:var(--dim);cursor:pointer;display:inline-grid;place-items:center;transition:all .15s}
.prac-npill.ans{background:rgba(var(--blue-rgb),.14);border-color:rgba(var(--blue-rgb),.45);color:var(--blue);font-weight:600}
.prac-npill.cur{border-color:var(--ink);box-shadow:0 0 0 2px rgba(var(--accent-rgb),.28);color:var(--ink);font-weight:700}
.prac-npill.ok{background:rgba(var(--green-rgb),.14);border-color:rgba(var(--green-rgb),.55);color:var(--green);font-weight:600}
.prac-npill.no{background:rgba(var(--red-rgb),.12);border-color:rgba(var(--red-rgb),.5);color:var(--red);font-weight:600}
.prac-npill.sk{border-style:dashed;color:var(--faint)}
.prac-qcard,.prac-revcard,.prac-scorecard{border:1px solid var(--rule);border-radius:.95rem;background:var(--bench);box-shadow:var(--shadow);overflow:hidden;margin:.6rem 0 1rem}
.prac-qhead{display:flex;align-items:center;gap:.5rem;padding:.55rem .9rem;background:var(--panel);border-bottom:1px solid var(--rule-soft);flex-wrap:wrap}
.prac-qhead .qnum{font-family:var(--f-m);font-size:.74rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--accent)}
.prac-qhead .qstep{font-family:var(--f-m);font-size:.7rem;color:var(--dim)}
.prac-qhead .sp{flex:1}
.prac-qbody{padding:.85rem .95rem}
.prac-qstem{font-size:1rem;line-height:1.58;margin-bottom:.7rem;overflow-wrap:break-word}
.prac-fig{margin:.7rem auto;padding:.55rem .65rem;border:1px solid var(--rule-soft);border-radius:.65rem;background:var(--bench);max-width:25rem;text-align:center}
.prac-svg{display:block;width:100%;height:auto}
.prac-ex{margin:.65rem 0}
.prac-foot{display:flex;align-items:center;gap:.5rem;padding:.65rem .95rem;border-top:1px dashed var(--rule);background:var(--paper);flex-wrap:wrap}
.prac-foot .sp{flex:1;text-align:center;font-family:var(--f-m);font-size:.72rem;color:var(--dim)}
.prac-warn{margin:.75rem 0 0;padding:.65rem .8rem;border:1px solid rgba(var(--amber-rgb),.55);border-left:3px solid var(--amber);border-radius:.6rem;background:rgba(var(--amber-rgb),.09);font-size:.86rem}
.prac-warn .acts{display:flex;gap:.45rem;flex-wrap:wrap;margin-top:.5rem}
.prac-scorecard{padding:.9rem 1rem;background:linear-gradient(160deg,rgba(var(--green-rgb),.08),transparent 55%),var(--bench)}
.prac-scorebig{display:flex;align-items:baseline;gap:.65rem;flex-wrap:wrap;margin:.2rem 0 .45rem}
.prac-scorebig b{font-family:var(--f-d);font-size:2rem;line-height:1;font-weight:600}
.prac-scorebig span{font-family:var(--f-m);font-size:.86rem;color:var(--dim)}
.prac-filters{display:flex;gap:.4rem;flex-wrap:wrap;margin:.7rem 0}
.prac-filters .btn{padding:.35rem .75rem;font-size:.8rem;border-radius:2rem}
.prac-filters .btn.on{background:var(--ink);color:var(--void);border-color:var(--ink)}
.prac-revstatus{margin:.55rem 0 0;font-size:.84rem;font-weight:600}
.prac-revstatus.ok{color:var(--green)} .prac-revstatus.no{color:var(--red)} .prac-revstatus.sk{color:var(--amber)}
.prac-inlineconf{display:inline-flex;gap:.35rem;align-items:center;flex-wrap:wrap}

#boot{padding:2rem 0;color:var(--dim);text-align:center}
#boot.err{color:var(--red)}
@media print{#top,#nav,.donebar,.nexttopic{display:none!important}body{padding:0}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
"""

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{{BRAND}} · interactive</title>
<meta name="theme-color" content="#F3EEE5" id="tc">
<meta name="application-name" content="{{BRAND}}">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="{{BRAND}}">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' rx='22' fill='%231F2A44'/%3E%3Ctext x='50' y='68' font-family='Georgia,serif' font-size='56' text-anchor='middle' fill='%23E0A526'%3EW%3C/text%3E%3C/svg%3E">
<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png">
<link rel="apple-touch-icon" href="icon-maskable-192.png">
<link rel="manifest" href="manifest.webmanifest">
<script>
/* theme and text size before first paint: no flash */
(function(){try{var s=JSON.parse(localStorage.getItem('w2rev_v1')||'{}');var t=s.theme;
  if(t==='light'||t==='dark')document.documentElement.setAttribute('data-theme',t);
  if(s.fs)document.documentElement.style.setProperty('--fs',s.fs);
  var dark=t==='dark'||(t!=='light'&&window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches);
  document.getElementById('tc').setAttribute('content',dark?'#111013':'#F3EEE5');}catch(e){}})();
</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" media="print" onload="this.media='all'" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Newsreader:ital,opsz,wght@0,6..72,400..600;1,6..72,400..600&family=Source+Sans+3:ital,wght@0,400..700;1,400..700&display=swap">
<style>{{CSS}}</style>
</head>
<body>
<svg id="mjdefs" aria-hidden="true" style="position:absolute;width:0;height:0;overflow:hidden">{{DEFS}}</svg>
<header id="top">
  <div class="topwrap">
    <span class="brand" id="brand"><span>{{BRAND}}</span></span>
    <span class="hspace"></span>
    <button class="iconbtn" id="calcbtn" title="Calculator" aria-label="Open calculator"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-5.97 4.06L14.09 6l1.41 1.41L16.91 6l1.06 1.06-1.41 1.41 1.41 1.41-1.06 1.06-1.41-1.4-1.41 1.41-1.06-1.06 1.41-1.41-1.41-1.42zm-6.78.66h5v1.5h-5v-1.5zM11.5 16h-2v2H8v-2H6v-1.5h2v-2h1.5v2h2V16zm6.5 1.25h-5v-1.5h5v1.5zm0-2.5h-5v-1.5h5v1.5z" fill="currentColor"/></svg></button>
    <div class="ring" title="Sections done">
      <svg width="34" height="34" viewBox="0 0 34 34"><circle cx="17" cy="17" r="14" fill="none" stroke="var(--rule)" stroke-width="3"/>
        <circle id="ringp" cx="17" cy="17" r="14" fill="none" stroke="var(--red)" stroke-width="3" stroke-linecap="round" stroke-dasharray="88" stroke-dashoffset="88"/></svg>
      <span class="pct" id="ringpct">0%</span>
    </div>
  </div>
  <div class="progbar"><i id="pbar"></i></div>
</header>
<nav id="nav" aria-label="Views">
  <button data-view="read" class="on"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 5c-1.11-.35-2.33-.5-3.5-.5-1.95 0-4.05.4-5.5 1.5-1.45-1.1-3.55-1.5-5.5-1.5S2.45 4.9 1 6v14.65c0 .25.25.5.5.5.1 0 .15-.05.25-.05C3.1 20.45 5.05 20 6.5 20c1.95 0 4.05.4 5.5 1.5 1.35-.85 3.8-1.5 5.5-1.5 1.65 0 3.35.3 4.75 1.05.1.05.15.05.25.05.25 0 .5-.25.5-.5V6c-.6-.45-1.25-.75-2-1zm0 13.5c-1.1-.35-2.3-.5-3.5-.5-1.7 0-4.15.65-5.5 1.5V8c1.35-.85 3.8-1.5 5.5-1.5 1.2 0 2.4.15 3.5.5v11.5z" fill="currentColor"/></svg><span>Read</span></button>
  <button data-view="practice"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 3H4c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zM10 17H5v-2h5v2zm0-4H5v-2h5v2zm0-4H5V7h5v2zm4.82 6L12 12.16l1.41-1.41 1.41 1.42L17.99 9l1.42 1.42L14.82 15z" fill="currentColor"/></svg><span>Practice</span></button>
  <button data-view="cards"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2.53 19.65l1.34.56v-9.03l-2.43 5.86c-.41 1.02.08 2.19 1.09 2.61zm19.5-3.7L17.07 3.98c-.31-.75-1.04-1.21-1.81-1.23-.26 0-.53.04-.79.15L7.1 5.95c-.75.31-1.21 1.03-1.23 1.8-.01.27.04.54.15.8l4.96 11.97c.31.76 1.05 1.22 1.83 1.23.26 0 .52-.05.77-.15l7.36-3.05c1.02-.42 1.51-1.59 1.09-2.6zM7.88 8.75c-.55 0-1-.45-1-1s.45-1 1-1 1 .45 1 1-.45 1-1 1z" fill="currentColor"/></svg><span>Cue cards</span></button>
  <button data-view="saved"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z" fill="currentColor"/></svg><span>Saved</span><b class="badge" hidden>0</b></button>
  <button data-view="settings"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19.14 12.94c.04-.3.06-.61.06-.94 0-.32-.02-.64-.07-.94l2.03-1.58a.49.49 0 0 0 .12-.61l-1.92-3.32a.488.488 0 0 0-.59-.22l-2.39.96c-.5-.38-1.03-.7-1.62-.94l-.36-2.54a.484.484 0 0 0-.48-.41h-3.84c-.24 0-.43.17-.47.41l-.36 2.54c-.59.24-1.13.57-1.62.94l-2.39-.96c-.22-.08-.47 0-.59.22L2.74 8.87c-.12.21-.08.47.12.61l2.03 1.58c-.05.3-.09.63-.09.94s.02.64.07.94l-2.03 1.58a.49.49 0 0 0-.12.61l1.92 3.32c.12.22.37.29.59.22l2.39-.96c.5.38 1.03.7 1.62.94l.36 2.54c.05.24.24.41.48.41h3.84c.24 0 .44-.17.47-.41l.36-2.54c.59-.24 1.13-.56 1.62-.94l2.39.96c.22.08.47 0 .59-.22l1.92-3.32c.12-.22.07-.47-.12-.61l-2.01-1.58zM12 15.6c-1.98 0-3.6-1.62-3.6-3.6s1.62-3.6 3.6-3.6 3.6 1.62 3.6 3.6-1.62 3.6-3.6 3.6z" fill="currentColor"/></svg><span>Settings</span></button>
</nav>
<main id="app">
 <section class="view on" id="view-read">
  <header class="masthead">
    <div class="hero" {{COVER_HIDE}}><img src="{{COVER}}" alt="" decoding="async"></div>
    <h1>Week 2 <em>Review</em></h1>
    <div class="modebar">
      <button type="button" class="modechip" data-toggle-pl="1">Paper-less: <b class="pl-state">Off</b></button>
    </div>
    <div id="resume"></div>
  </header>
  <div id="parts"><p id="boot">Loading…</p></div>
  <noscript><p class="empty">This page needs JavaScript.</p></noscript>
 </section>
 <section class="view" id="view-practice">
  <div id="prac-root"></div>
 </section>
 <section class="view" id="view-cards">
  <header class="masthead"><h1>Cue <em>cards</em></h1></header>
  <div id="deck"></div>
 </section>
 <section class="view" id="view-saved">
  <header class="masthead"><h1><em>Saved</em></h1></header>
  <div id="savedlist"></div>
 </section>
 <section class="view" id="view-settings">
  <header class="masthead"><h1><em>Settings</em></h1></header>
  <div class="set-list">
   <div class="set-card">
    <h3>Study mode</h3>
    <div class="set-row">
      <span>Paper-less mode</span>
      <div class="seg" id="plseg"><button data-pl="0">Full</button><button data-pl="1">Paper-less</button></div>
    </div>
   </div>
   <div class="set-card">
    <h3>Reading &amp; display</h3>
    <div class="set-row"><span>Text size</span><div class="seg" id="fsseg"><button data-fs="0.92">A−</button><button data-fs="1">A</button><button data-fs="1.1">A+</button><button data-fs="1.2">A++</button></div></div>
    <div class="set-row"><span>Theme</span><div class="seg" id="thseg"><button data-th="auto">Auto</button><button data-th="light">Light</button><button data-th="dark">Dark</button></div></div>
    <div class="set-row"><span>Topics</span><div class="seg" id="tpseg"><button data-tp="0">One at a time</button><button data-tp="1">All open</button></div></div>
    <div class="set-row"><span>Solutions &amp; answers</span><div class="seg" id="rvseg"><button data-rv="0">Hidden</button><button data-rv="1">Shown</button></div></div>
   </div>
   <div class="set-card">
    <h3>Cloud sync &amp; app</h3>
    <div class="set-row" id="syncrow"><span>Universal Firebase sync<small class="set-sub" id="syncstatus">Checking…</small></span><button type="button" class="btn" id="syncnow">Sync now</button></div>
    <div class="set-row" id="installrow" hidden><span id="installhint">Install as an offline Chrome app</span><button type="button" class="btn primary" id="installsheet" hidden>Install app</button></div>
    <div class="set-row"><span>Reset all progress</span><span id="resetbox"><button type="button" class="btn danger" id="resetall">Reset</button></span></div>
   </div>
  </div>
 </section>
</main>
<div id="calc-dock" role="dialog" aria-label="Calculator">
  <div class="calc-head"><b>Calculator</b><button type="button" class="minibtn" id="calc-close" aria-label="Close calculator">✕</button></div>
  <div class="calc-disp">
    <input type="text" id="calc-expr" inputmode="decimal" autocomplete="off" spellcheck="false" placeholder="0" aria-label="Calculator expression">
    <div class="calc-resrow"><button type="button" class="minibtn" id="calc-use" hidden>Use in answer</button><div class="calc-res" id="calc-res"></div></div>
  </div>
  <div class="calc-sci">
    <button type="button" data-ck="sqrt(">√</button>
    <button type="button" data-ck="^2">x²</button>
    <button type="button" data-ck="^">xʸ</button>
    <button type="button" data-ck="log2(">log₂</button>
    <button type="button" data-ck="ln(">ln</button>
    <button type="button" data-ck="!">n!</button>
    <button type="button" data-ck="Ans">Ans</button>
  </div>
  <div class="calc-keys">
    <button type="button" class="clr" data-ca="clear">C</button>
    <button type="button" class="op" data-ck="(">(</button>
    <button type="button" class="op" data-ck=")">)</button>
    <button type="button" class="op" data-ca="back">⌫</button>
    <button type="button" data-ck="7">7</button>
    <button type="button" data-ck="8">8</button>
    <button type="button" data-ck="9">9</button>
    <button type="button" class="op" data-ck="/">÷</button>
    <button type="button" data-ck="4">4</button>
    <button type="button" data-ck="5">5</button>
    <button type="button" data-ck="6">6</button>
    <button type="button" class="op" data-ck="*">×</button>
    <button type="button" data-ck="1">1</button>
    <button type="button" data-ck="2">2</button>
    <button type="button" data-ck="3">3</button>
    <button type="button" class="op" data-ck="-">−</button>
    <button type="button" data-ck="0">0</button>
    <button type="button" data-ck=".">.</button>
    <button type="button" class="eq" data-ca="eq">=</button>
    <button type="button" class="op" data-ck="+">+</button>
  </div>
</div>
<div id="lb" role="dialog" aria-modal="true" aria-label="Picture"><img alt=""><button class="x" aria-label="Close">✕</button></div>
<div id="toast" role="status" aria-live="polite"></div>
<script id="bookdata" type="application/json">{{DATA}}</script>
<script>{{JS}}</script>
</body>
</html>
"""

JS = r"""
(function(){
'use strict';
var $=function(s,r){return (r||document).querySelector(s);}, $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s));};
var KEY='w2rev_v1';
var CLOUD_URL='https://data-science-ef878-default-rtdb.firebaseio.com/gate_week2_review/universal.json';
var CLIENT_ID='c_'+Math.random().toString(36).slice(2,9)+Date.now().toString(36);
var S={done:{},donePl:{},star:{},q:{},self:{},lab:{},cards:{},open:{},last:null,prac:{activeSec:null,full:{},pl:{}},updatedAt:0,resetAt:0,theme:'auto',fs:1,rv:0,tp:0,paperless:0};
try{var saved=JSON.parse(localStorage.getItem(KEY)||'{}');for(var k in saved)S[k]=saved[k];}catch(e){}
function toast(t){var el=$('#toast');el.textContent=t;el.classList.add('show');clearTimeout(toast._t);toast._t=setTimeout(function(){el.classList.remove('show');},1800);}

var BOOK;
try{BOOK=JSON.parse($('#bookdata').textContent);}catch(e){
  var b=$('#boot');b.className='err';b.textContent='The book data could not be read ('+e.message+'). Reload the page.';return;}
var SEC={};BOOK.parts.forEach(function(p,pi){p.secs.forEach(function(s){s.part=pi;SEC[s.id]=s;});});
var NSEC=Object.keys(SEC).length;
var PRAC=BOOK.practice||[];
var PRAC_MAP={};PRAC.forEach(function(s,i){s._idx=i;PRAC_MAP[s.id]=s;});
function pracMode(){return S.paperless?'pl':'full';}
function doneMap(){return S.paperless?S.donePl:S.done;}
function pracQs(sec,isPl){var f=(isPl!=null)?isPl:!!S.paperless;return f?sec.qs.filter(function(q){return !!q.pl;}):sec.qs;}

function normAns(raw){
  var out={};if(!raw)return out;
  if(Array.isArray(raw)){raw.forEach(function(v,idx){if(v==='A'||v==='B'||v==='C'||v==='D')out['q'+idx]=v;});return out;}
  if(typeof raw==='object'){for(var k in raw){var v=raw[k];if(v==='A'||v==='B'||v==='C'||v==='D'){var nk=/^\d+$/.test(k)?'q'+k:k;out[nk]=v;}}}
  return out;
}
function normPracSec(raw,total){
  var r=raw&&typeof raw==='object'?raw:{};
  var hist=Array.isArray(r.history)?r.history.filter(function(h){return h&&typeof h==='object'&&h.at;}).map(function(h){
    return {score:+h.score||0,total:+h.total||total,answered:+h.answered||0,at:+h.at||0,ans:normAns(h.ans)};
  }):[];
  return {
    idx:Math.max(0,Math.min(Math.max(0,total-1),+r.idx||0)),
    ans:normAns(r.ans),
    submitted:!!r.submitted,
    score:r.score!=null?+r.score:null,
    total:+r.total||total,
    correct:+r.correct||0,
    wrong:+r.wrong||0,
    blank:+r.blank||0,
    submittedAt:r.submittedAt?+r.submittedAt:null,
    updatedAt:+r.updatedAt||0,
    history:hist
  };
}
function normPracMap(rawMap,isPl){
  var out={},src=(rawMap&&typeof rawMap==='object')?rawMap:{};
  PRAC.forEach(function(sec){
    var len=pracQs(sec,isPl).length;
    if(src[sec.id]&&len>0)out[sec.id]=normPracSec(src[sec.id],len);
  });
  return out;
}
function normState(){
  ['done','donePl','star','q','self','lab','cards','open'].forEach(function(k){if(!S[k]||typeof S[k]!=='object'||Array.isArray(S[k]))S[k]={};});
  S.paperless=S.paperless?1:0;
  if(!S.prac||typeof S.prac!=='object')S.prac={activeSec:null,full:{},pl:{}};
  var legSec=(S.prac.sec&&typeof S.prac.sec==='object')?S.prac.sec:null;
  var fullRaw=(S.prac.full&&typeof S.prac.full==='object')?S.prac.full:{};
  if(legSec){
    PRAC.forEach(function(sec){if(legSec[sec.id]&&!fullRaw[sec.id])fullRaw[sec.id]=legSec[sec.id];});
    delete S.prac.sec;
  }
  if(S.prac.activeSec&&!PRAC_MAP[S.prac.activeSec])S.prac.activeSec=null;
  S.prac={activeSec:S.prac.activeSec||null,full:normPracMap(fullRaw,false),pl:normPracMap(S.prac.pl,true)};
  S.updatedAt=+S.updatedAt||0;S.resetAt=+S.resetAt||0;
}
normState();

/* ---------------- persistence + universal Firebase RTDB sync ---------------- */
var saveT=null,pushT=null,syncStatus=(typeof navigator!=='undefined'&&navigator.onLine===false)?'offline':'idle';
var lastCloudAt=0,lastPushedAt=0,cloudDirty=false,syncES=null,syncBusy=false;
function flushLocal(){clearTimeout(saveT);saveT=null;try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}}
function paintSync(){
  var txt='Cloud sync ready',cls='';
  if(syncStatus==='syncing'){txt='Syncing…';cls='sync';}
  else if(syncStatus==='synced'){
    var tm=lastCloudAt?new Date(lastCloudAt).toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'}):'';
    txt='Cloud synced'+(tm?' · '+tm:'');cls='ok';
  }else if(syncStatus==='offline'){txt='Offline · saved locally';cls='off';}
  else if(syncStatus==='error'){txt='Sync retry pending · saved locally';cls='err';}
  var ss=$('#syncstatus');if(ss)ss.textContent=txt;
  var sb=$('#syncnow');if(sb)sb.disabled=(syncStatus==='syncing');
  var pb=$('#prac-sync-pill');if(pb){pb.innerHTML='<span class="prac-dot '+cls+'"></span><span>'+esc(txt)+'</span><span class="sp"></span><button type="button" class="minibtn" id="prac-sync-btn"'+(syncStatus==='syncing'?' disabled':'')+'>↻ Sync</button>';
    var b=$('#prac-sync-btn');if(b)b.onclick=function(){pullCloud(true);};}
}
function cloudPayload(){
  return {
    v:2,updatedAt:S.updatedAt||Date.now(),resetAt:S.resetAt||0,clientId:CLIENT_ID,
    done:S.done,donePl:S.donePl,star:S.star,q:S.q,self:S.self,lab:S.lab,cards:S.cards,open:S.open,last:S.last,
    prac:{full:S.prac.full,pl:S.prac.pl}
  };
}
function pushCloud(immediate,keepalive){
  if(typeof navigator!=='undefined'&&navigator.onLine===false){syncStatus='offline';paintSync();return;}
  clearTimeout(pushT);pushT=null;
  var run=function(){
    var payload=cloudPayload();
    syncStatus='syncing';paintSync();
    try{
      fetch(CLOUD_URL,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload),keepalive:!!keepalive})
        .then(function(r){
          if(r&&r.ok){lastPushedAt=payload.updatedAt;lastCloudAt=Math.max(lastCloudAt,payload.updatedAt);cloudDirty=false;syncStatus='synced';}
          else syncStatus='error';
          paintSync();
        }).catch(function(){
          syncStatus=(typeof navigator!=='undefined'&&navigator.onLine===false)?'offline':'error';paintSync();
        });
    }catch(e){syncStatus='error';paintSync();}
  };
  if(immediate)run();else pushT=setTimeout(run,650);
}
function save(syncFlag,immediate){
  clearTimeout(saveT);
  if(syncFlag!==false){S.updatedAt=Date.now();cloudDirty=true;}
  if(immediate)flushLocal();else saveT=setTimeout(flushLocal,120);
  if(syncFlag!==false)pushCloud(!!immediate,false);
}
function mergePracSec(loc,rem,total){
  if(!loc)return normPracSec(rem,total);
  if(!rem)return normPracSec(loc,total);
  var L=normPracSec(loc,total),R=normPracSec(rem,total);
  var base=(R.updatedAt>=L.updatedAt)?R:L;
  var byAt={};
  L.history.concat(R.history).forEach(function(h){if(h&&h.at)byAt[h.at]=h;});
  var hist=Object.keys(byAt).sort(function(a,b){return +a-+b;}).map(function(k){return byAt[k];});
  if(hist.length>15)hist=hist.slice(hist.length-15);
  return Object.assign({},base,{history:hist});
}
function objUnion(a,b,numMax){
  var o={},k;
  if(a)for(k in a)o[k]=a[k];
  if(b)for(k in b){
    if(numMax&&o[k]!=null&&typeof b[k]==='number'&&typeof o[k]==='number')o[k]=Math.max(o[k],b[k]);
    else o[k]=b[k];
  }
  return o;
}
function mergeCards(a,b){
  var o=objUnion(a,b,false);
  if(a&&b){for(var k in b){if(k.indexOf('t_')===0){var id=k.slice(2);if((a[k]||0)>(b[k]||0)){o[k]=a[k];if(a[id]!=null)o[id]=a[id];}}}}
  return o;
}
function refreshAfterSync(){
  paint();resume();
  $$('.unit.open .ubody>.in').forEach(function(inn){if(inn.dataset.ok)restoreIn(inn);});
  BOOK.parts.forEach(function(p,pi){var m=$('#part-'+pi);if(m&&S.open['p'+pi])toggle(m,true);});
  syncOpenUI();
  if($('#view-cards')&&$('#view-cards').classList.contains('on'))deck();
  if($('#view-saved')&&$('#view-saved').classList.contains('on'))savedView();
  if($('#view-practice')&&$('#view-practice').classList.contains('on'))renderPractice();
  paintSync();
}
function mergeRemote(remote){
  if(remote===null){if(S.updatedAt>0)pushCloud(true,false);else{syncStatus='synced';paintSync();}return false;}
  if(!remote||typeof remote!=='object')return false;
  if(remote.clientId&&remote.clientId===CLIENT_ID&&(remote.updatedAt||0)<=lastPushedAt){
    syncStatus='synced';paintSync();return false;
  }
  var rUpd=+remote.updatedAt||0,rReset=+remote.resetAt||0,lUpd=S.updatedAt||0;
  if(rReset>lUpd){
    S.done={};S.donePl={};S.star={};S.q={};S.self={};S.lab={};S.cards={};S.open={};S.last=null;
    S.prac={activeSec:null,full:{},pl:{}};S.resetAt=rReset;S.updatedAt=Math.max(rUpd,rReset);
    cloudDirty=false;lastCloudAt=S.updatedAt;normState();flushLocal();refreshAfterSync();
    syncStatus='synced';paintSync();return true;
  }
  var hadLocalUnsynced=(cloudDirty&&lUpd>lastCloudAt)||(lUpd>rUpd);
  var rPrac=(remote.prac&&typeof remote.prac==='object')?remote.prac:{};
  var rFull=(rPrac.full&&typeof rPrac.full==='object')?rPrac.full:((rPrac.sec&&typeof rPrac.sec==='object')?rPrac.sec:{});
  var rPl=(rPrac.pl&&typeof rPrac.pl==='object')?rPrac.pl:{};
  var mergedFull={},mergedPl={};
  PRAC.forEach(function(sec){
    var flen=pracQs(sec,false).length,plen=pracQs(sec,true).length;
    if(S.prac.full[sec.id]||rFull[sec.id])mergedFull[sec.id]=mergePracSec(S.prac.full[sec.id],rFull[sec.id],flen);
    if(plen>0&&(S.prac.pl[sec.id]||rPl[sec.id]))mergedPl[sec.id]=mergePracSec(S.prac.pl[sec.id],rPl[sec.id],plen);
  });
  var curActive=S.prac.activeSec||null;
  var changed=false;
  if(!hadLocalUnsynced&&rUpd>lUpd){
    S.done=remote.done&&typeof remote.done==='object'?remote.done:{};
    S.donePl=remote.donePl&&typeof remote.donePl==='object'?remote.donePl:{};
    S.star=remote.star&&typeof remote.star==='object'?remote.star:{};
    S.q=remote.q&&typeof remote.q==='object'?remote.q:{};
    S.self=remote.self&&typeof remote.self==='object'?remote.self:{};
    S.lab=remote.lab&&typeof remote.lab==='object'?remote.lab:{};
    S.cards=remote.cards&&typeof remote.cards==='object'?remote.cards:{};
    S.open=remote.open&&typeof remote.open==='object'?remote.open:{};
    S.last=remote.last||null;
    S.prac={activeSec:curActive,full:mergedFull,pl:mergedPl};
    S.updatedAt=rUpd;S.resetAt=Math.max(S.resetAt||0,rReset);
    changed=true;
  }else if(hadLocalUnsynced){
    S.done=objUnion(remote.done,S.done,true);
    S.donePl=objUnion(remote.donePl,S.donePl,true);
    S.star=objUnion(remote.star,S.star,false);
    S.q=objUnion(remote.q,S.q,false);
    S.self=objUnion(remote.self,S.self,false);
    S.lab=objUnion(remote.lab,S.lab,false);
    S.cards=mergeCards(S.cards,remote.cards);
    S.open=objUnion(remote.open,S.open,false);
    if(!S.last&&remote.last)S.last=remote.last;
    S.prac={activeSec:curActive,full:mergedFull,pl:mergedPl};
    S.resetAt=Math.max(S.resetAt||0,rReset);
    S.updatedAt=Math.max(lUpd,rUpd)+1;cloudDirty=true;
    changed=rUpd>0;
    pushCloud(false,false);
  }else{
    S.prac={activeSec:curActive,full:mergedFull,pl:mergedPl};
  }
  lastCloudAt=Math.max(lastCloudAt,rUpd);
  normState();flushLocal();
  syncStatus='synced';
  if(changed)refreshAfterSync();else paintSync();
  return changed;
}
function pullCloud(manual){
  if(typeof navigator!=='undefined'&&navigator.onLine===false){syncStatus='offline';paintSync();if(manual)toast('Offline · saved locally');return;}
  if(syncBusy)return;
  syncBusy=true;syncStatus='syncing';paintSync();
  try{
    fetch(CLOUD_URL,{cache:'no-store'})
      .then(function(r){if(!r.ok)throw new Error('HTTP '+r.status);return r.json();})
      .then(function(data){
        syncBusy=false;
        var changed=mergeRemote(data);
        if(manual)toast(changed?'Synced latest cloud progress':'Cloud sync up to date');
      }).catch(function(){
        syncBusy=false;syncStatus=(typeof navigator!=='undefined'&&navigator.onLine===false)?'offline':'error';paintSync();
        if(manual)toast('Could not reach cloud · saved locally');
      });
  }catch(e){syncBusy=false;syncStatus='error';paintSync();}
}
function startStream(){
  if(typeof navigator!=='undefined'&&navigator.onLine===false)return;
  if(typeof EventSource==='undefined'||syncES)return;
  try{
    syncES=new EventSource(CLOUD_URL);
    syncES.addEventListener('put',function(ev){
      try{var p=JSON.parse(ev.data);if(!p)return;if(p.path==='/')mergeRemote(p.data);else pullCloud(false);}catch(e){}
    });
    syncES.addEventListener('patch',function(){pullCloud(false);});
    syncES.onerror=function(){
      if(typeof navigator!=='undefined'&&navigator.onLine===false){syncStatus='offline';paintSync();}
    };
  }catch(e){}
}

/* ---------------- theme, paper-less mode, and settings ---------------- */
function applyTheme(){
  var root=document.documentElement;
  if(S.theme==='light'||S.theme==='dark')root.setAttribute('data-theme',S.theme);else root.removeAttribute('data-theme');
  var dark=S.theme==='dark'||(S.theme!=='light'&&window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches);
  $('#tc').setAttribute('content',dark?'#111013':'#F3EEE5');
  $$('#thseg button').forEach(function(b){b.classList.toggle('on',b.dataset.th===(S.theme||'auto'));});
}
function applyFs(){document.documentElement.style.setProperty('--fs',S.fs||1);
  $$('#fsseg button').forEach(function(b){b.classList.toggle('on',+b.dataset.fs===+(S.fs||1));});}
function applyRv(){$$('#rvseg button').forEach(function(b){b.classList.toggle('on',+b.dataset.rv===+(S.rv||0));});}
function applyTp(){$$('#tpseg button').forEach(function(b){b.classList.toggle('on',+b.dataset.tp===+(S.tp||0));});
  document.body.classList.toggle('allopen',!!S.tp);}
function applyPaperless(){
  var on=!!S.paperless;
  document.body.classList.toggle('paperless',on);
  $$('#plseg button').forEach(function(b){b.classList.toggle('on',+b.dataset.pl===(on?1:0));});
  $$('[data-toggle-pl]').forEach(function(b){b.classList.toggle('on',on);});
  $$('.pl-state').forEach(function(s){s.textContent=on?'On':'Off';});
  if(on)$$('[data-paper="1"] details.reveal').forEach(function(d){d.open=false;});
  $$('.unit.open').forEach(ensureVisibleTopic);
  syncOpenUI();
  paint();
  if($('#view-practice')&&$('#view-practice').classList.contains('on'))renderPractice();
}
function setPaperless(v){
  S.paperless=v?1:0;pracWarn=false;pracConfirmRetake=null;pracFilter='all';save(false);applyPaperless();
  toast(S.paperless?'Paper-less mode on':'Full mode on');
}
function setReveal(v){S.rv=v?1:0;applyRv();save(false);
  $$('details.reveal').forEach(function(d){if(S.rv)d.open=true;else if(!d.dataset.user)d.open=false;});
  toast(S.rv?'Solutions and answers shown':'Solutions and answers hidden');}
if(window.matchMedia){var mq=matchMedia('(prefers-color-scheme: dark)');if(mq.addEventListener)mq.addEventListener('change',applyTheme);}
function performResetAll(){
  S.done={};S.donePl={};S.star={};S.q={};S.self={};S.lab={};S.cards={};S.last=null;S.prac={activeSec:null,full:{},pl:{}};
  S.resetAt=Date.now();S.updatedAt=S.resetAt;flushLocal();
  if(typeof navigator==='undefined'||navigator.onLine!==false){
    try{fetch(CLOUD_URL,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(cloudPayload()),keepalive:true})
      .finally(function(){location.reload();});return;}catch(e){}
  }
  location.reload();
}
var deferredInstall=null;
var isStandalone=(window.matchMedia&&matchMedia('(display-mode: standalone)').matches)||window.navigator.standalone===true;
function updateInstallUI(){
  var ir=$('#installrow'),ih=$('#installhint'),isb=$('#installsheet');
  if(!ir)return;
  if(isStandalone||!/^https?:/.test(location.protocol)||!deferredInstall){ir.hidden=true;return;}
  ir.hidden=false;
  if(isb)isb.hidden=false;
  if(ih)ih.textContent='Offline app';
}
function triggerInstall(){
  if(!deferredInstall)return;
  var p=deferredInstall;deferredInstall=null;updateInstallUI();
  p.prompt();
  if(p.userChoice)p.userChoice.then(function(){updateInstallUI();}).catch(function(){});
}
if($('#view-settings'))$('#view-settings').addEventListener('click',function(e){
  var b=e.target.closest('button');if(!b)return;
  if(b.dataset.fs){S.fs=+b.dataset.fs;applyFs();save(false);return;}
  if(b.dataset.th){S.theme=b.dataset.th;applyTheme();save(false);return;}
  if(b.dataset.rv!=null&&b.dataset.rv!==''){setReveal(+b.dataset.rv);return;}
  if(b.dataset.tp!=null&&b.dataset.tp!==''){S.tp=+b.dataset.tp;save(false);applyTp();
    $$('.unit .tunit').forEach(function(t){t.classList.toggle('open',!!S.tp||t.dataset.t==='0');});
    $$('.unit.open').forEach(ensureVisibleTopic);syncOpenUI();return;}
  if(b.dataset.pl!=null&&b.dataset.pl!==''){setPaperless(+b.dataset.pl);return;}
  if(b.id==='syncnow'){pullCloud(true);return;}
  if(b.id==='installsheet'){triggerInstall();return;}
  if(b.id==='resetall'){
    var rb=$('#resetbox');if(rb)rb.innerHTML='<span class="prac-inlineconf"><button type="button" class="btn danger" id="resetyes">Confirm reset</button><button type="button" class="btn" id="resetno">Cancel</button></span>';
    return;
  }
  if(b.id==='resetno'){
    var rb2=$('#resetbox');if(rb2)rb2.innerHTML='<button type="button" class="btn danger" id="resetall">Reset</button>';
    return;
  }
  if(b.id==='resetyes'){performResetAll();return;}
});
applyTheme();applyFs();applyRv();applyTp();applyPaperless();

/* ---------------- inbuilt calculator ---------------- */
var calcLast=0,calcTarget=null,calcResVal=null;
function evalCalcExpr(raw){
  var src=String(raw||'').replace(/×/g,'*').replace(/÷/g,'/').replace(/−/g,'-').trim();
  if(!src)return {empty:true};
  var tok=[],i=0,L=src.length;
  while(i<L){
    var ch=src[i];
    if(/\s/.test(ch)){i++;continue;}
    if(/[0-9.]/.test(ch)){
      var j=i,dots=0;
      while(j<L&&(/[0-9]/.test(src[j])||(src[j]==='.'&&++dots<=1)))j++;
      if(j<L&&(src[j]==='e'||src[j]==='E')&&j+1<L&&(/[0-9]/.test(src[j+1])||((src[j+1]==='+'||src[j+1]==='-')&&/[0-9]/.test(src[j+2]||'')))){
        j++;if(src[j]==='+'||src[j]==='-')j++;
        while(j<L&&/[0-9]/.test(src[j]))j++;
      }
      var num=parseFloat(src.slice(i,j));
      if(!isFinite(num))return {err:'Bad number'};
      tok.push({t:'num',v:num});i=j;continue;
    }
    if(/[a-zA-Z_]/.test(ch)){
      var j2=i;while(j2<L&&/[a-zA-Z0-9_]/.test(src[j2]))j2++;
      tok.push({t:'id',v:src.slice(i,j2).toLowerCase()});i=j2;continue;
    }
    if('+-*/^!()'.indexOf(ch)>=0){tok.push({t:'op',v:ch});i++;continue;}
    return {err:'Unexpected '+ch};
  }
  if(!tok.length)return {empty:true};
  var p=0;
  function peek(){return tok[p]||null;}
  function take(){return tok[p++];}
  function parseExpr(){
    var v=parseTerm(),nx=peek();
    while(nx&&nx.t==='op'&&(nx.v==='+'||nx.v==='-')){take();var r=parseTerm();v=nx.v==='+'?v+r:v-r;nx=peek();}
    return v;
  }
  function parseTerm(){
    var v=parseUnary(),nx=peek();
    while(nx){
      if(nx.t==='op'&&(nx.v==='*'||nx.v==='/')){take();var r=parseUnary();v=nx.v==='*'?v*r:v/r;}
      else if((nx.t==='op'&&nx.v==='(')||nx.t==='id'||nx.t==='num'){var r2=parseUnary();v=v*r2;}
      else break;
      nx=peek();
    }
    return v;
  }
  function parseUnary(){
    var nx=peek();
    if(nx&&nx.t==='op'&&(nx.v==='+'||nx.v==='-')){take();var v=parseUnary();return nx.v==='-'?-v:v;}
    return parsePow();
  }
  function parsePow(){
    var v=parsePost(),nx=peek();
    if(nx&&nx.t==='op'&&nx.v==='^'){take();return Math.pow(v,parseUnary());}
    return v;
  }
  function fact(n){
    if(n<0||Math.floor(n)!==n||n>170)throw new Error('Range');
    var r=1;for(var k=2;k<=n;k++)r*=k;return r;
  }
  function parsePost(){
    var v=parsePrim(),nx=peek();
    while(nx&&nx.t==='op'&&nx.v==='!'){take();v=fact(v);nx=peek();}
    return v;
  }
  function parsePrim(){
    var tk=take();if(!tk)throw new Error('Incomplete');
    if(tk.t==='num')return tk.v;
    if(tk.t==='id'){
      if(tk.v==='pi')return Math.PI;
      if(tk.v==='e')return Math.E;
      if(tk.v==='ans')return calcLast;
      var nx=peek();if(!nx||nx.t!=='op'||nx.v!=='(')throw new Error('Fn');
      take();var arg=parseExpr();var cl=take();if(!cl||cl.t!=='op'||cl.v!==')')throw new Error('Paren');
      if(tk.v==='sqrt')return Math.sqrt(arg);
      if(tk.v==='abs')return Math.abs(arg);
      if(tk.v==='ln')return Math.log(arg);
      if(tk.v==='log2')return Math.log(arg)/Math.LN2;
      if(tk.v==='log'||tk.v==='log10')return Math.log(arg)/Math.LN10;
      throw new Error('Fn');
    }
    if(tk.t==='op'&&tk.v==='('){
      var v=parseExpr();var cl2=take();if(!cl2||cl2.t!=='op'||cl2.v!==')')throw new Error('Paren');
      return v;
    }
    throw new Error('Syntax');
  }
  try{
    var val=parseExpr();
    if(p!==tok.length||!isFinite(val))return {err:'Error'};
    return {val:val};
  }catch(err){return {err:'Error'};}
}
function fmtCalcVal(v){
  if(!isFinite(v))return 'Error';
  if(Math.abs(v)<1e-12)return '0';
  if(Math.abs(v)<1e15&&Math.abs(v-Math.round(v))<1e-12)return String(Math.round(v));
  return String(Number(v.toPrecision(10)));
}
function syncCalcUse(){
  var ub=$('#calc-use');if(!ub)return;
  var hasTarget=!!(calcTarget&&document.body.contains(calcTarget)&&calcTarget.closest('.wg'));
  ub.hidden=!(hasTarget&&calcResVal!=null&&isFinite(calcResVal));
}
function updateCalc(commit){
  var inp=$('#calc-expr'),resEl=$('#calc-res');if(!inp||!resEl)return;
  var r=evalCalcExpr(inp.value);
  resEl.classList.remove('err');
  if(r.empty){calcResVal=null;resEl.textContent='';syncCalcUse();return;}
  if(r.err){
    calcResVal=null;
    if(commit){resEl.textContent=r.err;resEl.classList.add('err');}
    else resEl.textContent='';
    syncCalcUse();return;
  }
  calcResVal=r.val;
  var txt=fmtCalcVal(r.val);
  resEl.textContent='= '+txt;
  if(commit){calcLast=r.val;inp.value=txt;resEl.textContent='Ans = '+txt;}
  syncCalcUse();
}
function openCalc(targetInp){
  calcTarget=targetInp||null;
  var dk=$('#calc-dock');if(!dk)return;
  dk.classList.add('show');
  if($('#calcbtn'))$('#calcbtn').classList.add('on');
  updateCalc(false);
  var inp=$('#calc-expr');if(inp)setTimeout(function(){inp.focus();},20);
}
function closeCalc(){
  var dk=$('#calc-dock');if(dk)dk.classList.remove('show');
  if($('#calcbtn'))$('#calcbtn').classList.remove('on');
}
if($('#calcbtn'))$('#calcbtn').onclick=function(){
  var dk=$('#calc-dock');
  if(dk&&dk.classList.contains('show'))closeCalc();else openCalc(null);
};
if($('#calc-close'))$('#calc-close').onclick=closeCalc;
if($('#calc-expr')){
  $('#calc-expr').addEventListener('input',function(){updateCalc(false);});
  $('#calc-expr').addEventListener('keydown',function(e){
    if(e.key==='Enter'){e.preventDefault();updateCalc(true);}
    else if(e.key==='Escape'){e.preventDefault();closeCalc();}
  });
}
if($('#calc-dock'))$('#calc-dock').addEventListener('click',function(e){
  var b=e.target.closest('button');if(!b)return;
  var inp=$('#calc-expr');if(!inp)return;
  if(b.id==='calc-use'){
    if(calcTarget&&document.body.contains(calcTarget)&&calcResVal!=null){
      calcTarget.value=fmtCalcVal(calcResVal);calcTarget.focus();toast('Inserted into answer');
    }
    return;
  }
  if(b.dataset.ck!=null){
    var ins=b.dataset.ck;
    var st=inp.selectionStart!=null?inp.selectionStart:inp.value.length;
    var en=inp.selectionEnd!=null?inp.selectionEnd:inp.value.length;
    inp.value=inp.value.slice(0,st)+ins+inp.value.slice(en);
    var pos=st+ins.length;if(inp.setSelectionRange)inp.setSelectionRange(pos,pos);
    updateCalc(false);inp.focus();return;
  }
  if(b.dataset.ca==='clear'){inp.value='';calcResVal=null;$('#calc-res').textContent='';$('#calc-res').classList.remove('err');syncCalcUse();inp.focus();return;}
  if(b.dataset.ca==='back'){
    var st2=inp.selectionStart!=null?inp.selectionStart:inp.value.length;
    var en2=inp.selectionEnd!=null?inp.selectionEnd:inp.value.length;
    if(st2!==en2)inp.value=inp.value.slice(0,st2)+inp.value.slice(en2);
    else if(st2>0)inp.value=inp.value.slice(0,st2-1)+inp.value.slice(st2);
    updateCalc(false);inp.focus();return;
  }
  if(b.dataset.ca==='eq'){updateCalc(true);inp.focus();return;}
});

/* ---------------- tree ---------------- */
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function buildTree(){
  var h=[];
  BOOK.parts.forEach(function(p,pi){
    var cls='m'+((pi%4)+1);
    h.push('<section class="mod '+cls+'" id="part-'+pi+'" data-p="'+pi+'"><div class="mh" role="button" tabindex="0">'+
      '<span class="mt"><small>'+esc(p.tab)+'</small><b>'+p.title+'</b></span><span class="cnt" data-pc="'+pi+'"></span></div>'+
      '<div class="mbody">'+(p.intro?'<div class="mintro">'+p.intro+'</div>':''));
    p.secs.forEach(function(s){
      h.push('<div class="unit" id="'+s.id+'" data-s="'+s.id+'"><div class="uh" role="button" tabindex="0">'+
        '<h3>'+(s.disc?'<small>'+esc(s.disc)+'</small>':'')+s.title+'</h3>'+
        '<button type="button" class="star" data-star="'+s.id+'" aria-label="Star this section">☆</button>'+
        '<button type="button" class="tick" data-tick="'+s.id+'" aria-label="Mark section done"></button></div>'+
        '<div class="ubody"><div class="in"></div></div></div>');
    });
    h.push('</div></section>');
  });
  $('#parts').innerHTML=h.join('');
  schedule($('#parts'));
  paint();
}

function ensureVisibleTopic(unit){
  if(!unit||!unit.classList.contains('open'))return;
  var visOpen=$('.tunit.open:not([data-paper="1"])',unit);
  if(S.paperless){
    $$('.tunit.open[data-paper="1"]',unit).forEach(function(t){t.classList.remove('open');});
    if(!visOpen){var f=$('.tunit:not([data-paper="1"])',unit);if(f)f.classList.add('open');}
  }
}

function syncOpenUI(fromEl){
  var mods=fromEl&&fromEl.closest&&fromEl.closest('.mod')?[fromEl.closest('.mod')]:$$('#parts .mod');
  mods.forEach(function(mod){
    var hasU=!!$('.unit.open',mod);
    var hasT=!!$('.unit.open .tunit.open:not([data-paper="1"]), .unit.open.leaf',mod)||(!S.paperless&&!!$('.unit.open .tunit.open',mod));
    var hasLeaf=$('.unit.open',mod)&&!$('.unit.open .tunit',mod);
    mod.classList.toggle('has-open',hasU&&(hasT||hasLeaf));
  });
  document.body.classList.toggle('reading-wide',!!$('#parts .mod.has-open'));
}

function fill(unit){
  var inn=$('.ubody>.in',unit);
  if(inn.dataset.ok)return;
  var id=unit.dataset.s, s=SEC[id], idx=Object.keys(SEC).indexOf(id), nextId=Object.keys(SEC)[idx+1];
  var bar='<div class="donebar"><button type="button" class="btn markdone" data-tick="'+id+'">Mark section done</button>'+
    '<button type="button" class="btn bm" data-star="'+id+'">☆ Star</button><span class="grow"></span>'+
    (nextId?'<button type="button" class="btn primary" data-goto="'+nextId+'">Next section</button>':'')+'</div>';
  inn.innerHTML=BOOK.secs[id]+bar;
  inn.dataset.ok='1';
  unit.classList.toggle('leaf',!$('.tunit',inn));
  restoreIn(inn);
  if(S.rv)$$('details.reveal',inn).forEach(function(d){if(!S.paperless||!d.closest('[data-paper="1"]'))d.open=true;});
  if(S.tp)$$('.tunit',inn).forEach(function(t){t.classList.add('open');});
  ensureVisibleTopic(unit);
  schedule(inn);
  paint();
}

function toggle(el,force){
  var open=force!=null?force:!el.classList.contains('open');
  el.classList.toggle('open',open);
  if(el.classList.contains('unit')&&open)fill(el);
  syncOpenUI(el);
  if(el.classList.contains('mod')){S.open['p'+el.dataset.p]=open?1:0;save();}
  return open;
}

document.addEventListener('click',function(e){
  var t=e.target;
  var tpl=t.closest('[data-toggle-pl]');if(tpl){e.stopPropagation();setPaperless(!S.paperless);return;}
  var ocalc=t.closest('[data-open-calc]');if(ocalc){e.stopPropagation();var wq=ocalc.closest('.wg');openCalc(wq?$('.nat input',wq):null);return;}
  var star=t.closest('[data-star]');if(star){e.stopPropagation();var id=star.dataset.star;S.star[id]=S.star[id]?0:1;if(!S.star[id])delete S.star[id];save();paint();
    toast(S.star[id]?'Starred':'Star removed');return;}
  var tick=t.closest('[data-tick]');if(tick){e.stopPropagation();var id2=tick.dataset.tick,dm=doneMap();if(dm[id2])delete dm[id2];else dm[id2]=Date.now();save(true,true);paint();
    if(dm[id2])toast((S.paperless?'Paper-less completed · ':'Completed · ')+Math.round(100*Object.keys(dm).length/NSEC)+'%');return;}
  var go=t.closest('[data-goto]');if(go){openSection(go.dataset.goto,true);return;}
  var nt=t.closest('[data-next]');if(nt){var cur=nt.closest('.tunit'),nx=cur.nextElementSibling;
    while(nx&&(!nx.classList.contains('tunit')||(S.paperless&&nx.dataset.paper==='1')))nx=nx.nextElementSibling;
    if(nx){cur.classList.remove('open');nx.classList.add('open');syncOpenUI(nx);scrollTo_(nx);}return;}
  var mh=t.closest('.mh');if(mh){toggle(mh.parentNode);return;}
  var uh=t.closest('.uh');if(uh){var u=uh.parentNode;var o=toggle(u);if(o){setLast(u.dataset.s);scrollTo_(u,true);}return;}
  var th=t.closest('.th');if(th){var tu=th.parentNode;tu.classList.toggle('open');syncOpenUI(tu);return;}
  if(t.closest('#prac-root'))return;
  var opt=t.closest('.opt');if(opt){pick(opt);return;}
  var ts=t.closest('[data-tosol]');if(ts){toSolution(ts.closest('.wg'));return;}
  var mg=t.closest('[data-multigo]');if(mg){gradeMulti(mg.closest('.wg'));return;}
  var ng=t.closest('[data-natgo]');if(ng){gradeNat(ng.closest('.wg'));return;}
  var sf=t.closest('[data-self]');if(sf){var card=sf.closest('.trynew');S.self[card.id]=sf.dataset.self;S.lab[card.id]=label(card);save();paintSelf(card);paint();return;}
  var run=t.closest('[data-run]');if(run){runPy(run.closest('.ex'),run);return;}
  var z=t.closest('.fig:not(.pending) img,[data-zoom] img,.card3d img');if(z&&!t.closest('.card3d')){zoom(z.src);return;}
});
document.addEventListener('keydown',function(e){
  if((e.key==='Enter'||e.key===' ')&&e.target.matches('.mh,.uh,.th')){e.preventDefault();e.target.click();}
  if(e.key==='Escape'){$('#lb').classList.remove('show');closeCalc();}
  if(e.key==='Enter'&&e.target.matches('.nat input')){gradeNat(e.target.closest('.wg'));}
});
document.addEventListener('toggle',function(e){var d=e.target;if(d.tagName==='DETAILS'&&d.classList.contains('reveal')){d.dataset.user='1';}},true);

function scrollTo_(el,soft){
  var y=el.getBoundingClientRect().top+window.pageYOffset-(document.getElementById('top').offsetHeight+6);
  if(soft&&Math.abs(el.getBoundingClientRect().top)<window.innerHeight*0.35)return;
  window.scrollTo({top:y,behavior:'smooth'});
}
function openSection(id,scroll,target){
  var s=SEC[id];if(!s)return;
  showView('read');
  var mod=$('#part-'+s.part);toggle(mod,true);
  var u=document.getElementById(id);toggle(u,true);setLast(id);
  if(target){var el=document.getElementById(target);
    if(el){var tu=el.closest('.tunit');if(tu)tu.classList.add('open');setTimeout(function(){scrollTo_(el);},60);return;}}
  if(scroll)setTimeout(function(){scrollTo_(u);},60);
}

/* ---------------- progress ---------------- */
function paint(){
  var dm=doneMap(),n=Object.keys(dm).filter(function(k){return SEC[k];}).length,pct=Math.round(100*n/NSEC);
  $('#ringp').setAttribute('stroke-dashoffset',String(88-88*n/NSEC));$('#ringpct').textContent=pct+'%';
  var doneLbl=S.paperless?'✓ Completed (Paper-less)':'✓ Completed',todoLbl=S.paperless?'Mark as completed (Paper-less)':'Mark as completed';
  $$('[data-tick]').forEach(function(b){var on=!!dm[b.dataset.tick];
    if(b.classList.contains('tick'))b.classList.toggle('on',on);
    else{b.classList.toggle('completed',on);b.textContent=on?doneLbl:todoLbl;}});
  $$('.unit').forEach(function(u){u.classList.toggle('done',!!dm[u.dataset.s]);});
  $$('[data-star]').forEach(function(b){var on=!!S.star[b.dataset.star];b.classList.toggle('on',on);
    if(b.classList.contains('star'))b.textContent=on?'★':'☆';else b.textContent=on?'★ Starred':'☆ Star';});
  BOOK.parts.forEach(function(p,pi){var c=$('[data-pc="'+pi+'"]');if(!c||!p.secs.length)return;
    var d=p.secs.filter(function(s){return dm[s.id];}).length;c.textContent=d+'/'+p.secs.length;});
  var nb=savedCount(),badge=$('#nav .badge');badge.hidden=!nb;badge.textContent=nb;
}
function setLast(id){S.last={id:id,y:0,t:Date.now()};save();resume();}
var scrollSave=null;
window.addEventListener('scroll',function(){
  var h=document.documentElement,max=h.scrollHeight-h.clientHeight;$('#pbar').style.width=(max>0?100*h.scrollTop/max:0)+'%';
  clearTimeout(scrollSave);scrollSave=setTimeout(function(){
    if(!$('#view-read').classList.contains('on'))return;
    var units=$$('.unit.open');var best=null;
    units.forEach(function(u){var r=u.getBoundingClientRect();if(r.top<window.innerHeight*0.5&&r.bottom>80)best=u;});
    if(best){var r=best.getBoundingClientRect();var topic=null;
      $$('.tunit.open',best).forEach(function(t){var tr=t.getBoundingClientRect();if(tr.top<window.innerHeight*0.5)topic=t;});
      S.last={id:best.dataset.s,y:Math.max(0,-r.top),topic:topic?+topic.dataset.t:null,t:Date.now()};save();}
  },400);
},{passive:true});
function resume(){
  var box=$('#resume');if(!S.last||!SEC[S.last.id]){box.innerHTML='';return;}
  var s=SEC[S.last.id];
  box.innerHTML='<button type="button" class="resume" id="resumebtn"><span><small>Continue reading</small><b>'+esc(s.plain)+'</b></span><span class="go">▸</span></button>';
  $('#resumebtn').onclick=function(){var L=S.last;openSection(L.id,false);var u=document.getElementById(L.id);
    if(L.topic!=null){var t=$('.tunit[data-t="'+L.topic+'"]',u);if(t){$$('.tunit',u).forEach(function(x){x.classList.toggle('open',x===t);});}}
    setTimeout(function(){var y=u.getBoundingClientRect().top+window.pageYOffset-(document.getElementById('top').offsetHeight+6)+(L.y||0);
      window.scrollTo({top:y,behavior:'auto'});},80);};
}

/* ---------------- questions ---------------- */
function keyOf(w){return w.dataset.key||'';}
function pick(opt){
  var w=opt.closest('.wg');if(!w||w.classList.contains('marked'))return;
  var box=opt.closest('.opts');
  if(box.classList.contains('multi')){opt.classList.toggle('sel');return;}
  $$('.opt',box).forEach(function(o){o.classList.toggle('sel',o===opt);});
  var k=keyOf(w);
  if(!k){S.q[w.id]={c:opt.dataset.o};save();msg(w,'Choice saved. Check it against the '+(w.classList.contains('exam')?'worked solution':'answer')+'.','');openReveal(w);return;}
  grade(w,[opt.dataset.o]);
}
function gradeMulti(w){
  var c=$$('.opt.sel',w).map(function(o){return o.dataset.o;});
  if(!c.length){msg(w,'Pick one or more options first.','');return;}
  if(!keyOf(w)){S.q[w.id]={c:c.join('')};save();msg(w,'Choice saved. Compare with the solution.','');openReveal(w);return;}
  grade(w,c);
}
function grade(w,choice,restoring){
  var k=keyOf(w).split(''),ok=choice.slice().sort().join('')===k.slice().sort().join('');
  w.classList.add('marked');
  $$('.opt',w).forEach(function(o){var v=o.dataset.o,isK=k.indexOf(v)>=0,isC=choice.indexOf(v)>=0;
    o.classList.remove('sel');o.classList.toggle('right',isK&&isC);o.classList.toggle('wrong',isC&&!isK);o.classList.toggle('miss',isK&&!isC);});
  var mb=$('[data-multigo]',w);if(mb)mb.hidden=true;
  msg(w,ok?'✓ Correct':'✗ Not quite. The answer is '+k.map(function(x){return '('+x+')';}).join(' and ')+'.',ok?'good':'badc');
  score(w,ok);
  if(!restoring){S.q[w.id]={c:choice.join(''),ok:ok?1:0};save();paint();}
  openReveal(w);
}
function num(s){s=String(s).replace(/−/g,'-').replace(/,/g,'').trim();var m=s.match(/^(-?\d*\.?\d+)\s*\/\s*(\d*\.?\d+)$/);return m?(+m[1])/(+m[2]):parseFloat(s);}
function gradeNat(w,restoring,val){
  var inp=$('.nat input',w);if(!inp)return;var v=val!=null?val:inp.value;if(!String(v).trim()){msg(w,'Type a number first.','');return;}
  var key=num(w.dataset.nat),got=num(v),ok=isFinite(got)&&Math.abs(got-key)<=Math.max(1e-9,Math.abs(key)*0.005+0.0051);
  inp.value=v;inp.classList.toggle('ok',ok);inp.classList.toggle('no',!ok);
  msg(w,ok?'✓ Correct':'✗ Not quite. The answer is '+w.dataset.nat+'.',ok?'good':'badc');score(w,ok);
  if(!restoring){S.q[w.id]={c:String(v),ok:ok?1:0};save();paint();openReveal(w);}
  else if(w.classList.contains('exam'))openReveal(w);
}
function label(el){
  var t=el.querySelector('.wh .tag,.ph .tag'),n=el.querySelector('.wh .ttl,.ph b');
  return ((t?t.textContent:'')+(n&&n.textContent?' · '+n.textContent:'')).replace(/\s+/g,' ').trim();}
function score(w,ok){S.lab[w.id]=label(w);var sc=$('.wh .sc',w);if(sc){sc.textContent=ok?'✓':'✗';sc.className='sc '+(ok?'good':'badc');}}
function msg(w,t,c){var m=$('.qmsg',w);m.textContent=t;m.className='qmsg '+(c||'');}
function openReveal(w){
  if(w.classList.contains('exam')){
    if(!$('[data-tosol]',w)){var b=document.createElement('button');b.type='button';b.className='btn tosol';b.dataset.tosol='1';
      b.textContent='Read the worked solution ▸';$('.wb',w).appendChild(b);}
    return;}
  var d=$('details.reveal',w);if(d&&!d.open)d.open=true;
}
function toSolution(w){
  var unit=w.closest('.unit'),d=unit&&$('details[data-sol]',unit);if(!d)return;
  var tu=d.closest('.tunit');if(tu){tu.classList.add('open');syncOpenUI(tu);}d.open=true;d.dataset.user='1';setTimeout(function(){scrollTo_(d);},40);
}
function paintSelf(card){var v=S.self[card.id];$$('[data-self]',card).forEach(function(b){b.classList.toggle('on',b.dataset.self===v);});
  var sc=$('.ph .sc',card);if(sc){sc.textContent=v==='y'?'✓':v==='n'?'✗ review':'';sc.className='sc '+(v==='y'?'good':v==='n'?'badc':'');}}
function restoreIn(root){
  $$('.wg.q',root).forEach(function(w){var r=S.q[w.id];
    if(!r){
      w.classList.remove('marked');
      $$('.opt',w).forEach(function(o){o.classList.remove('sel','right','wrong','miss');});
      var inp=$('.nat input',w);if(inp){inp.value='';inp.classList.remove('ok','no');}
      var mb=$('[data-multigo]',w);if(mb)mb.hidden=false;
      var qm=$('.qmsg',w);if(qm){qm.textContent='';qm.className='qmsg';}
      var sc=$('.wh .sc',w);if(sc){sc.textContent='';sc.className='sc';}
      return;
    }
    if(w.dataset.nat){gradeNat(w,true,r.c);return;}
    if(keyOf(w))grade(w,r.c.split(''),true);
    else $$('.opt',w).forEach(function(o){o.classList.toggle('sel',r.c.indexOf(o.dataset.o)>=0);});});
  $$('.trynew',root).forEach(paintSelf);
  /* spaced schedule: mark today and past dates */
  var mon={Dec:11,Jan:0,Feb:1,Nov:10},now=new Date();now.setHours(0,0,0,0);
  $$('table.ref tbody tr',root).forEach(function(tr){var c=tr.cells[0];if(!c)return;var m=c.textContent.match(/(\d{1,2})\s+(Dec|Jan|Feb|Nov)\b/);if(!m)return;
    var y=m[2]==='Dec'||m[2]==='Nov'?2026:2027,d=new Date(y,mon[m[2]],+m[1]);
    if(d.getTime()===now.getTime())tr.classList.add('today');else if(d<now)tr.classList.add('past');});
}
/* pictures: the data stays in BOOK.imgs until the picture comes near the screen */
var imgIO=('IntersectionObserver' in window)?new IntersectionObserver(function(en){en.forEach(function(x){
  if(x.isIntersecting){imgIO.unobserve(x.target);setImg(x.target);}});},{rootMargin:'900px 0px'}):null;
function setImg(im){var d=BOOK.imgs[im.dataset.i];if(d&&!im.getAttribute('src'))im.src=d;}
function schedule(root){$$('img[data-i]',root).forEach(function(im){if(imgIO)imgIO.observe(im);else setImg(im);});}

/* ---------------- Python (only when Run is tapped) ---------------- */
var PYW=null,pyReady=null,pyQ={},pyN=0;
var WORKER="var BASE='https://cdn.jsdelivr.net/pyodide/v0.26.4/full/';var py=null,boot=null;"+
 "function start(){importScripts(BASE+'pyodide.js');return loadPyodide({indexURL:BASE}).then(function(p){py=p;return py.runPythonAsync("+
 "'import sys, io, contextlib\\ndef _run(src):\\n    buf = io.StringIO()\\n    err = None\\n    ns = {\"__name__\": \"__main__\"}\\n    try:\\n        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):\\n            exec(compile(src, \"<cell>\", \"exec\"), ns)\\n    except BaseException as e:\\n        err = type(e).__name__ + \": \" + str(e)\\n    return buf.getvalue(), err\\n');});}"+
 "self.onmessage=function(ev){var d=ev.data;var t0=Date.now();if(!boot)boot=start();boot.then(function(){var r=py.globals.get('_run')(d.code).toJs();"+
 "postMessage({id:d.id,out:r[0],err:r[1],ms:Date.now()-t0});}).catch(function(e){boot=null;postMessage({id:d.id,fail:String(e&&e.message||e)});});};";
function runPy(ex,btn){
  var src=$('script.src',ex).textContent.replace(/<\\\//g,'</'),out=$('.out',ex);
  out.hidden=false;out.className='out';
  if(!navigator.onLine&&!PYW){out.textContent='Python needs the internet the first time (about 10 MB). Read the trace table for now, or run it when you are online.';return;}
  if(!PYW){try{PYW=new Worker(URL.createObjectURL(new Blob([WORKER],{type:'text/javascript'})));
      PYW.onmessage=function(e){var d=e.data,cb=pyQ[d.id];if(cb){delete pyQ[d.id];cb(d);}};}
    catch(e){out.textContent='This browser cannot start Python here ('+e.message+').';return;}}
  btn.disabled=true;var first=!pyReady;out.textContent=first?'Loading Python… the first run downloads about 10 MB, then it is quick.':'Running…';
  var id=++pyN,timer=setTimeout(function(){if(pyQ[id]){delete pyQ[id];btn.disabled=false;out.className='out err';
      out.textContent='Python is taking too long to load. Check the connection and tap Run again.';try{PYW.terminate();}catch(e){}PYW=null;pyReady=null;}},first?90000:20000);
  pyQ[id]=function(d){clearTimeout(timer);btn.disabled=false;
    if(d.fail){out.className='out err';out.textContent='Python could not load: '+d.fail+'\nTap Run to try again.';try{PYW.terminate();}catch(e){}PYW=null;pyReady=null;return;}
    pyReady=true;out.className='out'+(d.err?' err':'');out.textContent=(d.out||'')+(d.err?(d.out?'\n':'')+d.err:'')||'(no output)';
    var m=document.createElement('span');m.className='meta';m.textContent=d.ms+' ms';out.appendChild(m);};
  PYW.postMessage({id:id,code:src});
}

/* ---------------- lightbox ---------------- */
function zoom(src){var lb=$('#lb');$('img',lb).src=src;lb.classList.add('show');}
$('#lb').onclick=function(e){if(e.target.tagName!=='IMG')this.classList.remove('show');};

/* ---------------- views ---------------- */
function showView(v){
  document.body.dataset.view=v;
  $$('#nav button').forEach(function(b){b.classList.toggle('on',b.dataset.view===v);});
  $$('.view').forEach(function(s){s.classList.toggle('on',s.id==='view-'+v);});
  if(v==='practice')renderPractice();
  if(v==='cards')deck();
  if(v==='saved')savedView();
  if(v==='settings'){paintSync();updateInstallUI();}
  if(v!=='read')window.scrollTo(0,0);
}
$$('#nav button').forEach(function(b){b.onclick=function(){showView(b.dataset.view);};});
$('#brand').onclick=function(){showView('read');window.scrollTo({top:0,behavior:'smooth'});};

/* ---------------- practice (6 sections, 1-by-1, end-of-section evaluation) ---------------- */
var pracWarn=false,pracFilter='all',pracConfirmRetake=null;
function ensurePSec(sid){
  var sec=PRAC_MAP[sid];if(!sec)return null;
  var m=pracMode(),map=S.prac[m]||(S.prac[m]={});
  var qs=pracQs(sec);
  if(!map[sid])map[sid]=normPracSec(null,qs.length);
  return map[sid];
}
function pracAnsweredCount(qs,ps){
  var c=0;if(!ps||!ps.ans)return 0;
  qs.forEach(function(q){if(ps.ans['q'+q.n])c++;});
  return c;
}
function pracEvaluate(sid,force){
  var sec=PRAC_MAP[sid];if(!sec)return;
  var qs=pracQs(sec),ps=ensurePSec(sid);
  var miss=[];
  qs.forEach(function(q,i){if(!ps.ans['q'+q.n])miss.push({n:q.n,idx:i});});
  if(miss.length&&!force){pracWarn=miss;renderPractice();return;}
  var ok=0,wrong=0,blank=0;
  qs.forEach(function(q){
    var chosen=ps.ans['q'+q.n];
    if(!chosen)blank++;
    else if(chosen===q.key)ok++;
    else wrong++;
  });
  var now=Date.now();
  ps.submitted=true;ps.score=ok;ps.total=qs.length;
  ps.correct=ok;ps.wrong=wrong;ps.blank=blank;
  ps.submittedAt=now;ps.updatedAt=now;
  ps.history=ps.history||[];
  ps.history.push({score:ok,total:qs.length,answered:ok+wrong,at:now,ans:Object.assign({},ps.ans)});
  if(ps.history.length>15)ps.history=ps.history.slice(ps.history.length-15);
  pracWarn=false;pracFilter='all';pracConfirmRetake=null;
  save(true,true);
  renderPractice();
  window.scrollTo(0,0);
  toast('Evaluated · '+ok+' / '+qs.length+' ('+Math.round(100*ok/qs.length)+'%)');
}
function pracRetake(sid){
  var sec=PRAC_MAP[sid];if(!sec)return;
  var m=pracMode(),map=S.prac[m]||(S.prac[m]={}),qs=pracQs(sec);
  var prev=map[sid];
  var hist=(prev&&Array.isArray(prev.history))?prev.history.slice():[];
  map[sid]={
    idx:0,ans:{},submitted:false,score:null,total:qs.length,
    correct:0,wrong:0,blank:0,submittedAt:null,updatedAt:Date.now(),history:hist
  };
  pracWarn=false;pracConfirmRetake=null;pracFilter='all';
  S.prac.activeSec=sid;
  save(true,true);
  renderPractice();
  window.scrollTo(0,0);
}
function pracTitle(sec){return sec.title.replace(/\s*\(Q?\d+[–-]Q?\d+\)\s*$/,'');}
function renderPracticeHub(){
  var m=pracMode(),map=S.prac[m]||{},fullQ=0,totalQ=0,totalAns=0,evalScore=0,evalTotal=0,evalSecs=0;
  PRAC.forEach(function(sec){
    var qs=pracQs(sec);
    fullQ+=sec.qs.length;
    totalQ+=qs.length;
    var ps=map[sec.id];
    if(ps){
      totalAns+=pracAnsweredCount(qs,ps);
      if(ps.submitted){evalSecs++;evalScore+=(ps.score||0);evalTotal+=qs.length;}
    }
  });
  var acc=evalTotal?Math.round(100*evalScore/evalTotal)+'%':'—';
  var h=[];
  h.push('<header class="masthead"><p class="kick">Week 2 Cumulative Assessment · '+totalQ+(S.paperless?' / '+fullQ:'')+' Questions</p>'+
    '<h1>Section <em>Practice</em></h1>'+
    '<div class="modebar"><button type="button" class="modechip'+(S.paperless?' on':'')+'" data-toggle-pl="1">Paper-less: <b class="pl-state">'+(S.paperless?'On':'Off')+'</b></button>'+
    '<span class="sp"></span><span style="font-size:.76rem">'+(S.paperless?totalQ+' / '+fullQ+' Qs':fullQ+' Qs')+'</span></div>'+
    '<div class="prac-syncbar" id="prac-sync-pill"></div></header>');
  h.push('<div class="prac-sumgrid">'+
    '<div class="prac-stat"><b>'+evalScore+' / '+(evalTotal||totalQ)+'</b><small>'+(evalTotal?'Evaluated score':'Score (0 done)')+'</small></div>'+
    '<div class="prac-stat"><b>'+evalSecs+' / '+PRAC.length+'</b><small>Sections evaluated</small></div>'+
    '<div class="prac-stat"><b>'+totalAns+' / '+totalQ+'</b><small>Answered</small></div>'+
    '<div class="prac-stat"><b>'+acc+'</b><small>Accuracy</small></div></div>');
  h.push('<div class="prac-seclist">');
  PRAC.forEach(function(sec,si){
    var cls='m'+((si%4)+1),qs=pracQs(sec),ps=map[sec.id];
    var total=qs.length,ansC=pracAnsweredCount(qs,ps);
    var firstQ=sec.qs[0]?sec.qs[0].n:1,lastQ=sec.qs[sec.qs.length-1]?sec.qs[sec.qs.length-1].n:sec.qs.length;
    var titleClean=pracTitle(sec);
    var pill='<span class="prac-pill">Not started</span>',bar='';
    var meta=(S.paperless?(total+' / '+sec.qs.length+' Qs'):(total+' questions'));
    var acts='';
    if(ps&&ps.submitted){
      var pct=total?Math.round(100*ps.score/total):0;
      pill='<span class="prac-pill done">'+ps.score+' / '+total+' ('+pct+'%)</span>';
      bar='<div class="prac-bar"><i class="ok" style="width:'+(total?100*ps.correct/total:0)+'%"></i><i class="no" style="width:'+(total?100*ps.wrong/total:0)+'%"></i></div>';
      var best=ps.score;if(ps.history&&ps.history.length){ps.history.forEach(function(x){if(x.score>best)best=x.score;});}
      meta='✓ '+ps.correct+' right · ✗ '+ps.wrong+' wrong · — '+ps.blank+' blank'+
        (ps.history&&ps.history.length>1?' · '+ps.history.length+' attempts (best '+best+'/'+total+')':'');
      acts='<button type="button" class="btn primary" data-p-open="'+sec.id+'">Review</button>';
      if(pracConfirmRetake===sec.id){
        acts+='<span class="prac-inlineconf"><span style="font-size:.8rem;color:var(--dim)">New attempt?</span>'+
          '<button type="button" class="btn danger" data-p-retake-yes="'+sec.id+'">Yes, retake</button>'+
          '<button type="button" class="btn" data-p-retake-no="1">Cancel</button></span>';
      }else{
        acts+='<button type="button" class="btn" data-p-retake="'+sec.id+'">Retake</button>';
      }
    }else if(ps&&ansC>0){
      var curQ=qs[ps.idx]?qs[ps.idx].n:firstQ;
      pill='<span class="prac-pill prog">'+ansC+' / '+total+' answered</span>';
      bar='<div class="prac-bar"><i class="ans" style="width:'+(total?100*ansC/total:0)+'%"></i></div>';
      meta='In progress · Q'+curQ;
      acts='<button type="button" class="btn primary" data-p-open="'+sec.id+'">Resume Q'+curQ+'</button>';
      if(pracConfirmRetake===sec.id){
        acts+='<span class="prac-inlineconf"><span style="font-size:.8rem;color:var(--dim)">Clear?</span>'+
          '<button type="button" class="btn danger" data-p-retake-yes="'+sec.id+'">Yes, restart</button>'+
          '<button type="button" class="btn" data-p-retake-no="1">Cancel</button></span>';
      }else{
        acts+='<button type="button" class="btn" data-p-retake="'+sec.id+'">Restart</button>';
      }
    }else{
      bar='<div class="prac-bar"></div>';
      acts='<button type="button" class="btn primary" data-p-open="'+sec.id+'">Start</button>';
    }
    h.push('<div class="prac-sec-card '+cls+'" data-psec="'+sec.id+'">'+
      '<div class="prac-sec-top"><div class="ttl"><small>Section '+(si+1)+' · Q'+firstQ+'–Q'+lastQ+(S.paperless?' · Paper-less':'')+'</small><b>'+titleClean+'</b></div>'+pill+'</div>'+
      bar+'<div class="prac-sec-meta">'+meta+'</div><div class="prac-sec-acts">'+acts+'</div></div>');
  });
  h.push('</div>');
  $('#prac-root').innerHTML=h.join('');
  paintSync();
}
function renderPracticeActive(sec,ps){
  var qs=pracQs(sec),total=qs.length,idx=Math.max(0,Math.min(Math.max(0,total-1),ps.idx||0));ps.idx=idx;
  var q=qs[idx],chosen=ps.ans['q'+q.n]||'',ansC=pracAnsweredCount(qs,ps);
  var titleClean=pracTitle(sec);
  var h=[];
  h.push('<div class="prac-top"><button type="button" class="btn" data-p-back="1">← Sections</button>'+
    '<div class="ttl"><small>Section '+(sec._idx+1)+' of '+PRAC.length+' · Question '+(idx+1)+' of '+total+(S.paperless?' · Paper-less':'')+'</small><b>'+titleClean+'</b></div></div>');
  h.push('<div class="prac-syncbar" id="prac-sync-pill" style="margin:.1rem 0 .65rem"></div>');
  h.push('<div class="prac-navgrid" aria-label="Section questions">');
  qs.forEach(function(item,i){
    var isAns=!!ps.ans['q'+item.n],isCur=i===idx;
    h.push('<button type="button" class="prac-npill'+(isAns?' ans':'')+(isCur?' cur':'')+'" data-p-go="'+i+'" title="Question '+item.n+'">'+item.n+'</button>');
  });
  h.push('</div>');
  if(ansC===total&&idx<total-1){
    h.push('<div style="display:flex;justify-content:flex-end;margin:-.3rem 0 .55rem"><button type="button" class="btn primary" data-p-eval="1">Evaluate Section ('+total+'/'+total+') ✓</button></div>');
  }
  h.push('<div class="prac-qcard" data-p-qnum="'+q.n+'"><div class="prac-qhead">'+
    '<span class="qnum">Q'+q.n+'</span><span class="qstep">'+(idx+1)+' / '+total+'</span><span class="sp"></span>'+
    (q.calc?'<button type="button" class="minibtn calcbtn" style="margin-left:0" data-open-calc="1">Calc</button>':'')+
    (chosen?'<button type="button" class="minibtn" data-p-clear="1">Clear choice</button>':'<span class="qstep">Not answered</span>')+
    '</div><div class="prac-qbody"><div class="prac-qstem">'+q.stem+'</div><div class="opts">');
  q.opts.forEach(function(op){
    var l=op[0],txt=op[1],sel=(chosen===l);
    h.push('<button type="button" class="opt prac-opt'+(sel?' sel':'')+'" data-p-opt="'+l+'"><span class="bub">'+l+'</span><span class="ot">'+txt+'</span></button>');
  });
  h.push('</div>');
  if(pracWarn&&Array.isArray(pracWarn)&&pracWarn.length){
    var firstM=pracWarn[0];
    var list=pracWarn.slice(0,8).map(function(x){return 'Q'+x.n;}).join(', ')+(pracWarn.length>8?' …':'');
    h.push('<div class="prac-warn"><b>'+pracWarn.length+' question'+(pracWarn.length>1?'s':'')+' unanswered:</b> '+list+'. Evaluate this section now or jump back? '+
      '<div class="acts"><button type="button" class="btn" data-p-go="'+firstM.idx+'">Go to Q'+firstM.n+'</button>'+
      '<button type="button" class="btn primary" data-p-eval="force">Evaluate anyway</button></div></div>');
  }
  h.push('</div><div class="prac-foot">'+
    '<button type="button" class="btn" data-p-go="'+(idx-1)+'"'+(idx===0?' disabled':'')+'>‹ Prev</button>'+
    '<span class="sp">'+ansC+' / '+total+' answered</span>'+
    (idx<total-1
      ?'<button type="button" class="btn primary" data-p-go="'+(idx+1)+'">Next ›</button>'
      :'<button type="button" class="btn primary" data-p-eval="1">Evaluate Section ✓</button>')+
    '</div></div>');
  $('#prac-root').innerHTML=h.join('');
  paintSync();
}
function renderPracticeReview(sec,ps){
  var qs=pracQs(sec),total=qs.length,pct=total?Math.round(100*ps.score/total):0;
  var titleClean=pracTitle(sec);
  var nextSec=PRAC[sec._idx+1]||null;
  var missCount=ps.wrong+ps.blank;
  var h=[];
  h.push('<div class="prac-top"><button type="button" class="btn" data-p-back="1">← Sections</button>'+
    '<div class="ttl"><small>Section '+(sec._idx+1)+' Evaluated'+(S.paperless?' · Paper-less':'')+'</small><b>'+titleClean+'</b></div></div>');
  h.push('<div class="prac-syncbar" id="prac-sync-pill" style="margin:.1rem 0 .65rem"></div>');
  h.push('<div class="prac-scorecard"><div class="prac-scorebig"><b>'+ps.score+' / '+total+'</b><span>'+pct+'%</span></div>'+
    '<div class="prac-sec-meta"><span>✓ '+ps.correct+' Correct</span><span>✗ '+ps.wrong+' Wrong</span><span>— '+ps.blank+' Unanswered</span>'+
    (ps.submittedAt?'<span>Evaluated '+new Date(ps.submittedAt).toLocaleString([],{month:'short',day:'numeric',hour:'2-digit',minute:'2-digit'})+'</span>':'')+
    '</div><div class="prac-sec-acts">');
  if(pracConfirmRetake===sec.id){
    h.push('<span class="prac-inlineconf"><span style="font-size:.82rem;color:var(--dim)">Start a fresh attempt? (History is kept)</span>'+
      '<button type="button" class="btn danger" data-p-retake-yes="'+sec.id+'">Yes, retake</button>'+
      '<button type="button" class="btn" data-p-retake-no="1">Cancel</button></span>');
  }else{
    h.push('<button type="button" class="btn" data-p-retake="'+sec.id+'">Retake section</button>');
  }
  if(nextSec)h.push('<button type="button" class="btn primary" data-p-open="'+nextSec.id+'">Next section ▸</button>');
  h.push('</div></div>');
  h.push('<div class="prac-navgrid" aria-label="Evaluated summary">');
  qs.forEach(function(q){
    var c=ps.ans['q'+q.n],cls=!c?'sk':(c===q.key?'ok':'no');
    h.push('<button type="button" class="prac-npill '+cls+'" data-p-rev="'+q.n+'" title="Q'+q.n+'">'+q.n+'</button>');
  });
  h.push('</div>');
  h.push('<div class="prac-filters">'+
    '<button type="button" class="btn'+(pracFilter==='all'?' on':'')+'" data-p-filter="all">All ('+total+')</button>'+
    '<button type="button" class="btn'+(pracFilter==='miss'?' on':'')+'" data-p-filter="miss">Wrong &amp; Blank ('+missCount+')</button>'+
    '<button type="button" class="btn'+(pracFilter==='ok'?' on':'')+'" data-p-filter="ok">Correct ('+ps.correct+')</button></div>');
  var shown=0;
  qs.forEach(function(q){
    var c=ps.ans['q'+q.n],isOk=c===q.key,isBlank=!c;
    if(pracFilter==='miss'&&isOk)return;
    if(pracFilter==='ok'&&!isOk)return;
    shown++;
    var stCls=isBlank?'sk':(isOk?'ok':'no');
    var stTxt=isBlank?('— Unanswered · Correct answer: ('+q.key+')'):(isOk?('✓ Correct · ('+q.key+')'):('✗ Wrong · You chose ('+c+') · Correct answer: ('+q.key+')'));
    h.push('<div class="prac-revcard" id="prac-rev-'+q.n+'"><div class="prac-qhead"><span class="qnum">Q'+q.n+'</span>'+
      '<span class="qstep" style="margin-left:auto;color:'+(isOk?'var(--green)':isBlank?'var(--amber)':'var(--red)')+'">'+(isOk?'✓ Correct':isBlank?'— Blank':'✗ Wrong')+'</span></div>'+
      '<div class="prac-qbody"><div class="prac-qstem">'+q.stem+'</div><div class="opts marked">');
    q.opts.forEach(function(op){
      var l=op[0],txt=op[1],cls='';
      if(l===q.key&&c===l)cls=' right';
      else if(l===c&&l!==q.key)cls=' wrong';
      else if(l===q.key&&l!==c)cls=' miss';
      h.push('<div class="opt'+cls+'"><span class="bub">'+l+'</span><span class="ot">'+txt+'</span></div>');
    });
    h.push('</div><div class="prac-revstatus '+stCls+'">'+stTxt+'</div></div></div>');
  });
  if(!shown)h.push('<div class="empty">No questions match this filter.</div>');
  $('#prac-root').innerHTML=h.join('');
  paintSync();
}
function renderPractice(){
  var root=$('#prac-root');if(!root)return;
  if(!PRAC.length){root.innerHTML='<p class="empty">No practice questions available.</p>';return;}
  var sid=S.prac.activeSec;
  if(!sid||!PRAC_MAP[sid]){renderPracticeHub();return;}
  var sec=PRAC_MAP[sid],ps=ensurePSec(sid);
  if(ps.submitted)renderPracticeReview(sec,ps);
  else renderPracticeActive(sec,ps);
}
if($('#prac-root'))$('#prac-root').addEventListener('click',function(e){
  var t=e.target;
  var openB=t.closest('[data-p-open]');if(openB){pracWarn=false;pracConfirmRetake=null;pracFilter='all';S.prac.activeSec=openB.dataset.pOpen;save(false);renderPractice();window.scrollTo(0,0);return;}
  var backB=t.closest('[data-p-back]');if(backB){pracWarn=false;pracConfirmRetake=null;S.prac.activeSec=null;save(false);renderPractice();window.scrollTo(0,0);return;}
  var retB=t.closest('[data-p-retake]');if(retB){pracConfirmRetake=retB.dataset.pRetake;renderPractice();return;}
  var retN=t.closest('[data-p-retake-no]');if(retN){pracConfirmRetake=null;renderPractice();return;}
  var retY=t.closest('[data-p-retake-yes]');if(retY){pracRetake(retY.dataset.pRetakeYes);return;}
  var optB=t.closest('[data-p-opt]');if(optB){
    var sid=S.prac.activeSec,sec=PRAC_MAP[sid],ps=ensurePSec(sid),qs=sec?pracQs(sec):[];
    if(!sec||!ps||ps.submitted)return;
    var q=qs[ps.idx];if(!q)return;
    ps.ans['q'+q.n]=optB.dataset.pOpt;ps.updatedAt=Date.now();pracWarn=false;
    save(true);renderPractice();return;
  }
  var clrB=t.closest('[data-p-clear]');if(clrB){
    var sid2=S.prac.activeSec,sec2=PRAC_MAP[sid2],ps2=ensurePSec(sid2),qs2=sec2?pracQs(sec2):[];
    if(!sec2||!ps2||ps2.submitted)return;
    var q2=qs2[ps2.idx];if(!q2)return;
    delete ps2.ans['q'+q2.n];ps2.updatedAt=Date.now();pracWarn=false;
    save(true);renderPractice();return;
  }
  var goB=t.closest('[data-p-go]');if(goB){
    var sid3=S.prac.activeSec,sec3=PRAC_MAP[sid3],ps3=ensurePSec(sid3),qs3=sec3?pracQs(sec3):[];
    if(!sec3||!ps3||ps3.submitted)return;
    var ni=Math.max(0,Math.min(qs3.length-1,+goB.dataset.pGo));
    ps3.idx=ni;ps3.updatedAt=Date.now();pracWarn=false;
    save(true);renderPractice();window.scrollTo(0,0);return;
  }
  var evB=t.closest('[data-p-eval]');if(evB){
    var sid4=S.prac.activeSec;if(sid4)pracEvaluate(sid4,evB.dataset.pEval==='force');
    return;
  }
  var fltB=t.closest('[data-p-filter]');if(fltB){
    pracFilter=fltB.dataset.pFilter||'all';renderPractice();return;
  }
  var revB=t.closest('[data-p-rev]');if(revB){
    var qn=revB.dataset.pRev;
    if(pracFilter!=='all'){pracFilter='all';renderPractice();}
    var el=document.getElementById('prac-rev-'+qn);
    if(el)scrollTo_(el);
    return;
  }
});

/* ---------------- cue cards (Leitner boxes 1-3) ---------------- */
var cur=null;
function deck(){
  var all=BOOK.cues;
  if(!all.length){$('#deck').innerHTML='<p class="empty">No cue cards.</p>';return;}
  var cs=all.filter(function(c){return !!(S.done[c.sid]||S.donePl[c.sid]);});
  if(!cs.length){
    cur=null;
    $('#deck').innerHTML='<div class="empty"><b>▤</b>No unlocked cue cards.<div style="margin-top:.85rem"><button type="button" class="btn primary" id="deck-go-read">Read</button></div></div>';
    var gb=$('#deck-go-read');if(gb)gb.onclick=function(){showView('read');};
    return;
  }
  var box=function(c){return S.cards[c.id]||1;};
  var order=cs.slice().sort(function(a,b){return box(a)-box(b)||((S.cards['t_'+a.id]||0)-(S.cards['t_'+b.id]||0));});
  cur=order[0];
  var n=[0,0,0,0];cs.forEach(function(c){n[box(c)]++;});
  $('#deck').innerHTML='<div class="deckwrap"><div class="deck"><div class="card3d" id="card"><div class="face front"><span class="k">'+esc(cur.sec)+'</span>'+
    (cur.img&&BOOK.imgs[cur.img]?'<img src="'+BOOK.imgs[cur.img]+'" alt="'+esc(cur.alt)+'">':'')+'</div>'+
    '<div class="face back"><span class="k">'+esc(cur.sec)+'</span><div class="ctext">'+cur.html+'</div></div></div></div>'+
    '<div class="deckbar"><button type="button" class="btn" id="again">✗ Again</button><button type="button" class="btn primary" id="knew">✓ I knew it</button>'+
    '<button type="button" class="btn" id="where">Open in book</button></div>'+
    '<div class="boxes"><span>unlocked <b>'+cs.length+'/'+all.length+'</b></span><span>new/again <b>'+n[1]+'</b></span><span>learning <b>'+n[2]+'</b></span><span>known <b>'+n[3]+'</b></span></div></div>';
  $('#card').onclick=function(){this.classList.toggle('flip');};
  $('#again').onclick=function(){S.cards[cur.id]=1;S.cards['t_'+cur.id]=Date.now();save();deck();};
  $('#knew').onclick=function(){S.cards[cur.id]=Math.min(3,(S.cards[cur.id]||1)+1);S.cards['t_'+cur.id]=Date.now();save();deck();};
  $('#where').onclick=function(){openSection(cur.sid,true,'cue-'+cur.id);};
}

/* ---------------- saved view ---------------- */
function savedCount(){
  var n=Object.keys(S.star).length;
  for(var k in S.q)if(S.q[k].ok===0)n++;
  for(var j in S.self)if(S.self[j]==='n')n++;
  return n;
}
function secOf(qid){var m=qid.match(/^(.*-\d+)-\d+$/);return m&&SEC[m[1]]?m[1]:null;}
function savedView(){
  var h=[],stars=Object.keys(S.star).filter(function(k){return SEC[k];});
  var wrong=Object.keys(S.q).filter(function(k){return S.q[k].ok===0&&secOf(k);});
  var miss=Object.keys(S.self).filter(function(k){return S.self[k]==='n'&&secOf(k);});
  if(!stars.length&&!wrong.length&&!miss.length){$('#savedlist').innerHTML='<div class="empty"><b>☆</b>Nothing saved yet.</div>';return;}
  function item(sid,target,label){var s=SEC[sid];return '<button type="button" class="svitem" data-open="'+sid+'" data-target="'+(target||'')+'"><span><b>'+esc(label||s.plain)+'</b><small>'+
    esc(BOOK.parts[s.part].tab)+(label?' · '+esc(s.plain):'')+'</small></span><span class="go">▸</span></button>';}
  if(stars.length){h.push('<div class="svgroup">Starred sections</div>');stars.forEach(function(k){h.push(item(k));});}
  if(wrong.length){h.push('<div class="svgroup">Questions you got wrong</div>');wrong.forEach(function(k){h.push(item(secOf(k),k,S.lab[k]||'Question'));});}
  if(miss.length){h.push('<div class="svgroup">Try-its you missed</div>');miss.forEach(function(k){h.push(item(secOf(k),k,S.lab[k]||'Try it'));});}
  $('#savedlist').innerHTML=h.join('');
  $$('#savedlist [data-open]').forEach(function(b){b.onclick=function(){openSection(b.dataset.open,true,b.dataset.target||null);};});
}

/* ---------------- boot ---------------- */
try{
  document.body.dataset.view='read';
  buildTree();
  var hero=$('.hero img');if(hero&&!hero.getAttribute('src'))hero.parentNode.remove();
  BOOK.parts.forEach(function(p,pi){if(S.open['p'+pi])toggle($('#part-'+pi),true);});
  resume();
  function goHash(){
    var hs=location.hash.slice(1);
    if(hs==='read'||hs==='practice'||hs==='cards'||hs==='saved'||hs==='settings')showView(hs);
    else if(hs&&hs.indexOf('practice-')===0&&PRAC_MAP[hs.slice(9)]){S.prac.activeSec=hs.slice(9);showView('practice');}
    else if(hs&&SEC[hs])openSection(hs,true);
  }
  goHash();
  window.addEventListener('hashchange',goHash);
  paintSync();
  pullCloud(false);
  startStream();
  window.addEventListener('online',function(){syncStatus='idle';paintSync();pullCloud(false);startStream();});
  window.addEventListener('offline',function(){syncStatus='offline';paintSync();if(syncES){try{syncES.close();}catch(e){}syncES=null;}});
  window.addEventListener('focus',function(){pullCloud(false);});
  document.addEventListener('visibilitychange',function(){
    if(document.visibilityState==='hidden'){
      if(saveT)flushLocal();
      if(cloudDirty||pushT)pushCloud(true,true);
    }else if(document.visibilityState==='visible'){pullCloud(false);}
  });
  window.addEventListener('pagehide',function(){
    if(saveT)flushLocal();
    if(cloudDirty||pushT)pushCloud(true,true);
  });
  window.addEventListener('beforeinstallprompt',function(e){e.preventDefault();deferredInstall=e;updateInstallUI();});
  window.addEventListener('appinstalled',function(){deferredInstall=null;isStandalone=true;updateInstallUI();toast('App installed');});
  updateInstallUI();
  if('serviceWorker' in navigator&&/^https?:/.test(location.protocol)){
    window.addEventListener('load',function(){navigator.serviceWorker.register('sw.js').catch(function(){});});
  }
}catch(e){var b=$('#boot');if(b){b.className='err';b.textContent='Something went wrong while building the page: '+e.message;}else{toast('Error: '+e.message);}
  if(window.console)console.error(e);}
})();
"""


def main():
    book = Book()
    model, secs = book.build()
    practice = book.parse_practice()
    # one MathJax pass for the whole book
    items = [[t, 1 if d else 0] for t, d in book.math]
    print("maths:", len(items), "expressions")
    svgs, defs = render_math(items)
    svgs = [trim_svg(s) if s else None for s in svgs]
    defs = trim_svg(defs)
    defs = re.sub(r"^<svg[^>]*>|</svg>$", "", defs.strip())

    def put(s):
        def rep(mm):
            i = int(mm[1])
            tex, disp = book.math[i]
            sv = svgs[i]
            if sv is None:
                return '<code class="texerr">%s</code>' % html.escape(tex)
            if disp:
                return sv
            wm = re.search(r'width="([\d.]+)ex"', sv)
            if wm and float(wm[1]) > 24:
                return '<span class="mj-i mj-w">%s</span>' % sv
            return '<span class="mj-i">%s</span>' % sv
        return re.sub(r"\x00M(\d+)\x00", rep, s)

    for p in model:
        p["title"] = put(p["title"])
        p["intro"] = put(p["intro"])
        for s in p["secs"]:
            s["title"] = put(s["title"])
    secs = {k: put(v) for k, v in secs.items()}
    for c in book.cues:
        c["html"] = put(c["html"])
    for sec in practice:
        sec["title"] = put(sec["title"])
        for q in sec["qs"]:
            q["stem"] = put(q["stem"])
            q["opts"] = [[l, put(h)] for l, h in q["opts"]]
    # every glyph a formula uses must be in the shared cache
    have = set(re.findall(r'<path id="([^"]+)"', defs))
    all_html = "".join(secs.values()) + "".join(c["html"] for c in book.cues) + "".join(
        q["stem"] + "".join(h for _, h in q["opts"]) for sec in practice for q in sec["qs"]
    )
    used = set(re.findall(r'href="#([^"]+)"', all_html))
    if used - have:
        sys.exit("maths glyphs missing from the cache: %s" % sorted(used - have)[:10])
    cover = webp_data("textbook-designs/cover.png", "cover")
    out = page(model, secs, book.cues, practice, defs, cover[0] if cover else "")
    out = out.replace("{{COVER_HIDE}}", "" if cover else "hidden")
    OUT.write_text(out)
    print("exam keys:")
    for t, k in book.exam_keys:
        print("   %-46s %s" % (t, k))
    print("counts:", book.counts, " cues:", len(book.cues), " practice:", sum(len(s["qs"]) for s in practice))
    for m in sorted(book.missing):
        print("   missing image:", m)
    print("wrote", OUT.name, "%.2f MB" % (len(out.encode()) / 1e6))


# ------------------------------------------------------------------ /review/gate/ updates
# Applied ONLY when this script runs directly (`__main__`), so importing build_review_html
# from week3/day2/build_reader.py or week3/day3/build_reader.py leaves their patches intact.
def _stacked_aligned(tex):
    """Turn '\\begin{aligned}step && reason \\\\ ...\\end{aligned}' into stacked rows for phones."""
    st = tex.strip()
    m = re.fullmatch(r"\\begin\{aligned\}(.*)\\end\{aligned\}", st, re.S)
    if not m:
        return st
    rows = []
    for row in re.split(r"\\\\", m[1]):
        step, _, why = row.partition("&&")
        step = step.strip()
        if not step and not why.strip():
            continue
        rows.append(step)
        if why.strip():
            rows.append(r"&\qquad\class{rsn}{\scriptstyle %s}" % why.strip())
    return r"\begin{aligned}%s\end{aligned}" % r"\\ ".join(rows)


class ReviewBook(Book):
    def block(self, kind, data, ctx, plain, ans=None):
        if kind == "math":
            st = re.sub(r"\s*\\tag\{(\w+)\}", r"\\qquad(\1)", data.strip())
            if st.startswith(r"\begin{aligned}") and st.endswith(r"\end{aligned}") and "&&" in st:
                return ('<div class="wdm"><div class="dm">%s</div></div>'
                        '<div class="ndm"><div class="dm">%s</div></div>'
                        % (self.m(st, True), self.m(_stacked_aligned(st), True)))
            return '<div class="dm">%s</div>' % self.m(st, True)
        return super().block(kind, data, ctx, plain, ans)

    def quiz(self, kind, label, items, ans_items, key, tag, cls):
        """Convert 4-row '| Option | ... |' tables inside quizzes into tappable MCQ buttons."""
        new_items = []
        extra_opts = None
        for it in items:
            if (it[0] == "table" and len(it[1]) >= 2
                    and it[1][0][0].strip().lower() == "option"
                    and all(re.fullmatch(r"[A-D]", r[0].strip()) for r in it[1][1:])):
                hdr = [h.strip() for h in it[1][0]]
                parts = []
                for row in it[1][1:]:
                    letter = row[0].strip()
                    vals = " · ".join("<b>%s:</b> %s" % (html.escape(h), self.inline(c.strip(), True))
                                      for h, c in zip(hdr[1:], row[1:]))
                    parts.append('<button type="button" class="opt" data-o="%s"><span class="bub">%s</span><span class="ot">%s</span></button>'
                                 % (letter, letter, vals))
                extra_opts = '<div class="opts">%s</div>' % "".join(parts)
            else:
                new_items.append(it)
        out = super().quiz(kind, label, new_items, ans_items, key, tag, cls)
        if extra_opts:
            out = out.replace('<div class="qmsg" aria-live="polite"></div>',
                              extra_opts + '<div class="qmsg" aria-live="polite"></div>', 1)
            if key is None and ans_items:
                key = self.key_from(self.flat(ans_items))
            if key and key[0] == "mcq":
                kk = "".join(x.lower() if kind == "check" else x.upper() for x in key[1])
                if 'data-key="' not in out.split(">", 1)[0]:
                    out = out.replace('<div class="wg q %s"' % cls, '<div class="wg q %s" data-key="%s"' % (cls, kk), 1)
        return out


REVIEW_EXTRA_CSS = r"""
/* ===== /review/gate/ web-edition updates (from task_createday.md) ===== */
.wg.q [data-multigo],.wg.q [data-natgo]{display:none!important}
/* derivations: wide form with reasons column, stacked form on phones */
.ndm{display:none}
@media (max-width:640px){.wdm{display:none}.ndm{display:block}}
.ndm .rsn,.ndm [class~="rsn"]{fill:var(--dim);color:var(--dim)}
.dm>svg,.mj-w>svg{max-width:100%;height:auto}
/* sizes: one reading column; cue, figure and table caps for desktop */
@media (min-width:761px){
  body[data-view="read"].reading-wide main#app{max-width:min(50rem,calc(100vw - 6.5rem))}
}
.fig{max-width:min(100%,32.5rem)}
.fig.diagram img,.fig.photo img{width:auto;max-width:100%;max-height:22rem;margin:0 auto}
.tblwrap{display:block;width:fit-content;max-width:100%}
table.ref{width:auto;min-width:12rem}
@media (max-width:620px){.tblwrap:has(table.ref.cards){width:100%}}
.cue{grid-template-columns:min(38%,7.6rem) minmax(0,1fr)}
@media (min-width:900px){.cue{grid-template-columns:9.5rem minmax(0,1fr)}.fig{max-width:32.5rem}}
@media (max-width:640px){
  .cue{display:block}
  .cue>.cimg,.cue>.cimgs{float:left;width:6.6rem;margin:.1rem .75rem .35rem 0}
  .cue .ctext .dm,.cue .ctext .wdm,.cue .ctext .ndm,.cue .ctext .tblwrap{clear:left}
  .cue::after{content:'';display:block;clear:both}
}
img,svg{-webkit-touch-callout:none}
/* rules card example line (if used) */
.note.card .ex1{display:block;margin-top:.15rem;font-size:.92em;color:var(--dim)}
.note.card .ex1 b{font-family:var(--f-m);font-size:.66rem;letter-spacing:.1em;text-transform:uppercase;color:var(--red);margin-right:.3rem}
/* evaluation, per topic */
.evalbar{margin:1.2rem 0 .4rem;border:1.5px solid var(--blue);border-top:4px solid var(--amber);border-radius:.75rem;
  background:var(--bench);padding:.75rem .9rem .9rem;box-shadow:var(--shadow)}
.evalbar .evh{font-family:var(--f-m);font-size:.68rem;letter-spacing:.14em;text-transform:uppercase;color:var(--blue);font-weight:600}
.evalbar p{margin:.35rem 0 .7rem}
.evalbar .evscore b{font-family:var(--f-d);font-size:1.5rem;color:var(--blue)}
.evalbar .evwarn{color:var(--red);font-weight:600}
.evalbar .btn{margin-right:.4rem}
.evalbar .btn.primary{background:var(--blue);color:var(--on-accent)}
.wronglist{margin-top:.85rem;display:flex;flex-direction:column;gap:.55rem}
.wronglist .wl-h{font-family:var(--f-m);font-size:.66rem;letter-spacing:.12em;text-transform:uppercase;color:var(--red);font-weight:600}
.wrong{border:1px solid rgba(var(--red-rgb),.5);border-left:4px solid var(--red);border-radius:.6rem;padding:.55rem .75rem;background:var(--paper)}
.wrong .wq{margin:.2rem 0 .4rem}.wrong .wq p{margin:.22rem 0}
.wrong .wa{display:flex;flex-direction:column;gap:.18rem;font-size:.93em}
.wrong .wa span b{font-family:var(--f-m);font-size:.64rem;letter-spacing:.08em;text-transform:uppercase;margin-right:.35rem}
.wrong .wa .you b{color:var(--red)} .wrong .wa .key b{color:var(--green)}
.wrong .wgo{margin-top:.4rem;font-size:.82rem;padding:.26rem .65rem}
.wrong .wl-lab{font-family:var(--f-m);font-size:.68rem;color:var(--dim)}
.wrong .ex .exh button{display:none}
.tunit:not(.evald) .wg.q details.reveal,.tunit:not(.evald) details[data-sol],.unit:not(.exev) .wg.exam [data-tosol]{display:none!important}
.tunit:not(.evald):has(details[data-sol])>.tbody>.in::before{content:'The worked solution opens after you evaluate your GATE answer above.';
  display:block;color:var(--dim);font-style:italic;margin:.4rem 0}
.wg.q .opt.sel{border-color:var(--blue);background:rgba(var(--blue-rgb),.10)}
.wg.q .opt.sel .bub{background:var(--blue);border-color:var(--blue);color:var(--on-accent)}
.qmsg.saved{color:var(--dim);font-style:italic}
/* long-press pins */
#pins{position:fixed;right:.5rem;top:calc(var(--toph) + .5rem);z-index:95;display:flex;flex-direction:column;gap:.45rem;align-items:flex-end;pointer-events:none}
.pin{pointer-events:auto;width:min(46vw,17rem);max-height:34vh;overflow:auto;background:var(--bench);border:2px solid var(--blue);
  border-radius:.65rem;box-shadow:0 6px 22px rgba(0,0,0,.22);font-size:.82rem}
.pin.big{width:min(94vw,40rem);max-height:70vh;font-size:.95rem}
.pin .pinh{position:sticky;top:0;display:flex;align-items:center;gap:.3rem;background:var(--blue);color:var(--on-accent);padding:.22rem .35rem .22rem .55rem;z-index:1}
.pin .pinh span{flex:1;font-family:var(--f-m);font-size:.62rem;letter-spacing:.1em;text-transform:uppercase}
.pin .pinh button{border:0;background:rgba(255,255,255,.18);color:var(--on-accent);border-radius:.35rem;width:1.7rem;height:1.5rem;font-size:.85rem;line-height:1;cursor:pointer}
:root[data-theme="dark"] .pin .pinh button{background:rgba(0,0,0,.18)}
.pin .pinb{padding:.35rem;cursor:zoom-in}
.pin .pinb img{display:block;max-width:100%;height:auto;margin:0 auto}
.pin .pinb .tblwrap,.pin .pinb .fig{margin:0;max-width:none;width:auto}
.pin .pinb .dm{margin:0}
.pin .pinb .cimg{max-width:9rem;margin:0 auto}
.pressing{outline:3px solid rgba(var(--amber-rgb),.75);outline-offset:2px;transition:outline-color .2s}
@media (min-width:1100px){#pins{right:1rem}.pin{width:15rem}}
/* calculator: Casio fx-100 style */
#fx{position:fixed;z-index:125;left:50%;transform:translateX(-50%);bottom:calc(var(--navh) + .45rem);width:min(23rem,calc(100vw - .8rem));
  display:none;background:#2E3236;border-radius:1.1rem 1.1rem .9rem .9rem;padding:.55rem .55rem .6rem;box-shadow:0 14px 40px rgba(0,0,0,.42);
  user-select:none;-webkit-user-select:none;touch-action:manipulation;font-family:var(--f-m)}
#fx.show{display:block}
@media (min-width:900px){#fx{left:auto;right:1.25rem;transform:none;bottom:1.25rem}}
#fx .fx-top{display:flex;align-items:center;gap:.4rem;color:#C9CDD2;font-size:.62rem;letter-spacing:.12em;padding:0 .2rem .35rem}
#fx .fx-top b{flex:1;font-weight:600}
#fx .fx-top button{border:0;background:#454A50;color:#fff;border-radius:.4rem;padding:.2rem .5rem;font-size:.75rem;cursor:pointer}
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
  padding:.95rem 0 .3rem;line-height:1;box-shadow:0 2px 0 #1F2225;cursor:pointer}
#fx button.k sup{position:absolute;top:.17rem;left:0;right:0;text-align:center;font-size:.55rem;color:#F0B43C;font-weight:600}
#fx .fx-num button.k{background:#E6E3DA;color:#222;font-size:1.05rem;padding:.75rem 0 .5rem;font-weight:600;box-shadow:0 2px 0 #9C978B}
#fx .fx-num button.k.op{background:#D9D5CA}
#fx .fx-num button.k.del,#fx .fx-num button.k.ac{background:#B5452F;color:#fff;box-shadow:0 2px 0 #762819}
#fx .fx-num button.k.eq{background:#2B3E6E;color:#fff;box-shadow:0 2px 0 #15213F}
#fx button.k.shift{background:#E0A526;color:#1B1405}
#fx.sh button.k.shift{box-shadow:0 0 0 2px #fff inset}
#fx button.k:active{transform:translateY(1px);box-shadow:none}
#fx .fx-use{display:none}#fx.target .fx-use{display:inline-block}
"""

REVIEW_EXTRA_JS = r"""
/* ================= /review/gate/: evaluate each topic ================= */
function solTopic(unit){
  var ts=$$('.tunit',unit);
  for(var i=0;i<ts.length;i++){if($('details[data-sol]',ts[i]))return ts[i];}
  return ts.length?ts[ts.length-1]:null;
}
function scopeOf(w){var tu=w.closest('.tunit');if(tu)return tu;var u=w.closest('.unit');return u?solTopic(u):null;}
function topicKey(tu){var u=tu.closest('.unit');return 'ev-'+u.dataset.s+'-t'+tu.dataset.t;}
function evaluatedT(tu){var r=tu&&S.q[topicKey(tu)];return !!(r&&r.c==='ev');}
function hasKey(w){return !!(w.dataset.key||w.dataset.nat);}
function qVisible(w){return !(S.paperless&&w.closest('[data-paper="1"]'));}
function topicQs(tu){
  var qs=$$('.wg.q',tu).filter(function(w){return hasKey(w)&&qVisible(w);});
  var u=tu.closest('.unit');
  if(u&&tu===solTopic(u))qs=$$('.lead .wg.q',u).filter(function(w){return hasKey(w)&&qVisible(w);}).concat(qs);
  return qs;
}
function answerOf(w){var r=S.q[w.id];return r&&r.c?String(r.c):'';}
function isRight(w,c){
  if(!c)return false;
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
  msg(w,c?'Answer saved. It is checked when you evaluate'+(w.classList.contains('exam')?' your GATE answer.':' this topic.'):'','saved');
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
  var mon={Dec:11,Jan:0,Feb:1,Nov:10},now=new Date();now.setHours(0,0,0,0);
  $$('table.ref tbody tr',root).forEach(function(tr){var c=tr.cells[0];if(!c)return;var m=c.textContent.match(/(\d{1,2})\s+(Dec|Jan|Feb|Nov)\b/);if(!m)return;
    var y=m[2]==='Dec'||m[2]==='Nov'?2026:2027,d=new Date(y,mon[m[2]],+m[1]);
    if(d.getTime()===now.getTime())tr.classList.add('today');else if(d<now)tr.classList.add('past');});
  var tus=root.classList&&root.classList.contains('tunit')?[root]:$$('.tunit',root);
  tus.forEach(evalBar);
  var u=(root.classList&&root.classList.contains('unit'))?root:(root.closest&&root.closest('.unit'));
  if(u)syncExam(u);
}
function syncExam(u){var t=solTopic(u);u.classList.toggle('exev',!!(t&&evaluatedT(t)));}
function optText(w,letter){var o=$('.opt[data-o="'+letter+'"] .ot',w);return o?o.innerHTML:'';}
function choiceHtml(w,c){
  if(!c)return '<i>not answered</i>';
  if(w.dataset.nat)return esc(c);
  return c.split('').map(function(x){return '('+x+') '+optText(w,x);}).join('; ');
}
function wrongCard(w){
  var c=answerOf(w),key=w.dataset.nat||keyOf(w);
  var nodes=$$('.wb>p,.wb>.dm,.wb>.wdm,.wb>.ndm,.wb>.tblwrap,.wb>.fig,.wb>.ex',w).map(function(n){
    var cl=n.cloneNode(true);cl.removeAttribute('id');
    $$('[id]',cl).forEach(function(x){x.removeAttribute('id');});
    $$('img[data-i]',cl).forEach(function(im){var d=BOOK.imgs[im.dataset.i];if(d)im.src=d;});
    $$('script.src',cl).forEach(function(sc){sc.remove();});
    return cl.outerHTML;
  }).join('');
  return '<div class="wrong"><div class="wl-lab">'+esc(label(w))+'</div><div class="wq">'+nodes+'</div>'+
    '<div class="wa"><span class="you"><b>Yours</b>'+choiceHtml(w,c)+'</span><span class="key"><b>Answer</b>'+choiceHtml(w,key)+'</span></div>'+
    '<button type="button" class="btn wgo" data-gotoq="'+w.id+'">Go to the question ▴</button></div>';
}
function evalBar(tu){
  if(!tu)return;var inn=$('.tbody>.in',tu);if(!inn)return;
  var qs=topicQs(tu),ev=evaluatedT(tu);
  var oldBar=$('.evalbar',inn);
  tu.classList.toggle('evald',ev||!qs.length);
  if(!qs.length){if(oldBar)oldBar.remove();return;}
  var isGate=!!$('details[data-sol]',tu);
  var bar=oldBar;
  if(!bar){bar=document.createElement('div');bar.className='evalbar';
    var nx=$('.nexttopic',inn);
    if(isGate)inn.insertBefore(bar,inn.firstChild);else if(nx)inn.insertBefore(bar,nx);else inn.appendChild(bar);}
  var ans=qs.filter(function(w){return !!answerOf(w);}).length;
  var what=isGate?'your answer to the GATE question at the top of this section':ans+' of '+qs.length+(qs.length===1?' question':' questions')+' answered in this topic';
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
  var d=$('details[data-sol]',tu);if(d){d.open=true;d.dataset.user='1';}
  setTimeout(function(){var b=$('.evalbar',tu);if(b)scrollTo_(b);},40);
}
function retryTopic(k,btn){
  if(!btn.dataset.sure){btn.dataset.sure='1';btn.textContent='Tap again to clear this topic';return;}
  var tu=topicByKey(k);if(!tu)return;
  topicQs(tu).forEach(function(w){S.q[w.id]={c:''};delete S.lab[w.id];});
  S.q[k]={c:''};
  save(true);var u=tu.closest('.unit');restoreIn($('.ubody>.in',u));paint();
}
var _origApplyPaperless=applyPaperless;
applyPaperless=function(){_origApplyPaperless();$$('.unit.open').forEach(function(u){$$('.tunit',u).forEach(evalBar);syncExam(u);});};
document.addEventListener('click',function(e){
  var b=e.target.closest('[data-evalt]');if(b){evaluateTopic(b.dataset.evalt,b);return;}
  var r=e.target.closest('[data-reevalt]');if(r){retryTopic(r.dataset.reevalt,r);return;}
  var g=e.target.closest('[data-gotoq]');if(g){var q=document.getElementById(g.dataset.gotoq);if(q){var tu=q.closest('.tunit');
    if(tu&&!tu.classList.contains('open')){$$('.tunit.open',tu.parentNode).forEach(function(o){if(o!==tu&&!S.tp)o.classList.remove('open');});tu.classList.add('open');syncOpenUI(tu);}
    scrollTo_(q);q.classList.add('pressing');setTimeout(function(){q.classList.remove('pressing');},1400);}return;}
});

/* ================= one topic and one section open at a time ================= */
document.addEventListener('click',function(e){
  var th=e.target.closest('.th');
  if(th){var tu=th.parentNode;if(tu.classList.contains('open')){
      if(!S.tp)$$('.tunit.open',tu.parentNode).forEach(function(o){if(o!==tu)o.classList.remove('open');});
      syncOpenUI(tu);setTimeout(function(){scrollTo_(tu,true);},30);}return;}
  var uh=e.target.closest('.uh');
  if(uh&&!e.target.closest('.star,.tick')){var u=uh.parentNode;if(u.classList.contains('open')){
      $$('.unit.open').forEach(function(o){if(o!==u)toggle(o,false);});
      setTimeout(function(){scrollTo_(u,true);},30);}}
});
var _origOpenSection=openSection;
openSection=function(id,scroll,target){
  $$('.unit.open').forEach(function(o){if(o.id!==id)toggle(o,false);});
  _origOpenSection(id,scroll,target);
  if(target){var el=document.getElementById(target),tu=el&&el.closest('.tunit');
    if(tu&&!S.tp)$$('.tunit.open',tu.parentNode).forEach(function(o){if(o!==tu)o.classList.remove('open');});}
};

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
var FX={tok:[],shift:false,deg:true,ans:0,res:null,frac:false,target:null,err:'',done:false};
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
  return (s<0?'−':'')+(k1===1?h1:h1+'⁄'+k1);}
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
    if(fns[ch]){i++;if(peek()==='(')i++;var a=expr();if(peek()===')')i++;return fns[ch](a);}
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
  if(k.a==='ac'){FX.tok=[];FX.res=null;FX.err='';FX.frac=false;FX.done=false;fxPaint();return;}
  if(k.a==='del'){FX.tok.pop();FX.done=false;fxPaint();return;}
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
if($('#calcbtn'))$('#calcbtn').onclick=function(){
  var f=$('#fx');if(f&&f.classList.contains('show'))closeCalc();else openCalc(null);
};
document.addEventListener('keydown',function(e){
  var f=$('#fx');if(!f||!f.classList.contains('show'))return;
  if(e.target.matches&&e.target.matches('input,textarea'))return;
  var m={'Enter':'eq','=':'eq','Backspace':'del','Delete':'ac','+':'add','-':'sub','*':'mul','/':'div','.':'dot','(':'lp',')':'rp','^':'pow','!':'fact','p':'pi'};
  var id=/^[0-9]$/.test(e.key)?e.key:m[e.key];
  if(id){e.preventDefault();fxPress(id);}
});
"""


def patch_review_updates():
    """Upgrade /review/gate/ with per-topic eval, wrong-answer list, single-open accordions,
    long-press pins, Casio fx-100 calculator, desktop sizing and stacked derivations."""
    global TEMPLATE, JS, CSS, Book
    old_calc = re.search(r'<div id="calc-dock".*?\n</div>\n(?=<div id="lb")', TEMPLATE, re.S)
    if not old_calc:
        sys.exit("patch_review_updates: could not find #calc-dock in TEMPLATE")
    TEMPLATE = TEMPLATE.replace(old_calc[0], "", 1)
    anchor = "/* ---------------- cue cards (Leitner"
    if JS.count(anchor) != 1:
        sys.exit("patch_review_updates: expected one cue cards anchor in JS")
    JS = JS.replace(anchor, REVIEW_EXTRA_JS + anchor, 1)
    CSS = CSS + REVIEW_EXTRA_CSS
    Book = ReviewBook


if __name__ == "__main__":
    patch_review_updates()
    main()
