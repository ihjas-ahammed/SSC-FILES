"""Part A, Day 3: cross-validation, rows of a join, the slope of the sigmoid, Gram matrices."""
from engine import q
from lib import *


def rng(v, d):
    """(key, low, high) of a decimal rounded to d places."""
    e = 10 ** -d
    return (("%.*f" % (d, v)).rstrip("0").rstrip("."), "%.*f" % (d + 1, round(v, d) - e / 2), "%.*f" % (d + 1, round(v, d) + e / 2))


# ================================================================ 3.1 LOOCV and k-fold
@q("NAT", "New · like P1", (800, 25, 4, 32), (1500, 40, 3, 50))
def loocv_runs(n, pct, c, dim):
    m = n * (100 - pct) // 100
    ks = [1, 3, 5, 7, 9][:c]
    return ("A data set has %d samples, and each input has %d numbers. %d percent of the samples are kept for testing. A setting of the model is chosen from $\\{%s\\}$ by LOOCV on the remaining samples. The total number of training runs is ______ ." % (
        n, dim, pct, ",".join(map(str, ks))), m * c,
        "Which samples take part in the LOOCV? And how often is each of the %d candidates trained?" % c,
        "**Training samples.** $%d\\cdot%s=%d$. **One candidate** is trained once for each sample that is left out: %d runs. **All %d candidates.** $%d\\cdot%d=\\mathbf{%d}$. The %d numbers in an input play no part." % (
            n, 1 - pct / 100, m, m, c, c, m, m * c, dim))


def nn_wrong(pts):
    bad = []
    for i, (x, c) in enumerate(pts):
        d = sorted((abs(x - y), e) for j, (y, e) in enumerate(pts) if j != i)
        assert d[0][0] != d[1][0] or d[0][1] == d[1][1]
        if d[0][1] != c:
            bad.append(x)
    return bad


@q("NAT", "New · like P2", (((1, "P"), (3, "P"), (4, "Q"), (8, "Q"), (9, "P"), (14, "P")),), (((2, "Q"), (3, "Q"), (7, "P"), (12, "Q"), (13, "P"), (17, "P")),))
def loocv_nearest(pts):
    bad = nn_wrong(pts)
    say = []
    for i, (x, c) in enumerate(pts):
        d, y, e = min((abs(x - y), y, e) for j, (y, e) in enumerate(pts) if j != i)
        say.append("%d→%d %s" % (x, y, "right" if e == c else "**wrong**"))
    return ("""Six training samples lie on a line. The nearest-neighbour classifier (one neighbour, distance $\\lvert x-x'\\rvert$) is judged by LOOCV. The number of samples that it classifies wrongly is ______ .

%s""" % bare(["$x$"] + [str(x) for x, _ in pts], [["Class"] + [c for _, c in pts]]), len(bad),
        "Take one sample out. Which of the **other** five is nearest, and does it have the same class?",
        "**One round for each sample:** the sample and its nearest other sample. %s. **Count.** **%d** wrong. A sample is never its own neighbour, because it is left out in its round." % (", ".join(say), len(bad)))


