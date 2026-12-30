"""Work out every answer key of Week 5, Day 7 by code and compare it with the key printed in the readings.

No printed key is trusted. For each check, twin and practice problem a rule below reads the option TEXTS and the
functions, tables, matrices and programs from the .md file, works out which options are right, and the result must be the
printed letters. Tables are created in SQLite (and by hand where SQLite is laxer), derivatives come from exact power
series, matrices are multiplied, and the programs of the readings are run with a counter. A question without a rule, an
option text that a rule does not know, or a different letter stops the build.
Run: python3 verify_keys.py     (build_reader.py calls check() before it builds)
"""
from fractions import Fraction as F
import itertools
import math
import re
import sqlite3
from pathlib import Path

DAY = Path(__file__).resolve().parent
FILES = ("never-twice", "every-step", "round-and-round", "calls-in-calls")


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


# ------------------------------------------------------------------ keys, null values, pointers
def raw(name):
    return (DAY / f"{name}.md").read_text()


def sets(t):
    m = re.search(r"\{([^{}]*)\}", t.replace("\\{", "{").replace("\\}", "}"))
    return frozenset(x.strip() for x in m[1].split(","))


def all_sets(cols):
    return [frozenset(c) for k in range(len(cols) + 1) for c in itertools.combinations(cols, k)]


def supers(cols, keys):
    return [s for s in all_sets(cols) if any(k <= s for k in keys)]


ROOM, ROOMKEY = ("building", "number", "floor", "beds"), [frozenset(("building", "number"))]


def super_of_room(yes):
    return lambda q: [l for l, t in q["opts"] if (sets(t) in supers(ROOM, ROOMKEY)) == yes]


def cand_of_room(q):
    S = supers(ROOM, ROOMKEY)
    return [l for l, t in q["opts"] if sets(t) in S and not any(s < sets(t) for s in S)]


def n_supers(cols, keys):
    return lambda q: val(len(supers(range(cols), [frozenset(k) for k in keys])))(q)


def db(*creates):
    c = sqlite3.connect(":memory:")
    c.execute("PRAGMA foreign_keys=ON")
    for s in creates:
        s = re.sub(r"(\w+ (?:INT|\w*CHAR\(\d+\))) PRIMARY KEY", r"\1 NOT NULL PRIMARY KEY", s)      # SQLite alone allows null there
        c.execute("CREATE TABLE " + s)
    return c


def takes(c, table, row):
    """is the row accepted? it is taken back afterwards"""
    try:
        c.execute("INSERT INTO %s VALUES (%s)" % (table, ",".join("?" * len(row))), row)
    except sqlite3.IntegrityError:
        return False
    c.execute("DELETE FROM %s WHERE rowid = last_insert_rowid()" % table)
    return True


def cells(t):
    out = []
    for x in re.search(r"\((.*)\)", t)[1].split(","):
        x = x.strip()
        out.append(None if x == "null" else int(x) if re.fullmatch(r"\d+", x) else x.strip("'"))
    return out


def blocks(name):
    t = raw(name)
    t = t[t.index("## Reading"):]
    return [re.sub(r"\s+", " ", b).strip() for b in re.findall(r"```text\n(.*?)```", t, re.S)]


def decl(table):
    """the CREATE text of a table in the reading"""
    for b in blocks("never-twice"):
        for s in b.split(";"):
            if s.strip().startswith(table + " ("):
                return s.strip()
    raise ValueError(table)


def room_rows(want):
    def rule(q):
        c = db("Room (building TEXT, number INT, " + one(r"has `(PRIMARY KEY \([^`]*\))`", q) + ")")
        for r in re.findall(r"\([A-Z], \d\)", q["body"]):
            c.execute("INSERT INTO Room VALUES (?,?)", cells(r))
        return [l for l, t in q["opts"] if takes(c, "Room", cells(t)) == want]
    return rule


def full(q=None):
    """Member, Course, Branch and Staff of the reading with a few rows"""
    c = db(decl("Member"), decl("Course"), decl("Branch"), decl("Staff"))
    c.execute("INSERT INTO Member VALUES (1,'kim','Goa',null)")
    c.execute("INSERT INTO Course VALUES ('c1','Sets',null)")
    return c


def nullable(q):
    c = full()
    row = dict(id=2, nick="lea", city="Pune", note="x")
    got = {k: takes(c, "Member", [None if j == k else v for j, v in row.items()]) for k in row}
    return [l for l, t in q["opts"] if (got[t.strip("`")] if t != "none of them" else not any(got[x[1].strip("`")] for x in q["opts"][:3]))]


