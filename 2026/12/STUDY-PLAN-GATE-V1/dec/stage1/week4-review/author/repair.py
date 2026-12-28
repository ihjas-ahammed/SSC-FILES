"""Part B: the ideas that were wrong in the Week 3 practice paper."""
from engine import q
from itertools import permutations
from lib import *


# ================================================================ B1 sets, selections and joins
@q("MCQ", "New · like Q8", ("no", "Driver", "Guard"), ("every", "Pilot", "Member"))
def set_test(what, P, R):
    X, Y = "\\Pi_{name}(%s)" % P, "\\Pi_{name}(%s)" % R
    o = [("$%s\\cap %s=\\phi$" % (X, Y), what == "no"), ("$%s\\setminus %s=\\phi$" % (X, Y), what == "every"),
         ("$%s\\cup %s=\\phi$" % (X, Y), False), ("$%s\\setminus %s=\\phi$" % (Y, X), False)]
    say = "**no name appears in both** $%s$ and $%s$" % (P, R) if what == "no" else "**every name in** $%s$ **also appears in** $%s$" % (P, R)
    return ("Both relations have the attribute $name$. Which condition says that %s?" % say, o,
        "Draw two circles. Which part of the picture must be empty?",
        "**Name the empty part.** " + ("“In both” is the part where the circles overlap, so the intersection is empty: <0>. <1> says something else: every name of $%s$ is also in $%s$." % (P, R) if what == "no" else
        "“In $%s$ but not in $%s$” is the part that must be empty, so the difference is empty: <1>. <0> would mean that they share no name at all." % (P, R)) + " <3> turns the difference round, and <2> is true only when both are empty.")


@q("NAT", "New · like Q26", (((1, 5, "x"), (2, 9, "y"), (3, 7, "x"), (4, 2, "y"), (5, 9, "x"), (6, 1, "z")), 6, "x"),
   (((1, 3, "u"), (2, 8, "v"), (3, 8, "u"), (4, 6, "w"), (5, 1, "v"), (6, 2, "w")), 5, "u"))
def select_or(rows, k, c):
    a = [r[0] for r in rows if r[1] > k]
    b = [r[0] for r in rows if r[2] == c]
    u = sorted(set(a) | set(b))
    return ("""%s

The number of tuples in $\\sigma_{B>%d\\,\\vee\\,C=%s}(r)$ is ______ .""" % (table("r", "A B C", rows), k, c), len(u),
        "$\\vee$ keeps a row when at least one of the two conditions holds. A row that meets both is kept once.",
        "**First condition.** Rows %s. **Second condition.** Rows %s. **Union, not intersection.** $\\sigma_{p\\vee q}(r)=\\sigma_p(r)\\cup\\sigma_q(r)$: rows %s. **Count.** **%d**. The intersection would belong to $\\wedge$ and has %d." % (
            ", ".join(map(str, a)), ", ".join(map(str, b)), ", ".join(map(str, u)), len(u), len(set(a) & set(b))))


@q("MCQ", "New · like Q27", (60, 8), (45, 12))
def join_with_key(n, m):
    return ("$r(A,B)$ has %d rows and $s(B,C)$ has %d rows. $B$ is the primary key of $s$, and $r.B$ is a foreign key to $s$ without empty values. How many rows has $r\\bowtie s$?" % (n, m), [
        ("Exactly %d" % n, True), ("Exactly %d" % m, False), ("At most %d, but the exact number is open" % (n * m), False), ("Exactly %d" % (n + m), False)],
        "Take one row of $r$. How many partners can it find, and how many must it find?",
        "**At most one partner.** $B$ is a key of $s$. **At least one partner.** The foreign key says that the value exists in $s$. **So** every row of $r$ gives exactly one joined row: %d. Rows of $s$ without a partner add nothing." % n)


@q("NAT", "New · like Q55", (((1, "a", 5), (1, "b", 6), (2, "a", 7)), ((1, "a", "p"), (1, "a", "q"), (2, "b", "r"), (2, "a", "s"))),
   (((3, "k", 1), (4, "k", 2), (4, "m", 3)), ((3, "k", "u"), (4, "k", "v"), (4, "k", "w"), (4, "m", "x"))))
