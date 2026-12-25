"""Work out every answer key of Week 4, Day 3 by code and compare it with the key printed in the readings.

As on Day 2 no printed key is trusted. For each check, twin and practice problem a rule below reads the option TEXTS
from the .md file, works out which are right, and the result must be the printed letters. Tables of the SQL checks are
read from the file and the query is run on them. NAT answers are computed as numbers. A question without a rule, an
option text that a rule does not know, or a different letter stops the build.
Run: python3 verify_keys.py     (build_reader.py calls check() before it builds)
"""
from fractions import Fraction as F
from itertools import product as cart
from math import exp, log
import random
import re
import sqlite3
from pathlib import Path

DAY = Path(__file__).resolve().parent
FILES = ("loocv", "join-count", "sigmoid-slope", "gram-matrix")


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


# ------------------------------------------------------------------ cross-validation, by building the splits
def splits(n, k):
    idx = list(range(n))
    folds = [idx[j * n // k:(j + 1) * n // k] for j in range(k)]
    return [([i for i in idx if i not in set(f)], f) for f in folds]


def loo(labels, predict):
    n = len(labels)
    return sum(predict([i for i in range(n) if i != j], j) != labels[j] for j in range(n))


def majority(labels):
    def p(rest, j):
        c = {x: sum(labels[i] == x for i in rest) for x in set(labels)}
        best = max(c.values())
        win = [x for x in c if c[x] == best]
        assert len(win) == 1, "a tie"
        return win[0]
    return p


def nearest(xs, labels):
    def p(rest, j):
        d = min(abs(xs[i] - xs[j]) for i in rest)
        near = [i for i in rest if abs(xs[i] - xs[j]) == d]
        assert len(near) == 1, "a tie"
        return labels[near[0]]
    return p


def by_table(pick):
    """Options are the names in the first column of the table; pick(rows of numbers) gives the right row number."""
    def rule(q):
        _, _, rows = tables(q["body"])[0]
        k = pick([[float(c.rstrip("%")) for c in r[1:]] for r in rows])
        return [l for l, t in q["opts"] if t == rows[k][0]]
    return rule


def argbest(vals):
    assert vals.count(max(vals)) == 1
    return vals.index(max(vals))


overfit = by_table(lambda r: argbest([b - a for a, b in r]))
select = by_table(lambda r: argbest([-b for _, b in r]))


def mean_table(q):
    _, _, rows = tables(q["body"])[0]
    v = [F(c) for c in rows[0][1:]]
    return val(sum(v) / len(v))(q)


def nn_table(q):
    _, head, rows = tables(q["body"])[0]
    xs, lab = [int(c) for c in head[1:]], rows[0][1:]
    return loo(lab, nearest(xs, lab))


S12, S12b, P3a, P3b = splits(240, 240), splits(300, 300), splits(200, 10), splits(100, 5)
L200, L100 = splits(200, 200), splits(100, 100)
CV = {
    "c1": val(200), "t1": val(150), "c2": val(500 - 80), "t2": val(900 - 150),
    "c3": text({"$x_1$ and $x_2$": False, "only $y$": False, "$w_1$ and $w_2$": True, "the test labels": False}),
    "t3": text({"$x$ and $y$": False, "$w$ and $b$": True, "only $x$": False, "the test labels": False}),
    "c4": overfit, "t4": overfit, "c5": select, "t5": select,
    "c6": val(len(splits(120, 6)[0][1])), "t6": val(len(splits(150, 5)[0][1])),
    "c7": val(len(splits(160, 8)[0][0])), "t7": val(len(splits(200, 10)[0][0])),
    "c8": val(sum(0 in tr for tr, _ in splits(50, 5))), "t8": val(sum(0 in tr for tr, _ in splits(50, 10))),
    "c9": mean_table, "t9": mean_table,
    "c10": val(len(splits(50, 50))), "t10": val(len(splits(75, 75))),
    "c11": val(len(splits(80, 80)[0][0])), "t11": val(len(splits(64, 64)[0][0])),
    "c12": text({"There are 240 splits.": len(S12) == 240, "There are 300 splits.": len(S12) == 300,
                 "Each split trains on 239 samples.": all(len(a) == 239 for a, _ in S12), "With 12 classes there would be 480 splits.": len(S12) == 480}),
    "t12": text({"There are 400 splits.": len(S12b) == 400, "Each split validates on 1 sample.": all(len(b) == 1 for _, b in S12b),
                 "Each split trains on 300 samples.": all(len(a) == 300 for a, _ in S12b), "There are 300 splits.": len(S12b) == 300}),
    "c13": val(4 * len(splits(30, 30))), "t13": val(5 * len(splits(20, 20))),
    "c14": val(loo("AAAAABB", majority("AAAAABB"))), "t14": val(loo("AAABBBBBB", majority("AAABBBBBB"))),
    "p1": 5 * len(splits(1200 - 240, 960)), "p1b": 4 * len(splits(800 - 200, 600)), "p2": nn_table, "p2b": nn_table,
    "p3": text({"LOOCV trains the model 20 times as often as 10-fold cross-validation": len(L200) == 20 * len(P3a),
                "In 10-fold cross-validation each split trains on 180 samples": all(len(a) == 180 for a, _ in P3a),
                "In LOOCV each split trains on 200 samples": all(len(a) == 200 for a, _ in L200),
                "With inputs of 128 numbers, LOOCV would make 400 splits": len(L200) == 400}),
    "p3b": text({"In 5-fold cross-validation each split validates on 5 samples": all(len(b) == 5 for _, b in P3b),
                 "In LOOCV each split trains on 99 samples": all(len(a) == 99 for a, _ in L100), "LOOCV makes 300 splits": len(L100) == 300,
                 "In both methods every sample validates exactly once": all(sum(i in b for _, b in s) == 1 for s in (P3b, L100) for i in range(100))}),
    "p4": val(1 - F(loo("PPPPPQQQQQ", majority("PPPPPQQQQQ")), 10)), "p4b": val(1 - F(loo("P" * 7 + "Q" * 5, majority("P" * 7 + "Q" * 5)), 12)),
}


# ------------------------------------------------------------------ SQL: the printed tables and the printed query, run by SQLite
def lit(c):
    return int(c) if re.fullmatch(r"-?\d+", c) else c


def database(tabs):
    db = sqlite3.connect(":memory:")
    for name, head, rows in tabs:
        db.execute("CREATE TABLE %s (%s)" % (name, ", ".join(head)))
        db.executemany("INSERT INTO %s VALUES (%s)" % (name, ",".join("?" * len(head))), [[lit(c) for c in r] for r in rows])
    return db


def query(q):
    return re.findall(r"`(SELECT [^`]+)`", q["body"])[0]


def count(q):
    return len(database([t for t in tables(q["body"])]).execute(query(q)).fetchall())


def run_count(q):
    return val(count(q))(q)


def one_table(name=None):
    """The query of the question on its single unnamed table; a bare condition is turned into a query."""
    def rule(q):
        _, head, rows = tables(q["body"])[0]
        sql = re.findall(r"`([^`]+)`", q["body"])[0]
        sql = sql if sql.startswith("SELECT") else "SELECT * FROM T WHERE " + sql
        t = re.search(r"FROM (\w+)", sql)[1]
        return val(len(database([(t, head, rows)]).execute(sql).fetchall()))(q)
    return rule


def n_rows(q):
    return val(len(tables(q["body"])[0][2]))(q)


def attr(q):
    head = tables(q["body"])[0][1]
    return [l for l, t in q["opts"] if t in head]


def pkey(q):
    _, head, rows = tables(q["body"])[0]
    good = [h for k, h in enumerate(head) if len({r[k] for r in rows}) == len(rows)]
    return [l for l, t in q["opts"] if t in good or (t == "none of them" and not good)]


def orphan(keys, pos):
    return lambda q: [l for l, t in q["opts"] if t.strip("()").split(", ")[pos] not in keys]


def cross(r, s):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE R (a)"), db.execute("CREATE TABLE S (b)")
    db.executemany("INSERT INTO R VALUES (?)", [(i,) for i in range(r)])
    db.executemany("INSERT INTO S VALUES (?)", [(i,) for i in range(s)])
    return len(db.execute("SELECT * FROM R, S").fetchall())


def width(r, s):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE R (ID, %s)" % ", ".join("r%d" % i for i in range(r - 1)))
    db.execute("CREATE TABLE S (ID, %s)" % ", ".join("s%d" % i for i in range(s - 1)))
    return len(db.execute("SELECT * FROM R, S").description)


def fk_join(parents, children, extra=""):
    rnd, seen = random.Random(3), set()
    for _ in range(30):
        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE P (ID)"), db.execute("CREATE TABLE C (ID, v)")
        db.executemany("INSERT INTO P VALUES (?)", [(i,) for i in range(parents)])
        db.executemany("INSERT INTO C VALUES (?,?)", [(rnd.randrange(parents), rnd.randrange(9)) for _ in range(children)])
        seen.add(len(db.execute("SELECT * FROM P, C WHERE P.ID = C.ID" + extra).fetchall()))
    return seen


def error_option(schema):
    def rule(q):
        db = sqlite3.connect(":memory:")
        for t, cols in schema:
            db.execute("CREATE TABLE %s (%s)" % (t, cols))
        bad = []
        for l, t in q["opts"]:
            try:
                db.execute("SELECT * FROM %s WHERE %s" % (", ".join(n for n, _ in schema), t.strip("`")))
            except sqlite3.OperationalError as err:
                assert "ambiguous" in str(err)
                bad.append(l)
        return bad
    return rule


def shop(book=None, sale=None, sql=None):
    text_ = (DAY / "join-count.md").read_text().partition("### Tables, rows and keys")[2].partition("> [check 1]")[0]
    tabs = {n: (n, h, [list(r) for r in rows]) for n, h, rows in tables(text_)}
    for f, n in ((book, "Book"), (sale, "Sale")):
        if f:
            for r in tabs[n][2]:
                f(r)
    base = "SELECT * FROM Book, Sale WHERE Book.ID = Sale.ID AND City = 'Kochi' AND Price > 200"
    return len(database(tabs.values()).execute(sql or base).fetchall())


def put(k, v, when=lambda r: True):
    def f(r):
        if when(r):
            r[k] = v
    return f


assert shop() == 2
BS = (("Book", "ID, Title, Price"), ("Sale", "City, ID, Copies"))
SQL = {
    "c1": n_rows, "t1": n_rows, "c2": attr, "t2": attr, "c3": pkey, "t3": pkey,
    "c4": orphan({"1", "2", "3"}, 1), "t4": orphan({"D1", "D2", "D4"}, 1),
    "c5": val(cross(6, 4)), "t5": val(cross(5, 7)), "c6": val(width(4, 3)), "t6": val(width(5, 2)),
    "c7": val(*fk_join(5, 9)), "t7": val(*fk_join(8, 12)),
    "c8": error_option(BS), "t8": error_option((("Member", "ID, Name"), ("Loan", "ID, Days"))),
    "c9": one_table(), "t9": one_table(), "c10": one_table(), "t10": one_table(), "c11": run_count, "t11": run_count,
    "c12": text({"Every value of Copies becomes 0.": shop(sale=put(2, "0")) == 2, "Atlas gets the title Maps.": shop(book=put(1, "Maps", lambda r: r[1] == "Atlas")) == 2,
                 "The price of Atlas becomes 100.": shop(book=put(2, "100", lambda r: r[1] == "Atlas")) == 2,
                 "The condition on City is removed.": shop(sql="SELECT * FROM Book, Sale WHERE Book.ID = Sale.ID AND Price > 200") == 2}),
    "t12": text({"The price of Birds becomes 400.": shop(book=put(2, "400", lambda r: r[1] == "Birds")) == 2,
                 "The first sale has 90 copies.": shop(sale=put(2, "90", lambda r: r[1] == "1")) == 2,
                 "The condition on Price is removed.": shop(sql="SELECT * FROM Book, Sale WHERE Book.ID = Sale.ID AND City = 'Kochi'") == 2,
                 "Comet gets the title Stars.": shop(book=put(1, "Stars", lambda r: r[1] == "Comet")) == 2}),
    "c13": one_table(), "t13": one_table(),
    "p1": count, "p1b": count, "p2": count, "p2b": count, "p4": run_count, "p4b": run_count,
    "p3": text({"`SELECT * FROM Dept, Emp` returns 200 rows": cross(5, 40) == 200, "`SELECT * FROM Dept, Emp WHERE Dept.DID = Emp.DID` returns 40 rows": fk_join(5, 40) == {40},
                "With one more condition joined by AND, the query in (B) can return more than 40 rows": max(fk_join(5, 40, " AND v > 4")) > 40,
                "`SELECT * FROM Dept, Emp WHERE Dept.DID = Emp.DID` returns 5 rows": fk_join(5, 40) == {5}}),
    "p3b": text({"`SELECT * FROM City, Shop` returns 38 rows": cross(8, 30) == 38, "`SELECT * FROM City, Shop WHERE City.CID = Shop.CID` returns 30 rows": fk_join(8, 30) == {30},
                 "With one more condition joined by AND, the query in (B) returns at most 30 rows": max(fk_join(8, 30, " AND v > 4")) <= 30,
                 "`SELECT * FROM City, Shop WHERE City.CID = Shop.CID` returns at most 8 rows": max(fk_join(8, 30)) <= 8}),
}


# ------------------------------------------------------------------ calculus: slopes measured by a small step
def sig(x):
    return 1 / (1 + exp(-x))


def logit(p):
    return log(p / (1 - p))


def slope(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


def curve2(f, x, h=1e-4):
    return (f(x + h) - 2 * f(x) + f(x - h)) / (h * h)


def near(want, tol=1e-5):
    return lambda q: [l for l, t in q["opts"] if abs(float(num(t)) - want) < tol]


def fn(t):
    """A small TeX formula in x (and u) as a Python function."""
    t = t.replace("$", "").replace("\\ln", "log").replace("−", "-")
    t = re.sub(r"\^\{([^}]*)\}", r"**(\1)", t)
    t = re.sub(r"\^(\w)", r"**(\1)", t)
    t = re.sub(r"\be\*\*", "E**", t)
    t = re.sub(r"(\d)([xue])", r"\1*\2", t)
    t = re.sub(r"\bx(?=e\b)|x(?=E)|x(?=e\*\*)", "x*", t)
    t = re.sub(r"(?<![A-Za-z])e(?=\*\*)", "E", t)
    t = re.sub(r"(\d)\*?E", r"\1*E", t)
    t = re.sub(r"log\s*([\d.]+)", r"log(\1)", t)
    return lambda x: eval(t, {"log": log, "E": exp(1), "e": exp(1), "x": x, "u": x})


def same_fn(target):
    pts = (0.3, 0.9, 1.7)
    return lambda q: [l for l, t in q["opts"] if all(abs(fn(t)(x) - target(x)) < 1e-4 for x in pts)]


def at_height(g, p, d=slope):
    """d of g at the point where g reaches the height p (bisection: g rises)."""
    a, b = -40.0, 40.0
    for _ in range(200):
        m = (a + b) / 2
        a, b = (m, b) if g(m) < p else (a, m)
    return d(g, a)


def tangent(x0, y0, m):
    return lambda q: [l for l, t in q["opts"] if all(abs(fn(t.replace("y=", ""))(x) - (y0 + m * (x - x0))) < 1e-9 for x in (0, 1, 5))]


def same_slope(p):
    want = slope(sig, logit(p))
    return lambda q: [l for l, t in q["opts"] if num(t) != F(str(p)) and abs(slope(sig, logit(float(num(t)))) - want) < 1e-6]


GRID = [k / 50 for k in range(-1500, 1501)]
SL = [slope(sig, x) for x in GRID]
tops = [x for x, s in zip(GRID, SL) if s > 0.25 - 1e-7]
g2 = lambda x: 2 * sig(2 * x) - 1
crossings = lambda v: sum((a - v) * (b - v) < 0 for a, b in zip(SL, SL[1:]))
CALC = {
    "c1": val(F("0.06") / F("0.02")), "t1": val(F("-0.04") / F("0.01")), "c2": tangent(2, 5, 3), "t2": tangent(1, 4, -2),
    "c3": text({"$1$": False, "$e$": False, "$7$": abs(slope(exp, log(7)) - 7) < 1e-5, "$\\ln7$": abs(slope(exp, log(7)) - log(7)) < 1e-5}),
    "t3": text({"$e^4$": False, "$4$": abs(slope(exp, log(4)) - 4) < 1e-5, "$1$": False, "$\\ln4$": False}),
    "c4": text({"$-x$": True, "$e$": False, "$e^u$": False, "$x+1$": False}), "t4": text({"$u^3$": False, "$5x$": False, "$5x-2$": True, "$3x$": False}),
    "c5": same_fn(lambda x: slope(lambda t: exp(-t), x)), "t5": same_fn(lambda x: slope(lambda t: exp(3 * t), x)),
    "c6": near(slope(lambda x: (2 * x + 1)**3, 1)), "t6": near(slope(lambda x: (3 * x - 1)**2, 1)),
    "c7": near(slope(lambda x: 1 / (x + 1), 1)), "t7": near(slope(lambda x: 1 / (x + 2), 1)),
    "c8": near(sig(0)), "t8": near(sig(log(3))), "c9": near(at_height(sig, .2)), "t9": near(at_height(sig, .1)),
    "c10": near(sig(-logit(.3))), "t10": near(sig(-logit(.85))), "c11": same_slope(.1), "t11": same_slope(.35),
    "c12": text({"$f'$ is largest where $f=\\tfrac12$.": len(tops) == 1 and sig(tops[0]) == .5, "The largest slope is $1$.": abs(max(SL) - 1) < 1e-6,
                 "$f'(x)>0$ for every $x$.": all(sig(x) * (1 - sig(x)) > 0 for x in GRID), "$f(x)=1$ for some large $x$.": any(exp(-x) == 0 for x in GRID)}),
    "t12": text({"$f(x)=0$ for some $x$.": any(sig(x) == 0 for x in GRID), "The largest slope is $\\tfrac14$.": abs(max(SL) - .25) < 1e-6,
                 "The slope at $x=0$ is $0$.": abs(slope(sig, 0)) < 1e-6, "$f$ rises at every $x$.": all(sig(x) * (1 - sig(x)) > 0 for x in GRID)}),
    "c13": lambda q: [l for l, t in q["opts"] if abs(sig(fn(t)(0)) - .8) < 1e-9], "t13": lambda q: [l for l, t in q["opts"] if abs(sig(fn(t)(0)) - .75) < 1e-9],
    "c14": near(at_height(lambda x: sig(2 * x), .5)), "t14": near(at_height(lambda x: sig(3 * x), .4)),
    "p1": round(at_height(sig, .3, curve2), 4), "p1b": round(at_height(sig, .2, curve2), 4),
    "p2": round(at_height(g2, .6), 5), "p2b": round(at_height(g2, .8), 5),
    "p3": text({"$f(-x)=1-f(x)$ for all $x$": all(abs(sig(-x) - 1 + sig(x)) < 1e-12 for x in GRID),
                "$f'(-x)=f'(x)$ for all $x$": all(abs(a - b) < 1e-9 for a, b in zip(SL, SL[::-1])),
                "$f'(x)=f(x)\\,(1+f(x))$ for all $x$": all(abs(s - sig(x) * (1 + sig(x))) < 1e-6 for x, s in zip(GRID, SL)), "$f'(x)=0.25$ for exactly one $x$": len(tops) == 1}),
    "p3b": text({"$f'(-x)=-f'(x)$ for all $x$": all(abs(a + b) < 1e-9 for a, b in zip(SL, SL[::-1])), "$f'(x)=0.24$ for exactly two values of $x$": crossings(.24) == 2,
                 "$f'(\\ln4)=0.16$": abs(slope(sig, log(4)) - .16) < 1e-6, "$f(x)+f(-x)=0$ for all $x$": all(abs(sig(x) + sig(-x)) < 1e-9 for x in GRID)}),
    "p4": near(slope(lambda x: log(1 + exp(-x)), logit(.8))), "p4b": near(slope(lambda x: log(1 + exp(x)), logit(.7))),
}


# ------------------------------------------------------------------ linear algebra, exact fractions
def vec(t):
    return tuple(int(x) for x in re.search(r"\(([^)]*)\)", t)[1].split(","))


def mat(t):
    return [[int(x) for x in r.split("&")] for r in re.search(r"bmatrix\}(.*?)\\end", t)[1].split("\\\\")]


def mul(A, B):
    return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]


def T(A):
    return [list(r) for r in zip(*A)]


def rank(A):
    A, r = [[F(x) for x in row] for row in A], 0
    for c in range(len(A[0])):
        p = next((i for i in range(r, len(A)) if A[i][c]), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        for i in range(len(A)):
            if i != r and A[i][c]:
                k = A[i][c] / A[r][c]
                A[i] = [x - k * y for x, y in zip(A[i], A[r])]
        r += 1
    return r


def det(A):
    if len(A) == 1:
        return A[0][0]
    return sum((-1)**j * A[0][j] * det([r[:j] + r[j + 1:] for r in A[1:]]) for j in range(len(A)))


def gram(*v):          # the vectors are the columns of X
    return mul([list(x) for x in v], T([list(x) for x in v]))


def comb(z, *v):
    return tuple(sum(a * x[i] for a, x in zip(z, v)) for i in range(len(v[0])))


def energy(A, z):
    return sum(z[i] * A[i][j] * z[j] for i in range(len(z)) for j in range(len(z)))


def find_a(*v):
    good = [a for a in range(-9, 10) if rank([list(x[:-1]) + [a if x[-1] is None else x[-1]] for x in v]) < len(v)]
    assert len(good) == 1
    return good[0]


rnd = random.Random(7)


def rand_vecs(n, dim, indep):
    while True:
        v = [[rnd.randint(-3, 3) for _ in range(dim)] for _ in range(n)]
        if not indep:
            z = [rnd.randint(-2, 2) for _ in range(n - 1)]
            v[-1] = list(comb(z, *v[:-1]))
        if (rank(v) == n) == indep and all(any(x) for x in v):
            return v


def zs(n):
    return [z for z in cart(range(-2, 3), repeat=n) if any(z)]


def null(A):        # some non-zero z with Az = 0: exactly when the rank is below the number of columns
    return rank(A) < len(A[0])


IND = [gram(*rand_vecs(n, n, True)) for n in (2, 3, 3, 4) for _ in range(12)]
DEP = [gram(*rand_vecs(n, n, False)) for n in (2, 3, 3, 4) for _ in range(12)]
DEP3 = [gram(*rand_vecs(3, 3, False)) for _ in range(20)]
TALL = [T(rand_vecs(3, 5, True)) for _ in range(12)]        # 5 x 3, rank 3
WIDE = [rand_vecs(4, 6, True) for _ in range(12)]           # 4 x 6, rank 4
mats = lambda test: (lambda q: [l for l, t in q["opts"] if test(mat(t))])
pairs = lambda q: [l for l, t in q["opts"] if rank([vec(x) for x in t.split("\\ ")]) == 2]
eigs = lambda q: [l for l, t in q["opts"] if all(int(x) > 0 for x in re.findall(r"-?\d+", t))]
vecs = lambda want: (lambda q: [l for l, t in q["opts"] if vec(t) == want])
zero = lambda A: (lambda q: [l for l, t in q["opts"] if not any(sum(a * b for a, b in zip(r, vec(t))) for r in A)])
always = lambda test, group: all(test(A) for A in group)


def det_text(n, dim):
    seen = {det(gram(*[[rnd.randint(-3, 3) for _ in range(dim)] for _ in range(n)])) for _ in range(60)}
    return lambda q: [l for l, t in q["opts"] if ("depends" in t and len(seen) > 1) or ("depends" not in t and seen == {int(num(t))})]


LA = {
    "c1": vecs(comb((2, 3), (1, 0), (1, 1))), "t1": vecs(comb((3, -1), (1, 2), (1, 1))), "c2": pairs, "t2": pairs,
    "c3": val(find_a((1, 1, 0), (0, 1, 1), (1, 2, None))), "t3": val(find_a((1, 0, 1), (0, 1, 1), (2, 1, None))),
    "c4": val(rank([[1, 2, 0], [2, 4, 1]])), "t4": val(rank([[1, 2, 3], [2, 4, 6]])),
    "c5": val(gram((1, 2), (3, 0))[0][1]), "t5": val(gram((2, 1), (1, 4))[0][1]),
    "c6": mats(lambda M: M == gram((1, 0), (1, 1))), "t6": mats(lambda M: M == gram((2, 0), (1, 1))),
    "c7": val(energy(gram((1, 0), (0, 2)), (3, 1))), "t7": val(energy(gram((1, 1), (0, 1)), (1, -2))),
    "c8": zero([[1, 2], [2, 4]]), "t8": zero([[1, 3], [2, 6]]), "c9": mats(lambda M: rank(M) == 2), "t9": mats(lambda M: rank(M) == 2),
    "c10": val(det(gram((1, 0), (1, 2)))), "t10": val(det(gram((3, 0), (1, 1)))),
    "c11": mats(lambda M: rank(M) < 2), "t11": mats(lambda M: rank(M) < 2),
    "c12": text({"$A^T=A$": always(lambda A: T(A) == A, IND), "$z^TAz>0$ for every $z\\ne0$": always(lambda A: all(energy(A, z) > 0 for z in zs(len(A))), IND),
                 "$\\det A=1$": always(lambda A: det(A) == 1, IND), "the rank of $A$ is less than $n$": always(lambda A: rank(A) < len(A), IND)}),
    "t12": text({"$\\det A=0$": always(lambda A: det(A) == 0, DEP3), "$A$ has an inverse": always(lambda A: rank(A) == 3, DEP3),
                 "the rank of $A$ is 3": always(lambda A: rank(A) == 3, DEP3), "$z^TAz=0$ for some $z\\ne0$": always(null, DEP3)}),
    "c13": eigs, "t13": eigs, "c14": det_text(3, 2), "t14": det_text(4, 3),
    "p1": det(gram((1, 0, 1), (0, 1, 1))), "p1b": det(gram((1, 1, 1), (1, 0, 2))),
    "p2": find_a((1, 0, 1), (0, 1, 1), (1, 1, None)), "p2b": find_a((1, 1, 0), (1, 0, 1), (3, 2, None)),
    "p3": text({"$0$ is an eigenvalue of $A$": always(null, DEP), "The determinant of $A$ is $0$": always(lambda A: det(A) == 0, DEP),
                "$z^TAz<0$ for some $z\\in\\mathbb{R}^n$": always(lambda A: any(energy(A, z) < 0 for z in zs(len(A))), DEP),
                "Every diagonal entry of $A$ is positive": always(lambda A: all(A[i][i] > 0 for i in range(len(A))), DEP)}),
    "p3b": text({"Every diagonal entry of $A$ is $1$": always(lambda A: all(A[i][i] == 1 for i in range(len(A))), IND),
                 "The smallest singular value of $A$ is positive": always(lambda A: rank(A) == len(A), IND),
                 "$A$ is a diagonal matrix": always(lambda A: all(A[i][j] == 0 for i in range(len(A)) for j in range(len(A)) if i != j), IND),
                 "$Az=0$ only for $z=0$": always(lambda A: not null(A), IND)}),
    "p4": text({"$XX^T$ is invertible": always(lambda X: rank(mul(X, T(X))) == 5, TALL), "$X^TX$ is invertible": always(lambda X: rank(mul(T(X), X)) == 3, TALL),
                "$X^TX$ is a $5\\times5$ matrix": always(lambda X: len(mul(T(X), X)) == 5, TALL), "The determinant of $X^TX$ is $0$": always(lambda X: det(mul(T(X), X)) == 0, TALL)}),
    "p4b": text({"$X^TX$ is invertible": always(lambda X: rank(mul(T(X), X)) == 6, WIDE), "$X^TX$ is a $4\\times4$ matrix": always(lambda X: len(mul(T(X), X)) == 4, WIDE),
                 "$XX^T$ is invertible": always(lambda X: rank(mul(X, T(X))) == 4, WIDE), "The rank of $XX^T$ is $6$": always(lambda X: rank(mul(X, T(X))) == 6, WIDE)}),
}


# ------------------------------------------------------------------ the four GATE questions
def exam_keys():
    cv = "".join(l for l, v in zip("ABCD", (10, 512, 900, 1000)) if v == len(splits(1000 - 100, 1000 - 100)))
    ex = (DAY / "join-count.md").read_text().partition("## Reading")[0]
    sql = re.search(r"```sql\n(.*?);\n```", ex, re.S)[1].replace('"', "'")
    rows = len(database(tables(ex)).execute(sql).fetchall())
    d = at_height(sig, .4)
    la = "".join(l for l, ok in zip("ABCD", (always(lambda A: rank(A) == len(A), IND), always(null, IND), always(lambda A: det(A) == 0, IND), always(null, IND))) if ok)
    return [cv, str(rows), "%.2f" % d, la]


RULES = dict(zip(FILES, (CV, SQL, CALC, LA)))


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
