"""Prose (author/src/*.md) + generated questions (author/*.py) -> review_sources/*.md, twins.md and practice.md.

In the prose a line {{..}} stands for something this script puts in:
    {{exam day1/witness}}      the previous-year question of a reading, from ../week4/day1/witness.md
    {{practice day1/witness}}  the rules card and the four practice problems of the reading, each with its solution, and
                               after each problem its new questions (label "New · like P1")
    {{check name}}             one small check of author/checks.py
    {{q name name ..}}         these new questions; {{q S1}} takes every question whose label begins with "S1."
Never edit review_sources/w4d*.md, w3-repair.md, spaced.md, twins.md or practice.md by hand: edit author/ and run
    python3 author/write.py
"""
import importlib
import re
import sys
from pathlib import Path

AUTHOR = Path(__file__).resolve().parent
HERE = AUTHOR.parent
WEEK = HERE.parent / "week4"
sys.path.insert(0, str(AUTHOR))
import engine                       # noqa: E402

# the paper questions of the days carry their own registry; the order of the parts is the order of the page
PARTS = (("w4d1", "d1"), ("w4d2", "d2"), ("w4d3", "d3"), ("w4d4", "d4"), ("w3-repair", "repair"), ("spaced", "spaced"))
for _, mod in PARTS:
    importlib.import_module(mod)
importlib.import_module("checks")
importlib.import_module("paper")

# problems the student missed or asked about in the day (from the day reviews)
FLAGGED = {
    "day1/two-passes": (3,), "day1/sign-chart": (1, 4), "day1/centering": (1, 3, 4),
    "day2/closed-interval": (1, 2, 3, 4), "day2/subsets": (1, 2, 3), "day2/unit-vectors": (1, 3, 4),
    "day3/loocv": (4,), "day3/join-count": (4,), "day3/sigmoid-slope": (1, 2, 3), "day3/gram-matrix": (1, 2, 3, 4),
    "day4/binary-search": (1,), "day4/positive-solutions": (3,), "day4/alpha-beta": (3, 4), "day4/least-squares": (1,),
}
SETS = {1: "S1 · Day 1 — Witnesses, passes, signs, shadows (Q1–18)", 2: "S2 · Day 2 — Ends, pairs, subsets, unit vectors (Q19–36)",
        3: "S3 · Day 3 — Splits, joins, slopes, tables of dot products (Q37–54)", 4: "S4 · Day 4 — Halving, sharing, pruning, fitting (Q55–72)",
        5: "S5 · Week 3 repair (Q73–90)", 6: "S6 · Spaced practice (Q91–100)"}
# a solution names no book
NO_SOURCE = re.compile(r"\s*\((?:Cormen|Silberschatz|Strang)[^()]*\)|(?:Strang|Cormen|Silberschatz):\s*")


def day_text(ref):
    return (WEEK / (ref + ".md")).read_text()


def exam(ref):
    text = re.search(r"^## Previous-year[^\n]*\n(.*?)(?=^## )", day_text(ref), re.M | re.S)[1].strip()
    return re.sub(r"\]\(assets/exam-trees\.png\)", "](../week4/day4/assets/exam-trees.pdf){w=0.8}", text)


def problems(ref):
    """The card and the problems 1-4 of a reading: (card lines or None, [(stem lines, options, solution)])."""
    text = re.search(r"^## Practice\n(.*?)(?=^#{2,4} |\Z)", day_text(ref), re.M | re.S)[1]
    card = re.search(r"^> \[card\] ([^\n]*)\n((?:> [^\n]*\n)+)", text, re.M)
    probs = []
    for m in re.finditer(r"^([1-4])\. \[(\w+)\] (.*?)(?=^\d+b?\. \[|\Z)", text, re.M | re.S):
        stem, opts, sol, ans, where = [], [], [], None, "stem"
        for ln in m[3].split("\n"):
            s = ln[3:] if ln.startswith("   ") else ln
            o = re.match(r"\(([A-D])\)\s+(.*)$", s)
            if s.startswith("Answer:"):
                ans, where = s[7:].strip(), "answer"
            elif s.startswith("Hint:"):
                where = "hint"
            elif s.startswith("Solution:"):
                sol.append(s[9:].strip())
                where = "sol"
            elif where == "sol" and s.strip():
                sol.append(s)
            elif where == "stem" and o:
                opts.append("- (%s) %s" % (o[1], o[2]))
            elif where == "stem":
                stem.append(s.replace(", for example 1,2)", ")"))
        text_ = NO_SOURCE.sub("", " ".join(x.strip() for x in sol))
        if m[2] == "NAT" and not re.search(r"\*\*|\\mathbf", text_[-60:]):
            text_ += " **%s**" % ans
        probs.append((stem, opts, text_, sol))
    if [1, 2, 3, 4] != list(range(1, len(probs) + 1)):
        raise SystemExit("%s: %d practice problems" % (ref, len(probs)))
    return card, probs