def two_shared(R, S):
    n = sum(1 for r in R for s in S if r[:2] == s[:2])
    one = sum(1 for r in R for s in S if r[0] == s[0])
    return ("""%s

%s

The number of tuples in $r\\bowtie s$ is ______ .""" % (table("r", "A B C", R), table("s", "A B D", S)), n,
        "Which columns do the two tables share? All of them must agree at once.",
        "**Shared columns.** $A$ **and** $B$. **Go through $r$.** %s. **Add.** **%d**. Comparing only $A$ would give %d." % (
            ", ".join("(%s, %s) finds %d" % (r[0], r[1], sum(1 for s in S if s[:2] == r[:2])) for r in R), n, one))


@q("NAT", "New · like Q45", ((("Ann", "x"), ("Ann", "y"), ("Bob", "x"), ("Cid", "y"), ("Bob", "y")), "empty"),
   ((("Eva", "p"), ("Fay", "q"), ("Eva", "q"), ("Gus", "p"), ("Hari", "r")), "empty"))
def divide_by_empty(rows, _):
    n = len({r[0] for r in rows})
    return ("""%s

$s(skill)$ has **no** rows. The number of tuples in $r\\div s$ is ______ .""" % table("r", "name skill", rows), n,
        "Division asks: which names have **every** skill of $s$? Which name can fail when $s$ has no skill?",
        "**The question of division.** Which names of $r$ stand with every skill in $s$? **Nothing to miss.** $s$ is empty, so no name can fail. **Answer.** All names of $r$: %s. That is **%d**. It is the same reason why a rule “for every partner” holds for a row without a partner." % (", ".join(sorted({r[0] for r in rows})), n))


# ================================================================ B2 attributes and foreign keys
@q("MCQ", "New · like Q6", ("age", "phone numbers", "home address (street, city, PIN)", "date of birth"), ("years of service", "skills", "name (first, middle, last)", "joining date"))
def attribute_kinds(der, mul, com, base):
    say = lambda a, b, c: "%s: derived; %s: multivalued; %s: composite" % (a, b, c)
    short = lambda t: t.split(" (")[0]
    d, m, c = short(der), short(mul), short(com)
    return ("An employee has the attributes %s (computed from the %s), %s (any number of them) and %s. Which description is right?" % (der, base, mul, com), [
        (say(d, m, c), True), (say(m, d, c), False), (say(d, c, m), False), (say(c, m, d), False)],
        "Three questions: can it be computed? Can there be several values? Does it have parts?",
        "**Computed** from the %s: %s is **derived**. **Several values** for one employee: %s is **multivalued**. **Parts** with their own names: %s is **composite**. Composite means parts of one value, multivalued means several values." % (base, d, m, c))


@q("NAT", "New · like Q37", (((1, None), (2, 1), (3, 1), (4, 2), (5, 4), (6, 3), (7, None)), 2), (((1, None), (2, 1), (3, 2), (4, 2), (5, 3), (6, 1), (7, 6)), 2))
def cascade_count(rows, d):
    gone = {d}
    while True:
        more = {a for a, b in rows if b in gone} | gone
        if more == gone:
            break
        gone = more
    return ("""%s

$mgr$ is a foreign key that references the primary key $id$ of the same table, with **ON DELETE CASCADE**. The row with $id=%d$ is deleted. The number of rows that are left is ______ .""" % (table("staff", "id mgr", rows), d), len(rows) - len(gone),
        "Delete the row, then every row that points to it, then every row that points to those.",
        "**Follow the chain.** Deleted are %s. **Stop** when nobody points to a deleted row any more. **Left.** $%d-%d=\\mathbf{%d}$ rows. Cascade goes from the referenced row to the rows that point to it, never upwards." % (
            ", ".join(map(str, sorted(gone))), len(rows), len(gone), len(rows) - len(gone)))


