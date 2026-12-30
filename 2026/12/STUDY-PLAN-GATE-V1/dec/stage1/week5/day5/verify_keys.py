"""Work out every answer key of Week 5, Day 5 by code and compare it with the key printed in the readings.

No printed key is trusted. For each check, twin and practice problem a rule below reads the option TEXTS and the
queries, numbers and vectors from the .md file, works out which options are right, and the result must be the printed
letters. Queries run in SQLite, probabilities are areas (Simpson's rule), orthonormal vectors are exact fractions, and
searches are run step by step with their comparisons and steps counted. A question without a rule, an option text that a
rule does not know, or a different letter stops the build.
Run: python3 verify_keys.py     (build_reader.py calls check() before it builds)
"""
from fractions import Fraction as F
import math
import random
import re
import sqlite3
import sys
from pathlib import Path

sys.path.append(str(Path.home() / ".cache/review-html/py"))      # python3 -m pip install --target ~/.cache/review-html/py sympy
import sympy as sp      # noqa: E402

DAY = Path(__file__).resolve().parent
FILES = ("size-of-group", "floor-pieces", "kept-directions", "reach-the-middle")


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


# ------------------------------------------------------------------ SQL: every query runs in SQLite
def db(name, head, rows):
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE %s(%s)" % (name, ",".join(head)))
    con.executemany("INSERT INTO %s VALUES(%s)" % (name, ",".join("?" * len(head))),
                    [[int(c) if re.fullmatch(r"-?\d+", str(c)) else c for c in r] for r in rows])
    return con


def first_named(name, cap):
    return next(t for t in tables(re.sub(r"^> ?", "", (DAY / f"{name}.md").read_text(), flags=re.M)) if t[0] == cap)


def sql_of(q):
    m = re.search(r"```sql\n(.*?)```", q["body"], re.S) or re.search(r"`(SELECT [^`]*)`", q["body"])
    return m[1]




def rows_of(q, table=None):
    sql = sql_of(q)
    if table is None:
        _, head, printed = first_named("size-of-group", "Song")
        con = db("Song", head, printed)
    else:
        (_, head, printed), = tables(q["body"])
        con = db(re.search(r"FROM (\w+)", sql)[1], head, printed)
    return con.execute(sql).fetchall()


def row_count(q):
    return val(len(rows_of(q)))(q)


def in_row(q):
    """the second column in the row of this album, or of the song with this id"""
    m = re.search(r"row of (Sun|Sea|Ice)", q["body"]) or re.search(r"song (?:with id )?(\d)", q["body"])
    key = int(m[1]) if m[1].isdigit() else m[1]
    return val(dict(rows_of(q))[key])(q)


def visible(q):
    def ok(sql):
        cols, by = re.fullmatch(r"`SELECT (.*) FROM Song GROUP BY (\w+)`", sql).groups()
        return all(c.strip() == by or re.fullmatch(r"(COUNT|MIN|MAX|SUM|AVG)\((\w+|\*)\)", c.strip()) for c in cols.split(","))
    return [l for l, t in q["opts"] if ok(t)]


def song_facts(q):
    got = rows_of(q)
    def ok(t):
        if m := re.fullmatch(r"It returns (\d+) rows\.", t):
            return len(got) == int(m[1])
        if m := re.fullmatch(r"The song (\d) has n = (\d)\.", t):
            return (int(m[1]), int(m[2])) in got
        m = re.fullmatch(r"The song (\d) is missing\.", t)
        return int(m[1]) not in dict(got)
    return [l for l, t in q["opts"] if ok(t)]


def outcome(q):
    try:
        n = len(rows_of(q))
        want = "It returns %d rows." % n if n else "It returns no rows."
    except sqlite3.OperationalError as e:
        assert "no such column" in str(e), e
        want = "It gives an error."
    return same(want)(q)


def key_counts(q):
    ns = sorted((n for _, n in rows_of(q)), reverse=True)
    return text({"4, 2 and 1": ns == [4, 2, 1], "Only the count 1": set(ns) == {1}, "Only the count 7": set(ns) == {7},
                 "4 for four songs, 2 for two songs, 1 for one song": ns == [4] * 4 + [2, 2, 1]})(q)


