"""Work out every answer key of Week 4, Day 5 by code and compare it with the key printed in the readings.

No printed key is trusted. For each check, twin and practice problem a rule below reads the option TEXTS
from the .md file, works out which are right, and the result must be the printed letters. The SQL queries are
run in SQLite on the printed tables, the functions are evaluated on their intervals, the systems are solved with
a counter, and both sorts are run. NAT answers are computed as numbers. A question without a rule, an
option text that a rule does not know, or a different letter stops the build.
Run: python3 verify_keys.py     (build_reader.py calls check() before it builds)
"""
from fractions import Fraction as F
import re
import sqlite3
from pathlib import Path

DAY = Path(__file__).resolve().parent
FILES = ("one-number", "missing-end", "triangular", "sort-looks")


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

# ------------------------------------------------------------------ SQL, run in SQLite on the printed tables
PLAYER = [("Abe", "Red", 40), ("Bea", "Blue", 55), ("Cid", "Red", 62), ("Dot", "Green", 30), ("Eli", "Blue", 70), ("Fay", "Red", 48)]


def db(q=None):
    con = sqlite3.connect(":memory:")
    con.execute("create table Player(name, team, points)")
    con.executemany("insert into Player values (?,?,?)", PLAYER)
    if q:
        for _, head, rows in tables(q["body"]):
            name = {"room": "Room", "flat": "Flat", "trip": "Trip", "id": "Score", "loan_number": "Loan"}[head[0]]
            con.execute("create table %s(%s)" % (name, ",".join(head)))
            con.executemany("insert into %s values (%s)" % (name, ",".join("?" * len(head))), [[int(c) if c.isdigit() else c for c in r] for r in rows])
    return con


def player_table():
    t = tables((DAY / "one-number.md").read_text())
    rows = next(r for _, h, r in t if h == ["name", "team", "points"])
    assert [(a, b, int(c)) for a, b, c in rows] == PLAYER


def query(q):
    m = re.search(r"```sql\n(.*?)```", q["body"], re.S) or re.search(r"`(SELECT .*?)`", q["body"], re.S)
    return m[1]


def rows_of(q):
    player_table()
    return db(q).execute(query(q)).fetchall()


def value(q):
    r = rows_of(q)
    assert len(r) == 1 and len(r[0]) == 1
    return F(str(r[0][0]))


def inner(q):
    sub = re.search(r"\((SELECT.*)\)", query(q), re.S)[1]
    return F(str(db(q).execute(sub).fetchone()[0]))


def nrows(q):
    return val(len(rows_of(q)))(q)


def one(f):
    return lambda q: val(f(q))(q)


def facts(table):
    """{option text: function of the question -> bool}"""
    return lambda q: text({t: f(q) for t, f in table.items()})(q)


def has(who):
    return lambda q: who in [r[0] for r in rows_of(q)]


def team_in(team):
    return lambda q: any(t == team for n, t, _ in PLAYER if has(n)(q))


def score_test(q):
    """the statements 'The test ... keeps k rows' of the practice"""
    con = db(q)
    return [l for l, t in q["opts"] if (lambda m: len(con.execute("select id from Score where " + m[1]).fetchall()) == int(m[2]))(re.match(r"The test (.*) keeps (\d+) rows?$", t))]


def score_queries(want):
    """options that are queries: right when they give the wanted ids on many random tables (ALL is worked out by hand)"""
    import random
    def rule(q):
        good = {l: True for l, _ in q["opts"]}
        rnd = random.Random(5)
        for _ in range(60):
            rows = [(i, rnd.choice("XYZ"), rnd.randint(1, 6)) for i in range(1, 8)] + [(8, "X", rnd.randint(1, 6))]
            con = sqlite3.connect(":memory:")
            con.execute("create table Score(id,grp,v)")
            con.executemany("insert into Score values (?,?,?)", rows)
            for l, t in q["opts"]:
                s = t.strip("`")
                if "ALL" in s:
                    got = {i for i, _, v in rows if all(v > w for _, _, w in rows)}
                else:
                    try:
                        got = {r[0] for r in con.execute(s)}
                    except sqlite3.OperationalError:
                        got = None
                good[l] = good[l] and got == want(rows)
        return [l for l in good if good[l]]
    return rule


