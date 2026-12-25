"""Work out every answer key of Week 5, Day 1 by code and compare it with the key printed in the readings.

No printed key is trusted. For each check, twin and practice problem a rule below reads the option TEXTS
and, where there is one, the printed table from the .md file, works out which options are right, and the result
must be the printed letters. Tests are counted with exact fractions, games are played out, and digit questions
are answered by going through all three-digit numbers. NAT answers are computed as numbers. A question without
a rule, an option text that a rule does not know, or a different letter stops the build.
Run: python3 verify_keys.py     (build_reader.py calls check() before it builds)
"""
from fractions import Fraction as F
from itertools import permutations, product
import re
from math import prod
from pathlib import Path

DAY = Path(__file__).resolve().parent
FILES = ("positive-test", "row-or-column", "worst-reply", "digit-product")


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


# ------------------------------------------------------------------ a medical test
def bayes(p, s, f):
    """all shares of a test: base rate, sensitivity, false positive rate"""
    p, s, f = (F(str(x)) for x in (p, s, f))
    sp, hp = p * s, (1 - p) * f
    return dict(sp=sp, hp=hp, pos=sp + hp, ppv=sp / (sp + hp), miss=p * (1 - s) / (1 - sp - hp), sn=p * (1 - s), hn=(1 - p) * (1 - f))


def given(q, n):
    """the first n numbers of the question itself, in the order in which they are printed"""
    got = nums(q["body"])
    assert len(got) >= n, got
    return got[:n]


def b3(key, places=2):
    return lambda q: near(bayes(*given(q, 3))[key], places)(q)


def table_facts(table):
    """statements about a printed sick/healthy table; the sums of the table are checked first"""
    def rule(q):
        g = grid(q)
        for r in g:
            assert r[0] + r[1] == r[2]
        (a, b, c), (d, e, f) = g[:2]
        return text({t: fn(a, b, c, d, e, f) for t, fn in table.items()})(q)
    return rule


def say(x, places=4):
    return round(float(x), places)


def trend(up):
    v = [bayes(F(k, 100), .9, .15)["ppv"] for k in range(1, 100)]
    v = v if up else v[::-1]
    assert all((a < b) if up else (a > b) for a, b in zip(v, v[1:]))
    return same("It rises." if up else "It falls.")


BAR = {"Among the positive people, the share who are sick": ("sick", "+"), "Among all people, the share who are sick and positive": None,
       "Among the sick people, the share who are positive": ("+", "sick"), "Among the healthy people, the share who are positive": ("+", "healthy")}
T3, T3B = bayes(".05", ".96", ".08"), bayes(".5", ".7", ".1")


def half(q):
    s, f = given(q, 2)
    ok = [l for l, t in q["opts"] if bayes(num(t), s, f)["ppv"] == F(1, 2)]
    return ok