def tags(q):
    vals = re.split(r", | and ", re.search(r"tags are (.*?)\. What", q["body"])[1])
    con = db("Note", ["id", "tag"], [])
    con.executemany("INSERT INTO Note VALUES(?,?)", [(i, None if v == "NULL" else v) for i, v in enumerate(vals)])
    return same("%d and %d" % con.execute("SELECT COUNT(*), COUNT(tag) FROM Note").fetchone())(q)


rnd = random.Random(4)


def emp(f):
    """the queries that give, on 40 random tables, every employee with f(pays of the own team)"""
    def rule(q):
        good = []
        data = [[(i, rnd.choice("KLM"), rnd.randint(1, 9)) for i in range(1, rnd.randint(4, 9))] for _ in range(40)]
        for l, sql in q["opts"]:
            if all(sorted(db("Emp", ["id", "team", "pay"], d).execute(sql.strip("`")).fetchall()) == [(i, f([p for _, t2, p in d if t2 == t])) for i, t, _ in d] for d in data):
                good.append(l)
        return good
    return rule


SG = {"c1": row_count, "t1": row_count, "c2": in_row, "t2": in_row, "c3": in_row, "t3": in_row, "c4": visible, "t4": visible, "c5": row_count, "t5": row_count, "c6": in_row, "t6": in_row,
      "c7": row_count, "t7": row_count, "c8": song_facts, "t8": song_facts, "c9": key_counts, "t9": row_count, "c10": row_count, "t10": row_count, "c11": tags, "t11": tags, "c12": in_row, "t12": in_row,
      "c13": outcome, "t13": outcome, "p1": lambda q: len(rows_of(q, 1)), "p1b": lambda q: len(rows_of(q, 1)), "p2": lambda q: rows_of(q, 1)[0][0], "p2b": lambda q: rows_of(q, 1)[0][0],
      "p3": emp(sum), "p3b": emp(max), "p4": lambda q: len(rows_of(q, 1)), "p4b": lambda q: len(rows_of(q, 1))}


# ------------------------------------------------------------------ the floor and the exponential density
def ev(s, L=None):
    """the value of a printed expression; \\lambda gets the value L"""
    s = s.strip().strip("$").replace("−", "-").replace(r"\left", "").replace(r"\right", "").replace(r"\cdot", "*")
    while r"\frac" in s:
        s, n = re.subn(r"\\frac\s*(\{[^{}]*\}|\d)\s*(\{[^{}]*\}|\d)", lambda m: "((%s)/(%s))" % (m[1].strip("{}"), m[2].strip("{}")), s)
        assert n, s
    s = re.sub(r"\\ln\s*(\d+)", r"log(\1)", s).replace(r"\ln", "log").replace(r"\lambda", "L")
    s = re.sub(r"e\^\{([^{}]*)\}", r"exp(\1)", s).replace("^", "**").replace("{", "(").replace("}", ")")
    s = re.sub(r"(?<=[\d)])\s*(?=[a-zA-Z(])", "*", s)
    if not re.fullmatch(r"(?:log|exp|L|[\d.()*/+\- ])+", s):
        raise ValueError("cannot read %r" % s)
    return float(eval(s, dict(log=math.log, exp=math.exp, L=L)))


def area(a, b, rate):
    """the area below rate * e^(-rate x) from a to b, by Simpson's rule"""
    a = max(a, 0)
    b = min(b, a + 45 / rate)
    if b <= a:
        return 0.0
    n = 4000
    h = (b - a) / n
    f = lambda x: rate * math.exp(-rate * x)
    return h / 3 * (f(a) + f(b) + 4 * sum(f(a + h * i) for i in range(1, n, 2)) + 2 * sum(f(a + h * i) for i in range(2, n, 2)))


INF = float("inf")


def prob(cond, rate):
    """P(condition on X or on Y = floor X)"""
    cond = cond.replace(r"\lfloor X\rfloor", "Y").replace(" ", "")
    if m := re.fullmatch(r"(\d+)\\leX<(\d+)", cond):
        return area(int(m[1]), int(m[2]), rate)
    v, op, k = re.fullmatch(r"([XY])(=|<|\\ge|\\le)(\d+)", cond).groups()
    k = int(k)
    if v == "Y":
        return {"=": lambda: area(k, k + 1, rate), "<": lambda: area(0, k, rate), "\\ge": lambda: area(k, INF, rate), "\\le": lambda: area(0, k + 1, rate)}[op]()
    return {"=": lambda: 0.0, "<": lambda: area(0, k, rate), "\\ge": lambda: area(k, INF, rate), "\\le": lambda: area(0, k, rate)}[op]()


