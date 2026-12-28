"""Part A, Day 1: witnesses, sorting passes, sign charts, the centering matrix."""
from engine import q
from lib import *


# ================================================================ 1.1 tuple relational calculus
@q("NAT", "New · like P1", ((("Ravi", "C1"), ("Sana", "C2"), ("Ravi", "C3"), ("Tomy", "C4"), ("Uma", "C3")),
                            (("C1", "Maths"), ("C2", "Physics"), ("C3", "Maths"), ("C4", "Chemistry")), "Maths"),
   ((("Asha", "C2"), ("Asha", "C4"), ("Biju", "C1"), ("Cyra", "C2"), ("Dona", "C4"), ("Eby", "C3")),
    (("C1", "Maths"), ("C2", "Physics"), ("C3", "Maths"), ("C4", "Physics")), "Physics"))
def witness_names(en, co, d):
    dept = dict(co)
    keep = sorted({n for n, c in en if dept[c] == d})
    drop = sorted({n for n, _ in en} - set(keep))
    two = [n for n in keep if sum(1 for m, c in en if m == n and dept[c] == d) > 1]
    return ("""%s

%s

The query
$$\\{t\\mid\\exists e\\in enrol\\,(t[name]=e[name]\\wedge\\exists c\\in course\\,(c[cid]=e[cid]\\wedge c[dept]=\\text{%s}))\\}$$
returns tuples on the single attribute $name$. The number of tuples returned is ______ .""" % (
        table("enrol", "name cid", en), table("course", "cid dept", co), d), len(keep),
        "Go through the names, not through the rows of $enrol$. For each name ask: is there one row that proves it?",
        "**Free variable.** Only $t$ is free, so an answer is a name. **One witness for each name.** %s have an $enrol$ row whose course is in %s. %s have none. "
        "**Count each name once.** %s two witnesses and is still one tuple. The result has **%d** tuples." % (
            ", ".join(keep), d, ", ".join(drop), " and ".join(two) + (" has" if len(two) == 1 else " have each"), len(keep)))


@q("MCQ", "New · like P2", ("Supplier(sid, city)", "Supply(sid, part, price)", "Supplier", "Supply", "sid", "price", 100, "the $Supplier$ tuples of the suppliers that ask **more than 100 for at least one** part"),
   ("Student(roll, name)", "Mark(roll, subject, score)", "Student", "Mark", "roll", "score", 90, "the $Student$ tuples of the students who have **more than 90 in at least one** subject"))
def witness_expression(r, s, R, S, k, v, c, words):
    # truth on small databases: every option against the words
    vals = [0, c + 1]
    ok = [True] * 4
    for n in range(4):
        for S1 in combinations([(a, w) for a in (1, 2) for w in vals], n):
            Rk = [1, 2]
            want = [("R", a) for a in Rk if any(b == a and w > c for b, w in S1)]
            got = (want, [("S", b, w) for b, w in S1 if w > c and b in Rk],
                   [("R", a) for a in Rk if any(b == a for b, w in S1) and any(w > c for b, w in S1)],
                   [("R", a) for a in Rk if all(b == a and w > c for b, w in S1)])
            ok = [o and g == want for o, g in zip(ok, got)]
    V = "\\{t\\mid t\\in %s\\wedge" 
    return ("Consider $%s$ and $%s$. Which expression returns %s?" % (r, s, words), [
        ("$\\{t\\mid t\\in %s\\wedge\\exists u\\in %s\\,(u[%s]=t[%s]\\wedge u[%s]>%d)\\}$" % (R, S, k, k, v, c), ok[0]),
        ("$\\{t\\mid t\\in %s\\wedge\\exists u\\in %s\\,(u[%s]=t[%s]\\wedge t[%s]>%d)\\}$" % (S, R, k, k, v, c), ok[1]),
        ("$\\{t\\mid t\\in %s\\wedge\\exists u\\in %s\\,(u[%s]=t[%s])\\wedge\\exists w\\in %s\\,(w[%s]>%d)\\}$" % (R, S, k, k, S, v, c), ok[2]),
        ("$\\{t\\mid t\\in %s\\wedge\\forall u\\in %s\\,(u[%s]=t[%s]\\wedge u[%s]>%d)\\}$" % (R, S, k, k, v, c), ok[3])],
        "Two questions decide it: which relation gives the answer rows, and must **one** row meet both conditions?",
        "**Answer rows.** They must come from $%s$, so <1> is out: it returns $%s$ rows. **One witness for both conditions.** <0> asks for one $%s$ row that belongs to $t$ **and** has the large value. "
        "**Two witnesses.** In <2> the row with the large value may belong to somebody else. **For all.** <3> asks that every $%s$ row belongs to $t$." % (R, S, S, S))


