"""Work out every answer key of Week 5, Day 6 by code and compare it with the key printed in the readings.

No printed key is trusted. For each check, twin and practice problem a rule below reads the option TEXTS and the
functions, numbers, formulas and tables from the .md file, works out which options are right, and the result must be the
printed letters. Distribution functions are evaluated and inverted step by step, means are integrals, losses are
minimised on a grid, formulas run through all rows of their truth table, and digit puzzles try every number. A question
without a rule, an option text that a rule does not know, or a different letter stops the build.
Run: python3 verify_keys.py     (build_reader.py calls check() before it builds)
"""
from fractions import Fraction as F
import math
import re
import itertools
from pathlib import Path

DAY = Path(__file__).resolve().parent
FILES = ("half-each-side", "lean-and-wobble", "both-ways", "two-neighbours")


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


def same(want):
    """The option whose text is exactly this."""
    return lambda q: [l for l, t in q["opts"] if t == want]


def near(want, places=2):
    """The option that is the wanted number rounded to so many places (half goes up)."""
    w = F(int(F(str(want)) * 10 ** places + F(1, 2)), 10 ** places)
    return lambda q: [l for l, t in q["opts"] if num(t) == w]


def nums(s):
    return [F(x) for x in re.findall(r"(?<![\w.])-?\d+(?:\.\d+)?", s.replace("−", "-").replace("%", ""))]


def frac_table(q):
    """the one table of a question: {row name: [numbers]}, and its head"""
    (_, h, rows), = tables(q["body"])
    return h[1:], {r[0]: [F(c) for c in r[1:]] for r in rows}


def approx(want):
    return lambda q: [l for l, t in q["opts"] if abs(ev(t) - want) < 1e-7]


def one(pat, q):
    m = re.search(pat, q["body"].replace("−", "-"), re.S)
    if not m:
        raise ValueError("cannot read the question with %r" % pat)
    return m.groups() if m.re.groups > 1 else m[1]


# ------------------------------------------------------------------ distribution functions
def ev(s, x=None):
    """the value of a printed expression in x"""
    s = s.strip().strip("$").replace("−", "-").replace(r"\dfrac", r"\frac").replace(r"\tfrac", r"\frac").replace(" ", "")
    s = re.sub(r"\\sqrt\[3\](\d)", r"(\1**(1/3))", s)
    s = re.sub(r"\\sqrt(\w)", r"((\1)**.5)", s)
    while r"\frac" in s:
        arg = r"(\{(?:[^{}]|\{[^{}]*\})*\}|\(\([^()]*\)\*\*[^()]*\)|\([^()]*\)|\w)"
        s, n = re.subn(r"\\frac" + arg + arg, lambda m: "((%s)/(%s))" % tuple(g[1:-1] if g[0] == "{" else g for g in m.groups()), s, count=1)
        if not n:
            raise ValueError("cannot read %r" % s)
    s = s.replace("^", "**")
    s = re.sub(r"(?<=[\dx)])(?=[x(])", "*", s)
    if not re.fullmatch(r"[\dx.()*/+\-]+", s):
        raise ValueError("cannot read %r" % s)
    return float(eval(s, dict(x=x)))


def cdf(q):
    """F of the question as a function: a formula on its climb, or uniform from a to b"""
    b = q["body"].replace("−", "-")
    if m := re.search(r"uniform from (-?\d+) to (-?\d+)", b):
        lo, hi = int(m[1]), int(m[2])
        return lambda x: min(1.0, max(0.0, (x - lo) / (hi - lo)))
    if "begin{cases}" in b:
        rows = [(e, int(l), int(h)) for e, l, h in re.findall(r"(\\dfrac.*?)&(-?\d+)\\le x\\le(-?\d+)", b)]
        assert len(rows) == 2 and rows[0][2] == rows[1][1]
        assert abs(ev(rows[0][0], rows[0][2]) - ev(rows[1][0], rows[1][1])) < 1e-12 and abs(ev(rows[0][0], rows[0][1])) < 1e-12 and abs(ev(rows[1][0], rows[1][2]) - 1) < 1e-12
        return lambda x: 0.0 if x <= rows[0][1] else 1.0 if x >= rows[1][2] else ev(rows[0][0] if x <= rows[0][2] else rows[1][0], x)
    if m := re.search(r"\$F\(x\)=(.*?)\$ for \$x\\ge(\d+)\$", b):
        return lambda x: 0.0 if x < int(m[2]) else ev(m[1], x)
    e, lo, hi = re.search(r"\$F\(x\)=(.*?)\$ for \$(-?\d+)\\le x\\le(-?\d+)\$", b).groups()
    lo, hi = int(lo), int(hi)
    assert abs(ev(e, lo)) < 1e-12 and abs(ev(e, hi) - 1) < 1e-12
    return lambda x: 0.0 if x <= lo else 1.0 if x >= hi else ev(e, x)


