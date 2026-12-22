"""Work out every answer key of Week 4, Day 2 by code and compare it with the key printed in the readings.

Why: in Week 4, Day 1 one check said (b) in its answer while its own words described option (c). So no key is
trusted now. For each check, twin and practice problem a rule below reads the option TEXTS from the .md file, works
out which are right, and the result must be the printed letters. NAT answers are computed as numbers.
A question without a rule, an option text that a rule does not know, or a different letter stops the build.
Run: python3 verify_keys.py     (build_reader.py calls check() before it builds)
"""
from fractions import Fraction as F
from itertools import combinations, product as cart
from math import atan2, cos, prod, sin, sqrt
import random
import re
from pathlib import Path

DAY = Path(__file__).resolve().parent
FILES = ("closed-interval", "inversions", "subsets", "unit-vectors")


# ------------------------------------------------------------------ read the questions
def split_opts(text, pat):
    parts = re.split(r"\((%s)\)\s+" % pat, text)
    return [(parts[k], parts[k + 1].strip()) for k in range(1, len(parts) - 1, 2)]


def questions(name):
    """{'c5': (options [(letter, text)], printed key, answer text, msq)}, 't5' for twins, 'p2' / 'p2b' for practice."""
    text = (DAY / f"{name}.md").read_text()
    out, printed = {}, {}
    for block in re.findall(r"#### Check answers[^\n]*\n(.*?)(?=\n#|\Z)", text, re.S):
        for m in re.finditer(r"^(\d+)\. (.*)$", block, re.M):
            printed["c" + m[1]] = m[2]
    for m in re.finditer(r"^> \[(check|twin) (\d+)( msq)?\]\n((?:>.*\n)+)", text, re.M):
        qid, body = m[1][0] + m[2], re.sub(r"^> ?", "", m[4], flags=re.M)
        body, _, ans = body.partition("\nAnswer:")
        out[qid] = [split_opts(body, "[a-d]"), ans.strip() or printed.get(qid, "")]
    for m in re.finditer(r"^(\d+b?)\. \[(MCQ|MSQ|NAT)\](.*?)(?=^\d+b?\. \[|^#|\Z)", text.partition("## Practice")[2], re.M | re.S):
        a = re.search(r"^\s*Answer: (.*)$", m[3], re.M)[1]
        sol = m[3].partition("Solution:")[2]
        out["p" + m[1]] = [re.findall(r"^\s+\(([A-D])\) (.*)$", m[3], re.M), a, sol, m[2]]
    return out


def num(s):
    """The number in an option: $-4$, $\\tfrac{32}{63}$, $x=3$, 'none'."""
    s = re.sub(r"\\[td]?frac\{(-?\d+)\}\{(\d+)\}", r"\1/\2", s).replace("$", "").replace("\\tfrac", "")
    s = re.sub(r"^[xy]\s*=\s*", "", s.strip())
    m = re.match(r"-?\d+(?:/\d+)?(?:\.\d+)?", s.replace("−", "-"))
    m2 = re.fullmatch(r"\\tfrac(\d)(\d)", s)
    if not m or m2:
        raise ValueError("not a number: %r" % s)
    return F(m[0])


def short(s):   # \tfrac35 -> \tfrac{3}{5}
    return re.sub(r"\\tfrac(\d)(\d)", r"\\tfrac{\1}{\2}", s)


# rule makers: each gets the options and returns the right letters
def val(want):
    return lambda o: [l for l, t in o if num(short(t)) == want]


def any_of(test):
    return lambda o: [l for l, t in o if test(num(short(t)))]


def text(table):
    def rule(o):
        keys = {k: v for k, v in table.items()}
        for _, t in o:
            if t not in keys:
                raise ValueError("no truth value for the option %r" % t)
        if len(keys) != len(o):
            raise ValueError("rule knows %d options, the file has %d" % (len(keys), len(o)))
        return [l for l, t in o if keys[t]]
    return rule


# ------------------------------------------------------------------ calculus
def crit(d, a, b):
    """Integer or half-integer roots of d inside (a, b)."""
    return [F(k, 2) for k in range(2 * a + 1, 2 * b) if d(F(k, 2)) == 0]


