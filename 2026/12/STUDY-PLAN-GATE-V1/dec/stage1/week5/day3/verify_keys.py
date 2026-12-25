"""Work out every answer key of Week 5, Day 3 by code and compare it with the key printed in the readings.

No printed key is trusted. For each check, twin and practice problem a rule below reads the option TEXTS and the
numbers, vectors, sentences or powers from the .md file, works out which options are right, and the result must be the
printed letters. Data sets and losses are counted with exact fractions, sentences are tested in all worlds, and power
equations are solved with SymPy. A question without a rule, an option text that a rule does not know, or a different
letter stops the build.
Run: python3 verify_keys.py     (build_reader.py calls check() before it builds)
"""
from fractions import Fraction as F
from itertools import product
import math
import random
import re
import sys
from pathlib import Path

sys.path.append(str(Path.home() / ".cache/review-html/py"))      # python3 -m pip install --target ~/.cache/review-html/py sympy
import sympy as sp      # noqa: E402

DAY = Path(__file__).resolve().parent
FILES = ("all-pairs", "price-of-size", "must-follow", "same-base")


# ------------------------------------------------------------------ read the questions
def split_opts(text, pat):
    parts = re.split(r"(?:(?<=\s)|^)\((%s)\)\s+" % pat, text)
    return [(parts[k], parts[k + 1].strip()) for k in range(1, len(parts) - 1, 2)]


def questions(name):
    """{'c5': [options [(letter, text)], printed key, body text]}, 't5' for twins, 'p2' / 'p2b' for practice."""
    text = (DAY / f"{name}.md").read_text()
    out, printed = {}, {}
    for block in re.findall(r"#### Check answers[^\n]*\n(.*?)(?=\n#|\Z)", text, re.S):
        for m in re.finditer(r"^(\d+)\. (.*)$", block, re.M):
            printed["c" + m[1]] = m[2]
    for m in re.finditer(r"^> \[(check|twin) (\d+)( msq)?\]\n((?:>.*\n)+)", text, re.M):
        qid, body = m[1][0] + m[2], re.sub(r"^> ?", "", m[4], flags=re.M)
        body, _, ans = body.partition("\nAnswer:")
        first = re.search(r"^\(a\)", body, re.M)
        out[qid] = dict(opts=split_opts(body[first.start():], "[a-d]"), key=ans.strip() or printed.get(qid, ""), body=body[:first.start()], kind="C")
    for m in re.finditer(r"^(\d+b?)\. \[(MCQ|MSQ|NAT)\](.*?)(?=^\d+b?\. \[|^#|\Z)", text.partition("## Practice")[2], re.M | re.S):
        a = re.search(r"^\s*Answer: (.*)$", m[3], re.M)[1]
        out["p" + m[1]] = dict(opts=re.findall(r"^\s+\(([A-D])\) (.*)$", m[3], re.M), key=a, body=m[3].partition("Answer:")[0],
                               sol=m[3].partition("Solution:")[2], kind=m[2])
    return out


def num(s):
    s = s.replace("$", "").replace("−", "-").strip()
    s = re.sub(r"\\[td]?frac(\d)(\d)$", r"\1/\2", s)
    s = re.sub(r"\\[td]?frac\{?(\d+)\}?\{?(\d+)\}?", r"\1/\2", s).rstrip("%")
    if not re.fullmatch(r"-?\d+(?:\.\d+)?(?:/\d+)?", s):
        raise ValueError("not a number: %r" % s)
    return F(s)


def val(want):
    want = want if isinstance(want, F) else F(str(want))
    return lambda q: [l for l, t in q["opts"] if num(t) == want]


def text(table):
    def rule(q):
        for _, t in q["opts"]:
            if t not in table:
                raise ValueError("no truth value for the option %r" % t)
        if len(table) != len(q["opts"]):
            raise ValueError("rule knows %d options, the file has %d" % (len(table), len(q["opts"])))
        return [l for l, t in q["opts"] if table[t]]
    return rule


def tables(body):
    """The Markdown tables of a question: [(caption or '', head, rows)]."""
    out, cap, cur = [], "", None
    for line in body.split("\n"):
        line = line.strip()
        if line.startswith("|"):
            cells = [c.strip().replace("$", "").replace("−", "-").replace("**", "") for c in line.strip("|").split("|")]
            if cur is None:
                cur = (cap, cells, [])
                out.append(cur)
            elif not set(line) <= set("|- "):
                cur[2].append(cells)
        else:
            cur = None
            m = re.fullmatch(r"\*\*(\w+)\*\*", line)
            cap = m[1] if m else ("" if line else cap)
    return out


def first_table(name):
    """the first table of a reading; it stands in a box, so the quote marks go first"""
    return tables(re.sub(r"^> ?", "", (DAY / f"{name}.md").read_text(), flags=re.M))[0]


def same(want):
    """The option whose text is exactly this."""
    return lambda q: [l for l, t in q["opts"] if t == want]


def near(want, places=2):
    """The option that is the wanted number rounded to so many places (half goes up)."""
    w = F(int(F(str(want)) * 10 ** places + F(1, 2)), 10 ** places)
    return lambda q: [l for l, t in q["opts"] if num(t) == w]