def some_all(op, quant):
    """which comparison with MAX or MIN is the same as x op SOME/ALL (set)"""
    import itertools
    cmp = (lambda a, b: a > b) if op == ">" else (lambda a, b: a < b)
    def truth(o, agg):
        c = (lambda a, b: a > b) if o == ">" else (lambda a, b: a < b)
        return all(quant(cmp(x, s) for s in S) == c(x, agg(S)) for S in itertools.combinations(range(1, 6), 3) for x in range(0, 8))
    return text({"$x$ > the maximum": truth(">", max), "$x$ < the maximum": truth("<", max), "$x$ < the minimum": truth("<", min), "$x$ > the minimum": truth(">", min)})


ON = {
    "c1": nrows, "t1": lambda q: val(len(db().execute("SELECT SUM(points) FROM Player").fetchall()))(q),
    **{k: one(value) for k in ("c2", "t2", "c3", "t3", "c4", "t4")},
    "c5": one(inner), "t5": one(inner), "c6": nrows, "t6": nrows,
    "c7": val(len({max(5, 9) for _ in range(500)})), "t7": val(len({max(5, 9) for _ in range(80)})),
    "c8": facts({"The inner query gives the number 70.": lambda q: inner(q) == 70, "The outer query tests only Blue rows.": lambda q: False,
                 "The outer query tests all six rows.": lambda q: True, "The result holds the row of Eli.": has("Eli")}),
    "t8": facts({"The result can hold a Blue row.": team_in("Blue"), "The inner query gives the number 55.": lambda q: inner(q) == 55,
                 "The outer query tests only Blue rows.": lambda q: False, "The result holds a Red row.": team_in("Red")}),
    "c9": val(sum(p >= max(x for _, t, x in PLAYER if t == "Red") for _, _, p in PLAYER)),
    "t9": val(sum(p <= min(x for _, t, x in PLAYER if t == "Blue") for _, _, p in PLAYER)),
    "c10": nrows, "t10": nrows, "c11": some_all(">", any), "t11": some_all("<", all), "c12": nrows, "t12": nrows, "c13": nrows, "t13": nrows,
    "p1": lambda q: len(rows_of(q)), "p1b": lambda q: len(rows_of(q)), "p2": value, "p2b": value, "p3": score_test, "p3b": score_test,
    "p4": score_queries(lambda rows: {i for i, _, v in rows if v == max(w for _, _, w in rows)}),
    "p4b": score_queries(lambda rows: {i for i, _, v in rows if all(v > w for _, g, w in rows if g == "X")}),
}


# ------------------------------------------------------------------ functions on an interval
def poly(cs):
    return lambda x: sum(F(c) * F(x) ** (len(cs) - 1 - i) for i, c in enumerate(cs))


def crit(cs):
    """rational critical points of a cubic or a quadratic"""
    d = [F(c) * (len(cs) - 1 - i) for i, c in enumerate(cs[:-1])]
    if len(d) == 1:
        return []
    if len(d) == 2:
        return [-d[1] / d[0]]
    disc = d[1] ** 2 - 4 * d[0] * d[2]
    r = F(round(float(disc) ** 0.5))
    assert r * r == disc
    return sorted({(-d[1] - r) / (2 * d[0]), (-d[1] + r) / (2 * d[0])})