def spaced_tables(lines):
    """A blank line before and after every table, so a caption and a sentence stay outside of it."""
    out = []
    for ln in lines:
        t = ln.lstrip().startswith("|")
        if out and out[-1].strip() and t != out[-1].lstrip().startswith("|"):
            out.append("")
        out.append(ln)
    return out


class Part:
    def __init__(self, name, number):
        self.name, self.main, self.twin = name, engine.Spread(100 + number), engine.Spread(200 + number)
        self.out, self.twins, self.sec, self.pos, self.done = [], [], 0, 0, []

    def put(self, *lines):
        self.out.extend(lines)

    def question(self, name, check=False):
        d = engine.Q[name]
        if d["done"] if "done" in d else False:
            raise SystemExit("%s is used twice" % name)
        d["done"] = True
        r = engine.make(d["kind"], name, d["fn"], d["args"], self.main)
        t = engine.make(d["kind"], name, d["fn"], d["twin"], self.twin)
        qid = "%s-%d-%d" % (self.name, self.sec, self.pos)
        self.pos += 1
        self.done.append((qid, name, d["kind"], r, t))
        low = (lambda x: x.lower()) if check else (lambda x: x)
        if check:
            self.put(":::check" + (" msq" if d["kind"] == "MSQ" else ""), r["stem"], *("(%s) %s" % (low(l), x) for l, x in r["opts"]), ":::", "")
            self.put(":::ans", "**(%s)** %s" % (low(r["key"]), low_letters(r["sol"])), ":::", "")
        else:
            key = ",".join(r["key"]) if r["opts"] else ("ordered " if r["extra"] else "") + r["key"]
            self.put(":::pq %s|%s|%s" % (d["kind"], key, d["label"]), *spaced_tables(r["stem"].split("\n")), *([""] if r["opts"] else []),
                     *("- (%s) %s" % o for o in r["opts"]), ":::", "")
            self.put(":::ans Solution", r["sol"], ":::", "")
            if r["hint"]:
                self.put(":::hint", r["hint"], ":::", "")
        sol = re.sub(r"\n*```.*?```", "", t["sol"], flags=re.S)
        self.twins += ["@" + qid, t["stem"], *("(%s) %s" % (low(l), x) for l, x in t["opts"]),
                       "= " + (low(t["key"]) if t["opts"] else ("ordered " if t["extra"] else "") + t["key"]),
                       "> " + (low_letters(sol) if check else sol), ""]

    def practice(self, ref):
        card, probs = problems(ref)
        flags = FLAGGED.get(ref, ())
        if card:
            self.put(":::card " + card[1], *(ln[2:] for ln in card[2].strip().split("\n")), ":::", "")
        mine = [n for n, d in engine.Q.items() if d["fn"].__module__ == dict(PARTS)[self.name] and n in SECTION[self.name][self.sec]]
        for k, (stem, opts, sol, _) in enumerate(probs, 1):
            self.put(":::prob P%d%s" % (k, " · flagged" if k in flags else ""), *spaced_tables(stem), *([""] + opts if opts else []), ":::", "")
            self.put(":::sol", sol, ":::", "")
            new = [n for n in mine if engine.Q[n]["label"] == "New · like P%d" % k]
            if len(new) != (3 if k in flags else 1):
                raise SystemExit("%s P%d: %d new questions, flagged: %s" % (ref, k, len(new), k in flags))
            for n in new:
                self.question(n)

    def write(self):
        for ln in (AUTHOR / "src" / (self.name + ".md")).read_text().split("\n"):
            if ln.startswith("## "):
                self.sec, self.pos = self.sec + 1, 0
            if re.match(r":::(exam|try)\b", ln):
                self.pos += 1
            m = re.fullmatch(r"\{\{(\w+) (.*)\}\}", ln)
            if not m:
                self.put(ln)
            elif m[1] == "exam":
                self.put(exam(m[2]))
            elif m[1] == "practice":
                self.practice(m[2])
            elif m[1] == "check":
                self.question(m[2], True)
            elif m[1] == "q":
                names = [n for n, d in engine.Q.items() if d["label"].startswith(m[2] + ".")] if re.fullmatch(r"S\d", m[2]) else m[2].split()
                for n in names:
                    self.question(n)
            else:
                raise SystemExit("%s: %s" % (self.name, ln))
        text = re.sub(r"\n{3,}", "\n\n", "\n".join(self.out)).strip() + "\n"
        return text