def nums(s):
    return [F(x) for x in re.findall(r"(?<![\w.])-?\d+(?:\.\d+)?", s.replace("−", "-").replace("%", ""))]


def grid(q):
    """the numbers of the (one) table of a question, without its head and its first column"""
    (_, head, rows), = tables(q["body"])
    return [[F(c) if re.fullmatch(r"-?\d+", c) else c for c in r[1:]] for r in rows]


# ------------------------------------------------------------------ data sets, with exact fractions
def stats(x):
    x = [F(v) for v in x]
    n, m = len(x), sum(x) / F(len(x))
    S = sum((v - m) ** 2 for v in x)
    return dict(n=n, mean=m, dev=[v - m for v in x], S=S, pairs=sum((a - b) ** 2 for a in x for b in x), half=sum((x[i] - x[j]) ** 2 for i in range(n) for j in range(i + 1, n)), s2=S / (n - 1), sq=sum(v * v for v in x))


rnd = random.Random(3)
SETS = [[rnd.randint(-6, 9) for _ in range(rnd.randint(2, 7))] for _ in range(60)]
SETS = [x for x in SETS if len(set(x)) > 1]
FLAT = [[5, 5, 5], [0, 0], [-2] * 4]
for _x in SETS + FLAT:      # the rules of the reading hold on every sample
    _d = stats(_x)
    assert _d["pairs"] == 2 * _d["n"] * _d["S"] and _d["half"] == _d["n"] * _d["S"] and _d["S"] == _d["sq"] - _d["n"] * _d["mean"] ** 2 and sum(_d["dev"]) == 0
WORDS = dict(two=2, three=3, four=4, five=5, six=6, seven=7, eleven=11, thirteen=13)


def size(q):
    """the number of values: a word at the start, or n=..."""
    m = re.search(r"\$n=(\d+)\$", q["body"])
    return int(m[1]) if m else WORDS[re.search(r"\b(%s)\b" % "|".join(WORDS), q["body"], re.I)[1].lower()]


def given(q, name):
    """the number after 'name=' in the question"""
    return F(re.search(re.escape(name) + r"=\s*(-?[\d.]+)", q["body"])[1].rstrip("."))


DATA = lambda q: [int(v) for v in re.findall(r"-?\d+", re.search(r"(?:data are|data|values) ((?:-?\d+(?:, | and )?)+)", q["body"])[1])]      # noqa: E731
deviation = lambda q: val(int(re.search(r"the value (-?\d+)", q["body"])[1]) - stats(DATA(q))["mean"])(q)      # noqa: E731
last_dev = lambda q: val(-sum(int(v) for v in re.findall(r"-?\d+", q["body"].replace("−", "-"))))(q)      # noqa: E731
S_of = lambda q: val(stats(DATA(q))["S"])(q)      # noqa: E731
shortcut = lambda q: given(q, r"\sum x_i^2") - given(q, r"\sum x_i") ** 2 / size(q)      # noqa: E731


def moved(f, table):
    """statements about data sets before (a) and after (b) the change f"""
    pairs = [(stats(x), stats([f(v) for v in x])) for x in SETS]
    return text({k: all(t(a, b) for a, b in pairs) for k, t in table.items()})


def times(q):
    """what happens to the sample variance"""
    t = q["body"]
    f = (lambda v: 3 * v) if "multiplied by 3" in t else (lambda v: v + 7) if "increased by 7" in t else None
    pr = [(stats(x)["s2"], stats([f(v) for v in x])["s2"]) for x in SETS]

    def fits(o):
        if o == "It stays the same.":
            return all(a == b for a, b in pr)
        m = re.fullmatch(r"It (is multiplied|increases) by (\d+)\.", o)
        return all(b == (a * int(m[2]) if m[1] == "is multiplied" else a + int(m[2])) for a, b in pr)
    return [l for l, o in q["opts"] if fits(o)]


def in_s2(name):
    ev = {"$2ns^2$": lambda n, s: 2 * n * s, "$2n(n-1)s^2$": lambda n, s: 2 * n * (n - 1) * s, "$n(n-1)s^2$": lambda n, s: n * (n - 1) * s, "$2(n-1)s^2$": lambda n, s: 2 * (n - 1) * s,
          "$(n-1)s^2$": lambda n, s: (n - 1) * s, "$n^2s^2$": lambda n, s: n * n * s}
    return lambda q: [l for l, o in q["opts"] if all(ev[o](stats(x)["n"], stats(x)["s2"]) == stats(x)[name] for x in SETS)]


def every(sets, table):
    return text({k: all(t(stats(x)) for x in sets) for k, t in table.items()})


def gate_like(q):
    n, m = size(q), re.search(r"\\frac\{1\}\{(\d+)\}\\sum_i\\sum_j\(x_i-x_j\)\^2=(\d+)", q["body"])
    k = int(re.search(r"\\frac\{1\}\{(\d+)\}\\sum_i\(x_i-\\bar x\)\^2", q["body"])[1])
    return F(int(m[1]) * int(m[2]), 2 * n) / k


