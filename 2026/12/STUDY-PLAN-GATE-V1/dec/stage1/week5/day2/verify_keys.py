"""Work out every answer key of Week 5, Day 2 by code and compare it with the key printed in the readings.

No printed key is trusted. For each check, twin and practice problem a rule below reads the option TEXTS and, where
there is one, the query, table, matrix or limit from the .md file, works out which options are right, and the result
must be the printed letters. Queries run in SQLite, limits are found with SymPy from the printed formula, matrices are
tested with exact fractions on many samples, and recursive functions are run and their calls counted. A question
without a rule, an option text that a rule does not know, or a different letter stops the build.
Run: python3 verify_keys.py     (build_reader.py calls check() before it builds)
"""
from fractions import Fraction as F
from itertools import product
import random
import re
import sqlite3
import sys
from pathlib import Path

sys.path.append(str(Path.home() / ".cache/review-html/py"))      # python3 -m pip install --target ~/.cache/review-html/py sympy
import sympy as sp      # noqa: E402

DAY = Path(__file__).resolve().parent
FILES = ("each-row-asks", "zoom-in", "same-length", "call-chain")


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


def runner(rows=None):
    _, head, printed = first_named("each-row-asks", "Runner")
    return db("Runner", head, rows or printed)


def first_named(name, cap):
    return next(t for t in tables(re.sub(r"^> ?", "", (DAY / f"{name}.md").read_text(), flags=re.M)) if t[0] == cap)


def sql_of(q):
    m = re.search(r"```sql\n(.*?)```", q["body"], re.S) or re.search(r"`(SELECT [^`]*)`", q["body"])
    return m[1]


def col0(con, sql):
    return [r[0] for r in con.execute(sql)]


def outer(name):
    """the inner query of a check, worked out for one outer row; NULL is written as text"""
    def rule(q):
        inner = re.search(r"`(SELECT [^`]*)`|```sql\n(.*?)```", q["body"], re.S)
        got = col0(runner(), "SELECT (%s) FROM Runner AS A WHERE A.name='%s'" % (inner[1] or inner[2], name))[0]
        return [l for l, t in q["opts"] if t == ("NULL" if got is None else str(got))]
    return rule


def correlated(q):
    """an inner query that cannot run alone, because it asks for a value of A"""
    out = []
    for l, t in q["opts"]:
        try:
            runner().execute(t.strip("`")).fetchall()
        except sqlite3.OperationalError as e:
            assert "no such column: A." in str(e), e
            out.append(l)
    return out


def one_name(q):
    n, = col0(runner(), sql_of(q))
    return same(n)(q)


rows_back = lambda q: val(len(col0(runner(), sql_of(q))))(q)      # noqa: E731


def facts(table):
    """statements about the result list of the printed query"""
    return lambda q: text({k: f(col0(runner(), sql_of(q))) for k, f in table.items()})(q)


def rank_of(name):
    d = {r[0]: int(r[2]) for r in first_named("each-row-asks", "Runner")[2]}
    return val(sum(v > d[name] for v in d.values()) + 1)


def star_or_one(q):
    base = sql_of(questions("each-row-asks")["c9"])
    a, b = (col0(runner(), base.replace("SELECT *", s)) for s in ("SELECT *", "SELECT 1"))
    assert "SELECT *" in base and 0 < len(a) < 6
    return text({"Nothing changes.": a == b, "Only one row is returned.": len(b) == 1, "The test is always true.": len(b) == 6, "The test is always false.": not b})(q)