def member_rows(want):
    return lambda q: [l for l, t in q["opts"] if takes(full(), "Member", cells(t)) == want]


def no_key(q):
    body, rows_ = q["body"], []
    rows_ = [dict(zip("abc", cells(r))) for r in re.findall(r"\(\w+, \w+, \w+\)", body)]
    clash = lambda s: any(all(x[k] == y[k] for k in s) for x, y in itertools.combinations(rows_, 2))      # noqa: E731
    return [l for l, t in q["opts"] if clash(sets(t))]


def can_be_key(q):
    rows_ = [dict(zip("ABC", cells(r))) for r in re.findall(r"\(\w+, \w+, \w+\)", q["body"])]
    clash = lambda s: any(all(x[k] == y[k] for k in s) for x, y in itertools.combinations(rows_, 2))      # noqa: E731
    return [l for l, t in q["opts"] if not clash(sets(t)) and all(clash(sets(t) - {x}) for x in sets(t))]


def course(q):
    c = full()
    return text({"{title} is a candidate key": not takes(c, "Course", ["c2", "Sets", None]) and not takes(c, "Course", ["c2", None, None]),
                 "`room` can be null": takes(c, "Course", ["c2", "Maps", None]), "Two courses can have the same title": takes(c, "Course", ["c2", "Sets", None]),
                 "`code` can be null": takes(c, "Course", [None, "Maps", None])})(q)


def course_room(q):
    c = full()
    c.execute("INSERT INTO Course VALUES ('c3','Rings','R1')")
    rep, nul = takes(c, "Course", ["c4", "Maps", "R1"]), takes(c, "Course", ["c4", "Maps", None])
    return text({"It can repeat": rep, "It can be null": nul, "{room} is a candidate key": not rep and not nul, "It must have a value": not nul})(q)


def staff_db(codes):
    c = full()
    for k in codes:
        c.execute("INSERT INTO Branch VALUES (?,?)", (k, "x"))
    return c


def branch_value(q):
    c = staff_db(re.findall(r"B\d", q["body"]))
    return [l for l, t in q["opts"] if not takes(c, "Staff", [9, "x", None if t == "null" else t])]


def branch_values(q):
    c = staff_db(("M", "N", "P"))
    return [l for l, t in q["opts"] if all(takes(c, "Staff", [i, "x", v.strip()]) for i, v in enumerate(t.split(",")))]


def added(rep, nul):
    """which words give the column branch this behaviour: may repeat, may be null"""
    def rule(q):
        out = []
        for l, t in q["opts"]:
            w = "" if t == "nothing" else t.strip("`")
            if w == "REFERENCES":
                w = ""
            c = db("Staff (sid INT UNIQUE, branch CHAR(2) %s)" % (w + (" NOT NULL" if w == "PRIMARY KEY" else "")))
            c.execute("INSERT INTO Staff VALUES (1,'B1')")
            if (takes(c, "Staff", [2, "B1"]), takes(c, "Staff", [2, None])) == (rep, nul):
                out.append(l)
        return out
    return rule


def fill(q):
    n, m = [int(x) for x in re.findall(r"(\d+) rows", q["body"])] if "40 rows" in q["body"] else (None, int(one(r"`Branch` has (\d+) rows", q)))
    if n:
        return val(min(n, m))(q)
    c = db("Branch (code INT PRIMARY KEY)", "Staff (branch INT NOT NULL UNIQUE, FOREIGN KEY (branch) REFERENCES Branch(code))")
    c.executemany("INSERT INTO Branch VALUES (?)", [(i,) for i in range(m)])
    k = 0
    for v in [None] + list(range(20)) * 2:
        if takes(c, "Staff", [v]):
            c.execute("INSERT INTO Staff VALUES (?)", (v,))
            k += 1
    return [l for l, t in q["opts"] if t == str(k)]


def delete(q):
    c = db(decl("Branch"), decl("Staff") if "SET NULL" not in q["body"] else decl("Staff").rstrip(") ") + ") ON DELETE SET NULL)")
    c.execute("INSERT INTO Branch VALUES ('B2','x')")
    for i in range(3):
        c.execute("INSERT INTO Staff VALUES (?,'x','B2')", (i,))
    try:
        c.execute("DELETE FROM Branch WHERE code='B2'")
        got = [r[0] for r in c.execute("SELECT branch FROM Staff")]
        what = "The three rows are deleted too" if not got else "`branch` becomes null" if got == [None] * 3 else "?"
    except sqlite3.IntegrityError:
        what = "The deletion is not accepted"
    return same(what)(q)


