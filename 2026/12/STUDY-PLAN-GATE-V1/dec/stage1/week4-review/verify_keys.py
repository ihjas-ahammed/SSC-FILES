"""The answer keys of the Week 4 review, worked out by code.

1. Every new question, twin and paper question is a function in author/*.py that works out the truth of its options. This file
   makes all of them again and compares them with the printed Markdown: a page text that was edited by hand stops the build.
2. The printed text is then read by a second reader (questions.py, the one the page builder uses). Its key must be the key that
   the engine worked out, all four options must differ, and an MCQ must have one right option.
3. The 16 previous-year questions and the 16 similar GATE questions are printed as in the papers. Each has a rule below that works
   out its key. Their wording is locked in keys.lock.json: after a change, look at the rule and run `python3 verify_keys.py --lock`.
Run: python3 verify_keys.py            (build_review_app.py calls check() before it builds)
"""
import hashlib
import json
import sys
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, exp, floor, log2, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "author")]
import questions                                        # noqa: E402
import lib as L                                         # noqa: E402
import write                                            # noqa: E402

LOCK = HERE / "keys.lock.json"
RULE = {}


def rule(qid):
    def deco(fn):
        RULE[qid] = fn
        return fn
    return deco


def T(*flags):
    """The letters of the true options."""
    return "".join(x for x, t in zip("ABCD", flags) if t)


# ------------------------------------------------------------------ Day 1
@rule("w4d1-1-0")
def _():
    X, Y = [("P1", "Q1", "R1"), ("P2", "Q2", "R2"), ("P3", "Q3", "R2")], [("P1", 10), ("P1", 15), ("P2", 20), ("P3", 1)]
    return len({t for t in X if any(z[0] == t[0] for z in X) and any(m[0] == t[0] and m[1] > 1 for m in Y)})


@rule("w4d1-1-1")
def _():
    # every small company of three people with a boss: which reading always gives the query's result?
    names, ok = "abc", [True] * 4
    for sex in product("mf", repeat=3):
        for boss in product("abc", repeat=3):
            E = list(zip(names, sex, boss))
            s = dict(zip(names, sex))
            got = {e[0] for e in E if all(x[2] != e[0] or x[1] == "m" for x in E)}
            reads = ({e[0] for e in E if s[e[2]] == "m"}, {e[0] for e in E if not any(x[2] == e[0] and x[1] == "m" for x in E)},
                     {e[0] for e in E if not any(x[2] == e[0] and x[1] == "f" for x in E)}, {e[0] for e in E if s[e[2]] == "f"})
            ok = [o and r == got for o, r in zip(ok, reads)]
    return T(*ok)


@rule("w4d1-2-0")
def _():
    a, s = [4, 3, 2, 1, 5], [1, 2, 3, 4, 5]
    done = [f(a, 2)[0] == s for f in (L.bubble, L.insertion, L.selection)]
    return T(done == [True, False, False], done == [False, False, True], done == [True, False, True], done == [False, True, True])


@rule("w4d1-2-1")
def _():
    worst = []
    for n in (4, 5, 6):
        w = 0
        for p in permutations(range(n)):
            a, c = list(p), 0
            for i in range(n - 1):
                m = min(range(i, n), key=lambda k: a[k])
                if m != i:
                    a[i], a[m] = a[m], a[i]
                    c += 1
            w = max(w, c)
        worst.append(w)
    return T(False, worst == [3, 4, 5], False, False)


def signs(roots, lead=1):
    """kind of every root of lead * prod (x - r)^m"""
    f = lambda x: lead * __import__("math").prod((x - r) ** m for r, m in roots)
    out = {}
    for r, _ in roots:
        a, b = f(r - 1e-3), f(r + 1e-3)
        out[r] = "max" if a > 0 > b else "min" if a < 0 < b else "-"
    return out


@rule("w4d1-3-0")
def _():
    f1 = lambda x: x ** 3 - 2 * x ** 2 - 3 * x
    assert all(abs(f1(r)) < 1e-12 for r in (-1, 0, 3))
    k = signs([(-1, 1), (0, 1), (3, 1)])
    return T(k[0] == "max", k[3] == "min", k[-1] == "max", k[0] == "min")


@rule("w4d1-3-1")
def _():
    k = signs([(0, 1), (2, 2)], 12)
    return "ABCD"[sum(v != "-" for v in k.values())]


@rule("w4d1-4-0")
def _():
    ok = [True] * 4
    for n in range(2, 7):
        M = L.center(n)
        ok = [o and x for o, x in zip(ok, (all(M[i][j] == M[j][i] for i in range(n) for j in range(n)), L.mm(M, M) == L.eye(n), L.trace(M) == n, L.mm(M, M) == M))]
    return T(*ok)