def meaning(q):
    """the description that fits the query on many small random tables"""
    rnd, sql = random.Random(5), sql_of(q)
    fit = dict.fromkeys(("best", "rest", "alone", "clubbest"), True)
    for _ in range(60):
        rows = [("n%d" % i, rnd.choice("UVW"), rnd.randint(1, 5)) for i in range(rnd.randint(2, 6))]
        got, top = set(col0(runner(rows), sql)), max(r[2] for r in rows)
        want = dict(best={r[0] for r in rows if r[2] == top}, rest={r[0] for r in rows if r[2] < top}, alone={r[0] for r in rows if sum(s[1] == r[1] for s in rows) == 1},
                    clubbest={r[0] for r in rows if r[2] == max(s[2] for s in rows if s[1] == r[1])})
        for k in fit:
            fit[k] &= got == want[k]
    return text({"All runners except the best one": fit["rest"], "The runners who are alone in their club": fit["alone"], "The best runner of each club": fit["clubbest"],
                 "The runner or runners with the largest value": fit["best"]})(q)


def own_table(q):
    """practice: the printed table and the printed query"""
    (_, head, rows), = tables(q["body"])
    sql = sql_of(q)
    return len(col0(db(re.search(r"FROM (\w+) AS", sql)[1], head, rows), sql))


def emp(wanted):
    def rule(q):
        rnd, ok = random.Random(7), {l: True for l, _ in q["opts"]}
        for _ in range(80):
            rows = [(i, rnd.choice("UVW"), rnd.randint(1, 4)) for i in range(rnd.randint(1, 7))]
            con = db("Emp", ["id", "team", "pay"], rows)
            for l, t in q["opts"]:
                ok[l] &= set(col0(con, "SELECT A.id FROM Emp AS A WHERE " + t.strip("`"))) == {r[0] for r in rows if wanted(r, rows)}
        return [l for l in ok if ok[l]]
    return rule


def customers(q):
    rnd, sql = random.Random(9), sql_of(q)
    D = {"The customers without any order": lambda o: not o, "The customers with at least one order of at most 100": lambda o: any(a <= 100 for a in o),
         "The customers without an order above 100": lambda o: all(a <= 100 for a in o), "The customers whose orders are all above 100": lambda o: all(a > 100 for a in o),
         "The customers with at least one order above 100": lambda o: any(a > 100 for a in o), "The customers with exactly one order above 100": lambda o: sum(a > 100 for a in o) == 1,
         "The customers with at least one order": lambda o: bool(o)}
    ok = {l: True for l, _ in q["opts"]}
    for _ in range(60):
        con = db("Customer", ["cid"], [(c,) for c in range(6)])
        con.execute("CREATE TABLE Orders(cid, amount)")
        orders = [(rnd.randrange(6), rnd.choice([50, 100, 150])) for _ in range(rnd.randint(0, 8))]
        con.executemany("INSERT INTO Orders VALUES(?,?)", orders)
        got = set(col0(con, sql))
        for l, t in q["opts"]:
            ok[l] &= got == {c for c in range(6) if D[t]([a for d, a in orders if d == c])}
    return [l for l in ok if ok[l]]


ER = {
    "c1": lambda q: val(len(col0(runner(), "SELECT name FROM Runner")))(q), "t1": val(1), "c2": outer("Ana"), "t2": outer("Fay"), "c3": correlated, "t3": correlated, "c4": outer("Edo"), "t4": outer("Edo"),
    "c5": one_name, "t5": one_name, "c6": rank_of("Cem"), "t6": rank_of("Fay"), "c7": rows_back, "t7": rows_back,
    "c8": facts({"Fay is in the result.": lambda r: "Fay" in r, "Ana is in the result.": lambda r: "Ana" in r, "The result has 3 rows.": lambda r: len(r) == 3,
                 "Only the rows with the smallest value are in the result.": lambda r: set(r) == {"Ben", "Cem"}}),
    "t8": facts({"Fay is in the result.": lambda r: "Fay" in r, "Ana is in the result.": lambda r: "Ana" in r, "The result has 3 rows.": lambda r: len(r) == 3, "Ben is in the result.": lambda r: "Ben" in r}),
    "c9": rows_back, "t9": rows_back, "c10": star_or_one, "t10": lambda q: same({1: "True", 0: "False", None: "NULL"}[col0(runner(), "SELECT EXISTS (SELECT NULL)")[0]])(q),
    "c11": meaning, "t11": meaning, "c12": rows_back, "t12": rows_back, "c13": rows_back, "t13": rows_back,
    "p1": own_table, "p1b": own_table, "p2": own_table, "p2b": own_table,
    "p3": emp(lambda r, all_: r[2] == max(s[2] for s in all_ if s[1] == r[1])), "p3b": emp(lambda r, all_: sum(s[1] == r[1] for s in all_) > 1),
    "p4": customers, "p4b": customers,
}