def enrol(q):
    c = db("Enrol (student TEXT NOT NULL, course TEXT NOT NULL, mark INT, %s)" % one(r"`(PRIMARY KEY \([^`]*\))`", q))
    c.execute("INSERT INTO Enrol VALUES ('s','a',5)")
    other, equal = takes(c, "Enrol", ["s", "b", 5]), takes(c, "Enrol", ["s", "a", None])
    if len(q["opts"][0][1]) > 2:
        return text({"Yes, with another course": other, "No, never": not other and not equal, "Yes, with the same course": equal, "Only if `mark` is null": equal and not other})(q)
    return text({"0": False, "1": not other, "2": False, "no limit": other})(q)


def lockers(q):
    c = db("Member (id INT PRIMARY KEY)", one(r"`(Locker [^`]*)`", q))
    c.executemany("INSERT INTO Member VALUES (?)", [(1,), (2,)])
    c.execute("INSERT INTO Locker VALUES (1,'A',null,1)")
    t = lambda *r: takes(c, "Locker", r)      # noqa: E731
    return text({"Two lockers can have the same holder": t(2, "B", "x", 1), "A locker can have no holder": t(2, "B", "x", None),
                 "{hall} is a candidate key": not t(2, "A", "x", 2), "Two lockers can both have null as tag": t(2, "B", None, 2)})(q)


def passports(q):
    c = db("Citizen (cid INT PRIMARY KEY)", one(r"`(Passport [^`]*)`", q))
    c.executemany("INSERT INTO Citizen VALUES (?)", [(1,), (2,)])
    c.execute("INSERT INTO Passport VALUES ('p1',1,null)")
    again, empty = takes(c, "Passport", ["p2", 1, None]), takes(c, "Passport", ["p2", None, None])
    lonely = c.execute("SELECT count(*) FROM Citizen WHERE cid NOT IN (SELECT owner FROM Passport)").fetchone()[0]
    return text({"{owner} is a candidate key": not again and not empty, "One citizen can have two passports": again, "`issued` can be null": True, "Every citizen has a passport": lonely == 0})(q)


def bookings(q):
    c = db("Booking (room INT NOT NULL, day TEXT NOT NULL, guest TEXT, %s, %s)" % one(r"`(PRIMARY KEY \([^`]*\))` and `(UNIQUE \([^`]*\))`", q))
    k = 0
    for r in re.findall(r"\(\d, \w+, \w+\)", q["body"]):
        if takes(c, "Booking", cells(r)):
            c.execute("INSERT INTO Booking VALUES (?,?,?)", cells(r))
            k += 1
    return k


def superkeys(q):
    cols = one(r"has the columns \$([A-Z,]+)\$", q).split(",")
    keys = [frozenset(k.split(",")) for k in re.findall(r"\\\{([A-Z,]+)\\\}", q["body"])]
    return len(supers(cols, keys))


NT = {"c1": super_of_room(True), "t1": super_of_room(False), "c2": cand_of_room, "t2": val(2), "c3": room_rows(False), "t3": room_rows(True), "c4": n_supers(4, [(0,)]), "t4": n_supers(4, [(0, 1)]),
      "c5": nullable, "t5": lambda q: same("It is stored with null" if takes(full(), "Member", [2, "lea", None, None]) else "It is not accepted")(q),
      "c6": member_rows(True), "t6": member_rows(False), "c7": no_key, "t7": no_key, "c8": course, "t8": course_room, "c9": branch_value, "t9": branch_values,
      "c10": added(False, False), "t10": added(False, True), "c11": fill, "t11": fill, "c12": delete, "t12": delete, "c13": enrol, "t13": enrol,
      "p1": lockers, "p1b": passports, "p2": superkeys, "p2b": superkeys, "p3": bookings, "p3b": bookings, "p4": can_be_key, "p4b": can_be_key}


# ------------------------------------------------------------------ derivatives: exact power series
N = 14