def isv(want, L=None):
    return lambda q: [l for l, t in q["opts"] if abs(ev(t, L) - want) < 1e-7]


def rate_of(b):
    if m := re.search(r"mean \$(.*?)\$", b):
        return 1 / ev(m[1])
    return ev((re.search(r"rate \$(.*?)\$", b) or re.search(r"rate (\d+)", b))[1])


def asked_p(q):
    r = rate_of(q["body"])
    return isv(prob(re.findall(r"What is \$P\((.*)\)\$\?", q["body"])[-1], r))(q)


def piece(q):
    k = int(re.search(r"rfloor=(-?\d+)", q["body"])[1])
    pts = [F(i, 8) for i in range(-80, 80)]
    def ok(t):
        a, r1, r2, b = re.fullmatch(r"\$(-?\d+)(<|\\le) ?x(<|\\le) ?(-?\d+)\$", t).groups()
        inside = lambda x: (int(a) < x or r1 != "<" and int(a) == x) and (x < int(b) or r2 != "<" and x == int(b))
        return all(inside(x) == (math.floor(x) == k) for x in pts)
    return [l for l, t in q["opts"] if ok(t)]


def one_side(q):
    k, s = re.search(r"to(\d+)\^([+-])", q["body"]).groups()
    return val(math.floor(int(k) + (F(1, 1000) if s == "+" else F(-1, 1000))))(q)


def cont(q):
    def ok(t):
        x, e = F(re.fullmatch(r"\$x=(-?[\d.]+)\$", t)[1]), F(1, 10 ** 6)
        return math.floor(x - e) == math.floor(x) == math.floor(x + e)
    return [l for l, t in q["opts"] if ok(t) != ("not continuous" in q["body"])]


def claims(q):
    r = rate_of(q["body"])
    def ok(t):
        s = re.sub(r"P\(([^()]*)\)", lambda m: "(%.12f)" % prob(m[1], r), t.strip("$"))
        a, op, b = re.fullmatch(r"([^=<>]*)([=<>])([^=<>]*)", s).groups()
        a, b = ev(a), ev(b)
        return {"=": abs(a - b) < 1e-7, "<": a < b - 1e-7, ">": a > b + 1e-7}[op]
    return [l for l, t in q["opts"] if ok(t)]


def ratio(q):
    a, b = map(int, re.search(r"\\frac\{P\(Y=(\d)\)\}\{P\(Y=(\d)\)\}", q["body"]).groups())
    hits = [isv(area(a, a + 1, L) / area(b, b + 1, L), L)(q) for L in (0.4, 1.3, 2.1)]
    assert hits[0] == hits[1] == hits[2]
    return hits[0]


def from_series(q):
    r, c = re.search(r"\\left\((.*?)\\right\)\^k\\cdot(\\frac\d\d)", q["body"]).groups()
    p = lambda k: ev(r) ** k * ev(c)
    assert abs(sum(p(k) for k in range(200)) - 1) < 1e-9
    return isv(sum(p(k) for k in range(int(re.search(r"ge(\d)\)\$\?", q["body"])[1]), 200)))(q)


def rate_fits(q):
    def ok(t):
        L = ev(t)
        if "is half of" in q["body"]:
            return L > 0 and abs(area(1, 2, L) - area(0, 1, L) / 2) < 1e-7
        return L > 0 and abs(area(0, 1, L) - ev(re.search(r"P\(Y=0\)=(.*?)\$", q["body"])[1])) < 1e-7
    return [l for l, t in q["opts"] if ok(t)]


def rounded(q):
    k = int(re.search(r"Then \$P\(Y=(\d)\)", q["body"])[1])
    return round(area(k, k + 1, rate_of(q["body"])), 3)


def floor_int(q):
    a, b = re.search(r"int_\{?(-?\d+)\}?\^\{?(\d+)\}?", q["body"]).groups()
    n = 100
    return sum(F(math.floor(int(a) + F(2 * i + 1, 2 * n)), n) for i in range((int(b) - int(a)) * n))