@q("MSQ", "New · like Q38", ("Orders", "Customer", "cid", 3), ("Loan", "Book", "bid", 5))
def rejected_changes(S, R, k, v):
    return ("$%s.%s$ is a foreign key to the primary key $%s$ of $%s$. There is **no** ON DELETE clause and no ON UPDATE clause. Rows of $%s$ with $%s=%d$ exist. Which of the following changes is/are **rejected**?" % (S, k, k, R, S, k, v), [
        ("Deleting the row $%s=%d$ from $%s$" % (k, v, R), True), ("Deleting all rows with $%s=%d$ from $%s$" % (k, v, S), False),
        ("Inserting a row into $%s$ with a value of $%s$ that is not in $%s$" % (S, k, R), True), ("Inserting a row into $%s$ with a new value of $%s$" % (R, k), False)],
        "The rule is $\\Pi_{%s}(%s)\\subseteq\\Pi_{%s}(%s)$. Which changes can break it?" % (k, S, k, R),
        "**The rule.** Every $%s$ in $%s$ must exist in $%s$. **It breaks** when the right side loses a value that is in use, <0>, or when the left side gets a value that does not exist, <2>. **It cannot break** when the left side shrinks, <1>, or the right side grows, <3>." % (k, S, R))


# ================================================================ B3 slopes, corners and flat points
@q("MCQ", "New · like Q11", (2,), (1,))
def wild_sine(n):
    f = "x^{2}\\sin\\frac1x" if n == 2 else "x\\sin\\frac1x"
    return ("Let $f(x)=%s$ for $x\\ne0$ and $f(0)=0$. What is true at $x=0$?" % f, [
        ("$f$ is differentiable and $f'(0)=0$", n == 2), ("$f$ is continuous but not differentiable", n == 1),
        ("$f$ is not continuous", False), ("$f$ is differentiable and $f'(0)=1$", False)],
        "Use the definition: look at $\\dfrac{f(h)-f(0)}{h}$, and not at the formula for $f'(x)$.",
        "**Definition.** $\\tfrac{f(h)-0}{h}=%s$. " % ("h\\sin\\tfrac1h" if n == 2 else "\\sin\\tfrac1h") + ("**Squeeze.** Its size is at most $|h|$, so it goes to 0. **So** $f'(0)=0$. The formula $2x\\sin\\tfrac1x-\\cos\\tfrac1x$ has no limit at 0, but it holds only for $x\\ne0$." if n == 2 else
        "**No limit.** $\\sin\\tfrac1h$ swings between $-1$ and $1$ for ever. **Continuous** all the same: $|x\\sin\\tfrac1x|\\le|x|\\to0$. One factor $x$ less, and the slope is lost."))


@q("NAT", "New · like Q12", (6, 4, "sin", "cos"), (5, 2, "cos", "sin"))
def bounded_waves(a, b, s, c):
    return ("$\\displaystyle\\lim_{x\\to\\infty}\\frac{%dx+\\%s x}{%dx-\\%s x}=$ ______ (answer to one decimal place)." % (a, s, b, c), F(a, b),
        "$\\sin x$ and $\\cos x$ stay between $-1$ and $1$. Divide the top and the bottom by $x$.",
        "**Divide by $x$.** $\\dfrac{%d+\\frac{\\%s x}{x}}{%d-\\frac{\\%s x}{x}}$. **The waves die out.** A bounded number divided by $x$ goes to 0. **Limit.** $\\tfrac{%d}{%d}=\\mathbf{%s}$. L'Hôpital's rule does not help here: the quotient of the derivatives keeps swinging and has no limit." % (a, s, b, c, a, b, float(F(a, b))))


@q("MSQ", "New · like Q47", ("low",), ("high",))
def corners(which):
    o = [("$x\\,|x|$", lambda x: x * abs(x)), ("$|x|+x$", lambda x: abs(x) + x), ("$|x|^{2}$", lambda x: abs(x) ** 2), ("$|\\sin x|$", lambda x: abs(sig_sin(x)))] if which == "low" else [
        ("$\\cos|x|$", lambda x: cosine(abs(x))), ("$\\sin|x|$", lambda x: sig_sin(abs(x))), ("$|x|^{3}$", lambda x: abs(x) ** 3), ("$|x|-x^{2}$", lambda x: abs(x) - x * x)]
    h = 1e-6
    ok = [abs((f(h) - f(0)) / h - (f(0) - f(-h)) / h) < 1e-3 for _, f in o]
    return ("Which of the following functions is/are differentiable at $x=0$?", [(t, k) for (t, _), k in zip(o, ok)],
        "Write each function without $|\\cdot|$ for $x>0$ and for $x<0$. Compare the two slopes at 0.",
        "**Slope from the right and from the left.** " + ("<0> is $x^2$ and $-x^2$: slopes 0 and 0. <1> is $2x$ and $0$: slopes 2 and 0. <2> is $x^2$ on both sides: 0 and 0. <3> is close to $x$ and $-x$: slopes 1 and $-1$. " if which == "low" else
        "<0> is $\\cos x$ on both sides, because the cosine is even: 0 and 0. <1> is $\\sin x$ and $-\\sin x$: slopes 1 and $-1$. <2> is $x^3$ and $-x^3$: 0 and 0. <3> has the slopes 1 and $-1$. ") +
        "**Equal slopes** mean differentiable. The sign $|\\cdot|$ alone does not decide it.")