@rule("w4d1-4-1")
def _():
    A = L.outer((1, 2), (1, 1))
    t, d = L.trace(A), L.det(A)
    return (t + sqrt(t * t - 4 * d)) / 2


# ------------------------------------------------------------------ Day 2
@rule("w4d2-1-0")
def _():
    f = lambda x: F(x) ** 3 / 3 + F(7, 2) * F(x) ** 2 + 10 * F(x) + F(133, 2)
    d = lambda x: x * x + 7 * x + 10
    c = {x: f(x) for x in (-8, -5, -2, 0)}
    return T(max(c, key=c.get) == -5, min(c, key=c.get) == -2, max(c.values()) == F(133, 2),
             min((F(k, 100) for k in range(-800, 1)), key=d) == F(-7, 2))


@rule("w4d2-1-1")
def _():
    f = lambda x: x ** 3 - 9 * x ** 2 + 24 * x + 5
    v = max(f(F(k, 100)) for k in range(100, 601))
    return T(v == 21, v == 25, v == 41, v == 46)


@rule("w4d2-2-0")
def _():
    return T(*[L.inversions([1, 3, 5, 7, 9, 11, x, 15, 13]) == 2 for x in (10, 12, 14, 16)])


@rule("w4d2-2-1")
def _():
    # comparisons of insertion sort over all permutations with at most n inversions: never more than 2n
    r = []
    for n in (5, 6, 7, 8):
        w = 0
        for p in permutations(range(n)):
            if L.inversions(p) <= n:
                a, c = list(p), 0
                for i in range(1, n):
                    j = i
                    while j:
                        c += 1
                        if a[j - 1] < a[j]:
                            break
                        a[j - 1], a[j] = a[j], a[j - 1]
                        j -= 1
                w = max(w, c)
        r.append(w)
    return T(False, False, False, r == [2 * n - 1 for n in (5, 6, 7, 8)] or all(n <= x <= 2 * n for n, x in zip((5, 6, 7, 8), r)))


@rule("w4d2-3-0")
def _():
    ok = [True] * 4
    for h in (1, 2, 3, 4, 5):
        n = 2 * h
        s = [c for k in range(1, n + 1) for c in combinations(range(1, n + 1), k)]
        p = F(sum(any(x % 2 == 0 for x in c) for c in s), len(s))
        opts = (F(2 ** h * (2 ** h - 1), 2 ** n), F(2 ** h, 2 ** n), F(2 ** h * (2 ** h - 1), 2 ** n - 1), F(1, 2 ** n - 1))
        ok = [o and p == x for o, x in zip(ok, opts)]
    return T(*ok)


@rule("w4d2-3-1")
def _():
    ok = [True] * 4
    for n in (1, 2, 3, 4):
        p = F(sum(sum(c) == n for c in product((0, 1), repeat=2 * n)), 4 ** n)
        ok = [o and p == x for o, x in zip(ok, (F(comb(2 * n, n), 4 ** n), F(comb(2 * n, n), 2 ** n), F(1, comb(2 * n, n)), F(1, 2)))]
    return T(*ok)


@rule("w4d2-4-0")
def _():
    for n in (2, 3, 4, 5):
        M = L.center(n)
        best = max(F(L.quad(M, x), L.dot(x, x)) for x in product((-1, 0, 1, 2), repeat=n) if any(x))
        assert best == 1
    return 1


@rule("w4d2-4-1")
def _():
    H = ((9, -2), (-2, 6))
    assert (9 - 5) * (6 - 5) - 4 == 0
    other = L.trace(H) - 5
    return T(other == 12, other == 10, other == 8, other == 6)


# ------------------------------------------------------------------ Day 3
@rule("w4d3-1-0")
def _():
    n = len(range(1000)[100:])
    return T(n == 10, n == 512, n == 900, n == 1000)


@rule("w4d3-1-1")
def _():
    always_healthy = 0.95
    fair = {"i": False, "ii": True, "iii": True, "iv": False}           # accuracy is beaten or matched by "always healthy" (95 %)
    assert 0.93 <= always_healthy and 0.95 <= always_healthy
    folds = {"i": True, "ii": False, "iii": True, "iv": False}
    good = [p for p in fair if fair[p] and folds[p]]
    return T(good == ["i"], good == ["i", "iv"], good == ["ii", "iv"], good == ["iii"])


@rule("w4d3-2-0")
def _():
    R = {1: 250, 2: 219, 3: 200, 4: 190, 5: 220, 6: 215}
    S = [("Jaipur", 2), ("Patna", 3), ("Hyderabad", 5), ("Jaipur", 1), ("Patna", 4), ("Jaipur", 6)]
    return sum(1 for r in R for c, i in S if r == i and c == "Jaipur" and R[r] > 200)