PT = {
    "c1": lambda q: val(given(q, 2)[0] / given(q, 2)[1])(q), "t1": lambda q: val(given(q, 2)[0] / given(q, 2)[1])(q),
    "c2": lambda q: val(given(q, 2)[1] / given(q, 2)[0])(q), "t2": lambda q: val(given(q, 2)[1] / given(q, 2)[0])(q),
    "c3": text({"0.07": 1 - F("0.93") == F("0.07"), "0.93": False, "0.7": False, "It depends on the base rate": False}),
    "t3": lambda q: val(1 - given(q, 2)[1] / given(q, 2)[0])(q),
    "c4": text({t: v == ("+", "sick") for t, v in BAR.items()}), "t4": text({t: v == ("sick", "+") for t, v in BAR.items()}),
    "c5": lambda q: val(prod(given(q, 3)))(q), "t5": lambda q: val(prod(given(q, 3)))(q),
    "c6": lambda q: (lambda n, p, f: val(n * (1 - p) * f)(q))(*given(q, 3)), "t6": lambda q: (lambda n, p, f: val(n * (1 - p) * f)(q))(*given(q, 3)),
    "c7": lambda q: near(given(q, 1)[0] / sum(given(q, 2)))(q), "t7": lambda q: near(given(q, 1)[0] / sum(given(q, 2)))(q),
    "c8": table_facts({"$P(+)=0.25$": lambda a, b, c, d, e, f: (a + d) / (c + f) == F("0.25"), "$P(\\text{sick}\\mid +)=0.7$": lambda a, b, c, d, e, f: a / (a + d) == F("0.7"),
                       "The specificity is 0.8.": lambda a, b, c, d, e, f: e / f == F("0.8"), "$P(\\text{sick}\\mid -)=0.04$": lambda a, b, c, d, e, f: b / (b + e) == F("0.04")}),
    "t8": table_facts({"$P(+)=0.21$": lambda a, b, c, d, e, f: (a + d) / (c + f) == F("0.21"), "$P(\\text{sick}\\mid +)=0.21$": lambda a, b, c, d, e, f: a / (a + d) == F("0.21"),
                       "The sensitivity is 0.71.": lambda a, b, c, d, e, f: a / c == F("0.71"), "The specificity is 0.92.": lambda a, b, c, d, e, f: e / f == F("0.92")}),
    "c9": trend(False), "t9": trend(True), "c10": b3("ppv"), "t10": b3("ppv"), "c11": b3("ppv"), "t11": b3("ppv"), "c12": b3("ppv"), "t12": b3("miss"),
    "c13": b3("ppv"), "t13": b3("ppv"),
    "p1": lambda q: (lambda a, da, b, db: round(b * db / (a * da + b * db), 2))(*given(q, 4)), "p1b": lambda q: (lambda a, da, b, db: round(b * db / (a * da + b * db), 2))(*given(q, 4)),
    "p2": lambda q: (lambda p, s, c: round(bayes(p, s, 1 - c)["miss"], 2))(*given(q, 3)), "p2b": lambda q: (lambda p, s, c: round(bayes(p, s, 1 - c)["miss"], 2))(*given(q, 3)),
    "p3": text({"Among the positive people, more are healthy than sick": T3["hp"] > T3["sp"], "$P(\\text{sick}\\mid +)=0.96$": T3["ppv"] == F("0.96"),
                "$P(+)=0.124$": T3["pos"] == F("0.124"), "$P(\\text{sick}\\mid -)<0.01$": T3["miss"] < F("0.01")}),
    "p3b": text({"$P(+)=0.4$": T3B["pos"] == F("0.4"), "$P(\\text{sick}\\mid +)=0.875$": T3B["ppv"] == F("0.875"),
                 "$P(\\text{sick}\\mid -)=0.3$": T3B["miss"] == F("0.3"), "$P(\\text{healthy}\\mid +)=0.1$": 1 - T3B["ppv"] == F("0.1")}),
    "p4": half, "p4b": half,
}


# ------------------------------------------------------------------ confusion matrices (rows: true class)
def row(M, i):
    return M[i][i] / sum(M[i])


def col(M, i):
    return M[i][i] / sum(r[i] for r in M)


def acc(M):
    return F(sum(M[i][i] for i in range(len(M)))) / sum(map(sum, M))


def f1(p, r):
    return 2 * p * r / (p + r)


def two(a, wrong_a, b, wrong_b):
    """class totals and mistakes -> the table"""
    return [[F(a - wrong_a), F(wrong_a)], [F(wrong_b), F(b - wrong_b)]]


PETS = [[F(36), F(4)], [F(12), F(8)]]


def pets(i, j):
    def rule(q):
        _, head, rows = first_table("row-or-column")
        assert head[1:3] == ["cat", "dog"] and [[F(x) for x in r[1:3]] for r in rows[:2]] == PETS
        assert [F(x) for x in rows[2][1:]] == [48, 12, 60]
        return val(PETS[i][j])(q)
    return rule


def cell(f, i):
    return lambda q: near(f(grid(q), i))(q)


def matrix_facts(table):
    return lambda q: text({t: fn(grid(q)) for t, fn in table.items()})(q)


def with_threshold(which):
    """take away (or add) the least sure B predictions of many small examples; which numbers can fall?"""
    falls = set()
    for truth in product("AB", repeat=6):                 # items in order of their score, highest first
        if "B" not in truth or "A" not in truth:
            continue
        def m(k):
            hit = truth[:k].count("B")
            return dict(pb=F(hit, k) if k else None, rb=F(hit, truth.count("B")), acc=F(hit + truth[k:].count("A"), 6), pa=F(truth[k:].count("A"), 6 - k) if k < 6 else None)
        for k in range(1, 5):
            for k2 in range(k + 1, 6):
                a, b = m(k), m(k2)
                falls |= {n for n in a if b[n] < a[n]}
    return falls


def stricter():
    """a clear class: B items have the higher scores more often. The precision then rises with the limit."""
    pr = [F(sum(range(k, 11)), sum(range(k, 11)) + sum(10 - x for x in range(k, 11))) for k in range(0, 10)]
    return all(a < b for a, b in zip(pr, pr[1:]))


