"""The small checks after each explanation of Part A: two for every reading, each with a twin. Options are true or false by code."""
from engine import q
from lib import *


def n_opts(right, wrong):
    """Four number options from the right one and a list of slips; the slips must differ."""
    return [("$%s$" % right, True)] + [("$%s$" % w, False) for w in wrong]


# ---------------------------------------------------------------- Day 1
@q("MCQ", "check", ("P", "Q", ((1, "x"), (1, "y"), (2, "x"), (3, "z"))), ("K", "L", ((7, "a"), (8, "a"), (8, "b"), (8, "c"))))
def own_witness(A, B, rows):
    n = sum(1 for t in rows if any(z[0] == t[0] and z[1] != t[1] for z in rows))
    al = len(rows)
    return ("$X(%s,%s)$ has the rows %s. How many rows does $\\{t\\mid t\\in X\\wedge\\exists z\\in X\\,(z[%s]=t[%s]\\wedge z[%s]\\ne t[%s])\\}$ return?" % (
        A, B, ", ".join("(%s, %s)" % r for r in rows), A, A, B, B), n_opts(n, [al, 0, 1]), "",
        "The witness must have the same %s and **another** %s, so a row cannot be its own witness. Only the rows with a repeated %s pass: %d." % (A, B, A, n))


@q("MCQ", "check", ("no mark below 40", "at least one mark below 40"), ("only marks above 50", "a mark of 50 or less"))
def no_rows(rule, bad):
    return ("A student has **no** row in the table of marks. Which of these conditions does this student pass?", [
        ("“The student has %s”, written with $\\neg\\exists$" % rule, True), ("“The student has %s”, written with $\\exists$" % bad, False),
        ("“There is a mark for the student”", False), ("None of them, because a student without marks fails every test", False)], "",
        "$\\neg\\exists$ asks whether a row breaks the rule. There is no row at all, so none breaks it: passed. Every $\\exists$ needs a row and fails.")


@q("MCQ", "check", (9, 3), (10, 4))
def which_places_final(n, k):
    return ("A list has %d different keys. After **%d passes** of insertion sort, which keys stand surely in their final places?" % (n, k), [
        ("None is sure", True), ("The first %d" % k, False), ("The first %d" % (k + 1), False), ("The last %d" % k, False)], "",
        "The first %d keys are in order among themselves, but a smaller key may still wait behind them. “The first %d” belongs to selection sort, “the last %d” to bubble sort." % (k + 1, k, k))


@q("MCQ", "check", (6, 2), (8, 5))
def bubble_left_steps(place, passes):
    left = place - passes
    return ("The smallest key of a list stands at place %d. Bubble sort goes from left to right and moves large keys to the end. At which place is the smallest key after **%d passes**?" % (place, passes),
            n_opts(left, [1, place, max(1, left - 1) if left > 2 else left + 1]), "",
            "In one pass the smallest key changes places only with its left neighbour: one step. After %d passes it stands at $%d-%d=%d$." % (passes, place, passes, left))


@q("MCQ", "check", (4, -1), (6, 1))
def second_zero(p, s):
    what = "minimum" if s > 0 else "maximum"
    f = "%sx^{%d}" % ("-" if s < 0 else "", p)
    return ("$f(x)=%s$ has $f'(0)=0$ and $f''(0)=0$. What is $x=0$?" % f, [
        ("A local %s, by the signs of $f'$" % what, True), ("A local %s, by the signs of $f'$" % ("maximum" if s > 0 else "minimum"), False),
        ("Neither, because $f''(0)=0$", False), ("It cannot be decided", False)], "",
        "$f'(x)=%d\\,x^{%d}$ is %s left of 0 and %s right of 0. $f''(0)=0$ only means that the second test says nothing; the sign chart still decides." % (
            s * p, p - 1, "negative" if s > 0 else "positive", "positive" if s > 0 else "negative"))


