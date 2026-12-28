"""Part C: set S1 (one recall item for each Week 4 reading) and set S2 (keep-alive items of Weeks 1 to 3)."""
from engine import q
from lib import *


@q("NAT", "S1.1 · 4.4", ((1, 2), (2, 3)), ((1, 3), (1, 6)))
def s_slope(x, y):
    a, b = dot(x, y), dot(x, x)
    return ("The model $y=wx$ is fitted by least squares to the points $(%d,%d)$ and $(%d,%d)$. The best slope is $w=$ ______ (answer to one decimal place)." % (x[0], y[0], x[1], y[1]), a / b,
        "Two sums: $\\sum xy$ and $\\sum x^2$.", "**Two sums.** $\\sum xy=%s$ and $\\sum x^2=%s$. **Divide.** $w=\\mathbf{%g}$." % (fr(a), fr(b), a / b))


@q("MCQ", "S1.2 · 1.2", ("bubble",), ("selection",))
def s_one_pass(w):
    o = [("The largest key stands at the end", w == "bubble"), ("The smallest key stands at the front", w == "selection"), ("The first two keys are in order among themselves, and nothing else is certain", False), ("Nothing is certain", False)]
    return ("What is certain after **one** pass of %s on any list?" % ("bubble sort from left to right" if w == "bubble" else "selection sort that swaps the smallest key to the front"), o,
        "Follow the largest key, and follow the smallest key.",
        "**Bubble sort** pushes the larger of two neighbours to the right, so the largest key rides to the end. **Selection sort** looks for the smallest key and swaps it to the front. **Insertion sort** is the one that orders the first two keys.")