@q("MSQ", "New · like P3", (((1, "p"), (2, "q"), (3, "r"), (4, "s")), ((1, 6), (1, 2), (3, 8), (3, 5)), 4),
   (((1, "p"), (2, "q"), (3, "r"), (4, "s")), ((2, 9), (2, 7), (4, 8), (4, 3)), 6))
def none_and_every(R, S, c):
    q1 = [r for r in R if not any(s[0] == r[0] for s in S)]
    q2 = [r for r in R if any(s[0] == r[0] for s in S) and all(s[1] > c for s in S if s[0] == r[0])]
    q3 = [r for r in R if all(s[1] > c for s in S if s[0] == r[0])]
    show = lambda rs: " and ".join("(%d, %s)" % r for r in rs)
    has = [r for r in R if r not in q1]
    return ("""%s

%s

Let $Q_1=\\{t\\mid t\\in R\\wedge\\neg\\exists s\\in S\\,(s[A]=t[A])\\}$ and $Q_2=\\{t\\mid t\\in R\\wedge\\forall s\\in S\\,(s[A]=t[A]\\Rightarrow s[C]>%d)\\}$. Which of the following statements is/are correct?""" % (
        table("R", "A B", R), table("S", "A C", S), c), [
        ("$Q_1$ returns exactly %s" % show(q1), True),
        ("$Q_2$ returns exactly the one row %s" % show(q2), q3 == q2),
        ("$Q_2$ returns three rows", len(q3) == 3),
        ("Every row of $Q_1$ is also in $Q_2$", all(r in q3 for r in q1))],
        "A row without any partner in $S$: can it break a rule that begins with “for every partner”?",
        "**$Q_1$, no witness.** %s have no partner in $S$, so <0> is true. **$Q_2$, every partner.** A row fails only when one of its partners has $C\\le%d$. The rows with $A=%d$ and $A=%d$ have partners; only $A=%d$ passes. "
        "**No partner, no failure.** %s have nothing that could fail, so $Q_2$ keeps them too: $Q_2$ has %d rows. <1> is false, <2> is true, and <3> is true." % (
            show(q1), c, has[0][0], has[1][0], q2[0][0], show(q1), len(q3)))


@q("NAT", "New · like P4", ((("K1", "red"), ("K2", "blue"), ("K3", "red"), ("K4", "green"), ("K5", "blue"), ("K6", "red")), "Part", "pid colour"),
   ((("M1", "Goa"), ("M2", "Pune"), ("M3", "Agra"), ("M4", "Goa"), ("M5", "Delhi"), ("M6", "Kochi")), "Shop", "sid city"))
def another_row(rows, name, cols):
    a, b = cols.split()
    keep = [r for r in rows if any(u[1] == r[1] and u[0] != r[0] for u in rows)]
    alone = [r[0] for r in rows if r not in keep]
    return ("""%s

The number of tuples returned by $\\{t\\mid t\\in %s\\wedge\\exists u\\in %s\\,(u[%s]=t[%s]\\wedge u[%s]\\ne t[%s])\\}$ is ______ .""" % (
        table(name, cols, rows), name, name, b, b, a, a), len(keep),
        "Here a row cannot be its own witness. Which part of the condition stops it?",
        "**Not its own witness.** With $u=t$ the part $u[%s]\\ne t[%s]$ is false, so the witness is a **different** row with the same %s. **Test each row.** %s find such a row. %s stand alone. "
        "**Count.** **%d** tuples. Without the part with $\\ne$ all %d rows would stay." % (a, a, b, ", ".join(r[0] for r in keep), ", ".join(alone), len(keep), len(rows))
        if len(alone) > 1 else
        "**Not its own witness.** With $u=t$ the part $u[%s]\\ne t[%s]$ is false, so the witness is a **different** row with the same %s. **Test each row.** %s find such a row. %s stands alone. "
        "**Count.** **%d** tuples. Without the part with $\\ne$ all %d rows would stay." % (a, a, b, ", ".join(r[0] for r in keep), ", ".join(alone), len(keep), len(rows)))


# ================================================================ 1.2 sorting passes
@q("MCQ", "New · like P1", ([29, 10, 14, 37, 13], 3), ([22, 9, 17, 30, 12], 3))
def insertion_after(a, k):
    ins = insertion(a, k)[0]
    sel, bub = selection(a, k)[0], bubble(a, k)[0]
    early = insertion(a, k - 1)[0]
    return ("Insertion sort is run on %s. In pass 1 the second key is inserted, in pass 2 the third key, and so on. What is the list after exactly **three** passes?" % lst(a), [
        (lst(ins), True), (lst(sel), sel == ins), (lst(sorted(a)), sorted(a) == ins), (lst(a[:1] + sorted(a[1:4]) + a[4:]), False)],
        "After $k$ passes the first $k+1$ keys are sorted among themselves. What happened to the last key?",
        "**What is settled.** After 3 passes the first 4 keys, %s, are sorted among themselves: %s. **What is untouched.** The last key %d has not been looked at. **The list.** %s. <1> is selection sort after 3 passes, and <2> is the finished list." % (
            lst(a[:4]), lst(sorted(a[:4])), a[4], lst(ins)))