@q("MCQ", "check", (3, 2, 1), (-2, 3, 2))
def even_factor(a, m, b):
    """f' = (x-a)^m (x-b): how many local extremes"""
    n = m % 2 + 1
    t = lambda c, k=1: ("x%s" % ("-%d" % c if c > 0 else "+%d" % -c) if c else "x")
    return ("$f'(x)=(%s)^{%d}(%s)$. How many local extremes has $f$?" % (t(a), m, t(b)), n_opts(n, [x for x in (0, 1, 2, 3) if x != n]), "",
            "A factor changes its sign only when its power is odd. $(%s)^{%d}$ has an %s power, $(%s)$ has the power 1. So %s." % (
                t(a), m, "even" if m % 2 == 0 else "odd", t(b), "only $x=%d$ is an extreme" % b if n == 1 else "both roots are extremes"))


@q("MCQ", "check", ("twice",), ("inverse",))
def shadow_or_mirror(kind):
    if kind == "twice":
        return ("$P$ is the projection onto a line and $A=2P-I$. Which equation is true?", [("$A^{2}=I$", True), ("$A^{2}=A$", False), ("$P^{2}=I$", False), ("$P^{2}=2P$", False)], "",
                "A mirror used twice brings every vector back: $A^{2}=4P-4P+I=I$. A shadow stays: $P^{2}=P$.")
    return ("$P$ is the projection of $\\mathbb{R}^{2}$ onto a line and $A=2P-I$. Which matrix has an inverse?", [("Only $A$, and $A^{-1}=A$", True), ("Only $P$, and $P^{-1}=P$", False), ("Both", False), ("Neither", False)], "",
            "$A^{2}=I$ says that $A$ undoes itself. $P$ sends the direction across the line to 0, so nothing can bring it back.")


@q("MCQ", "check", ((1, 2), (3, 6), (2, 1), (1, 0)), ((2, 1), (4, 2), (1, 2), (0, 1)))
def outer_symmetric(u, good, b1, b2):
    par = lambda v: u[0] * v[1] == u[1] * v[0]
    v = lambda x: "$(%d,%d)^{T}$" % x
    ot = (u[1], -u[0])
    return ("$u=(%d,%d)^{T}$. For which $v$ is $uv^{T}$ symmetric?" % u, [(v(x), par(x)) for x in (good, b1, b2, ot)], "",
            "$uv^{T}$ has the entries $u_iv_j$. It is symmetric when $u_1v_2=u_2v_1$, so when $v$ is a multiple of $u$: $%d\\cdot%d=%d\\cdot%d$." % (u[0], good[1], u[1], good[0]))


# ---------------------------------------------------------------- Day 2
@q("MCQ", "check", (8, 0, 3), (10, 1, 4))
def drop_the_root(b, lo, hi):
    f = lambda x: x * x - b * x
    root = b // 2
    return ("$f(x)=x^{2}-%dx$ on $[%d,%d]$. Where is the minimum attained?" % (b, lo, hi),
            [("At $x=%d$" % hi, True), ("At $x=%d$" % root, False), ("At $x=%d$" % lo, False), ("Nowhere, because $f'$ has no root in the interval", False)], "",
            "$f'(x)=2x-%d=0$ at $x=%d$, which is outside: drop it. The ends are left: $f(%d)=%d$ and $f(%d)=%d$." % (b, root, lo, f(lo), hi, f(hi)))


@q("MCQ", "check", (-2, 11, 4, 30), (1, -5, 3, 20))
def place_or_value(c, fc, d, fd):
    return ("On a closed interval the candidates of $f$ have the values $f(%d)=%d$ and $f(%d)=%d$. Which sentence is right?" % (c, fc, d, fd), [
        ("The maximum value is $%d$, attained at $x=%d$" % (fd, d), True), ("The maximum value is $%d$, attained at $x=%d$" % (d, fd), False),
        ("The maximum is attained at $x=%d$" % fd, False), ("The minimum value is $%d$" % c, False)], "",
        "The value is the height $f(x)$, the place is $x$. The largest height is $%d$, and it stands over $x=%d$." % (fd, d))


