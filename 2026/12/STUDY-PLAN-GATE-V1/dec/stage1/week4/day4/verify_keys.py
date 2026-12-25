"""Work out every answer key of Week 4, Day 4 by code and compare it with the key printed in the readings.

No printed key is trusted. For each check, twin and practice problem a rule below reads the option TEXTS
from the .md file, works out which are right, and the result must be the printed letters. Binary search,
the solutions of an equation, the game trees and the fits are run or listed, not taken from a formula of the reading. NAT answers are computed as numbers. A question without a rule, an
option text that a rule does not know, or a different letter stops the build.
Run: python3 verify_keys.py     (build_reader.py calls check() before it builds)
"""
from fractions import Fraction as F
from itertools import product as cart
import re
from pathlib import Path

DAY = Path(__file__).resolve().parent
FILES = ("binary-search", "positive-solutions", "alpha-beta", "least-squares")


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
            cells = [c.strip().replace("$", "") for c in line.strip("|").split("|")]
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


# ------------------------------------------------------------------ binary search, by running it
def run(keys, y):
    """(keys compared, found, the ranges after each miss)"""
    low, high, seen, ranges = 0, len(keys) - 1, [], []
    while low <= high:
        mid = (low + high) // 2
        seen.append(keys[mid])
        if keys[mid] == y:
            return seen, True, ranges
        low, high = (low, mid - 1) if y < keys[mid] else (mid + 1, high)
        ranges.append((low, high))
    return seen, False, ranges


def absent(n):
    """numbers of comparisons for every gap of a sorted array of n keys"""
    A = range(0, 2 * n, 2)
    return [len(run(A, y)[0]) for y in range(-1, 2 * n, 2)]


def found(n):
    A = range(0, 2 * n, 2)
    return [len(run(A, y)[0]) for y in A]


def left(n):
    """how many keys can be left after one miss in a range of n keys"""
    return {b - a + 1 for y in range(-1, 2 * n, 2) for a, b in run(range(0, 2 * n, 2), y)[2][:1]}


def arr(q):
    return [int(x) for x in re.search(r"\[([\d, ]+)\]", q["body"])[1].split(",")]


def is_sorted(q):
    return [l for l, t in q["opts"] if (lambda a: all(x < y for x, y in zip(a, a[1:])))([int(x) for x in t.strip("[]").split(",")])]