# ------------------------------------------------------------------ limits: the printed formula is read and given to SymPy
X, AA = sp.symbols("x a", real=True)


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
        return self.group("}") if t == "{" else sp.Integer(t) if t.isdigit() else {"x": X, "a": AA}[t]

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
                    assert re.fullmatch(r"\d|x|a", self.peek() or ""), "nothing after %s" % t
                    while self.peek() and re.fullmatch(r"\d|x|a", self.peek()):
                        inside = inside * (self.number() if self.peek().isdigit() else {"x": X, "a": AA}[self.next()])
                        if self.peek() == "^":
                            self.next()
                            inside = inside ** self.arg()
                return self.FN[t](inside) ** k
            else:
                base = {"x": X, "a": AA, "e": sp.E}[t]
        if self.peek() == "^":
            self.next()
            base = base ** self.arg()
        return base


def tex(s):
    p = Tex(s)
    out = p.expr()
    assert p.peek() is None, "rest of the formula not read: %r in %r" % (p.t[p.i:], s)
    return out


def printed_limit(q):
    m = re.search(r"\\lim_\{x\\to(\d)\}(.*?)(=\d+)?\$", q["body"])
    return tex(m[2]), sp.Integer(m[1]), m[3] and sp.Integer(m[3][1:])


def lim(q):
    f, p, _ = printed_limit(q)
    v, w = sp.limit(f, X, p, "+"), sp.limit(f, X, p, "-")
    return v if v == w and v.is_finite else None


def limit(q):
    v = lim(q)
    return [l for l, t in q["opts"] if (v is None if t == "There is no limit" else v is not None and sp.simplify(tex(t) - v) == 0)]


def zero_zero(q):
    p = int(re.search(r"x\\to(\d)", q["body"])[1])
    out = []
    for l, t in q["opts"]:
        r = Tex(t)
        assert r.next() == r"\frac"
        if r.arg().subs(X, p) == 0 and r.arg().subs(X, p) == 0:
            out.append(l)
    return out


def equal(q):
    want = tex(re.search(r"\$(.*?)\$", q["body"])[1])
    return [l for l, t in q["opts"] if all(abs(float((tex(t) - want).subs(X, v))) < 1e-9 for v in (0.3, -0.2, 0.11))]


def models(q):
    out = []
    for l, t in q["opts"]:
        f, m = re.fullmatch(r"\$(.*?)\$ has the model \$(.*?)\$\.", t).groups()
        if sp.limit(tex(f) / tex(m), X, 0) == 1:
            out.append(l)
    return out


def grows(q):
    v = sp.limit(tex(re.search(r"\$(\\frac.*?)\$", q["body"])[1]), X, 0, "+")
    return text({"It grows without bound.": v == sp.oo, "It goes to 0.": v == 0, "It goes to 2.": v == 2, "It goes to 1.": v == 1})(q)


def find_a(q):
    f, p, want = printed_limit(q)
    # the limit is linear in a: work it out for two values
    l0, l1 = (sp.limit(f.subs(AA, k), X, p) for k in (0, 1))
    a = (want - l0) / (l1 - l0)
    assert sp.limit(f.subs(AA, a), X, p) == want
    return [l for l, t in q["opts"] if tex(t) == a]


def q_of(q):
    return tex(re.search(r"\$q\(x\)=(.*?)\$", q["body"])[1])