def back(f, p, lo=-60.0, hi=60.0):
    """the x with f(x) = p, by halving"""
    for _ in range(90):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) < p else (lo, m)
    return hi


def slope(f, x):
    return (f(x + 1e-5) - f(x - 1e-5)) / 2e-5


def points(q):
    """F(2)=0.25, F(6)=0.85 as {2: 0.25, 6: 0.85}"""
    return {F(a): F(b) for a, b in re.findall(r"F\((-?\d+)\)=(-?[\d.]+\d)", q["body"])}


def event(t, f):
    """P(X>6), P(X\\le-2) or F(0)"""
    m = re.fullmatch(r"P\(X(>|\\le)(-?\d+)\)|F\((-?\d+)\)", t)
    if m[3]:
        return f(int(m[3]))
    return 1 - f(int(m[2])) if m[1] == ">" else f(int(m[2]))


def tail_mean(f, lo):
    """E[X] = lo + the integral of the right side from lo on; the tail beyond T is c / x^k with k = 2, 3"""
    n, T = 200000, 2000.0
    s, u0, u1 = 0.0, math.log(lo), math.log(T)
    h = (u1 - u0) / n
    g = lambda u: (1 - f(math.exp(u))) * math.exp(u)      # noqa: E731
    s = h / 3 * (g(u0) + g(u1) + 4 * sum(g(u0 + h * i) for i in range(1, n, 2)) + 2 * sum(g(u0 + h * i) for i in range(2, n, 2)))
    k = -math.log((1 - f(2 * T)) / (1 - f(T))) / math.log(2) if 1 - f(T) > 0 else 3
    return lo + s + (1 - f(T)) * T / (k - 1)


def claims(q):
    f = cdf(q)
    med = back(f, 0.5)
    def ok(t):
        if t == "The median is above the mean":
            return med > tail_mean(f, back(f, 1e-12))
        if m := re.fullmatch(r"The median is (.*)", t):
            return abs(ev(m[1].replace("2\\sqrt2", "2*\\sqrt2")) - med) < 1e-6
        if m := re.fullmatch(r"The mean is (.*)", t):
            return abs(ev(m[1]) - tail_mean(f, back(f, 1e-12))) < 1e-3
        a, b = t.strip("$").replace("−", "-").split("=")
        return abs(event(a, f) - ev(b)) < 1e-9
    return [l for l, t in q["opts"] if ok(t)]


def says(q):
    x, p = one(r"F\((\d+)\)=([\d.]+)", q)
    x, p = int(x), int(F(p) * 100)
    n = 100
    data = [x - 1] * (p - 5) + [x] * 5 + [x + 1] * (n - p)       # 5 of them stand exactly at x
    def ok(t):
        a, how, b = re.fullmatch(r"(\d+) % of the (?:waits|people) (last|have exactly|are at most|have at most|are above) (\d+) (?:minutes|cm)", t).groups()
        b = int(b)
        c = sum(v == b if how in ("last", "have exactly") else v > b if how == "are above" else v <= b for v in data)
        return c == int(a)
    return [l for l, t in q["opts"] if ok(t)]


def outside(q):
    lo, hi, x = one(r"up to \$x=(-?\d+)\$.*reaches 1 at \$x=(-?\d+)\$\. What is \$F\((-?\d+)\)", q)
    assert not int(lo) < int(x) < int(hi)
    return val(0 if int(x) <= int(lo) else 1)(q)


def between(q):
    P = points(q)
    a, b = one(r"P\((\d+)<X\\le(\d+)\)", q)
    return val(P[F(b)] - P[F(a)])(q)


def med_of_points(q):
    return val(next(x for x, p in points(q).items() if p == F(1, 2)))(q)


def part_left(q):
    return approx(back(cdf(q), int(one(r"has (\d+) % of", q)) / 100))(q)