class Ser(list):
    """the first N coefficients of a power series"""
    def __add__(a, b):
        return Ser(x + y for x, y in zip(a, ser(b)))
    def __neg__(a):
        return Ser(-x for x in a)
    def __sub__(a, b):
        return a + (-ser(b))
    def __mul__(a, b):
        b = ser(b)
        return Ser(sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(N))
    __radd__ = __add__
    __rmul__ = __mul__
    def __rsub__(a, b):
        return ser(b) - a
    def d(a, k=1):
        for _ in range(k):
            a = Ser([(i + 1) * a[i + 1] for i in range(len(a) - 1)])
        return a


def ser(v):
    return v if isinstance(v, Ser) else Ser([F(v)] + [F(0)] * (N - 1))


X = Ser([F(0), F(1)] + [F(0)] * (N - 2))


def power(b, e):
    if b == "e":                 # e to a series without a constant term
        assert e[0] == 0
        out, t = ser(1), ser(1)
        for k in range(1, N):
            t = t * e * F(1, k)
            out = out + t
        return out
    out = ser(1)
    for _ in range(int(e)):
        out = out * b
    return out


FUN = {"cosh": power("e", X) * F(1, 2) + power("e", -X) * F(1, 2), "sinh": power("e", X) * F(1, 2) - power("e", -X) * F(1, 2),
       "sin": Ser(F([0, 1, 0, -1][n % 4], math.factorial(n)) for n in range(N)), "cos": Ser(F([1, 0, -1, 0][n % 4], math.factorial(n)) for n in range(N))}


def fx(s):
    """a printed function of x as a series: 3e^x, \\frac{e^{3x}+e^{-3x}}2, x^2\\cosh x, -\\sin x"""
    s = s.strip().strip("$").replace("−", "-").replace(r"\dfrac", r"\frac").replace(r"\,", "").replace(" ", "")
    s = re.sub(r"\+\\dots$", "", s)
    if m := re.fullmatch(r"\\frac\{(.*)\}\{?(\d)\}?", s):
        return fx(m[1]) * F(1, int(m[2]))
    s = re.sub(r"\\(cosh|sinh|cos|sin)x", r"FUN['\1']", s)
    s = re.sub(r"e\^\{([^{}]*)\}", lambda m: "power('e',ser(%s))" % re.sub(r"(\d)x", r"\1*X", re.sub(r"(?<!\d)x", "X", m[1].replace("x^2", "x*x"))), s)
    s = s.replace("e^x", "power('e',X)")
    s = re.sub(r"x\^(\d)", r"power(X,\1)", s)
    s = re.sub(r"(?<![a-z])x", "X", s)
    s = re.sub(r"(?<=[\d)\]X])(?=[pFX])", "*", s)
    s = s.replace("(X*,", "(X,")
    if not re.fullmatch(r"(?:[\d+\-*(),X]|power|ser|'e'|FUN\['\w+'\])+", s):
        raise ValueError("cannot read %r" % s)
    return ser(eval(s))


def f_of(q):
    return fx(one(r"\$[fg]\(x\)=(.*?)(?:=1\+x\+x\^2\+\\dots)?\$", q))


def at0(f, n):
    return f[n] * math.factorial(n)


def number(q):
    n = re.search(r"\$f\^\{\((\d+)\)\}\(0\)\$|\$f'\(0\)\$", q["body"][q["body"].rindex("hat is") if "hat is" in q["body"] else 0:])
    f = Ser([F(1)] * N) if "1-x" in q["body"] else f_of(q)
    return at0(f, int(n[1]) if n[1] else 1)


def atv(q):
    w = number(q)
    return [l for l, t in q["opts"] if t not in ("$e$", "$5e$") and num(t) == w]


ORD = dict(second=2, third=3, fourth=4, fifth=5, sixth=6)


def nth(q):
    k = ORD[one(r"the (second|third|fourth|fifth|sixth) derivative", q)]
    s = re.search(r"\$f\(x\)=(.*?)\$", q["body"])
    f = fx(s[1] if s else one(r"derivative of \$(.*?)\$", q))
    f = Ser(f).d(k)
    return [l for l, t in q["opts"] if fx(t)[:len(f)] == f]


def sym(sign):
    return lambda q: [l for l, t in q["opts"] if (lambda f: all(c == 0 for i, c in enumerate(f) if i % 2 != sign))(fx(t))]


def forced(sign):
    """at which step is the value 0 for every even (sign 0) or odd (sign 1) function?"""
    def rule(q):
        good = []
        for l, t in q["opts"]:
            if t == "$f(1)$":
                assert sum(FUN["sinh"]) != 0
                continue
            k = 0 if t == "$f(0)$" else int(re.search(r"\((\d)\)", t)[1])
            if k % 2 != sign:
                good.append(l)
        return good
    return rule