def acc_from(q):
    """real A, real B, predicted as A, precision of A"""
    a, b, called, p = given(q, 4)
    right = p * called
    return near((right + b - (called - right)) / (a + b))(q)


def spam_f1(q):
    called, hit, missed = given(q, 3)
    return round(f1(hit / called, hit / (hit + missed)), 2)


def spam_acc(q):
    s, n, r, p = given(q, 4)
    hit = r * s
    return round(1 - (s - hit + hit / p - hit) / n, 2)


def constant(q, share, says_positive):
    a = share if says_positive else 1 - share
    out = []
    for l, t in q["opts"]:
        m = re.match(r"The (accuracy|recall) is ([\d.]+) and the (recall|precision)(?: of the positive class)? is ([\d.]+)$", t)
        true = dict(accuracy=a, recall=F(1 if says_positive else 0), precision=share if says_positive else None)
        out += [l] if true[m[1]] == F(m[2]) and true[m[3]] == F(m[4]) else []
    return out


M1, M1B = two(40, 4, 20, 10), two(25, 10, 50, 5)
RC = {
    "c1": pets(1, 0), "t1": pets(0, 1), "c2": lambda q: val(given(q, 2)[0] - given(q, 2)[1])(q), "t2": lambda q: val(given(q, 2)[0] - given(q, 2)[1])(q),
    "c3": lambda q: (lambda a, n, b, m: near((a + b) / (n + m))(q))(*given(q, 4)), "t3": lambda q: (lambda a, n, b, m: near((a + b) / (n + m))(q))(*given(q, 4)),
    "c4": lambda q: near(max(given(q, 2)) / sum(given(q, 2)))(q), "t4": lambda q: near(max(given(q, 2)) / sum(given(q, 2)))(q),
    "c5": cell(row, 0), "t5": cell(row, 1), "c6": cell(col, 0), "t6": cell(col, 1),
    "c7": same("All items that were predicted as B"), "t7": same("All items that really are B"),
    "c8": matrix_facts({"The recall of P is 0.9.": lambda M: row(M, 0) == F("0.9"), "The precision of P is 0.9.": lambda M: col(M, 0) == F("0.9"),
                        "For N, the precision is higher than the recall.": lambda M: col(M, 1) > row(M, 1), "The accuracy is 0.9.": lambda M: acc(M) == F("0.9")}),
    "t8": matrix_facts({"The recall of P is 0.875.": lambda M: row(M, 0) == F("0.875"), "The precision of P is 0.875.": lambda M: col(M, 0) == F("0.875"),
                        "The recall of N is 0.9.": lambda M: row(M, 1) == F("0.9"), "The precision of N is 0.9.": lambda M: col(M, 1) == F("0.9")}),
    "c9": text({"The precision of B": stricter(), "The recall of B": False, "The number of real B items": False, "The number of items called B": False}),
    "t9": text({"The precision of B": "pb" not in with_threshold(0), "The accuracy": "acc" not in with_threshold(0), "The recall of B": "rb" not in with_threshold(0),
                "The precision of A": "pa" not in with_threshold(0)}),
    "c10": lambda q: near(f1(*given(q, 2)))(q), "t10": lambda q: near(f1(*given(q, 2)))(q),
    "c11": lambda q: val(sum(given(q, 2)) / 2)(q), "t11": lambda q: val(sum(given(q, 2)) / 2)(q), "c12": acc_from, "t12": acc_from, "c13": cell(col, 1), "t13": cell(col, 2),
    "p1": text({"The accuracy is $\\frac{23}{30}$": acc(M1) == F(23, 30), "The precision of B is higher than the precision of A": col(M1, 1) > col(M1, 0),
                "The recall of A is higher than the recall of B": row(M1, 0) > row(M1, 1), "The error rate is $\\frac{7}{30}$": 1 - acc(M1) == F(7, 30)}),
    "p1b": text({"The accuracy is $\\frac34$": acc(M1B) == F(3, 4), "The precision of B is higher than the precision of A": col(M1B, 1) > col(M1B, 0),
                 "The recall of A is higher than the recall of B": row(M1B, 0) > row(M1B, 1), "More items were predicted as B than as A": M1B[0][1] + M1B[1][1] > M1B[0][0] + M1B[1][0]}),
    "p2": spam_f1, "p2b": spam_f1, "p3": spam_acc, "p3b": spam_acc,
    "p4": lambda q: constant(q, given(q, 1)[0] / 100, False), "p4b": lambda q: constant(q, given(q, 1)[0] / 100, True),
}