def study(f, a, b, left, right, cps):
    """ends a, b (left/right: True when the end belongs) -> dict with the extremes; checked against a fine grid"""
    cand = ([F(a)] if left else []) + [c for c in cps if a < c < b] + ([F(b)] if right else [])
    edge = ([] if left else [f(a)]) + ([] if right else [f(b)])
    vals = {c: f(c) for c in cand}
    hi, lo = max(vals.values(), default=None), min(vals.values(), default=None)
    mx = None if hi is None or any(e > hi for e in edge) else hi
    mn = None if lo is None or any(e < lo for e in edge) else lo
    N = 1200
    for i in range(1, N):
        v = f(a + F(i, N) * (F(b) - a))
        assert (mx is None or v <= mx) and (mn is None or v >= mn)
    return dict(cand=cand, max=mx, min=mn, amax=[c for c in cand if vals[c] == mx], amin=[c for c in cand if vals[c] == mn])


def P(cs, a, b, br):
    return study(poly(cs), a, b, br[0] == "[", br[1] == "]", crit(cs))


def edges(q, find):
    """a table with 'edge v' under a missing end: the candidate values are the other columns"""
    _, head, rows = tables(q["body"])[0]
    xs, vs = [F(x) for x in head[1:]], rows[0][1:]
    c = {x: F(v) for x, v in zip(xs, vs) if "edge" not in v}
    e = [F(v.replace("edge", "").strip()) for v in vs if "edge" in v]
    best = find(c.values())
    if find(list(c.values()) + e) != best:
        return None, []
    return best, [x for x in c if c[x] == best]


def where(xs):
    return "nowhere" if not xs else "at %s only" % xs[0] if len(xs) == 1 else "at " + " and ".join(map(str, xs))


def nroots(vals):
    assert all(vals)
    return sum((a > 0) != (b > 0) for a, b in zip(vals, vals[1:]))


def roots_table(lo):
    def rule(q):
        _, head, rows = tables(q["body"])[0]
        m = re.search(r"f\(x\)=x\^3-12x\+(\d+)", q["body"])
        f = poly([1, 0, -12, int(m[1])])
        xs = [int(x) for x in head[1:]]
        assert [int(v) for v in rows[0][1:]] == [f(x) for x in xs] and crit([1, 0, -12, 0]) == [-2, 2]
        return val(nroots([f(x) for x in xs if x >= lo]))(q)
    return rule


def in_set(ok):
    return lambda q: [l for l, t in q["opts"] if ok(num(t))]


def root_opt(cs):
    return lambda q: [l for l, t in q["opts"] if poly(cs)(num(t)) == 0]


def three_roots(cs):
    """how many integers c give three different real roots of cs + c: counted by the signs at the critical points"""
    f, (u, v) = poly(cs), crit(cs)
    return sum(f(-200) + c < 0 < f(u) + c and f(v) + c < 0 < f(200) + c for c in range(-150, 151))


def only(xs, x):
    return xs == [x]


SQ1, SQ2 = P([1, 0, 0], -3, 3, "(]"), P([1, 0, 0], -3, 3, "[)")
A1, A2 = P([1, -6, 9, 1], 0, 4, "(]"), P([2, -9, 12, 0], 0, 2, "[)")
RA1 = nroots([poly([1, -6, 9, 1])(x) for x in (F(1, 1000), 1, 3, 4)])
G1 = study(lambda x: x + F(4) / x, 1, 5, True, False, [F(2)])
G2 = study(lambda x: x + F(9) / x, 2, 9, False, True, [F(3)])
E1, E2 = P([1, -3, -9, 5], -2, 4, "[)"), P([2, -3, -12, 1], -2, 3, "[)")


def mm(g):
    fmt = lambda v: "%g" % float(v)      # noqa: E731
    def rule(q):
        out = []
        for l, t in q["opts"]:
            a = re.search(r"maximum is ([\d.]+)", t)
            b = re.search(r"minimum is ([\d.]+)", t)
            if (a[1] if a else None) == (None if g["max"] is None else fmt(g["max"])) and (b[1] if b else None) == (None if g["min"] is None else fmt(g["min"])):
                out.append(l)
        return out
    return rule