def p3_zoom(q):
    f = q_of(q)
    top, bottom = sp.log(1 + X**2), 1 - sp.cos(X)
    assert sp.simplify(f - top / bottom) == 0
    v, zz = sp.limit(f, X, 0), lambda a, b: a.subs(X, 0) == 0 and b.subs(X, 0) == 0
    return text({"$q$ has the 0/0 form at $x\\to0$": zz(top, bottom), "$q(x)\\to2$ when $x\\to0$": v == 2, "$q(x)\\to\\frac12$ when $x\\to0$": v == sp.Rational(1, 2),
                 "After one round of the slope rule the new quotient has the 0/0 form again": zz(sp.diff(top), sp.diff(bottom))})(q)


def p3b_zoom(q):
    f = q_of(q)
    top, bottom = X - sp.sin(X), X * (1 - sp.cos(X))
    assert sp.simplify(f - top / bottom) == 0
    v = sp.limit(f, X, 0)
    cube = lambda g: sp.limit(g / X**3, X, 0) not in (0, sp.oo, -sp.oo)      # noqa: E731
    return text({"$q(x)\\to\\frac13$ when $x\\to0$": v == sp.Rational(1, 3), "$q(x)\\to0$ when $x\\to0$": v == 0, "The top and the bottom both start with a multiple of $x^3$": cube(top) and cube(bottom),
                 "$q(x)\\to\\frac16$ when $x\\to0$": v == sp.Rational(1, 6)})(q)


ZI = {k: limit for k in "c2 t2 c3 t3 c4 t4 c6 t6 c7 t7 c9 t9 c10 t10 c11 c12 t12 p4 p4b".split()}
ZI.update({k: lambda q: F(str(lim(q))) for k in "p1 p1b p2 p2b".split()})
ZI.update({"c1": zero_zero, "t1": zero_zero, "c5": equal, "t5": equal, "c8": models, "t8": models, "t11": grows, "c13": find_a, "t13": find_a, "p3": p3_zoom, "p3b": p3b_zoom})


# ------------------------------------------------------------------ matrices with exact fractions
def mat(s):
    """the first printed matrix (or column vector) in s"""
    m = re.search(r"\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}", s)
    return sp.Matrix([[sp.Rational(c) if re.fullmatch(r"-?[\d.]+", c.strip()) else sp.Symbol(c.strip()) for c in r.split("&")] for r in m[1].split(r"\\")])


def mats(s):
    return [mat(m[0]) for m in re.finditer(r"\\begin\{pmatrix\}.*?\\end\{pmatrix\}", s)]


def vec(s):
    m = re.search(r"\(([-\d., ]+)\)\^T", s)
    return sp.Matrix([sp.Rational(x.strip()) for x in m[1].split(",")])


orth = lambda A: A.T * A == sp.eye(A.cols)      # noqa: E731
C35, C45, I2 = sp.Rational(3, 5), sp.Rational(4, 5), sp.eye(2)
TURN = lambda c, s: sp.Matrix([[c, -s], [s, c]])      # noqa: E731
FLIP = lambda c, s: sp.Matrix([[c, s], [s, -c]])      # noqa: E731
CS = [(1, 0), (0, 1), (-1, 0), (0, -1), (C35, C45), (C45, -C35), (sp.Rational(5, 13), sp.Rational(12, 13))]
ORTH = [f(c, s) for c, s in CS for f in (TURN, FLIP)]      # samples: turns and mirrors
assert all(orth(A) for A in ORTH)


def length_after(q):
    A, x = mats(q["body"])
    return val(F(str((A * x).norm())))(q)


orth_opts = lambda q: [l for l, t in q["opts"] if orth(mat(t))]      # noqa: E731


def test_product(k):
    def rule(q):
        ev = lambda t, A: {"A": A, "0": 0 * A, "A^2": A * A, "I": I2, "3I": 3 * I2, "9I": 9 * I2, "3A": 3 * A}[t.strip("$")]      # noqa: E731
        return [l for l, t in q["opts"] if all((k * A).T * (k * A) == ev(t, k * A) for A in ORTH)]
    return rule