PAIRS, HALF = r"\sum_i\sum_j(x_i-x_j)^2", r"\sum_{i<j}(x_i-x_j)^2"
AP = {
    "c1": deviation, "t1": deviation, "c2": last_dev, "t2": last_dev, "c3": S_of, "t3": S_of, "c4": lambda q: val(shortcut(q))(q), "t4": lambda q: val(shortcut(q))(q),
    "c5": lambda q: val(size(q) ** 2)(q), "t5": lambda q: val(size(q) ** 2)(q), "c6": lambda q: val(stats(DATA(q))["pairs"])(q), "t6": lambda q: val(stats(DATA(q))["pairs"])(q),
    "c7": lambda q: val(2 * size(q) * given(q, "S"))(q), "t7": lambda q: val(2 * size(q) * given(q, "S"))(q),
    "c8": moved(lambda v: v + 5, {"The mean increases by 5.": lambda a, b: b["mean"] == a["mean"] + 5, "$S$ stays the same.": lambda a, b: a["S"] == b["S"], "$\\sum_i\\sum_j(x_i-x_j)^2$ stays the same.": lambda a, b: a["pairs"] == b["pairs"],
                                  "Every deviation increases by 5.": lambda a, b: [d + 5 for d in a["dev"]] == b["dev"]}),
    "t8": moved(lambda v: 2 * v, {"The deviations double.": lambda a, b: [2 * d for d in a["dev"]] == b["dev"], "$S$ doubles.": lambda a, b: 2 * a["S"] == b["S"],
                                  "$\\sum_i\\sum_j(x_i-x_j)^2$ becomes 4 times as large.": lambda a, b: 4 * a["pairs"] == b["pairs"], "$S$ stays the same.": lambda a, b: a["S"] == b["S"]}),
    "c9": lambda q: val(given(q, "S") / (size(q) - 1))(q), "t9": lambda q: val(given(q, "S") / size(q))(q),
    "c10": lambda q: val(given(q, PAIRS) / (2 * size(q)) / (size(q) - 1))(q), "t10": lambda q: val(given(q, PAIRS) / (2 * size(q)) / (size(q) - 1))(q),
    "c11": lambda q: val(given(q, HALF) / size(q))(q), "t11": lambda q: val(given(q, HALF) / size(q))(q),
    "c12": lambda q: val(math.isqrt(int(given(q, "S") / (size(q) - 1))))(q), "t12": lambda q: val(math.isqrt(int(given(q, "S") / (size(q) - 1))))(q), "c13": times, "t13": times,
    "p1": gate_like, "p1b": gate_like, "p2": lambda q: (given(q, r"\sum x_i^2") - given(q, r"\sum x_i") ** 2 / F(re.search(r"of (\d) values", q["body"])[1])) / (int(re.search(r"of (\d) values", q["body"])[1]) - 1),
    "p3": every(SETS, {"$\\frac{S}{n-1}$ is larger than $\\frac Sn$": lambda d: d["s2"] > d["S"] / d["n"], "$\\sum_i\\sum_j(x_i-x_j)^2$ can be negative": lambda d: d["pairs"] < 0, "$\\sum_i(x_i-\\bar x)=0$": lambda d: sum(d["dev"]) == 0,
                       "$\\sum_i\\sum_j(x_i-x_j)=0$": lambda d: sum(a - b for a in d["dev"] for b in d["dev"]) == 0}),
    "p3b": every(FLAT, {"All values are equal": lambda d: set(d["dev"]) == {0}, "The mean is 0": lambda d: d["mean"] == 0, "$\\sum_i\\sum_j(x_i-x_j)^2=0$": lambda d: d["pairs"] == 0, "At least one value is 0": lambda d: d["mean"] == 0}),
    "p4": in_s2("pairs"), "p4b": in_s2("half"),
}
AP["p2b"] = AP["p2"]


# ------------------------------------------------------------------ error and price
VEC = r"\[(-?[\d.]+),\\,\s*(-?[\d.]+)\]"
vec = lambda s, name="": [F(v.rstrip(".")) for v in re.search(re.escape(name) + VEC, s).groups()]      # noqa: E731
dot = lambda a, b: sum(x * y for x, y in zip(a, b))      # noqa: E731
lam = lambda q: F(re.search(r"(?:\\lambda=|weight )(\d+(?:\.\d+)?)", q["body"])[1])      # noqa: E731


def listed(q, what):
    """'the predictions are 3, 5, 8' """
    return [int(v) for v in re.search(what + r" are ((?:-?\d+(?:, )?)+)", q["body"])[1].split(", ")]


def plain(q):
    p, t = (int(v.replace("−", "-")) for v in re.search(r"prediction is (−?\d+) and the true value is (−?\d+)", q["body"]).groups())
    return val(abs(p - t))(q)


def ratio(q):
    a, b = (F(v.replace("−", "-")) for v in re.search(r"error (−?\d+), another one has the error (−?\d+)", q["body"]).groups())
    return val((a / b) ** 2 if "the squared error of" in q["body"] else abs(a / b))(q)