def low_letters(s):
    s = re.sub(r" Answer \*\*\([A-D]\)(?:, \([A-D]\))*\*\*\.", "", s)
    return re.sub(r"\(([A-D])\)", lambda m: "(%s)" % m[1].lower(), s)


def sections(mod):
    """The '# ==== 1.2 title' lines of a question file: {section number: names of its functions}."""
    out, k = {}, 0
    for ln in (AUTHOR / (mod + ".py")).read_text().split("\n"):
        if re.match(r"# =+ \d\.\d", ln):
            k += 1
            out[k] = set()
        m = re.match(r"def (\w+)\(", ln)
        if m and k:
            out[k].add(m[1])
    return out


SECTION = {name: sections(mod) for name, mod in PARTS[:4]}


def build():
    """-> ({file: text}, [(question id, name, kind, question, twin)], [paper questions])"""
    for d in engine.Q.values():
        d.pop("done", None)
    files, done, twins = {}, [], []
    for k, (name, _) in enumerate(PARTS):
        p = Part(name, k)
        files["review_sources/%s.md" % name] = p.write()
        done += p.done
        twins += p.twins
    left = [n for n, d in engine.Q.items() if "done" not in d]
    if left:
        raise SystemExit("questions that no page uses: %s" % left)
    files["twins.md"] = ("# Twins of the Week 4 review: the same question with other values\n\nWritten by author/write.py; do not edit. One block for each "
                         "question, named by the question's id in the page (part, section, position):\n`@id`, the stem, the options, `= key`, `> ` the explanation.\n\n") + "\n".join(twins).strip() + "\n"
    out = ["# Week 4 cumulative practice paper", "", "100 MCQ (OMR, four options, one right). Sets 1–4: 18 per Week 4 day, weighted to the readings the day reviews flagged. "
           "Set 5: 18 on the misses of the Week 3 paper. Set 6: 10 spaced items. Rules: ../week3-review/create_practice.md. Written by author/write.py; do not edit.", ""]
    n, paper = 0, []
    for k in sorted(engine.PAPER):
        sp = engine.Spread(300 + k)
        out += ["## " + SETS[k], ""]
        for d in engine.PAPER[k]:
            r = engine.make("MCQ", d["name"], d["fn"], d["args"], sp)
            n += 1
            paper.append((n, d["name"], r))
            lines = [x for x in r["stem"].split("\n") if x.strip()]
            out.append("%d. [MCQ] %s" % (n, lines[0]))
            out += ["   " + x for x in lines[1:]] + ["   (%s) %s" % o for o in r["opts"]]
            out += ["   Answer: " + r["key"], "   Solution: " + r["sol"]]
        out.append("")
    files["practice.md"] = "\n".join(out).strip() + "\n"
    return files, done, paper


if __name__ == "__main__":
    files, done, paper = build()
    for f, text in files.items():
        (HERE / f).parent.mkdir(exist_ok=True)
        (HERE / f).write_text(text)
    print("%d questions with twins, %d paper questions" % (len(done), len(paper)))