# ------------------------------------------------------------------ games, played out
def lowest(r):
    return min(range(len(r)), key=lambda j: r[j])


def solve(G):
    """-> best row (from 1), value, worst reply to it (from 1); the best row and the reply must be the only ones"""
    mins = [min(r) for r in G]
    v = max(mins)
    assert mins.count(v) == 1
    i = mins.index(v)
    assert G[i].count(v) == 1
    return i + 1, v, lowest(G[i]) + 1


def best(q):
    return val(solve(grid(q))[0])(q)


def means(q):
    m = [sum(r) / len(r) for r in grid(q)]
    assert m.count(max(m)) == 1
    return val(m.index(max(m)) + 1)([] or dict(q, opts=[(l, t) for l, t in q["opts"] if t.isdigit()]))


def game_facts(table):
    return lambda q: text({t: fn(grid(q)) for t, fn in table.items()})(q)


def values_in(q):
    return nums(q["body"].partition("values" if "values" in q["body"] else "results")[2])


def move_table(i, j):
    def rule(q):
        rows = first_table("worst-reply")[2]
        G = [[int(x) for x in r[1:]] for r in rows]
        assert G == [[7, 2, 9], [8, -1, 3], [4, 6, 5]]
        return val(G[i - 1][j - 1])(q)
    return rule


def min_first(q):
    m = [max(r) for r in grid(q)]
    assert m.count(min(m)) == 1
    return val(m.index(min(m)) + 1)(q)


def dominated(q):
    """the rows of the text: 'give 4, 6, 5 for move 1 and 3, 6, 2 for move 2'"""
    rows = [[int(x) for x in s.split(",")] for s in re.findall(r"((?:\d+, )+\d+) for move", q["body"])]
    a, b = rows
    dom = lambda x, y: all(p <= r for p, r in zip(x, y)) and x != y      # noqa: E731
    return text({"Move 1": dom(a, b), "Move 2": dom(b, a), "Both moves": dom(a, b) and dom(b, a), "Neither move": not dom(a, b) and not dom(b, a)})(q)


GAMES = [[[r[0], r[1]], [r[2], r[3]], [r[4], r[5]]] for r in permutations((3, -2, 8, 5, 4, 11))]


def change(f, value_text):
    ok = all(solve([[f(x) for x in r] for r in G])[0] == solve(G)[0] and solve([[f(x) for x in r] for r in G])[2] == solve(G)[2]
             and solve([[f(x) for x in r] for r in G])[1] == f(solve(G)[1]) for G in GAMES)
    return lambda q: [l for l, t in q["opts"] if t == value_text and ok]


def mistake(q):
    """the best row, but any reply: the result against the value; and rows that are worse than the best one"""
    ok = all(min(G[solve(G)[0] - 1]) == solve(G)[1] and max(G[solve(G)[0] - 1]) > solve(G)[1] for G in GAMES)
    top = all(max(G[solve(G)[0] - 1]) == max(map(max, G)) for G in GAMES)
    return text({"It is at least the value of the game.": ok, "It is below the value of the game.": False, "It is 0.": False, "It is always the largest number of the table.": top})(q)


def worse_row(q):
    ok = all(min(r) < solve(G)[1] for G in GAMES for i, r in enumerate(G) if i + 1 != solve(G)[0])
    return text({"It is above the value of the game.": False, "It is equal to the value of the game.": False, "It is below the value of the game.": ok, "It is the mean of the row.": False})(q)


def random_minus_min(q):
    G = grid(q)
    return max(sum(r) / len(r) for r in G) - solve(G)[1]


def with_x(q, x):
    return [[F(x) if c == "x" else c for c in r] for r in grid(q)]


def rows_best(G):
    mins = [min(r) for r in G]
    return [i + 1 for i, m in enumerate(mins) if m == max(mins)]


XS = range(-30, 31)


def unknown(q):
    out = []
    for l, t in q["opts"]:
        m = re.match(r"For \$x=(-?\d+)\$ the best strategy is (\d)$", t)
        if m:
            ok = rows_best(with_x(q, m[1])) == [int(m[2])]
        elif re.match(r"For some \$x\$ the value of the game is (\d+)$", t):
            ok = any(max(map(min, with_x(q, x))) == int(t.split()[-1]) for x in XS)
        elif re.match(r"For every \$x\$ the value of the game is at least (\d+)$", t):
            ok = all(max(map(min, with_x(q, x))) >= int(t.split()[-1]) for x in XS)
        elif re.match(r"For no \$x\$ is (\d) the best strategy$", t):
            ok = all(int(t.split()[4]) not in rows_best(with_x(q, x)) for x in XS)
        else:
            raise ValueError("unknown statement %r" % t)
        out += [l] if ok else []
    return out