def closed(f, d, a, b):
    c = [F(a)] + crit(d, a, b) + [F(b)]
    v = {x: f(x) for x in c}
    hi, lo = max(v.values()), min(v.values())
    grid = [F(a) + F(b - a) * k / 2000 for k in range(2001)]      # nothing on a fine grid beats the candidates
    assert all(lo <= f(x) <= hi for x in grid)
    return dict(v=v, hi=hi, lo=lo, at_hi=[x for x in c if v[x] == hi], at_lo=[x for x in c if v[x] == lo])


def argmin(g, a, b):
    grid = [F(a) + F(k, 60) for k in range(60 * (b - a) + 1)]        # holds every multiple of 1/2, 1/3, 1/4, 1/5
    m = min(g(x) for x in grid)
    r = [x for x in grid if g(x) == m]
    assert len(r) == 1
    return r[0]


def sq(x):
    return x * x


c8 = lambda x: 2 * x**3 - 3 * x**2 - 12 * x + 5
d8 = lambda x: 6 * x**2 - 6 * x - 12
g9 = lambda x: x**3 - 12 * x
dg9 = lambda x: 3 * x**2 - 12
A8, B8, A9, B9 = closed(c8, d8, -3, 4), closed(c8, d8, -2, 3), closed(g9, dg9, -3, 5), closed(g9, dg9, -5, 3)
P1 = closed(lambda x: x**3 / 3 - x**2 - 8 * x + 10, lambda x: x**2 - 2 * x - 8, -3, 6)
P1b = closed(lambda x: x**3 / 3 - 2 * x**2 - 5 * x + 4, lambda x: x**2 - 4 * x - 5, -2, 9)
c12 = lambda x: 2 * x**3 - 9 * x**2 + 12 * x
d12 = lambda x: 6 * x**2 - 18 * x + 12
P3 = closed(lambda x: x**3 - 6 * x**2 + 9 * x + 2, lambda x: 3 * x**2 - 12 * x + 9, -1, 4)
P3b = closed(lambda x: x**3 - 3 * x + 1, lambda x: 3 * x**2 - 3, -2, 1)
c4 = lambda x: x**3 / 3 - x**2 - 3 * x + 1
d4 = lambda x: x**2 - 2 * x - 3
P4, P4b = closed(c4, d4, -2, 6), closed(c4, d4, -4, 2)
# has x^2 a largest / smallest value on the set? (left end, closed?, right end, closed?), None = unbounded
def sq_max(l, lc, r, rc):
    if l is None or r is None:
        return False
    top = max(sq(l), sq(r))
    return (lc and sq(l) == top) or (rc and sq(r) == top)


def sq_min(l, lc, r, rc):
    return l is None or l < 0 < r or (lc and l >= 0) or (rc and r <= 0)