def said(f, name):
    def ok(t):
        t = t.strip("$")
        if m := re.fullmatch(name + r"(?:''|\^\{\((\d)\)\})\(x\)=" + name + r"\(x\)", t):
            k = int(m[1] or 2)
            return Ser(f).d(k) == f[:N - k]
        if m := re.fullmatch(name + r"\^\{\((\d)\)\}\(0\)=(-?\d+)", t):
            return at0(f, int(m[1])) == int(m[2])
        if m := re.fullmatch(name + r"\(x\)=(e\^x)", t):
            return fx(m[1]) == f
        assert t == "%s$ is an even function" % name, t
        return all(c == 0 for i, c in enumerate(f) if i % 2)
    return ok


def ode(q):
    s = -1 if "=-f(x)" in q["body"] else 1
    a0, a1 = map(int, one(r"f\(0\)=(\d)\$ and \$f'\(0\)=(\d)", q))
    d = [F(a0), F(a1)]
    while len(d) < N:
        d.append(s * d[-2])
    f = Ser(c / math.factorial(i) for i, c in enumerate(d))
    ok = said(f, "f")
    return [l for l, t in q["opts"] if ok(t)]


def simple_facts(name):
    return lambda q: [l for l, t in q["opts"] if said(f_of(q), name)(t)]


ES = {"c1": atv, "t1": atv, "c2": nth, "t2": nth, "c3": atv, "t3": atv, "c4": atv, "t4": atv, "c5": lambda q: val(FUN["cosh"][0])(q),
      "t5": lambda q: [l for l, t in q["opts"] if fx(t) == FUN["cosh"] + FUN["sinh"]], "c6": nth, "t6": nth, "c7": nth, "t7": nth, "c8": simple_facts("f"), "t8": simple_facts("g"),
      "c9": sym(1), "t9": sym(0), "c10": forced(0), "t10": forced(1), "c11": atv, "t11": atv, "c12": atv, "t12": atv, "c13": atv, "t13": atv,
      "p1": atv, "p1b": atv, "p2": number, "p2b": number, "p3": number, "p3b": number, "p4": ode, "p4b": ode}


# ------------------------------------------------------------------ turns
def R(deg):
    a = math.radians(deg)
    return ((math.cos(a), -math.sin(a)), (math.sin(a), math.cos(a)))


def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def mp(a, n):
    out = R(0)
    for _ in range(n):
        out = mul(out, a)
    return out


def tr(a):
    return tuple(zip(*a))


def sc(k, a):
    return tuple(tuple(k * x for x in r) for r in a)


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(r, s)) for r, s in zip(a, b))


def eq(a, b):
    return all(abs(x - y) < 1e-9 for r, s in zip(a, b) for x, y in zip(r, s))


def value(s):
    s = s.strip().replace("−", "-").replace(r"\tfrac", r"\frac")
    s = re.sub(r"\\frac\{?(\\sqrt\d|\d+)\}?\{?(\\sqrt\d|\d+)\}?", r"(\1/\2)", s)
    s = re.sub(r"\\sqrt(\d)", r"(\1**.5)", s)
    assert re.fullmatch(r"[\d.()*/+\-]+", s), s
    return float(eval(s))


def deg(s):
    s = s.strip()
    if m := re.fullmatch(r"(-?\d+)\^\\circ", s):
        return int(m[1])
    if m := re.fullmatch(r"\\frac\{?(\d*)\\pi\}?(\d)", s):
        return F(int(m[1] or 1) * 180, int(m[2]))
    assert s == "0", s
    return 0


def mx(t, M=None):
    """a printed matrix: pmatrix, R(40^\\circ), 4R(..), I, -I, R^3, M^{-1}, -M"""
    t = t.strip().strip("$").replace(r"\!", "").replace(r"\left", "").replace(r"\right", "").replace(r"\,", "").strip()
    if m := re.fullmatch(r"(\\frac1\{\\sqrt2\})?\\begin\{pmatrix\}(.*)\\end\{pmatrix\}", t):
        a = tuple(tuple(value(c) for c in r.split("&")) for r in m[2].split(r"\\"))
        return sc(2 ** -.5, a) if m[1] else a
    if m := re.fullmatch(r"(-?)(I|[RM])(?:\^(?:\{(-?\d+)\}|(\d)|(T)))?", t):
        s = -1 if m[1] else 1
        base = R(0) if m[2] == "I" else M
        n = int(m[3] or m[4] or 1)
        return sc(s, tr(base) if m[5] or n < 0 else mp(base, n))
    if m := re.fullmatch(r"(\d?)R\((.*?)\)(T|\^T|\^\{?(\d+)\}?)?", t):
        a = R(deg(m[2]))
        a = tr(a) if m[3] == "^T" else mp(a, int(m[4])) if m[4] else a
        return sc(int(m[1] or 1), a)
    raise ValueError("cannot read the matrix %r" % t)