@q("NAT", "S1.3 · 3.1", (90, 5), (80, 4))
def s_fold(n, k):
    return ("%d-fold cross-validation is run on %d training samples. Each split trains the model on ______ samples." % (k, n), n - n // k,
        "One part judges, the others train.", "**One part** has $%d/%d=%d$ samples. **The others train:** $%d-%d=\\mathbf{%d}$." % (n, k, n // k, n, n // k, n - n // k))


@q("NAT", "S1.4 · 2.4", ((2, 5, 3), "largest"), ((7, 4, 6), "smallest"))
def s_diag(d, w):
    v = max(d) if w == "largest" else min(d)
    A = [[d[i] if i == j else 0 for j in range(3)] for i in range(3)]
    return ("Let $A=%s$. The %s value of $x^TAx$ over all unit vectors $x\\in\\mathbb{R}^3$ is ______ ." % (mat(A), w), v,
        "$x^TAx=%s$ with $x_1^2+x_2^2+x_3^2=1$." % "+".join("%dx_%d^2" % (c, i + 1) for i, c in enumerate(d)),
        "**A weighted mean.** The weights $x_1^2,x_2^2,x_3^2$ add up to 1, so $x^TAx$ is a weighted mean of %d, %d and %d. **%s.** Put all the weight on $\\mathbf{%d}$: the %s eigenvalue." % (d + (w[0].upper() + w[1:], v, w)))


@q("MCQ", "S1.5 · 1.1", ("all",), ("some",))
def s_empty(w):
    o = [("Every tuple of $R$", w == "all"), ("No tuple", w == "some"), ("Only the tuples of $R$ that contain NULL", False), ("The query is not allowed", False)]
    f = "\\forall s\\in S\\,(s[A]=t[A])" if w == "all" else "\\exists s\\in S\\,(s[A]=t[A])"
    return ("$S$ is **empty** and $R$ has 5 tuples. What does $\\{t\\mid t\\in R\\wedge%s\\}$ return?" % f, o,
        "“For all” needs no counterexample. “There is” needs a witness.",
        "**For all:** a tuple fails only through a counterexample in $S$, and an empty $S$ has none, so every tuple stays. **There is:** a tuple needs a witness in $S$, and an empty $S$ has none, so no tuple stays. Here the sign is $\\%s$." % ("forall" if w == "all" else "exists"))


@q("NAT", "S1.6 · 4.2", (3, 5), (4, 4))
def s_stars(n, s):
    c = len(solutions(n, s))
    return ("The number of **non-negative** integer solutions of $%s=%d$ is ______ ." % ("+".join("x_%d" % (i + 1) for i in range(n)), s), c,
        "Stars and bars: %d stars and %d bars." % (s, n - 1), "**Places.** %d stars and %d bars stand in %d places. **Choose the bars.** $\\binom{%d}{%d}=\\mathbf{%d}$." % (s, n - 1, s + n - 1, s + n - 1, n - 1, c))


@q("NAT", "S1.7 · 3.3", ("+",), ("-",))
def s_origin(op):
    v = F(1, 2) + (F(1, 4) if op == "+" else -F(1, 4))
    return ("Let $f(x)=\\dfrac{1}{1+e^{-x}}$. The value of $f(0)%sf'(0)$ is ______ ." % op, v,
        "$f(0)=\\tfrac1{1+1}$, and $f'=f(1-f)$.", "**Height.** $f(0)=\\tfrac12$. **Slope.** $f'(0)=\\tfrac12\\cdot\\tfrac12=\\tfrac14$. **Together.** $0.5%s0.25=\\mathbf{%s}$." % (op, float(v)))


@q("NAT", "S1.8 · 2.1", (4, 0, 3), (6, 1, 4))
def s_parabola(k, a, b):
    f = lambda x: x * x - k * x
    c = {a: f(a), k // 2: f(k // 2), b: f(b)}
    return ("The absolute **maximum** value of $f(x)=x^2-%dx$ on $[%d,%d]$ is ______ ." % (k, a, b), max(c.values()),
        "The parabola opens upwards. Can its flat point be the maximum?",
        "**Candidates.** %s. **Largest.** $\\mathbf{%d}$. The flat point $x=%d$ is the minimum, so the maximum is at an end." % (", ".join("$f(%d)=%d$" % t for t in c.items()), max(c.values()), k // 2))


@q("NAT", "S1.9 · 4.1", (100,), (60,))
def s_search(n):
    m = max(bs_absent(n))
    ch = [n]
    while ch[-1] > 1:
        ch.append(ch[-1] // 2)
    return ("The largest number of three-way comparisons that binary search makes in a sorted array of %d keys is ______ ." % n, m,
        "Halve and round down until 1 is left. Count the numbers in the chain.", "**Chain.** $%s$. **Length.** $\\mathbf{%d}$, one comparison for each number." % ("\\to".join(map(str, ch)), m))


@q("MCQ", "S1.10 · 1.3", ([2, 2, 5],), ([-1, 3, 3],))
def s_double(rt):
    dp = from_roots(rt)
    d = max(set(rt), key=rt.count)
    s = [r for r in rt if r != d][0]
    return ("$f'(x)=%s$. Where does $f$ have a local extreme value?" % factors(rt), [
        ("Only at $x=%d$, a local minimum" % s, True), ("Only at $x=%d$, a local maximum" % s, False), ("At $x=%d$ and at $x=%d$" % (min(d, s), max(d, s)), False), ("Only at $x=%d$" % d, False)],
        "Which factor changes its sign, and which does not?", "**The square** $%s$ never changes its sign: nothing at $%d$. **The single factor** $%s$ goes from $-$ to $+$ at $%d$: a local minimum." % (factors([d, d]), d, factors([s]), s))


@q("NAT", "S1.11 · 3.4", (6, 4, 3), (5, 5, 2))
def s_rank(m, n, r):
    return ("$X$ is a $%d\\times%d$ matrix of rank %d. The number of zero eigenvalues of $X^TX$, counted with multiplicity, is ______ ." % (m, n, r), n - r,
        "Which size has $X^TX$, and which rank?", "**Size.** $X^TX$ is $%d\\times%d$. **Rank.** The same as that of $X$: %d. **Zero eigenvalues.** $%d-%d=\\mathbf{%d}$, because $X^TX$ is symmetric." % (n, n, r, n, r, n - r))


@q("NAT", "S1.12 · 2.2", ([4, 3, 2, 1],), ([5, 1, 2, 3, 4],))
def s_inversions(a):
    return ("The number of swaps of neighbours that insertion sort makes on $%s$ is ______ ." % lst(a), inversions(a),
        "Count the pairs that stand in the wrong order.", "**Swaps = inversions.** %s. **Count.** $\\mathbf{%d}$." % (
            "All $\\tfrac{4\\cdot3}2$ pairs are in the wrong order" if a == [4, 3, 2, 1] else "Only the pairs with the 5 are in the wrong order", inversions(a)))


@q("MCQ", "S1.13 · 4.3", ("MAX",), ("MIN",))
def s_rule(w):
    o = [("As soon as its value is $\\ge\\beta$", w == "MAX"), ("As soon as its value is $\\le\\alpha$", w == "MIN"), ("As soon as one leaf was read", False), ("Never, only the root prunes", False)]
    return ("When may alpha-beta pruning stop reading the children of a **%s** node?" % w, o,
        "What can the value of a %s node still do when more children come?" % w,
        "**A MAX node** can only grow. Once it reaches $\\beta$, the MIN node above will not choose it. **A MIN node** can only shrink. Once it falls to $\\alpha$, the MAX node above will not choose it.")


@q("NAT", "S1.14 · 1.4", (6,), (11,))
def s_trace(n):
    return ("The trace of $I_{%d}-\\tfrac1{%d}\\mathbf{1}\\mathbf{1}^T$ is ______ ." % (n, n), trace(center(n)), "What stands in each place of the diagonal?",
        "**Diagonal.** Each entry is $1-\\tfrac1{%d}$. **Add.** $%d\\left(1-\\tfrac1{%d}\\right)=\\mathbf{%d}$." % (n, n, n, n - 1))


@q("MCQ", "S1.15 · 3.2", ("a",), ("b",))
def s_binding(w):
    x = ("p", "q", "r") if w == "a" else ("r", "p", "q")
    a, b, c = x
    if w == "a":
        t, r0, r1 = "%s AND %s OR %s" % x, "(%s AND %s) OR %s" % x, "%s AND (%s OR %s)" % x
    else:
        t, r0, r1 = "%s OR %s AND %s" % x, "%s OR (%s AND %s)" % x, "(%s OR %s) AND %s" % x
    return ("How does SQL read the condition `%s`?" % t, [("`%s`" % r0, True), ("`%s`" % r1, False), ("From left to right, whatever the words are", False), ("It is an error without brackets", False)],
        "Which of the two words binds more strongly?", "**AND binds before OR,** as multiplication comes before addition. **So** `%s` means `%s`. For the other meaning you must write the brackets." % (t, r0))


@q("NAT", "S1.16 · 2.3", (5,), (8,))
def s_odd(n):
    o = (n + 1) // 2
    c = sum(1 for s in subsets(n) if s and all(x % 2 for x in s))
    return ("The number of **non-empty** subsets of $\\{1,2,\\dots,%d\\}$ with an **odd** product is ______ ." % n, c, "Which numbers may be used? And is the empty set counted?",
        "**Only odd numbers:** %d of them. **Choices.** $2^{%d}=%d$, without the empty set $\\mathbf{%d}$." % (o, o, 2 ** o, c))


# ================================================================ S2
@q("NAT", "S2.1 · Projection", ((1, 1), (2, 6), 1), ((1, 2), (5, 5), 2))
def k_projection(a, b, k):
    c = dot(a, b) / dot(a, a)
    return ("The projection of $b=(%d,%d)$ onto the line through $a=(%d,%d)$ is $p=(p_1,p_2)$. Then $p_%d=$ ______ ." % (b + a + (k,)), c * a[k - 1],
        "$p=\\dfrac{a^Tb}{a^Ta}\\,a$. Which vector stands in the denominator?",
        "**Dot products.** $a^Tb=%s$, $a^Ta=%s$. **Number in front.** $%s$. **Times $a$.** $p=(%s,%s)$, so $p_%d=\\mathbf{%s}$." % (fr(dot(a, b)), fr(dot(a, a)), fr(c), fr(c * a[0]), fr(c * a[1]), k, fr(c * a[k - 1])))


@q("NAT", "S2.2 · Bayes", (2, 90, 10), (1, 80, 5))
def k_bayes(p, s, f):
    a, b = F(p, 100) * F(s, 100), F(100 - p, 100) * F(f, 100)
    v = float(a / (a + b))
    return ("A disease affects %d%% of the people. A test is positive for %d%% of the sick and for %d%% of the healthy. A person tests positive. The probability that the person is sick is ______ (a number between 0 and 1, rounded off to two decimal places)." % (p, s, f),
        ("%.2f" % v, "%.3f" % (round(v, 2) - .005), "%.3f" % (round(v, 2) + .005)),
        "Take 10 000 people. How many of them are sick and positive, and how many are healthy and positive?",
        "**10 000 people.** Sick and positive: %d. Healthy and positive: %d. **Divide.** $\\tfrac{%d}{%d+%d}\\approx\\mathbf{%.2f}$. The answer is a part of 1, not a percentage." % (a * 10000, b * 10000, a * 10000, a * 10000, b * 10000, v))


@q("MCQ", "S2.3 · Normal forms", ("order", "item", "price", "qty"), ("student", "course", "teacher", "grade"))
def k_partial(a, b, c, d):
    return ("$R(%s,%s,%s,%s)$ has the only key $\\{%s,%s\\}$, and $%s\\to %s$ also holds. Which normal form does $R$ fail first?" % (a, b, c, d, a, b, b, c), [
        ("2NF, because of a partial dependency", True), ("3NF, but it is in 2NF", False), ("BCNF, but it is in 3NF", False), ("None: it is in BCNF", False)],
        "Does $%s$ depend on the whole key or on a part of it?" % c,
        "**Part of the key.** $%s$ alone decides $%s$, and $%s$ is in no key. **So** a non-key attribute depends on a part of the key: $R$ is not in 2NF, and so it cannot be in 3NF or BCNF either." % (b, c, c))


@q("MCQ", "S2.4 · A* search", ((3, 6), (6, 2), (1, 10)), ((5, 5), (2, 7), (8, 3)))
def k_astar(x, y, z):
    f = [sum(x), sum(y), sum(z)]
    m = min(f)
    return ("An A* frontier holds $X$ ($g=%d$, $h=%d$), $Y$ ($g=%d$, $h=%d$) and $Z$ ($g=%d$, $h=%d$). Which node is removed first?" % (x + y + z), [
        ("$X$", f[0] == m), ("$Y$", f[1] == m), ("$Z$", f[2] == m), ("The node with the smallest $h$, whatever $g$ is", False)],
        "A* orders by $f=g+h$.", "**Sums.** $f(X)=%d$, $f(Y)=%d$, $f(Z)=%d$. **Smallest first.** $%s$. Only greedy search looks at $h$ alone." % (*f, "XYZ"[f.index(m)]))


@q("NAT", "S2.5 · Entropy", ((2, 4, 8, 8),), ((4, 4, 4, 8, 8),))
def k_entropy(d):
    h = sum(F(1, x) * int(log(x, 2)) for x in d)
    return ("A variable takes its values with the probabilities $%s$. Its entropy in bits is ______ ." % ",".join("\\tfrac1%d" % x for x in d), h,
        "$H=\\sum p\\lg\\tfrac1p$: each value costs $\\lg\\tfrac1p$ bits.", "**Bits for each value.** $%s$. **Weighted sum.** $%s=\\mathbf{%s}$." % (
            ",\\ ".join(str(int(log(x, 2))) for x in d), "+".join("\\tfrac1%d\\cdot%d" % (x, int(log(x, 2))) for x in d), float(h)))


@q("NAT", "S2.6 · Smooth join", (3, 1), (2, 2))
def k_join(p, c):
    a = p * c ** (p - 1)
    b = c ** p - a * c
    return ("$f(x)=x^{%d}$ for $x\\le%d$ and $f(x)=ax+b$ for $x>%d$. If $f$ is differentiable at $x=%d$, then $b=$ ______ ." % (p, c, c, c), b,
        "Two conditions at $x=%d$: equal slopes and equal values." % c, "**Equal slopes.** $a=%d\\cdot%d^{%d}=%d$. **Equal values.** $%d\\cdot%d+b=%d$. **So** $b=\\mathbf{%d}$." % (p, c, p - 1, a, a, c, c ** p, b))


@q("NAT", "S2.7 · At least one", (2, 6), (3, 4))
def k_at_least(n, s):
    v = 1 - F(s - 1, s) ** n
    return ("A fair die with %d sides is thrown %d times. The probability of at least one 1 is ______ (rounded off to two decimal places)." % (s, n), ("%.2f" % float(v), "%.3f" % (round(float(v), 2) - .005), "%.3f" % (round(float(v), 2) + .005)),
        "The opposite is “no 1 at all”.", "**No 1.** $\\left(\\tfrac{%d}{%d}\\right)^{%d}=%s$. **Subtract.** $1-%s=%s\\approx\\mathbf{%.2f}$." % (s - 1, s, n, fr(1 - v), fr(1 - v), fr(v), float(v)))


@q("MCQ", "S2.8 · Correlation", (-3, 5), (2, -7))
def k_corr(a, b):
    line = "%dX%+d" % (a, b)
    return ("$X$ is a random variable with a positive variance and $Y=%s$. What is the correlation of $X$ and $Y$?" % line, [
        ("$%d$" % (1 if a > 0 else -1), True), ("$%d$" % (-1 if a > 0 else 1), False), ("$%d$" % a, False), ("It depends on the variance of $X$", False)],
        "Correlation has no unit. What is left of the slope $%d$?" % a,
        "**Covariance.** $%d\\,\\mathrm{Var}(X)$. **Standard deviations.** $\\sigma_Y=%d\\,\\sigma_X$. **Divide.** Only the sign of the slope is left: $%d$. The number %+d moves $Y$ and changes nothing." % (a, abs(a), 1 if a > 0 else -1, b))