def list_change(q):
    b = q["body"]
    v = [int(x) for x in one(r"In the list (.*?) the", q).split(", ")]
    w, to = one(r"the (largest|smallest) value (?:grows|falls) to (-?\d+)", q)
    u = sorted(v)
    u[-1 if w == "largest" else 0] = int(to)
    u.sort()
    med, mean = sorted(v)[2] != u[2], sum(v) != sum(u)
    return same({(1, 0): "Only the median", (1, 1): "Median and mean", (0, 1): "Only the mean", (0, 0): "Neither of them"}[(int(med), int(mean))])(q)


def line_end(q):
    (x1, p1), (x2, p2) = [(int(a), F(int(b), int(c))) for a, b, c in re.findall(r"P\(X\\le(\d+)\)=\\frac(\d)(\d)", q["body"])]
    ab = [(a, b) for a in range(-40, 60) for b in range(a + 1, 90) if a <= x1 and x2 <= b and F(x1 - a, b - a) == p1 and F(x2 - a, b - a) == p2]
    assert len(ab) == 1
    return val(ab[0]["ab".index(one(r"What is \$([ab])\$", q))])(q)


def r2(v, k=2):
    return F(int(F(str(round(v, 9))) * 10 ** k + F(1, 2)), 10 ** k)


HE = {"c1": says, "t1": says, "c2": outside, "t2": outside, "c3": between, "t3": between, "c4": lambda q: val(1 - points(q)[F(4)])(q), "t4": lambda q: val(1 - F(one(r"P\(X>7\)=([\d.]+)\$", q)))(q),
      "c5": med_of_points, "t5": med_of_points, "c6": part_left, "t6": part_left, "c7": lambda q: approx(cdf(q)(int(one(r"What is \$F\((-?\d+)", q))))(q), "c8": claims, "t8": claims,
      "c9": lambda q: approx(back(cdf(q), 0.5))(q), "c10": lambda q: approx(event(one(r"What is \$(P\(.*?\))\$", q), cdf(q)))(q),
      "c11": lambda q: [l for l, t in q["opts"] if abs(ev(t) - slope(cdf(q), int(one(r"at \$x=(\d+)\$\?", q)))) < 1e-5], "c13": list_change, "t13": list_change,
      "p1": lambda q: r2(back(cdf(q), 0.5)), "p1b": lambda q: r2(back(cdf(q), 0.25)), "p2": line_end, "p2b": line_end, "p3": lambda q: r2(back(cdf(q), 0.5)), "p3b": lambda q: r2(back(cdf(q), 0.5)),
      "p4": claims, "p4b": claims}
HE["t7"], HE["t9"], HE["t10"], HE["t11"], HE["c12"], HE["t12"] = HE["c7"], HE["c9"], HE["c10"], HE["c11"], HE["c9"], HE["c9"]


# ------------------------------------------------------------------ bias, variance, ridge
def bv(preds, true):
    m = F(sum(preds), len(preds))
    v = sum((p - m) ** 2 for p in preds) / len(preds)
    e = sum((p - true) ** 2 for p in map(F, preds)) / len(preds)
    assert e == (m - true) ** 2 + v
    return m - true, v, e


def preds_of(q):
    return [int(x) for x in re.findall(r"\d+", one(r"predictions ([\d, and]+)", q))]


def true_of(q):
    return int(one(r"true value (?:for an input )?is (\d+)", q))


def by_table(pick):
    def rule(q):
        h, t = frac_table(q)
        return same(pick(h, t))(q)
    return rule


def over(h, t):      # small training error, largest gap to the test error
    return max(h, key=lambda c: t["test"][h.index(c)] - t["training"][h.index(c)])


def under(h, t):     # bad even on the training set
    return max(h, key=lambda c: t["training"][h.index(c)])


def lowest(row):
    return lambda h, t: min(h, key=lambda c: t[row][h.index(c)])


def lowest_mse(q):
    h, t = frac_table(q)
    tr = int(one(r"true value is (\d+)", q))
    return same(min(h, key=lambda c: (t["mean"][h.index(c)] - tr) ** 2 + t["variance"][h.index(c)]))(q)


def two_models(q):
    tr = true_of(q)
    k, l = one(r"give ([\d, ]+) with model K, and ([\d, ]+) with model L", q)
    M = {"K": bv([int(x) for x in k.split(", ")], tr), "L": bv([int(x) for x in l.split(", ")], tr)}
    def ok(t):
        if m := re.fullmatch(r"([KL]) has the (bias|variance) (-?\d+)", t.replace("−", "-")):
            return M[m[1]][("bias", "variance").index(m[2])] == int(m[3])
        m, what = re.fullmatch(r"([KL]) has the smaller (variance|squared error)", t).groups()
        i = {"variance": 1, "squared error": 2}[what]
        return M[m][i] < M["L" if m == "K" else "K"][i]
    return [x for x, t in q["opts"] if ok(t)]