NO = {True: "there is none"}
ME = {
    "c1": in_set(lambda x: 2 < x <= 5), "t1": in_set(lambda x: -3 <= x < 1),
    "c2": in_set(lambda y: not any(-2 < s * float(y) ** .5 <= 1 for s in (1, -1))), "t2": in_set(lambda y: not any(-1 <= s * float(y) ** .5 < 3 for s in (1, -1))),
    "c3": lambda q: same("there is none" if P([2, 1], 0, 3, "(]")["min"] is None else "?")(q), "t3": lambda q: same("there is none" if P([2, 1], 0, 3, "[)")["max"] is None else "?")(q),
    "c4": val(len(P([1, 0, 0], -2, 2, "[]")["amax"])), "t4": val(len(P([1, 0, 0], -2, 2, "(]")["amax"])),
    "c5": text({"$f$ has its maximum at 3 only.": only(SQ1["amax"], 3), "$f$ has its maximum at −3 and 3.": SQ1["amax"] == [-3, 3],
                "$f$ has its minimum at 0 only.": only(SQ1["amin"], 0), "$f$ has no absolute maximum.": SQ1["max"] is None}),
    "t5": text({"$f$ has no absolute maximum.": SQ2["max"] is None, "$f$ has its maximum at −3 only.": only(SQ2["amax"], -3),
                "$f$ has its maximum at 3 only.": only(SQ2["amax"], 3), "$f$ has its minimum at 0 only.": only(SQ2["amin"], 0)}),
    "c6": same("only %s" % [x for x in (1, 4) if 1 < x < 6][0]), "t6": same("only −%d" % -[x for x in (-2, 3) if -4 < x < 3][0]),
    "c7": val(len(P([1, 0, -12, 0], -3, 3, "(]")["cand"])), "t7": val(len(P([1, 0, -12, 0], -1, 6, "[)")["cand"])),
    "c8": lambda q: same((lambda v: "there is none" if v is None else "it is %s" % v)(edges(q, max)[0]))(q),
    "t8": lambda q: same((lambda v: "there is none" if v is None else "it is %s" % v)(edges(q, max)[0]))(q),
    "c9": lambda q: same(where(edges(q, min)[1]))(q), "t9": lambda q: same(where(edges(q, max)[1]))(q),
    "c10": root_opt([1, -4, 1, 6]), "t10": root_opt([1, 2, -5, -6]),
    "c11": same({0: "none", 1: "exactly one"}[nroots([5, -3])]), "t11": same({0: "none", 1: "exactly one"}[nroots([2, 9])]),
    "c12": roots_table(-2), "t12": roots_table(-5),
    "c13": same(["never", "once", "twice"][nroots([80, -20, 50])]), "t13": same(["never", "once", "twice"][nroots([-4, 9, 3])]),
    "p1": text({"$f$ has its maximum at 1 only": only(A1["amax"], 1), "$f$ has its minimum at 3 only": only(A1["amin"], 3), "$f$ has no root in $(0,4]$": A1["min"] > 0 and RA1 == 0,
                "$f$ has exactly one critical point in $(0,4]$": len([c for c in crit([1, -6, 9, 1]) if 0 < c < 4]) == 1}),
    "p1b": text({"$f$ has its minimum at 0 only": only(A2["amin"], 0), "$f$ has its minimum at 2 only": only(A2["amin"], 2), "$f$ has its maximum at 1 only": only(A2["amax"], 1),
                 "$f$ has no root in $[0,2)$": poly([2, -9, 12, 0])(0) != 0}),
    "p2": three_roots([1, 0, -12, 0]), "p2b": three_roots([1, 0, -3, 0]), "p3": mm(G1), "p3b": mm(G2), "p4": E1["max"] - E1["min"], "p4b": E2["max"] - E2["min"],
}