PERP = lambda A: (A[:, 0].T * A[:, 1])[0] == 0      # noqa: E731
UNIT = lambda A: all((A[:, j].T * A[:, j])[0] == 1 for j in (0, 1))      # noqa: E731
SOME = [sp.Matrix(2, 2, e) for e in product((-C45, 0, C35, C45, 1, 2), repeat=4)]


def also(start, table):
    """which extra condition makes every sample with the first condition orthogonal?"""
    pool = [A for A in SOME if start(A)]
    return text({k: all(orth(A) for A in pool if f(A)) and any(f(A) for A in pool) for k, f in table.items()})


SYM = lambda A: A == A.T      # noqa: E731
c4 = also(UNIT, {"Nothing": lambda A: True, "The matrix must be symmetric": SYM, "The two columns must be perpendicular": PERP, "All entries must be positive": lambda A: min(A) > 0})
t4 = also(PERP, {"Nothing": lambda A: True, "Both columns must have length 1": UNIT, "The matrix must be symmetric": SYM, "The first column must be $(1,0)^T$": lambda A: A[:, 0] == sp.Matrix([1, 0])})
quarter = lambda q: [l for l, t in q["opts"] if vec(t) == TURN(0, 1) * vec(q["body"])]      # noqa: E731


def missing(name, extra=lambda s: True):
    """the value of a letter in the printed matrix that makes it orthogonal"""
    def rule(q):
        A = mat(q["body"])
        sols = [s for s in sp.solve(list(A.T * A - I2), list(A.free_symbols), dict=True) if extra(s)]
        got, = {s[sp.Symbol(name)] for s in sols}
        return val(F(str(got)))(q)
    return rule


def a_plus_b(q):
    A, (a, b) = mat(q["body"]), sp.symbols("a b")
    got, = {s[a] + s[b] for s in sp.solve(list(A.T * A - I2), [a, b], dict=True) if s[a] > 0}
    return F(str(got))


inv_entry = lambda r, c: lambda q: val(F(str(mat(q["body"]).inv()[r, c])))(q)      # noqa: E731
DETS = {A.det() for A in ORTH}


def eigen(q):
    got = sorted(map(str, mat(q["body"]).eigenvals(multiple=True)))
    sets = {"$1$ and $-1$": ["-1", "1"], "$i$ and $-i$": ["-I", "I"], "$0$ and $1$": ["0", "1"], "$1$ and $1$": ["1", "1"]}
    return text({k: v == got for k, v in sets.items()})(q)


def big(n):
    """an n by n orthogonal matrix without zeros: a mirror I - 2vv^T/(v^Tv)"""
    v = sp.Matrix(range(1, n + 1))
    A = sp.eye(n) - 2 * v * v.T / (v.T * v)[0]
    assert orth(A)
    return A


def trace_turn(q):
    d = int(re.search(r"by (\d+)°", q["body"])[1])
    t = d * sp.pi / 180
    return val(F(str(sp.simplify(sum(TURN(sp.cos(t), sp.sin(t)).eigenvals(multiple=True))))))(q)


def always(q):
    ev = {"$A+B$": lambda A, B: A + B, "$2A$": lambda A, B: 2 * A, "$AB$": lambda A, B: A * B, "$A-B$": lambda A, B: A - B, "$A+I$": lambda A, B: A + I2, "$\\frac12A$": lambda A, B: A / 2,
          "$A-A^T$": lambda A, B: A - A.T, "$A^T$": lambda A, B: A.T}
    return [l for l, t in q["opts"] if all(orth(ev[t](A, B)) for A in ORTH for B in ORTH)]


p1_same = text({"The columns of $A$ have length 1 and are perpendicular to each other": all(PERP(A) and UNIT(A) for A in ORTH), "$A$ is symmetric": all(SYM(A) for A in ORTH),
                "$Ax=b$ has exactly one solution for every $b$": all(A.rank() == 2 for A in ORTH) and big(5).rank() == 5, "The trace of $A$ is $n$": all(A.trace() == 2 for A in ORTH)})