def three_moves(q):
    G = [[max(nums(c)) for c in r] for r in grid(q)]
    i, v, _ = solve(G)
    return same("Move %d, value %d" % (i, v))(q)


WR = {
    "c1": lambda q: (lambda v: val(v.index(max(v)) + 1)(q))(values_in(q)), "t1": lambda q: (lambda v: val(v.index(max(v)) + 1)(q))(values_in(q)),
    "c2": move_table(1, 3), "t2": move_table(3, 2),
    "c3": lambda q: val(lowest(values_in(q)) + 1)(q), "t3": lambda q: val(lowest(values_in(q)) + 1)(q),
    "c4": lambda q: val(min(values_in(q)))(q), "t4": lambda q: val(min(values_in(q)))(q), "c5": best, "t5": best,
    "c6": lambda q: (lambda s: same("MAX %d, then MIN %d" % (s[0], s[2]))(q))(solve(grid(q))), "t6": lambda q: (lambda s: same("MAX %d, then MIN %d" % (s[0], s[2]))(q))(solve(grid(q))),
    "c7": same("MIN chooses the reply."), "t7": same("MIN gives only one of the replies, the worst one."),
    "c8": game_facts({"The best strategy is 2.": lambda G: solve(G)[0] == 2, "The best strategy is 3.": lambda G: solve(G)[0] == 3, "The value of the game is 4.": lambda G: solve(G)[1] == 4,
                      "The worst reply to move 1 is reply 2.": lambda G: lowest(G[0]) == 1}),
    "t8": game_facts({"The value of the game is 1.": lambda G: solve(G)[1] == 1, "The best strategy is 2.": lambda G: solve(G)[0] == 2, "The worst reply to move 3 is reply 1.": lambda G: lowest(G[2]) == 0,
                      "The best strategy is 1.": lambda G: solve(G)[0] == 1}),
    "c9": means, "t9": means, "c10": mistake, "t10": worse_row, "c11": min_first, "t11": min_first, "c12": dominated, "t12": dominated,
    "c13": change(lambda x: x + 10, "The best strategy stays, and the value is 10 larger."), "t13": change(lambda x: 2 * x, "The best strategy stays, and the value is doubled."),
    "p1": lambda q: solve(grid(q))[0], "p1b": lambda q: solve(grid(q))[0], "p2": random_minus_min, "p2b": random_minus_min, "p3": unknown, "p3b": unknown, "p4": three_moves, "p4b": three_moves,
}


# ------------------------------------------------------------------ digits, by going through all numbers
def digits(n):
    return [int(c) for c in str(n)]


def with_product(p, places=3):
    return [n for n in range(10 ** (places - 1), 10 ** places) if prod(digits(n)) == p]


def splits_of(p, places=3):
    return sorted({tuple(sorted(digits(n))) for n in with_product(p, places)})


def sums(p, places=3):
    return {sum(s) for s in splits_of(p, places)}


def the(xs):
    x, = xs
    return x


def last_num(q):
    return int(re.findall(r"\d+", q["body"].replace("three-digit", "").replace("two-digit", ""))[-1])


def zero_or_odd(find, table):
    """statements about all numbers up to 9999 whose digit product passes the test"""
    some = [digits(n) for n in range(1, 10000) if find(prod(digits(n)))]
    return text({t: all(fn(d) for d in some) for t, fn in table.items()})


def isprime(n):
    return n > 1 and all(n % d for d in range(2, n))


def factorization(q):
    n = last_num(q)
    out = []
    for l, t in q["opts"]:
        fs = []
        for f in t.strip("$").split("\\cdot"):
            b, _, e = f.partition("^")
            fs += [int(b)] * int(e or 1)
        assert prod(fs) == n
        out += [l] if all(map(isprime, fs)) else []
    return out


def possible(q):
    return [l for l, t in q["opts"] if any(with_product(int(t), k) for k in (1, 2, 3, 4))]


def digit_facts(p, table):
    ns = with_product(p)
    return text({t: bool(fn(ns)) for t, fn in table.items()})