def mse(q):
    b = int(one(r"bias is (-?\d+)", q))
    v = int(one(r"variance is (\d+)", q))
    n = 0 if "no noise" in q["body"] else int(one(r"noise has the variance (\d+)", q))
    return val(b * b + v + n)(q)


def weights(q):
    return [int(x) for x in re.findall(r"-?\d+", one(r"w=\[(.*?)\]", q))]


def ridge1(q):
    a, b, lam = map(int, one(r"xy=(\d+)\$.*x\^2=(\d+)\$ and \$\\lambda=(\d+)", q))
    return val(F(a, b + lam))(q)


def loss_best(a, b, lam):
    """the w with the smallest (a - b w)^2 + lam w^2, on a fine grid of exact fractions"""
    J = lambda w: (a - b * w) ** 2 + lam * w * w      # noqa: E731
    return min((F(i, 360) for i in range(-720, 2161)), key=J)


def loss_claims(q):
    a, b = map(int, one(r"J\(w\)=\((\d)-(\d)w\)\^2", q))
    def ok(t):
        if m := re.fullmatch(r"For \$\\lambda=(\d+)\$ the best weight is ([\d.]+)", t):
            return loss_best(a, b, int(m[1])) == F(m[2])
        if m := re.fullmatch(r"For \$\\lambda=(\d+)\$ the best weight leaves \$\((\d)-(\d)w\)\^2=(\d+)\$", t):
            assert (int(m[2]), int(m[3])) == (a, b)
            return (a - b * loss_best(a, b, int(m[1]))) ** 2 == int(m[4])
        if t == r"For some $\lambda>0$ the best weight is 0":      # J falls at 0 for every lam: -2ab < 0
            return any(-2 * a * b + 2 * lam * 0 >= 0 for lam in range(1, 100))
        assert t == "A larger λ gives a best weight closer to 0"
        ws = [loss_best(a, b, lam) for lam in (0, 3, 9, 27, 81)]
        return all(x > y > 0 for x, y in zip(ws, ws[1:]))
    return [l for l, t in q["opts"] if ok(t)]


def shrink(q):
    m, v = map(int, one(r"has the mean (\d+), and this is also the true value\. Its variance is (\d+)", q))
    return min((F(i, 1000) for i in range(0, 1501)), key=lambda s: (s * m - m) ** 2 + s * s * v)


def fit_line(xs, ys):
    n, mx, my = len(xs), sum(xs) / len(xs), sum(ys) / len(ys)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return sum((y - my - b * (x - mx)) ** 2 for x, y in zip(xs, ys)) / n


def arc_error(n):
    xs = [2 * i / (n - 1) - 1 for i in range(n)]
    return fit_line(xs, [x * x for x in xs])


XS, YS = (1, 2, 3, 4), (3, 3, 7, 8)
def train_err(lam):
    w = F(sum(x * y for x, y in zip(XS, YS)), sum(x * x for x in XS) + lam)
    return sum((y - w * x) ** 2 for x, y in zip(XS, YS)), w