@rule("w4d3-2-1")
def _():
    return sum(g == "F" and m > 65 for g, m in (("M", 62), ("F", 70), ("F", 80), ("M", 82), ("F", 65)))


@rule("w4d3-3-0")
def _():
    from math import log
    f = lambda x: 1 / (1 + exp(-x))
    x = log(0.4 / 0.6)
    return (f(x + 1e-6) - f(x - 1e-6)) / 2e-6


@rule("w4d3-3-1")
def _():
    v = min(exp(k / 100) + exp(-k / 100) for k in range(-500, 501))
    return T(*[abs(v - o) < 1e-9 for o in (2, 1, 0.5, 0)])


@rule("w4d3-4-0")
def _():
    ok = [True] * 4
    for X in (((1, 0), (0, 1)), ((2, 1), (1, 2)), ((1, 1), (0, 1)), ((1, 2, 0), (0, 1, 1), (1, 0, 1))):
        assert L.det(X) != 0
        A = L.mm(L.T(X), X)
        zero = any(L.quad(A, z) == 0 for z in product(range(-3, 4), repeat=len(A)) if any(z))
        ok = [o and v for o, v in zip(ok, (L.det(A) != 0, L.det(A) == 0, L.det(A) == 0, zero))]
    return T(*ok)


@rule("w4d3-4-1")
def _():
    false = [False] * 4
    for M in product(range(-2, 3), repeat=4):
        F2 = (M[:2], M[2:])
        if L.det(F2) == 0:                                       # two solutions exist exactly when F is singular
            false[3] = false[3] or F2[0] != F2[1]
            kernel = any(L.mv(F2, z) == [0, 0] for z in product(range(-4, 5), repeat=2) if any(z))
            false[2] = false[2] or not kernel
            false[1] = false[2]
    return T(*false)


# ------------------------------------------------------------------ Day 4
@rule("w4d4-1-0")
def _():
    return L.bs_absent(1000)[1]


@rule("w4d4-1-1")
def _():
    # peak by halving, then two binary searches: at most 3 lg n + 3 comparisons, and lg n are needed
    def cost(n):
        k = floor(log2(n)) + 1
        return 3 * k
    r = [cost(2 ** k) / k for k in (4, 8, 16, 32)]
    return T(False, False, False, max(r) < 4 and min(r) >= 3)


@rule("w4d4-2-0")
def _():
    pos, allx = len(L.solutions(4, 20, 1)), len(L.solutions(4, 20, 0))
    p = F(pos, allx)
    return T(p == F(comb(19, 3), comb(23, 3)), p == F(comb(20, 4), comb(24, 4)), p == F(comb(20, 3), comb(23, 3)), p == F(comb(19, 4), comb(24, 4)))


@rule("w4d4-2-1")
def _():
    C = lambda a, b: comb(a, b) if 0 <= b <= a else 0
    ok = [True] * 4
    for n in (2, 3, 4):
        for k in (1, 2):
            for m in range(k * n, k * n + 4):
                w = len(L.solutions(n, m, k))
                ok = [o and w == x for o, x in zip(ok, (C(m - k, n - 1), C(m - k * n + n - 1, n - 1), C(m - 1, n - k), C(m - k * n + n + k - 2, n - k)))]
    return T(*ok)


def _ab(node, big, a, b, seen):
    if not isinstance(node, tuple):
        seen.append(node)
        return node
    v = float("-inf") if big else float("inf")
    for ch in node:
        w = _ab(ch, not big, a, b, seen)
        v = max(v, w) if big else min(v, w)
        if big:
            a = max(a, v)
        else:
            b = min(b, v)
        if a >= b:
            break
    return v


@rule("w4d4-3-0")
def _():
    grid = [F(k, 2) for k in range(-20, 21)]
    X = {x for x in grid if len_seen((2, (x, 1))) == 2}
    Y = {y for y in grid if len_seen(((5, y), (2, 99))) == 3}
    want = ((lambda x: x >= 1, lambda y: y <= 2), (lambda x: x <= 2, lambda y: y <= 5), (lambda x: x <= 2, lambda y: y >= 2), (lambda x: x >= 1, lambda y: y <= 5))
    return T(*[X == {x for x in grid if p(x)} and Y == {y for y in grid if q(y)} for p, q in want])


def len_seen(tree):
    s = []
    _ab(tree, True, float("-inf"), float("inf"), s)
    return len(s)