def uses(ds):
    return val(len([n for n in range(100, 1000) if sorted(digits(n)) == sorted(ds)]))


def by_sum(q):
    p, s = nums(q["body"].replace("three-digit", ""))[:2]
    return same(", ".join(map(str, the([d for d in splits_of(p) if sum(d) == s]))))(q)


every = lambda f: lambda ns: ns and all(f(digits(n)) for n in ns)      # noqa: E731
DP = {
    "c1": lambda q: (lambda h, t, o: val(100 * h + 10 * t + o)(q))(*given(q, 3)), "t1": lambda q: (lambda h, t, o: val(100 * h + 10 * t + o)(q))(*given(q, 3)),
    "c2": lambda q: val(sum(digits(last_num(q))))(q), "t2": lambda q: val(sum(digits(last_num(q))))(q),
    "c3": lambda q: val(prod(digits(last_num(q))))(q), "t3": lambda q: val(prod(digits(last_num(q))))(q),
    "c4": zero_or_odd(lambda p: p == 0, {"All digits are 0.": lambda d: not any(d), "At least one digit is 0.": lambda d: 0 in d, "The last digit is 0.": lambda d: d[-1] == 0, "The digit sum is 0.": lambda d: sum(d) == 0}),
    "t4": zero_or_odd(lambda p: p % 2, {"Every digit is odd.": lambda d: all(x % 2 for x in d), "Only the last digit is odd.": lambda d: d[-1] % 2 and not any(x % 2 for x in d[:-1]),
                                        "The digit sum is even.": lambda d: sum(d) % 2 == 0, "Exactly one digit is odd.": lambda d: sum(x % 2 for x in d) == 1}),
    "c5": factorization, "t5": factorization, "c6": possible, "t6": possible,
    "c7": lambda q: val(the(sums(last_num(q), 2)))(q), "t7": lambda q: val(the(sums(last_num(q), 2)))(q),
    "c8": digit_facts(35, {"One of the digits is 1.": every(lambda d: 1 in d), "The digit sum is 12.": every(lambda d: sum(d) == 12), "One of the digits is 7.": every(lambda d: 7 in d),
                           "There is no such number.": lambda ns: not ns}),
    "t8": digit_facts(14, {"The digit sum is 9.": every(lambda d: sum(d) == 9), "The digit sum is 10.": every(lambda d: sum(d) == 10), "One of the digits is 1.": every(lambda d: 1 in d),
                           "The number must be even.": every(lambda d: d[-1] % 2 == 0)}),
    "c9": uses([2, 5, 9]), "t9": uses([3, 3, 8]), "c10": val(len(splits_of(12))), "t10": val(len(splits_of(20))), "c11": val(min(with_product(36))), "t11": val(max(with_product(36))),
    "c12": uses([0, 1, 5]), "t12": uses([0, 0, 7]), "c13": by_sum, "t13": by_sum,
    "p1": val(the(sums(105))), "p1b": val(the(sums(315))), "p2": len(with_product(30)), "p2b": len(with_product(45)),
    "p3": digit_facts(16, {"The digit sum can be 9": lambda ns: 9 in sums(16), "The digit sum is the same for all such numbers": lambda ns: len(sums(16)) == 1, "There are 12 such numbers": lambda ns: len(ns) == 12,
                           "Every such number is even": every(lambda d: d[-1] % 2 == 0)}),
    "p3b": digit_facts(50, {"The digit sum is 12": every(lambda d: sum(d) == 12), "There are exactly 3 such numbers": lambda ns: len(ns) == 3, "One of the digits is 1": every(lambda d: 1 in d),
                            "The largest such number is 552": lambda ns: max(ns) == 552}),
    "p4": max(sums(48)), "p4b": min(sums(72)),
}


def exam_keys():
    """the four questions of the papers, statement by statement"""
    q57 = "%.2f" % float(bayes(".3", ".8", ".1")["ppv"])
    M = two(20, 6, 10, 2)
    q47 = [acc(M) == F(11, 15), col(M, 0) > col(M, 1), row(M, 0) > row(M, 1), acc(M) == F(14, 15)]
    q30 = solve([[8, 6, -1], [1, 5, 7], [-4, -3, -12]])[0]
    q2 = [s in sums(70) for s in (12, 14, 16, 18)]
    L = lambda v: "".join(l for l, x in zip("ABCD", v) if x)      # noqa: E731
    return [q57, L(q47), str(q30), L(q2)]


RULES = dict(zip(FILES, (PT, RC, WR, DP)))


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