@q("MCQ", "check", ([4, 1, 2, 3], [1, 2, 4, 3], [4, 3, 2, 1], [2, 1, 4, 3]), ([4, 1, 3, 2], [1, 3, 2, 4], [4, 3, 2, 1], [2, 1, 4, 3]))
def start_list(good, a, b, c):
    n = inversions(good)
    return ("For which start list does insertion sort make exactly **%d** swaps?" % n, [("$%s$" % lst(x), inversions(x) == n) for x in (good, a, b, c)], "",
            "Count the wrong pairs: $%s$ has %d. The others have %d, %d and %d. The keys are the same, only the order at the start decides." % (lst(good), n, inversions(a), inversions(b), inversions(c)))


@q("MCQ", "check", (12,), (9,))
def swap_removes(n):
    return ("A list has %d inversions. Two neighbours in the wrong order are swapped once. How many inversions are left?" % n, n_opts(n - 1, [n - 2, n + 1, n]), "",
            "Only the pair that was swapped changes. All other pairs keep their order, so exactly one inversion goes: %d." % (n - 1))


@q("MCQ", "check", (6, 4), (7, 3))
def switches_count(n, e):
    """subsets of an n-set that hold one given element"""
    return ("A set has %d elements, and %d is one of them. How many of its subsets contain %d?" % (n, e, e), n_opts("2^{%d}" % (n - 1), ["2^{%d}-1" % n, "2^{%d}" % n, "2^{%d}-1" % (n - 1)]), "",
            "The switch of %d is fixed to “in”. The other %d switches are free: $2^{%d}$. One of these subsets is $\\{%d\\}$ itself, with all the others off." % (e, n - 1, n - 1, e))


@q("MCQ", "check", (3, 2), (4, 3))
def group_choices(o, e):
    n = 2 ** o * (2 ** e - 1)
    from itertools import combinations as C
    allx = [("o", i) for i in range(o)] + [("e", i) for i in range(e)]
    assert n == sum(1 for k in range(1, o + e + 1) for c in C(allx, k) if any(x[0] == "e" for x in c))
    return ("A set has %d odd and %d even numbers. How many subsets have an even product?" % (o, e), n_opts(n, [(2 ** o - 1) * (2 ** e - 1), 2 ** (o + e) - 1, 2 ** e - 1]), "",
            "At least one even number: $2^{%d}-1=%d$ ways. The odd numbers are free, also none of them: $2^{%d}=%d$ ways. Together $%d\\cdot%d=%d$." % (e, 2 ** e - 1, o, 2 ** o, 2 ** e - 1, 2 ** o, n))


@q("MCQ", "check", (7, 3, 1, 4), (10, 2, 3, 4))
def mixture(hi, lo, p, r):
    v = F(p, r) * hi + (1 - F(p, r)) * lo
    w = (1 - F(p, r)) * hi + F(p, r) * lo
    return ("A symmetric $2\\times2$ matrix has the eigenvalues %d and %d. A unit vector $x$ has the share $c_1^{2}=%s$ on the eigenvector of %d. What is $x^{T}Ax$?" % (hi, lo, fr(F(p, r)), hi),
            n_opts(fr(v), [fr(w), hi + lo, fr(F(p, r) * hi)]), "",
            "$x^{T}Ax=%s\\cdot%d+%s\\cdot%d=%s$, an average of the two eigenvalues." % (fr(F(p, r)), hi, fr(1 - F(p, r)), lo, fr(v)))