@q("NAT", "New · like P2", (10, 3), (12, 4))
def first_passes(n, k):
    tot = sum(n - 1 - i for i in range(k))
    return ("Bubble sort (left to right, no early stop) is run on a list of %d keys. The part that is already settled at the end is not compared again. The number of comparisons in the first **%s** passes together is ______ ." % (
        n, {3: "three", 4: "four"}[k]), tot,
        "How many pairs of neighbours are there in pass 1? Each later pass has one pair less.",
        "**Pass 1** compares all neighbours: $%d$ pairs. **Each later pass** has one pair less. **Add.** $%s=\\mathbf{%d}$. All %d passes together would need $\\tfrac{%d\\cdot%d}{2}=%d$." % (
            n - 1, "+".join(str(n - 1 - i) for i in range(k)), tot, n - 1, n, n - 1, n * (n - 1) // 2))


@q("MSQ", "New · like P3", ([5, 3, 6, 2, 4],), ([4, 6, 1, 5, 2],))
def three_sorts_two(a):
    b, i, s = bubble(a, 2), insertion(a, 2), selection(a, 2)
    F2 = front_bubble(a, 2)[0]
    return ("Each of the three sorting algorithms is run on its own copy of %s and stopped after exactly **two** passes. Bubble sort goes from left to right, and selection sort swaps the smallest key to the front. Which of the following statements is/are correct?" % lst(a), [
        ("Bubble sort gives %s" % lst(b[0]), True),
        ("Insertion sort gives %s" % lst(i[0]), True),
        ("Selection sort gives %s" % lst(sorted(a)[:2] + sorted(x for x in a if x not in sorted(a)[:2])),
         s[0] == sorted(a)),
        ("At least one of the three lists is sorted", sorted(a) in (b[0], i[0], s[0]))],
        "Write the list after pass 1 and after pass 2 for each algorithm. Selection sort makes only one swap in each pass.",
        "**Bubble sort.** %s, then %s: the two largest keys stand at the end, so <0> is true. **Insertion sort.** %s, then %s: only the first three keys are in order, so <1> is true. "
        "**Selection sort.** %s, then %s: one swap in each pass, and the rest keeps its places. <2> is %s. **Sorted?** <3> is %s." % (
            lst(b[1][0]), lst(b[0]), lst(i[1][0]), lst(i[0]), lst(s[1][0]), lst(s[0]), tf(s[0] == sorted(a)), tf(sorted(a) in (b[0], i[0], s[0]))))


@q("MCQ", "New · like P3", ([6, 4, 5, 1, 3], "selection"), ([5, 2, 6, 3, 1], "insertion"))
def which_sort_made_it(a, who):
    res = {"bubble": bubble(a, 2)[0], "insertion": insertion(a, 2)[0], "selection": selection(a, 2)[0], "front": front_bubble(a, 2)[0]}
    goal = res[who]
    names = [("bubble", "Bubble sort from left to right"), ("insertion", "Insertion sort"), ("selection", "Selection sort (smallest key to the front)"), ("front", "Bubble sort from right to left (smallest key to the front)")]
    return ("A sorting algorithm is run on %s. After exactly two passes the list is %s. Which algorithm was it?" % (lst(a), lst(goal)),
        [(t, res[k] == goal) for k, t in names],
        "Look at what two passes settle: two keys at the end, two keys at the front, or three keys in order among themselves.",
        "**Left to right bubble** settles the end: %s. **Insertion** orders only the first three keys: %s. **Selection** makes one swap in each pass: %s. **Right to left bubble** carries the smallest key forward past its neighbours, so the others move one place back: %s." % (
            lst(res["bubble"]), lst(res["insertion"]), lst(res["selection"]), lst(res["front"])))


@q("NAT", "New · like P3", ([3, 4, 5, 1, 2],), ([2, 5, 3, 4, 1],))
def passes_needed(a):
    st = [a] + bubble(a)[1]
    k = next(i for i, x in enumerate(st) if x == sorted(a))
    m, at = max(((a.index(x) - sorted(a).index(x)), x) for x in a)
    return ("Bubble sort (left to right) is run on %s. The smallest number of passes after which the list is sorted is ______ ." % lst(a), k,
        "In one pass a small key moves at most one place to the left. Which key has the longest way?",
        "**A large key** can go far in one pass, **a small key** goes only one place to the left. **The longest way.** %d must move %d places to the left, so at least %d passes are needed. **Check.** %s. After pass %d the list is sorted: **%d**." % (
            at, m, m, ", then ".join(lst(x) for x in st[1:k + 1]), k, k))


@q("MCQ", "New · like P4", ([1, 3, 4, 2, 5], 1), ([5, 2, 3, 4, 1], 1))
def one_pass_sorts(a, k):
    res = [bubble(a, 1)[0], insertion(a, 1)[0], selection(a, 1)[0]]
    ok = [r == sorted(a) for r in res]
    opt = [("None of them", not any(ok)), ("(i) only", ok == [True, False, False]), ("(ii) only", ok == [False, True, False]), ("(iii) only", ok == [False, False, True])]
    return ("Consider (i) bubble sort from left to right, (ii) insertion sort and (iii) selection sort that swaps the smallest key to the front. Which of them sorts %s after **exactly one** pass?" % lst(a), opt,
        "Do one pass of each and look at the whole list, not only at the key that was moved.",
        "**Bubble sort** gives %s. **Insertion sort** only inserts the second key: %s. **Selection sort** only brings the smallest key to the front: %s. **Compare** with %s: %s." % (
            lst(res[0]), lst(res[1]), lst(res[2]), lst(sorted(a)), "none of the three lists is sorted" if not any(ok) else "only (iii) is sorted, because the one swap puts both ends right"))


# ================================================================ 1.3 sign charts
def words_kind(k):
    return {"min": "a local minimum", "max": "a local maximum", "none": "no local extreme value"}[k]


def read_roots(dp, roots):
    return " ".join("At $%s$ the sign goes $%s\\to%s$: %s." % (fr(r), sgn(ev(dp, F(r) - F(1, 1000))), sgn(ev(dp, F(r) + F(1, 1000))), words_kind(kind(dp, r)))
                    for r in sorted(set(roots)))


@q("MSQ", "New · like P1", ([-2, 0, 1],), ([-1, 0, 2],))
def quartic_types(rt):
    dp = from_roots(rt)
    p = integ(dp, 3)
    k = [kind(dp, r) for r in rt]
    return ("Consider $f:\\mathbb{R}\\to\\mathbb{R}$, $f(x)=%s$. Which of the following statements is/are TRUE?" % poly(p), [
        ("$x=%d$ is a local minimum of $f$" % rt[0], k[0] == "min"),
        ("$x=%d$ is a local minimum of $f$" % rt[1], k[1] == "min"),
        ("$x=%d$ is a local maximum of $f$" % rt[2], k[2] == "max"),
        ("$f$ has exactly one local maximum", k.count("max") == 1)],
        "Factor $f'$ completely. Then write the sign of $f'$ left and right of **each** root.",
        "**Differentiate and factor.** $f'(x)=%s=%s$. **Signs** from left to right: $%s$. **Read each root.** %s <0> and <3> are true." % (
            poly(dp), factors(rt), chart(dp, rt), read_roots(dp, rt)))


@q("MSQ", "New · like P1", ([0, 0, 2],), ([1, 1, 4],))
def double_root(rt):
    dp = from_roots(rt)
    d, s = rt[0], rt[2]
    return ("The derivative of $f:\\mathbb{R}\\to\\mathbb{R}$ is $f'(x)=%s$. Which of the following statements is/are TRUE?" % factors(rt), [
        ("$x=%d$ is a local maximum of $f$" % d, kind(dp, d) == "max"),
        ("$x=%d$ is a local minimum of $f$" % s, kind(dp, s) == "min"),
        ("$f$ has no local extreme value at $x=%d$" % d, kind(dp, d) == "none"),
        ("$f$ has a local maximum somewhere", "max" in (kind(dp, d), kind(dp, s)))],
        "A square is never negative. So what does the factor $%s$ do to the sign of $f'$?" % factors([d, d]),
        "**The square.** $%s\\ge0$ on both sides of $%d$, so the sign of $f'$ is the sign of $%s$. **Signs** from left to right: $%s$. **Read.** %s A flat point is not enough: the sign must change." % (
            factors([d, d]), d, factors([s]), chart(dp, rt), read_roots(dp, rt)))


@q("MCQ", "New · like P1", ([-3, 1, 5], -1), ([-4, 0, 2], -1))
def chart_to_types(rt, lead):
    dp = from_roots(rt, lead)
    k = [kind(dp, r) for r in rt]
    say = lambda ks: ", ".join("%s at $%d$" % (x, r) for x, r in zip(ks, rt))
    alts = [tuple(k), tuple("min" if x == "max" else "max" for x in k), ("max", "none", "min"), ("min", "min", "max")]
    return ("The derivative of $f$ is $f'(x)=%s$. What are the local extreme values of $f$ from left to right? (max: local maximum, min: local minimum, none: no local extreme value)" % factors(rt, lead).replace("-(", "-(", 1),
        [(say(a), a == tuple(k)) for a in alts],
        "Mind the minus sign in front. What is the sign of $f'$ for a very large $x$?",
        "**Start at the right.** For large $x$ the three factors are positive and the minus sign makes $f'<0$. **Go left:** the sign changes at each single root. From left to right: $%s$. **Read.** %s <1> forgets the minus sign." % (
            chart(dp, rt), read_roots(dp, rt)))


@q("NAT", "New · like P2", ([0, 0, 0, 1, 1, 4],), ([-2, -2, 0, 3, 3, 3],))
def count_extremes(rt):
    dp = from_roots(rt)
    r = sorted(set(rt))
    n = sum(kind(dp, x) != "none" for x in r)
    return ("The derivative of $f:\\mathbb{R}\\to\\mathbb{R}$ is $f'(x)=%s$. The number of points at which $f$ has a local extreme value is ______ ." % factors(rt), n,
        "Look at the power of each factor. An odd power changes its sign at the root, an even power does not.",
        "**Flat points.** %s. **Odd or even.** %s **Count.** **%d**." % (
            ", ".join("$%d$" % x for x in r), " ".join("At $%d$ the power is %d: the sign %s." % (x, rt.count(x), "changes" if rt.count(x) % 2 else "stays") for x in r), n))


@q("MCQ", "New · like P3", (1, 6), (-1, 4))
def second_test_silent(s, n):
    c = 0
    f = "x^{%d}" % n if s > 0 else "-x^{%d}" % n
    k = "min" if s > 0 else "max"
    return ("Let $g(x)=%s+3$. Which ONE of the following is correct at $x=0$?" % f, [
        ("$g$ has a local minimum", k == "min"), ("$g$ has a local maximum", k == "max"),
        ("$g$ has no local extreme value, since $g''(0)=0$", False), ("It cannot be decided, since $g''(0)=0$", False)],
        "When $g''(0)=0$ the shortcut is silent. The sign of $g'$ on the two sides still answers.",
        "**The shortcut is silent.** $g''(0)=0$ says nothing at all. **Use $g'$.** $g'(x)=%s%dx^{%d}$ is $%s$ for $x<0$ and $%s$ for $x>0$. **Read.** The sign goes $%s\\to%s$: %s. <2> and <3> take silence for an answer." % (
            "" if s > 0 else "-", n, n - 1, "-" if s > 0 else "+", "+" if s > 0 else "-", "-" if s > 0 else "+", "+" if s > 0 else "-", words_kind(k)))


@q("NAT", "New · like P4", ([-3, -1, 2], 4), ([-2, 1, 3], 1))
def list_minima(rt, c):
    dp = from_roots(rt)
    good = [r for r in rt if kind(dp, r) == "min"]
    return ("Let $f(x)=%s$ for $x\\in\\mathbb{R}$. Write all the points at which $f$ has a **local minimum**. (Answer format: a,b with the smaller value first)" % poly(integ(dp, c)), good,
        "First find **every** root of $f'$. Try $%d$ and $%d$ in the cubic." % (rt[1], rt[2]),
        "**Differentiate.** $f'(x)=%s$. **All roots.** $%s$ gives 0 when you put it in; then $f'(x)=%s$. **Signs:** $%s$. **Read.** %s **Answer:** **%s**." % (
            poly(dp), fr(rt[1]), factors(rt), chart(dp, rt), read_roots(dp, rt), ",".join(map(str, good))))


@q("NAT", "New · like P4", ([0, 0, 3, -2],), ([0, 0, 5, -1],))
def sum_of_points(rt):
    dp = from_roots(rt)
    p = integ([60 * x for x in dp])
    good = [r for r in sorted(set(rt)) if kind(dp, r) != "none"]
    return ("Let $f(x)=%s$. The **sum** of all the points $x$ at which $f$ has a local extreme value is ______ ." % poly(p), sum(good),
        "Take out the common factor $60x^2$ first. Which root of $f'$ gives no extreme value?",
        "**Differentiate.** $f'(x)=%s=%s$. **Roots:** %s. **Signs:** $%s$. **Read.** %s **Add.** $%s=\\mathbf{%d}$. The root 0 adds nothing to the sum, but it is no extreme point either." % (
            poly([60 * x for x in dp]), factors(rt, 60), ", ".join("$%d$" % r for r in sorted(set(rt))), chart(dp, rt), read_roots(dp, rt), "+".join("(%d)" % g if g < 0 else str(g) for g in good), sum(good)))


@q("MCQ", "New · like P4", ([-1, 0, 2], [-1, 2]), ([-2, 0, 1], [-2, 1]))
def lowest_of_all(rt, mins):
    dp = [12 * x for x in from_roots(rt)]
    p = integ(dp)
    v = {r: ev(p, r) for r in rt}
    lo = min(v.values())
    at = [r for r in rt if v[r] == lo]
    return ("Let $f(x)=%s$ for $x\\in\\mathbb{R}$. What is the **smallest value** that $f$ takes?" % poly(p), [
        ("$%d$" % lo, True), ("$%d$" % [v[r] for r in mins if v[r] != lo][0], False), ("$%d$" % at[0], False), ("$0$", False)],
        "There are two local minima. Compare the **values** there, and do not give the point as the answer.",
        "**Differentiate.** $f'(x)=%s$. **Local minima** at $%d$ and $%d$. **Compare the values.** %s. The curve goes up without end on both sides, so the smaller of them is the smallest value: $%d$. <1> is the other local minimum, <2> is the point, not the value." % (
            factors(rt, 12), mins[0], mins[1], " and ".join("$f(%d)=%d$" % (r, v[r]) for r in mins), lo))


# ================================================================ 1.4 the centering matrix and its relatives
@q("MSQ", "New · like P1", ((2, 1, 2),), ((1, 1, 1, 1),))
def line_projection(a):
    n, s = len(a), dot(a, a)
    P = lin((1 / s, outer(a, a)))
    return ("Let $a=%s$ and $P=\\dfrac{aa^T}{a^Ta}$. Which of the following statements is/are correct?" % vec(a), [
        ("$P^2=P$", mm(P, P) == P), ("$Pa=a$", mv(P, a) == list(a)), ("$\\mathrm{Trace}(P)=%d$" % n, trace(P) == n), ("$P$ is invertible", rank(P) == n)],
        "Put $a^Ta=%s$ in first. Then test each statement on its own, starting with $Pa$." % fr(s),
        "**Length.** $a^Ta=%s$, so $P=\\tfrac1{%s}aa^T$. **Twice.** $P^2=\\tfrac1{%s^2}a(a^Ta)a^T=P$: <0> is true. **On $a$.** $Pa=\\tfrac1{%s}a(a^Ta)=a$: <1> is true. "
        "**Trace.** The diagonal of $aa^T$ adds up to $a^Ta$, so $\\mathrm{Trace}(P)=1$, not %d. **Invertible?** Every $Pb$ is a multiple of $a$, so the rank is 1 and $P$ is not invertible." % (fr(s), fr(s), fr(s), fr(s), n))


@q("NAT", "New · like P1", ((1, 2, 2), (3, 0, 3), 2), ((2, 1, 2), (5, 0, 4), 3))
def project_vector(a, b, k):
    p = [dot(a, b) / dot(a, a) * x for x in a]
    return ("Let $a=%s$, $b=%s$ and $P=\\dfrac{aa^T}{a^Ta}$. The entry number %d of the vector $Pb$ is ______ ." % (vec(a), vec(b), k), p[k - 1],
        "Do not build the matrix. $Pb=\\dfrac{a^Tb}{a^Ta}\\,a$ is a number times $a$.",
        "**Two dot products.** $a^Tb=%s$ and $a^Ta=%s$. **The number in front.** $\\tfrac{%s}{%s}=%s$. **Times $a$.** $Pb=%s$. The entry number %d is $\\mathbf{%s}$." % (
            fr(dot(a, b)), fr(dot(a, a)), fr(dot(a, b)), fr(dot(a, a)), fr(dot(a, b) / dot(a, a)), vec(p), k, fr(p[k - 1])))


@q("MCQ", "New · like P1", (4,), (6,))
def rest_projection(n):
    a = [1] * (n - 1) + [2]
    P = lin((1 / dot(a, a), outer(a, a)))
    Qm = lin((1, eye(n)), (-1, P))
    return ("$P=\\dfrac{aa^T}{a^Ta}$ for a non-zero vector $a\\in\\mathbb{R}^{%d}$, and $Q=I_{%d}-P$. Which ONE of the following is correct?" % (n, n), [
        ("$Q^2=Q$ and $\\mathrm{Trace}(Q)=%d$" % (n - 1), mm(Qm, Qm) == Qm and trace(Qm) == n - 1),
        ("$Q^2=I_{%d}$ and $\\mathrm{Trace}(Q)=%d$" % (n, n - 1), mm(Qm, Qm) == eye(n)),
        ("$Q^2=Q$ and $\\mathrm{Trace}(Q)=1$", trace(Qm) == 1),
        ("$Q$ is invertible, since $I_{%d}$ is invertible" % n, rank(Qm) == n)],
        "Expand $(I-P)^2$ and use $P^2=P$. What does $Q$ do with the vector $a$ itself?",
        "**Expand.** $Q^2=I-2P+P^2=I-2P+P=I-P=Q$. **Trace.** $\\mathrm{Trace}(Q)=%d-1=%d$. **Not invertible.** $Qa=a-Pa=0$ with $a\\ne0$. So <0> is correct. "
        "The centering matrix is this $Q$ for $a=\\mathbf{1}$." % (n, n - 1))


@q("NAT", "New · like P2", ((2, 5, 5, 8),), ((1, 2, 6, 7, 9),))
def centered_square(x):
    n = len(x)
    M = center(n)
    m = F(sum(x), n)
    return ("Let $M=I_%d-\\tfrac1%d\\mathbf{1}\\mathbf{1}^T$ and $x=%s$. The value of $x^TMx$ is ______ ." % (n, n, vec(x)), quad(M, x),
        "$M^T=M$ and $M^2=M$, so $x^TMx$ is the squared length of $Mx$. What does $M$ do to $x$?",
        "**One short vector.** $x^TMx=(Mx)^T(Mx)$. **Center.** The mean is $%s$, so $Mx=%s$. **Square and add.** $%s=\\mathbf{%s}$." % (
            fr(m), vec([v - m for v in x]), "+".join(fr((v - m) ** 2) for v in x), fr(quad(M, x))))


@q("MCQ", "New · like P3", (F(1, 4), 2, 2), (F(1, 9), 1, 1))
def which_factor(uu, want, _):
    s = 1 / uu       # u^T u
    goal = "$A^2=I_n$" if want == 2 else "$A^2=A$"
    ok = lambda c: (c * c * s == 2 * c) if want == 2 else (c * c * s == c)
    cs = [want * uu, (3 - want) * uu, F(want), s]
    return ("Let $u\\in\\mathbb{R}^n$ with $u^Tu=%s$, and $A=I_n-c\\,uu^T$ with $c\\ne0$. For which $c$ is %s?" % (fr(s), goal), [
        ("$c=%s$" % fr(c), ok(c)) for c in cs],
        "Expand: $A^2=I-2c\\,uu^T+c^2(u^Tu)\\,uu^T$. Which number must stand in front of $uu^T$?",
        "**Expand.** $A^2=I-2c\\,uu^T+c^2(u^Tu)uu^T=I-(2c-%sc^2)\\,uu^T$. " % fr(s) +
        ("**For $A^2=I$** the bracket must be 0: $2c=%sc^2$, so $c=\\tfrac{2}{%s}=%s$. " % (fr(s), fr(s), fr(2 * uu)) if want == 2 else
         "**For $A^2=A$** the bracket must be $c$ again: $2c-%sc^2=c$, so $c=%s$. " % (fr(s), fr(uu))) +
        "**Two different matrices.** The factor $\\tfrac1{u^Tu}$ gives a projection, the double factor $\\tfrac2{u^Tu}$ gives a mirror. <1> belongs to the other property, <2> forgets to divide by $u^Tu$.")


@q("MSQ", "New · like P3", (3,), (4,))
def twice_or_back(n):
    M = center(n)
    H = lin((1, eye(n)), (F(-2, n), [[1] * n] * n))
    one = [1] * n
    return ("Let $M=I_%d-\\tfrac1%d\\mathbf{1}\\mathbf{1}^T$ and $H=I_%d-\\tfrac2%d\\mathbf{1}\\mathbf{1}^T$. Which of the following statements is/are correct?" % (n, n, n, n), [
        ("$M^2=I_%d$" % n, mm(M, M) == eye(n)), ("$H^2=I_%d$" % n, mm(H, H) == eye(n)),
        ("$M\\mathbf{1}=0$ and $H\\mathbf{1}=-\\mathbf{1}$", mv(M, one) == [0] * n and mv(H, one) == [-1] * n),
        ("$M$ and $H$ are both invertible", rank(M) == n and rank(H) == n)],
        "Send the vector $\\mathbf{1}$ through each matrix. A matrix that sends a non-zero vector to 0 has no way back.",
        "**On $\\mathbf{1}$.** $\\mathbf{1}^T\\mathbf{1}=%d$, so $M\\mathbf{1}=\\mathbf{1}-\\mathbf{1}=0$ and $H\\mathbf{1}=\\mathbf{1}-2\\cdot\\mathbf{1}=-\\mathbf{1}$: <2> is true. **Twice.** $M^2=M$, so <0> is false. $H^2=I$, so <1> is true: $H$ undoes itself. "
        "**Invertible?** $M$ sends $\\mathbf{1}$ to 0, so it has no inverse: <3> is false." % n)


@q("NAT", "New · like P3", (7, 2, 3), (9, 2, 5))
def reflection_trace(n, k, m):
    # u unit: trace(H) = n - k; trace(H^2) = n for k = 2
    return ("Let $u\\in\\mathbb{R}^{%d}$ with $u^Tu=1$ and $H=I_{%d}-2uu^T$. The value of $\\mathrm{Trace}(H)+\\mathrm{Trace}(H^2)$ is ______ ." % (n, n), (n - 2) + n,
        "$\\mathrm{Trace}(uu^T)=u^Tu$. And which matrix is $H^2$?",
        "**Trace of $H$.** $\\mathrm{Trace}(uu^T)=u^Tu=1$, so $\\mathrm{Trace}(H)=%d-2=%d$. **$H^2$.** $H^2=I-4uu^T+4u(u^Tu)u^T=I$, so its trace is %d. **Add.** $%d+%d=\\mathbf{%d}$." % (n, n - 2, n, n - 2, n, 2 * n - 2))


@q("NAT", "New · like P4", (8, 5), (10, 4))
def power_traces(n, k):
    M = center(n)
    assert mm(M, M) == M
    return ("Let $M=I_{%d}-\\tfrac1{%d}\\mathbf{1}\\mathbf{1}^T$. The value of $\\mathrm{Trace}(M^{%d})+\\mathrm{Trace}(I_{%d}-M)$ is ______ ." % (n, n, k, n), trace(M) + trace(lin((1, eye(n)), (-1, M))),
        "What is $M^3$ when $M^2=M$? And which short name has $I-M$?",
        "**Powers.** $M^2=M$, so every power is $M$, and $\\mathrm{Trace}(M)=%d-%d\\cdot\\tfrac1{%d}=%d$. **The rest.** $I-M=\\tfrac1{%d}\\mathbf{1}\\mathbf{1}^T$ has the trace 1. **Add.** $%d+1=\\mathbf{%d}$. The two projections share the %d dimensions between them." % (n, n, n, n - 1, n, n - 1, n, n))


@q("NAT", "New · like P4", (5, 3), (7, 2))
def scaled_trace(n, c):
    M = center(n)
    A = lin((1, eye(n)), (c, M))
    assert trace(mm(A, A)) == n + (2 * c + c * c) * (n - 1)
    return ("Let $M=I_%d-\\tfrac1%d\\mathbf{1}\\mathbf{1}^T$ and $A=I_%d+%dM$. The value of $\\mathrm{Trace}(A^2)$ is ______ ." % (n, n, n, c), trace(mm(A, A)),
        "Expand $(I+%dM)^2$ first and use $M^2=M$. Take the trace at the very end." % c,
        "**Expand.** $A^2=I+%dM+%dM^2=I+%dM$. **Trace of $M$.** $%d-1=%d$. **Trace of $A^2$.** $%d+%d\\cdot%d=\\mathbf{%d}$. With $M^2=I$ by mistake the result would be $%d$." % (
            2 * c, c * c, 2 * c + c * c, n, n - 1, n, 2 * c + c * c, n - 1, trace(mm(A, A)), n + 2 * c * (n - 1) + c * c * n))


@q("MCQ", "New · like P4", (6,), (9,))
def trace_is_rank(n):
    M = center(n)
    return ("Let $M=I_%d-\\tfrac1%d\\mathbf{1}\\mathbf{1}^T$. Which ONE of the following is correct?" % (n, n), [
        ("$\\mathrm{Trace}(M)=%d$ and $\\mathrm{rank}(M)=%d$" % (n - 1, n - 1), trace(M) == n - 1 == rank(M)),
        ("$\\mathrm{Trace}(M)=%d$ and $\\mathrm{rank}(M)=%d$" % (n, n), trace(M) == n),
        ("$\\mathrm{Trace}(M)=%d$ and $\\mathrm{rank}(M)=%d$" % (n - 1, n), rank(M) == n),
        ("$\\mathrm{Trace}(M)=0$ and $\\mathrm{rank}(M)=%d$" % (n - 1), trace(M) == 0)],
        "Each diagonal entry is $1-\\tfrac1%d$. And $M\\mathbf{1}=0$: how many directions are lost?" % n,
        "**Trace.** $%d\\cdot(1-\\tfrac1%d)=%d$. **Rank.** Only the multiples of $\\mathbf{1}$ go to 0: one direction is lost and %d stay. **Together.** For a projection matrix the trace **is** the rank." % (n, n, n - 1, n - 1))