CALC = {
    "c1": any_of(lambda x: -3 <= x <= 4 and not -3 < x < 4), "t1": any_of(lambda x: -1 <= x <= 6 and not -1 < x < 6),
    "c2": text({"only $-2$": False, "only $6$": False, "$-2$ and $6$": True, "$0$ and $6$": False}),
    "t2": text({"$1$ and $9$": True, "only $9$": False, "$0$ and $9$": False, "only $1$": False}),
    "c3": val(closed(sq, lambda x: 2 * x, -1, 3)["hi"]), "t3": val(closed(sq, lambda x: 2 * x, -4, 2)["hi"]),
    "c4": val(closed(sq, lambda x: 2 * x, 1, 4)["at_lo"][0]), "t4": val(closed(sq, lambda x: 2 * x, -5, -2)["at_lo"][0]),
    "c5": text({"$[0,3]$": sq_max(0, 1, 3, 1), "$(0,3)$": sq_max(0, 0, 3, 0), "$(0,3]$": sq_max(0, 0, 3, 1), "all real $x$": sq_max(None, 0, None, 0)}),
    "t5": text({"$[0,5]$": sq_min(0, 1, 5, 1), "$(0,5)$": sq_min(0, 0, 5, 0), "$(0,5]$": sq_min(0, 0, 5, 1), "all real $x$": sq_min(None, 0, None, 0)}),
    "c6": text({"$1$ and $6$": crit(lambda x: (x - 1) * (x - 6), 0, 4) == [1, 6], "only $6$": crit(lambda x: (x - 1) * (x - 6), 0, 4) == [6],
                "only $1$": crit(lambda x: (x - 1) * (x - 6), 0, 4) == [1], "$0$ and $4$": False}),
    "t6": text({"only $2$": crit(lambda x: (x + 3) * (x - 2), -1, 5) == [2], "$-3$ and $2$": crit(lambda x: (x + 3) * (x - 2), -1, 5) == [-3, 2],
                "only $-3$": crit(lambda x: (x + 3) * (x - 2), -1, 5) == [-3], "$-1$ and $5$": False}),
    "c7": val(2 + len(crit(lambda x: (x + 1) * (x - 3), -4, 5))), "t7": val(2 + len(crit(lambda x: (x + 1) * (x - 3), 0, 5))),
    "c8": val(A8["lo"]), "t8": val(B8["lo"]),
    "c9": text({"the maximum is attained at $x=-2$": A9["at_hi"] == [-2], "the maximum value of $g$ is $65$": A9["hi"] == 65,
                "the minimum is attained at $x=2$": A9["at_lo"] == [2], "the minimum value of $g$ is $2$": A9["lo"] == 2}),
    "t9": text({"the maximum value of $g$ is $16$": B9["hi"] == 16, "the maximum is attained at $x=3$": B9["at_hi"] == [3],
                "the minimum is attained at $x=-5$": B9["at_lo"] == [-5], "the minimum value of $g$ is $-16$": B9["lo"] == -16}),
    "c10": lambda o: poly_rule(o, (2, 4)), "t10": lambda o: poly_rule(o, (6, -6)),
    "c11": val(argmin(lambda x: x * x + 6 * x + 8, -20, 20)), "t11": val(argmin(lambda x: x * x - 10 * x + 4, -20, 20)),
    "c12": val(argmin(lambda x: x * x - 4 * x + 1, -20, 20)), "t12": val(argmin(lambda x: x * x + 6 * x + 1, -20, 20)),
    "c13": val(argmin(lambda x: x * x - 8 * x + 3, 0, 3)), "t13": val(argmin(lambda x: x * x + 2 * x + 5, 0, 4)),
    "p1": text({"The maximum value of $f$ is attained at $x=-2$": P1["at_hi"] == [-2], "The minimum value of $f$ is attained at $x=-3$": P1["at_lo"] == [-3],
                "The minimum value of $f$ is equal to $-2$": P1["lo"] == -2, "The minimum value of $f'$ is attained at $x=1$": argmin(lambda x: x * x - 2 * x - 8, -3, 6) == 1}),
    "p1b": text({"The maximum value of $f$ is attained at $x=-1$": P1b["at_hi"] == [-1], "The maximum value of $f$ is equal to $40$": P1b["hi"] == 40,
                 "The minimum value of $f$ is attained at $x=5$": P1b["at_lo"] == [5], "The minimum value of $f'$ is attained at $x=5$": argmin(lambda x: x * x - 4 * x - 5, -2, 9) == 5}),
    "p2": closed(c12, d12, 0, 3)["hi"], "p2b": closed(c12, d12, 0, 2)["hi"],
    "p3": text({"only at $x=1$": P3["at_hi"] == [1], "only at $x=4$": P3["at_hi"] == [4], "at $x=1$ and $x=4$": P3["at_hi"] == [1, 4], "at $x=1$ and $x=3$": P3["at_hi"] == [1, 3]}),
    "p3b": text({"only at $x=-2$": P3b["at_lo"] == [-2], "at $x=-2$ and $x=1$": P3b["at_lo"] == [-2, 1], "only at $x=1$": P3b["at_lo"] == [1], "at $x=-1$ and $x=1$": P3b["at_lo"] == [-1, 1]}),
    "p4": (P4["at_hi"][0], P4["at_lo"][0]), "p4b": (P4b["at_hi"][0], P4b["at_lo"][0]),
}


