"""Work out every answer key of the Week 3 review by code and compare it with the printed key.

Covered: the GATE and similar-GATE questions, the checks, the practice questions, their twins (twins.md) and the 100
questions of the practice paper (practice.md). No printed key is trusted: a rule reads the data of the question
(relations, rows, code, numbers, option values) or works the question out by enumeration, and the result must be the
printed letters or number. A question without a rule stops the build.

Some rules give a truth value for each option in the printed order. Such a rule belongs to one wording, so the wording
of every question is locked in keys.lock.json: after a change of a question the check stops until its rule has been
looked at again and `python3 verify_keys.py --lock` was run.

Three word analogies per set are judged by hand (WORDS); a machine cannot work those out.
Run: python3 verify_keys.py            (build_review_app.py calls check() before it builds)
"""
import contextlib
import hashlib
import io
import json
import math
import random
import re
import sys
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import ceil, comb, cos, exp, floor, inf, isclose, log, log2, pi, radians, sin, sqrt
from pathlib import Path

import questions

LOCK = Path(__file__).resolve().parent / "keys.lock.json"
R = random.Random(7)


# ------------------------------------------------------------------ reading a question
def texval(s):
    """The value of a printed TeX number, or a tuple of them."""
    s = s.strip().strip("$").replace("−", "-").replace("₹", "").replace("\\%", "").replace("\\,", "")
    s = re.sub(r"\\(?:left|right|big|Big|dfrac|tfrac|frac)(?![a-z])", lambda m: "\\frac" if "frac" in m[0] else "", s)
    s = s.replace("\\ ", " ").replace("\\cdot", "*").replace("\\pi", " pi ").replace("\\infty", "inf").replace("^\\circ", "")
    for _ in range(4):
        s = re.sub(r"\\sqrt\{([^{}]*)\}", r"sqrt(\1)", s)
        s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s)
        s = re.sub(r"\\frac\{([^{}]*)\}\s*(\w)", r"((\1)/(\2))", s)
        s = re.sub(r"\\frac\s*(\w)\{([^{}]*)\}", r"((\1)/(\2))", s)
    s = re.sub(r"\\sqrt\s*(\w)", r"sqrt(\1)", s)
    s = re.sub(r"\\frac\s*(\d)\s*(\d)", r"(\1/\2)", s)
    s = re.sub(r"\\(ln|lg)\s*(\d+)", lambda m: "%s(%s)" % ({"ln": "log", "lg": "log2"}[m[1]], m[2]), s)
    s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s).replace("^", "**")
    s = re.sub(r"(\d|\))\s*(pi|sqrt|log)", r"\1*\2", s)
    s = re.sub(r"(\d)\s*\(", r"\1*(", s)
    if "\\" in s or not s:
        raise ValueError("cannot read the number %r" % s)
    return eval(s, {"__builtins__": {}}, dict(sqrt=sqrt, pi=pi, log=log, log2=log2, inf=inf))


def near(a, b, tol=1e-9):
    if isinstance(a, tuple) or isinstance(b, tuple):
        return isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b) and all(near(x, y, tol) for x, y in zip(a, b))
    return isclose(float(a), float(b), rel_tol=tol, abs_tol=tol)


def N(value):
    """The options whose printed value is this one (options are numbers or tuples)."""
    return lambda q: "".join(l for l, t in q["opts"] if near(texval(t), value(q) if callable(value) else value))


def C(value):
    """The option closest to the value."""
    def rule(q):
        v = value(q) if callable(value) else value
        d = [(abs(float(texval(t)) - v), l) for l, t in q["opts"]]
        d.sort()
        if d[0][0] * 1.5 > d[1][0]:
            raise ValueError("two options are nearly as close: %s" % d[:2])
        return d[0][1]
    return rule


def T(*flags):
    """A truth value for each option in the printed order (the wording is locked)."""
    def rule(q):
        fl = flags[0](q) if len(flags) == 1 and callable(flags[0]) else flags
        if len(fl) != len(q["opts"]):
            raise ValueError("%d truth values for %d options" % (len(fl), len(q["opts"])))
        return "".join(l for (l, _), f in zip(q["opts"], fl) if f)
    return rule


def W(letter, why):
    """A meaning of words, judged by hand."""
    rule = lambda q: letter
    rule.by_hand = why
    return rule


def pick(words):
    """The option whose text, without spaces and marks, is this."""
    flat = lambda s: re.sub(r"[\s$,{}()`.]|and", "", s)
    def rule(q):
        w = words(q) if callable(words) else words
        w = w if isinstance(w, str) else "".join(sorted(map(str, w)))
        return "".join(l for l, t in q["opts"] if flat(t) == flat(w))
    return rule


def run(q):
    """The printed program, run."""
    code = re.search(r"```python\n(.*?)```", q["stem"], re.S)[1]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {})
    return "".join(l for l, t in q["opts"] if t.strip("`") == buf.getvalue().strip())


def nums(q, pat):
    m = re.search(pat, q["stem"], re.S)
    return [F(x) for x in re.findall(r"-?\d+(?:\.\d+)?", m[1])]


# ------------------------------------------------------------------ relations
def lit(c):
    c = c.strip().replace("$", "").replace("−", "-")
    return None if c == "NULL" else F(c) if re.fullmatch(r"-?\d+(\.\d+)?", c) else c


def rels(q):
    """Every relation printed in the stem, as {name: (columns, [rows])}: '$R(a, b)$ holds (1, x), ..' and Markdown tables."""
    s = q["stem"].replace("\\underline", "").replace("\\_", "_")
    s = re.sub(r"\{(\w+(?:, \w+)*)\}(?=[,)])", r"\1", s)
    out = {}
    s = re.sub(r"\)\$, where [^.]*?, holds", ")$ holds", s)
    for m in re.finditer(r"(?:\$|\*\*)(\w+)(?:\(([^()]*)\)\$|\*\*) holds (?:the \d+ rows )?((?:\([^()]*\)(?:, and |, | and )?)+)", s):
        rows = [[lit(c) for c in r.split(",")] for r in re.findall(r"\(([^()]*)\)", m[3])]
        out[m[1]] = ([c.strip() for c in m[2].split(",")] if m[2] else ["c%d" % i for i in range(len(rows[0]))], rows)
    cap, cur = "", None
    for ln in s.split("\n"):
        ln = ln.strip()
        if ln.startswith("|"):
            cells = [c.strip().replace("$", "") for c in ln.strip("|").split("|")]
            if cur is None:
                cur = out[cap or "T"] = (cells, [])
            elif not set(ln) <= set("|- :"):
                cur[1].append([lit(c) for c in cells])
        else:
            cur = None
            m = re.match(r"\*\*(\w+)\*\*", ln)
            cap = m[1] if m else cap if not ln else ""
    return out


def dicts(t):
    return [dict(zip(t[0], r)) for r in t[1]]


def uniq(rows):
    out = []
    for r in rows:
        if r not in out:
            out.append(r)
    return out


def join(a, b):
    out = []
    for x in a:
        for y in b:
            if all(x[k] == y[k] and x[k] is not None for k in x if k in y):
                out.append({**x, **y})
    return uniq(out)


def proj(rows, *cols):
    return uniq([{c: r[c] for c in cols} for r in rows])


def tern_or(*v):
    return True if True in v else None if None in v else False


def cmp(x, f):
    return None if x is None else f(x)


def quotient(r, s):
    """Rows of r are (candidate, value) pairs: the candidates that have every value of s."""
    return sorted({a for a, _ in r if all((a, v) in r for v in s)}, key=str)


def pairs(q, name):
    return {tuple(r) for r in rels(q)[name][1]}


def div(rname, sname, value=None):
    """Quotient of a printed relation by the printed checklist, or by the rows of sname whose second column is value."""
    def f(q):
        s = {r[0] for r in rels(q)[sname][1] if value is None or r[1] == value}
        assert s
        return quotient(pairs(q, rname), s)
    return f


def size(f):
    return lambda q: len(f(q))


def cascade(q, start):
    rows = [r for r in (rels(q).get("T") or (None, stem_rows(q)))[1]]
    gone = {F(start)}
    while True:
        more = {r[0] for r in rows if r[1] in gone} - gone
        if not more:
            return len(gone) - 1
        gone |= more


def stem_rows(q):
    m = re.search(r"rows are ((?:\([^()]*\)(?:, )?)+)", q["stem"])
    return [[lit(c) for c in r.split(",")] for r in re.findall(r"\(([^()]*)\)", m[1])]


def free_rows(q):
    """Self-reference: the rows that no other row points at (a row may point at itself and still blocks nothing else)."""
    rows = next(iter(rels(q).values()))[1]
    return [r[0] for r in rows if not any(o[1] == r[0] for o in rows if o is not r)]


# ------------------------------------------------------------------ functional dependencies
def closure(x, fds):
    x = set(x)
    while True:
        y = x | {b for a, bs in fds if set(a) <= x for b in bs}
        if y == x:
            return x
        x = y


def keys(attrs, fds):
    ks = []
    for n in range(1, len(attrs) + 1):
        for c in combinations(attrs, n):
            if closure(c, fds) >= set(attrs) and not any(set(k) <= set(c) for k in ks):
                ks.append(c)
    return ks


def breaks3(attrs, fds, x, b):
    """x -> b breaks 3NF in the table attrs."""
    prime = {a for k in keys(attrs, fds) for a in k}
    return b not in x and not closure(x, fds) >= set(attrs) and b not in prime


def is3(attrs, fds):
    return not any(breaks3(attrs, fds, x, b) for n in range(1, len(attrs)) for x in combinations(attrs, n)
                   for b in closure(x, fds) & set(attrs) - set(x))


def is2(attrs, fds):
    ks = keys(attrs, fds)
    prime = {a for k in ks for a in k}
    return not any(b not in prime for k in ks for n in range(1, len(k)) for x in combinations(k, n)
                   for b in closure(x, fds) & set(attrs) - set(x))


def design(entities, multivalued=0, many_many=0, foldable=0):
    """Tables of an E-R design: one for each entity set, multivalued attribute and many-to-many relationship; the other
    relationships fold into a table that is already there."""
    return entities + multivalued + many_many