p1b_same = text({"$A^TA=4I$": all((2 * A).T * (2 * A) == 4 * I2 for A in ORTH), "$A$ has full rank": all((2 * A).rank() == 2 for A in ORTH),
                 "Every real eigenvalue of $A$ is $2$ or $-2$": all(e in (2, -2) for A in ORTH for e in (2 * A).eigenvals() if e.is_real), "$\\det A=2^n$": all((2 * A).det() == 4 for A in ORTH)})


def squared(sign):
    def rule(q):
        x, y, d = (int(re.search(p, q["body"])[1]) for p in (r"\\lVert x\\rVert=(\d+)", r"\\lVert y\\rVert=(\d+)", r"x\^Ty=(\d+)"))
        # real vectors with these lengths and this product, sent through a mirror
        u = sp.Matrix([x, 0, 0])
        v = sp.Matrix([sp.Rational(d, x), sp.sqrt(y * y - sp.Rational(d, x) ** 2), 0])
        w = big(3) * (u + sign * v)
        return F(str(sp.simplify((w.T * w)[0])))
    return rule


SL = {
    "c1": length_after, "t1": length_after, "c2": orth_opts, "t2": orth_opts, "c3": test_product(1), "t3": test_product(3), "c4": c4, "t4": t4, "c5": quarter, "t5": quarter,
    "c6": missing("b"), "t6": missing("c"), "c7": inv_entry(0, 1), "t7": inv_entry(1, 0), "c8": orth_opts, "t8": orth_opts,
    "c9": text({"Only 1": DETS == {1}, "Every number except 0": len(DETS) > 2, "1 and −1": DETS == {1, -1}, "Only 0": DETS == {0}}),
    "t9": text({"0": False, "−1": {(A * A).det() for A in ORTH} == {-1}, "1 or −1": {(A * A).det() for A in ORTH} == {1, -1}, "1": {(A * A).det() for A in ORTH} == {1}}),
    "c10": eigen, "t10": eigen, "c11": text({"1": False, "4": big(5).rank() == 4, "It depends on the matrix": big(5).rank() != sp.eye(5).rank(), "5": big(5).rank() == 5}),
    "t11": text({"Exactly one": big(5).nullspace() == [], "None": False, "Five": False, "Infinitely many": big(5).nullspace() != []}), "c12": trace_turn, "t12": trace_turn, "c13": always, "t13": always,
    "p1": p1_same, "p1b": p1b_same, "p2": a_plus_b, "p2b": a_plus_b, "p3": squared(1), "p3b": squared(-1),
    "p4": val(sum(orth(sp.Matrix(2, 2, e)) for e in product(range(-2, 3), repeat=4))),
    "p4b": lambda q: [l for l, t in q["opts"] if t == str(sum(orth(sp.diag(*e)) for e in product((-1, 0, 1, 2), repeat=4)))],
}


# ------------------------------------------------------------------ recursion: run it and count the calls
class Calls:
    """run a function that calls itself; self.log holds the inputs of the calls"""
    def __init__(self, body, limit=5000):
        self.body, self.log, self.limit = body, [], limit

    def __call__(self, *a):
        self.log.append(a[0])
        if len(self.log) > self.limit:
            raise OverflowError
        return self.body(self, *a)


def run(body, *a):
    f = Calls(body)
    return f(*a), f.log


def from_text(src):
    """turn a printed function into a body for Calls"""
    env = {}
    name = re.search(r"def (\w+)\(", src)[1]
    exec(re.sub(r"\b%s\(" % name, "SELF(", src).replace("def SELF(", "def body(SELF, "), env)
    return env["body"]