def loss(q):
    w, x = vec(q["body"], "w="), vec(q["body"], "x=")
    y = re.search(r"y_\{true\}=(\d+)\$", q["body"])
    y = F(y[1]) if y else {"x_1+x_2": x[0] + x[1], "2x_1-x_2": 2 * x[0] - x[1]}[re.search(r"y_\{true\}=(.*?)\$", q["body"])[1]]
    return abs(dot(w, x) - y) + lam(q) * dot(w, w)


def best(xy, xx, l):
    """the smallest value of the loss is where its derivative is 0; compare with the ridge formula"""
    w = sp.Symbol("w")
    r, = sp.solve(sp.diff(-2 * w * xy + w * w * xx + l * w * w, w), w)
    assert r == sp.Rational(xy) / (xx + l)
    return F(str(r))


def sums(q):
    return int(given(q, r"\sum x_iy_i")), int(given(q, r"\sum x_i^2"))


def points(q):
    pts = [(int(a), int(b)) for a, b in re.findall(r"\((\d+),(\d+)\)", q["body"])]
    return best(sum(a * b for a, b in pts), sum(a * a for a, _ in pts), int(lam(q)))


def curve(q):
    y, x = map(int, re.search(r"\((\d+)-(\d+)w\)\^2", q["body"]).groups())
    b = lambda l: best(x * y, x * x, l)      # noqa: E731

    def true(o):
        m = re.fullmatch(r"For \$\\lambda=(\d+)\$ the best weight is ([\d.]+)", o)
        if m:
            return b(int(m[1])) == F(m[2])
        many = [b(l) for l in range(0, 400)]
        return {"The best weight is positive for every $\\lambda\\ge0$": min(many) > 0, "The best weight is at most 2 for every $\\lambda\\ge0$": max(many) <= 2}[o]
    return [l for l, o in q["opts"] if true(o)]


def smaller(q):
    a, b = ((F(m[1]), F(m[2]), F(m[3])) for m in re.finditer(VEC + r"\^T\$ has the error (\d)", q["body"]))
    la, lb = (e + lam(q) * (u * u + v * v) for u, v, e in (a, b))
    pick = vec("[%s,\\,%s]" % ((a if la < lb else b)[:2]))
    return [l for l, o in q["opts"] if "[" in o and vec(o) == pick and la != lb]


def gradient(q):
    g = [2 * lam(q) * v for v in vec(q["body"], "w=")]
    return [l for l, o in q["opts"] if vec(o) == g]


def cheapest(q):
    x, y = vec(q["body"], "x="), F(re.search(r"y_\{true\}=(\d+)", q["body"])[1])
    ws = {l: vec(o) for l, o in q["opts"]}
    assert all(dot(w, x) == y for w in ws.values())
    m = min(dot(w, w) for w in ws.values())
    return [l for l, w in ws.items() if dot(w, w) == m]


def halve(q):
    xy, xx = sums(q)
    want = best(xy, xx, 0) / 2 if "halves" in q["body"] else 1
    return [l for l, o in q["opts"] if best(xy, xx, sp.Rational(num(o).numerator, num(o).denominator)) == want]


limit0 = [best(20, 5, 10 ** k) for k in range(8)]
PS = {
    "c1": lambda q: val(dot(vec(q["body"], "w="), vec(q["body"], "x=")))(q), "t1": lambda q: val(dot(vec(q["body"], "w="), vec(q["body"], "x=")))(q), "c2": plain, "t2": plain,
    "c3": lambda q: val(F(sum(abs(a - b) for a, b in zip(listed(q, "predictions"), listed(q, "true values"))), len(listed(q, "predictions"))))(q), "c4": ratio, "t4": ratio,
    "c5": lambda q: val(dot(vec(q["body"], "w="), vec(q["body"], "w=")))(q), "c6": lambda q: val(lam(q) * dot(vec(q["body"], "w="), vec(q["body"], "w=")))(q), "c7": lambda q: val(loss(q))(q), "t7": lambda q: val(loss(q))(q),
    "c8": text({"It is 2.5.": F("0.1") * dot((3, -4), (3, -4)) == F("2.5"), "$w=[-3,\\,4]^T$ has the same penalty.": dot((3, -4), (3, -4)) == dot((-3, 4), (-3, 4)), "It depends on the input $x$.": False,
                "Doubling $w$ makes it 4 times as large.": dot((6, -8), (6, -8)) == 4 * dot((3, -4), (3, -4))}),
    "t8": text({"The penalty is 0.": F(1, 2) * dot((0, 0), (0, 0)) == 0, "The loss is always 0.": all(abs(0 - y) == 0 for y in range(4)), "Every prediction is 0.": all(dot((0, 0), x) == 0 for x in product(range(-3, 4), repeat=2)),
                "A larger $\\lambda$ gives a larger loss here.": 5 * dot((0, 0), (0, 0)) > 1 * dot((0, 0), (0, 0))}),
    "c9": lambda q: val(best(*sums(q), int(lam(q))))(q), "t9": lambda q: val(best(*sums(q), int(lam(q))))(q),
    "c10": text({"It grows without bound.": False, "It goes to 0.": limit0 == sorted(limit0, reverse=True) and limit0[-1] < F(1, 10 ** 5), "It does not change.": len(set(limit0)) == 1, "It goes to 1.": abs(limit0[-1] - 1) < F(1, 100)}),
    "t10": text({"0": best(20, 5, 0) == 0, "There is none.": False, "The ordinary least-squares weight": best(20, 5, 0) == F(20, 5), "1": best(20, 5, 0) == 1}),
    "c11": halve, "t11": halve, "c12": smaller, "t12": smaller, "c13": gradient, "t13": gradient, "p1": loss, "p1b": loss, "p2": points, "p2b": points, "p3": curve, "p3b": curve, "p4": cheapest, "p4b": cheapest,
}
for _k in ("t3", "t5", "t6"):
    PS[_k] = PS["c" + _k[1]]