def poly_rule(o, want):
    """Options such as $6x-6$, $2x$: slope and constant."""
    out = []
    for l, t in o:
        m = re.fullmatch(r"\$(-?\d*)x([+-]\d+)?\$", t)
        got = (int(m[1] or 1), int(m[2] or 0))
        if got == want:
            out.append(l)
    return out


# ------------------------------------------------------------------ insertion sort
def insertion_swaps(a):
    a, n = list(a), 0
    for k in range(1, len(a)):
        j = k
        while j > 0 and a[j - 1] > a[j]:
            a[j - 1], a[j] = a[j], a[j - 1]
            n += 1
            j -= 1
    assert a == sorted(a)
    return n


def inv(a):
    n = sum(a[i] > a[j] for i in range(len(a)) for j in range(i + 1, len(a)))
    assert n == insertion_swaps(a)
    return n


def lst(t):
    return [int(x) for x in re.findall(r"-?\d+", t)]


def is_list(want):
    return lambda o: [l for l, t in o if lst(t) == want]


def prefix(a):
    n = 1
    while n < len(a) and a[n - 1] <= a[n]:
        n += 1
    return n


def is_inv(a):
    bad = [{a[i], a[j]} for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] > a[j]]
    return lambda o: [l for l, t in o if (set(lst(t)) in bad if lst(t) else not bad)]


def with_x(make, n):
    return any_of(lambda x: inv(make(int(x))) == n)


def has_x(a, k):
    return sum((a[i] > a[j]) for i in range(len(a)) for j in range(i + 1, len(a)) if k in (i, j))


from itertools import permutations
four = [inv(p) for p in permutations(range(4))]
SORT = {
    "c1": is_list([2, 5, 7]), "t1": is_list([4, 9, 6]), "c2": val(prefix([1, 4, 6, 3, 8])), "t2": val(prefix([2, 5, 7, 9, 4])),
    "c3": val(insertion_swaps([2, 5, 8, 9, 4])), "t3": val(insertion_swaps([1, 3, 6, 7, 5])),
    "c4": val(inv([3, 1, 2])), "t4": val(inv([3, 2, 1])), "c5": is_inv([2, 6, 4]), "t5": is_inv([5, 3, 8]),
    "c6": val(inv([3, 1, 4, 2])), "t6": val(inv([4, 2, 1, 3])), "c7": val(inv([5, 4, 3, 2, 1])), "t7": val(inv([6, 5, 4, 3, 2, 1])),
    "c8": val(inv([1, 2, 3, 4, 6, 5])), "t8": val(inv([1, 3, 2, 4, 6, 5])), "c9": val(inv([2, 5, 5, 3])), "t9": val(inv([4, 4, 1, 1])),
    "c10": text({"the swaps equal the inversion count": True, "the start order makes no difference": len(set(four)) == 1,
                 "a sorted list needs no swaps": inv([1, 2, 3, 4]) == 0, "one swap can remove two inversions": False}),
    "t10": text({"it makes at least 1 swap": min(four) >= 1, "it makes at most 6 swaps": max(four) <= 6, "it makes at most 4 swaps": max(four) <= 4,
                 "it makes 0 swaps when sorted": inv([1, 2, 3, 4]) == 0}),
    "c11": val(has_x([1, 6, 3, 8], 2)), "t11": val(has_x([2, 5, 7, 4], 3)),
    "c12": with_x(lambda x: [3, 5, x, 10, 8], 1), "t12": with_x(lambda x: [2, 6, x, 11, 9], 1),
    "c13": with_x(lambda x: [1, 5, x, 12, 10], 2), "t13": with_x(lambda x: [2, 6, x, 13, 9], 2),
    "p1": inv([6, 2, 5, 1, 4]), "p1b": inv([5, 3, 6, 2, 1]),
    "p2": with_x(lambda x: [2, 4, 6, 8, x, 12, 10], 3), "p2b": with_x(lambda x: [3, 6, 9, 12, x, 20, 15], 3),
    "p3": val(inv(list(range(10, 0, -1)))), "p3b": val(inv(list(range(12, 0, -1)))),
    "p4": sum(inv([1, 4, x, 10, 7]) == 2 for x in range(2, 10) if x not in (4, 7)),
    "p4b": sum(inv([2, 6, x, 13, 9]) == 2 for x in range(3, 13) if x not in (6, 9)),
}


