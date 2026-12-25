"""The keyed questions of the Week 3 review as plain data: {id: dict(kind, stem, opts, key, sol)}.

An id is what the page uses: part-section-position, positions counted over :::exam, :::try, :::check and :::pq.
Read by verify_keys.py (keys) and build_review_app.py (twins).
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "review_sources"
PARTS = ("w3d1", "w3d2", "w3d3", "w3d4", "w2-repair", "spaced")
BLOCK = re.compile(r"^:::(exam|try|check|pq)\b([^\n]*)\n(.*?)^:::$(?:\n+:::ans[^\n]*\n(.*?)^:::$)?", re.M | re.S)


def options(body):
    """(stem, [(letter, text)]) of a body with '- (A) ..' or '(a) ..' lines."""
    stem, opts = [], []
    code = False
    for ln in body.split("\n"):
        if ln.startswith("```"):
            code = not code
        m = None if code else re.match(r"(?:- )?\(([A-Da-d])\)\s+(.*)$", ln)
        if m:
            opts.append((m[1], m[2].strip()))
        elif opts and ln.strip():
            opts[-1] = (opts[-1][0], opts[-1][1] + " " + ln.strip())
        else:
            stem.append(ln)
    return "\n".join(stem).strip(), opts


def bold_key(text):
    m = re.search(r"\*\*((?:\([A-Da-d]\)(?:, | and )?)+)\.?\*\*", text or "")
    return "".join(re.findall(r"\(([A-Da-d])\)", m[1])) if m else None


def originals():
    out = {}
    for part in PARTS:
        text = (SRC / f"{part}.md").read_text()
        for k, sec in enumerate(re.split(r"^## ", text, flags=re.M)[1:], 1):
            for n, m in enumerate(BLOCK.finditer(sec)):
                kind, args, body, ans = m[1], m[2].strip(), m[3], (m[4] or "").strip()
                stem, opts = options(body)
                q = dict(kind=kind, stem=stem, opts=opts, sol=ans, args=args)
                if kind == "pq":
                    typ, key, label = args.split("|")
                    q.update(type=typ, key=key.replace(",", "") if typ != "NAT" else key, label=label)
                elif kind == "check":
                    q.update(type="MSQ" if args == "msq" else "MCQ", key=bold_key(ans))
                elif kind == "try":
                    q.update(type="MSQ" if "MSQ" in args else "MCQ" if opts else "NAT", key=bold_key(ans))
                    if not opts:
                        b = re.search(r"\*\*(-?[\d.]+?)\.?\*\*", ans)
                        q["key"] = b[1] if b else None
                else:
                    sol = re.search(r"^:::solution.*?^:::$", sec, re.M | re.S)
                    end = re.findall(r"Answer:? \*\*(.+?)\*\*", sol[0] if sol else "")
                    q.update(type="MSQ" if "MSQ" in args else "MCQ" if opts else "NAT", key=None, sol="")
                    if end:
                        q["key"] = "".join(re.findall(r"\(([A-D])\)", end[0])) or end[0].strip(".")
                out["%s-%d-%d" % (part, k, n)] = q
    return out


def twins():
    """twins.md -> {original id: dict(stem, opts, key, sol)}."""
    out = {}
    for m in re.finditer(r"^@(\S+)\n(.*?)(?=^@|\Z)", (HERE / "twins.md").read_text(), re.M | re.S):
        body, key, rest = re.split(r"^= (.+)$", m[2], maxsplit=1, flags=re.M)
        stem, opts = options(body)
        sol = " ".join(ln.lstrip("> ").strip() for ln in rest.strip().split("\n"))
        if m[1] in out or not sol:
            raise SystemExit("twins.md: %s is there twice, or has no explanation" % m[1])
        out[m[1]] = dict(stem=stem, opts=opts, key=key.strip(), sol=sol)
    return out


def paper():
    out = {}
    text = (HERE / "practice.md").read_text()
    for m in re.finditer(r"^(\d+)\. \[MCQ\] (.*?)(?=^\d+\. \[MCQ\]|^## |\Z)", text, re.M | re.S):
        body, _, sol = m[2].partition("\n   Answer: ")
        body = re.sub(r"^   ", "", body, flags=re.M)
        stem, opts = options(body)
        out["paper-" + m[1]] = dict(kind="paper", type="MCQ", stem=stem, opts=opts, key=sol[0], sol=sol[2:])
    return out