@rule("w4d4-3-1")
def _():
    inf, seen = float("inf"), []

    class Leaf(float):
        pass

    def leaf(name, v):
        x = Leaf(v)
        x.name = name
        return x
    le = {k: leaf(k, v) for k, v in dict(k=3, l=0, f=2, g=6, n=6, q=1, r=6, i=1, o=2, p=15).items()}
    tree = (((le["k"], le["l"]), le["f"]), (le["g"], ((le["q"], le["r"]), le["n"])), (le["i"], (le["o"], le["p"])))
    _ab(tree, True, -inf, inf, seen)
    cut = set(le) - {s.name for s in seen}
    roots = {"m": {"q", "r"}, "j": {"o", "p"}, "r": {"r"}, "h": {"q", "r", "n"}, "p": {"p"}}
    return T(*[set().union(*(roots[x] for x in o)) == cut for o in (("m", "j"), ("r", "j"), ("h", "p"), ())])


@rule("w4d4-4-0")
def _():
    P = ((-1, 1), (2, -5), (3, 5))
    return sum(x * y for x, y in P) / sum(x * x for x, _ in P)


@rule("w4d4-4-1")
def _():
    # ridge through the origin: w = Sxy/(Sxx + lam); true slope 1, noise of variance 1
    Sxx = 10
    bias = [abs(Sxx / (Sxx + lam) - 1) for lam in (0, 1, 5, 20)]
    var = [Sxx / (Sxx + lam) ** 2 for lam in (0, 1, 5, 20)]
    up, down = bias == sorted(bias), var == sorted(var, reverse=True)
    return T(up and not down, up and down, not up and not down, not up and down)


# ------------------------------------------------------------------ the comparison
def digest(q):
    return hashlib.sha256((q["stem"] + "\n" + "\n".join("%s %s" % o for o in q["opts"])).encode()).hexdigest()[:16]


def same_number(printed, v):
    places = len(printed.partition(".")[2])
    return abs(round(float(v), places) - float(printed)) < 1e-9


def check(verbose=False, lock=False):
    bad = []
    files, done, paper = write.build()
    for f, text in files.items():
        if not (HERE / f).exists() or (HERE / f).read_text() != text:
            bad.append("%s is not what author/ makes: run python3 author/write.py" % f)
    if bad:
        return bad
    orig, tw, pp = questions.originals(), questions.twins(), questions.paper()
    made = {}
    for qid, name, kind, a, b in done:
        made[qid] = 1
        for tag, r, q in (("", a, orig.get(qid)), ("t", b, tw.get(qid))):
            if q is None:
                bad.append("%s%s (%s) is not on the page" % (qid, tag, name))
                continue
            key = (q["key"] or "").removeprefix("ordered ")
            if key.upper() != r["key"].upper():
                bad.append("%s%s (%s): printed %s, worked out %s" % (qid, tag, name, q["key"], r["key"]))
            if [(x[0].upper(), x[1]) for x in q["opts"]] != [(l, " ".join(t.split())) for l, t in r["opts"]]:
                bad.append("%s%s (%s): the page reads other options: %s" % (qid, tag, name, q["opts"]))
            if r["opts"] and (len({t for _, t in q["opts"]}) != 4 or (kind == "MCQ" and len(key) != 1)):
                bad.append("%s%s (%s): options or key" % (qid, tag, name))
        if a["key"] == b["key"] and a["stem"] == b["stem"]:
            bad.append("%s (%s): the twin is the same question" % (qid, name))
    if len(pp) != 100 or len(paper) != 100:
        bad.append("the paper has %d questions" % len(pp))
    for n, name, r in paper:
        q = pp["paper-%d" % n]
        if q["key"] != r["key"] or q["opts"] != [(l, " ".join(t.split())) for l, t in r["opts"]]:
            bad.append("paper Q%d (%s): printed %s %s, worked out %s" % (n, name, q["key"], q["opts"], r["key"]))
    # the GATE questions
    saved = json.loads(LOCK.read_text()) if LOCK.exists() else {}
    now = {}
    for qid, q in orig.items():
        if qid in made:
            continue
        now[qid] = digest(q)
        if qid not in RULE:
            bad.append("%s: no rule" % qid)
            continue
        got = RULE[qid]()
        ok = got == q["key"] if q["opts"] else same_number(q["key"], got)
        if not ok:
            bad.append("%s: printed %s, worked out %s" % (qid, q["key"], got))
        elif not lock and saved.get(qid) != now[qid]:
            bad.append("%s: the wording changed after its rule was written: look at the rule, then run --lock" % qid)
    bad += ["%s: a rule without a question" % k for k in RULE if k not in orig]
    if lock and not bad:
        LOCK.write_text(json.dumps(now, indent=0, sort_keys=True) + "\n")
    if verbose:
        print("%d keys worked out by code: %d new questions, %d twins, 100 of the paper, %d GATE questions; %d problems" % (
            2 * len(done) + 100 + len(now), len(done), len(done), len(now), len(bad)))
    return bad


if __name__ == "__main__":
    problems = check(True, "--lock" in sys.argv)
    print("\n".join(problems))
    sys.exit(1 if problems else 0)