# ------------------------------------------------------------------ random subsets, counted one by one
def subs(n, empty=False):
    s = range(1, n + 1)
    return [c for k in range(0 if empty else 1, n + 1) for c in combinations(s, k)]


def P(n, test, empty=False):
    S = subs(n, empty)
    return F(sum(bool(test(c)) for c in S), len(S))


def odd(c):
    return prod(c) % 2 == 1


def even(c):
    return prod(c) % 2 == 0


def setopt(base):
    return lambda o: [l for l, t in o if set(lst(t)) <= base]


def tex_val(t, m=None):
    """Value of a formula with powers of 2: $2^{6}(2^{3}-1)/(2^{9}-1)$ or $2^m(2^m-1)$ for a given m."""
    s = t.replace("$", "").replace(" ", "")
    if m is not None:
        s = re.sub(r"\^\{(\d*)m(-1)?\}", lambda k: "**(%s*%d%s)" % (k[1] or 1, m, k[2] or ""), s).replace("^m", "**(%d)" % m)
    s = re.sub(r"\^\{(\d+)\}", r"**\1", s)
    s = re.sub(r"(?<=[\d)])\(", "*(", s).replace("***(", "**(")
    if not re.fullmatch(r"[\d+\-*/()]+", s):
        raise ValueError("cannot read %r as %r" % (t, s))
    return eval(re.sub(r"(?<![*\d])(\d+)(?!\d)", r"F(\1)", s), {"F": F})      # only digits and + - * / ( )


def formula(want):
    return lambda o: [l for l, t in o if tex_val(t) == want]


def same_for_all_m(f):
    return lambda o: [l for l, t in o if all(tex_val(t, m) == f(m) for m in (1, 2, 3, 4))]


def count(n, test):
    return sum(bool(test(c)) for c in subs(n))


# complements, tested on every non-empty subset of {1..5} and {1..7}
COMP = {"all elements are odd": lambda c: all(x % 2 for x in c), "some element is odd": lambda c: any(x % 2 for x in c),
        "no element is odd": lambda c: not any(x % 2 for x in c), "one element is odd": lambda c: sum(x % 2 for x in c) == 1,
        "some element is 5 or more": lambda c: any(x >= 5 for x in c), "one element is 5 or more": lambda c: sum(x >= 5 for x in c) == 1,
        "all elements are 5 or more": lambda c: all(x >= 5 for x in c), "all elements are below 5": lambda c: all(x < 5 for x in c)}


def complement(event):
    return lambda o: [l for l, t in o if all(COMP[t](c) != event(c) for c in subs(7))]