@q("MSQ", "New · like P3", (120, 5, 30), (240, 8, 64))
def fold_sizes(n, k, dim):
    return ("%d-fold cross-validation and LOOCV are both run on the same %d training samples with **one** candidate model. Each input has %d numbers. Which of the following statements is/are correct?" % (k, n, dim), [
        ("In %d-fold cross-validation each split trains on %d samples" % (k, n - n // k), True),
        ("In LOOCV each split judges the model on %d samples" % (n // k), False),
        ("In both methods every sample is used exactly once for judging", True),
        ("LOOCV trains the model %d times" % dim, False)],
        "How large is one part when %d samples are cut into %d parts? And into how many parts does LOOCV cut them?" % (n, k),
        "**%d-fold.** One part has $%d/%d=%d$ samples, and the other %d train: <0> is true. **LOOCV** is the cut into %d parts of one sample: it judges on 1 sample and trains %d times. <1> and <3> are false. "
        "**Every part takes its turn once,** so each sample is judged exactly once in both methods: <2> is true." % (k, n, k, n // k, n - n // k, n, n))


@q("MCQ", "New · like P4", (6, 4), (4, 6))
def majority_loocv(p, qn):
    n = p + qn
    # leaving out a P: p-1 vs q
    right = (p if p - 1 > qn else 0) + (qn if qn - 1 > p else 0)
    big, small = ("P", "Q") if p > qn else ("Q", "P")
    m = max(p, qn)
    return ("A training set has %d samples, %d of class P and %d of class Q. The majority classifier always answers with the class that is most frequent in its training part. What is its accuracy (the part of right answers) in LOOCV?" % (n, p, qn), [
        (str(F(right, n) and right / n), True), ("0.5", False), ("1", False), (str(1 - right / n), False)],
        "Leave out one P sample: which class has the majority now? Then leave out one Q sample.",
        "**Leave out a %s.** %d %s against %d %s remain: the answer is %s, right. **Leave out a %s.** %d %s against %d %s remain: the answer is %s, wrong. **Accuracy.** $\\tfrac{%d}{%d}=%s$." % (
            big, m - 1, big, n - m, small, big, small, m, big, n - m - 1, small, big, right, n, right / n))


@q("NAT", "New · like P4", (4, 3), (5, 4))
def tie_loocv(k, wrong):
    # k samples of each of two classes: majority always wrong
    n = 2 * k
    return ("A training set has %d samples of class P and %d of class Q. The majority classifier always answers with the class that is most frequent in its training part. In LOOCV the number of **wrong** answers is ______ ." % (k, k), n,
        "Take out one sample of class P. Which class is now more frequent?",
        "**Leave out a P.** %d P and %d Q remain: the answer is Q, wrong. **Leave out a Q.** The same the other way round: wrong. **Count.** All **%d** answers are wrong. The left-out sample itself turns the majority against it." % (k - 1, k, n))


@q("MSQ", "New · like P4", (30, 2), (50, 3))
def loocv_facts(n, c):
    return ("LOOCV is used on %d training samples to choose between %d candidate models. Which of the following statements is/are correct?" % (n, c), [
        ("Each candidate is trained on %d samples in every split" % (n - 1), True),
        ("The cross-validation error of a candidate is the mean of %d single results" % n, True),
        ("After the choice, the best candidate is usually trained once more on all %d samples" % n, True),
        ("The test samples decide which candidate is chosen", False)],
        "Three different sets of samples: training part, validation part, test part. Which of them decides?",
        "**Splits.** One sample is out, %d train: <0> is true. **Error.** There are %d splits, and the error is their mean: <1> is true. **Afterwards** the chosen model may use all training samples: <2> is true. "
        "**Test samples** are kept back for the final judgement. If they decided the choice, they would no longer be an honest test: <3> is false." % (n - 1, n))


# ================================================================ 3.2 rows of a join
def rows_no(tabs, sql):
    return len(rows_of(tabs, sql))


@q("NAT", "New · like P1", ((("1", "Meera", 17), ("2", "Naveen", 22), ("3", "Omar", 19), ("4", "Priya", 24)),
                            (("Chess", 2, 5), ("Chess", 1, 2), ("Chess", 3, 4), ("Yoga", 4, 1), ("Chess", 4, 6)), 19),
   ((("1", "Ajay", 20), ("2", "Bina", 25), ("3", "Chitra", 18), ("4", "Dinu", 21)),
    (("Chess", 1, 3), ("Yoga", 2, 5), ("Chess", 3, 6), ("Chess", 4, 2), ("Yoga", 1, 1)), 20))
def key_join_rows(P, S, age):
    tabs = [("Member", "MID Name Age", [(int(a), b, c) for a, b, c in P]), ("Club", "Game MID Hours", S)]
    sql = "SELECT * FROM Member, Club WHERE Member.MID = Club.MID AND Game = 'Chess' AND Age >= %d" % age
    n = rows_no(tabs, sql)
    A = {int(a): (b, c) for a, b, c in P}
    ch = [m for g, m, _ in S if g == "Chess"]
    return ("""MID is the primary key of Member, and the MID in Club references it. The number of rows returned by `%s` is ______ .

%s

%s""" % (sql, table(*tabs[0], plain=True), table(*tabs[1], plain=True)), n,
        "Each row of Club meets exactly one row of Member. So go through the rows of Club.",
        "**One partner each.** MID is a key, so every row of Club gives exactly one joined row. **Keep Chess.** The members %s. **Keep the age.** %s. **Count.** **%d** rows. `>=` keeps the age %d itself.\n\n%s" % (
            ", ".join(map(str, ch)), ", ".join("%s (%d) %s" % (A[m][0], A[m][1], "stays" if A[m][1] >= age else "goes") for m in ch), n, age, sqlbox(tabs, sql)))


@q("NAT", "New · like P2", (((1, "u"), (2, "u"), (3, "v"), (4, "v"), (5, "w")), (("u", 1), ("u", 2), ("u", 3), ("v", 4))),
   (((1, "p"), (2, "q"), (3, "q"), (4, "r"), (5, "q")), (("q", 1), ("q", 2), ("r", 3), ("s", 4))))
def many_to_many(R, S):
    tabs = [("R", "A B", R), ("S", "B C", S)]
    sql = "SELECT * FROM R, S WHERE R.B = S.B"
    n = rows_no(tabs, sql)
    vals = sorted({b for _, b in R} | {b for b, _ in S})
    cnt = {v: (sum(b == v for _, b in R), sum(b == v for b, _ in S)) for v in vals}
    return ("""In the tables R and S the attribute B is **not** a key. The number of rows returned by `%s` is ______ .

%s

%s""" % (sql, table(*tabs[0], plain=True), table(*tabs[1], plain=True)), n,
        "For one value of B: how many rows has R, and how many has S? Every one of them meets every other.",
        "**Value by value,** rows in R times rows in S. %s. **Add.** $%s=\\mathbf{%d}$.\n\n%s" % (
            ", ".join("%s: $%d\\cdot%d=%d$" % (v, a, b, a * b) for v, (a, b) in cnt.items()), "+".join(str(a * b) for a, b in cnt.values()), n, sqlbox(tabs, sql)))


@q("MSQ", "New · like P3", (6, 50, 4), (8, 30, 5))
def join_bounds(d, e, c):
    return ("DID is the primary key of Dept, which has %d rows. Emp has %d rows, and its attribute DID references Dept but **may be NULL**. Which of the following statements is/are correct?" % (d, e), [
        ("`SELECT * FROM Dept, Emp` returns %d rows" % (d * e), True),
        ("`SELECT * FROM Dept, Emp WHERE Dept.DID = Emp.DID` returns at most %d rows" % e, True),
        ("`SELECT * FROM Dept, Emp WHERE Dept.DID = Emp.DID` always returns exactly %d rows" % e, False),
        ("`SELECT * FROM Dept, Emp WHERE Dept.DID = Emp.DID` returns at least %d rows" % d, False)],
        "How many partners can one row of Emp have? And one with NULL in DID?",
        "**No condition.** Every pair: $%d\\cdot%d=%d$ rows, <0> is true. **With the condition** a row of Emp has one partner, because DID is a key, or none when its DID is NULL. So at most %d rows: <1> is true and <2> is false. "
        "**A department without employees** has no joined row, so nothing guarantees %d rows: <3> is false." % (d, e, d * e, e, d))


@q("MCQ", "New · like P4", (((1, 50), (2, 80)), (("Goa", 1, 5), ("Goa", 2, 40), ("Kochi", 1, 30)), "Goa", 25),
   (((1, 20), (2, 60)), (("Pune", 2, 9), ("Delhi", 2, 40), ("Pune", 1, 50)), "Pune", 30))
def and_before_or(I, S, city, qty):
    tabs = [("Item", "ID Price", I), ("Stock", "City ID Qty", S)]
    sql = "SELECT * FROM Item, Stock WHERE Item.ID = Stock.ID AND City = '%s' OR Qty > %d" % (city, qty)
    alt = "SELECT * FROM Item, Stock WHERE Item.ID = Stock.ID AND (City = '%s' OR Qty > %d)" % (city, qty)
    n, m = rows_no(tabs, sql), rows_no(tabs, alt)
    k = rows_no(tabs, "SELECT * FROM Item, Stock WHERE Item.ID = Stock.ID AND City = '%s'" % city)
    big = rows_no(tabs, "SELECT * FROM Item, Stock WHERE Qty > %d" % qty)
    vals = [n, m, len(I) * len(S), k]
    return ("""How many rows does `%s` return?

%s

%s""" % (sql, table(*tabs[0], plain=True), table(*tabs[1], plain=True)), [(str(v), i == 0) for i, v in enumerate(vals)],
        "AND binds before OR. Put the brackets in first.",
        "**Brackets.** `(Item.ID = Stock.ID AND City = '%s') OR Qty > %d`. **First part:** %d rows. **Second part** holds for **every** pair with a large Qty, also when the IDs differ: %d rows. **Together,** each row once: %d. <1> puts the brackets round the OR.\n\n%s" % (
            city, qty, k, big, n, sqlbox(tabs, sql)))


@q("NAT", "New · like P4", (((1, "A"), (2, "B"), (3, "A")), ((1, 10), (2, 12), (3, 30), (1, 40)), "A", 15),
   (((1, "N"), (2, "S"), (3, "S")), ((1, 5), (2, 25), (3, 10), (2, 50)), "S", 20))
def brackets_or(R, S, z, q0):
    tabs = [("Shop", "SID Zone", R), ("Sale", "SID Amount", S)]
    sql = "SELECT * FROM Shop, Sale WHERE Shop.SID = Sale.SID AND (Zone = '%s' OR Amount > %d)" % (z, q0)
    n = rows_no(tabs, sql)
    Z = dict(R)
    return ("""The number of rows returned by `%s` is ______ .

%s

%s""" % (sql, table(*tabs[0], plain=True), table(*tabs[1], plain=True)), n,
        "The brackets are read first. Then every row of Sale has exactly one shop.",
        "**Join.** Each row of Sale meets its one shop. **Test the bracket.** %s. **Count.** **%d** rows. Without the brackets, pairs with different SID could come in too.\n\n%s" % (
            ", ".join("(%d, %d): zone %s, %s" % (s, a, Z[s], "stays" if Z[s] == z or a > q0 else "goes") for s, a in S), n, sqlbox(tabs, sql)))


@q("MCQ", "New · like P4", (3, 4, 5), (2, 6, 4))
def star_columns(a, b, r):
    return ("R has the attributes K and %d more, and S has the attributes K and %d more. How many columns does `SELECT * FROM R, S WHERE R.K = S.K` return?" % (a - 1, b - 1), [
        (str(a + b), True), (str(a + b - 1), False), (str(a * b), False), (str(max(a, b)), False)],
        "The condition compares the two K columns. Does it take one of them away?",
        "**Columns of a product.** All columns of R and all columns of S: $%d+%d=%d$. **The condition only removes rows.** Both K columns stay, with equal values. <1> would be the natural join, which prints the shared column once." % (a, b, a + b))


# ================================================================ 3.3 the sigmoid
DEF = "f(x)=\\dfrac{1}{1+e^{-x}}"


@q("NAT", "New · like P1", (F(1, 5),), (F(9, 10),))
def second_slope(p):
    v = p * (1 - p) * (1 - 2 * p)
    return ("Let $%s$. The value of the second derivative $f''(x)$ at the point where $f(x)=%s$ is ______ (rounded off to three decimal places)." % (DEF, float(p)), rng(float(v), 3),
        "Differentiate $f'=f-f^2$ once more. Use the chain rule on $f^2$.",
        "**First derivative.** $f'=f(1-f)=f-f^2$. **Once more.** $f''=f'-2ff'=f(1-f)(1-2f)$. **Put in** $f=%s$: $%s\\cdot%s\\cdot(%s)=\\mathbf{%.3f}$. %s" % (
            float(p), float(p), float(1 - p), float(1 - 2 * p), float(v), "Below $f=\\tfrac12$ the slope still grows, so $f''>0$." if v > 0 else "Above $f=\\tfrac12$ the slope falls, so $f''<0$."))


@q("MCQ", "New · like P1", (F(3, 4),), (F(1, 4),))
def second_slope_sign(p):
    v = p * (1 - p) * (1 - 2 * p)
    s = p * (1 - p)
    return ("Let $%s$. What are $f'(x)$ and $f''(x)$ at the point where $f(x)=%s$?" % (DEF, fr(p, 1)), [
        ("$f'=%s$ and $f''=%s$" % (fr(s), fr(v)), True), ("$f'=%s$ and $f''=%s$" % (fr(s), fr(-v)), False),
        ("$f'=%s$ and $f''=%s$" % (fr(s), fr(s * s)), False), ("$f'=%s$ and $f''=%s$" % (fr(1 - p), fr(v)), False)],
        "$f'=f(1-f)$ and $f''=f(1-f)(1-2f)$. Watch the sign of $1-2f$.",
        "**Slope.** $f'=%s\\cdot%s=%s$. **The third factor.** $1-2f=%s$. **Second derivative.** $%s\\cdot(%s)=%s$. <2> squares the slope, and <1> has the wrong sign." % (
            fr(p), fr(1 - p), fr(s), fr(1 - 2 * p), fr(s), fr(1 - 2 * p), fr(v)))


@q("NAT", "New · like P1", ("zero",), ("max",))
def turning_height(what):
    return ("Let $%s$. The value of $%s$ at the point where $f''(x)=0$ is ______ (answer as a decimal)." % (DEF, "f(x)" if what == "zero" else "f'(x)"), F(1, 2) if what == "zero" else F(1, 4),
        "$f''=f(1-f)(1-2f)$, and $f$ is never 0 or 1. Which factor can be 0?",
        "**Factors.** $f''=f(1-f)(1-2f)$. **Only one can vanish.** $0<f<1$, so $1-2f=0$ and $f=\\tfrac12$, at $x=0$. " + ("**Answer.** $\\mathbf{0.5}$. There the slope $f'$ is largest." if what == "zero" else
        "**Slope there.** $f'=\\tfrac12\\cdot\\tfrac12=\\mathbf{0.25}$: the largest slope of the curve."))


@q("NAT", "New · like P2", (3, 4, F(1, 2)), (2, 3, F(1, 5)))
def scaled_sigmoid(a, b, p):
    v = a * b * p * (1 - p)
    return ("Let $g(x)=%df(%dx)$, where $%s$. The value of $g'(x)$ at the point where $g(x)=%s$ is ______ (rounded off to two decimal places)." % (a, b, DEF, fr(a * p) if (a * p).denominator == 1 else float(a * p)), rng(float(v), 2),
        "First find $f(%dx)$ from the given $g(x)$. Then the chain rule gives **two** factors in front." % b,
        "**Find $f$.** $%df=%s$, so $f=%s$. **Chain rule.** $g'(x)=%d\\cdot f'(%dx)\\cdot%d$. **Put in.** $f'=%s\\cdot%s=%s$, so $g'=%d\\cdot%s=\\mathbf{%s}$. One factor stands outside, the other comes from the inner function." % (
            a, float(a * p), float(p), a, b, b, float(p), float(1 - p), float(p * (1 - p)), a * b, float(p * (1 - p)), ("%.2f" % float(v)).rstrip("0").rstrip(".")))


@q("MCQ", "New · like P2", (3,), (5,))
def tanh_like(k):
    return ("Let $g(x)=2f(%dx)-1$, where $%s$. Which formula gives $g'(x)$ in terms of $g(x)$?" % (k, DEF), [
        ("$g'=\\dfrac{%d}{2}\\,(1-g^2)$" % k, True), ("$g'=%d\\,(1-g^2)$" % (2 * k), False), ("$g'=%d\\,g(1-g)$" % k, False), ("$g'=\\dfrac{%d}{4}\\,(1-g^2)$" % k, False)],
        "Write $f=\\tfrac{1+g}{2}$ and $1-f=\\tfrac{1-g}{2}$.",
        "**Back to $f$.** $f=\\tfrac{1+g}2$ and $1-f=\\tfrac{1-g}2$. **Chain rule.** $g'=2\\cdot%d\\cdot f(1-f)$. **Put in.** $2\\cdot%d\\cdot\\tfrac{(1+g)(1-g)}{4}=\\tfrac{%d}{2}(1-g^2)$. **Two different 2s:** one stands in front of $f$, and the 4 comes from the two halves. <3> forgets the first." % (k, k, k))


@q("NAT", "New · like P2", (6, 1), (10, 2))
def largest_slope(a, b):
    v = F(a * b, 4)
    return ("Let $g(x)=%df(%sx)$, where $%s$. The largest value of $g'(x)$ over all $x\\in\\mathbb{R}$ is ______ ." % (a, "" if b == 1 else b, DEF), v,
        "Where is $f(1-f)$ largest, and how large is it there?",
        "**Slope of $f$.** $f(1-f)$ is largest at $f=\\tfrac12$: the value is $\\tfrac14$. **Factors in front.** $%s$. **Largest slope.** $%d\\cdot\\tfrac14=\\mathbf{%s}$, at $x=0$." % ("%d\\cdot%d=%d" % (a, b, a * b) if b > 1 else str(a), a * b, number(v)))


def number(v):
    return str(int(v)) if v == int(v) else str(float(v))


@q("MSQ", "New · like P3", (2,), (3,))
def mirror_facts(c):
    xs = [-3, -1, -.5, .5, 1, 2]
    d = lambda x: sig(x) * (1 - sig(x))
    s = lambda x: d(x) * (1 - 2 * sig(x))
    al = lambda t: all(abs(t(x)) < 1e-12 for x in xs)
    return ("Let $%s$. Which of the following statements is/are correct for all $x\\in\\mathbb{R}$?" % DEF, [
        ("$f(%dx)+f(-%dx)=1$" % (c, c), al(lambda x: sig(c * x) + sig(-c * x) - 1)),
        ("$f'(-x)=-f'(x)$", al(lambda x: d(-x) + d(x))),
        ("$f''(-x)=-f''(x)$", al(lambda x: s(-x) + s(x))),
        ("$f(-x)=-f(x)$", al(lambda x: sig(-x) + sig(x)))],
        "Start from $f(-x)=1-f(x)$ and differentiate both sides. Do it twice.",
        "**The mirror rule.** $f(-x)=1-f(x)$ for every input, also for $%dx$: <0> is true. <3> would make $f(0)=0$, but $f(0)=\\tfrac12$. **Differentiate.** $-f'(-x)=-f'(x)$, so $f'(-x)=f'(x)$: the slope is the same on both sides and <1> is false. "
        "**Once more.** $-f''(-x)=f''(x)$: <2> is true." % c)


@q("NAT", "New · like P3", (F(7, 10), 3), (F(1, 5), 5))
def mirror_value(p, k):
    return ("Let $%s$. For some real $a$ it is known that $f(a)=%s$. The value of $%df(-a)$ is ______ (answer to one decimal place)." % (DEF, float(p), k), k * (1 - p),
        "You do not need $a$. How are $f(-a)$ and $f(a)$ connected?",
        "**Mirror rule.** $f(-a)=\\tfrac1{1+e^{a}}=1-f(a)$. **Put in.** $1-%s=%s$. **Times %d.** $\\mathbf{%s}$." % (float(p), float(1 - p), k, float(k * (1 - p))))


@q("MCQ", "New · like P3", (F(1, 5),), (F(3, 10),))
def equal_slope(p):
    return ("Let $%s$, and let $f(a)=%s$. At which other point does $f$ have the **same slope** as at $a$?" % (DEF, float(p)), [
        ("At $-a$, where $f=%s$" % float(1 - p), True), ("At $-a$, where $f=%s$" % float(p), False), ("At $1-a$, where $f=%s$" % float(1 - p), False), ("At no other point, since $f$ is increasing", False)],
        "$f'=f(1-f)$. Which other value of $f$ gives the same product?",
        "**Slope at $a$.** $%s\\cdot%s=%s$. **Same product.** $f(1-f)$ stays the same when $f$ and $1-f$ change places: $f=%s$. **Where?** $f(-a)=1-f(a)=%s$, at $-a$. $f$ is increasing, but its slope first grows and then falls." % (
            float(p), float(1 - p), float(p * (1 - p)), float(1 - p), float(1 - p)))


@q("MCQ", "New · like P4", (F(3, 5),), (F(9, 10),))
def log_losses(p):
    return ("Let $%s$ and $L(x)=\\ln\\left(1+e^{x}\\right)$. What is $L'(x)$ at the point where $f(x)=%s$?" % (DEF, float(p)), [
        ("$%s$" % float(p), True), ("$%s$" % float(-(1 - p)), False), ("$%s$" % float(p * (1 - p)), False), ("$%s$" % float(1 - p), False)],
        "Differentiate the logarithm and divide the fraction by $e^x$.",
        "**Differentiate.** $L'(x)=\\tfrac{e^x}{1+e^x}$. **Divide by $e^x$.** $\\tfrac{1}{e^{-x}+1}=f(x)$. **Value.** $%s$. <1> belongs to $\\ln(1+e^{-x})$, whose derivative is $f(x)-1$, and <2> is $f'(x)$." % float(p))


# ================================================================ 3.4 Gram matrices
def gram(vs):
    return [[dot(a, b) for b in vs] for a in vs]


def xs(vs):
    return ", ".join("$x_%d=%s$" % (i + 1, vec(v)) for i, v in enumerate(vs))


@q("NAT", "New · like P1", (((2, 1, 0), (1, 1, 1)),), (((1, 2, 1), (1, 0, 1)),))
def gram_det2(vs):
    A = gram(vs)
    return ("Let %s, and let $A$ be the $2\\times2$ matrix with $A_{ij}=x_i^Tx_j$. The determinant of $A$ is ______ ." % xs(vs), det(A),
        "You need three dot products: $x_1^Tx_1$, $x_1^Tx_2$ and $x_2^Tx_2$.",
        "**Dot products.** $x_1^Tx_1=%s$, $x_1^Tx_2=%s$, $x_2^Tx_2=%s$. **Matrix.** $A=%s$. **Determinant.** $%s\\cdot%s-%s^2=\\mathbf{%s}$. It is positive, because the two vectors point in different directions." % (
            fr(A[0][0]), fr(A[0][1]), fr(A[1][1]), mat(A), fr(A[0][0]), fr(A[1][1]), fr(A[0][1]), fr(det(A))))


@q("NAT", "New · like P1", (((1, 2), (3, 1)),), (((2, 1), (1, 4)),))
def gram_det_square(vs):
    A = gram(vs)
    d = det(vs)
    assert det(A) == d * d
    return ("Let %s, and let $A$ be the $2\\times2$ matrix with $A_{ij}=x_i^Tx_j$. The determinant of $A$ is ______ ." % xs(vs), det(A),
        "Here $X=[x_1\\;x_2]$ is square and $A=X^TX$. What is $\\det(X^TX)$?",
        "**Square $X$.** $X=%s$ has the determinant $%s$. **Product rule.** $\\det A=\\det(X^T)\\det(X)=(\\det X)^2=\\mathbf{%s}$. **Check.** $A=%s$ and $%s\\cdot%s-%s^2=%s$. This short way needs a square $X$." % (
            mat(T(vs)), fr(d), fr(d * d), mat(A), fr(A[0][0]), fr(A[1][1]), fr(A[0][1]), fr(d * d)))


@q("MCQ", "New · like P1", (3, 5, 6), (4, 3, 5))
def gram_from_lengths(a, c, b0):
    # |x1|=a, |x2|=c, x1.x2=b0
    d = a * a * c * c - b0 * b0
    return ("Two vectors of $\\mathbb{R}^7$ have the lengths $\\lVert x_1\\rVert=%d$ and $\\lVert x_2\\rVert=%d$, and $x_1^Tx_2=%d$. What is the determinant of the $2\\times2$ matrix $A$ with $A_{ij}=x_i^Tx_j$?" % (a, c, b0), [
        (str(d), True), (str(a * c - b0 * b0), False), (str(a * a * c * c), False), (str(d + 2 * b0 * b0), False)],
        "The diagonal entries are $x_i^Tx_i$: the **squares** of the lengths.",
        "**Diagonal.** $%d^2=%d$ and $%d^2=%d$. **Off the diagonal** twice $%d$. **Determinant.** $%d\\cdot%d-%d^2=%d$. <1> forgets to square the lengths, and <3> adds the last product. The size 7 of the vectors plays no part." % (a, a * a, c, c * c, b0, a * a, c * c, b0, d))


@q("NAT", "New · like P2", (((1, 1, 0), (0, 1, 1)), (2, 3)), (((1, 0, 2), (0, 1, 1)), (3, 1)))
def gram_parameter(two, comb2):
    a, b = comb2
    x3 = [a * p + b * r for p, r in zip(*two)]
    v = x3[2]
    return ("Let $x_1=%s$, $x_2=%s$, $x_3=(%s,%s,a)^T$, and let $A$ be the $3\\times3$ matrix with $A_{ij}=x_i^Tx_j$. $A$ is **not** invertible for $a=$ ______ ." % (vec(two[0]), vec(two[1]), x3[0], x3[1]), v,
        "$A$ fails to be invertible exactly when the vectors are linearly dependent. Write $x_3=c_1x_1+c_2x_2$.",
        "**Dependent vectors.** $A=X^TX$ is not invertible exactly when $x_1,x_2,x_3$ are linearly dependent. **Find $x_3=c_1x_1+c_2x_2$.** The first two entries give $c_1=%d$ and $c_2=%d$. **Third entry.** $a=%d\\cdot%d+%d\\cdot%d=\\mathbf{%d}$. For every other $a$ the three vectors are independent." % (
            a, b, a, two[0][2], b, two[1][2], v))


@q("NAT", "New · like P2", (((1, 2, 3), (2, 4, 6), (1, 0, 1), (2, 2, 4)),), (((1, 1, 0), (0, 1, 1), (1, 2, 1), (1, 0, 0)),))
def gram_rank(vs):
    A = gram(vs)
    r = rank(A)
    assert r == rank(vs)
    why = "$x_2=2x_1$ and $x_4=x_1+x_3$" if r == 2 else "$x_3=x_1+x_2$, and $x_4$ is not a combination of $x_1$ and $x_2$"
    return ("Let %s, and let $A$ be the $4\\times4$ matrix with $A_{ij}=x_i^Tx_j$. The rank of $A$ is ______ ." % xs(vs), r,
        "The rank of $X^TX$ is the rank of $X$. So look at the vectors, not at the 16 dot products.",
        "**Rank of $A$.** $A=X^TX$ has the same rank as $X$. **Look for dependent vectors.** %s. **Independent ones.** %d of the four. The rank is **%d**, so $A$ is a $4\\times4$ matrix that is not invertible." % (why, r, r))


@q("MCQ", "New · like P2", (3, 5), (4, 7))
def too_many_vectors(d, n):
    return ("Let $x_1,\\dots,x_{%d}$ be vectors in $\\mathbb{R}^{%d}$, and let $A$ be the $%d\\times%d$ matrix with $A_{ij}=x_i^Tx_j$. Which ONE of the following is always correct?" % (n, d, n, n), [
        ("$A$ is not invertible", True), ("$A$ is invertible when no two of the vectors are parallel", False), ("$\\mathrm{rank}(A)=%d$" % d, False), ("$\\det A>0$ when all the vectors are different", False)],
        "How many independent vectors can there be in $\\mathbb{R}^{%d}$?" % d,
        "**Too many vectors.** In $\\mathbb{R}^{%d}$ at most %d vectors are independent, so %d vectors are dependent. **Then** $Xz=0$ for some $z\\ne0$, and $Az=X^TXz=0$: $A$ is not invertible, its determinant is 0. **The rank** is at most %d, and it is smaller when the vectors lie in a plane or on a line: <2> is not always true." % (d, d, n, d))


@q("MSQ", "New · like P3", (4,), (6,))
def gram_facts(n):
    return ("Let $x_1,\\dots,x_{%d}\\in\\mathbb{R}^{%d}$ be linearly **independent**, and let $A_{ij}=x_i^Tx_j$. Which of the following statements is/are always correct?" % (n, n), [
        ("All eigenvalues of $A$ are positive", True), ("$A$ is symmetric and invertible", True), ("All entries of $A$ are positive", False), ("$z^TAz=0$ for some $z\\ne0$", False)],
        "Write $z^TAz=\\lVert Xz\\rVert^2$. When is this 0?",
        "**Length.** $z^TAz=z^TX^TXz=\\lVert Xz\\rVert^2$. **Independent columns:** $Xz=0$ only for $z=0$. So $z^TAz>0$ for every $z\\ne0$: <3> is false. **Eigenvalues.** With $Az=\\lambda z$ we get $\\lambda\\lVert z\\rVert^2=\\lVert Xz\\rVert^2>0$: <0> is true, and so is <1>. "
        "**Entries.** $x_1^Tx_2$ is negative when the angle is larger than a right angle: <2> is false.")


@q("NAT", "New · like P3", ((1, -2, 1), ((1, 0, 1), (2, 1, 0), (1, 1, 2))), ((2, 1, -1), ((1, 1, 0), (0, 2, 1), (1, 0, 1))))
def length_of_xz(z, vs):
    A = gram(vs)
    xz = [sum(c * v[i] for c, v in zip(z, vs)) for i in range(3)]
    assert quad(A, z) == dot(xz, xz)
    return ("Let %s, let $A$ be the $3\\times3$ matrix with $A_{ij}=x_i^Tx_j$, and let $z=%s$. The value of $z^TAz$ is ______ ." % (xs(vs), vec(z)), dot(xz, xz),
        "Do not compute $A$. $z^TAz=\\lVert Xz\\rVert^2$, and $Xz=z_1x_1+z_2x_2+z_3x_3$.",
        "**One vector.** $Xz=%s=%s$. **Its squared length.** $%s=\\mathbf{%s}$. So $z^TAz$ is a squared length: it can never be negative." % (
            "".join("%s%sx_%d" % ("-" if c < 0 else "+" if i else "", "" if abs(c) == 1 else abs(c), i + 1) for i, c in enumerate(z)), vec(xz), "+".join(fr(v * v) for v in xz), fr(dot(xz, xz))))


@q("MCQ", "New · like P3", (2, F(9, 1)), (3, F(16, 1)))
def singular_value(k, lam):
    s = int(sqrt(lam))
    return ("The largest eigenvalue of $X^TX$ is $%s$. What does this say about the length of $Xz$ for unit vectors $z$?" % fr(lam), [
        ("It is at most $%d$, and $%d$ is reached" % (s, s), True), ("It is at most $%s$, and $%s$ is reached" % (fr(lam), fr(lam)), False),
        ("It is at least $%d$ for every $z$" % s, False), ("Nothing, since $X$ need not be square", False)],
        "$\\lVert Xz\\rVert^2=z^TX^TXz$. How large can this be on unit vectors?",
        "**Square of the length.** $\\lVert Xz\\rVert^2=z^T(X^TX)z\\le%s$ for a unit vector $z$. **Take the root.** $\\lVert Xz\\rVert\\le%d$, and the eigenvector reaches it. **Name.** This largest stretch $%d=\\sqrt{%s}$ is the largest **singular value** of $X$. $X^TX$ is square for every $X$." % (fr(lam), s, s, fr(lam)))


@q("MCQ", "New · like P4", (4, 2), (6, 3))
def which_product(m, n):
    return ("Let $X$ be a $%d\\times%d$ real matrix of rank %d. Which ONE of the following statements is correct?" % (m, n, n), [
        ("$\\mathrm{rank}(XX^T)=%d$, so the $%d\\times%d$ matrix $XX^T$ is not invertible" % (n, m, m), True),
        ("$XX^T$ is invertible, since $X$ has full column rank", False),
        ("$\\det(X^TX)=(\\det X)^2$", False), ("$X^TX$ and $XX^T$ have the same size", False)],
        "Write the sizes first: $X^TX$ is $%d\\times%d$ and $XX^T$ is $%d\\times%d$." % (n, n, m, m),
        "**Sizes.** $X^TX$ is $%d\\times%d$, $XX^T$ is $%d\\times%d$. **Rank.** Both have the rank of $X$, which is %d. **Small one:** rank %d of %d, invertible. **Large one:** rank %d of %d, not invertible. "
        "$\\det X$ does not exist, because $X$ is not square, so <2> has no meaning." % (n, n, m, m, n, n, n, n, m))


@q("NAT", "New · like P4", (((1, 0), (2, 1), (0, 1)),), (((1, 1), (1, 2), (0, 1)),))
def det_of_big(rows):
    X = [list(r) for r in rows]
    a, b = mm(T(X), X), mm(X, T(X))
    assert det(b) == 0
    return ("Let $X=%s$. The value of $\\det(X^TX)+\\det(XX^T)$ is ______ ." % mat(X), det(a) + det(b),
        "One of the two determinants needs no calculation. What is the rank of $XX^T$?",
        "**The large one.** $XX^T$ is $3\\times3$, but its rank is at most 2, so its determinant is 0. **The small one.** $X^TX=%s$ has the determinant $%s\\cdot%s-%s^2=%s$. **Add.** $%s+0=\\mathbf{%s}$." % (
            mat(a), fr(a[0][0]), fr(a[1][1]), fr(a[0][1]), fr(det(a)), fr(det(a)), fr(det(a))))


@q("MSQ", "New · like P4", (6, 3, 2), (5, 4, 3))
def rank_deficient(m, n, r):
    return ("Let $X$ be a $%d\\times%d$ real matrix of rank %d. Which of the following statements is/are correct?" % (m, n, r), [
        ("$\\mathrm{rank}(X^TX)=%d$" % r, True), ("$X^TX$ is invertible", False), ("$0$ is an eigenvalue of $X^TX$", True), ("$X^TX$ has a negative eigenvalue", False)],
        "$X$ has %d columns but the rank %d. Is there a $z\\ne0$ with $Xz=0$?" % (n, r),
        "**Same rank.** $X^TX$ has the rank of $X$: <0> is true. **Its size** is $%d\\times%d$ and the rank is only %d, so it is not invertible: <1> is false, and 0 is an eigenvalue: <2> is true. **Never negative.** $z^TX^TXz=\\lVert Xz\\rVert^2\\ge0$: <3> is false." % (n, n, r))