def sig_sin(x):
    from math import sin
    return sin(x)


def cosine(x):
    from math import cos
    return cos(x)


@q("MCQ", "New · like Q60", (3,), (2,))
def hump(k):
    f = lambda x: x * exp(-x / k)
    assert all(f(x / 10) <= f(k) + 1e-12 for x in range(-50, 200))
    return ("Let $f(x)=x\\,e^{-x/%d}$ for $x\\in\\mathbb{R}$. Which ONE of the following is correct?" % k, [
        ("$f$ has a global maximum at $x=%d$ and no global minimum" % k, True), ("$f$ has a global maximum at $x=%d$ and a global minimum at $x=0$" % k, False),
        ("$f$ has a global maximum at $x=1$ and no global minimum", False), ("$f$ has no global maximum, since $x$ grows without end", False)],
        "Find the sign of $f'$ on both sides of its only root. What does $f$ do for $x\\to-\\infty$?",
        "**Derivative.** $f'(x)=\\left(1-\\tfrac x%d\\right)e^{-x/%d}$, and the exponential part is always positive. **Sign.** $+$ for $x<%d$ and $-$ for $x>%d$. **One sign change** on the whole line: the maximum at $%d$ is global. **Minimum.** For $x\\to-\\infty$ the function falls without end, so there is none." % (k, k, k, k, k))


@q("MSQ", "New · like Q64, Q65, Q67", ("exp",), ("quart",))
def convex_facts(which):
    if which == "exp":
        o = [("$f(x)=e^{x}$ has $f''>0$ everywhere, but no stationary point", True), ("$f(x)=e^{x}+e^{-2x}$ has exactly one stationary point, a global minimum", True),
             ("$f(x)=|x|$ is strictly convex", False), ("If $f''>0$ everywhere, then $f$ has a minimum", False)]
        s = "**$e^x$.** $f''=e^x>0$ and $f'=e^x$ is never 0: <0> is true, and it shows that <3> is false. **$e^x+e^{-2x}$.** $f'=e^x-2e^{-2x}$ is 0 only for $e^{3x}=2$, and it goes from $-$ to $+$: <1> is true. **$|x|$** is convex, but it has straight pieces, and strictly convex means no straight piece: <2> is false."
    else:
        o = [("$f(x)=x^{4}$ is strictly convex, although $f''(0)=0$", True), ("$f(x)=e^{-x}$ is strictly convex and has no minimum", True),
             ("Every convex function is differentiable", False), ("$f(x)=x^{4}-4x^{3}$ has a local extreme value at $x=0$", False)]
        s = "**$x^4$.** Its slope $4x^3$ grows strictly, so it is strictly convex: <0> is true. $f''>0$ is enough, but not needed. **$e^{-x}$.** $f''=e^{-x}>0$, and it falls towards 0 without reaching it: <1> is true. **$|x|$** is convex with a corner: <2> is false. **$x^4-4x^3$.** $f'=4x^2(x-3)$ does not change its sign at 0: <3> is false."
    return ("Which of the following statements is/are correct?", o, "Test each statement with a curve you know: $e^{x}$, $|x|$, $x^{4}$.", s)