@q("MCQ", "check", (((4, 1), (1, 4)), (1, -1)), (((5, 2), (2, 5)), (1, 1)))
def eigen_shown(A, v):
    Av = [sum(a * b for a, b in zip(r, v)) for r in A]
    lam = Av[0] // v[0]
    assert Av == [lam * x for x in v]
    other = A[0][0] + A[1][1] - lam
    return ("$A=%s$ and $x=\\tfrac1{\\sqrt2}%s$. What is $x^{T}Ax$?" % (mat(A), vec(v)), n_opts(lam, [other, A[0][0], 2 * lam]), "",
            "$A%s=%s=%d\\,%s$: $x$ is an eigenvector with length 1, so the value is its eigenvalue %d." % (vec(v), vec(Av), lam, vec(v), lam))


# ---------------------------------------------------------------- Day 3
@q("MCQ", "check", (500, 50, 12, 3), (240, 40, 20, 4))
def test_first(n, t, d, c):
    return ("%d samples, %d of them kept for the final test. Each input has %d numbers, and there are %d classes. How many models does LOOCV train?" % (n, t, d, c), n_opts(n - t, [n, n - t - 1, t]), "",
            "First take away the test samples: $%d-%d=%d$. Then one split for each sample that is left. Each model trains on %d samples." % (n, t, n - t, n - t - 1))