SUBS = {
    "c1": setopt({2, 4, 7}), "t1": setopt({1, 3, 9}),
    "c2": text({"0 elements, yes": len(set()) == 0 and set() <= {5, 6}, "0 elements, no": False, "1 element, yes": False, "1 element, no": False}),
    "t2": text({"$\\{8\\}$ only": False, "$\\emptyset$ only": False, "$\\emptyset$ and $\\{8\\}$": len(subs(1, True)) == 2, "$8$ and $\\{8\\}$": False}),
    "c3": val(len(subs(5, True))), "t3": val(len(subs(6, True))), "c4": val(len(subs(4))), "t4": val(len(subs(3))),
    "c5": val(sum(x % 2 == 0 for x in range(1, 10))), "t5": val(sum(x % 2 == 0 for x in range(1, 16))),
    "c6": val(sum(x % 2 for x in range(1, 12))), "t6": val(sum(x % 2 for x in range(1, 14))),
    "c7": lambda o: [l for l, t in o if prod(lst(t)) % 2], "t7": lambda o: [l for l, t in o if prod(lst(t)) % 2],
    "c8": val(count(5, odd)), "t8": val(count(7, odd)), "c9": val(len(subs(3))), "t9": val(len(subs(5))),
    "c10": val(F(3, 8)), "t10": val(F(7, 10)), "c11": complement(even), "t11": complement(lambda c: any(x < 5 for x in c)),
    "c12": text({"the sample space has 31 results": len(subs(5)) == 31, "7 results have an odd product": count(5, odd) == 7,
                 "$P(\\text{even product})=\\tfrac{24}{32}$": P(5, even) == F(24, 32), "$P(\\text{even product})=\\tfrac{24}{31}$": P(5, even) == F(24, 31)}),
    "t12": text({"the sample space has 64 results": len(subs(6)) == 64, "7 results have an odd product": count(6, odd) == 7,
                 "$P(\\text{even product})=\\tfrac{56}{63}$": P(6, even) == F(56, 63), "$P(\\text{even product})=\\tfrac{57}{64}$": P(6, even) == F(57, 64)}),
    "c13": same_for_all_m(lambda m: 2**(2 * m) - 2**m), "t13": same_for_all_m(lambda m: 2**(3 * m) - 2**m),
    "p1": formula(P(9, lambda c: prod(c) % 3 == 0)), "p1b": formula(P(10, lambda c: prod(c) % 5 == 0)),
    "p2": count(8, even), "p2b": count(7, even),
    "p3": text({"$P(6\\in M)=\\tfrac{32}{63}$": P(6, lambda c: 6 in c) == F(32, 63), "$P(\\text{product of }M\\text{ is odd})=\\tfrac{1}{9}$": P(6, odd) == F(1, 9),
                "$P(M\\text{ has one element})=\\tfrac{6}{64}$": P(6, lambda c: len(c) == 1) == F(6, 64), "$P(6\\in M)=\\tfrac{1}{2}$": P(6, lambda c: 6 in c) == F(1, 2)}),
    "p3b": text({"$P(5\\in M)=\\tfrac{1}{2}$": P(5, lambda c: 5 in c) == F(1, 2), "$P(M\\text{ has one element})=\\tfrac{5}{31}$": P(5, lambda c: len(c) == 1) == F(5, 31),
                 "$P(\\text{product of }M\\text{ is even})=\\tfrac{24}{31}$": P(5, even) == F(24, 31), "$P(\\text{product of }M\\text{ is odd})=\\tfrac{8}{31}$": P(5, odd) == F(8, 31)}),
    "p4": P(6, even, True), "p4b": P(5, even, True),
}


# ------------------------------------------------------------------ linear algebra
def mul(A, B):
    return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]


def form(A, x):
    return sum(x[i] * A[i][j] * x[j] for i in range(len(x)) for j in range(len(x)))


def cen(n):
    return [[F(int(i == j)) - F(1, n) for j in range(n)] for i in range(n)]


def eye(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]


def tr(A):
    return sum(A[i][i] for i in range(len(A)))


def vec(t):
    m = re.fullmatch(r"\$(?:\\tfrac\{1\}\{\\sqrt(\d)\})?\((.*)\)\^T\$", t)
    v = [num(short(x)) for x in m[2].split(",")]
    return [float(x) / sqrt(int(m[1])) for x in v] if m[1] else v


def vectors(test):
    return lambda o: [l for l, t in o if test(vec(t))]


def eigenvalues(A):
    """All eigenvalues of a symmetric matrix: Jacobi rotations."""
    M = [[float(v) for v in r] for r in A]
    n = len(M)
    assert all(M[i][j] == M[j][i] for i in range(n) for j in range(n))
    for _ in range(60):
        for p in range(n):
            for q in range(p + 1, n):
                if abs(M[p][q]) < 1e-14:
                    continue
                t = 0.5 * atan2(2 * M[p][q], M[q][q] - M[p][p])
                c, s = cos(t), sin(t)
                for k in range(n):
                    M[k][p], M[k][q] = c * M[k][p] - s * M[k][q], s * M[k][p] + c * M[k][q]
                for k in range(n):
                    M[p][k], M[q][k] = c * M[p][k] - s * M[q][k], s * M[p][k] + c * M[q][k]
    return sorted(M[i][i] for i in range(n))


