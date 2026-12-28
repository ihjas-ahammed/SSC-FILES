"""Part A, Day 4: binary search, integer solutions, alpha-beta pruning, least squares through the origin."""
from engine import q
from lib import *


# ================================================================ 4.1 binary search
def half_chain(n):
    """What is left at most after each miss: n, floor(n/2), .. 1"""
    out = [n]
    while out[-1] > 1:
        out.append(out[-1] // 2)
    return out


def most(n):
    assert max(bs_absent(n)) == len(half_chain(n))
    return len(half_chain(n))


@q("NAT", "New · like P1", (300, 40, 5), (700, 20, 3))
def three_arrays(a, b, c):
    m = [most(x) for x in (a, b, c)]
    return ("Three sorted arrays have %d, %d and %d distinct keys. A key $y$ is looked up by binary search in the first, then in the second, then in the third array, until it is found. Each comparison has the result equal, less or greater. The maximum number of comparisons if $y$ is in **none** of them is ______ ." % (a, b, c), sum(m),
        "For one array: halve and round down until 1 is left. The number of steps in this chain is the maximum.",
        "**After a miss** at most $\\lfloor n/2\\rfloor$ keys are left. **Chains.** %s. **Lengths.** $%s$. **Add.** $\\mathbf{%d}$. One look at the middle key is **one** comparison, whatever its result." % (
            "; ".join("$%s$" % "\\to".join(map(str, half_chain(x))) for x in (a, b, c)), "+".join(map(str, m)), sum(m)))


@q("MCQ", "New · like P1", (500, 1000), (100, 200))
def double_size(n, n2):
    a, b = most(n), most(n2)
    return ("A sorted array grows from %d to %d distinct keys. By how much does the **maximum** number of three-way comparisons of binary search grow?" % (n, n2), [
        ("By %d" % (b - a), True), ("By %d" % a, False), ("It doubles from %d to %d" % (a + 1, 2 * a + 2), False), ("By %d" % ((n2 - n) // 2), False)],
        "What is left of %d keys after the first miss?" % n2,
        "**One look** at the middle key of %d leaves at most %d. **Then** the old search starts. **Count.** %d keys need at most %d, %d keys at most $%d+1=%d$ comparisons. Doubling the size costs one more comparison." % (n2, n, n, a, n2, a, b))


@q("NAT", "New · like P1", (8,), (9,))
def largest_array(k):
    n = 2 ** k - 1
    assert most(n) == k and most(n + 1) == k + 1
    return ("Binary search with three-way comparisons needs **at most %d** comparisons for every key $y$, present or not. The largest possible number of keys in the array is ______ ." % k, n,
        "With 1 comparison you can handle 1 key. What do you gain with one more comparison?",
        "**Build it up.** 1 comparison handles 1 key. One more comparison adds the middle key and a second half: $1,3,7,15,\\dots$ **Rule.** $k$ comparisons handle $2^k-1$ keys. **Put in.** $2^{%d}-1=\\mathbf{%d}$. With %d keys the chain of halves has %d steps." % (k, n, n + 1, k + 1))


@q("NAT", "New · like P2", (40,), (200,))
def fewest_for_absent(n):
    m = min(bs_absent(n))
    ch = [n]
    while ch[-1] > 0:
        ch.append((ch[-1] - 1) // 2)
    assert len(ch) - 1 == m
    return ("A sorted array has %d distinct keys. Binary search uses mid $=\\lfloor(\\text{low}+\\text{high})/2\\rfloor$ and three-way comparisons. The **minimum** number of comparisons after which it can say that $y$ is **not** in the array is ______ ." % n, m,
        "Now the **smaller** part must be left each time. How many keys has it when %d keys were there?" % n,
        "**The smaller part.** One key is looked at, and of the other $n-1$ the smaller side has $\\lfloor(n-1)/2\\rfloor$. **Chain.** $%s$. **Count the looks** until nothing is left: **%d**. The maximum would be %d." % ("\\to".join(map(str, ch)), m, max(bs_absent(n))))


@q("MSQ", "New · like P3", (31,), (127,))
def full_tree(n):
    k = most(n)
    last = sum(1 for p in range(n) if len(bs_path(n, p)) == k)
    first = bs_path(n, 0)[0]
    return ("A sorted array has %d distinct keys at the positions 0 to %d. Binary search uses mid $=\\lfloor(\\text{low}+\\text{high})/2\\rfloor$ and three-way comparisons. Which of the following statements is/are correct?" % (n, n - 1), [
        ("The first comparison looks at position %d" % first, True),
        ("Exactly %d keys are found with the last possible comparison, number %d" % (last, k), True),
        ("With one more key the maximum number of comparisons stays the same", most(n + 1) == k),
        ("Some absent keys need fewer than %d comparisons" % k, min(bs_absent(n)) < k)],
        "$%d=2^{%d}-1$: every level of the search is full. How many keys has the lowest level?" % (n, k),
        "**Full levels.** $%d=2^{%d}-1$: the comparisons 1, 2, 3, … can find 1, 2, 4, … keys. **First look.** $\\lfloor(0+%d)/2\\rfloor=%d$: <0> is true. **Last level.** $2^{%d}=%d$ keys: <1> is true. "
        "**One key more** starts a new level, so the maximum becomes %d: <2> is false. **Absent keys** always fall through all %d levels: <3> is false." % (n, k, n - 1, first, k - 1, last, k + 1, k))


@q("MCQ", "New · like P4", ((3, 7, 11, 14, 18, 22, 27, 33, 36, 41, 45, 52), 18), ((4, 9, 13, 17, 20, 26, 31, 35, 42, 48, 55, 60, 66), 20))
def path_of_keys(a, y):
    n = len(a)
    p = [a[i] for i in bs_path(n, a.index(y))]
    # the version that rounds the middle up
    lo, hi, up = 0, n - 1, []
    while lo <= hi:
        m = -(-(lo + hi) // 2)
        up.append(a[m])
        if a[m] == y:
            break
        if y < a[m]:
            hi = m - 1
        else:
            lo = m + 1
    alts = [p, up if up != p else p[:1] + [a[bs_path(n, a.index(y))[1] + 1]] + p[1:], p[:-2] + [y], p[:-1] + [a[a.index(y) + 1], y]]
    return ("""Binary search with mid $=\\lfloor(\\text{low}+\\text{high})/2\\rfloor$ looks for $y=%d$ in this array. With which keys is $y$ compared, in this order?

%s""" % (y, bare(["Position"] + [str(i) for i in range(n)], [["Key"] + list(a)])),
        [(", ".join(map(str, x)), i == 0) for i, x in enumerate(alts)],
        "Keep low and high in a small table. After a miss the middle position itself is out too.",
        "**Step by step.** %s. **Order:** %s." % (trace_search(a, y), ", ".join(map(str, p))))


def trace_search(a, y):
    lo, hi, out = 0, len(a) - 1, []
    while lo <= hi:
        m = (lo + hi) // 2
        r = "found" if a[m] == y else "go right" if y > a[m] else "go left"
        out.append("$[%d,%d]$ → position %d, key %d, %s" % (lo, hi, m, a[m], r))
        if a[m] == y:
            break
        lo, hi = (m + 1, hi) if y > a[m] else (lo, m - 1)
    return "; ".join(out)


# ================================================================ 4.2 integer solutions
def C(n, k):
    return "\\binom{%d}{%d}" % (n, k)


@q("NAT", "New · like P1", (3, 14, (1, 2, 3)), (4, 15, (2, 1, 3, 1)))
def own_minimums(n, s, low):
    c = sum(1 for t in solutions(n, s) if all(x >= l for x, l in zip(t, low)))
    r = s - sum(low)
    assert c == comb(r + n - 1, n - 1)
    return ("The number of integer solutions of $%s=%d$ with %s is ______ ." % ("+".join("x_%d" % (i + 1) for i in range(n)), s, ", ".join("$x_%d\\ge%d$" % (i + 1, l) for i, l in enumerate(low))), c,
        "Give every variable its minimum first. How much is left to share out freely?",
        "**Give the minimums.** $%s=%d$, so $%d-%d=%d$ is left. **Share it out freely.** Non-negative solutions of $y_1+\\dots+y_%d=%d$: $%s=\\mathbf{%d}$. The bars are $%d-1=%d$, the places are $%d+%d=%d$." % (
            "+".join(map(str, low)), sum(low), s, sum(low), r, n, r, C(r + n - 1, n - 1), c, n, n - 1, r, n - 1, r + n - 1))


@q("MCQ", "New · like P2", (8, 3), (6, 3))
def all_positive_chance(s, n):
    a, p = len(solutions(n, s)), len(solutions(n, s, 1))
    v = F(p, a)
    alts = [v, 1 - v, F(comb(s - 1, n - 1), comb(s + n, n - 1)), F(comb(s, n - 1), a)]
    return ("One non-negative integer solution of $x_1+x_2+x_3=%d$ is chosen at random, and every solution has the same chance. What is the probability that **all three** numbers are positive?" % s,
        [("$%s$" % fr(x, 1), i == 0) for i, x in enumerate(alts)],
        "Two counts: non-negative solutions $\\binom{s+2}{2}$ below, positive solutions $\\binom{s-1}{2}$ above.",
        "**All solutions.** $%s=%d$. **Positive ones.** Give each 1, then $%s=%d$. **Divide.** $\\tfrac{%d}{%d}=%s$. <1> is the chance of at least one 0." % (C(s + 2, 2), a, C(s - 1, 2), p, p, a, fr(v)))


@q("MSQ", "New · like P3", (9,), (8,))
def counts_of_three(s):
    A, P = solutions(3, s), solutions(3, s, 1)
    z = sum(1 for t in A if t[0] == 0)
    return ("Consider the integer solutions of $x_1+x_2+x_3=%d$. Which of the following statements is/are correct?" % s, [
        ("There are %d non-negative solutions" % len(A), True), ("There are %d positive solutions" % len(P), True),
        ("Exactly %d non-negative solutions have $x_1=0$" % (z - 1), False), ("There are %d non-negative solutions" % comb(s, 2), False)],
        "Non-negative: $\\binom{s+2}{2}$. Positive: $\\binom{s-1}{2}$. With $x_1=0$ only two variables are left.",
        "**Non-negative.** $%s=%d$: <0> is true, <3> is false. **Positive.** $%s=%d$: <1> is true. **$x_1=0$.** $x_2+x_3=%d$ with $x_2=0,1,\\dots,%d$: that is $%d$ solutions, so <2> is false. The end values 0 and %d both count." % (
            C(s + 2, 2), len(A), C(s - 1, 2), len(P), s, s, z, s))


@q("NAT", "New · like P3", (4, 9), (4, 11))
def exactly_one_zero(n, s):
    c = sum(1 for t in solutions(n, s) if t.count(0) == 1)
    return ("The number of non-negative integer solutions of $x_1+x_2+x_3+x_4=%d$ in which **exactly one** of the variables is 0 is ______ ." % s, c,
        "First choose which variable is 0. What must the other three be?",
        "**Choose the zero.** 4 ways. **The other three are positive** and add up to %d: $%s=%d$ ways. **Multiply.** $4\\cdot%d=\\mathbf{%d}$. With non-negative values for the others, solutions with two zeros would come in more than once." % (s, C(s - 1, 2), comb(s - 1, 2), comb(s - 1, 2), c))


@q("MCQ", "New · like P3", (6, 4), (5, 5))
def same_count(s, n):
    # non-negative solutions of n vars sum s = positive solutions of n vars sum s+n
    v = comb(s + n - 1, n - 1)
    opts = [(n, s + n, 1), (n, s, 1), (n + 1, s, 0), (n, s + n - 1, 1)]
    val = [comb(t - 1, k - 1) if l else comb(t + k - 1, k - 1) for k, t, l in opts]
    return ("Which count is equal to the number of **non-negative** integer solutions of $x_1+\\dots+x_%d=%d$?" % (n, s), [
        ("**%s** solutions of $y_1+\\dots+y_%d=%d$" % ("Positive" if l else "Non-negative", k, t), w == v) for (k, t, l), w in zip(opts, val)],
        "Add 1 to every variable. What happens to the right side?",
        "**Add 1 to each.** $y_i=x_i+1$ turns $x_i\\ge0$ into $y_i\\ge1$, and the sum grows by %d: from %d to %d. **Same number** of solutions, one for one: $%s=%d$ on both sides. <1> forgets the step in the sum." % (n, s, s + n, C(s + n - 1, n - 1), v))


@q("NAT", "New · like P4", (3, 7), (3, 9))
def at_most(n, s):
    c = sum(len(solutions(n, t, 1)) for t in range(n, s + 1))
    r = s - n
    assert c == comb(r + n, n)
    return ("The number of integer solutions of $x_1+x_2+x_3\\le%d$ with $x_1\\ge1$, $x_2\\ge1$ and $x_3\\ge1$ is ______ ." % s, c,
        "What is missing to %d goes into one more variable that may be 0." % s,
        "**Slack variable.** $x_1+x_2+x_3+t=%d$ with $t\\ge0$. **Give the minimums.** $%d-3=%d$ is left for **four** variables. **Count.** $%s=\\mathbf{%d}$." % (s, s, r, C(r + 3, 3), c))


# ================================================================ 4.3 alpha-beta pruning
def tree_table(kids, name="MIN node"):
    w = ["first", "second", "third", "fourth"]
    return bare([name, "Leaves"], [(w[i], ", ".join(map(str, k))) for i, k in enumerate(kids)])


def reads(kids, big=True):
    return alphabeta([list(k) for k in kids], big)


def walk(kids, big=True):
    """One sentence for each child: what is read and why it stops."""
    out, best = [], None
    for w, k in zip(["First", "Second", "Third", "Fourth"], kids):
        cur, used, cut = None, [], False
        for x in k:
            used.append(x)
            cur = x if cur is None else (min if big else max)(cur, x)
            if best is not None and ((cur <= best) if big else (cur >= best)) and len(used) < len(k):
                cut = True
                break
        out.append("**%s.** %s: value %s%d%s" % (w, ", ".join(map(str, used)), ("at most " if big else "at least ") if cut else "", cur,
                   ", so the rest is pruned" if cut else ""))
        if best is None or ((cur > best) if big else (cur < best)):
            best = cur
    return ". ".join(out)


@q("NAT", "New · like P1", (((6, 9, 7), (8, 5, 9), (3, 9, 8), (9, 7, 10)),), (((4, 8, 5), (2, 9, 6), (6, 5, 7), (5, 1, 9)),))
def leaves_skipped(kids):
    v, r = reads(kids)
    n = sum(map(len, kids))
    return ("""The root of a game tree is a MAX node. Its four children are MIN nodes with the leaves shown, from left to right. Alpha-beta pruning looks at the tree from left to right. The number of leaves that are **not** looked at is ______ .

%s""" % tree_table(kids), n - len(r),
        "Keep $\\alpha$, the best value for MAX so far. A MIN node stops as soon as it holds a leaf $\\le\\alpha$.",
        "%s. **Count.** Read are %d of %d leaves, **%d** are skipped. The value of the root is %d." % (walk(kids), len(r), n, n - len(r), v))


@q("MCQ", "New · like P2", (7, 9, 5), (3, 8, 6))
def range_for_prune(a, b, c):
    # first MIN: a? leaves x, a ; second first leaf c. prune iff min(x, a) >= c
    lo = min(a, b)
    if lo >= c:
        opts = [("$x\\ge%d$" % c, True), ("$x\\le%d$" % c, False), ("$x\\ge%d$" % lo, False), ("for no $x$", False)]
        why = "**First MIN node.** Its value is $\\min(%d,x,%d)=\\min(x,%d)$, and this becomes $\\alpha$. **Second MIN node.** After the leaf %d its value is at most %d. **Prune** when $%d\\le\\alpha$, that is $\\min(x,%d)\\ge%d$. Since $%d\\ge%d$, this means $x\\ge%d$." % (a, b, lo, c, c, c, lo, c, lo, c, c)
    else:
        opts = [("$x\\ge%d$" % c, False), ("$x\\le%d$" % c, False), ("$x\\ge%d$" % lo, False), ("for no $x$", True)]
        why = "**First MIN node.** Its value is $\\min(%d,x,%d)$, which is at most %d. So $\\alpha\\le%d$ for every $x$. **Second MIN node.** After the leaf %d its value is at most %d. **Prune** needs $%d\\le\\alpha$. But $\\alpha\\le%d<%d$, so it never happens." % (a, b, lo, lo, c, c, c, lo, c)
    return ("The root is a MAX node with two MIN children. The first MIN node has the leaves %d, $x$ and %d. The second MIN node has the first leaf %d and then more leaves. For which $x$ are the other leaves of the second MIN node pruned by alpha-beta pruning (left to right)?" % (a, b, c), opts,
        "What is the largest value the first MIN node can have? That value is $\\alpha$.", why)


@q("MSQ", "New · like P3", ((4, 6), 6, 5), ((9, 5), 9, 7))
def min_root_z(first, m, low):
    # root MIN: first MAX child value m -> beta = m; second MAX child leaves z, 1, 8.. prune iff z >= m
    rest = (1, m - 2)
    f = lambda z: reads((first, (z,) + rest), False)
    cut = lambda z: len(f(z)[1]) == 3
    return ("The root is a **MIN** node with two MAX children. The first MAX node has the leaves %d and %d. The second MAX node has the leaves $z$, %d and %d, from left to right. Alpha-beta pruning goes from left to right. Which of the following statements is/are correct?" % (first + rest), [
        ("For $z=%d$ the leaves %d and %d are pruned" % ((m,) + rest), cut(m)),
        ("For $z=%d$ the leaves %d and %d are pruned" % ((m - 1,) + rest), cut(m - 1)),
        ("For $z=%d$ the value of the root is %d" % (m + 3, m), f(m + 3)[0] == m),
        ("For $z=%d$ the value of the root is %d" % (low, m), f(low)[0] == m)],
        "Now MIN is on top: $\\beta$ is the best value for MIN so far. A MAX node stops when it holds a leaf $\\ge\\beta$.",
        "**First MAX node.** Value %d, so $\\beta=%d$. **Second MAX node.** After $z$ its value is at least $z$. **Prune** when $z\\ge%d$: <0> is true, equality is enough. For $z=%d$ all leaves are read: <1> is false. "
        "**Root.** For $z=%d$ the second child is at least %d, so MIN takes %d: <2> is true. For $z=%d$ the second child is worth %d, and MIN takes this smaller value: <3> is false." % (m, m, m, m - 1, m + 3, m + 3, m, low, max((low,) + rest)))


@q("NAT", "New · like P3", (((5, 8, 2), (9, 4, 7), (6, 3, 7)),), (((7, 3, 6), (2, 7, 9), (8, 1, 4)),))
def min_root_skipped(kids):
    v, r = reads(kids, False)
    n = sum(map(len, kids))
    return ("""The root of a game tree is a **MIN** node. Its three children are MAX nodes with the leaves shown, from left to right. Alpha-beta pruning looks at the tree from left to right. The number of leaves that are looked at is ______ .

%s""" % tree_table(kids, "MAX node"), len(r),
        "Keep $\\beta$, the best value for MIN so far. A MAX node stops at the first leaf $\\ge\\beta$.",
        "%s. **Count.** **%d** of %d leaves are read. The value of the root is %d." % (walk(kids, False), len(r), n, v))


@q("MCQ", "New · like P3", (5,), (8,))
def equality_prunes(a):
    return ("At a MIN node below a MAX root $\\alpha=%d$. The first leaf of this MIN node is also $%d$. What does alpha-beta pruning do with the other leaves of this node?" % (a, a), [
        ("It prunes them, since the node can no longer be better than $%d$ for MAX" % a, True),
        ("It reads them, since pruning needs a value **smaller** than $\\alpha$", False),
        ("It reads them, since a later leaf may be larger", False),
        ("It prunes them, and the value of the root becomes smaller than $%d$" % a, False)],
        "After this leaf the MIN node is worth at most %d. Can it still change the choice of the root?" % a,
        "**The MIN node** is worth at most %d from now on; a larger leaf cannot raise it. **The root** already has a child worth %d. **No gain possible,** so the rest is pruned: the test is $\\le\\alpha$, not $<\\alpha$. The value of the root stays at least %d." % (a, a, a))


@q("NAT", "New · like P4", (3, 6), (5, 7))
def best_order(b, m):
    c = m + b - 1
    return ("The root is a MAX node with %d MIN children, and each MIN node has %d leaves. All leaves have different utilities. If children and leaves stand in the best possible order for alpha-beta pruning, the number of leaves that are looked at is ______ ." % (b, m), c,
        "The first MIN node must be read completely. How many leaves does each of the others need at least?",
        "**First MIN node.** Its value needs all %d leaves. **Every other MIN node** shows its smallest leaf first; one leaf is enough to see that it is worse. **Count.** $%d+%d\\cdot1=\\mathbf{%d}$ of %d leaves." % (m, m, b - 1, c, b * m))


@q("NAT", "New · like P4", (3, 3), (4, 3))
def worst_order(b, m):
    # increasing values: nothing pruned except? worst case: all leaves
    kids = [[10 * i + (m - j) for j in range(m)] for i in range(b)]
    assert len(reads(kids)[1]) == b * m
    return ("The root is a MAX node with %d MIN children, and each MIN node has %d leaves. All leaves have different utilities. If the leaves stand in the **worst** possible order for alpha-beta pruning, the number of leaves that are looked at is ______ ." % (b, m), b * m,
        "Can it happen that no leaf at all is pruned? Let every MIN node be better than the one before.",
        "**Worst order.** Each MIN node is better for MAX than all nodes before it. Then none of its leaves is $\\le\\alpha$. **So nothing is pruned** and all $%d\\cdot%d=\\mathbf{%d}$ leaves are read. Pruning never changes the value of the root, but it need not save anything." % (b, m, b * m))


@q("MCQ", "New · like P4", (4, 5), (3, 7))
def best_saves(b, m):
    c = m + b - 1
    return ("The root is a MAX node with %d MIN children, and each MIN node has %d leaves with different utilities. At most how many leaves can alpha-beta pruning **skip**?" % (b, m), [
        (str(b * m - c), True), (str(b * m - m), False), (str(c), False), (str(b * m - b), False)],
        "Which leaves must be read in every case? Then subtract.",
        "**Always read.** All %d leaves of the first MIN node, and at least one leaf of each of the other %d nodes. **Together** $%d+%d=%d$. **Skipped at most.** $%d-%d=%d$. <1> forgets that each later node must show one leaf, and <2> counts the leaves that are read." % (m, b - 1, m, b - 1, c, b * m, c, b * m - c))


# ================================================================ 4.4 least squares through the origin
def pts(xs_, ys):
    return bare(["$x$"] + [str(x).replace("-", "−") for x in xs_], [["$y$"] + [str(y).replace("-", "−") for y in ys]])


def sums(xs_, ys):
    a, b = dot(xs_, ys), dot(xs_, xs_)
    line = lambda t: "+".join("(%s)" % fr(v) if v < 0 else fr(v) for v in t)
    return a, b, "$\\sum xy=%s=%s$" % (line([F(x) * y for x, y in zip(xs_, ys)]), fr(a)), "$\\sum x^2=%s=%s$" % (line([F(x) * x for x in xs_]), fr(b))


@q("NAT", "New · like P1", ((-1, 1, 2, 3), (1, 2, 4, 6)), ((-2, 1, 1, 2), (-4, 1, 3, 4)))
def slope_of_data(xs_, ys):
    a, b, ta, tb = sums(xs_, ys)
    w = a / b
    return ("""The model $y=wx$ is fitted by least squares to the data in the table. The optimal value of $w$ is ______ (answer to one decimal place).

%s""" % pts(xs_, ys), w,
        "One formula: $w=\\sum xy/\\sum x^2$. Write a row for $xy$ and a row for $x^2$ under the table.",
        "**Two sums.** %s and %s. **Divide.** $w=\\tfrac{%s}{%s}=\\mathbf{%s}$. **Check.** The residuals $y-wx$ satisfy $\\sum x(y-wx)=0$." % (ta, tb, fr(a), fr(b), float(w) if w.denominator > 1 else fr(w)))


@q("NAT", "New · like P1", ((1, 2, 3), 2, (2, "a", 7)), ((1, 2, 2), 3, ("a", 5, 6)))
def missing_y(xs_, w, ys):
    i = ys.index("a")
    known = sum(x * y for x, y in zip(xs_, ys) if y != "a")
    sq = sum(x * x for x in xs_)
    a = F(w * sq - known, xs_[i])
    show = ["$a$" if y == "a" else y for y in ys]
    return ("""The model $y=wx$ is fitted by least squares to the data in the table, and the best slope is $w=%d$. The value of $a$ is ______ (answer to one decimal place).

%s""" % (w, bare(["$x$"] + [str(x) for x in xs_], [["$y$"] + show])), a,
        "The best slope satisfies $\\sum xy=w\\sum x^2$. Only $a$ is unknown.",
        "**Condition.** $\\sum xy=w\\sum x^2$. **Right side.** $%d\\cdot%d=%d$. **Left side.** $%d+%sa$. **Solve.** $a=\\tfrac{%d-%d}{%d}=\\mathbf{%s}$." % (
            w, sq, w * sq, known, "" if xs_[i] == 1 else xs_[i], w * sq, known, xs_[i], float(a) if a.denominator > 1 else fr(a)))


@q("MCQ", "New · like P1", ((1, 2, 4), (3, 3, 6)), ((1, 1, 3), (2, 5, 4)))
def not_mean_ratio(xs_, ys):
    a, b, ta, tb = sums(xs_, ys)
    alts = [a / b, F(sum(ys), sum(xs_)), sum(F(y, x) for x, y in zip(xs_, ys)) / 3, b / a]
    return ("""The model $y=wx$ is fitted by least squares to the data in the table. What is the best slope $w$?

%s""" % pts(xs_, ys), [("$%s$" % fr(v, 1), i == 0) for i, v in enumerate(alts)],
        "It is **not** the mean of the ratios $y/x$, and not $\\sum y/\\sum x$ either.",
        "**Two sums.** %s and %s. **Divide.** $w=%s$. <1> is $\\sum y/\\sum x$, <2> is the mean of the three ratios $y/x$, and <3> is the fraction upside down. Points with a large $x$ count more, because $xy$ and $x^2$ grow with $x$." % (ta, tb, fr(a / b)))


@q("NAT", "New · like P2", ((1, 3), (2, 1)), ((1, 2), (3, 1)))
def smallest_sse(xs_, ys):
    a, b, ta, tb = sums(xs_, ys)
    w = a / b
    e = sum((F(y) - w * x) ** 2 for x, y in zip(xs_, ys))
    yy = dot(ys, ys)
    assert e == yy - a * a / b
    return ("The model $y=wx$ is fitted by least squares to the points $(%d,%d)$ and $(%d,%d)$. The **smallest value** of the sum of squared errors is ______ (answer to one decimal place)." % (xs_[0], ys[0], xs_[1], ys[1]), e,
        "First find $w$, then the two residuals, then square and add.",
        "**Slope.** $w=\\tfrac{%s}{%s}=%s$. **Residuals.** %s. **Squares.** $%s=\\mathbf{%s}$. **Short check.** $\\sum y^2-\\tfrac{(\\sum xy)^2}{\\sum x^2}=%s-\\tfrac{%s}{%s}$, the same value." % (
            fr(a), fr(b), "%g" % w, " and ".join("$%d-%g\\cdot%d=%g$" % (y, w, x, round(float(y - w * x), 4)) for x, y in zip(xs_, ys)),
            "+".join("%g" % round(float((y - w * x) ** 2), 4) for x, y in zip(xs_, ys)), "%g" % e, fr(yy), fr(a * a), fr(b)))


@q("MSQ", "New · like P3", ((1, 2, 2), (4, 1, 3)), ((1, 1, 2), (5, 1, 0)))
def residual_facts(xs_, ys):
    a, b, ta, tb = sums(xs_, ys)
    w = a / b
    r = [y - w * x for x, y in zip(xs_, ys)]
    wd = dot([2 * x for x in xs_], ys) / dot([2 * x for x in xs_], [2 * x for x in xs_])
    lin_ = "+".join("%sr_%d" % ("" if x == 1 else x, i + 1) for i, x in enumerate(xs_))
    return ("The model $y=wx$ is fitted by least squares to the points $%s$, and $r_1,r_2,r_3$ are the residuals $y-wx$. Which of the following statements is/are correct?" % ",\\ ".join("(%d,%d)" % p for p in zip(xs_, ys)), [
        ("$%s=0$" % lin_, dot(xs_, r) == 0), ("$r_1+r_2+r_3=0$", sum(r) == 0),
        ("The point $(0,%d)$, added to the data, changes $w$" % 7, False), ("If every $y$ value is doubled, $w$ is doubled", True)],
        "Which rule do the residuals obey: $\\sum r=0$ or $\\sum xr=0$? There is no intercept here.",
        "**Slope.** $w=\\tfrac{%s}{%s}=%s$. **Residuals.** $%s$. **Weighted with $x$** they add up to 0: <0> is true. That is where the formula for $w$ comes from. **Without weights** the sum is $%s$: <1> is false. "
        "**A point with $x=0$** adds nothing to $\\sum xy$ and $\\sum x^2$: <2> is false. **Doubled $y$** doubles only $\\sum xy$: <3> is true." % (fr(a), fr(b), fr(w), ",\\ ".join(fr(v) for v in r), fr(sum(r))))


@q("MCQ", "New · like P4", (3,), (5,))
def scale_both(k):
    x, y = (1, 2, 3), (2, 3, 7)
    w = dot(x, y) / dot(x, x)
    X, Y = [k * t for t in x], [t for t in y]
    w2 = dot(X, Y) / dot(X, X)
    return ("The model $y=wx$ is fitted by least squares to $n$ points, not all with $x=0$, and the best slope is $w$. Then every $x$ is replaced by $%dx$, and the $y$ values stay. What is the new best slope?" % k, [
        ("$\\dfrac{w}{%d}$" % k, w2 == w / k), ("$%dw$" % k, w2 == k * w), ("$\\dfrac{w}{%d}$" % (k * k), w2 == w / k / k), ("$w$", w2 == w)],
        "How does $\\sum xy$ change, and how does $\\sum x^2$ change?",
        "**Top.** $\\sum(%dx)y=%d\\sum xy$. **Bottom.** $\\sum(%dx)^2=%d\\sum x^2$. **Divide.** $\\tfrac{%d}{%d}w=\\tfrac{w}{%d}$. **Picture.** The points move %d times as far to the right at the same height, so the line is flatter. <2> squares only the bottom." % (k, k, k, k * k, k, k * k, k, k))