# ------------------------------------------------------------------ sentences, tested in every world
class Logic:
    r"""reads \lnot, \land, \lor, \Rightarrow, brackets and one-letter symbols; the implication binds least"""
    def __init__(self, s):
        self.t, self.i = re.findall(r"\\[A-Za-z]+|[A-Z()]", s.replace("$", "")), 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def next(self):
        self.i += 1
        return self.t[self.i - 1]

    def imp(self):
        a = self.junction()
        if self.peek() == r"\Rightarrow":
            self.next()
            b = self.imp()
            return lambda w: not a(w) or b(w)
        return a

    def junction(self):
        parts, op = [self.atom()], None
        while self.peek() in (r"\land", r"\lor"):
            o = self.next()
            assert op in (None, o), "mixed and/or without brackets"
            op = o
            parts.append(self.atom())
        return (lambda w: all(p(w) for p in parts)) if op == r"\land" else (lambda w: any(p(w) for p in parts))

    def atom(self):
        t = self.next()
        if t == r"\lnot":
            a = self.atom()
            return lambda w: not a(w)
        if t == "(":
            a = self.imp()
            assert self.next() == ")"
            return a
        assert re.fullmatch("[A-Z]", t), t
        return lambda w: w[t]


def sentence(s):
    p = Logic(s)
    f = p.imp()
    assert p.peek() is None, "rest not read in %r" % s
    return f


def worlds(names="PQR"):
    return [dict(zip(names, v)) for v in product((True, False), repeat=len(names))]


def true_in(f, names="PQR"):
    return {tuple(w.values()) for w in worlds(names) if f(w)}


BOX = lambda s: re.findall(r"\$([^$]*)\$", s)      # noqa: E731
entails = lambda f, g: true_in(f) <= true_in(g)      # noqa: E731
number = {"three": 3, "five": 5, "two": 2, "four": 4}


def nworlds(q):
    return val(2 ** number[re.search(r"for (?:the )?(\w+) symbols", q["body"])[1]])(q)


def false_world(sf):
    """the option that names a world with this property"""
    def rule(q):
        f, out = sf(q), []
        for l, o in q["opts"]:
            p, r = re.fullmatch(r"\$P\$ (true|false), \$Q\$ (true|false)", o).groups()
            if f(dict(P=p == "true", Q=r == "true", R=False)):
                out.append(l)
        return out
    return rule


def not_first(q):
    f = sentence(re.search(r"is \$(.*?)\$ false", q["body"])[1])
    return lambda w: not f(w)


def counter(q):
    x, y = re.search(r"that \$(.*?)\$ does not entail \$(.*?)\$", q["body"]).groups()
    x, y = sentence(x), sentence(y)
    return lambda w: x(w) and not y(w)


def ntrue(q):
    names = "PQR"[:number[re.search(r"are (\w+) symbols", q["body"])[1]]]
    return val(len(true_in(sentence(re.search(r"does \$(.*?)\$ have", q["body"])[1]), names)))(q)


def base_of(s):
    fs = [sentence(x) for x in BOX(s)]
    return lambda w: all(f(w) for f in fs)


def follows(pick):
    return lambda q: [l for l, o in q["opts"] if entails(pick(q), sentence(o))]


kb = follows(lambda q: base_of(re.search(r"(?:holds|follows from) (.*?)(?:\.| together)", q["body"])[1]))
one = follows(lambda q: sentence(re.search(r"does \$(.*?)\$ entail", q["body"])[1]))
P_AND_Q, P_OR_Q, JUST_P = (sentence(s) for s in (r"P\land Q", r"P\lor Q", "P"))
two = lambda f: true_in(f, "PQ")      # noqa: E731


def always(value):
    return lambda q: [l for l, o in q["opts"] if len(true_in(sentence(o))) == (8 if value else 0)]


def same_worlds(q):
    f = sentence(re.search(r"worlds as \$(.*?)\$", q["body"])[1])
    return [l for l, o in q["opts"] if true_in(sentence(o)) == true_in(f)]


# all sentences over two symbols are the 16 sets of worlds
ALL = [frozenset(w for k, w in enumerate(product((1, 0), repeat=2)) if n >> k & 1) for n in range(16)]
FULL = ALL[15]