@q("NAT", "New · like Q93", (4,), (6,))
def cosine_limit(a):
    v = F(a * a, 2)
    return ("$\\displaystyle\\lim_{x\\to0}\\frac{1-\\cos %dx}{x^{2}}=$ ______ ." % a, v,
        "$\\dfrac{1-\\cos t}{t^{2}}\\to\\dfrac12$ for $t\\to0$. Which $t$ stands here, and what must the bottom be?",
        "**Known limit.** $\\tfrac{1-\\cos t}{t^2}\\to\\tfrac12$. **Put $t=%dx$.** $\\tfrac{1-\\cos %dx}{x^2}=%d\\cdot\\tfrac{1-\\cos t}{t^2}$, because $t^2=%dx^2$. **Limit.** $%d\\cdot\\tfrac12=\\mathbf{%s}$. The factor comes in **squared**." % (a, a, a * a, a * a, a * a, fr(v)))


# ================================================================ B4 halving, iterative deepening, one list many names
@q("MCQ", "New · like Q34", ("n",), ("1",))
def halving_work(w):
    o = [("$\\Theta(n)$", w == "n"), ("$\\Theta(\\lg n)$", w == "1"), ("$\\Theta(n\\lg n)$", False), ("$\\Theta(n^2)$", False)]
    return ("$T(1)=1$ and $T(n)=T(n/2)+%s$ for $n=2,4,8,\\dots$ What is $T(n)$?" % w, o,
        "Write the work of each step under the other: first step, second step, third step.",
        ("**Unroll.** $n+\\tfrac n2+\\tfrac n4+\\dots+2+1$. **Add.** This sum stays below $2n$. **So** $T(n)=\\Theta(n)$. There are $\\lg n$ steps, but they do not all cost $n$: the first one costs more than all the rest together." if w == "n" else
         "**Unroll.** $1+1+\\dots+1$, one for each halving. **How many?** $\\lg n$ halvings lead from $n$ to 1. **So** $T(n)=\\Theta(\\lg n)$. This is binary search: constant work in each step. With the work $n$ in the first step the sum would be $\\Theta(n)$."))


@q("NAT", "New · like Q78", (3, 2), (2, 3))
def deepening_count(b, d):
    lv = [b ** i for i in range(d + 1)]
    r = [sum(lv[:i + 1]) for i in range(d + 1)]
    return ("Every node of a tree has %d children, and the only goal is the **last** node (rightmost) of depth %d. Iterative deepening runs with the limits $%s$ and tests a node when it is removed. The total number of removals up to and including the goal is ______ ." % (b, d, ",".join(map(str, range(d + 1)))), sum(r),
        "Each round starts again at the root. How many nodes has the tree down to depth 0, 1, 2, …?",
        "**Rounds.** Down to the limit $\\ell$ the tree has %s nodes for $\\ell=%s$. **The goal is last,** so the last round removes all its nodes too. **Add.** $%s=\\mathbf{%d}$." % (", ".join(map(str, r)), ",".join(map(str, range(d + 1))), "+".join(map(str, r)), sum(r)))


@q("MSQ", "New · like Q79", ("all",), ("some",))
def deepening_facts(w):
    o = [("With equal step costs it finds a goal of smallest depth", True), ("Its space need grows like $b\\cdot d$, not like $b^{d}$", True),
         ("It keeps the nodes of the earlier rounds and does not visit them again", False), ("Its time is of the same order as that of breadth-first search", True)] if w == "all" else [
        ("It visits the nodes near the root several times", True), ("It can fail to find a goal of depth $d$ in a tree of infinite depth", False),
        ("It uses about as much space as breadth-first search", False), ("With equal step costs its first goal has the smallest depth", True)]
    return ("The branching factor is $b\\ge2$ and the shallowest goal has the depth $d$. Which of the following statements about **iterative deepening** is/are correct?", o,
        "It is depth-first search with a limit, started again and again. What does it keep between the rounds?",
        ("**Rounds** go down one level at a time, so the first goal is a shallowest one: <0>. **Space** is that of one path with its siblings: <1>. **Nothing is kept** between rounds: <2> is false. **Time.** The last level dominates, so the order is $b^d$ as for breadth-first search: <3>." if w == "all" else
         "**Starting again** visits the upper levels in every round: <0>. **The limit** stops each round, so an endless branch cannot trap it: <1> is false. **Space** is that of depth-first search, $b\\cdot d$, not $b^d$: <2> is false. **Level by level,** so the first goal is a shallowest one: <3>."))


