"""Exact mathematics for the questions: polynomials, sorting passes, matrices, SQL, game trees, counting."""
import sqlite3
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, exp, floor, log, sqrt        # noqa: F401


# ---------------------------------------------------------------- numbers in TeX
def fr(v, big=False):
    v = F(v)
    if v.denominator == 1:
        return str(v.numerator)
    return "%s\\%sfrac{%d}{%d}" % ("-" if v < 0 else "", "d" if big else "t", abs(v.numerator), v.denominator)


def tf(b):
    return "true" if b else "false"


def yes(b, a="holds", c="fails"):
    return a if b else c


def vec(v, t=True):
    return "(%s)%s" % (",".join(fr(x) for x in v), "^T" if t else "")


def mat(rows):
    return "\\begin{bmatrix}%s\\end{bmatrix}" % "\\\\".join("&".join(fr(x) for x in r) for r in rows)


def lst(a):
    return "[%s]" % ", ".join(map(str, a))


# ---------------------------------------------------------------- polynomials, coefficients from the constant up
def mulp(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += F(x) * y
    return out


def from_roots(roots, lead=1):
    p = [F(lead)]
    for r in roots:
        p = mulp(p, [F(-r), F(1)])
    return p


def integ(p, c=0):
    return [F(c)] + [F(x) / (k + 1) for k, x in enumerate(p)]


def der(p):
    return [k * x for k, x in enumerate(p)][1:]


def ev(p, x):
    return sum(F(c) * F(x) ** k for k, c in enumerate(p))


def poly(p, var="x"):
    out = ""
    for k in range(len(p) - 1, -1, -1):
        c = F(p[k])
        if not c:
            continue
        a = abs(c)
        mon = "" if k == 0 else var if k == 1 else "%s^{%d}" % (var, k)
        if k and a.denominator > 1:
            body = ("\\tfrac{%s}{%d}" % (mon if a.numerator == 1 else "%d%s" % (a.numerator, mon), a.denominator))
        else:
            body = fr(a) if k == 0 else (mon if a == 1 else fr(a) + mon)
        out += ("-" if c < 0 else "+" if out else "") + body
    return out or "0"


def factors(roots, lead=1):
    """x^2(x-3)(x+1) from the list of roots with repeats."""
    out = "" if lead == 1 else "-" if lead == -1 else fr(lead)
    for r in sorted(set(roots), key=lambda r: (r != 0, r)):
        n = roots.count(r)
        b = "x" if r == 0 else "(x-%s)" % fr(r) if r > 0 else "(x+%s)" % fr(-r)
        out += b + ("^{%d}" % n if n > 1 else "")
    return out


def kind(dp, c):
    """What a flat point is, from the sign of f' on its two sides."""
    h = F(1, 10 ** 6)
    a, b = ev(dp, F(c) - h), ev(dp, F(c) + h)
    return "min" if a < 0 < b else "max" if a > 0 > b else "none"


def sgn(v):
    return "+" if v > 0 else "-" if v < 0 else "0"


def chart(dp, roots):
    """The signs of f' between its roots, as text."""
    r = sorted(set(roots))
    pts = [r[0] - 1] + [F(a + b) / 2 for a, b in zip(r, r[1:])] + [r[-1] + 1]
    return ",".join(sgn(ev(dp, x)) for x in pts)


def extremes(p, a, b, roots):
    """(candidates, values, points of the maximum, points of the minimum) on [a, b]."""
    c = sorted({F(a), F(b)} | {F(r) for r in roots if a < r < b})
    v = [ev(p, x) for x in c]
    return c, v, [x for x, y in zip(c, v) if y == max(v)], [x for x, y in zip(c, v) if y == min(v)]


def cand_text(c, v, f="f"):
    return ", ".join("$%s(%s)=%s$" % (f, fr(x), fr(y)) for x, y in zip(c, v))


# ---------------------------------------------------------------- sorting
def bubble(a, k=None):
    a, n = list(a), len(a)
    steps = []
    for i in range(n - 1 if k is None else k):
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
        steps.append(list(a))
    return a, steps


def insertion(a, k=None):
    a = list(a)
    steps, swaps = [], 0
    for i in range(1, len(a) if k is None else k + 1):
        j = i
        while j and a[j - 1] > a[j]:
            a[j - 1], a[j] = a[j], a[j - 1]
            j -= 1
            swaps += 1
        steps.append(list(a))
    return a, steps, swaps


def selection(a, k=None):
    a = list(a)
    steps = []
    for i in range(len(a) - 1 if k is None else k):
        m = min(range(i, len(a)), key=lambda j: a[j])
        a[i], a[m] = a[m], a[i]
        steps.append(list(a))
    return a, steps


def front_bubble(a, k):
    """Bubble sort from the right end: each pass carries the smallest key to the front."""
    a = list(a)
    steps = []
    for i in range(k):
        for j in range(len(a) - 1, i, -1):
            if a[j] < a[j - 1]:
                a[j], a[j - 1] = a[j - 1], a[j]
        steps.append(list(a))
    return a, steps


def inversions(a):
    return sum(1 for x, y in combinations(a, 2) if x > y)


# ---------------------------------------------------------------- matrices (lists of rows, Fractions)
def T(a):
    return [list(r) for r in zip(*a)]


def dot(u, v):
    return sum(F(x) * y for x, y in zip(u, v))


def mm(a, b):
    return [[dot(r, c) for c in zip(*b)] for r in a]


def mv(a, x):
    return [dot(r, x) for r in a]


def eye(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]


def lin(*terms):
    """lin((2, A), (-1, B)) = 2A - B"""
    n, m = len(terms[0][1]), len(terms[0][1][0])
    return [[sum(F(c) * a[i][j] for c, a in terms) for j in range(m)] for i in range(n)]


def outer(u, v):
    return [[F(x) * y for y in v] for x in u]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def rank(a):
    a = [[F(x) for x in r] for r in a]
    k = 0
    for c in range(len(a[0])):
        p = next((r for r in range(k, len(a)) if a[r][c]), None)
        if p is None:
            continue
        a[k], a[p] = a[p], a[k]
        for r in range(len(a)):
            if r != k and a[r][c]:
                m = a[r][c] / a[k][c]
                a[r] = [x - m * y for x, y in zip(a[r], a[k])]
        k += 1
    return k


def det(a):
    if len(a) == 1:
        return F(a[0][0])
    return sum((-1) ** j * F(a[0][j]) * det([r[:j] + r[j + 1:] for r in a[1:]]) for j in range(len(a)))


def center(n):
    return lin((1, eye(n)), (F(-1, n), [[1] * n] * n))


def quad(a, x):
    return dot(x, mv(a, x))


# ---------------------------------------------------------------- relations and SQL
def table(name, cols, rows, plain=False):
    c = cols.split()
    head = "| %s |" % " | ".join(c if plain else ["$%s$" % x for x in c])
    return "**%s**\n\n%s\n|%s\n%s\n" % (name, head, " --- |" * len(c), "\n".join(
        "| %s |" % " | ".join("NULL" if v is None else str(v) for v in r) for r in rows))


def bare(cols, rows):
    """A table without a name: the first row is the head."""
    return "| %s |\n|%s\n%s\n" % (" | ".join(cols), " --- |" * len(cols), "\n".join("| %s |" % " | ".join(map(str, r)) for r in rows))


def rows_of(tabs, sql):
    db = sqlite3.connect(":memory:")
    for name, cols, rows in tabs:
        c = cols.split()
        db.execute("CREATE TABLE %s (%s)" % (name, ",".join(c)))
        db.executemany("INSERT INTO %s VALUES (%s)" % (name, ",".join("?" * len(c))), rows)
    return db.execute(sql).fetchall()


def sqlbox(tabs, sql):
    """The tables and the query as one box that runs in the page."""
    return "```sql\n%s\n%s\n```" % ("\n".join("--! %s(%s): %s" % (n, ", ".join(c.split()), "; ".join(
        ", ".join("null" if v is None else str(v) for v in r) for r in rows)) for n, c, rows in tabs), sql)


# ---------------------------------------------------------------- game trees: a leaf is a number, a node a list
def alphabeta(t, big=True, a=float("-inf"), b=float("inf")):
    """(value, the leaves that are read, in order)"""
    if not isinstance(t, (list, tuple)):
        return t, [t]
    v, read = (float("-inf") if big else float("inf")), []
    for c in t:
        w, r = alphabeta(c, not big, a, b)
        read += r
        if big:
            v = max(v, w)
            a = max(a, v)
        else:
            v = min(v, w)
            b = min(b, v)
        if a >= b:
            break
    return v, read


def leaves(t):
    return [x for c in t for x in leaves(c)] if isinstance(t, (list, tuple)) else [t]


# ---------------------------------------------------------------- counting, binary search, sigmoid
def solutions(n, total, low=0):
    """The integer solutions of x1 + .. + xn = total with every xi >= low, one by one."""
    return [s for s in product(range(low, total + 1), repeat=n) if sum(s) == total]


def subsets(n):
    return [s for k in range(n + 1) for s in combinations(range(1, n + 1), k)]


def bs_path(n, pos, half=False):
    """The positions that binary search reads in 0..n-1; pos = the wanted place (a half stands for an absent key)."""
    lo, hi, out = 0, n - 1, []
    while lo <= hi:
        m = (lo + hi) // 2
        out.append(m)
        if pos == m:
            break
        if pos < m:
            hi = m - 1
        else:
            lo = m + 1
    return out


def bs_absent(n):
    """The numbers of comparisons of all absent keys."""
    return [len(bs_path(n, k - .5)) for k in range(n + 1)]


def sig(x):
    return 1 / (1 + exp(-x))