def indirect(left):
    """K has true worlds; K and not G has 'left' true worlds: which statement holds for every such K and G?"""
    cases = [(k, g) for k in ALL if k for g in ALL if len(k - g) == left]
    ev = {"$K$ entails $\\lnot G$.": lambda k, g: k <= FULL - g, "$K$ is a contradiction.": lambda k, g: not k, "$K$ entails $G$.": lambda k, g: k <= g, "$G$ is valid.": lambda k, g: g == FULL,
          "$K$ does not entail $G$.": lambda k, g: not k <= g, "$G$ is a contradiction.": lambda k, g: not g}
    return lambda q: [l for l, o in q["opts"] if all(ev[o](k, g) for k, g in cases)]


def which(test):
    got = [s for s in ALL if test(s)]
    return text({"None": not got, "Every sentence": len(got) == 16, "Only valid sentences": got == [FULL], "Only contradictions": got == [ALL[0]]})


def rain(q):
    f = base_of("$P\\Rightarrow Q$" + ("$\\lnot Q$" if "is not wet" in q["body"] else "$Q$"))
    r, n = entails(f, JUST_P), entails(f, sentence(r"\lnot P"))
    return text({"Nothing": not r and not n, "It rains.": r, "It does not rain.": n, "It rained before.": False})(q)


MF = {
    "c1": nworlds, "t1": nworlds, "c2": false_world(not_first), "t2": false_world(not_first), "c3": ntrue, "t3": ntrue, "c4": ntrue, "t4": ntrue, "c5": one, "t5": one,
    "c6": false_world(counter), "t6": false_world(counter), "c7": kb, "t7": kb,
    "c8": text({"Every true world of $X$ is a true world of $Y$.": two(P_AND_Q) <= two(JUST_P), "$Y$ entails $X$.": two(JUST_P) <= two(P_AND_Q), "$Y$ has more true worlds than $X$.": len(two(JUST_P)) > len(two(P_AND_Q)),
                'There is a counterexample to "$X$ entails $Y$".': bool(two(P_AND_Q) - two(JUST_P))}),
    "t8": text({"$X$ entails $Y$.": two(P_OR_Q) <= two(P_AND_Q), "$Y$ entails $X$.": two(P_AND_Q) <= two(P_OR_Q), 'The world 10 is a counterexample to "$X$ entails $Y$".': (True, False) in two(P_OR_Q) - two(P_AND_Q),
                "$X$ has fewer true worlds than $Y$.": len(two(P_OR_Q)) < len(two(P_AND_Q))}),
    "c9": always(True), "t9": always(False), "c10": same_worlds, "t10": same_worlds, "c11": indirect(0), "t11": indirect(1), "c12": which(lambda s: ALL[0] <= s), "t12": which(lambda s: s <= FULL), "c13": rain, "t13": rain,
    "p1": kb, "p1b": kb, "p2": lambda q: len(true_in(base_of(re.search(r"both (.*?) are true", q["body"])[1]))),
    "p2b": len(true_in(lambda w: sentence(r"P\lor Q\lor R")(w) and not P_AND_Q(w))), "p3": kb, "p3b": kb,
    # X is a fixed set of 5 of 16 worlds; Y is every set that contains it, so only the number of further worlds counts
    "p4": max(5 + more for more in range(0, 12) if 5 + more < 16), "p4b": min(5 + more for more in range(0, 12) if more > 0),
}


# ------------------------------------------------------------------ powers: the printed formulas are read and given to SymPy
X, AA, BB = sp.symbols("x a b", real=True)