@q("MCQ", "New · like Q75", ("star",), ("comp",))
def list_alias(w):
    make_ = "a = [[0] * 2] * 3" if w == "star" else "a = [[0] * 2 for i in range(3)]"
    code = make_ + "\na[1][0] = 5\na[2] = [7, 7]\nprint(a)"
    import io
    from contextlib import redirect_stdout
    buf = io.StringIO()
    with redirect_stdout(buf):
        exec(code, {})
    out = buf.getvalue().strip()
    c = ["[[5, 0], [5, 0], [7, 7]]", "[[0, 0], [5, 0], [7, 7]]", "[[7, 7], [7, 7], [7, 7]]", "[[5, 0], [5, 0], [5, 0]]"]
    return ("""What is printed?
```python
%s
```""" % code, [("`%s`" % x, x == out) for x in c],
        "How many different inner lists does the first line make?",
        ("**One inner list.** `* 3` copies the reference, so all three places hold the **same** list. **Change it.** `a[1][0] = 5` is seen in every place. **Rebind.** `a[2] = [7, 7]` puts a new list into one place only." if w == "star" else
         "**Three inner lists.** The comprehension runs `[0] * 2` three times and makes a new list each time. **Change one.** `a[1][0] = 5` is seen only in place 1. **Rebind.** `a[2] = [7, 7]` puts a new list into place 2. With `* 3` the first two places would both show the 5."))


# ================================================================ B5 negation
@q("MCQ", "New · like Q80", ("the alarm rings", "the door is locked"), ("the server is down", "the page shows an error"))
def negate_if(p, c):
    cap = lambda t: t[0].upper() + t[1:]
    neg = {"the door is locked": "the door is not locked", "the page shows an error": "the page does not show an error",
           "the alarm rings": "the alarm does not ring", "the server is down": "the server is not down"}
    return ("What is the logical **negation** of “If %s, then %s”?" % (p, c), [
        ("%s, and %s." % (cap(p), neg[c]), True), ("If %s, then %s." % (p, neg[c]), False), ("If %s, then %s." % (neg[p], neg[c]), False), ("%s, and %s." % (cap(neg[p]), c), False)],
        "When is a promise “if … then …” broken? There is only one such case.",
        "**When is it false?** Only when the first part is true and the second is false. **So** $\\neg(p\\to q)\\equiv p\\wedge\\neg q$. The negation is an **and**, not another “if”. <1> and <2> are again “if” sentences; <1> can even be true together with the original, when the first part is false.")


@q("MCQ", "New · like Q81", ("Every", "team", "has a member who speaks Tamil"), ("Some", "shop", "sells every kind of tea"))
def negate_nested(qn, thing, rest):
    if qn == "Every":
        o = ["Some team has no member who speaks Tamil.", "No team has a member who speaks Tamil.", "Every team has a member who does not speak Tamil.", "Some team has a member who does not speak Tamil."]
        s = "**Symbols.** $\\forall t\\,\\exists m\\,S(t,m)$. **Negate step by step.** $\\exists t\\,\\forall m\\,\\neg S(t,m)$: there is a team in which nobody speaks Tamil. <1> says it of every team, which is too much. In <2> and <3> a second member may still speak Tamil."
    else:
        o = ["For every shop there is a kind of tea that it does not sell.", "No shop sells any kind of tea.", "Some shop does not sell every kind of tea.", "Every shop sells some kind of tea."]
        s = "**Symbols.** $\\exists s\\,\\forall k\\,T(s,k)$. **Negate step by step.** $\\forall s\\,\\exists k\\,\\neg T(s,k)$: each shop lacks at least one kind. <1> is too strong. <2> speaks of one shop only, and another shop could still sell all kinds. <3> does not say that anything is missing."
    return ("What is the logical **negation** of “%s %s %s.”?" % (qn, thing, rest), [(t, i == 0) for i, t in enumerate(o)],
        "Go from left to right: “every” becomes “some”, “some” becomes “every”, and the last statement is negated.", s)