def parity(q):
    r, s = rate_of(q["body"]), 0 if "is even" in q["body"] else 1
    return isv(sum(area(k, k + 1, r) for k in range(s, 60, 2)))(q)


e_ = F(1, 10 ** 6)
f_ = lambda x: F(x) - math.floor(F(x))
g_ = lambda x: math.floor(F(x)) + math.floor(-F(x))
XS = [F(i, 7) for i in range(-40, 40)]
FP = {"c1": lambda q: val(math.floor(F(re.search(r"lfloor(-?[\d.]+)", q["body"])[1])))(q), "c2": piece, "t2": piece, "c3": one_side, "t3": one_side, "c4": cont, "t4": cont,
      "c5": lambda q: isv(1 / F(re.search(r"mean (\d+)", q["body"])[1]))(q), "t5": lambda q: isv(1 / F(re.search(r"rate (\d+)", q["body"])[1]))(q), "c6": asked_p, "t6": asked_p, "c7": asked_p, "t7": asked_p,
      "c8": claims, "t8": claims, "c9": lambda q: isv(math.exp(-ev(re.search(r"lambda=(.*?)\$", q["body"])[1])))(q), "c10": ratio, "t10": ratio, "c11": from_series, "t11": from_series,
      "c12": asked_p, "t12": asked_p, "c13": rate_fits, "t13": rate_fits, "p1": rounded, "p1b": rounded, "p2": floor_int, "p2b": floor_int, "p3": parity, "p3b": parity,
      "p4": text({"$f(x+1)=f(x)$ for every $x$": all(f_(x + 1) == f_(x) for x in XS), r"$0\le f(x)<1$ for every $x$": all(0 <= f_(x) < 1 for x in XS),
                  "$f$ is continuous at $x=2$": abs(f_(2 - e_) - f_(2)) < F(1, 100), "$f(-0.25)=0.25$": f_("-0.25") == F("0.25")}),
      "p4b": text({"$g(3)=0$": g_(3) == 0, "$g(2.5)=-1$": g_("2.5") == -1, "$g$ is continuous at $x=0$": g_(e_) == g_(0) == g_(-e_), r"$\lim_{x\to0}g(x)=-1$": g_(e_) == -1 == g_(-e_)})}
FP["t1"], FP["t9"] = FP["c1"], FP["c9"]


# ------------------------------------------------------------------ orthonormal vectors, with exact fractions
def ortho(n):
    """n orthonormal columns with fractions: I - 2 v v^T / v^T v"""
    v = sp.Matrix([1, 2, -1, 3, 1, -2, 2, 1, -3, 1, 2, 1][:n])
    H = sp.eye(n) - sp.Rational(2, (v.T * v)[0]) * v * v.T
    assert H.T * H == sp.eye(n)
    return [H[:, i] for i in range(n)]


def psum(k, n):
    us = ortho(n)
    return us, sum((u * u.T for u in us[:k]), sp.zeros(n, n))


def mats(s):
    return [sp.Matrix([[sp.Rational(c.strip()) for c in r.split("&")] for r in m.split(r"\\")]) for m in re.findall(r"\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}", s.replace("−", "-"))]


def ismat(want):
    return lambda q: [l for l, t in q["opts"] if mats(t)[0] == want]


def outer(q):
    x = mats(q["body"])[0]
    return ismat(x * x.T)(q)


def size(q):
    n = int(re.search(r"mathbb R\^(\d+)", q["body"])[1])
    x = sp.ones(n, 1)
    m = x * x.T if "$xx^T$" in q["body"] else x.T * x
    return same(r"$%d\times%d$" % m.shape)(q)


def lin(s, V):
    """7u_1-2u_2, 3u, v, 0: a vector; a bare number stays a number"""
    if s == "The zero vector":
        return 0 * next(iter(V.values()))
    s = s.strip("$")
    if re.fullmatch(r"-?\d+", s):
        return sp.Integer(s)
    out = 0 * next(iter(V.values()))
    parts = re.findall(r"([+-]?)(\d*)(u_1|u_2|u|v|w)", s)
    assert "".join("".join(p) for p in parts) == s, s
    for sg, c, n in parts:
        out += (-1 if sg == "-" else 1) * int(c or 1) * V[n]
    return out