class Tex:
    r"""a small reader for the formulas of this reading: + - * powers, \frac, \ln, \sin, \cos, e, x, a"""
    FN = {r"\ln": sp.log, r"\sin": sp.sin, r"\cos": sp.cos}

    def __init__(self, s):
        for junk in (r"\displaystyle", r"\left", r"\right", r"\,", "$"):
            s = s.replace(junk, "")
        self.t = re.findall(r"\\[a-z]+|\d|[a-z]|\S", s.replace("−", "-").replace(r"\tfrac", r"\frac").replace(r"\cdot", "*"))
        self.i = 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def next(self):
        self.i += 1
        return self.t[self.i - 1]

    def expr(self):
        sign = -1 if self.peek() == "-" else 1
        if self.peek() in ("-", "+"):
            self.next()
        out = sign * self.term()
        while self.peek() in ("+", "-"):
            out = out + self.term() if self.next() == "+" else out - self.term()
        return out

    def term(self):
        out = self.power()
        while self.peek() not in (None, "+", "-", ")", "}"):
            if self.peek() == "*":
                self.next()
            if self.peek() == "/":
                self.next()
                out = out / self.power()
            else:
                out = out * self.power()
        return out

    def group(self, close):
        out = self.expr()
        assert self.next() == close
        return out

    def arg(self):
        t = self.next()
        return self.group("}") if t == "{" else sp.Integer(t) if t.isdigit() else {"x": X, "a": AA, "b": BB}[t]

    def number(self):
        d = self.next()
        while self.peek() and self.peek().isdigit():
            d += self.next()
        return sp.Integer(d)

    def power(self):
        t = self.peek()
        if t.isdigit():
            base = self.number()
        else:
            self.next()
            if t in "({":
                base = self.group({"(": ")", "{": "}"}[t])
            elif t == r"\frac":
                top = self.arg()
                base = top / self.arg()
            elif t in self.FN:
                k = 1
                if self.peek() == "^":
                    self.next()
                    k = self.arg()
                if self.peek() == "(":
                    self.next()
                    inside = self.group(")")
                    if self.peek() == "^":      # \ln(1+x)^2 is the logarithm of the square
                        self.next()
                        inside = inside ** self.arg()
                elif self.peek() == r"\frac":
                    inside = self.power()
                else:                         # \sin5x: digits and letters up to the next sign
                    inside = sp.Integer(1)
                    assert re.fullmatch(r"\d|x|a|b", self.peek() or ""), "nothing after %s" % t
                    while self.peek() and re.fullmatch(r"\d|x|a|b", self.peek()):
                        inside = inside * (self.number() if self.peek().isdigit() else {"x": X, "a": AA, "b": BB}[self.next()])
                        if self.peek() == "^":
                            self.next()
                            inside = inside ** self.arg()
                return self.FN[t](inside) ** k
            else:
                base = {"x": X, "a": AA, "b": BB}[t]
        if self.peek() == "^":
            self.next()
            base = base ** self.arg()
        return base


def tex(s):
    p = Tex(s)
    out = p.expr()
    assert p.peek() is None, "rest of the formula not read: %r in %r" % (p.t[p.i:], s)
    return out


def sides(q, letter="x"):
    """the first printed equation of the question"""
    m = next(m for m in BOX(q["body"]) if "=" in m)
    a, b = m.split("=")
    return tex(a), tex(b)


def equal_value(q):
    want = tex(BOX(q["body"])[0])
    return [l for l, o in q["opts"] if tex(o) == want]


def solves(q):
    a, b = sides(q)
    return [l for l, o in q["opts"] if abs(float(sp.N((a - b).subs(X, tex(o.replace("−", "-"))), 30))) < 1e-12]


def roots(q):
    """all real solutions: the logarithms of both sides are polynomials in x times logarithms"""
    a, b = sides(q)
    d = sp.simplify(sp.expand_log(sp.log(a) - sp.log(b), force=True)) if a.has(sp.Pow) and any(p.exp.has(X) for p in a.atoms(sp.Pow)) else a - b
    out = sp.solve(d, X)
    assert all(abs(float(sp.N((a - b).subs(X, r), 30))) < 1e-9 for r in out)
    return [r for r in out if r.is_real]


def about_roots(q):
    r = roots(q)

    def true(o):
        m = re.fullmatch(r"\$x=(-?\d+)\$ is a solution\.", o)
        if m:
            return sp.Integer(m[1]) in r
        m = re.fullmatch(r"The (?:two )?solutions add to (\d+)\.", o)
        return sum(r) == int(m[1]) and len(r) == 2 if m else {"There is exactly one solution.": len(r) == 1}[o]
    return [l for l, o in q["opts"] if true(o)]


def asked(q):
    """the second formula of the question, worked out for every solution of the first one: always the same number"""
    f = tex([m for m in BOX(q["body"]) if "^" in m][-1])
    v = {F(str(sp.nsimplify(sp.N(f.subs(X, r), 30), rational=True, tolerance=1e-15))) for r in roots(q)}
    got, = v
    return got


pick = lambda q: val(asked(q))(q)      # noqa: E731


def compare(q):
    a, b = (tex(s) for s in BOX(q["body"])[:2])
    out = []
    for l, o in q["opts"]:
        m = BOX(o)
        t = {"are equal": a == b, "is larger": bool(m) and tex(m[0]) == max(a, b) and a != b, "exactly half": len(m) == 2 and 2 * tex(m[0]) == tex(m[1]), "exactly double": len(m) == 2 and tex(m[0]) == 2 * tex(m[1])}
        if [v for k, v in t.items() if k in o] == [True]:
            out.append(l)
    return out


def power_facts(name):
    def rule(q):
        s = {"a": AA, "b": BB}[name]
        base, v = re.search(r"\$(\d)\^%s=(\d)\$" % name, q["body"]).groups()
        x = sp.log(int(v)) / sp.log(int(base))
        return [l for l, o in q["opts"] if abs(float(sp.N((tex(o.split("=")[0]) - tex(o.split("=")[1])).subs(s, x), 30))) < 1e-12]
    return rule