@q("MSQ", "New · like Q96", ("a",), ("b",))
def equivalents(w):
    imp = lambda a, b: (not a) or b
    if w == "a":
        base, txt = (lambda p, r: imp(p, r)), "p\\to q"
        o = [("$\\neg q\\to\\neg p$", lambda p, r: imp(not r, not p)), ("$\\neg p\\vee q$", lambda p, r: (not p) or r), ("$q\\to p$", lambda p, r: imp(r, p)), ("$\\neg(p\\wedge\\neg q)$", lambda p, r: not (p and not r))]
    else:
        base, txt = (lambda p, r: not imp(p, r)), "\\neg(p\\to q)"
        o = [("$p\\wedge\\neg q$", lambda p, r: p and not r), ("$p\\to\\neg q$", lambda p, r: imp(p, not r)), ("$\\neg(\\neg p\\vee q)$", lambda p, r: not ((not p) or r)), ("$\\neg p\\to\\neg q$", lambda p, r: imp(not p, not r))]
    ok = [all(bool(f(p, r)) == bool(base(p, r)) for p in (0, 1) for r in (0, 1)) for _, f in o]
    return ("Which of the following formulas is/are logically equivalent to $%s$?" % txt, [(t, k) for (t, _), k in zip(o, ok)],
        "$p\\to q$ is false in exactly one row of the truth table. Compare the rows.",
        ("**The one false row** of $p\\to q$ is $p$ true, $q$ false. **Test the options there and elsewhere.** <0> is the contrapositive, <1> is the form with “or”, and <3> says that the false row does not occur: all three agree. <2> is the converse; it is false in another row." if w == "a" else
         "**The one true row** of $\\neg(p\\to q)$ is $p$ true, $q$ false. <0> says exactly this, and <2> is the same after De Morgan's rule. <1> is also true when $p$ is false. <3> is the inverse of $p\\to q$, not its negation."))


# ================================================================ B6 matrices and counts
@q("MCQ", "New · like Q15", (5, 2), (4, 3))
def tall_orthonormal(m, n):
    return ("$Q$ is a $%d\\times%d$ matrix with orthonormal columns. Which ONE of the following is correct?" % (m, n), [
        ("$Q^TQ=I_%d$, and $QQ^T$ is a projection matrix of rank %d" % (n, n), True), ("$QQ^T=I_%d$, and $Q^TQ$ is a projection matrix of rank %d" % (m, n), False),
        ("$Q^TQ=I_%d$ and $QQ^T=I_%d$" % (n, m), False), ("$Q^{-1}=Q^T$", False)],
        "Write the sizes. The entries of $Q^TQ$ are the dot products of the columns.",
        "**Dot products of the columns.** $Q^TQ=I_%d$. **The other order** is $%d\\times%d$ with rank %d, so it cannot be $I_%d$. **What is it?** $(QQ^T)^2=Q(Q^TQ)Q^T=QQ^T$: the projection onto the space of the columns. $Q$ is not square, so it has no inverse." % (n, m, m, n, m))


@q("NAT", "New · like Q18", ((3, 1, 5), ((F(3, 5), F(4, 5), 0), (0, 0, 1)), 1), ((2, 6, 4), ((0, F(3, 5), F(4, 5)), (1, 0, 0)), 2))
def project_on_basis(b, qs, k):
    c = [dot(b, v) for v in qs]
    p = [sum(a * v[i] for a, v in zip(c, qs)) for i in range(3)]
    sh = lambda v: "(%s)^T" % ",".join("%g" % float(x) for x in v)
    return ("$q_1=%s$ and $q_2=%s$ are orthonormal, and $b=%s$. The entry number %d of the projection of $b$ onto the plane of $q_1$ and $q_2$ is ______ (rounded off to two decimal places)." % (sh(qs[0]), sh(qs[1]), sh(b), k),
        ("%g" % float(p[k - 1]), "%.3f" % (float(p[k - 1]) - .005), "%.3f" % (float(p[k - 1]) + .005)),
        "$p=(q_1^Tb)q_1+(q_2^Tb)q_2$. With an orthonormal basis no system has to be solved.",
        "**Two dot products.** $q_1^Tb=%g$ and $q_2^Tb=%g$. **Add the parts.** $p=%g\\,q_1+%g\\,q_2=%s$. **Entry %d:** $\\mathbf{%g}$. Each basis vector works alone, because the two are perpendicular and have the length 1." % (
            float(c[0]), float(c[1]), float(c[0]), float(c[1]), sh(p), k, float(p[k - 1])))