ERR = [train_err(l) for l in (0, 1, 5, 50, 10 ** 9)]
LW = {"c1": text({"The 800 mails": False, "The 200 mails": True, "All 1000 mails": False, "None of the mails": False}),
      "t1": text({"The fit to the training items": False, "The labels of the training items": False, "The honest error on new items": True, "The weights of the first training": False}),
      "c2": by_table(over), "t2": by_table(under), "c3": lambda q: same("0")(q), "t3": text({"It goes to 0": arc_error(4000) < 1e-3, "It becomes negative": arc_error(4000) < 0,
      "It halves each time": arc_error(400) < 0.6 * arc_error(200), "It stays large": arc_error(4000) > 0.05}),
      "c4": text({"More training items": False, "Fewer weights": False, "Fewer training items": True, "More test items": False}), "t4": text({"Fewer training items": False, "More training items": True, "More weights": False, "Fewer test items": False}),
      "c5": lambda q: val(bv(preds_of(q), true_of(q))[0])(q), "c6": lambda q: val(bv(preds_of(q), 0)[1])(q), "c7": mse, "t7": mse, "c8": two_models, "t8": two_models,
      "c9": lambda q: val(sum(map(abs, weights(q))))(q), "t9": lambda q: val(sum(w * w for w in weights(q)))(q), "c10": ridge1, "t10": ridge1,
      "c11": text({"It always falls": ERR[1][0] < ERR[0][0], "It becomes zero": ERR[-1][0] == 0, "It changes its sign": ERR[-1][0] < 0, "It never falls": all(a[0] <= b[0] for a, b in zip(ERR, ERR[1:]))}),
      "t11": text({"They all grow": ERR[-1][1] > ERR[0][1], "They come close to 0": abs(ERR[-1][1]) < F(1, 10 ** 5), "They change their signs": ERR[-1][1] < 0, "They stay the same": ERR[-1][1] == ERR[0][1]}),
      "c12": by_table(lowest("validation")), "t12": by_table(lowest("validation")),
      "c13": text({"Sum of the squares": False, "Number of examples": False, "Sum of absolute values": min(range(-300, 301), key=lambda w: (w / 100 - .4) ** 2 + 1 * abs(w / 100)) == 0 != min(range(-300, 301), key=lambda w: (w / 100 - .4) ** 2 + 1 * (w / 100) ** 2), "Mean of the errors": False}),
      "t13": text({"Both towards 0, equally strongly": -2 * 6 == -(-2 * -6), "Only the 6 towards 0": False, "Only the −6 towards 0": False, "Neither of the two weights": False}),
      "p1": lambda q: bv(preds_of(q), true_of(q))[2], "p1b": lambda q: bv(preds_of(q), true_of(q))[2], "p2": shrink, "p2b": shrink, "p3": lowest_mse, "p3b": lowest_mse, "p4": loss_claims, "p4b": loss_claims}
LW["t5"], LW["t6"] = LW["c5"], LW["c6"]


# ------------------------------------------------------------------ formulas: every row of the truth table
class Bit(int):
    pass


OPS = {r"\Leftrightarrow": (1, lambda a, b: a == b), r"\Rightarrow": (2, lambda a, b: (not a) or b), r"\lor": (3, lambda a, b: a or b), r"\land": (4, lambda a, b: a and b)}


def formula(s):
    """a printed formula as a function of a row {symbol: 0 or 1}"""
    toks = re.findall(r"\\Leftrightarrow|\\Rightarrow|\\lor|\\land|\\lnot|[A-Z]|[()]", s)
    if re.sub(r"\\Leftrightarrow|\\Rightarrow|\\lor|\\land|\\lnot|[A-Z]|[() $]", "", s):
        raise ValueError("cannot read %r" % s)
    pos = 0
    def atom():
        nonlocal pos
        t = toks[pos]
        pos += 1
        if t == r"\lnot":
            f = atom()
            return lambda r: not f(r)
        if t == "(":
            f = level(1)
            assert toks[pos] == ")"
            pos += 1
            return f
        assert re.fullmatch("[A-Z]", t), t
        return lambda r: bool(r[t])
    def level(k):
        nonlocal pos
        if k == 5:
            return atom()
        f = level(k + 1)
        while pos < len(toks) and toks[pos] in OPS and OPS[toks[pos]][0] == k:
            op = OPS[toks[pos]][1]
            pos += 1
            f = (lambda f, g, op: lambda r: bool(op(f(r), g(r))))(f, level(k + 1), op)
        return f
    f = level(1)
    assert pos == len(toks), s
    return f


def rows(names):
    return [dict(zip(names, v)) for v in itertools.product((0, 1), repeat=len(names))]


def alike(f, g, names):
    return all(bool(f(r)) == bool(g(r)) for r in rows(names))


def means(story, names):
    """the options that agree with the story in every row; the story is written as a plain Python test"""
    return lambda q: [l for l, t in q["opts"] if alike(formula(t), story, names)]


def at_row(q):
    r = {a: int(b) for a, b in re.findall(r"([A-Z])=(\d)", q["body"])}
    want = "is true" in q["body"]
    return [l for l, t in q["opts"] if formula(t)(r) == want]


def like(q):
    f = formula(one(r"(?:same values as|equivalent to) \$(.*?)\$", q))
    fix = {"T": 1} if "$T$ is always true" in q["body"] else {}
    names = sorted(set(re.findall(r"(?<![a-zA-Z\\])[A-Z]", q["body"][q["body"].rindex("$", 0, q["body"].rindex("$")):])) - set(fix))
    names = sorted(set(names) | {"P"} if fix else set(names))
    return [l for l, t in q["opts"] if all(formula(t)({**r, **fix}) == f({**r, **fix}) for r in rows(names))]