def mid_of(lo, hi):
    def rule(q):
        assert "positions %d to %d" % (lo, hi) in q["body"]
        keys = [int(c) for c in tables(q["body"])[0][2][0][1:]]
        return val(keys[(lo + hi) // 2])(q)
    return rule


def yof(q):
    return int(re.search(r"\$y=(\d+)\$", q["body"])[1])


def first_range(q):
    return same("%d to %d" % run(arr(q), yof(q))[2][0])(q)


def seq(q):
    return same(", ".join(map(str, run(arr(q), yof(q))[0])))(q)


def seq_table(q):
    return same(", ".join(map(str, run([int(c) for c in tables(q["body"])[0][2][0][1:]], yof(q))[0])))(q)


def sizes(n):
    return lambda q: [l for l, t in q["opts"] if int(t) in left(n)]


def next_range(lo, hi, side):
    mid = (lo + hi) // 2
    return (lo, mid - 1) if side == "less" else (mid + 1, hi)


def range_words(lo, hi, side):
    a, b = next_range(lo, hi, side)
    n = b - a + 1
    return same("low %d, high %d: %s" % (a, b, "empty" if n <= 0 else ("one key" if n == 1 else "%d keys" % n)))


def smallest_n(limit):
    n = 1
    while max(absent(n + 1)) <= limit:
        n += 1
    return n


A20, A12, A63, A64, A31 = absent(20), absent(12), absent(63), absent(64), absent(31)
BS = {
    "c1": is_sorted, "t1": is_sorted, "c2": val(60), "t2": val(90), "c3": mid_of(2, 7), "t3": mid_of(4, 8), "c4": first_range, "t4": first_range,
    "c5": seq, "t5": seq, "c6": val(max(left(40))), "t6": val(max(left(25))), "c7": sizes(8), "t7": sizes(6),
    "c8": same("%d to %d" % next_range(0, 14, "greater")), "t8": same("%d to %d" % next_range(10, 20, "less")),
    "c9": range_words(6, 6, "less"), "t9": range_words(3, 3, "greater"),
    "c10": val(max(absent(50))), "t10": val(max(absent(200))), "c11": val(smallest_n(5)), "t11": val(smallest_n(6)),
    "c12": val(max(absent(600)) - max(absent(300))), "t12": val(max(absent(1200)) - max(absent(300))),
    "c13": text({"No search needs more than 5 comparisons.": max(A20) <= 5, "Every absent key needs exactly 5 comparisons.": set(A20) == {5},
                 "Some absent key needs only 4 comparisons.": 4 in A20, "Some absent key needs 6 comparisons.": 6 in A20}),
    "t13": text({"Every absent key needs exactly 4 comparisons.": set(A12) == {4}, "Some absent key needs only 3 comparisons.": 3 in A12,
                 "Some absent key needs 5 comparisons.": 5 in A12, "No search needs more than 4 comparisons.": max(A12) <= 4}),
    "c14": val(max(found(100))), "t14": val(max(found(500))),
    "p1": max(absent(600)) + max(absent(90)), "p1b": max(absent(300)) + max(absent(40)), "p2": min(absent(100)), "p2b": min(absent(40)),
    "p3": text({"Every $y$ that is not in A needs exactly 6 comparisons": set(A63) == {6}, "With one more key in A, the maximum number of comparisons is still 6": max(A64) == 6,
                "Exactly 32 keys of A are found only with the 6th comparison": found(63).count(6) == 32, "The key at position 32 is found with the first comparison": found(63)[32] == 1}),
    "p3b": text({"The key at position 14 is found with the first comparison": found(31)[14] == 1, "Exactly 8 keys of A are found with the 4th comparison": found(31).count(4) == 8,
                 "The maximum number of comparisons for a $y$ that is not in A is 5": max(A31) == 5, "Some $y$ that is not in A needs only 4 comparisons": 4 in A31}),
    "p4": seq_table, "p4b": seq_table,
}


# ------------------------------------------------------------------ solutions of an equation, by listing them
def sols(k, n, lows=None, at_most=False):
    lows = lows or [0] * k
    return [x for x in cart(range(n + 1), repeat=k) if (sum(x) <= n if at_most else sum(x) == n) and all(a >= b for a, b in zip(x, lows))]


def cnt(*a, **k):
    return val(len(sols(*a, **k)))


def lists(low):
    def rule(q):
        n = int(re.search(r"=(\d+)\$", q["body"])[1])
        return [l for l, t in q["opts"] if (lambda x: sum(x) == n and min(x) >= low)([int(v) for v in t.strip("$()").split(",")])]
    return rule


def prob_pos(k, n):
    return F(len(sols(k, n, [1] * k)), len(sols(k, n)))


def row(q):
    r = re.search(r"row ([★|]+)", q["body"])[1]
    return same("$(%s)$" % ",".join(str(len(g)) for g in r.split("|")))(q)


def choose(n, k):
    return sum(bin(m).count("1") == k for m in range(2 ** n))


def about(n):
    al, po = sols(3, n), sols(3, n, [1] * 3)
    return al, po, [x for x in al if x[0] == 0]


T10, T8 = about(10), about(8)
PS = {
    "c1": lists(0), "t1": lists(0), "c2": lists(1), "t2": lists(1), "c3": cnt(2, 4), "t3": cnt(2, 6), "c4": val(prob_pos(2, 5)), "t4": val(prob_pos(2, 8)),
    "c5": val(choose(7, 2)), "t5": val(choose(6, 3)), "c6": row, "t6": row, "c7": row, "t7": row, "c8": cnt(3, 6), "t8": cnt(3, 4),
    "c9": cnt(4, 10), "t9": cnt(3, 8), "c10": cnt(3, 8, [1] * 3), "t10": cnt(3, 10, [1] * 3), "c11": cnt(4, 9, [1] * 4), "t11": cnt(3, 7, [1] * 3),
    "c12": cnt(3, 7, [2, 0, 0]), "t12": cnt(3, 8, [3, 1, 0]), "c13": val(prob_pos(3, 6)), "t13": val(prob_pos(3, 5)),
    "c14": cnt(2, 4, at_most=True), "t14": cnt(2, 5, at_most=True),
    "p1": len(sols(4, 12, [2] * 4)), "p1b": len(sols(3, 15, [3] * 3)), "p2": val(1 - prob_pos(3, 7)), "p2b": val(1 - prob_pos(3, 4)),
    "p3": text({"There are 66 non-negative solutions": len(T10[0]) == 66, "More than half of the non-negative solutions are positive": 2 * len(T10[1]) > len(T10[0]),
                "Exactly 10 non-negative solutions have $x_1=0$": len(T10[2]) == 10,
                "There are as many positive solutions as non-negative solutions of $x_1+x_2+x_3=7$": len(T10[1]) == len(sols(3, 7))}),
    "p3b": text({"There are 36 non-negative solutions": len(T8[0]) == 36, "More than half of the non-negative solutions are positive": 2 * len(T8[1]) > len(T8[0]),
                 "Exactly 9 non-negative solutions have $x_1=0$": len(T8[2]) == 9,
                 "There are as many positive solutions as non-negative solutions of $x_1+x_2+x_3=5$": len(T8[1]) == len(sols(3, 5))}),
    "p4": len(sols(3, 8, [1] * 3, True)), "p4b": len(sols(3, 7, [1] * 3, True)),
}


# ------------------------------------------------------------------ game trees, by running minimax and alpha-beta
INF = float("inf")


def minimax(t, mx):
    return t if not isinstance(t, list) else (max if mx else min)(minimax(c, not mx) for c in t)


def ab(t, mx=True, a=-INF, b=INF, path=(), seen=None):
    """(value, the set of leaf places that were looked at); left to right, a cut also when the bounds are equal"""
    seen = set() if seen is None else seen
    if not isinstance(t, list):
        seen.add(path)
        return t, seen
    best = -INF if mx else INF
    for i, c in enumerate(t):
        v = ab(c, not mx, a, b, path + (i,), seen)[0]
        if mx:
            best = max(best, v)
            a = max(a, best)
        else:
            best = min(best, v)
            b = min(b, best)
        if b <= a:
            break
    return best, seen


def places(t, path=()):
    return [path] if not isinstance(t, list) else [p for i, c in enumerate(t) for p in places(c, path + (i,))]


def skipped(t, mx=True):
    v, seen = ab(t, mx)
    assert v == minimax(t, mx)
    return len(places(t)) - len(seen)


GRID = [F(k, 2) for k in range(-40, 41)]


def cut_set(make, place, mx=True):
    """The values of the letter for which the leaf at this place is not looked at, as the option texts write a set."""
    ok = [z for z in GRID if place not in ab(make(z), mx)[1]]
    if not ok or len(ok) == len(GRID):
        return "none" if not ok else "all"
    i, j = GRID.index(ok[0]), GRID.index(ok[-1])
    assert ok == GRID[i:j + 1]
    return r"(-\infty,%s]" % ok[-1] if i == 0 else r"[%s,\infty)" % ok[0]


def cut(make, place, letter="x", mx=True):
    def rule(q):
        s = cut_set(make, place, mx)
        if s in ("none", "all"):
            return same("for %s value of $%s$" % ("no" if s == "none" else "every", letter))(q)
        got = [l for l, t in q["opts"] if t.replace(letter + r"\in", "") == "$%s$" % s]
        assert len(got) == 1, s
        return got
    return rule


def leaves_table(q):
    return [[int(x) for x in r[1].split(",")] for r in tables(q["body"])[0][2]]


def child_cuts(kids, bound, mx):
    """a node with this bound: how many of its children are pruned"""
    return skipped([bound, kids], not mx)


def b_facts(a, first):
    """what holds for every way to fill the rest: root MAX [a, B, more], B = [first, u, v]"""
    vals = [(minimax([first, u, v], False), minimax([a, [first, u, v], w], True)) for u in range(-12, 13, 3) for v in range(-12, 13, 3) for w in (-9, 4, 11)]
    seen = ab([a, [first, 1, 1]])[1]
    return vals, (1, 1) in seen


V8, more8 = b_facts(8, 3)
V2, more2 = b_facts(2, 7)
MX = lambda z: [[3, 7], [z, 2, 9]]          # noqa: E731
MXb = lambda z: [[4, 1], [z, 3, 6]]         # noqa: E731


def best_order(m, n):
    """fewest leaves over random utilities with the best order: the best MIN node first, its smallest leaf first"""
    out = set()
    for shift in range(5):
        t = [[(i * n + j) * 7 % (m * n + 1 if (m * n + 1) % 7 else m * n + 2) + shift for j in range(n)] for i in range(m)]
        t = sorted((sorted(c) for c in t), key=min, reverse=True)
        out.add(len(ab(t)[1]))
    assert len(out) == 1
    lower = n + m - 1      # every leaf of one MIN node and one leaf of each other are needed to prove the root value
    assert out == {lower}
    return lower


def interval(op, a):
    def rule(q):
        ok = []
        for l, t in q["opts"]:
            m = re.fullmatch(r"\$([\[(])(-\\infty|-?\d+),(\\infty|-?\d+)([\])])\$", t)
            lo = -INF if "inf" in m[2] else int(m[2])
            hi = INF if "inf" in m[3] else int(m[3])
            if all(((lo < z or (m[1] == "[" and z == lo)) and (z < hi or (m[4] == "]" and z == hi))) == op(z, a) for z in GRID):
                ok.append(l)
        return ok
    return rule


def at_most(first):
    vals = {minimax([first, u, v], False) for u in range(-20, 21) for v in (-20, 0, 20)}
    assert max(vals) == first and len(vals) > 1
    return same("It is at most %d" % first)


AB = {
    "c1": val(len(places([[0] * 2] * 3))), "t1": val(len(places([[0] * 4] * 2))), "c2": val(min(5, -3, 0, 2)), "t2": val(min(4, -1, 7, -6)),
    "c3": val(minimax([7, 3, 9], False)), "t3": val(minimax([8, 6, 11], False)),
    "c4": lambda q: val(minimax(leaves_table(q), True))(q), "t4": lambda q: val(minimax(leaves_table(q), True))(q),
    "c5": val(minimax([[3, 8], [5, 1]], False)), "t5": val(minimax([[2, 6], [9, 4]], False)), "c6": at_most(5), "t6": at_most(9),
    "c7": val(child_cuts([9, 3, 6, 1], 4, False)), "t7": val(child_cuts([8, 7, 5, 2], 5, False)),
    "c8": val(child_cuts([2, 7, 4, 9], 6, True)), "t8": val(child_cuts([6, 1, 8, 3], 5, True)),
    "c9": text({"$B$ is at most 3.": all(b <= 3 for b, _ in V8), "$B$ is exactly 3.": all(b == 3 for b, _ in V8), "The other two children of $B$ are pruned.": not more8,
                "The root is less than 8.": any(r < 8 for _, r in V8)}),
    "t9": text({"$B$ is at least 7.": all(b >= 7 for b, _ in V2), "$B$ is at most 7.": all(b <= 7 for b, _ in V2), "The other two children of $B$ are pruned.": not more2,
                "The second child of $B$ is looked at.": more2}),
    "c10": interval(lambda z, a: z >= a, 4), "t10": interval(lambda z, a: z <= a, -1),
    "c11": cut(lambda z: [6, [z, 8]], (1, 1)), "t11": cut(lambda z: [3, [z, 5]], (1, 1)),
    "c12": cut(lambda z: [[8, z], [5, 0]], (1, 1), "y"), "t12": cut(lambda z: [[7, z], [3, 0]], (1, 1), "y"),
    "c13": cut(lambda z: [[4, z], [6, 0]], (1, 1), "y"), "t13": cut(lambda z: [[2, z], [5, 0]], (1, 1), "y"),
    "c14": cut(lambda z: [5, [z, 0]], (1, 1), "x", False), "t14": cut(lambda z: [2, [z, 0]], (1, 1), "x", False),
    "p1": lambda q: skipped(leaves_table(q)), "p1b": lambda q: skipped(leaves_table(q)),
    "p2": cut(lambda z: [[6, z, 9], [4, 0]], (1, 1)), "p2b": cut(lambda z: [[9, z, 7], [5, 0]], (1, 1)),
    "p3": text({"For $z=5$ the leaves 2 and 9 are pruned": skipped(MX(5), False) == 2, "For $z=7$ the leaves 2 and 9 are pruned": skipped(MX(7), False) == 2,
                "For $z=8$ the value of the root is 8": minimax(MX(8), False) == 8, "For every $z$ the value of the root is 7": all(minimax(MX(z), False) == 7 for z in GRID)}),
    "p3b": text({"For $z=4$ the leaves 3 and 6 are pruned": skipped(MXb(4), False) == 2, "For $z=2$ the leaves 3 and 6 are pruned": skipped(MXb(2), False) == 2,
                 "For every $z$ the value of the root is 4": all(minimax(MXb(z), False) == 4 for z in GRID), "For $z=9$ the value of the root is 9": minimax(MXb(9), False) == 9}),
    "p4": best_order(4, 5), "p4b": best_order(3, 7),
}


# ------------------------------------------------------------------ least squares: the lowest point of the error, checked on both sides
def err(pts, w, b=0):
    return sum((F(y) - w * x - b) ** 2 for x, y in pts)


def slope(pts):
    """the lowest point of the parabola through three values of E, not the formula of the reading"""
    e0, e1, e2 = err(pts, 0), err(pts, 1), err(pts, 2)
    a = (e2 - 2 * e1 + e0) / 2
    w = -(e1 - e0 - a) / (2 * a)
    assert err(pts, w) < min(err(pts, w - F(1, 1000)), err(pts, w + F(1, 1000)))
    return w


def slope_b(pts):
    n = len(pts)
    mx, my = F(sum(x for x, _ in pts), n), F(sum(y for _, y in pts), n)
    w = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, y in pts)
    e = err(pts, w, my - w * mx)
    h = F(1, 1000)
    assert all(e <= err(pts, w + i * h, my - w * mx + j * h) for i in (-1, 0, 1) for j in (-1, 0, 1))
    return w


def pts_of(q):
    return [(int(a), int(b)) for a, b in re.findall(r"\((-?\d+),(-?\d+)\)", q["body"])]


def pts_table(q):
    _, head, rows = tables(q["body"])[0]
    return list(zip([int(c.replace("−", "-")) for c in head[1:]], [int(c.replace("−", "-")) for c in rows[0][1:]]))


def res(x, y, w):
    return y - w * x


def two_slopes(q):
    p = pts_of(q)
    return same("%.1f and %.1f" % (slope(p), slope_b(p)))(q)


def keeps(base, changes):
    w = slope(base)
    return text({t: slope(p) == w for t, p in changes.items()})


C11, T11, Q3, Q3b = [(1, 2), (2, 5)], [(1, 3), (3, 5)], [(1, 3), (2, 1), (3, 2)], [(1, 2), (2, 2), (4, 3)]
on = (5, 5 * slope(C11))
RQ, RQb = [res(x, y, slope(Q3)) for x, y in Q3], [res(x, y, slope(Q3b)) for x, y in Q3b]
ANY = [(-2, 3), (1, 4), (3, -1)], [(1, 1), (2, 5)], [(4, 1), (-1, 2), (0, 3), (2, 2)]


def shift(k):
    """new slope after y -> y + k x, for several data sets, as an option text"""
    d = {slope([(x, y + k * x) for x, y in p]) - slope(p) for p in ANY}
    assert d == {F(k)}
    return same("$w%+d$" % k)


LS = {
    "c1": val(3 * -2), "t1": val(-4 * -3), "c2": val(2 * 4), "t2": val(3 * 5), "c3": val(res(2, 5, 2)), "t3": val(res(3, 4, 2)),
    "c4": val(err([(-1, 4)], -1)), "t4": val(err([(-2, 1)], -2)), "c5": lambda q: val(err(pts_table(q), 2))(q), "t5": lambda q: val(err(pts_table(q), 3))(q),
    "c6": lambda q: val(sum(x * y for x, y in pts_of(q)))(q), "t6": lambda q: val(sum(x * y for x, y in pts_of(q)))(q),
    "c7": lambda q: val(sum(x * x for x, y in pts_of(q)))(q), "t7": lambda q: val(sum(x * x for x, y in pts_of(q)))(q),
    "c8": lambda q: val(slope(pts_of(q)))(q), "t8": lambda q: val(slope(pts_of(q)))(q), "c9": val(slope([(2, 5), (4, 9)])), "t9": val(slope([(1, 4), (3, 7)])),
    "c10": val(-F(2) * F(1, 2) / -1), "t10": val(F(6, 10) / 3),
    "c11": keeps(C11, {"Multiply both $y$ values by 2.": [(x, 2 * y) for x, y in C11], "Add the point $(0,5)$.": C11 + [(0, 5)], "Add the point $(1,0)$.": C11 + [(1, 0)],
                       "Add a point that lies on the fitted line.": C11 + [on]}),
    "t11": keeps(T11, {"Add the point $(0,-4)$.": T11 + [(0, -4)], "Multiply both $x$ values by 2.": [(2 * x, y) for x, y in T11],
                       "Multiply all $x$ and all $y$ values by 2.": [(2 * x, 2 * y) for x, y in T11], "Add the point $(3,0)$.": T11 + [(3, 0)]}),
    "c12": val(F(2 + 3 + 7, 3)), "t12": val(F(1 + 6 + 8, 3)), "c13": two_slopes, "t13": two_slopes,
    "p1": lambda q: slope(pts_table(q)), "p1b": lambda q: slope(pts_table(q)),
    "p2": lambda q: err(pts_of(q), slope(pts_of(q))), "p2b": lambda q: err(pts_of(q), slope(pts_of(q))),
    "p3": text({"$r_1+2r_2+3r_3=0$": RQ[0] + 2 * RQ[1] + 3 * RQ[2] == 0, "$r_1+r_2+r_3=0$": sum(RQ) == 0,
                "The point $(0,10)$, added to the data, would not change $w$": slope(Q3 + [(0, 10)]) == slope(Q3),
                "If all $x$ values are doubled, $w$ is doubled": slope([(2 * x, y) for x, y in Q3]) == 2 * slope(Q3)}),
    "p3b": text({"$r_1+r_2+r_3=0$": sum(RQb) == 0, "$r_1+2r_2+4r_3=0$": RQb[0] + 2 * RQb[1] + 4 * RQb[2] == 0,
                 "If all $y$ values are doubled, $w$ is halved": slope([(x, 2 * y) for x, y in Q3b]) == slope(Q3b) / 2,
                 "If all $x$ values are doubled, $w$ is halved": slope([(2 * x, y) for x, y in Q3b]) == slope(Q3b) / 2}),
    "p4": shift(2), "p4b": shift(-3),
}


def exam_keys():
    bs = max(absent(1000))
    p = prob_pos(4, 20)
    c = lambda n, k: F(1) if k == 0 else c(n - 1, k - 1) * n / k      # noqa: E731
    ps = "".join(l for l, v in zip("ABCD", (c(19, 3) / c(23, 3), c(20, 4) / c(24, 4), c(20, 3) / c(23, 3), c(19, 4) / c(24, 4))) if v == p)
    x = cut_set(lambda z: [2, [z, 1]], (1, 1))
    y = cut_set(lambda z: [[5, z], [2, 0]], (1, 1))
    opts = ((r"[1,\infty)", r"(-\infty,2]"), (r"(-\infty,2]", r"(-\infty,5]"), (r"(-\infty,2]", r"[2,\infty)"), (r"[1,\infty)", r"(-\infty,5]"))
    w = slope([(-1, 1), (2, -5), (3, 5)])
    return [str(bs), ps, "".join(l for l, o in zip("ABCD", opts) if o == (x, y)), "%.3f" % w]


RULES = dict(zip(FILES, (BS, PS, AB, LS)))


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