# ------------------------------------------------------------------ triangular systems, solved with a counter
def back(U, b):
    n, x, c = len(U), [F(0)] * len(U), dict(mul=0, add=0, div=0, rows=[])
    for i in range(n - 1, -1, -1):
        t, m = F(b[i]), 0
        for j in range(i + 1, n):
            t -= U[i][j] * x[j]
            m += 1
        c["mul"] += m
        c["add"] += m
        c["rows"].append(m)
        c["div"] += U[i][i] != 1
        x[i] = t / U[i][i]
    return x, c


def work(n, d=2):
    U = [[d if i == j else 3 if j > i else 0 for j in range(n)] for i in range(n)]
    x, c = back(U, range(1, n + 1))
    assert all(sum(U[i][j] * x[j] for j in range(n)) == i + 1 for i in range(n))
    return c


def upper(q):
    out = []
    for l, t in q["opts"]:
        a = [int(x) for x in re.findall(r"-?\d+", t)]
        out += [l] if len(a) == 4 and a[2] == 0 else []
    return out


def step(p, r, m):
    new = [b - m * a for a, b in zip(p, r)]
    assert new[0] == 0
    return same("$[%s]$" % ",".join(map(str, new)))


def order(count):
    """the exponent k for which count(2n)/count(n) is close to 2^k for a large n"""
    n = 10 ** 6
    r = count(2 * n) / count(n)
    k = min(range(6), key=lambda e: abs(float(r) - 2 ** e))
    assert abs(float(r) / 2 ** k - 1) < 0.01
    return same({0: "$O(1)$", 1: "$O(n)$"}.get(k, "$O(n^%d)$" % k))


def matmul(n):
    return sum(1 for i in range(n) for j in range(n) for k in range(n))


W10, W12 = work(10), work(12)
TR = {
    "c1": val(sum(i == j for i in range(4) for j in range(4))), "t1": val(sum(i == j for i in range(6) for j in range(6))),
    "c2": val(sum(i > j for i in range(4) for j in range(4))), "t2": val(sum(i > j for i in range(5) for j in range(5))), "c3": upper, "t3": upper,
    "c4": val(F(6, 2)), "t4": lambda q: [l for l, t in q["opts"] if num(t.replace(r"\frac{1}{2}", "1/2")) == F(2, 4)],
    "c5": step([2, 3, 1], [6, 1, 5], 3), "t5": step([1, 2, 4], [5, 3, 6], 5),
    "c6": val(back([[2, 1], [0, 4]], [11, 12])[0][0]), "t6": val(back([[3, -1], [0, 5]], [4, 10])[0][0]),
    "c7": val(back([[1, 2, -1], [0, 1, 0], [0, 0, 1]], [6, 4, 3])[0][0]), "t7": val(back([[1, -1, 2], [0, 1, 0], [0, 0, 1]], [9, 2, 2])[0][0]),
    "c8": val(work(4)["rows"][-1]), "t8": val(work(6)["rows"][-1]), "c9": val(work(4)["mul"]), "t9": val(work(5)["mul"]),
    "c10": val(sum(range(1, 21))), "t10": val(sum(range(1, 11))), "c11": val(F(200 ** 2, 100 ** 2)), "t11": val(F(200 ** 3, 100 ** 3)),
    "c12": order(lambda n: F(n * n, 2) + 50 * n), "t12": order(lambda n: F(n ** 3, 3) + 9 * n * n),
    "c13": val(F(30 ** 3, 3) / F(30 ** 2, 2)), "t13": val(F(60 ** 3, 3) / F(60 ** 2, 2)),
    "c14": order(lambda n: F(n * (n - 1), 2)), "t14": order(lambda n: F(n)),
    "p1": lambda q: work(50)["mul"] + work(50)["div"], "p1b": lambda q: work(40)["mul"] + work(40)["div"],
    "p2": lambda q: order(lambda n: F(n * (n - 1)))(q) if 2 * work(9)["mul"] == 9 * 8 else [], "p2b": lambda q: order(lambda n: F(n ** 3))(q) if matmul(7) == 7 ** 3 else [],
    "p3": text({"It uses 45 multiplications": W10["mul"] == 45, "It uses 45 additions or subtractions": W10["add"] == 45,
                "It needs 10 divisions even when all diagonal entries are 1": work(10, 1)["div"] == 10, "With 20 unknowns it uses 90 multiplications": work(20)["mul"] == 90}),
    "p3b": text({"It uses 72 multiplications": W12["mul"] == 72, "It uses at most 12 divisions": W12["div"] <= 12, "The last row needs no multiplication": W12["rows"][0] == 0,
                 "With 24 unknowns it uses 132 multiplications": work(24)["mul"] == 132}),
    "p4": back([[1, 1, -3, 2], [0, 1, 2, -1], [0, 0, 3, -1], [0, 0, 0, 2]], [10, 5, 3, 6])[0][0],
    "p4b": back([[1, -2, 1, 1], [0, 2, -1, 1], [0, 0, 2, 1], [0, 0, 0, 3]], [1, 7, 8, 6])[0][0],
}