BLOCKS = re.findall(r"^def .*?(?=\n\ndef |\Z)", "\n\n".join(re.findall(r"```text\n(.*?)```", (DAY / "call-chain.md").read_text(), re.S)), re.M | re.S)
FN = {re.match(r"def (\w+)", b)[1]: from_text(b.split("\nprint(")[0]) for b in BLOCKS}
FN.update({
    "k": lambda f, n: 1 if n == 0 else f(n - 2), "p": lambda f, n: 1 if n == 0 else f(n - 1) + 2 * n + 1, "q": lambda f, n: 0 if n == 0 else f(n - 1) + n,
    "t": lambda f, n: 1 if n <= 1 else f(n - 1) + f(n - 2), "d": lambda f, n: 1 if n == 0 else f(n - 1) + f(n - 1), "s": lambda f, n: 0 if n == 0 else 1 + f(n // 2),
    "shalf": lambda f, n: 0 if n == 0 else 1 + f(n / 2), "r": lambda f, a, b: b if a == 0 else 3 * f((a - 1) // 2, b) if a % 2 == 1 else b + f(a - 1, b),
    "w": lambda f, s: "" if not s else f(s[1:]) + s[0], "v": lambda f, s: True if len(s) < 2 else s[0] == s[-1] and f(s[1:-1]), "z": lambda f, n: n if n < 3 else f(n - 1) + f(n - 3),
})
CALL = r"`(\w)\((-?\d+)(?:, (\d+))?\)`"


def printed_call(q, last=False):
    m = list(re.finditer(CALL, q["body"]))[-1 if last else 0]
    return run(FN[m[1]], *[int(x) for x in m.groups()[1:] if x is not None])


value = lambda q: val(printed_call(q, True)[0])(q)      # noqa: E731
ncalls = lambda q: val(len(printed_call(q, True)[1]))(q)      # noqa: E731


def never(q):
    out = []
    for l, t in q["opts"]:
        m = re.fullmatch(CALL, t)
        try:
            run(FN[m[1]], int(m[2]))
        except (OverflowError, RecursionError):
            out.append(l)
    return out


def chain(q):
    log = printed_call(q)[1]
    return [l for l, t in q["opts"] if [int(x) for x in t.split(", ")] == log]


def waiting(name, table):
    """what the call with input 2 does with the value of the call with input 1"""
    one, two = run(FN[name], 1)[0], run(FN[name], 2)[0]
    return text({k: (f is not None and f(one) == two) for k, f in table.items()})


def m_facts(a, table):
    ok = {k: True for k in table}
    for b in (3, 4, 7):
        v, log = run(FN["m"], a, b)
        for k, f in table.items():
            ok[k] &= bool(f(v, log, b))
    return text(ok)


def closed(name):
    ev = {"$(n+1)^2$": lambda n: (n + 1) ** 2, "$n^2+1$": lambda n: n * n + 1, "$2n+1$": lambda n: 2 * n + 1, "$2^n$": lambda n: 2 ** n, "$n^2$": lambda n: n * n, "$2n$": lambda n: 2 * n,
          "$2^n-1$": lambda n: 2 ** n - 1, "$\\frac{n(n+1)}{2}$": lambda n: n * (n + 1) // 2}
    return lambda q: [l for l, t in q["opts"] if all(ev[t](n) == run(FN[name], n)[0] for n in range(12))]


def half_float():
    """n/2 in place of n//2: the inputs after 1 are 0.5, 0.25, ...; the 0 comes only after more than 1000 calls"""
    f = Calls(FN["shalf"], 1000)
    try:
        f(4)
        late = False
    except (OverflowError, RecursionError):
        late = f.log[2:5] == [1, 0.5, 0.25]
    return text({"Python cannot divide 4 by 2.": False, "The result is 0.": False, "After 1 come 0.5, 0.25 and so on: the 0 is not reached in time.": late, "Nothing, the result is the same.": not late})


words = ["".join(w) for n in range(5) for w in product("abc", repeat=n)]
W, V_ = (lambda s: run(FN["w"], s)), (lambda s: run(FN["v"], s))
CC = {
    "c1": value, "t1": value, "c2": never, "t2": never, "c3": ncalls, "t3": ncalls,
    "c4": waiting("g", {"It gives the value back unchanged.": lambda v: v, "It calls `g(0)`.": None, "It adds 2 to the value.": lambda v: v + 2, "It adds 3 to the value.": lambda v: v + 3}),
    "t4": waiting("h", {"It multiplies the value by 2.": lambda v: 2 * v, "It multiplies the value by 3.": lambda v: 3 * v, "It adds 3 to the value.": lambda v: v + 3, "It calls `h(0)`.": None}),
    "c5": value, "t5": value, "c6": chain, "t6": chain, "c7": ncalls, "t7": ncalls,
    "c8": m_facts(12, {"It makes 6 calls.": lambda v, g, b: len(g) == 6, "It doubles 3 times.": lambda v, g, b: sum(x and x % 2 == 0 for x in g) == 3, "The stopping case gives back `b`.": lambda v, g, b: run(FN["m"], 0, b)[0] == b,
                       "The result is $12b$.": lambda v, g, b: v == 12 * b}),
    "t8": m_facts(10, {"It makes 5 calls.": lambda v, g, b: len(g) == 5, "It adds `b` two times.": lambda v, g, b: sum(x % 2 for x in g) == 2, "The result is $10b$.": lambda v, g, b: v == 10 * b,
                       "The last call has the input `a` = 1.": lambda v, g, b: g[-1] == 1}),
    "c9": closed("p"), "t9": closed("q"), "c10": ncalls, "t10": ncalls, "c11": ncalls, "t11": ncalls, "c12": value, "t12": value, "c13": half_float(), "t13": same(repr((7 - 1) / 2)),
    "p1": lambda q: printed_call(q)[0], "p1b": lambda q: printed_call(q)[0], "p2": lambda q: len(printed_call(q, True)[1]), "p2b": lambda q: len(printed_call(q, True)[1]),
    "p3": text({'`w("abc")` gives back `"cba"`': W("abc")[0] == "cba", '`w("abc")` makes 4 calls, the first one included': len(W("abc")[1]) == 4,
                "`w(w(s))` is equal to `s` for every string `s`": all(W(W(s)[0])[0] == s for s in words), "`w(s)` is equal to `s` for every string `s`": all(W(s)[0] == s for s in words)}),
    "p3b": text({'`v("abba")` gives back `True`': V_("abba")[0] is True, '`v("abca")` makes 2 calls, the first one included': len(V_("abca")[1]) == 2, '`v("")` gives back `False`': V_("")[0] is False,
                 '`v("abcde")` makes 3 calls, the first one included': len(V_("abcde")[1]) == 3}),
    "p4": value, "p4b": value,
}


def exam_keys():
    """the four questions of the papers, worked out from the printed text"""
    t = questions_text("each-row-asks")
    (_, head, rows), = tables(t)
    n = len(col0(db("Account", head, rows), re.search(r"```sql\n(.*?)```", t, re.S)[1]))
    lt = sp.limit(tex(re.search(r"\\lim_\{x\\to0\}(.*?)=\$", questions_text("zoom-in"))[1]), X, 0)
    odd = [e for A in ORTH for e in A.eigenvals()]
    q52 = [all(orth(A) for A in ORTH), len({str(A) for A in ORTH}) == 1, all(e in (1, -1) for e in odd), all(A.rank() == 2 for A in ORTH)]
    code = re.search(r"```text\n(.*?)```", questions_text("call-chain"), re.S)[1]
    out = []
    exec(code, {"print": out.append})
    return [str(n), str(float(lt)), "".join(l for l, x in zip("ABCD", q52) if x), "%g" % out[0]]


def questions_text(name):
    return (DAY / f"{name}.md").read_text().split("## Reading")[0]


RULES = dict(zip(FILES, (ER, ZI, SL, CC)))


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