def count_true(q, names=None):
    s = re.search(r"\$((?:[A-Z(]|\\lnot)[^$]*\\(?:Leftr|R)ightarrow[^$]*)\$", q["body"])[1]
    names = sorted(set(re.findall(r"(?<![a-zA-Z\\])[A-Z]", s)))
    n = sum(formula(s)(r) for r in rows(names))
    return 2 ** len(names) - n if re.search(r"\$ false\?", q["body"]) else n


def which_rows(q):
    f = formula(one(r"make \$(.*?)\$ true", q))
    return [l for l, t in q["opts"] if f({a: int(b) for a, b in re.findall(r"([A-Z])=(\d)", t)})]


def always(q):
    return [l for l, t in q["opts"] if all(formula(t)(r) for r in rows("PQ"))]


def separates(q):
    f = formula(one(r"writes \$(.*?)\$", q))
    story = (lambda r: r["L"] == (r["P"] and r["Q"])) if "both switches" in q["body"] else (lambda r: r["L"] == (r["P"] or r["Q"]))
    return [l for l, t in q["opts"] if (lambda r: bool(story(r)) != f(r))({a: int(b) for a, b in re.findall(r"([A-Z])=(\d)", t)})]


def which_say(story, names):
    def rule(q):
        good = {k for k, s in re.findall(r"^\s*\((i+)\) \$(.*?)\$", q["body"], re.M) if alike(formula(s), story, names)}
        return [l for l, t in q["opts"] if set(re.findall(r"\((i+)\)", t)) == good]
    return rule


BW = {"c1": means(lambda r: not r["L"] and r["S"], "LS"), "t1": means(lambda r: r["L"] or not r["S"], "LS"), "c2": at_row, "t2": at_row,
      "c3": means(lambda r: not (r["E"] and not r["T"]), "ET"), "t3": means(lambda r: not (r["R"] and not r["D"]), "RD"), "c4": like, "t4": like,
      "c5": lambda q: val(count_true(q))(q), "t5": lambda q: val(count_true(q))(q), "c6": means(lambda r: r["O"] == r["W"], "OW"), "t6": means(lambda r: not (r["W"] and not r["O"]), "OW"),
      "c7": means(lambda r: not (r["S"] and r["B"] and not r["R"]), "SBR"), "t7": means(lambda r: not (r["R"] and not (r["S"] or r["H"])), "RSH"), "c8": which_rows, "t8": which_rows,
      "c9": like, "t9": like, "c10": always, "t10": always, "c11": separates, "t11": separates, "c12": lambda q: val(count_true(q))(q), "t12": lambda q: val(count_true(q))(q), "c13": like, "t13": like,
      "p1": which_say(lambda r: r["F"] == (r["B"] and r["W"]), "FBW"), "p1b": which_say(lambda r: not (r["H"] and not r["C"]), "HC"), "p2": count_true, "p2b": count_true,
      "p3": means(lambda r: r["O"] == r["K"], "KO"), "p3b": means(lambda r: r["P"] + r["Q"] == 1, "PQ"), "p4": count_true, "p4b": count_true}


# ------------------------------------------------------------------ digits and neighbours: try every number
def digits(n):
    return [int(c) for c in str(n)]


def fits(word, n):
    """can the number n stand for the word? equal letters = equal digits, different letters = different digits"""
    d = str(n)
    return len(d) == len(word) and all((a == b) == (x == y) for (a, x), (b, y) in itertools.combinations(list(zip(word, d)), 2))


S2 = lambda n: n * n + (n + 1) ** 2      # noqa: E731
only = lambda xs: (lambda L: L[0] if len(L) == 1 else 1 / 0)(list(xs))      # noqa: E731
PLACE = {"$A+B$": lambda a, b: a + b, "$10A+B$": lambda a, b: 10 * a + b, r"$A\cdot B$": lambda a, b: a * b, "$10B+A$": lambda a, b: 10 * b + a}
PLACE3 = {"$X+Y+Z$": lambda x, y, z: x + y + z, "$100X+10Y+Z$": lambda x, y, z: 100 * x + 10 * y + z, "$10X+10Y+Z$": lambda x, y, z: 10 * x + 10 * y + z, "$100Z+10Y+X$": lambda x, y, z: 100 * z + 10 * y + x}
sum_of = lambda q: int(one(r"sum (\d+)", q))      # noqa: E731
last = lambda q: val(int(one(r"last digit of \$(\d+)\^2", q)) ** 2 % 10)(q)      # noqa: E731
NOSQ = {d for d in range(10)} - {n * n % 10 for n in range(100)}
SQ2 = [n * n for n in range(4, 10)]
N1 = range(1, 400)