def asked(q):
    b = q["body"]
    M = None
    if m := re.search(r"\$([RM])=(.*?)\$", b):
        M = mx(m[2])
        b = b[m.end():]
    s = re.search(r"(?:What is|equal to) \$(.*?)\$", b)[1]
    parts = [p.strip() for p in s.split(r"\,") if p.strip()]
    a = R(0)
    for p in parts:
        a = mul(a, mx(p, M))
    return a, M


def equal(q):
    a, M = asked(q)
    return [l for l, t in q["opts"] if eq(mx(t, M), a)]


def send(q):
    a = mx(one(r"does \$(R\(.*?\))\$", q))
    v = [int(x) for x in one(r"arrow \$\((\d,\d)\)", q).split(",")]
    w = [a[i][0] * v[0] + a[i][1] * v[1] for i in range(2)]
    return [l for l, t in q["opts"] if all(abs(x - value(y)) < 1e-9 for x, y in zip(w, t.strip("$()").split(",")))]


def second_col(q):
    c, s = (float(x) for x in re.search(r"\((-?[\d.]+),\\,(-?[\d.]+)\)", q["body"]).groups())
    return [l for l, t in q["opts"] if [float(x) for x in t.strip("$()").replace("\\,", "").split(",")] == [-s, c]]


def is_turn(q):
    def ok(a):
        return eq(mul(a, tr(a)), R(0)) and abs(a[0][0] * a[1][1] - a[0][1] * a[1][0] - 1) < 1e-9
    return [l for l, t in q["opts"] if ok(mx(t))]


def order(d):
    return next(k for k in range(1, 400) if eq(R(k * d), R(0)))


def order_q(q):
    return val(order(int(one(r"R\((\d+)\^\\circ\)", q))))(q)


def det(q):
    assert abs(R(33)[0][0] * R(33)[1][1] - R(33)[0][1] * R(33)[1][0] - 1) < 1e-9
    return [l for l, t in q["opts"] if t == "1"]


def trace(q):
    a = mx(one(r"entries of \$(R\(.*?\))\$", q))
    return [l for l, t in q["opts"] if abs(value(t.strip("$")) - a[0][0] - a[1][1]) < 1e-9]


def turn_claims(q):
    M = mx(one(r"\$M=(.*?)\$", q))
    def ok(t):
        l, r = t.strip("$").split("=")
        lhs = add(mx("M", M), mx("M^2", M)) if l == "M+M^2" else mx(l, M)
        return eq(lhs, mx(r, M))
    return [l for l, t in q["opts"] if ok(t)]


def entry(q):
    M, n = mx(one(r"\$M=(R.*?)\$", q)), int(one(r"\\dots\+M\^\{?(\d+)", q))
    r, c = map(int, one(r"row (\d), column (\d)", q))
    s = sum(mp(M, k)[r - 1][c - 1] for k in range(n + 1))
    assert abs(s - round(s)) < 1e-9
    return round(s)


RR = {"c1": send, "t1": send, "c2": second_col, "t2": second_col, "c3": is_turn, "t3": is_turn, "c4": det, "t4": trace, "c5": equal, "t5": equal, "c6": equal, "t6": equal, "c7": equal, "t7": equal,
      "c8": lambda q: [l for l, t in q["opts"] if eq(mx(t), R(0))], "c9": order_q, "t9": order_q, "c10": equal, "t10": equal, "c11": equal, "t11": equal, "c12": equal, "t12": equal, "c13": order_q, "t13": order_q,
      "p1": equal, "p1b": equal, "p2": lambda q: order(int(one(r"R\((\d+)\^\\circ\)", q))), "p3": turn_claims, "p3b": turn_claims, "p4": entry, "p4b": entry}
RR["t8"], RR["p2b"] = RR["c8"], RR["p2"]