@q("MCQ", "New · like Q87", (6, 4), (3, 5))
def how_many_solutions(m, n):
    tall = m > n
    r = min(m, n)
    return ("$A$ is a $%d\\times%d$ matrix of rank %d. How many solutions can $Ax=b$ have, for the different $b\\in\\mathbb{R}^{%d}$?" % (m, n, r, m), [
        ("None or exactly one, depending on $b$", tall), ("Exactly one for every $b$", False), ("Infinitely many for every $b$", not tall), ("None or infinitely many, depending on $b$", False)],
        "Rank = number of columns: at most one solution. Rank = number of rows: at least one solution.",
        ("**Columns.** The rank is %d, the number of columns: the columns are independent, so a solution is unique if there is one. **Rows.** The rank is less than %d, so some $b$ cannot be reached and has no solution. **Together:** none or one." % (n, m) if tall else
         "**Rows.** The rank is %d, the number of rows: every $b$ is reached. **Columns.** There are %d columns but the rank is %d, so $%d-%d=%d$ unknowns are free. **Together:** infinitely many solutions for every $b$." % (m, n, r, n, r, n - r)))


@q("NAT", "New · like Q72", (3,), (4,))
def two_dice_alike(n):
    v = 1 - prodf([F(6 - i, 6) for i in range(n)])
    return ("%s fair dice are thrown. The probability that **at least two** of them show the same number is ______ (rounded off to two decimal places)." % {3: "Three", 4: "Four"}[n],
        ("%.2f" % float(v), "%.3f" % (round(float(v), 2) - .005), "%.3f" % (round(float(v), 2) + .005)),
        "“At least two alike” is the opposite of “all different”.",
        "**All different.** $%s=%s$. **Subtract from 1.** $1-%s=%s\\approx\\mathbf{%.2f}$. Counting the cases with exactly two, exactly three and so on would take much longer." % (
            "\\cdot".join("\\tfrac%d6" % (6 - i) for i in range(n)), fr(1 - v), fr(1 - v), fr(v), float(v)))


def prodf(t):
    r = F(1)
    for x in t:
        r *= x
    return r


@q("NAT", "New · like Q90", (3, "even"), (3, "odd"))
def digits_distinct(k, w):
    ok = [p for p in permutations(range(10), k) if p[0] and (p[-1] % 2 == (0 if w == "even" else 1))]
    c = len(ok)
    if w == "even":
        s = "**Last digit 0.** Then $9\\cdot8=72$ choices for the first two. **Last digit 2, 4, 6 or 8.** 4 choices; the first digit is not 0 and not the last digit: 8 choices; the middle digit: 8 choices. $4\\cdot8\\cdot8=256$. **Add.** $72+256=\\mathbf{%d}$. The two cases are needed because 0 may stand last but not first." % c
    else:
        s = "**Last digit** 1, 3, 5, 7 or 9: 5 choices. **First digit:** not 0 and not the last digit: 8 choices. **Middle digit:** 8 choices are left. **Multiply.** $5\\cdot8\\cdot8=\\mathbf{%d}$. No separate case is needed, because 0 is not odd." % c
    return ("The number of three-digit **%s** numbers with three different digits is ______ ." % w, c, "Fill the places with the hardest rule first: the last digit, then the first digit.", s)


@q("NAT", "New · like Q95", (16, 0), (4, 4))
def fair_entropy(n, extra):
    m = n + extra
    k = int(round(log(m, 2)))
    return ("A fair die has %d equally likely sides. The entropy of one throw, in bits, is ______ ." % m, k,
        "All sides are equally likely. How many yes-no questions find the side?",
        "**Equal chances.** $H=-\\sum p\\lg p=-%d\\cdot\\tfrac1{%d}\\lg\\tfrac1{%d}=\\lg%d$. **Power of two.** $%d=2^{%d}$. **Answer.** **%d** bits: %d yes-no questions, each of which halves what is left." % (m, m, m, m, m, k, k, k))