def onto_u(q):
    u, w = ortho(3)[:2]
    b = q["body"]
    if m := re.search(r"u\^Tv=(\d+)", b):
        v = int(m[1]) * u + 4 * w
    elif m := re.search(r"v=(\d+)u", b):
        v = int(m[1]) * u
    else:
        assert "$uu^Tu$" in b
        v = u
    V = dict(u=u, v=v)
    return [l for l, t in q["opts"] if (lambda x: isinstance(x, sp.MatrixBase) and x == u * u.T * v)(lin(t, V))]


def two_products(q):
    u, w = ortho(4)[:2]
    if "squared length of $u_1+u_2$" in q["body"]:
        return val(F(int(((u + w).T * (u + w))[0])))(q)
    assert "$u_1^T(u_1+u_2)$" in q["body"]
    return val(F(int((u.T * (u + w))[0])))(q)


def keeps(q):
    u1, u2, w = ortho(4)[:3]
    V = dict(u_1=u1, u_2=u2, w=w)
    v = lin(re.search(r"\$v=(.*?)\$", q["body"])[1], V)
    A = u1 * u1.T + u2 * u2.T
    return [l for l, t in q["opts"] if lin(t, V) == A * v]


def axes(q):
    idx = [int(i) for i in re.findall(r"e_(\d)e_\d\^T", q["body"])]
    A = sum((sp.eye(3)[:, i - 1] * sp.eye(3)[:, i - 1].T for i in idx), sp.zeros(3, 3))
    return ismat(A * mats(q["body"])[0])(q)


def kn(q):
    k, n = re.search(r"projection sum of (\d+) orthonormal vectors in \$\\mathbb R\^(\d+)", q["body"]).groups()
    return psum(int(k), int(n))[1], int(n)


def dims(n, null=None, rank=None):
    return next(psum(k, n)[1] for k in range(1, n + 1) if null is None or n - psum(k, n)[1].rank() == null)


US2, A2 = psum(2, 5)
US3, A3 = psum(3, 3)
US8, A8 = psum(3, 8)
B8 = sp.eye(8) - A8
US6, A6 = psum(2, 6)
C6 = sp.eye(6) - 2 * A6


def scaled(q):
    n = int(re.search(r"mathbb R\^(\d+)", q["body"])[1])
    cs = [int(c if c.strip("+-") else c + "1") for c in re.findall(r"([+-]?\d*)u_\du_\d\^T", q["body"])]
    assert len(cs) == 3
    M = sum((c * u * u.T for c, u in zip(cs, ortho(n))), sp.zeros(n, n))
    return int((M * M).trace())


def lengths(q):
    m = mats(q["body"])
    u1, u2, v = m[0] / 3, m[1] / 3, m[2]
    assert (u1.T * u2)[0] == 0 and (u1.T * u1)[0] == 1 == (u2.T * u2)[0]
    p = u1 * (u1.T * v)[0] + u2 * (u2.T * v)[0]
    p = v - p if "v-Av" in q["body"] else p
    return int((p.T * p)[0])


def eigs(q):
    vals = [F(x) for x in re.findall(r"-?\d+", re.search(r"eigenvalues (.*?)\.", q["body"].replace("−", "-"))[1])]
    D = sp.diag(*[int(v) for v in vals])
    sing = sorted(F(int(sp.sqrt(k))) for k, m in (D.T * D).eigenvals().items() for _ in range(m))
    return [l for l, t in q["opts"] if sorted(F(x) for x in t.replace("−", "-").split(", ")) == sing]