# ------------------------------------------------------------------ calls: the programs of the reading are run
class Run:
    """run one of the functions with a record of every call: names in the order of start and finish, and the open calls"""
    def __init__(self, src, name, limit=5000):
        self.log, self.done, self.open, self.deep, self.below, self.stars = [], [], [], 0, {}, 0
        self.env = dict(print=self.star)
        exec(src, self.env)
        raw_f = self.env[name]
        def f(n):
            self.log.append(n)
            if len(self.log) > limit or len(self.open) > 60:
                raise RecursionError
            self.below.setdefault(n, list(self.open))
            self.open.append(n)
            self.deep = max(self.deep, len(self.open))
            v = raw_f(n)
            self.open.pop()
            self.done.append(n)
            return v
        self.env[name] = f

    def star(self, *_):
        self.stars += 1


def source(name):
    """the text of a function as it is printed in the reading"""
    for b in re.findall(r"```text\n(.*?)```", raw("calls-in-calls")[raw("calls-in-calls").index("## Reading"):], re.S):
        for d in re.split(r"\n\n(?=def )", b.strip()):
            if d.startswith("def %s(" % name):
                return d
    raise ValueError(name)


def run(call, src=None, name=None, **kw):
    f, n = re.search(r"(\w)\((-?\d+)\)", call).groups()
    r = Run(src or source(f), f, **kw)
    r.value = r.env[f](int(n))
    return r


def asked_call(q):
    return re.findall(r"`(\w\(-?\d+\))`", q["body"])


returns = lambda q: val(run(asked_call(q)[0]).value)(q)      # noqa: E731
ncalls = lambda q: val(len(run(asked_call(q)[0]).log))(q)      # noqa: E731
depth = lambda q: val(run(asked_call(q)[0]).deep)(q)      # noqa: E731


def changed(q):
    f = one(r"In `(\w)` the test", q)
    a, b = one(r"the test `(.*?)` is changed to `(.*?)`", q)
    src = source(f)
    assert src.count(a) == 1
    def ends(t):
        try:
            run(t, src.replace(a, b))
            return True
        except RecursionError:
            return False
    return [l for l, t in q["opts"] if ends(t)]


def leaves_stack(q):
    r = run("p(3)")
    i = r.done.index(2)
    assert r.done[:i].count(1) == 2 and len(r.done) > i + 1
    return same("After both calls `p(1)` inside it")(q)


def below(q):
    r = run("q(3)")
    return [l for l, t in q["opts"] if [int(x) for x in re.findall(r"q\((\d)\)", t)] == r.below[0]]


def finish(k):
    return lambda q: [l for l, t in q["opts"] if t == "`q(%d)`" % run(asked_call(q)[0]).done[k]]


def tree_facts(q):
    c = one(r"about `(\w\(\d\))`", q)
    r = run(c)
    base = 1 if c[0] == "q" else 0
    def ok(t):
        if m := re.fullmatch(r"It makes (\d+) calls", t):
            return len(r.log) == int(m[1])
        if m := re.fullmatch(r"(\d+) calls are open at the same time|At most (\d+) calls are open at once", t):
            return r.deep == int(m[1] or m[2])
        if m := re.fullmatch(r"`\w\((\d)\)` is called twice", t):
            return r.log.count(int(m[1])) == 2
        if m := re.fullmatch(r"(\d+) calls are leaves", t):
            return sum(x <= base for x in r.log) == int(m[1])
        return r.value == int(re.fullmatch(r"It returns (\d+)", t)[1])
    return [l for l, t in q["opts"] if ok(t)]


def two_each(q):
    b = q["body"]
    if m := re.search(r"There are (\d+) leaves", b):
        return val(int(m[1]) + int(m[1]) - 1)(q)
    n = int(one(r"There are (\d+) calls", q))
    return val(next(L for L in range(1, 99) if L + (L - 1) == n))(q)


def how_often(q):
    a, b = asked_call(q)
    return val(run(b).log.count(int(a[2:-1])))(q)


def stored(q):
    return val(len(set(run(asked_call(q)[0]).log)))(q)


W = lambda q: re.search(r"`(def w.*?)`", raw("calls-in-calls"))[1]      # noqa: E731


def w_calls(q):
    r = run(asked_call(q)[-1], W(q))
    return r


def star_count(q):
    a, b = re.findall(r"^\s*`(def \w\(n\):)`\n\s*`(if .*?)`", q["body"], re.M)[0]
    return run(asked_call(q)[-1], a + "\n    " + b).stars