@q("MCQ", "check", (40, 8), (60, 5))
def fold_turns(n, k):
    return ("%d-fold cross-validation with %d samples. How often is one fixed sample used for **training**?" % (k, n), n_opts("%d\\text{ times}" % (k - 1), ["1\\text{ time}", "%d\\text{ times}" % k, "%d\\text{ times}" % (n // k)]), "",
            "There are %d runs. The sample validates in exactly one of them and trains in the other %d." % (k, k - 1))


@q("MCQ", "check", ("Goa", "Pune", 50, 40), ("Kochi", "Surat", 90, 70))
def and_or_reading(a, b, k, v):
    return ("`WHERE City = '%s' OR City = '%s' AND Price > %d`. A row has the city %s and the price %d. Is it kept?" % (a, b, k, a, v), [
        ("Yes, because AND belongs only to %s" % b, True), ("No, because the price is not above %d" % k, False),
        ("No, because a row cannot have two cities", False), ("Yes, because the price is never tested", False)], "",
        "AND binds first: `City = '%s' OR (City = '%s' AND Price > %d)`. The first part is true, so the row stays. For %s the price **is** tested." % (a, b, k, b))


@q("MCQ", "check", (5, 3, 1), (4, 4, 1))
def columns_of_star(r, s, k):
    return ("R has %d columns and S has %d. They share %d column, ID. How many columns does `SELECT * FROM R, S WHERE R.ID = S.ID` print?" % (r, s, k), n_opts(r + s, [r + s - k, r + s - 2 * k, r * s]), "",
            "`FROM R, S` puts all columns side by side: $%d+%d=%d$. ID stands there twice. Only `NATURAL JOIN` merges it and prints %d." % (r, s, r + s, r + s - k))


@q("MCQ", "check", (3, 10), (9, 10))
def second_sign(p, r):
    f = F(p, r)
    neg = f > F(1, 2)
    return ("$f$ is the sigmoid. At a point its height is $%s$. What can you say about its slope there when $x$ grows?" % fr(f), [
        ("It is still growing, because $1-2f>0$", not neg), ("It is already shrinking, because $1-2f<0$", neg), ("It has its largest value", False), ("It is negative", False)], "",
        "$f''=f(1-f)(1-2f)$ has the sign of $1-2f=%s$. The slope itself is always positive, and it is largest at the height $\\tfrac12$." % fr(1 - 2 * f))


@q("MCQ", "check", (4, F(1, 2)), (2, F(1, 5)))
def inner_factor(a, h):
    v = a * h * (1 - h)
    return ("$g(x)=\\sigma(%dx)$. At a point $g(x)=%s$. What is $g'(x)$?" % (a, fr(h)), n_opts(fr(v), [fr(h * (1 - h)), fr(a * a * h * (1 - h)), fr(a * h)]), "",
            "The inner factor %d stands once in front: $g'=%d\\,g(1-g)=%d\\cdot%s\\cdot%s=%s$." % (a, a, a, fr(h), fr(1 - h), fr(v)))


@q("MCQ", "check", ((1, 3), (2, 6), (2, -1)), ((2, 1), (6, 3), (3, -1)))
def null_vector(x1, x2, z):
    kill = lambda w: all(w[0] * a + w[1] * b == 0 for a, b in zip(x1, x2))
    bad = [(1, 1), (z[1], z[0]), (z[0], -z[1])]
    return ("$X$ has the columns $%s$ and $%s$. For which $z$ is $Xz=0$?" % (vec(x1), vec(x2)), [("$%s$" % vec(w), kill(w)) for w in [z] + bad], "",
            "$Xz$ is $z_1$ times the first column plus $z_2$ times the second. The second column is %d times the first, so $%d\\cdot x_1-x_2=0$. The columns are dependent, and $\\det X^{T}X=0$." % (x2[0] // x1[0], x2[0] // x1[0]))


@q("MCQ", "check", (5, 2), (4, 3))
def two_products(r, c):
    return ("$X$ has %d rows and %d **independent** columns. Which matrix is invertible?" % (r, c), [
        ("$X^{T}X$, a $%d\\times%d$ matrix" % (c, c), True), ("$XX^{T}$, a $%d\\times%d$ matrix" % (r, r), False), ("Both", False), ("Neither, because $X$ is not square", False)], "",
        "Both products have the rank %d. That is full for size %d and too small for size %d." % (c, c, r))


# ---------------------------------------------------------------- Day 4
def _larger(n):
    out = [n]
    while out[-1]:
        out.append(out[-1] // 2)
    return out


@q("MCQ", "check", (22,), (45,))
def halving_chain(n):
    ch = _larger(n)
    k = len(ch) - 1
    return ("Follow the larger side of a binary search on %d keys. How many three-way comparisons are needed at most?" % n, n_opts(k, [k - 1, k + 1, (n + 1) // 2]), "",
            "$%s$. The range is not empty %d times: %d comparisons." % ("\\to".join(map(str, ch)), k, k))


@q("MCQ", "check", (6,), (7,))
def three_way(m):
    return ("A search looks at %d middle keys. Each look says “equal, less or greater”. How many comparisons does the question count?" % m, n_opts(m, [2 * m, 3 * m, m + 1]), "",
            "“Equal, less or greater” is one comparison with three results. %d looks are %d comparisons." % (m, m))


@q("MCQ", "check", (6, 4), (8, 3))
def bars_needed(n, k):
    v = comb(n + k - 1, k - 1)
    b = lambda a, c: "\\binom{%d}{%d}" % (a, c)
    return ("How many solutions with $x_i\\ge0$ has $%s=%d$?" % ("+".join("x_%d" % i for i in range(1, k + 1)), n), n_opts(b(n + k - 1, k - 1), [b(n, k - 1), b(n - 1, k - 1), b(n + k, k)]), "",
            "%d units and %d bars need $%d+%d=%d$ places. Choose the places of the bars: $%s=%d$." % (n, k - 1, n, k - 1, n + k - 1, b(n + k - 1, k - 1), v))


@q("MCQ", "check", (8, 3), (9, 4))
def zero_or_positive(n, k):
    b = lambda a, c: "\\binom{%d}{%d}" % (a, c)
    return ("%d equal sweets go to %d children, and **every child gets at least one**. In how many ways?" % (n, k), n_opts(b(n - 1, k - 1), [b(n + k - 1, k - 1), b(n, k), b(n - k, k - 1)]), "",
            "Give one to each child, %d are left. Or put %d bars into the %d gaps between the sweets: $%s=%d$. $%s$ would let a child go away empty." % (
                n - k, k - 1, n - 1, b(n - 1, k - 1), comb(n - 1, k - 1), b(n + k - 1, k - 1)))


@q("MCQ", "check", ((8, 11), (9, 5, 2)), ((4, 7), (3, 10, 6)))
def read_or_pruned(a, bs):
    al = min(a)
    k = next(i for i, v in enumerate(bs) if v <= al) + 1
    cut = len(bs) - k
    return ("The root is MAX. Its first MIN child has the leaves %d and %d, its second MIN child the leaves %s. How many leaves are pruned?" % (a[0], a[1], ", ".join(map(str, bs))), n_opts(cut, [x for x in (0, 1, 2, 3, 4) if x != cut][:3]), "",
            "$\\alpha=%d$. In the second node %s. The leaf %d causes the cut and was read. After it %s." % (
                al, "the first leaf already is at most $\\alpha$" if k == 1 else "%s above $\\alpha$, then $%d\\le%d$" % (" and ".join(map(str, bs[:k - 1])) + (" is" if k == 2 else " are"), bs[k - 1], al), bs[k - 1],
                "one leaf is left: 1 is pruned" if cut == 1 else "%d leaves are left: %d are pruned" % (cut, cut)))


@q("MCQ", "check", ("MIN", 6), ("MAX", 9))
def cut_condition(node, v):
    g = "\\alpha" if node == "MIN" else "\\beta"
    s = "\\le" if node == "MIN" else "\\ge"
    o = "\\ge" if node == "MIN" else "\\le"
    return ("%s already has the value %d. When does the search stop at a **%s** node below it?" % ("MAX" if node == "MIN" else "MIN", v, node), [
        ("At the first child $%s%d$" % (s, v), True), ("At the first child $%s%d$" % (o, v), False), ("Only at a child $%s%d$, equality is not enough" % ("<" if node == "MIN" else ">", v), False), ("Only after all children were read", False)], "",
        "$%s=%d$. One child $%s%d$ already makes the node no better than that for the player above, and equality gives them nothing new." % (g, v, s, v))


@q("MCQ", "check", ((1, 3), (2, 5)), ((1, 1), (3, 5)))
def origin_or_not(p, r):
    w = F(p[0] * p[1] + r[0] * r[1], p[0] ** 2 + r[0] ** 2)
    slope = F(r[1] - p[1], r[0] - p[0])
    return ("Fit $y=wx$ to $(%d,%d)$ and $(%d,%d)$. What is $w$?" % (*p, *r), n_opts(fr(w), [fr(slope), fr((F(p[1], p[0]) + F(r[1], r[0])) / 2), fr(F(p[1] + r[1], p[0] + r[0]))]), "",
            "$w=\\frac{%d+%d}{%d+%d}=%s$. The slope of the line through both points, $%s$, belongs to a model with a constant." % (p[0] * p[1], r[0] * r[1], p[0] ** 2, r[0] ** 2, fr(w), fr(slope)))


@q("MCQ", "check", ("origin",), ("constant",))
def residual_check(kind):
    if kind == "origin":
        return ("$y=wx$ was fitted with the smallest sum of squared errors, $r_i=y_i-wx_i$. Which sum is surely 0?", [("$\\sum x_ir_i$", True), ("$\\sum r_i$", False), ("$\\sum r_i^{2}$", False), ("$\\sum y_ir_i$", False)], "",
                "$E'(w)=-2\\sum x_i(y_i-wx_i)=0$. The sum of the residuals is 0 only when the model has a constant.")
    return ("$y=a+bx$ was fitted with the smallest sum of squared errors, $r_i=y_i-a-bx_i$. Which sums are surely 0?", [("$\\sum r_i$ and $\\sum x_ir_i$", True), ("Only $\\sum x_ir_i$", False), ("Only $\\sum r_i$", False), ("$\\sum r_i$ and $\\sum r_i^{2}$", False)], "",
            "$\\partial E/\\partial a=0$ gives $\\sum r_i=0$, and $\\partial E/\\partial b=0$ gives $\\sum x_ir_i=0$: one equation for each number that was fitted.")