# ------------------------------------------------------------------ functions of one variable
def deriv(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


def side(f, x, s, h=1e-6):
    return (f(x + s * h) - f(x)) / (s * h)


def an(f, lo=-60.0, hi=60.0, n=24000):
    """Local minima and maxima (x, value) inside (lo, hi) by the sign changes of f', and the global ones or None."""
    xs = [lo + (hi - lo) * (k + .37) / n for k in range(n)]
    mins, maxs, last = [], [], None
    for x in xs:
        d = deriv(f, x)
        if abs(d) < 1e-8 * max(1, abs(f(x)) * 1e-3):
            continue
        if last and last[1] * d < 0:
            a, b = last[0], x
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if deriv(f, m) * last[1] > 0 else (a, m)
            (mins if d > 0 else maxs).append((a, f(a)))
        last = (x, d)
    vals = [f(x) for x in xs]
    lowest, highest = min(vals), max(vals)
    gmin = min((v for _, v in mins), default=None)
    gmax = max((v for _, v in maxs), default=None)
    return dict(mins=mins, maxs=maxs,
                gmin=gmin if gmin is not None and gmin <= lowest + 1e-9 else None,
                gmax=gmax if gmax is not None and gmax >= highest - 1e-9 else None)


def at(lst, x):
    return any(isclose(a, x, abs_tol=1e-3) for a, _ in lst)


def v_at(lst, *want):
    return sorted(round(v, 5) for _, v in lst) == sorted(round(float(w), 5) for w in want)


def is_val(x, v):
    return x is not None and isclose(x, v, abs_tol=1e-6)


def on(f, lo, hi):
    """(lowest, highest) on a closed interval."""
    vs = [f(lo + (hi - lo) * F(k, 6000)) for k in range(6001)]
    return min(vs), max(vs)


def convex(f, pts, strict=False):
    """The chord test on sample points."""
    for a, b in combinations(pts, 2):
        for t in (.25, .5, .75):
            c, v = t * f(a) + (1 - t) * f(b), f(t * a + (1 - t) * b)
            if (v >= c - 1e-9) if strict else (v > c + 1e-9):
                return False
    return True


GRID = [k / 4 for k in range(-12, 13)]


def corner(f, x):
    """Not differentiable at x: no value, a jump, or two different one-sided slopes."""
    try:
        l, r, v = f(x - 1e-7), f(x + 1e-7), f(x)
    except ZeroDivisionError:
        return True
    return abs(l - v) > 1e-4 or abs(r - v) > 1e-4 or abs(side(f, x, 1) - side(f, x, -1)) > 1e-3


def kinks(f, lo=-5, hi=5):
    return tuple(x for x in range(lo, hi + 1) if corner(f, x))


# Counterexamples for "always true" statements about f with f''>0 or f'(c)=0
CONVEX = [lambda x: x * x, exp, lambda x: exp(-x), lambda x: exp(x) + x, lambda x: x ** 4 + x * x - 3 * x, lambda x: exp(-x) - x, lambda x: (x - 2) ** 2 + 5]
CONVEX_AN = None


def convex_an():
    global CONVEX_AN
    if CONVEX_AN is None:
        CONVEX_AN = [an(f, -30.0, 30.0) for f in CONVEX]
    return CONVEX_AN


# ------------------------------------------------------------------ vectors
def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def rank(rows):
    m = [[F(x).limit_denominator(10 ** 6) for x in r] for r in rows]
    r = 0
    for c in range(len(m[0])):
        p = next((i for i in range(r, len(m)) if m[i][c]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(len(m)):
            if i != r and m[i][c]:
                k = m[i][c] / m[r][c]
                m[i] = [a - k * b for a, b in zip(m[i], m[r])]
        r += 1
    return r


def indep(vs):
    return rank(vs) == len(vs)


def orthon(vs):
    return all(near(dot(a, b), 1.0 if i == j else 0.0, 1e-9) for i, a in enumerate(vs) for j, b in enumerate(vs))


def orthog(vs):
    return all(near(dot(a, b), 0) for a, b in combinations(vs, 2))


def vecs(t):
    """The vectors of an option: '$(1,2),(2,4)$', '$\\{..\\}$', '$\\tfrac1{13}(5,12)$ and ..', with cos and sin of degrees."""
    t = re.sub(r"\\(cos|sin)(\d+)\^\{\\circ\}", lambda m: repr({"cos": cos, "sin": sin}[m[1]](radians(int(m[2])))), t)
    t = t.replace("\\ ", " ").replace("\\{", "").replace("\\}", "").replace("$", "").replace(" and ", " ; ")
    out, i = [], 0
    while i < len(t):
        j = t.find("(", i)
        if j < 0:
            break
        d, k = 1, j + 1
        while d:
            d += {"(": 1, ")": -1}.get(t[k], 0)
            k += 1
        f = t[i:j].strip(" ;,")
        f = float(texval(f)) if f else 1
        out.append(tuple(f * float(x) for x in texval(t[j:k])))
        i = k
    return out


def V(test):
    """The options whose vectors pass the test."""
    return lambda q: "".join(l for l, t in q["opts"] if test(vecs(t)))


def turned(deg):
    c, s = cos(radians(deg)), sin(radians(deg))
    return V(lambda v: all(near(a, b, 1e-9) for a, b in zip(v, [(c, s), (-s, c)])))


def subspace(test, dim=3):
    """Closed under sums and multiples, on integer samples, and it holds 0."""
    pts = [p for p in product(range(-3, 4), repeat=dim) if test(p)]
    s = pts if len(pts) < 60 else R.sample(pts, 60)
    return test((0,) * dim) and all(test(tuple(a + b for a, b in zip(x, y))) for x in s for y in s) and all(test(tuple(k * a for a in x)) for x in s for k in (-1, 2, .5))


# ------------------------------------------------------------------ sets, logic, chance
SUB = [set(c) for n in range(4) for c in combinations((1, 2, 3), n)]


def always(f, k=3):
    return all(f(*s) for s in product(SUB, repeat=k))


def never_or(f, g, k=3):
    """f and g are true together, always."""
    return always(lambda *s: bool(f(*s)) == bool(g(*s)), k)


def equiv(f, g, n=2):
    return all(bool(f(*v)) == bool(g(*v)) for v in product((True, False), repeat=n))


def taut(f, n=2):
    return all(f(*v) for v in product((True, False), repeat=n))


imp = lambda a, b: (not a) or b
PRED = [dict(zip(((x, y) for x in range(2) for y in range(2)), b)) for b in product((True, False), repeat=4)]


def pr(event, faces, n):
    return F(sum(bool(event(w)) for w in product(faces, repeat=n)), len(faces) ** n)


DIE, COIN = range(1, 7), "HT"
same = lambda w: len(set(w)) == 1


def events(expr, want):
    """expr(a, b, c) on three True/False events says the same as want(number that occur)."""
    return all(bool(expr(a, b, c)) == bool(want(a + b + c)) for a, b, c in product((True, False), repeat=3))


# ------------------------------------------------------------------ search and algorithms
def bs(a, x):
    lo, hi, n = 0, len(a) - 1, 0
    while lo <= hi:
        mid = (lo + hi) // 2
        n += 1
        if a[mid] == x:
            break
        lo, hi = (mid + 1, hi) if a[mid] < x else (lo, mid - 1)
    return n


def bsmax(n):
    """The largest number of comparisons on n sorted entries, over every target and the gaps."""
    a = list(range(1, 2 * n, 2))
    return max(bs(a, x) for x in range(0, 2 * n + 1))


def bs_list(q):
    a = [int(x) for x in re.search(r"`\[(.*?)\]`", q["stem"])[1].split(",")]
    return bs(a, int(re.search(r"target (\d+)", q["stem"])[1]))


def ids(tree, root, goal):
    total, limit = 0, 0
    while True:
        stack = [(root, 0)]
        while stack:
            n, d = stack.pop()
            total += 1
            if n == goal:
                return total
            if d < limit:
                stack += [(c, d + 1) for c in reversed(tree.get(n, []))]
        limit += 1


def ids_text(q):
    tree = {}
    for a, b in re.findall(r"\$?([A-Z])\\to ([A-Z](?:,[A-Z])*)", q["stem"]):
        tree[a] = b.split(",")
    return ids(tree, "S", "G")


def full_tree(b, depth):
    return {p: [p + str(k) for k in range(b)] for d in range(depth) for p in ("".join(w) for w in product("0123456789"[:b], repeat=d))}


def T2(add, base, n):
    return base if n == 1 else 2 * T2(add, base, n // 2) + add(n)


def distinct(digits, n, test):
    return sum(p[0] != 0 and test(int("".join(map(str, p)))) for p in permutations(digits, n))


def zlist(q, pat, divisor_n=True):
    v = [float(x) for x in nums(q, pat)]
    m = sum(v) / len(v)
    s = sqrt(sum((x - m) ** 2 for x in v) / len(v))
    return lambda x: (x - m) / s


def meanstd(q, x):
    m = float(re.search(r"mean (?:is )?(\d+(?:\.\d+)?)", q["stem"])[1])
    s = float(re.search(r"standard deviation (?:is )?(\d+(?:\.\d+)?)", q["stem"])[1])
    return (x - m) / s


def minmax(q, x):
    lo = float(re.search(r"minimum is (\d+)", q["stem"])[1])
    hi = float(re.search(r"maximum (\d+)", q["stem"])[1])
    return (x - lo) / (hi - lo)


def knn(q, k):
    pts = [((int(a), int(b)), c) for a, b, c in re.findall(r"\((-?\d+),(-?\d+)\)\$ (red|blue|green)", q["stem"])]
    p = tuple(map(int, re.search(r"the point \$\((-?\d+),(-?\d+)\)", q["stem"]).groups()))
    d = sorted((((a - p[0]) ** 2 + (b - p[1]) ** 2), c) for (a, b), c in pts)
    assert len(d) == k or d[k - 1][0] < d[k][0]
    near_ = [c for _, c in d[:k]]
    win = max(set(near_), key=near_.count)
    return "".join(l for l, t in q["opts"] if t == win)


def bayes(p, tp, fp):
    return p * tp / (p * tp + (1 - p) * fp)


def norms(u, v):
    d = [a - b for a, b in zip(u, v)]
    return (sum(map(abs, d)), sqrt(sum(x * x for x in d)), max(map(abs, d)))


def bounce(h, r):
    return h + 2 * h * r / (1 - r)


# ------------------------------------------------------------------ the rules, one for each question (and its twin)
def tables_rule(n):
    return N(n)


RQ, RT, RP = {}, {}, {}      # originals, twins, paper


def both(i, a, b=None):
    RQ[i] = a
    if b is not None:
        RT[i] = b


# ---- Day 1
F_TEAM = [("code", "title"), ("code", "teacher"), ("code", "room"), ("teacher", "room")]


def fails(attrs, fds):
    """Options 'x -> y': which of them breaks 3NF."""
    def rule(q):
        out = ""
        for l, t in q["opts"]:
            a, b = t.strip("$").split("\\to ")
            out += l if breaks3(attrs, fds, (a,), b) else ""
        return out
    return rule


def split_rule(q):
    t = next(iter(rels(q).values()))
    m = re.findall(r"\\to (?:[\w, ]*)\$ and \$(\w+)\\to (\w+)", q["stem"])[0]
    return len(proj(dicts(t), *m))


both("w3d1-1-0", design(2, 1, 1))
both("w3d1-1-1", N(design(2, 0, 1, 1)))
both("w3d1-1-2", T(True, False, False, False))
both("w3d1-1-3", T(False, False, True, False))
both("w3d1-1-4", fails(("code", "title", "teacher", "room"), [(("code",), ("title", "teacher", "room")), (("teacher",), ("room",))]),
     fails(("isbn", "title", "publisher", "city"), [(("isbn",), ("title", "publisher", "city")), (("publisher",), ("city",))]))
both("w3d1-1-5", design(2, 1, 0, 1))
both("w3d1-1-6", N(design(2, 1, 0, 1)))
SCI, SF = ("s", "c", "i", "d"), [(("s", "c"), ("i",)), (("i",), ("d",))]
both("w3d1-1-7", T(is3(SCI, SF), ("s", "c") in keys(SCI, SF), breaks3(SCI, SF, ("i",), "d"), is3(("s", "c", "i"), SF[:1]) and is3(("i", "d"), SF[1:])),
     T(("s", "c") in keys(SCI, SF), is3(SCI, SF), is3(("s", "c", "i"), SF[:1]) and is3(("i", "d"), SF[1:]), ("i",) in keys(SCI, SF)))
both("w3d1-1-8", split_rule, split_rule)
both("w3d1-1-9", design(3, 1, 1, 1))
AF = [(("A",), ("B", "C")), (("C",), ("D",))]


def decomposition(q):
    """Two 3NF tables under the implied dependencies, and C -> D inside one of them; the join gives R back."""
    out = ""
    for l, t in q["opts"]:
        a, b = [tuple(x.strip() for x in p.split(",")) for p in re.findall(r"\(([^()]*)\)", t)]
        def proj_f(at_):
            return [(x, tuple(closure(x, AF) & set(at_) - set(x))) for n in range(1, len(at_)) for x in combinations(at_, n)]
        common = tuple(set(a) & set(b))
        lossless = closure(common, AF) >= set(a) or closure(common, AF) >= set(b)
        out += l if is3(a, proj_f(a)) and is3(b, proj_f(b)) and lossless and any({"C", "D"} <= set(p) for p in (a, b)) else ""
    return out


both("w3d1-1-10", decomposition)
DM, DF = ("dno", "dname", "eid"), [(("dno",), ("dname", "eid")), (("eid",), ("dno",))]
both("w3d1-1-11", T(("eid",) in keys(DM, DF), not is3(DM, DF), design(2, 0, 0, 1) == 2, any("dname" in k for k in keys(DM, DF))))
sub = lambda t, d, f: t <= (d | f)
both("w3d1-2-0", T(never_or(lambda t, d, f: not t - (d & f), sub), never_or(lambda t, d, f: not (d & f) - t, sub),
                   never_or(lambda t, d, f: not t - (d | f), sub), never_or(lambda t, d, f: not (d | f) - t, sub)))


def dependents(q):
    ok = [True] * 4
    for _ in range(400):
        emp = {i: R.randint(20, 40) for i in range(3)}
        dep = [(i, R.randint(15, 45)) for i in range(3) for _ in range(R.randint(1, 2))]
        got = {i for i in emp} - {i for i, a in dep if emp[i] <= a}
        al = [a for _, a in dep]
        want = [{i for i in emp if any(emp[i] > a for a in al)}, {i for i in emp if all(emp[i] > a for a in al)},
                {i for i in emp if any(emp[i] > a for j, a in dep if j == i)}, {i for i in emp if all(emp[i] > a for j, a in dep if j == i)}]
        ok = [o and w == got for o, w in zip(ok, want)]
    return T(*ok)(q)


both("w3d1-2-1", dependents)
P_, Q_, R_ = {2, 4, 6, 8}, {4, 8, 10}, {2, 6, 8}
both("w3d1-2-2", T(not P_ - (Q_ & R_), not (Q_ | R_) - P_, not P_ - Q_, not P_ - (Q_ | R_)))
both("w3d1-2-3", lambda q: len({F(x) for x in range(1, 6)} - {r[0] for n in ("Day", "Night") for r in rels(q)[n][1]}))
inj = lambda i, m: i <= m
both("w3d1-2-4", T(never_or(lambda i, m: not i - m, inj, 2), never_or(lambda i, m: not m - i, inj, 2), False, never_or(lambda i, m: not i & m, inj, 2)))
both("w3d1-2-5",
     T(always(lambda a, b, c: imp(not a - (b | c), not a - (b & c))), always(lambda a, b, c: imp(not a - (b & c), not a - (b | c))),
       always(lambda a, b, c: imp(not (b | c) - a, b <= a)), always(lambda a, b, c: imp(not a - b, not b - a))),
     T(always(lambda a, b, c: imp(not (a | b) - c, not a - c)), always(lambda a, b, c: imp(not a - c, not (a | b) - c)),
       always(lambda a, b, c: imp(not a - (b & c), not a - b)), always(lambda a, b, c: imp(not a - b, not a - (b & c)))))
squeeze = lambda p: 1 * (10 ** 6) * (1e-6) ** p < 1e-2      # n steps of size 1/n, each at most (1/n)^p: the sum goes to 0
both("w3d1-3-0", lambda q: 0 if squeeze(2) else None)
both("w3d1-3-1", lambda q: round(3 / exp(0) + 0))
both("w3d1-3-2", lambda q: round((sqrt(9 - 4e-12) + sqrt(9 + 1e-12)) / 2, 6))
both("w3d1-3-3", T(False, near(1, .75), near(1 - 1e-12 / 4, 1 + 1e-12 / 2, 1e-9), False))
both("w3d1-3-4", lambda q: -7 if squeeze(1.5) else None)
both("w3d1-3-5", T(squeeze(2), squeeze(1), squeeze(.5), squeeze(3)))
both("w3d1-4-0", T(False, orthon([(cos(1), sin(1)), (-sin(1), cos(1))]) and orthon([(1, 0), (0, 1)]), not indep([(1, 0), (1, 1)]) or orthon([(1, 0), (1, 1)]),
                   indep([(.6, .8), (-.8, .6)])))
both("w3d1-4-1", T(True, False, False, False))
both("w3d1-4-2", V(indep_ := lambda v: len(v) <= len(v[0]) and indep(v)))
both("w3d1-4-3", turned(30), turned(60))
both("w3d1-4-4", V(orthon))
both("w3d1-4-5", T(orthon([(5 / 13, 12 / 13), (-12 / 13, 5 / 13)]), False, False, rank([(5, 12), (-12, 5)]) < 2))
both("w3d1-4-6", V(lambda v: orthog(v) and not orthon(v)))
both("w3d1-4-7", lambda q: next(k / 1000 for k in range(1, 2000) if near(dot((k / 1000, .6), (.6, -.8)), 0) and near(k * k / 1e6 + .36, 1)))
both("w3d1-4-8", V(lambda v: orthon(v) and any(near(a[0], a[1]) for a in v)))
both("w3d1-4-9", dot((1, 2, 2), (3, 3, 3)) / 3)
QM = [(1 / 3, 2 / 3, 2 / 3), (2 / 3, 1 / 3, -2 / 3), (2 / 3, -2 / 3, 1 / 3)]      # columns
inv_is = lambda M: all(near(dot(M[i], QM[j]), float(i == j)) for i in range(3) for j in range(3))      # rows of M times Q = I
rows_of = [tuple(c[i] for c in QM) for i in range(3)]
both("w3d1-4-10", T(False if not inv_is([(0, 1, 0), (0, 0, 1), (1, 0, 0)]) else True, False, inv_is([tuple(3 * x for x in c) for c in QM]), inv_is(QM)))
both("w3d1-4-11", T(orthon([(1, 0), (1, 0)]), rank(QM) < 3, rank(QM) == 3, rank(QM) == 3),
     T(near(dot((.6, .8), tuple(3 * a - 2 * b for a, b in zip((.6, .8), (-.8, .6)))), 3), orthon([(1, 0), (-1, 0)]) or orthon([(1, 0), (1, 0)]), indep([(.6, .8), (-.8, .6)]), False))
both("w3d1-4-12", sqrt(4 + 1 + 4))
circle = lambda u: sum(orthon([u, w]) for w in {(-u[1], u[0]), (u[1], -u[0]), u, (-u[0], -u[1]), (1, 0), (0, 1)})
both("w3d1-4-13", circle((.8, .6)), sum(orthon([(1, 0, 0), (0, .6, .8), (0, s * -.8, s * .6)]) for s in (1, -1)))
both("w3d1-4-14", V(orthon))
both("w3d1-4-15", turned(45))
both("w3d1-4-16", T(False, False, False, all(orthon([(cos(a), sin(a), 0), (-sin(a), cos(a), 0), (0, 0, 1)]) for a in range(50))))
both("w3d1-4-17", T(False, 5 > 4, False, False))
both("w3d1-4-18", V(indep_), V(indep_))
both("w3d1-4-19", T(True, indep([(1, 0), (0, 0)]), orthog([(1, 0), (1, 1)]), indep([(1, 0), (-1, 0)])),
     T(indep([(1, 0), (0, 0)]), rank(QM) == 3, orthon([(1, 0, 0), (1, 1, 0), (1, 1, 1)]), orthog([(1, 0), (.6, .8)])))
both("w3d1-4-20", rank([[int(i == j) for j in range(5)] for i in range(5)]), 3 - rank([(1, 1, 1)]))

# ---- Day 2
zs = lambda pat, x: (lambda q: zlist(q, pat)(x))
both("w3d2-1-0", C((106000 - 96000) / 21000))
both("w3d2-1-1", C((50 * 12 + 18) / 51))
devs = lambda q: tuple(x - sum(v) / len(v) for v in [nums(q, r"values are (.*?)\. Their")] for x in v)
both("w3d2-1-2", N(devs), N(devs))
both("w3d2-1-3", T(*(near(x, 1) for x in (-1, 1, 5)), False), T(near(3, -3), False, near(-13, -3), near(-3, -(-5 + 1 + 7))))
both("w3d2-1-4", C(zs(r"attribute are (.*?)\. Using", 100)), C(zs(r"attribute are (.*?)\. Using", 60)))
both("w3d2-1-5", lambda q: minmax(q, 52), lambda q: minmax(q, 53))


def two_subjects(q):
    v = [[float(x) for x in t] for t in re.findall(r"(\d+) in \w+ \(class mean (\d+), standard deviation (\d+)\)", q["stem"])]
    z = [(a - m) / s for a, m, s in v]
    names = re.findall(r"\d+ in (\w+) \(", q["stem"])
    assert not near(*z)
    win = names[z.index(max(z))]
    return "".join(l for l, t in q["opts"] if t.startswith(win))


both("w3d2-1-6", two_subjects, two_subjects)
both("w3d2-1-7", lambda q: T(meanstd(q, 45) == 1, meanstd(q, 60) == 2, True, False)(q),
     lambda q: T(meanstd(q, 38) == 2, meanstd(q, 28) == -.5, False, False)(q))


def owners(q):
    rnd, ok = random.Random(3), [True] * 3
    for _ in range(300):
        car = {s: (rnd.choice("mn"), rnd.choice(("red", "blue"))) for s in range(4)}
        mk = {"m": rnd.choice(("ABC", "X")), "n": rnd.choice(("ABC", "X"))}
        own = {(rnd.choice("PQR"), rnd.randrange(4)) for _ in range(4)}
        got = {o for o, s in own if car[s][1] == "red" and mk[car[s][0]] == "ABC"}
        red, abc = ({o for o, s in own if car[s][1] == "red"}, {o for o, s in own if mk[car[s][0]] == "ABC"})
        two = {o for o in got if sum(p == o for p, _ in own) > 1}
        ok = [ok[0] and got == red | abc, ok[1] and got == two, ok[2] and got == {o for o, s in own if car[s][1] == "red" and mk[car[s][0]] == "ABC"}]
    return T(*ok, False)(q)


both("w3d2-2-0", owners)


def calculus(conds, want):
    def rule(q):
        rnd, ok = random.Random(5), [True] * len(conds)
        for _ in range(500):
            r = {(rnd.randrange(4), rnd.randrange(4)) for _ in range(4)}
            s = {(rnd.randrange(4), rnd.randrange(4)) for _ in range(3)}
            w = {u for u, v in r if want(u, v, s)}
            ok = [o and w == c(r, s) for o, c in zip(ok, conds)]
        return T(*ok)(q)
    return rule


both("w3d2-2-1", calculus([lambda r, s: {p for p, _ in r for x, _ in s if p == x}, lambda r, s: {p for p, k in r for x, _ in s if x == k},
                           lambda r, s: {p for p, _ in r for _, y in s if p == y}, lambda r, s: {p for p, k in r for _, y in s if y == k}],
                          lambda u, v, s: any(v == x for x, _ in s)))


def employees(n=300, seed=11):
    rnd = random.Random(seed)
    for _ in range(n):
        e = [dict(p=p, city=rnd.choice(("Pune", "Goa"))) for p in "ABCD"]
        w = [dict(p=p, co=rnd.choice(("FBC", "SBC")), sal=rnd.choice((5, 15))) for p in "ABCD" if rnd.random() < .8]
        c = [dict(co=k, city=rnd.choice(("Pune", "Goa"))) for k in ("FBC", "SBC")]
        yield e, w, c


def agree(want, *exprs):
    """Each option expression gives the wanted set on every random database."""
    def rule(q):
        ok = [True] * len(exprs)
        for db in employees():
            w = want(*db)
            ok = [o and x(*db) == w for o, x in zip(ok, exprs)]
        return T(*ok)(q)
    return rule


names = lambda rows, k="p": {r[k] for r in rows}
prod = lambda a, b: [(x, y) for x in a for y in b]
same_city = lambda e, w, c: {x["p"] for x in e for y in w for z in c if x["p"] == y["p"] and y["co"] == z["co"] and x["city"] == z["city"]}
both("w3d2-2-2", agree(same_city, lambda e, w, c: names(join(e, w)), lambda e, w, c: {x["p"] for x, _ in prod(e, c)}, lambda e, w, c: names(join(w, c)),
                       lambda e, w, c: names(join(join(e, w), c))),
     agree(same_city, lambda e, w, c: names(join(e, w)), lambda e, w, c: names(join(join(e, w), c)), lambda e, w, c: names(join(w, c)), lambda e, w, c: {x["p"] for x, _ in prod(e, c)}))
sel = lambda rows, **k: [r for r in rows if all(r[a] == b for a, b in k.items())]
pune_fbc = lambda e, w, c: {x["p"] for x in e for y in w if x["p"] == y["p"] and x["city"] == "Pune" and y["co"] == "FBC"}
both("w3d2-2-3", agree(pune_fbc, lambda e, w, c: names(sel(e, city="Pune")) | names(sel(w, co="FBC")), lambda e, w, c: names(join(sel(e, city="Pune"), sel(w, co="FBC"))),
                       lambda e, w, c: names(sel(join(e, w), city="Pune", co="FBC")), lambda e, w, c: "not valid"),
     agree(pune_fbc, lambda e, w, c: names(sel(join(e, w), city="Pune", co="FBC")), lambda e, w, c: names([r for r in join(e, w) if r["city"] == "Pune" or r["co"] == "FBC"]),
           lambda e, w, c: names(join(sel(e, city="Pune"), sel(w, co="FBC"))), lambda e, w, c: "not valid"))


def works_for(q):
    d = rels(q)
    co = re.search(r"company=\\text\{“(\w+)”\}\\wedge salary>10000", q["stem"])[1]
    return len(proj(join(dicts(d["employee"]), [r for r in dicts(d["works"]) if r["company"] == co and r["salary"] > 10000]), "person", "city"))


both("w3d2-2-4", works_for, works_for)
both("w3d2-2-5", agree(lambda e, w, c: {r["co"] for r in w if r["sal"] > 10}, lambda e, w, c: {k for k in names(w, "co") if all(r["sal"] > 10 for r in w if r["co"] == k)},
                       lambda e, w, c: {k for k in names(w, "co") if any(r["sal"] > 10 for r in w if r["co"] == k)}, lambda e, w, c: "people", lambda e, w, c: "number"),
     agree(lambda e, w, c: {r["co"] for r in w if r["sal"] < 10}, lambda e, w, c: "people", lambda e, w, c: {k for k in names(w, "co") if all(r["sal"] < 10 for r in w if r["co"] == k)},
           lambda e, w, c: "number", lambda e, w, c: {k for k in names(w, "co") if any(r["sal"] < 10 for r in w if r["co"] == k)}))


def india(q):
    a, b = [dicts(t) for t in rels(q).values()]
    return len(proj(join(a, sel(b, country="India")), "name"))


both("w3d2-2-6", india, india)
both("w3d2-2-7", T(False, False, True, False), T(True, False, False, False))


def join_size(q):
    (a, n), (b, m) = re.findall(r"\$\w+\(([\w, ]+)\)\$ has (\d+) (?:tuples|rows)", q["stem"])
    assert not {x.strip() for x in a.split(",")} & {x.strip() for x in b.split(",")}
    return int(n) * int(m)


both("w3d2-2-8", join_size, join_size)
pw = lambda c, a, b, right=True: (lambda x: a(x) if (x < c if right else x <= c) else b(x))
f0 = pw(-2, lambda x: -x, lambda x: x)


def fits(cands, f_of, seams):
    """Which (a, b, ..) make the function smooth at every seam."""
    return T(*[not any(corner(f_of(*c), s) for s in seams) for c in cands])


three = lambda lo, mid, hi, s: (lambda x: lo(x) if x < -s else mid(x) if x <= s else hi(x))
both("w3d2-3-0", fits([(.25, 0, 1), (.5, 0, 0), (0, 0, 0), (1, 1, -4)], lambda a, b, c: three(lambda x: -x, lambda x: a * x * x + b * x + c, lambda x: x, 2), (-2, 2)))
sets = lambda f: (lambda q: "".join(l for l, t in q["opts"] if t.strip("$") != "\\phi" and tuple(sorted(map(int, re.findall(r"-?\d+", t)))) == kinks(f)))
both("w3d2-3-1", sets(lambda x: max(x, x ** 3)))
s1, s2 = pw(2, lambda x: 3 * x, lambda x: x * x + 2), pw(3, lambda x: x * x, lambda x: 5 * x - 6)
both("w3d2-3-2", T(*(near(side(s1, 2, 1), v, 1e-4) for v in (3, 6, 4)), False), T(*(near(side(s2, 3, -1), v, 1e-4) for v in (5, 6, 9)), False))
s3, s4 = pw(1, lambda x: 2 * x, lambda x: 2 * x + 3), pw(2, lambda x: x * x, lambda x: 4 * x - 4)
both("w3d2-3-3", T(not corner(s3, 1), not corner(s3, 1), False, abs(2 * 1 - s3(1)) > 1), T(abs(2 ** 2 - s4(2)) > 1e-9, False, not corner(s4, 2), False))
line = lambda x1, y1, x2, y2: (lambda m: (m, y1 - m * x1))((y2 - y1) / (x2 - x1))
both("w3d2-3-4", sum(line(0, 1, 2, 7)), line(1, 5, 4, -1)[1])
both("w3d2-3-5", T(*[not corner(pw(0, lambda x: x * x + 3 * x + 1, lambda x, k=k: 3 * x + k), 0) for k in (0, 1, 3)], False),
     T(*[not corner(pw(0, lambda x: x ** 3 - 2 * x + 4, lambda x, k=k: k * x + 4), 0) for k in (-2, 2, 4)], False))
scan = lambda make, s, which: next(p[which] for p in product(range(-9, 10), repeat=2) if not corner(make(*p), s))
both("w3d2-3-6", scan(lambda a, b: pw(2, lambda x: a * x * x + 1, lambda x: b * x - 3, False), 2, 1), scan(lambda a, b: pw(1, lambda x: a * x * x - 2, lambda x: b * x - 5, False), 1, 1))
both("w3d2-3-7", fits([(2, 0), (.5, 1.5), (0, 2), (1, 1)], lambda a, c: three(lambda x: -2 * x, lambda x: a * x * x + c, lambda x: 2 * x, 1), (-1, 1)),
     fits([(1, 3), (4, 0), (2, 2), (0, 4)], lambda a, c: three(lambda x: -4 * x, lambda x: a * x * x + c, lambda x: 4 * x, 1), (-1, 1)))
FB = {n: bsmax(n) for n in range(0, 40)}
both("w3d2-4-0", T(all(FB[n] == FB[n // 2] + 1 for n in range(1, 40)), all(FB[n] == FB[n // 2] + FB[(n + 1) // 2] for n in range(2, 40)), all(FB[n] == FB[n // 2] for n in range(2, 40)),
                   all(FB[n] == FB[n - 1] + 1 for n in range(2, 40))))
both("w3d2-4-1", T(False, all(FB[n] == FB[n // 2] for n in range(2, 40)), all(FB[n] == FB[n - 1] + 1 for n in range(2, 40)), all(FB[n] == FB[n // 2] + 1 for n in range(1, 40))))
both("w3d2-4-2", N(bsmax(100)), N(bsmax(500)))
both("w3d2-4-3", bs_list, bs_list)
POW = [2 ** k for k in range(1, 9)]
rec = lambda add, *forms: T(*[all(T2(add, 0, n) == f(n) for n in POW) for f in forms])
both("w3d2-4-4", rec(lambda n: 1, lambda n: n - 1, log2, lambda n: n * log2(n), lambda n: 2 * n), rec(lambda n: n, lambda n: n - 1, lambda n: 2 * n, log2, lambda n: n * log2(n)))
steps = lambda m, k: 0 if m == 0 else steps(m // k, k) + 1
both("w3d2-4-5", next(m for m in range(1, 999) if steps(m, 2) == 8), next(m for m in range(1, 999) if steps(m, 3) == 5))


# ---- Day 3
def fk_ops(*ops):
    """Truth value: the operation can break 'every value of s.fk is a key of r', on a database where it holds."""
    can = {"ins r": False, "del s": False, "ins s": True, "del r": True, "upd s": True, "upd r": True}
    # shown on r = {1, 2}, s = [1]
    r, s = {1, 2}, [1]
    ok = lambda r, s: set(s) <= r
    seen = {"ins r": not ok(r | {3}, s), "del s": not ok(r, []), "ins s": not ok(r, s + [9]), "del r": not ok(r - {1}, s), "upd s": not ok(r, [9]), "upd r": not ok((r - {1}) | {7}, s)}
    assert seen == can
    return [can[o] for o in ops]


both("w3d3-1-0", T(*[not x for x in fk_ops("ins r", "del s", "del r", "ins s")]))


def cascade_set(q):
    rows = rels(q)["T"][1]
    gone = {F(2)}
    while True:
        more = {r[0] for r in rows if r[1] in gone} - gone
        if not more:
            break
        gone |= more
    want = {tuple(map(int, r)) for r in rows if r[0] in gone and r[0] != 2}
    return "".join(l for l, t in q["opts"] if {tuple(map(int, p)) for p in re.findall(r"\((\d+), (\d+)\)", t)} == want)


both("w3d3-1-1", cascade_set)
both("w3d3-1-2", T(*fk_ops("del s", "ins s", "del r", "upd s")), T(*fk_ops("ins r", "upd r", "del s", "del r")))


def rejected(q):
    keyset = set(re.search(r"holds ((?:\w\d(?:, )?)+), and", q["stem"])[1].split(", "))
    s = {r[1] for r in next(iter(rels(q).values()))[1]}
    n = 0
    for op in q["stem"].split("on its own: ")[1].split(";"):
        ins, dl = re.search(r"insert \(\w+, (\w+)\)", op), re.search(r"delete (\w+) from", op)
        n += (ins[1] not in keyset) if ins else (dl[1] in s)
    return n


both("w3d3-1-3", rejected, rejected)
free_one = lambda q: "".join(l for l, t in q["opts"] if any(re.search(r"\b%s$" % x, t) for x in map(str, free_rows(q))))
both("w3d3-1-4", free_one, free_one)
both("w3d3-1-5", lambda q: cascade(dict(stem=q["stem"].replace("rows are", "rows are")), 4), lambda q: cascade(q, 1))


def loans(q):
    d = rels(q)
    j = join(dicts(d["Loan"]), dicts(d["Borrower"]))
    return len(quotient({(r["customer_name"], r["branch_name"]) for r in j}, {r["branch_name"] for r in dicts(d["Loan"])}))


both("w3d3-2-0", loans)


def women(q):
    ok, rnd = [True] * 3, random.Random(9)
    n = 0
    while n < 300:
        sex = {s: "f" if s < 3 else "m" for s in range(5)}
        en = {(s, c) for s in sex for c in "xy" if rnd.random() < .6}
        cs = {c for _, c in en}
        if any(not {s for s, d in en if d == c and sex[s] == g} for c in cs for g in "fm") or not cs:
            continue
        n += 1
        fem = {s for s in sex if sex[s] == "f"}
        got = {c for s in fem for c in cs if (s, c) not in en}
        took = lambda c: {s for s, d in en if d == c and sex[s] == "f"}
        want = [{c for c in cs if took(c) == fem}, {c for c in cs if took(c) < fem}, {c for c in cs if not took(c)}]
        ok = [o and got == w for o, w in zip(ok, want)]
    return T(*ok, False)(q)


both("w3d3-2-1", women)
the = lambda f: (lambda q: "".join(l for l, t in q["opts"] if set(re.findall(r"[A-Z]\w*", t.replace("only", ""))) == set(f(q))))
both("w3d3-2-2", the(div("Took", "Core")), the(div("Owns", "Needed")))


def missing(need):
    def f(q):
        h = pairs(q, "Has")
        left = {(a, v) for a in {x for x, _ in h} for v in need} - h
        return "".join(l for l, t in q["opts"] if {tuple(p.split(", ")) for p in re.findall(r"\(([^()]*)\)", t)} == left)
    return f


both("w3d3-2-3", missing({"C", "Java"}), missing({"SQL", "R"}))
both("w3d3-2-4", size(div("Holds", "Branch", "Pune")), size(div("Buys", "Shop", "North")))
both("w3d3-2-5", the(div("Supplies", "Part", "blue")), the(div("Speaks", "Lang", "A")))
gap = lambda s: (lambda q: len({(a, v) for a in {x for x, _ in pairs(q, "r")} for v in s} - pairs(q, "r")))
both("w3d3-2-6", gap("xy"), gap("xyz"))
both("w3d3-2-7", size(div("Exam", "Paper", "even")), size(div("Visited", "City", "KL")))


def checklist_change(add):
    """What happens to the quotient when a value nobody has is added to s (add), or when a value is removed from s."""
    rnd, res = random.Random(4), set()
    for _ in range(600):
        r = {(a, v) for a in "ABC" for v in "xyz" if rnd.random() < .7}
        s = set(rnd.sample("xyz", 2))
        q0 = set(quotient(r, s))
        q1 = set(quotient(r, s | {"new"})) if add else set(quotient(r, set(sorted(s)[1:])))
        res.add("same" if q1 == q0 else "empty" if not q1 else "gain" if q1 > q0 else "lose" if q1 < q0 else "other")
    return res


CH1, CH2 = checklist_change(True), checklist_change(False)
both("w3d3-2-8", T(CH1 == {"same"}, "gain" in CH1, False, CH1 <= {"same", "empty"} and "empty" in CH1),
     T(CH2 == {"same", "gain"}, CH2 == {"empty"}, "lose" in CH2 or "empty" in CH2, CH2 == {"same"}))


def div_laws():
    rnd = random.Random(8)
    law = dict(lack=False, add_s=True, add_r=True, times=True, rem_r=False, all_=True)
    for _ in range(800):
        r = {(a, v) for a in "ABC" for v in "xyz" if rnd.random() < .7}
        s = set(rnd.sample("xyz", 2))
        k = set(quotient(r, s))
        law["lack"] |= any((a, v) not in r for a in k for v in s)
        law["add_s"] &= set(quotient(r, {"x", "y", "z"})) <= k
        law["add_r"] &= k <= set(quotient(r | {(rnd.choice("ABC"), rnd.choice("xyz"))}, s))
        law["times"] &= {(a, v) for a in k for v in s} <= r
        if r:
            law["rem_r"] |= not set(quotient(r - {sorted(r)[0]}, s)) <= k
        law["all_"] &= {a for a, _ in r} <= k
    return law


DL = div_laws()
both("w3d3-2-9", T(DL["lack"], DL["add_s"], DL["add_r"], True), T(DL["add_s"], DL["rem_r"], DL["times"], DL["all_"]))
both("w3d3-2-10", size(div("Takes", "Course", "AI")), lambda q: len(quotient(pairs(q, "Reads"), {r[0] for r in rels(q)["Book"][1] if r[1] == "poem"} | {"B4"})))
fg = lambda x: abs(x - 2)
gg = lambda x: x * x + x + 2
SM = lambda *fs: [not corner(f, 0) for f in fs]
both("w3d3-3-0", T(*SM(lambda x: fg(x) + gg(x), lambda x: fg(x) * gg(x), lambda x: fg(x) / gg(x), lambda x: fg(gg(x)) + gg(fg(x)))))
s5 = lambda x: (abs(x) / 2 - x) * (x - abs(x) / 2)
A5 = an(s5)
d5 = lambda x: -x / 2 if x >= 0 else -9 * x / 2
both("w3d3-3-1", T(bool(A5["maxs"]), bool(A5["mins"]), abs(d5(1e-9) - d5(-1e-9)) < 1e-6 and near(deriv(s5, 1), d5(1), 1e-6) and near(deriv(s5, -1), d5(-1), 1e-6), corner(d5, 0)))
get = lambda q, name: float(re.search(re.escape(name) + r"=(-?\d+)", q["stem"])[1])
prodrule = lambda c: (lambda q: get(q, "u'(%d)" % c) * get(q, "v(%d)" % c) + get(q, "u(%d)" % c) * get(q, "v'(%d)" % c))
both("w3d3-3-2", prodrule(2), prodrule(1))


def chain(x0):
    def f(q):
        t = {r["x"]: r for r in dicts(rels(q)["T"])}
        r = t[F(x0)]
        return t[r["g(x)"]]["f'(x)"] * r["g'(x)"]
    return f


both("w3d3-3-3", chain(1), chain(0))
x1 = lambda x: x
both("w3d3-3-4", T(corner(lambda x: 1 / x, 0) is False, not corner(lambda x: x * sin(x), 0), not corner(lambda x: x + x * x, 0), not corner(abs, 0)),
     T(not corner(lambda x: (x - 1) / (x + 1), 1), not corner(lambda x: abs(x - 1), 1), not corner(lambda x: abs(x + 1), 1), not corner(lambda x: abs((x + 1) - 2), 1)))
compo = lambda a, b, c: [not corner(lambda x: a(b(x)), c), not corner(lambda x: b(a(x)), c), not corner(lambda x: a(b(x)) + b(a(x)), c)]
C1, C2 = compo(lambda x: abs(x - 1), lambda x: x + 1, 0), compo(lambda x: abs(x - 3), lambda x: 2 * x + 1, 1)
both("w3d3-3-5", T(*C1, not any(C1)), T(C2[2], C2[1], C2[0], not any(C2)))
both("w3d3-4-0", N(pi * 16))
both("w3d3-4-1", T(rank([(1, -1, 0), (1, 0, -1)]) == 2 == 3 - rank([(1, 1, 1)]) and sum((1, -1, 0)) == sum((1, 0, -1)) == 0, False, not subspace(lambda p: near(sum(p), 0)), False))
both("w3d3-4-2", T(subspace(lambda p: p[2] == 1), subspace(lambda p: p[0] + 2 * p[1] == 0), subspace(lambda p: p[0] * p[1] == 0), subspace(lambda p: p[0] == p[1] == p[2])),
     T(subspace(lambda p: p[0] == p[1] == 0), subspace(lambda p: p[0] >= 0), subspace(lambda p: sum(p) == 2), subspace(lambda p: 3 * p[0] - p[2] == 0)))
both("w3d3-4-3", sqrt(25 - (3 - 0) ** 2), sqrt(100 - (-3 - 3) ** 2))
both("w3d3-4-4", N(25 * pi), N(49 * pi))
both("w3d3-4-5", 2 * sqrt(36), 2 * sqrt(6.25))


# ---- Day 4
def nested(q):
    d = rels(q)
    x, y, z = (dicts(d[n]) for n in "XYZ")
    a = [r for r in join(x, y) if r["Q"] == "Q3" or r["R"] == "R2"]
    b = [r for r in join(y, z) if r["S"] > 1]
    out = {(r["P"], r["R"], str(r["S"])) for r in proj(join(a, b), "P", "R", "S")}
    return "".join(l for l, t in q["opts"] if {tuple(p.split(", ")) for p in re.findall(r"\(([^()]*)\)", t)} == out)


both("w3d4-1-0", nested)


def theta(q):
    d = rels(q)
    ab = uniq(dicts(d["A"]) + dicts(d["B"]))
    n = sum(r["Id"] > 40 or c["Id"] < 15 for r in ab for c in dicts(d["C"]))
    return N(n)(q)


both("w3d4-1-1", theta)


def triple(key):
    def f(q):
        a, b, c = [dicts(t) for t in rels(q).values()]
        ids_ = {str(r[key]) for r in join(join(a, b), c)}
        return "".join(l for l, t in q["opts"] if set(re.findall(r"\b(?:[SU]\d|[m-oxyz])\b(?! row)", t.replace("rows", "").replace("row", ""))) == ids_)
    return f


both("w3d4-1-2", triple("sid"), triple("pid"))


def nulls(cond):
    def f(q):
        a, b = [dicts(t) for t in rels(q).values()]
        rows = {tuple(str(v) if v is not None else "NULL" for v in r.values()) for r in join(a, b) if cond(r) is True}
        return "".join(l for l, t in q["opts"] if tuple(x.strip() for x in t.strip("()").split(",")) in rows)
    return f


both("w3d4-1-3", nulls(lambda r: tern_or(cmp(r["C"], lambda c: c > 6), r["A"] == 2)), nulls(lambda r: tern_or(cmp(r["C"], lambda c: c < 5), r["A"] < 3)))


def mnt(q):
    m, n, t = [dicts(x) for x in rels(q).values()]
    return len(proj(join([r for r in join(m, n) if r["b"] > 5], t), "a", "b"))


both("w3d4-1-4", mnt, mnt)
both("w3d4-1-5", triple("r"), triple("r"))
POS = [lambda x: x * x, lambda x: x ** 3 - 3 * x + 2 - 0, lambda x: x ** 4 - 2 * x * x]
cub = an(lambda x: x ** 3 - 3 * x)
both("w3d4-2-0", T(at(cub["mins"], 1), cub["gmin"] is not None, at(cub["maxs"], 1), cub["gmax"] is not None))
a21 = an(lambda x: x ** 3 + 15 * x * x - 33 * x - 36)
both("w3d4-2-1", T(not a21["maxs"], bool(a21["maxs"]), not a21["mins"], bool(a21["mins"])))
a22t = an(lambda x: 2 * x ** 3 - 24 * x)
both("w3d4-2-2", T(is_val(cub["gmin"], -2), cub["gmin"] is None, False, is_val(cub["gmin"], -2)), T(a22t["gmin"] is None, is_val(a22t["gmin"], -32), at(a22t["mins"], -2), not a22t["maxs"]))
summin = lambda f: (lambda q: round(sum(v for _, v in an(f)["mins"]), 5))
both("w3d4-2-3", N(summin(lambda x: x ** 4 - 8 * x * x)), N(summin(lambda x: x ** 4 - 50 * x * x)))
w1, w2 = an(lambda x: x ** 4 - 2 * x * x), an(lambda x: x ** 4 - 8 * x * x + 1)
both("w3d4-2-4", T(at(w1["mins"], -1) and at(w1["mins"], 1) and len(w1["mins"]) == 2, v_at(w1["mins"], -1, -1), is_val(w1["gmin"], -2), at(w1["maxs"], 0)),
     T(is_val(w2["gmin"], -30), at(w2["maxs"], 0), at(w2["mins"], -2) and at(w2["mins"], 2) and len(w2["mins"]) == 2, v_at(w2["mins"], -15, -15)))
q5, q5t = an(lambda x: 3 * x ** 4 - 4 * x ** 3), an(lambda x: x ** 4 + 4 * x ** 3)
both("w3d4-2-5", T(at(q5["maxs"], 0), is_val(q5["gmin"], -1) and at(q5["mins"], 1), 36 * 0 - 24 * 0 == 0, is_val(q5["gmin"], -1)),
     T(at(q5t["mins"], -3) and is_val(q5t["gmin"], -27), at(q5t["mins"], 0), is_val(q5t["gmin"], -27), 12 * 0 + 24 * 0 == 0))


def kind(f, x):
    a = an(f)
    lo, hi = at(a["mins"], x), at(a["maxs"], x)
    return ("gmin" if a["gmin"] is not None and is_val(a["gmin"], f(x)) else "min") if lo else ("gmax" if a["gmax"] is not None and is_val(a["gmax"], f(x)) else "max") if hi else "none"


def K(f, x, *names_):
    k = kind(f, x)
    return T(*[k in n.split("|") for n in names_])


both("w3d4-2-6", K(lambda x: 6 * x * x - x ** 3, 4, "gmax", "max", "min|gmin", "none"), K(lambda x: x ** 3 - 9 * x * x, 0, "gmax", "min|gmin", "max", "none"))
both("w3d4-2-7", an(lambda x: 8 * x ** 3 - 3 * x ** 4)["gmax"], an(lambda x: 32 * x - x ** 4)["gmax"])
neg = an(lambda x: -(x ** 3) + 3 * x)        # local maximum at 1, f'(1)=0, f''(1)<0
both("w3d4-2-8", T(at(neg["maxs"], 1), neg["gmax"] is not None, at(neg["maxs"], 1), all(deriv(lambda x: -(x ** 3) + 3 * x, x) > 0 for x in (-5.0, -2.0, 0.0))),
     T(cub["gmin"] is not None, at(cub["mins"], 1), deriv(lambda x: x ** 3 - 3 * x, 1.001) > 0, len(w1["mins"]) == 1))
both("w3d4-2-9", summin(lambda x: x ** 4 - 8 * x * x + 3), summin(lambda x: x ** 4 - 2 * x * x + 5))
locmin = lambda f: (lambda v: (lambda q: "".join(l for l, t in q["opts"] if " and " not in t and near(texval(t), v, 1e-6))))(round(an(f)["mins"][0][1], 5))
both("w3d4-2-10", locmin(lambda x: x ** 4 - 18 * x * x), locmin(lambda x: x ** 4 - 32 * x * x))
gapv = lambda f: (lambda a: round(a["maxs"][0][1] - a["mins"][0][1], 5))(an(f))
both("w3d4-2-11", gapv(lambda x: x ** 3 - 6 * x * x + 9 * x + 1), gapv(lambda x: x ** 3 - 3 * x * x - 9 * x + 2))
s12, s12t = an(lambda x: (x * x - 4) ** 2), an(lambda x: (x * x - 1) ** 2 + 3)
both("w3d4-2-12", T(at(s12["mins"], -2) and at(s12["mins"], 2) and len(s12["mins"]) == 2, v_at(s12["mins"], 0, 0), v_at(s12["maxs"], 0), is_val(s12["gmin"], -2)),
     T(v_at(s12t["mins"], 0, 0), v_at(s12t["maxs"], 4), is_val(s12t["gmin"], 3), at(s12t["maxs"], 4)))
second = lambda f, x, h=1e-3: (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2
flat = lambda f, x, where: abs(deriv(f, x)) < 1e-4 and abs(second(f, x)) < 1e-2 and at(an(f, -4.0, 4.0)[where], x)
both("w3d4-2-13", T(*[flat(f, 0, "mins") for f in (lambda x: x ** 3, lambda x: -x ** 4, lambda x: x ** 3 + x, lambda x: x ** 4)]),
     T(*[flat(f, 1, "maxs") for f in (lambda x: (x - 1) ** 3, lambda x: -(x - 1) ** 4, lambda x: (x - 1) ** 4, lambda x: -(x - 1) ** 2)]))
both("w3d4-2-14", K(lambda x: 2 * x ** 3 - 6 * x + 5, 1, "gmin", "max", "min", "none"), K(lambda x: x ** 3 - 27 * x, -3, "max", "gmax", "min", "none"))
both("w3d4-2-15", K(lambda x: x ** 4 - 4 * x + 1, 1, "gmin", "min", "max|gmax", "none"), K(lambda x: 4 * x - x ** 4, 1, "max", "min|gmin", "none", "gmax"))
both("w3d4-2-16", float(on(lambda x: x ** 3 - 3 * x, -3, 3)[0]), float(on(lambda x: x ** 3 - 12 * x, -3, 5)[1]))
c17, c17t = an(lambda x: x ** 3 - 3 * x * x), an(lambda x: 3 * x * x - x ** 3)
both("w3d4-2-17", T(at(c17["mins"], 2), c17["gmin"] is not None, v_at(c17["maxs"], 0), c17["gmax"] is None), T(at(c17t["mins"], 0), v_at(c17t["maxs"], 4), c17t["gmax"] is not None, c17t["gmin"] is None))
EVERY = lambda test: all(test(a) for a in convex_an())
stat = lambda a: len(a["mins"]) + len(a["maxs"])
both("w3d4-3-0", T(EVERY(lambda a: a["mins"]), EVERY(lambda a: stat(a) <= 1), EVERY(lambda a: len(a["mins"]) <= 1), EVERY(lambda a: len(a["mins"]) <= 1)))
both("w3d4-3-1", T(*(p == (on(lambda x: -x * x, -1, 1)[0] == -1) and q_ == EVERY(lambda a: a["gmin"] is not None) for p, q_ in ((1, 1), (1, 0), (0, 1), (0, 0)))))
below = lambda h: (lambda q: "".join(l for l, t in q["opts"] if texval(t) < h))
both("w3d4-3-2", below(2), below(7))
zeros = {sum((g(a) < 0) != (g(a + .5) < 0) for a in [k / 2 + .1 for k in range(-40, 40)]) for g in (lambda x: x, exp, lambda x: -exp(-x), lambda x: x ** 3 + 5)}
both("w3d4-3-3", T(zeros == {1}, 0 not in zeros, len(zeros) > 2, zeros == {0, 1}), T({stat(a) for a in convex_an()} == {0, 1}, {stat(a) for a in convex_an()} == {1}, False, max(stat(a) for a in convex_an()) > 1))
weak = lambda *fs: T(*[convex(f, GRID) and not convex(f, GRID, True) for f in fs])
both("w3d4-3-4", weak(lambda x: x ** 4, lambda x: exp(-x), lambda x: x * x + 1, lambda x: 2 * x - 5), weak(lambda x: exp(x) + x, lambda x: abs(x - 3 + 1), lambda x: 3 * x * x - x, lambda x: x ** 4 + 1))
both("w3d4-3-5", T(all(deriv(f, a) < deriv(f, a + 1) for f in CONVEX for a in range(-5, 5)), EVERY(lambda a: stat(a) == 1), EVERY(lambda a: len(a["mins"]) <= 1), all(f(-30) > -100 and f(30) > -100 for f in CONVEX + [lambda x: exp(x) + 1e3 * x])),
     T(EVERY(lambda a: a["gmin"] is not None), all(convex(f, GRID, True) for f in CONVEX), EVERY(lambda a: not a["maxs"]), all(deriv(f, -1) > 0 for f in CONVEX)))
e6, e6t = an(lambda x: exp(x) - 2 * x, -30.0, 30.0), an(lambda x: exp(x) - 5 * x, -30.0, 30.0)
both("w3d4-3-6", T(bool(e6["maxs"]), len(e6["mins"]) == 1, at(e6["mins"], log(2)), is_val(e6["gmin"], 2 - log(2))),
     T(is_val(e6t["gmin"], 5 - 5 * log(5)), at(e6t["mins"], 5), e6t["gmin"] is None, stat(e6t) == 1))
nomin = lambda *fs: T(*[an(f, -9.0, 9.0)["gmin"] is None and all(second(f, x) > 0 for x in (-4, -1, .5, 3)) for f in fs])
both("w3d4-3-7", nomin(lambda x: x * x - 4 * x, lambda x: x ** 4 + x * x, lambda x: exp(2 * x) + 1, lambda x: exp(x) + exp(-x)),
     nomin(lambda x: exp(-3 * x) - 2, lambda x: x * x + 6 * x, lambda x: exp(x) + exp(-x), lambda x: x ** 4 + 3 * x * x))
PG = [k / 4 for k in range(1, 30)]
i1, i2 = an(lambda x: 1 / x, .05, 60.0), an(lambda x: 1 / x ** 2, .05, 60.0)
both("w3d4-3-8", T(convex(lambda x: 1 / x, PG), i1["gmin"] is not None, stat(i1) == 0, any(second(lambda x: 1 / x, x) < 0 for x in PG)),
     T(stat(i2) > 0, convex(lambda x: 1 / x ** 2, PG), all(second(lambda x: 1 / x ** 2, x) > 0 for x in PG), i2["gmin"] is not None))
both("w3d4-3-9", T(False, True, False, False), lambda q: "".join(l for l, t in q["opts"] for a, b in [[texval(x) for x in t.split(" and ")]] if a < 0 < b))
both("w3d4-3-10", an(lambda x: x + 1 / x, .02, 60.0)["gmin"], an(lambda x: 4 * x + 9 / x, .02, 60.0)["gmin"])


def two_sides(k):
    f = lambda x: x + k / x
    r, l = an(f, .02, 60.0), an(f, -60.0, -.02)
    lowest = f(-1e-9)
    return dict(mins=r["mins"] + l["mins"], maxs=r["maxs"] + l["maxs"], gmin=None if lowest < -1e6 else 0, f=f)


g11, g11t = two_sides(1), two_sides(4)
both("w3d4-3-11", T(at(g11["mins"], 1), at(g11["maxs"], -1), g11["gmin"] is not None, second(g11["f"], -1) > 0),
     T(at(g11t["maxs"], -2), g11t["maxs"][0][1] > g11t["mins"][0][1], g11t["gmin"] is None, stat(g11t) == 1))
both("w3d4-3-12", an(lambda x: x ** 4 + x * x - 6 * x)["gmin"], an(lambda x: x ** 4 + 3 * x * x - 10 * x)["gmin"])
both("w3d4-4-0", lambda q: "".join(l for l, t in q["opts"] if texval(t) == 1 - (5 / 6) ** 100 and "5" in t))
both("w3d4-4-1", N(pr(lambda w: w.count("T") == 2, COIN, 2) / pr(lambda w: "T" in w, COIN, 2)))
both("w3d4-4-2", N(pr(lambda w: set(w) == {"H"}, COIN, 8)), N(pr(lambda w: all(x % 2 == 0 for x in w), DIE, 3)))
both("w3d4-4-3", N(pr(lambda w: not same(w), COIN, 4)), N(pr(lambda w: not same(w), COIN, 5)))
need = lambda p, c: next(m for m in range(1, 999) if 1 - (1 - p) ** m >= c)
both("w3d4-4-4", need(.05, .9), need(.2, .95))
both("w3d4-4-5", C(1 - .3 ** 4), C(1 - .4 ** 3))
e46, e46t = pr(lambda w: any(x % 2 == 0 for x in w), DIE, 2), pr(lambda w: any(x > 4 for x in w), DIE, 2)
both("w3d4-4-6", T(e46 == 1, 1 - e46 == F(1, 4), e46 == F(27, 36), e46 == F(1, 4)), T(e46t == F(2, 3), 1 - e46t == F(4, 9), e46t == F(4, 9), e46t == F(20, 36)))
both("w3d4-4-7", N(pr(lambda w: not same(w), COIN, 10)), N(pr(lambda w: not same(w), COIN, 7)))
both("w3d4-4-8", N(pr(lambda w: not same(w), DIE, 3)), N(pr(lambda w: not same(w), DIE, 4)))
both("w3d4-4-9", float(pr(lambda w: 6 in w and 1 in w, DIE, 4)), float(pr(lambda w: 6 in w and 1 in w, DIE, 3)))
PN = {n: pr(lambda w: not same(w), COIN, n) for n in range(1, 8)}
PD = {n: pr(lambda w: not same(w), DIE, n) for n in range(1, 6)}
law = lambda p, f: all(p[n] == f(n) for n in p)
both("w3d4-4-10", T(law(PN, lambda n: 1 - F(2) ** (1 - n)), law(PN, lambda n: 1 - 2 * F(1, 2 ** n)), law(PN, lambda n: 1 - F(1, 2 ** n)), PN[1] == 0),
     T(law(PD, lambda n: 1 - 6 * F(1, 6 ** n)), law(PD, lambda n: 1 - F(1, 6 ** n)), law(PD, lambda n: 1 - F(6) ** (1 - n)), PD[1] == 1))

# ---- Week 2 repair
for k_ in range(4):
    both("w2-repair-1-%d" % k_, run, run)


def astar(q):
    g = float(re.search(r"g\(P\)=(\d+)", q["stem"])[1])
    h = float(re.search(r"h\(P\)=(\d+)", q["stem"])[1])
    arrive = [float(x) for x in re.search(r"with costs (\d+ and \d+)", q["stem"])[1].split(" and ")]
    path = sum(map(int, re.findall(r"[A-Z]\((\d)\)", re.search(r"P\\to(.*?)\$", q["stem"])[1])))
    return N((min([g] + arrive) + h, float(path)))(q)


both("w2-repair-2-0", astar, astar)
both("w2-repair-2-1", ids_text, ids_text)
both("w2-repair-2-2", T(False, False, False, True), T(True, False, False, False))
both("w2-repair-2-3", ids(full_tree(2, 3), "", "111"), ids(full_tree(2, 2), "", "11"))
rain = lambda r, c, d: imp(r, c or d)
lamp = lambda l, s, f: imp(l, s and f)
both("w2-repair-3-0", T(equiv(lambda r, c, d: imp(c or d, r), rain, 3), equiv(lambda r, c, d: imp(not r, not c and not d), rain, 3), equiv(lambda r, c, d: imp(not c or not d, not r), rain, 3),
                        equiv(lambda r, c, d: imp(not c and not d, not r), rain, 3)),
     T(equiv(lambda l, s, f: imp(s and f, l), lamp, 3), equiv(lambda l, s, f: imp(not l, not s or not f), lamp, 3), equiv(lambda l, s, f: imp(not s or not f, not l), lamp, 3), equiv(lambda l, s, f: imp(s, l), lamp, 3)))
TWO = list(product(product((True, False), repeat=2), repeat=3))      # up to 3 things, each with two properties
negs = lambda f, *gs: T(*[all(g(w) == (not f(w)) for w in TWO) for g in gs])
both("w2-repair-3-1", negs(lambda w: all(imp(a, c) for a, c in w), lambda w: not any(a and c for a, c in w), lambda w: any(a and not c for a, c in w), lambda w: any(c and not a for a, c in w), lambda w: all(imp(a, not c) for a, c in w)),
     negs(lambda w: any(b and d for b, d in w), lambda w: any(b and not d for b, d in w), lambda w: all(imp(b, d) for b, d in w), lambda w: any(d and not b for b, d in w), lambda w: not any(b and d for b, d in w)))
Z, ZW = range(-8, 9), range(-20, 21)      # x from the inner range, y from the wider one
AE = lambda f: all(any(f(x, y) for y in ZW) for x in Z)
EA = lambda f: any(all(f(x, y) for x in ZW) for y in Z)
both("w2-repair-3-2", T(AE(lambda x, y: x < y), EA(lambda x, y: x < y), AE(lambda x, y: x + y == 0), EA(lambda x, y: x * y == 0)),
     T(EA(lambda x, y: x + y == x), AE(lambda x, y: x * y == 1), EA(lambda x, y: y > x), AE(lambda x, y: y == 2 * x)))
both("w2-repair-3-3", negs(lambda w: all(imp(p, q) for p, q in w), lambda w: any(p and not q for p, q in w), lambda w: all(p and not q for p, q in w), lambda w: any(not p and q for p, q in w), lambda w: any(imp(p, not q) for p, q in w)),
     negs(lambda w: any(p and q for p, q in w), lambda w: any(not p or not q for p, q in w), lambda w: all(imp(p, not q) for p, q in w), lambda w: all(not p and not q for p, q in w), lambda w: any(imp(p, not q) for p, q in w)))
both("w2-repair-4-0", N(norms((3, 0, 4), (2, 2, 2))), N(norms((5, 0, 3), (3, 4, -1))))
angle = lambda u, v: round(math.degrees(math.acos(dot(u, v) / sqrt(dot(u, u) * dot(v, v)))), 6)
both("w2-repair-4-1", angle((1, 2, 2), (2, -2, 1)), angle((1, 1, 0), (1, 0, 1)))


def crossing(a, b, c, d):
    """a + t(b-a) = c + s(d-c): the point and the weights (1-t, t)."""
    u, v, w = (b[0] - a[0], b[1] - a[1]), (d[0] - c[0], d[1] - c[1]), (c[0] - a[0], c[1] - a[1])
    det = F(u[0] * -v[1] + v[0] * u[1])
    t, s = F(w[0] * -v[1] + v[0] * w[1]) / det, F(u[0] * w[1] - u[1] * w[0]) / det
    assert 0 <= t <= 1 and 0 <= s <= 1
    p = (a[0] + t * u[0], a[1] + t * u[1])
    return lambda q: "".join(l for l, x in q["opts"] if ";" in x and near(texval(x.split(";")[0]), p) and near(texval(x.split(";")[1]), (1 - t, t)))


both("w2-repair-4-2", crossing((0, 0), (6, 3), (0, 3), (4, -1)), crossing((0, 0), (8, 4), (4, 5), (8, 1)))


def nearest_mean(m1, m2, p, *lines):
    """lines: (a, b, c, class) for a x1 + b x2 = c, in option order."""
    d = lambda x, m: (x[0] - m[0]) ** 2 + (x[1] - m[1]) ** 2
    mid, n = ((m1[0] + m2[0]) / 2, (m1[1] + m2[1]) / 2), (m2[0] - m1[0], m2[1] - m1[1])
    cls = 1 if d(p, m1) < d(p, m2) else 2
    return T(*[near(a * mid[0] + b * mid[1], c) and near(a * n[1] - b * n[0], 0) and k == cls for a, b, c, k in lines])


both("w2-repair-4-3", nearest_mean((2, 1), (2, 7), (10, 3.5), (0, 1, 4, 2), (1, 0, 2, 1), (0, 1, 4, 1), (1, 1, 6, 2)),
     nearest_mean((1, 5), (9, 5), (4.5, 40), (1, 0, 5, 1), (1, 0, 5, 2), (0, 1, 5, 2), (1, 1, 10, 2)))


def solves(m, n):
    """The kinds of answers of Mx=p seen for m x n matrices with small entries: {(kind for p, kind for q)}, per matrix."""
    rnd, seen = random.Random(2), []
    mats = [[[0] * n for _ in range(m)]] + [[[rnd.randint(-1, 1) for _ in range(n)] for _ in range(m)] for _ in range(250)]
    for M in mats:
        ks = set()
        for p in [[0] * m] + [[rnd.randint(-2, 2) for _ in range(m)] for _ in range(12)] + [[sum(r) for r in M]]:
            r0, r1 = rank(M), rank([row + [b] for row, b in zip(M, p)])
            ks.add("none" if r1 > r0 else "one" if r0 == n else "many")
        seen.append(ks)
    return seen


some = lambda m, n, *ks: any(set(ks) <= s for s in solves(m, n))
both("w2-repair-4-4", T(*[not x for x in (some(2, 3, "none", "many"), some(3, 2, "one", "none"), some(2, 2, "one"), some(2, 3, "one"))]),
     T(*[not x for x in (some(3, 3, "many"), some(4, 2, "none"), some(2, 2, "one", "many"), any(s == {"many"} for s in solves(2, 4)))]))
both("w2-repair-5-0", W("C", "candid and evasive are opposites; the opposite of lucid is obscure"), W("B", "abundant and scarce are opposites; the opposite of rigid is flexible"))
both("w2-repair-5-1", W("B", "benevolent and malevolent are opposites; the opposite of ephemeral is permanent"), W("A", "arrogant and humble are opposites; the opposite of expand is contract"))
two = lambda a, b, c: (a and b) or (b and c) or (c and a)
both("w2-repair-5-2", T(events(lambda a, b, c: a or b or c, lambda n: n == 1), events(lambda a, b, c: (a and not b and not c) or (not a and b and not c) or (not a and not b and c), lambda n: n == 1),
                        events(two, lambda n: n == 1), events(lambda a, b, c: (a or b or c) and not (a and b and c), lambda n: n == 1)),
     T(events(lambda a, b, c: not a and not b and not c, lambda n: n <= 1), events(lambda a, b, c: not a or not b or not c, lambda n: n <= 1),
       events(lambda a, b, c: (a or b or c) and not (a and b and c), lambda n: n <= 1), events(lambda a, b, c: not two(a, b, c), lambda n: n <= 1)))
atleast2 = lambda p: 3 * p * p * (1 - p) + p ** 3
both("w2-repair-5-3", atleast2(.5), atleast2(.2))
both("w2-repair-5-4", bounce(10, F(3, 5)), bounce(8, F(3, 4)))
geo = lambda r: 1 / (1 - r)
both("w2-repair-5-5", N(geo(F(1, 3))), N(geo(F(2, 5))))
both("w2-repair-5-6", F(6 * 10 - 40 + 8, 2), F(5 * 12 - 37 - 5, 2))
both("w2-repair-5-7", N(F(8 * 15 - 29, 7)), N(F(10 * 21 - 3, 9)))
both("w2-repair-5-8", distinct(range(6), 3, lambda n: n % 5 == 0), distinct(range(5), 3, lambda n: n % 2 == 0))
both("w2-repair-5-9", N(distinct((1, 2, 3, 4), 3, lambda n: n % 3 == 0)), N(distinct((2, 3, 4, 5, 6), 3, lambda n: n % 3 == 0)))

# ---- spaced
both("spaced-2-0", N(pr(lambda w: 6 in w, DIE, 3)), N(pr(lambda w: 6 in w, DIE, 4)))
both("spaced-2-1", round(1e-14 * sin(1e7), 6), round(3 + 1e-9 * cos(1e9), 6))
both("spaced-2-2", lambda q: len(quotient(pairs(q, "r"), {"x", "y"})), lambda q: len(quotient(pairs(q, "r"), {"x", "z"})))
both("spaced-2-3", scan(lambda a, b: pw(1, lambda x: x * x, lambda x: a * x + b, False), 1, 1), scan(lambda a, b: pw(1, lambda x: x ** 3, lambda x: a * x + b, False), 1, 1))
both("spaced-2-4", T(False, inv_is(QM), False, False), T(False, False, False, all(near(sqrt((3 * cos(a) - 4 * sin(a)) ** 2 + (3 * sin(a) + 4 * cos(a)) ** 2), 5) for a in range(9))))
both("spaced-2-5", T(False, False, False, at(an(lambda x: x ** 4, -4.0, 4.0)["mins"], 0) and at(an(lambda x: -x ** 4, -4.0, 4.0)["maxs"], 0) and not stat(an(lambda x: x ** 3, -4.0, 4.0))),
     T(neg["gmax"] is not None, at(neg["maxs"], 1), False, at(neg["mins"], 1)))
both("spaced-2-6", lambda q: meanstd(q, 47.5), lambda q: meanstd(q, 50))
both("spaced-2-7", 9, 20)
both("spaced-2-8", N(design(2, 0, 1)), N(design(2, 0, 0, 1)))
both("spaced-2-9", bsmax(1000), bsmax(300))
both("spaced-2-10", T(*fk_ops("ins s", "del s", "ins r", "del r")), T(*[not x for x in fk_ops("ins s", "del s", "ins r", "del r")]))
both("spaced-2-11", T(EVERY(lambda a: a["mins"]), all(f(-30) > -5 and f(30) > -5 for f in CONVEX), EVERY(lambda a: stat(a) <= 1), EVERY(lambda a: stat(a) == 1)),
     T(EVERY(lambda a: len(a["mins"]) <= 1), EVERY(lambda a: a["gmin"] is not None), all(f(-30) > -5 and f(30) > -5 for f in CONVEX), EVERY(lambda a: stat(a) == 1)))
both("spaced-2-12", T(never_or(lambda p, r: not r - p, inj, 2), never_or(lambda p, r: not p & r, inj, 2), never_or(lambda p, r: p | r == p, inj, 2), never_or(lambda p, r: not p - r, inj, 2)),
     T(*[never_or(f, lambda p, r: not any(x in r for x in p), 2) for f in (lambda p, r: not p - r, lambda p, r: not r - p, lambda p, r: not p | r, lambda p, r: not p & r)]))
both("spaced-2-13", T(False, "B" not in "A", "B" not in "AB", False), T(False, "A" not in "AB", "C" not in "AB", False))
both("spaced-2-14", T(False, False, corner(lambda x: abs(x), 0), False), T(corner(lambda x: 1 / x, 0), False, False, False))
both("spaced-2-15", join_size, join_size)


def frontier(q):
    f = {n: int(g) + int(h) for n, g, h in re.findall(r"\$([XYZ])\$ \(\$g=(\d+)\$, \$h=(\d+)\$\)", q["stem"])}
    lo = [n for n in f if f[n] == min(f.values())]
    assert len(lo) == 1 and len(f) == 3
    return "".join(l for l, t in q["opts"] if t.strip("$") == lo[0])


both("spaced-3-0", frontier, frontier)
both("spaced-3-1", dot((2, 3), (1, 1)) / 2, dot((4, 2), (3, 1)) / 10)
both("spaced-3-2", bayes(.01, .9, .1), bayes(.02, .95, .05))
H = lambda *p: sum(x * log2(1 / x) for x in p)
both("spaced-3-3", N(H(.5, .25, .25)), N(H(.25, .25, .25, .25)))
both("spaced-3-4", T(*[taut(f) for f in (lambda p, q: imp(p, p or q), lambda p, q: imp(p or q, p), lambda p, q: p and not p, lambda p, q: imp(imp(p, q), imp(q, p)))]),
     T(*[taut(f) for f in (lambda p, q: imp(p, p and q), lambda p, q: imp(p and q, p), lambda p, q: imp(p or q, q), lambda p, q: p and not q)]))
both("spaced-3-5", round((sqrt(4 + 1e-6) - 2) / 1e-6, 5), round(1e-6 / (sqrt(9 + 1e-6) - 3), 4))
both("spaced-3-6", lambda q: knn(q, 1), lambda q: knn(q, 1))


def median(q):
    v = sorted(nums(q, r"median of (.*?) is"))
    n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


both("spaced-3-7", median, median)


# ------------------------------------------------------------------ the practice paper, Q1-Q100
def paper(n, rule):
    RP["paper-%d" % n] = rule


paper(1, N(design(2, 0, 0, 1)))
paper(2, N(design(3, 1, 1, 1)))
paper(3, T(False, False, False, True))
ABC = [(("A",), ("B",)), (("B",), ("C",))]
bcnf = lambda a, f: not any(not closure(x, f) >= set(a) and closure(x, f) & set(a) - set(x) for n in range(1, len(a)) for x in combinations(a, n))
paper(4, T(bcnf("ABC", ABC), is3("ABC", ABC), not is2("ABC", ABC), is2("ABC", ABC) and not is3("ABC", ABC)))
paper(5, N(design(3, 0, 1)))
paper(6, T(False, design(1, 1) == 2, False, False))
want7 = lambda t, d, f: all(x in d and x not in f for x in t)
paper(7, T(*[never_or(e, want7) for e in (lambda t, d, f: not t - (d | f), lambda t, d, f: not t - (d & f), lambda t, d, f: not (d - f) - t, lambda t, d, f: not t - (d - f))]))
want8 = lambda t, d, f: not any(x in d and x in f for x in t)
paper(8, T(*[never_or(e, want8) for e in (lambda t, d, f: not t - (d & f), lambda t, d, f: not t & d & f, lambda t, d, f: not (d | f) - t, lambda t, d, f: not t - (d | f))]))
paper(9, N(6 + 7 - 10))
paper(10, T(near(1, 0), near(1, .25), near(1 - 1e-12, 1 + 1e-12), False))
p11 = [1e-9 * sin(1e9), -1e-9 * sin(-1e9)]
paper(11, T(max(map(abs, p11)) < 1e-6, False, False, False))
paper(12, T(*[near((2e9 + sin(1e9)) / (1e9 + cos(1e9)), v, 1e-6) for v in (1, 2, 3)], False))
paper(13, N((4 / sqrt(2), 2 / sqrt(2))))
rot = [(0, 1), (-1, 0)]
paper(14, T(not orthon(rot), not orthon([tuple(c[i] for c in rot) for i in range(2)]), False, rot[0][1] != rot[1][0]))
Q42 = [(1, 0, 0, 0), (0, .6, .8, 0)]
qqt = [[sum(c[i] * c[j] for c in Q42) for j in range(4)] for i in range(4)]
isI = all(near(qqt[i][j], float(i == j)) for i in range(4) for j in range(4))
paper(15, T(orthon(Q42) and isI, orthon(Q42) and not isI, isI and not orthon(Q42), False))
paper(16, lambda q: "".join(l for l, t in q["opts"] if orthon([(1 / 3, 2 / 3, 2 / 3), (2 / 3, 1 / 3, -2 / 3)] + vecs(t))))
paper(17, T(False, False, indep(QM) and rank(QM) <= 3, False))
b18, u18, v18 = (2, 5, 0), (1, 0, 0), (0, .6, .8)
paper(18, N(tuple(dot(b18, u18) * a + dot(b18, v18) * b for a, b in zip(u18, v18))))
paper(19, C((73600 - 54000) / 16000))
paper(20, C((73600 - 12000) / (98000 - 12000)))
jdec = next(j for j in range(9) if 1000 / 10 ** j < 1)
paper(21, N(917 / 10 ** jdec))
paper(22, C((10 - 6) / (sum(abs(x - 6) for x in (2, 4, 6, 8, 10)) / 5)))
nofbc = lambda e, w, c: {x["p"] for x in e if not any(y["p"] == x["p"] and y["co"] == "FBC" for y in w)}
paper(23, agree(nofbc, lambda e, w, c: names([r for r in w if r["co"] != "FBC"]), lambda e, w, c: names(e) - names(sel(w, co="FBC")), lambda e, w, c: names(join(e, [r for r in w if r["co"] != "FBC"])),
                lambda e, w, c: {x["p"] for x, y in prod(e, w) if y["co"] == "FBC"}))


def p24(q):
    d = rels(q)
    return N(len(proj(join(join([r for r in dicts(d["works"]) if r["salary"] > 10], dicts(d["employee"])), dicts(d["company"])), "pn")))(q)


paper(24, p24)
paper(25, calculus([lambda r, s: {p for p, _ in r for x, _ in s if p == x}, lambda r, s: {k for _, k in r for x, _ in s if k == x}, lambda r, s: {p for p, k in r for x, _ in s if k == x},
                    lambda r, s: {p for p, _ in r} - {x for x, _ in s}], lambda u, v, s: any(v == x for x, _ in s)))


def p26(q):
    r = set(product((1, 2), (2, 3), (0,)))
    s1_ = lambda t: {x for x in t if x[0] == 1}
    s2_ = lambda t: {x for x in t if x[1] == 2}
    return T(s1_(s2_(r)) != {x for x in r if x[0] == 1 and x[1] == 2}, False, False, {x for x in r if x[0] == 1 or x[1] == 2} != s1_(r) & s2_(r))(q)


paper(26, p26)
paper(27, N(max(sum(b in set(s) for b in rb) for s in (range(6),) for rb in ([R.randrange(9) for _ in range(10)] for _ in range(4000)))))
paper(28, N(scan(lambda a, b: pw(1, lambda x: a * x + b, lambda x: x * x + 1), 1, 1)))
paper(29, sets(lambda x: abs(x - 1) + abs(x + 2)))
xx = lambda x: x * abs(x)
dxx = lambda x: 2 * abs(x)
paper(30, T(corner(xx, 0), not corner(xx, 0) and not corner(dxx, 0), not corner(xx, 0) and corner(dxx, 0) and near(deriv(xx, -2), dxx(-2), 1e-6), False))
paper(31, sets(lambda x: min(x, x * x)))
paper(32, N(F(3, 4) * (4 * F(3, 4) - 6)))
paper(33, N(bsmax(63)))


def growth(q):
    """T(n)/n stays between two constants."""
    def t(kind_, n):
        if n <= 1:
            return 1
        return {"a": lambda: t("a", n // 2) + 1, "b": lambda: 2 * t("b", n // 2) + n, "d": lambda: t("d", n // 2) + n}[kind_]()
    lin = {k: t(k, 2 ** 16) / 2 ** 16 / (t(k, 2 ** 8) / 2 ** 8) for k in "abd"}
    lin["c"] = (2 ** 16 * (2 ** 16 + 1) / 2 / 2 ** 16) / (2 ** 8 * (2 ** 8 + 1) / 2 / 2 ** 8)
    return T(*[.8 < lin[k] < 1.25 for k in "abcd"])(q)


paper(34, growth)


def p35(q):
    lo, hi, n = 1, 16, 0
    while lo <= hi:
        lo, n = (lo + hi) // 2 + 1, n + 1
    return N(n)(q)


paper(35, p35)
half = lambda n: 1 if n == 1 else half(n // 2) + 1
paper(36, N(half(100)))
paper(37, lambda q: N(cascade(dict(stem=q["stem"].replace("Its rows are", "The rows are")), 1))(q))
paper(38, T(False, *[fk_ops(o)[0] for o in ("del s", "ins r", "ins s")]))
fkh = lambda a, e: e <= a
paper(39, T(*[never_or(f, fkh, 2) for f in (lambda a, e: not a - e, lambda a, e: not e - a, lambda a, e: not e & a, lambda a, e: not a | e)]))


def p40(q):
    return "".join(l for l, t in q["opts"] if F(re.search(r"\d", t)[0]) in free_rows(q))


paper(40, p40)
paper(41, lambda q: N(len(quotient(pairs(q, "Enrolled"), {r[0] for r in rels(q)["Course"][1]})))(q))


def p42(q):
    rnd, ok = random.Random(6), [True, True, True]
    for _ in range(300):
        r = {(a, v) for a in "ABC" for v in "xyz" if rnd.random() < .6}
        s = set(rnd.sample("xyz", 2))
        c = {a for a, _ in r}
        got = {a for a in c for v in s if (a, v) not in r}
        want = [set(quotient(r, s)), {v for v in s if not any((a, v) in r for a in c)}, {a for a in c if any((a, v) not in r for v in s)}]
        ok = [o and got == w for o, w in zip(ok, want)]
    return T(*ok, False)(q)


paper(42, p42)
paper(43, T(True, False, False, False))
paper(44, N(max(len(quotient({(a, v) for a, v in zip([i // 4 for i in range(12)], list("wxyz") * 3)}, set("wxyz"))) for _ in range(1))))
paper(45, T(False, False, quotient({("a", 1), ("b", 2)}, set()) == ["a", "b"], False))
paper(46, lambda q: N(len(div("Exam", "Paper", "odd")(q)))(q))
ab, sq = abs, lambda x: x * x
paper(47, T(*[corner(f, 0) for f in (lambda x: ab(sq(x)), lambda x: sq(ab(x)), lambda x: ab(x) * sq(x), lambda x: ab(x) + sq(x))]))
paper(48, N(F(3 * -1 - 2 * 4, (-1) ** 2)))


def p49(q):
    t = {r["x"]: r for r in dicts(rels(q)["T"])}
    return N(t[t[F(1)]["g(x)"]]["f'(x)"] * t[F(1)]["g'(x)"])(q)


paper(49, p49)
h50 = lambda x: 3 * x * abs(x)
paper(50, T(not corner(h50, 0) and abs(deriv(h50, 0)) < 1e-3, corner(h50, 0), near(deriv(h50, 0), 3), corner(h50, 0)))
paper(51, N(pi * (25 - (3 * sqrt(3) / sqrt(3)) ** 2)))
paper(52, N(2 * sqrt(16)))
paper(53, lambda q: "".join(l for l, t in q["opts"] for v in [vecs(t)] if all(a - b + 2 * c == 0 for a, b, c in v) and len(v) == 2 == rank(v)))
paper(54, N(4 / 3 * pi * 27))
rs = lambda q: join(*[dicts(rels(q)[n]) for n in "RS"])
paper(55, lambda q: N(len(rs(q)))(q))
paper(56, lambda q: N(len(proj([r for r in rs(q) if r["D"] > 7 or r["C"] == "q"], "A")))(q))
paper(57, N(sum(tern_or(cmp(d, lambda x: x > 5), cmp(d, lambda x: x <= 5)) is True for d in (8, None, 3, 6))))
paper(58, N(round(an(lambda x: x * x * (x - 2) ** 2)["maxs"][0][1], 6)))
paper(59, N(float(on(lambda x: x ** 3 - 3 * x * x - 9 * x + 5, -2, 4)[0])))
x60 = an(lambda x: x * exp(-x), -9.0, 30.0)
paper(60, T(at(x60["maxs"], 1) and x60["gmax"] is not None and x60["gmin"] is None, x60["gmax"] is None and at(x60["maxs"], 1), at(x60["mins"], 1), stat(x60) == 0))
paper(61, N(round(an(lambda x: 2 * x ** 3 - 3 * x * x - 12 * x)["mins"][0][1], 6)))
paper(62, T(False, False, at(cub["mins"], 1) and cub["gmin"] is None, False))
x63 = an(lambda x: x ** 4 - 4 * x ** 3)
paper(63, T(at(x63["maxs"], 0), at(x63["mins"], 0), at(x63["mins"], 0), stat(x63) == 1 and at(x63["mins"], 3) and is_val(x63["gmin"], -27)))
paper(64, T(*[len(an(lambda x: exp(x) + exp(-2 * x), -9.0, 9.0)["mins"]) == k for k in (0, 1, 2)], False))
paper(65, T(*[stat(an(f, -9.0, 9.0)) == 0 for f in (lambda x: x * x + x, math.cosh, lambda x: x ** 4 + x * x, lambda x: exp(x) + x)]))
paper(66, below(5))
paper(67, weak(abs, sq, exp, lambda x: x ** 4))
nl = lambda x: -log(x)
paper(68, T(convex(log, PG), convex(nl, PG, True), not convex(log, PG) and not convex(nl, PG), convex(log, PG, True)))
f69 = an(lambda x: 7 / 8 * x * x - x / 4)       # f'(-1) = -2, f'(3) = 5, f'' = 7/4
paper(69, T(stat(f69) == 1 and -1 < f69["mins"][0][0] < 3 and f69["gmin"] is not None and EVERY(lambda a: stat(a) <= 1), stat(f69) == 2, not f69["mins"], bool(f69["maxs"])))
paper(70, N(pr(lambda w: "H" in w, COIN, 6)))
paper(71, C(1 - .8 * .7 * .5))
paper(72, N(pr(lambda w: len(set(w)) < 4, DIE, 4)))
for n_ in range(73, 77):
    paper(n_, run)
paper(77, N((min(7, 6) + 3, min(4, 2 + 1))))
paper(78, N(ids(full_tree(3, 2), "", "00")))
paper(79, T(False, False, True, False))
nst = lambda s, p, g: not imp(s, p or g)
paper(80, T(*[equiv(f, nst, 3) for f in (lambda s, p, g: imp(not s, not p and not g), lambda s, p, g: s and not p and not g, lambda s, p, g: not s and p, lambda s, p, g: imp(p, s))]))
n81 = lambda P: not any(all(P[x, y] for y in (0, 1)) for x in (0, 1))
paper(81, T(*[all(f(P) == n81(P) for P in PRED) for f in (
    lambda P: any(all(not P[x, y] for y in (0, 1)) for x in (0, 1)), lambda P: all(not v for v in P.values()),
    lambda P: all(any(not P[x, y] for y in (0, 1)) for x in (0, 1)), lambda P: any(all(not P[x, y] for x in (0, 1)) for y in (0, 1)))]))
D1, D2 = range(1, 15), range(1, 40)
paper(82, T(all(any(y < x for y in D2) for x in D1), any(all(x <= y for y in D2) for x in D1), all(any(x == 2 * y for y in D2) for x in D1), any(all(x < y for x in D2) for y in D1)))
paper(83, N(norms((2, -1, -2), (0, 1, -1))))
paper(84, N(angle((1, 0, 1, 0), (1, 1, 1, 1))))
S85 = [subspace(f, 2) for f in (lambda p: p[0] == 2 * p[1], lambda p: p[0] + p[1] == 1, lambda p: p[0] ** 2 == p[1] ** 2, lambda p: p[0] * p[1] >= 0)]
paper(85, T(*[S85 == [i in s for i in range(1, 5)] for s in ({1}, {1, 3}, {1, 4}, {1, 3, 4})]))
paper(86, nearest_mean((0, 0), (4, 2), (3, 0), (2, 1, 5, 1), (1, 2, 5, 2), (2, 1, 5, 2), (2, 1, 10, 1)))


def p87(q):
    rnd, ks = random.Random(1), set()
    for _ in range(300):
        M = [[rnd.randint(-2, 2) for _ in range(3)] for _ in range(5)]
        if rank(M) < 3:
            continue
        for b in ([rnd.randint(-2, 2) for _ in range(5)], [sum(r) for r in M]):
            ks.add("none" if rank([r + [x] for r, x in zip(M, b)]) > 3 else "one")
    return T(ks == {"one"}, ks == {"none", "one"}, False, ks == {"none"})(q)


paper(87, p87)
paper(88, W("D", "verbose and concise are opposites; the opposite of timid is bold"))
paper(89, T(*[events(f, lambda n: n == 2) for f in (two, lambda a, b, c: a and b and c, lambda a, b, c: (a or b or c) and not (a and b and c),
                                                     lambda a, b, c: (a and b and not c) or (a and not b and c) or (not a and b and c))]))
paper(90, N(distinct(range(6), 4, lambda n: n % 2 == 0)))
paper(91, C(bayes(.3, .6, .2)))
P92 = [[F(1, 5), F(2, 5)], [F(2, 5), F(4, 5)]]
paper(92, T(*[(rank(P92), P92[0][0] + P92[1][1]) == x for x in ((2, 5), (1, 5), (1, 1), (2, 1))]))
paper(93, N(round((1 - cos(1e-4)) / 1e-8, 4)))
d94 = [2, 3, 3, 5, 7, 10]
me, md, mo = sum(d94) / 6, (d94[2] + d94[3]) / 2, max(d94, key=d94.count)
paper(94, T(me < md < mo, mo < md < me, md < mo < me, me == md == mo))
paper(95, N(H(*[1 / 8] * 8)))
paper(96, T(*[equiv(f, lambda p, q: not imp(p, q)) for f in (lambda p, q: imp(not p, not q), lambda p, q: not p or q, lambda p, q: p and not q, lambda p, q: imp(q, p))]))
paper(97, T(False, False, False, True))
paper(98, lambda q: knn(q, 3))
paper(99, N(rank([(1, 2, 3), (2, 4, 6), (1, 0, 1)])))
paper(100, N(F(comb(4, 2), 16)))


# ------------------------------------------------------------------ the comparison
def digest(q):
    return hashlib.sha256((q["stem"] + "\n" + "\n".join("%s %s" % o for o in q["opts"])).encode()).hexdigest()[:16]


def compare(name, q, rule):
    got = rule(q) if callable(rule) else rule
    if q["opts"]:
        if [l.lower() for l, _ in q["opts"]] != list("abcd"):
            return "%s: the options are %s" % (name, [l for l, _ in q["opts"]])
        if len({t for _, t in q["opts"]}) != 4:
            return "%s: two options are the same" % name
        got = got if isinstance(got, str) else N(got)(q)
        if not got or got != q["key"]:
            return "%s: printed %s, worked out %s" % (name, q["key"], got or "no option")
        if q["type"] == "MCQ" and len(got) != 1:
            return "%s: an MCQ with %d right options" % (name, len(got))
        # an answer line inside the explanation must agree as well
        for m in re.findall(r"(?:Answer|Key) \*\*((?:\([A-D]\)(?:, )?)+)\*\*", q["sol"] or ""):
            if "".join(re.findall(r"\(([A-D])\)", m)) != got:
                return "%s: the solution says %s, worked out %s" % (name, m, got)
        return None
    m = re.fullmatch(r"(-?[\d.]+)(?:\((-?[\d.]+)to(-?[\d.]+)\))?", (q["key"] or "").replace("−", "-"))
    if not m or got is None:
        return "%s: printed %s, worked out %s" % (name, q["key"], got)
    v = float(got)
    places = len(m[1].partition(".")[2])
    if abs(round(v, places) - float(m[1])) > 1e-9 or (not m[2] and abs(v - float(m[1])) > 1e-4):
        return "%s: printed %s, worked out %.6g" % (name, q["key"], v)
    if m[2] and not float(m[2]) <= v <= float(m[3]):
        return "%s: %.6g is not in the printed range" % (name, v)
    return None


def everything():
    orig, tw = questions.originals(), questions.twins()
    out = [(k, q, RQ.get(k)) for k, q in orig.items()]
    for k, q in tw.items():
        if k not in orig:
            raise SystemExit("twins.md: there is no question %s" % k)
        out.append((k + "t", dict(q, type=orig[k]["type"], kind="twin"), RT.get(k)))
    return out + [(k, q, RP.get(k)) for k, q in questions.paper().items()]


def check(verbose=False, lock=False):
    items, bad, hand = everything(), [], []
    ids_ = {k for k, _, _ in items}
    bad += ["%s: a rule without a question" % k for k in list(RQ) + [k + "t" for k in RT] + list(RP) if k not in ids_]
    saved = json.loads(LOCK.read_text()) if LOCK.exists() else {}
    now = {}
    for name, q, rule in items:
        now[name] = digest(q)
        if rule is None:
            bad.append("%s: no rule" % name)
            continue
        if getattr(rule, "by_hand", None):
            hand.append(name)
        try:
            msg = compare(name, q, rule)
        except Exception as err:          # a question that cannot be read is a failure, not a pass
            msg = "%s: %s: %s" % (name, type(err).__name__, err)
        if msg:
            bad.append(msg)
        elif not lock and saved.get(name) != now[name]:
            bad.append("%s: the wording changed after its rule was written: look at the rule, then run --lock" % name)
    if lock and not bad:
        LOCK.write_text(json.dumps(now, indent=0, sort_keys=True) + "\n")
    if verbose:
        print("%d keys: %d worked out by code, %d word analogies judged by hand (%s); %d problems" % (
            len(items), len(items) - len(hand), len(hand), ", ".join(hand), len(bad)))
    return bad


if __name__ == "__main__":
    problems = check(True, "--lock" in sys.argv)
    print("\n".join(problems))
    sys.exit(1 if problems else 0)