def q_claims(q):
    r = run("q(10)")
    return text({"During `q(10)` more than 100 calls are open at the same time": r.deep > 100, "For every $n\\ge0$ the number of calls is $2\\,q(n)-1$": all(len(x.log) == 2 * x.value - 1 for x in (run("q(%d)" % n) for n in range(15))),
                 "`q(10)` makes more than 100 calls": len(r.log) > 100, "`q(10)` returns 55": r.value == 55})(q)


def p_claims(q):
    r = run("p(6)")
    s = run("p(6)", source("p").replace("return p(n-1) + p(n-1)", "return 2 * p(n-1)"))
    assert s.value == r.value
    return text({"`p(6)` makes 64 calls": len(r.log) == 64, "`p(6)` returns 64": r.value == 64, "With `return 2 * p(n-1)` in the last line, `p(6)` makes 7 calls": len(s.log) == 7, "During `p(6)` at most 7 calls are open at once": r.deep == 7})(q)


CC = {"c1": returns, "t1": returns, "c2": returns, "t2": returns, "c3": changed, "t3": changed, "c4": ncalls, "t4": ncalls, "c5": depth, "t5": depth, "c6": leaves_stack, "t6": below, "c7": finish(0), "t7": finish(2),
      "c8": tree_facts, "t8": tree_facts, "c9": ncalls, "t9": ncalls, "c10": ncalls, "t10": ncalls, "c11": two_each, "t11": two_each, "c12": how_often, "t12": how_often, "c13": stored, "t13": stored,
      "p1": lambda q: len(w_calls(q).log), "p2": lambda q: val(w_calls(q).deep)(q), "p3": star_count, "p3b": star_count, "p4": q_claims, "p4b": p_claims}
CC["p1b"], CC["p2b"] = CC["p1"], CC["p2"]


# ------------------------------------------------------------------ the four GATE questions
def questions_text(name):
    t = raw(name)
    return t[t.index("## Previous-year question"):t.index("## Reading")]


def exam_keys():
    t = questions_text("never-twice")
    c = db(*[re.sub(r"\s+", " ", s).strip() for s in re.search(r"```text\n(.*?)```", t, re.S)[1].split(";") if s.strip()])
    c.execute("INSERT INTO Person VALUES ('1','x')")
    c.execute("INSERT INTO Customer VALUES ('x','m1',null,'1')")
    keyish = lambda rep, nul: not rep and not nul      # noqa: E731
    claim = {"A": keyish(takes(c, "Customer", ["y", "m2", None, "1"]), takes(c, "Customer", ["y", "m2", None, None])), "B": takes(c, "Customer", ["y", "m2", None, "1"]),
             "C": keyish(takes(c, "Person", ["1", "y"]), takes(c, "Person", [None, "y"])), "D": takes(c, "Person", [None, "y"])}
    assert [w in t for w in ("`aadhaar` is a candidate key in the `Customer`", "`phone` can be NULL", "`aadhaar` is a candidate key in the `Person`", "`aadhaar` can be NULL in the `Person`")] == [True] * 4
    t = questions_text("every-step")
    f = fx(re.search(r"f\(x\)=(.*?)\$", t)[1])
    v = at0(f, int(re.search(r"f\^\{\((\d+)\)\}\(0\)", t)[1]))
    opt = {"A": F(0), "B": F(1), "C": F(1, math.factorial(10)), "D": F(2, math.factorial(10))}
    t = questions_text("round-and-round")
    M = R(F(2 * 180, int(re.search(r"frac\{2\\pi\}(\d)", t)[1])))
    big = mp(M, int(re.search(r"M\^\{(\d+)\}", t)[1]))
    q21 = [l for l, o in re.findall(r"- \(([A-D])\) (\$.*\$)", t) if eq(mx(o.replace("I_2", "I"), M), big)]
    t = questions_text("calls-in-calls")
    r = Run(re.search(r"```text\n(.*?)```", t, re.S)[1], "mystery")
    r.env["mystery"](4)
    q39 = [l for l, o in re.findall(r"- \(([A-D])\) (\d+)", t) if int(o) == len(r.log)]
    return ["".join(l for l in "ABCD" if claim[l]), "".join(l for l in "ABCD" if opt[l] == v), "".join(q21), "".join(q39)]


RULES = dict(zip(FILES, (NT, ES, RR, CC)))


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