KD = {"c1": outer, "t1": outer, "c2": size, "t2": size, "c3": onto_u, "t3": onto_u, "c4": onto_u, "t4": onto_u, "c5": two_products, "t5": two_products, "c6": keeps, "t6": keeps, "c7": axes, "t7": axes,
      "c8": text({"$A^T=A$": A2.T == A2, "$A^2=A$": A2 * A2 == A2, "$A=I$": A2 == sp.eye(5), "$Au_1=u_1$": A2 * US2[0] == US2[0]}),
      "t8": text({"$A=I$": A3 == sp.eye(3), r"$Av=0$ for some $v\neq0$": A3.rank() < 3, "$A^2=A$": A3 * A3 == A3, "$A$ has an inverse": A3.det() != 0}),
      "c9": lambda q: (lambda A, n: val(n - (A - sp.eye(n)).rank())(q))(*kn(q)), "t9": lambda q: (lambda A, n: val(n - A.rank())(q))(*kn(q)),
      "c10": lambda q: val(int(kn(q)[0].trace()))(q), "t10": lambda q: val(int((mats(q["body"])[0] * mats(q["body"])[0].T).trace()))(q),
      "c11": lambda q: val(kn(q)[0].rank())(q), "t11": lambda q: val((sp.Matrix([1, 2, 0, 3, 1, 1][:int(re.search(r"R\^(\d)", q["body"])[1])]) * sp.Matrix([1, 2, 0, 3, 1, 1]).T).rank())(q),
      "c12": lambda q: val(int(kn(q)[0].det()))(q), "t12": lambda q: val(int(kn(q)[0].det()))(q), "c13": eigs, "t13": eigs,
      "p1": text({"$B^2=B$": B8 * B8 == B8, "The rank of $B$ is 5": B8.rank() == 5, "$Bu_1=u_1$": B8 * US8[0] == US8[0], "$AB=0$": A8 * B8 == sp.zeros(8, 8)}),
      "p1b": text({"$C^2=I$": C6 * C6 == sp.eye(6), "$C$ has an inverse": C6.rank() == 6, "$Cu_1=u_1$": C6 * US6[0] == US6[0], "The trace of $C$ is 4": C6.trace() == 4}),
      "p2": lengths, "p2b": lengths, "p3": scaled, "p3b": scaled,
      "p4": lambda q: val(int(dims(int(re.search(r"R\^\{(\d+)\}", q["body"])[1]), null=int(re.search(r"dimension (\d+)", q["body"])[1])).trace()))(q),
      "p4b": lambda q: (lambda tr, nu: [l for l, t in q["opts"] if int(num(t)) >= tr and int(num(t)) <= 12 and int(num(t)) - psum(tr, int(num(t)))[1].rank() == nu])(*[int(x) for x in re.search(r"trace is (\d+), and its null space has the dimension (\d+)", q["body"]).groups()])}


# ------------------------------------------------------------------ searches, step by step
def search(a, y):
    """binary search with the left middle: (found, comparisons with y, steps in a linked list)"""
    lo, hi, here, comps, steps = 0, len(a) - 1, 0, 0, 0
    while lo <= hi:
        m = (lo + hi) // 2
        steps += abs(m - here)
        here = m
        comps += 1
        if a[m] == y:
            return True, comps, steps
        if y > a[m]:
            lo = m + 1
        else:
            hi = m - 1
    return False, comps, steps


def worst(n):
    """the largest number of comparisons over all keys, present or not"""
    memo = {0: 0}
    def w(k):
        if k not in memo:
            m = (k - 1) // 2
            memo[k] = 1 + max(w(m), w(k - 1 - m))
        return memo[k]
    return w(n)


for _n in range(1, 70):
    assert worst(_n) == max(search(list(range(1, 2 * _n, 2)), y)[1] for y in range(0, 2 * _n + 1))


def growth(f):
    """the order of growth of a counted cost, from f(n), f(2n), f(4n)"""
    n = 1 << 14
    a, b, c = f(n), f(2 * n), f(4 * n)
    if a == b == c:
        return "$O(1)$"
    if b - a == c - b and b - a <= 2:
        return r"$O(\log n)$"
    r = b / a
    if abs(r - 2) < 0.01:
        return "$O(n)$"
    if 2.05 < r < 2.3:
        return r"$O(n\log n)$"
    assert abs(r - 4) < 0.05, (a, b, c)
    return "$O(n^2)$"


def grows(f):
    return lambda q: [l for l, t in q["opts"] if t.replace(", not less", "") == growth(f)]


walk_mid = lambda n: (n + 1) // 2 - 1
linear = lambda n: n


def address(q):
    a, b, i = map(int, re.search(r"address (\d+), and each item needs (\d+) bytes.*index (\d+)", q["body"], re.S).groups())
    return val(a + sum(b for _ in range(i)))(q)