# ------------------------------------------------------------------ both sorts, run with counters
def ins(A):
    """(comparisons of each insertion, swaps)"""
    A, looks, swaps = list(A), [], 0
    for i in range(1, len(A)):
        j, c = i, 0
        while j > 0:
            c += 1
            if A[j - 1] <= A[j]:
                break
            A[j - 1], A[j] = A[j], A[j - 1]
            swaps, j = swaps + 1, j - 1
        looks.append(c)
    assert A == sorted(A)
    return looks, swaps


def bub(A, stop=False):
    """(comparisons of each pass, swaps of each pass)"""
    A, looks, swaps = list(A), [], []
    for last in range(len(A) - 1, 0, -1):
        s = 0
        for j in range(last):
            if A[j] > A[j + 1]:
                A[j], A[j + 1] = A[j + 1], A[j]
                s += 1
        looks.append(last)
        swaps.append(s)
        if stop and not s:
            break
    assert A == sorted(A)
    return looks, swaps


def arr(q):
    return [int(x) for x in re.search(r"\[([\d, ]+)\]", q["body"])[1].split(",")]


def key_test(q):
    return [l for l, t in q["opts"] if len(re.findall(r"A\[[^\]]+\]", t)) == 2 and re.search(r"[<>]", t)]


def rising(q):
    a = arr(q)
    return val(sum(x < y for x, y in zip(a, a[1:])))(q)


def total(q):
    return val(sum(ins(arr(q))[0]))(q)


def last(q):
    return val(ins(arr(q))[0][-1])(q)


def extreme(find):
    def rule(q):
        d = {l: sum(ins([int(x) for x in t.strip("[]").split(",")])[0]) for l, t in q["opts"]}
        return [l for l in d if d[l] == find(d.values())]
    return rule