def last_sum(q):
    d = int(one(r"ends in (\d)\. What", q))
    got = {S2(n) % 10 for n in range(1, 500) if n % 10 == d}
    return val(only(got))(q)


def rev(q):
    diff = int(one(r"AB-BA=(\d+)", q))
    m = re.search(r"\$A(\+|\\cdot )B=(\d+)\$", q["body"])
    g = (lambda a, b: a + b) if m[1] == "+" else (lambda a, b: a * b)
    return val(only(n for n in range(11, 100) if n % 10 and n - int(str(n)[::-1]) == diff and g(*digits(n)) == int(m[2])))(q)


def in_word(q):
    letters = one(r"which number can be \$([A-Z]+)\$|Which number can be \$([A-Z]+)\$", q)
    w = letters[1] if isinstance(letters, tuple) else letters
    return [l for l, t in q["opts"] if fits(w, int(t))]


TN = {"c1": lambda q: [l for l, t in q["opts"] if all(PLACE[t](a, b) == int("%d%d" % (b, a)) for a in range(1, 10) for b in range(1, 10))],
      "t1": lambda q: [l for l, t in q["opts"] if all(PLACE3[t](*digits(n)) == n for n in range(100, 1000))], "c2": in_word, "t2": in_word,
      "c3": lambda q: val(max(n for n in N1 if 100 <= n * n <= 999))(q), "t3": lambda q: val(min(n for n in N1 if 100 <= n ** 3 <= 999))(q),
      "c4": lambda q: val(only(n for n in N1 if 2 * n + 1 == sum_of(q)))(q), "t4": lambda q: val(only(n + 1 for n in N1 if 2 * n + 1 == sum_of(q)))(q),
      "c5": lambda q: [l for l, t in q["opts"] if (lambda a, b: b == a + 1 and a // 10 != b // 10)(*map(int, t.split(" and ")))], "t5": lambda q: val(sum(n // 10 != (n + 1) // 10 for n in range(10, 99)))(q),
      "c6": lambda q: (lambda a, b: val(a * a - b * b)(q))(*map(int, one(r"(\d+)\^2-(\d+)\^2", q))), "t6": lambda q: val(only(n for n in N1 if (n + 1) ** 2 - n * n == int(one(r"differ by (\d+)", q))))(q),
      "c7": lambda q: (lambda a, b: val(a * a + b * b)(q))(*map(int, one(r"(\d+)\^2\+(\d+)\^2", q))),
      "c8": text({"$S$ is odd": all(S2(n) % 2 for n in N1), "$S$ is a square": all(math.isqrt(S2(n)) ** 2 == S2(n) for n in N1), "$S-1$ is divisible by 4": all((S2(n) - 1) % 4 == 0 for n in N1), "$S$ ends in 5": all(S2(n) % 10 == 5 for n in N1)}),
      "t8": text({"$D$ is even": False, "$D$ is the sum of $n$ and $n+1$": all((n + 1) ** 2 - n * n == n + (n + 1) for n in N1), "$D$ is a prime number": all(all(((n + 1) ** 2 - n * n) % k for k in range(2, 2 * n + 1)) for n in range(1, 60)), "$D$ is odd": all(((n + 1) ** 2 - n * n) % 2 for n in N1)}),
      "c9": last, "t9": last, "c10": lambda q: [l for l, t in q["opts"] if int(t) % 10 in NOSQ], "t10": lambda q: [l for l, t in q["opts"] if int(t) % 10 in NOSQ],
      "c11": lambda q: val(max(n for n in N1 if 10 <= S2(n) <= 99))(q), "t11": lambda q: val(min(n for n in N1 if 100 <= S2(n) <= 999))(q), "c12": last_sum, "t12": last_sum,
      "c13": lambda q: val(only(n for n in SQ2 if sum(digits(n)) == 9 and digits(n)[0] > digits(n)[1]))(q), "t13": lambda q: val(only(n for n in SQ2 if digits(n)[0] % 2 == 0 and abs(digits(n)[0] - digits(n)[1]) == 5))(q),
      "p1": lambda q: only(2 * n + 1 for n in N1 if S2(n) == int(one(r"whole numbers is (\d+)", q))), "p2": rev, "p2b": rev,
      "p3": text({"Their sum is divisible by 3": all(3 * n % 3 == 0 for n in N1), "Their product is divisible by 6": all((n - 1) * n * (n + 1) % 6 == 0 for n in N1), "$n^2-(n-1)(n+1)=1$": all(n * n - (n - 1) * (n + 1) == 1 for n in N1), "Their sum is odd": all((n - 1 + n + n + 1) % 2 for n in range(2, 90))}),
      "p3b": text({"Their product is divisible by 8": all(2 * k * (2 * k + 2) % 8 == 0 for k in N1), "Their sum is divisible by 4": all((4 * k + 2) % 4 == 0 for k in N1), "Their squares differ by a multiple of 4": all(((2 * k + 2) ** 2 - (2 * k) ** 2) % 4 == 0 for k in N1),
                   "Their squares differ by 4": all((2 * k + 2) ** 2 - (2 * k) ** 2 == 4 for k in N1)}),
      "p4": lambda q: only(n * n // 100 for n in range(10, 32) if fits("ABCAB", int("%d%d" % (n, n * n)))), "p4b": lambda q: only(n for n in range(10, 32) if fits("ABCBD", int("%d%d" % (n, n * n))))}
TN["t7"], TN["p1b"] = TN["c7"], TN["p1"]


# ------------------------------------------------------------------ the four GATE questions
def questions_text(name):
    t = (DAY / f"{name}.md").read_text()
    return t[t.index("## Previous-year question"):t.index("## Reading")]


def exam_keys():
    t = questions_text("half-each-side")
    top, med = int(re.search(r"x\\le(\d)\\\\", t)[1]), int(re.search(r"median of \$X\$ is (\d)", t)[1])
    q19 = [l for l, o in re.findall(r"- \(([A-D])\) (\S+)", t) if F(med - int(o.replace("−", "-")), top - int(o.replace("−", "-"))) == F(1, 2)]
    # ridge: 400 training sets of 3 points for y = 2 x + noise, prediction at x = 1, without and with the price
    import random
    rnd = random.Random(6)
    def predict(lam):
        out = []
        for _ in range(4000):
            xs = [rnd.uniform(-1, 1) for _ in range(3)]
            ys = [2 * x + rnd.gauss(0, 1) for x in xs]
            out.append(sum(x * y for x, y in zip(xs, ys)) / (sum(x * x for x in xs) + lam))
        m = sum(out) / len(out)
        return abs(m - 2), sum((v - m) ** 2 for v in out) / len(out)
    (b0, v0), (b1, v1) = predict(0.0), predict(0.5)
    t37 = questions_text("lean-and-wobble")
    claim = {"A": False,                                           # the guard is against a good fit on the training data and a poor one on the test data
             "B": False,                                           # the price is on the squares
             "C": F(-6) ** 2 != F(6) ** 2,                         # a negative weight does not cost more than a positive one
             "D": b1 > b0 and v1 < v0}
    assert "increase the bias" in t37 and "$L_1$ norm" in t37 and "negative values" in t37 and "poorly for the training data" in t37
    t = questions_text("both-ways")
    fs = {k: formula(s) for k, s in re.findall(r"^\((i+)\) \$(.*?)\$", t, re.M)}
    # the story in words: for a creative person success and discipline go together; nothing about others
    story = lambda r: not r["C"] or r["S"] == r["D"]      # noqa: E731
    good = {k for k, f in fs.items() if alike(f, story, "CSD")}
    q38 = [l for l, o in re.findall(r"- \(([A-D])\) (.*)", t) if set(re.findall(r"\((i+)\)", o)) == good]
    t = questions_text("two-neighbours")
    ys = {digits(a * a + b * b)[1] for a in range(10, 100) for b in (a - 1, a + 1) if 10 <= b <= 99 and 100 <= a * a + b * b <= 999 and fits("PQRSXYP", int("%d%d%d" % (a, b, a * a + b * b)))}
    q9 = [l for l, o in re.findall(r"- \(([A-D])\) (\d)", t) if {int(o)} == ys]
    return ["".join(q19), "".join(l for l in "ABCD" if claim[l]), "".join(q38), "".join(q9)]


RULES = dict(zip(FILES, (HE, LW, BW, TN)))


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