def away(q):
    k = int(re.search(r"item (\d+)(?: away|\?)", q["body"])[1])
    return val(len(range(1, k)) if "linked list" in q["body"] else 1)(q)


def mid_away(q):
    n = int(re.search(r"has (\d+) items", q["body"])[1])
    a = list(range(1, n + 1))
    return val(next(k for k in a if len(a[:k - 1]) == len(a[k:])) - 1)(q)


def where(q):
    """where can 40 be, when the middle is 55: tried with many lists"""
    m, y = map(int, re.search(r"middle item is (\d+), and you look for (\d+)", q["body"]).groups())
    sides = set()
    for _ in range(400):
        a = rnd.sample([v for v in range(1, 100) if v not in (m, y)], 5) + [m, y]
        a = sorted(a) if "increasing" in q["body"] else rnd.sample(a, 7)
        if a[3] == m:
            sides.add("left" if a.index(y) < 3 else "right")
    return same({"left": "Only left of the middle", "right": "Only right of the middle", "leftright": "On either side", "": "Nowhere"}["".join(sorted(sides))])(q)


def result(q):
    y, lst = re.search(r"looks for (\d+) in the list (.*?)\.", q["body"]).groups()
    ok, c, _ = search([int(x) for x in lst.split(", ")], int(y))
    return same("It finds the %s with %s." % (y, {1: "one comparison", 2: "two comparisons", 3: "three comparisons"}[c]) if ok else "It misses the %s." % y)(q)


def rules_out(kind):
    """for every middle value and every other y of that kind of array: is one side always impossible?"""
    seen = {}
    for _ in range(6000):
        a = rnd.sample(range(1, 12), 7)
        if kind == "In increasing order":
            a.sort()
        elif kind == "In decreasing order":
            a.sort(reverse=True)
        elif kind.startswith("First all even"):
            a.sort(key=lambda x: x % 2)
        else:
            assert kind == "In any order", kind
        for i, y in enumerate(a):
            if i != 3:
                seen.setdefault((a[3], y), set()).add(i < 3)
    return all(len(s) == 1 for s in seen.values())