Q1, Q2, S6, R4 = [1, 2, 4, 3, 5, 6], [2, 1, 3, 4], [1, 2, 3, 4, 5, 6], [4, 3, 2, 1]
SL = {
    "c1": key_test, "t1": key_test, "c2": rising, "t2": rising, "c3": lambda q: val(ins(arr(q))[1])(q), "t3": lambda q: val(ins(arr(q))[1])(q),
    "c4": val(bub(range(7))[0][0]), "t4": val(bub(range(9))[0][0]), "c5": val(sum(bub(range(6))[0])), "t5": val(sum(bub(range(7))[0])),
    **{k: (lambda q: val(sum(bub(arr(q), True)[0]))(q)) for k in ("c6", "t6", "c7", "t7")}, "c8": last, "t8": last, "c9": last, "t9": last,
    "c10": total, "t10": val(sum(ins(range(12))[0])), "c11": total, "t11": total, "c12": total, "t12": total,
    "c13": text({"Insertion sort makes 5 key comparisons.": sum(ins(S6)[0]) == 5, "Bubble sort without a stop rule makes 15 key comparisons.": sum(bub(S6)[0]) == 15,
                 "Bubble sort with the early stop makes 10 key comparisons.": sum(bub(S6, True)[0]) == 10, "Insertion sort makes at least one swap.": ins(S6)[1] >= 1}),
    "t13": text({"Insertion sort makes only 3 swaps.": ins(R4)[1] == 3, "Insertion sort makes 6 key comparisons.": sum(ins(R4)[0]) == 6,
                 "Bubble sort without a stop rule makes 6 swaps.": sum(bub(R4)[1]) == 6, "Bubble sort without a stop rule makes 4 key comparisons.": sum(bub(R4)[0]) == 4}),
    "c14": val(sum(ins(list(range(18)) + [19, 18])[0])), "t14": val(sum(ins([1, 0] + list(range(2, 30)))[0])),
    "p1": lambda q: sum(ins(arr(q))[0]), "p1b": lambda q: sum(ins(arr(q))[0]), "p2": lambda q: sum(bub(arr(q), True)[0]), "p2b": lambda q: sum(bub(arr(q), True)[0]),
    "p3": text({"$N_1=15$ and $N_2=6$": (sum(bub(Q1)[0]), sum(ins(Q1)[0])) == (15, 6), "Insertion sort on Q performs exactly one swap": ins(Q1)[1] == 1,
                "$N_1=N_2$": sum(bub(Q1)[0]) == sum(ins(Q1)[0]), "In insertion sort on Q every comparison is followed by a swap": sum(ins(Q1)[0]) == ins(Q1)[1]}),
    "p3b": text({"$N_1=6$ and $N_2=4$": (sum(bub(Q2)[0]), sum(ins(Q2)[0])) == (6, 4), "$N_1=2N_2$": sum(bub(Q2)[0]) == 2 * sum(ins(Q2)[0]),
                 "Insertion sort on Q performs exactly two swaps": ins(Q2)[1] == 2, "In bubble sort on Q the second pass makes no swap": bub(Q2)[1][1] == 0}),
    "p4": extreme(max), "p4b": extreme(min),
}


def exam_keys():
    """2025 Q.33 is run on the printed table; 2026 Q.27 and 2026 Q.49 are worked out statement by statement"""
    t = (DAY / "one-number.md").read_text().split("## Reading")[0]
    q33 = len(db(dict(body=t)).execute(query(dict(body=t))).fetchall())
    f = poly([1, -3, 0, 2])
    s = P([1, -3, 0, 2], -1, 3, "(]")
    q27 = [nroots([f(F(-9, 10)), f(0)]) == 2, only(s["amin"], 2), only(s["amax"], 0), f(1) == 0]
    # the matrix is triangular already: no multiplier is different from 0; what is left is back substitution
    q12 = order(lambda n: F(n * (n - 1), 2))(dict(opts=[("A", "$O(n)$"), ("B", "$O(n^2)$"), ("C", "$O(n^3)$"), ("D", "$O(n^4)$")]))
    a = [1, 2, 3, 5, 4]
    n2 = sum(ins(a)[0])
    q49 = []
    for stop in (False, True):         # the key must be the same with and without an early stop
        n1 = sum(bub(a, stop)[0])
        q49.append([(n1, n2) == (10, 4), n1 > n2, ins(a)[1] == 1, n1 > sum(bub(a, stop)[1]) and n2 > ins(a)[1]])
    assert q49[0] == q49[1]
    L = lambda v: "".join(l for l, x in zip("ABCD", v) if x)      # noqa: E731
    return [str(q33), L(q27), "".join(q12), L(q49[0])]


RULES = dict(zip(FILES, (ON, ME, TR, SL)))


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