extreme = lambda f: lambda q: [l for l, o in q["opts"] if tex(o) == f(tex(p) for _, p in q["opts"])]      # noqa: E731
nroots = lambda q: val(len(roots(q)))(q)      # noqa: E731
root1 = lambda q: F(str(roots(q)[0])) if len(roots(q)) == 1 else None      # noqa: E731
SB = {k: equal_value for k in "c1 t1 c2 t2 c3 t3 c4 t4".split()}
SB.update({k: solves for k in "c5 t5 c6 t6 c7 t7".split()})
SB.update({k: pick for k in "c9 t9 c10 t10 c11 t11".split()})
SB.update({"c8": about_roots, "t8": about_roots, "c12": compare, "t12": compare, "c13": nroots, "t13": nroots, "p1": asked, "p1b": asked, "p2": root1, "p2b": root1,
           "p3": power_facts("a"), "p3b": power_facts("b"), "p4": extreme(max), "p4b": extreme(min)})


def questions_text(name):
    return (DAY / f"{name}.md").read_text().split("## Reading")[0]


def exam_keys():
    """the four questions of the papers, worked out from the printed text"""
    t = questions_text("all-pairs")
    k, v = map(int, re.search(r"\\frac\{1\}\{(\d+)\}\\sum.*?\)\^2=(\d+)", t).groups())
    q62 = F(k * v, 2 * int(re.search(r"n=(\d+)", t)[1])) / int(re.search(r"\\frac\{1\}\{(\d+)\}\\sum_\{i=1\}\^\{n\}\(x_i-\\bar x\)", t)[1])
    t = questions_text("price-of-size")
    w, x = vec(t, "w="), vec(t, "x=")
    q55 = abs(dot(w, x) - sum(x)) + F(re.search(r"weight of ([\d.]+)", t)[1]) * dot(w, w)
    # X entails Y: every pair of sentences over two symbols with this property, in the worlds as they are
    ent = [(a, b) for a in ALL for b in ALL if a <= b]
    q24 = [all(w not in a or w in b for a, b in ent for w in FULL), all(not (w in a and w not in b) for a, b in ent for w in FULL), all(w in b for a, b in ent for w in a), all(b <= a for a, b in ent)]
    t = questions_text("same-base")
    eq, ask = re.search(r"\$(3\^.*?)\$", t)[1], re.search(r"\$\\displaystyle(.*?)\$", t)[1]
    v = asked(dict(body="$%s$ $%s$" % (eq.replace(r"\times", r"\cdot"), ask)))
    q9 = [l for l, o in re.findall(r"- \(([A-D])\) \$(.*?)\$", t) if F(str(tex(o))) == v]
    return [str(q62), "%.2f" % float(q55), "".join(l for l, y in zip("ABCD", q24) if y), "".join(q9)]


RULES = dict(zip(FILES, (AP, PS, MF, SB)))


def check(verbose=False):
    bad, n = [], 0
    for name in FILES:
        qs, rules = questions(name), RULES[name]
        for q in sorted(set(qs) | set(rules)):
            if q not in qs or q not in rules:
                bad.append("%s %s: %s" % (name, q, "no such question in the file" if q not in qs else "no rule"))
                continue
            n += 1
            rec, rule = qs[q], rules[q]
            try:
                if rec["kind"] == "NAT":
                    want = [F(x) for x in re.findall(r"-?\d+(?:\.\d+)?", rec["key"].split("(")[0])]
                    got = rule(rec) if callable(rule) else rule
                    got = [F(str(x)) for x in (got if isinstance(got, tuple) else (got,))]
                    if len(want) != len(got) or any(abs(a - b) > F(1, 100000) for a, b in zip(want, got)):
                        bad.append("%s %s: printed %s, worked out %s" % (name, q, rec["key"], [float(g) for g in got]))
                    end = re.findall(r"\\mathbf\{(-?[\d.]+)\}", rec["sol"])
                    if not end or F(end[-1]) != want[-1]:
                        bad.append("%s %s: the solution ends with %s, the key is %s" % (name, q, end[-1:], rec["key"]))
                    continue
                if [l.lower() for l, _ in rec["opts"]] != list("abcd"):
                    raise ValueError("options are %s" % [l for l, _ in rec["opts"]])
                got = rule(rec)
                m = re.match(r"\*\*(\([a-d]\)(?:, \([a-d]\))*)\*\*", rec["key"]) if q[0] in "ct" else re.match(r"([A-D](?:, [A-D])*)$", rec["key"])
                want = re.findall(r"[A-Da-d]", m[1]) if m else None
                if want != got:
                    bad.append("%s %s: printed %s, worked out %s" % (name, q, want, got))
                if q[0] == "p":        # the bold answer at the end of the solution must agree as well
                    ends = re.findall(r"Answer \*\*(\([A-D]\)(?:, \([A-D]\))*)\*\*", rec["sol"])
                    if len(ends) != 1 or re.findall(r"[A-D]", ends[0]) != got:
                        bad.append("%s %s: the solution ends with %s, worked out %s" % (name, q, ends, got))
            except Exception as err:      # an unreadable option is a failure, not a pass
                bad.append("%s %s: %s: %s" % (name, q, type(err).__name__, err))
    if verbose:
        print("%d answer keys worked out by code, %d problems" % (n, len(bad)))
        print("GATE keys:", exam_keys())
    return bad


if __name__ == "__main__":
    problems = check(True)
    print("\n".join(problems))
    raise SystemExit(1 if problems else 0)