def first_at_least(n):
    """comparisons to find the first item >= 100 in an increasing array, worst case"""
    best = 0
    for p in (0, n // 3, n // 2, n - 1, n):
        lo, hi, c = 0, n, 0
        while lo < hi:
            m = (lo + hi) // 2
            c += 1
            if m >= p:
                hi = m
            else:
                lo = m + 1
        best = max(best, c)
    return best


COST = {"Find a key in an array of $n$ integers in decreasing order": worst, "Find the largest item in an array of $n$ integers in any order": linear,
        "Find the first item that is at least 100 in an array of $n$ integers in increasing order": first_at_least, "Reach the middle item of a linked list of $n$ integers in increasing order": walk_mid,
        "Find the largest item in an array of $n$ integers in increasing order": lambda n: 1, "Find the smallest item in an array of $n$ integers in decreasing order": lambda n: 1,
        "Read the first item of a linked list of $n$ integers in any order": lambda n: 1}


def tasks(q):
    lim = {r"O(\log n)": ("$O(1)$", r"$O(\log n)$"), "O(1)": ("$O(1)$",)}[re.search(r"time \$(.*?)\$", q["body"])[1]]
    return [l for l, t in q["opts"] if growth(COST[t]) in lim]


def hop(q):
    n = int(re.search(r"has (\d+) items", q["body"])[1])
    ok, c, s = search(list(range(n)), n + 5)
    assert not ok
    return s


def pays(q):
    s, e, n = map(int, re.search(r"costs (\d+) comparisons, and after that each search costs (\d+)\. Without sorting each search costs (\d+)", q["body"]).groups())
    return next(m for m in range(1, 1000) if s + e * m < n * m)


asum = lambda q: val(sum(int(x) for x in re.search(r"What is \$([\d+]+)\$", q["body"])[1].split("+")))(q)
enough = lambda q: val(worst(int(re.search(r"has (\d+) items", q["body"])[1])))(q)
RM = {"c1": address, "t1": address, "c2": away, "t2": lambda q: val(1)(q) if "start of an array" in q["body"] else [], "c3": mid_away, "t3": mid_away, "c4": grows(walk_mid), "t4": grows(lambda n: 1),
      "c5": where, "t5": where, "c6": lambda q: val(int(re.search(r"with (\d+) items is in any order", q["body"])[1]))(q), "t6": lambda q: val((int(re.search(r"with (\d+) items is in inc", q["body"])[1]) - 1) // 2)(q),
      "c7": result, "t7": result, "c8": lambda q: [l for l, t in q["opts"] if rules_out(t)],
      "t8": text({"It works on an array in any order.": all(y in a for a in ([3, 1, 2], [9, 4]) for y in a), "It works on a linked list.": growth(linear) == "$O(n)$",
                  r"Its worst case is $O(\log n)$.": growth(linear) == r"$O(\log n)$", "If $y$ is not in an unsorted array, it needs $n$ comparisons.": linear(9) == 9}),
      "c9": enough, "t9": enough, "c10": asum, "t10": asum, "c11": grows(worst), "t11": grows(linear), "c12": lambda q: (lambda a, b: val(worst(b) - worst(a))(q))(*map(int, re.search(r"from (\d+) to (\d+)", q["body"]).groups())),
      "t12": lambda q: (lambda a, b: val(linear(b) - linear(a))(q))(*map(int, re.search(r"from (\d+) to (\d+)", q["body"]).groups())), "c13": grows(linear), "t13": grows(lambda n: n * math.log2(n) + worst(n)),
      "p1": tasks, "p1b": tasks, "p2": hop, "p2b": hop, "p3": lambda q: max(n for n in range(1, 600) if worst(n) <= int(re.search(r"which (\d+) comp", q["body"])[1])), "p4": pays, "p4b": pays}
RM["p3b"] = RM["p3"]


# ------------------------------------------------------------------ the four GATE questions
def questions_text(name):
    t = (DAY / f"{name}.md").read_text()
    return t[t.index("## Previous-year question"):t.index("## Reading")]


def exam_keys():
    t = questions_text("size-of-group")
    good = []
    emp, out = (tables(t)[k][2] for k in (0, 1))         # the two tables of the paper, side by side
    assert [r[0] for r in emp] == [r[0] for r in out]
    printed = [(int(r[0]), int(r[1]), int(s[1])) for r, s in zip(emp, out)]
    data = [[(i, k) for i, k, _ in printed]] + [[(i, rnd.randint(1, 4)) for i in range(1, rnd.randint(5, 10))] for _ in range(40)]
    want = lambda d: [(i, sum(k2 == k for _, k2 in d)) for i, k in d]
    assert want(data[0]) == [(i, s) for i, _, s in printed]
    for l, sql in re.findall(r"- \(([A-D])\) `(.*?)`", t):
        try:
            if all(sorted(db("Employee", ["EmpID", "TeamID"], d).execute(sql).fetchall()) == want(d) for d in data):
                good.append(l)
        except sqlite3.OperationalError as e:
            assert "no such column: B.TeamID" in str(e)
    t = questions_text("floor-pieces")
    L = 1 / ev(re.search(r"mean \$(.*?)\$", t)[1])
    q41 = [l for l, o in re.findall(r"- \(([A-D])\) ([\d.]+)", t) if all(abs(float(o) ** k * (1 - float(o)) - area(k, k + 1, L)) < 1e-6 for k in (1, 2, 3))]
    us, A = psum(5, 10)
    ata = A.T * A                       # the squared singular values are the eigenvalues of this matrix
    null = lambda M: 10 - M.rank()
    sv = {0: null(ata), 1: null(ata - sp.eye(10))}
    ev_ = {0: null(A), 1: null(A - sp.eye(10))}
    q50 = [sv == ev_ and sum(sv.values()) == 10, sum(sv.values()) == 10, A.det() == 1, A.rank() == 10]
    t = questions_text("reach-the-middle")
    q27 = [l for l, o in re.findall(r"- \(([A-D])\) (.*)", t) if "increasing" in o and growth(worst if "An array" in o else lambda n: search(range(n), n)[2]) == r"$O(\log n)$"]
    return ["".join(good), "".join(q41), "".join(l for l, y in zip("ABCD", q50) if y), "".join(q27)]


RULES = dict(zip(FILES, (SG, FP, KD, RM)))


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