def top(A):
    """Largest and smallest x^T A x on the unit sphere, with a check on random unit vectors."""
    w, B, rnd = eigenvalues(A), [[float(v) for v in r] for r in A], random.Random(1)
    for _ in range(1500):
        x = [rnd.gauss(0, 1) for _ in B]
        q = form(B, x) / sum(v * v for v in x)
        assert w[0] - 1e-9 <= q <= w[-1] + 1e-9
    return F(round(w[-1] * 1000), 1000), F(round(w[0] * 1000), 1000)


def eig(A):
    def test(x):
        y = [sum(a * b for a, b in zip(r, x)) for r in A]
        return any(x) and x[0] * y[1] == x[1] * y[0]        # Ax has the direction of x (2 by 2)
    return test


def ray(A, x):
    return form(A, x) / sum(v * v for v in x)


def best(A):
    def rule(o):
        q = {l: float(form(A, vec(t))) for l, t in o}
        m = max(q.values())
        assert abs(m - float(top(A)[0])) < 1e-9
        return [l for l in q if abs(q[l] - m) < 1e-9]
    return rule


def ones(n, a, b):
    return [[F(a * int(i == j) + b) for j in range(n)] for i in range(n)]


DIAG = lambda *d: [[F(d[i]) if i == j else F(0) for j in range(len(d))] for i in range(len(d))]
C = {n: top(cen(n)) for n in (2, 3, 4, 5, 8)}
J = {n: top([[F(1, n)] * n for _ in range(n)]) for n in (2, 3, 5)}
dot = lambda x, y: sum(a * b for a, b in zip(x, y))
LA = {
    "c1": val(F(5)) if 3**2 + 4**2 == 5**2 else None, "t1": val(F(10)) if 6**2 + 8**2 == 10**2 else None,
    "c2": val(dot([1, 2, 3], [4, 0, -1])), "t2": val(dot([2, 1, 1], [1, 3, -2])),
    "c3": vectors(lambda x: dot(x, x) == 1), "t3": vectors(lambda x: dot(x, x) == 1),
    "c4": val(form(DIAG(2, 5), [1, 2])), "t4": val(form(DIAG(3, 1), [2, 1])),
    "c5": vectors(lambda x: sum(x) == 0), "t5": vectors(lambda x: sum(x) == 0),
    "c6": any_of(lambda a: 4 + a - 1 == 0), "t6": any_of(lambda a: a + 2 + 5 == 0),
    "c7": val(form(cen(2), [1, 3])), "t7": val(form(cen(2), [2, 6])),
    "c8": text({"$M^2=M$": mul(cen(4), cen(4)) == cen(4), "$M^2=I_4$": mul(cen(4), cen(4)) == eye(4), "the trace of $M$ is 3": tr(cen(4)) == 3, "the trace of $M$ is 4": tr(cen(4)) == 4}),
    "t8": text({"the trace of $M$ is 7": tr(cen(7)) == 7, "$M^3=M$": mul(cen(7), mul(cen(7), cen(7))) == cen(7),
                "$M$ has an inverse": any(sum(r) != 0 for r in cen(7)), "the trace of $M$ is 6": tr(cen(7)) == 6}),
    "c9": vectors(eig([[2, 1], [1, 2]])), "t9": vectors(eig([[3, 1], [1, 3]])),
    "c10": val(ray([[2, 1], [1, 2]], [1, 1])), "t10": val(F(ray([[4, 2], [2, 4]], [1, -1]))),
    "c11": val(top(DIAG(-4, 1, 3))[0]), "t11": val(top(DIAG(-7, 2, 4))[0]),
    "c12": val(C[3][1]), "t12": val(C[3][0]), "c13": best(DIAG(5, 2, 1)), "t13": best(DIAG(1, 3, 7)),
    "p1": top(ones(4, 2, 1))[0], "p1b": top(ones(3, 5, -1))[0],
    "p2": form(cen(4), [1, 2, 3, 6]), "p2b": form(cen(3), [2, 2, 5]),
    "p3": text({"The minimum of $x^TAx$ is $0$": all(v[1] == 0 for v in C.values()), "The maximum of $x^TAx$ is $n-1$": all(v[0] == n - 1 for n, v in C.items()),
                "Every unit $x$ with $\\mathbf{1}^Tx=0$ gives the maximum": all(ray(cen(3), x) == C[3][0] for x in ([1, -1, 0], [1, 1, -2], [3, -5, 2])),
                "The unit vector $\\tfrac{1}{\\sqrt n}\\mathbf{1}$ gives the maximum": ray(cen(3), [1, 1, 1]) == C[3][0]}),
    "p3b": text({"The maximum of $x^TPx$ is $n$": all(v[0] == n for n, v in J.items()), "The maximum of $x^TPx$ is $1$": all(v[0] == 1 for v in J.values()),
                 "The unit vector $\\tfrac{1}{\\sqrt n}\\mathbf{1}$ gives the maximum": ray([[F(1, 3)] * 3] * 3, [1, 1, 1]) == J[3][0],
                 "The minimum of $x^TPx$ is $-1$": any(v[1] == -1 for v in J.values())}),
    "p4": val(top([[4, 1], [1, 4]])[0]), "p4b": val(top([[1, 3], [3, 1]])[0]),
}


# ------------------------------------------------------------------ the four GATE questions
def exam_keys():
    f = lambda x: x**3 / 3 + F(7, 2) * x**2 + 10 * x + F(133, 2)
    e = closed(f, lambda x: (x + 2) * (x + 5), -8, 0)
    one = "".join(l for l, ok in zip("ABCD", (e["at_hi"] == [-5], e["at_lo"] == [-2], e["hi"] == F(133, 2),
                                             argmin(lambda x: x * x + 7 * x + 10, -8, 0) == F(-7, 2))) if ok)
    two = "".join(l for l, x in zip("ABCD", (10, 12, 14, 16)) if inv([1, 3, 5, 7, 9, 11, x, 15, 13]) == 2)
    # the same formulas for a small even n (h = n/2) must equal the count; then the pattern is the key
    opts = {"A": lambda h: F(2**h * (2**h - 1), 2**(2 * h)), "B": lambda h: F(2**h, 2**(2 * h)),
            "C": lambda h: F(2**h * (2**h - 1), 2**(2 * h) - 1), "D": lambda h: F(1, 2**(2 * h) - 1)}
    three = "".join(l for l, g in opts.items() if all(g(h) == P(2 * h, even) for h in (2, 3, 4)))
    return [one, two, three, str(max(v[0] for v in C.values()))]


RULES = dict(zip(FILES, (CALC, SORT, SUBS, LA)))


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
                if len(rec) == 4 and rec[3] == "NAT":
                    want = [F(x) for x in re.findall(r"-?\d+(?:\.\d+)?", rec[1].split("(")[0])]
                    got = [F(x) for x in (rule if isinstance(rule, tuple) else (rule,))]
                    if want != got:
                        bad.append("%s %s: printed %s, worked out %s" % (name, q, rec[1], got))
                    continue
                opts = rec[0]
                if [l.lower() for l, _ in opts] != list("abcd"):
                    raise ValueError("options are %s" % [l for l, _ in opts])
                got = rule(opts)
                m = re.match(r"\*\*(\([a-d]\)(?:, \([a-d]\))*)\*\*", rec[1]) if q[0] in "ct" else re.match(r"([A-D](?:, [A-D])*)$", rec[1])
                want = re.findall(r"[A-Da-d]", m[1]) if m else None
                if want != got:
                    bad.append("%s %s: printed %s, worked out %s" % (name, q, want, got))
                if q[0] == "p":        # the bold answer at the end of the solution must agree as well
                    end = re.findall(r"\(([A-D])\)", re.findall(r"\*\*(\([A-D]\)(?:, \([A-D]\))*)\*\*", rec[2])[-1]) if re.search(r"\*\*\([A-D]\)", rec[2]) else None
                    if end != got:
                        bad.append("%s %s: the solution ends with %s, worked out %s" % (name, q, end, got))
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
