"""The practice paper: 100 questions (A)-(D) in six sets. Every key is worked out from the numbers of its question."""
import io
from contextlib import redirect_stdout
from itertools import permutations

from engine import paper
from lib import *


def N(right, *wrong, f="$%s$"):
    """The right number and three slips."""
    sh = lambda v: v if isinstance(v, str) else fr(v) if isinstance(v, (int, F)) else "%g" % v
    return [(f % sh(right), True)] + [(f % sh(w), False) for w in wrong]


def ask(*o):
    """Options as (text, truth) from one list: the first is right."""
    return [(t, i == 0) for i, t in enumerate(o)]


def run(code):
    buf = io.StringIO()
    with redirect_stdout(buf):
        exec(code, {})
    return buf.getvalue().strip()


# ======================================================================================= S1 · Day 1
@paper(1, ((1, "x"), (2, "x"), (3, "y"), (4, "z")), ((1, 7), (1, 9), (2, 4), (2, 8), (4, 6)))
def p_forall_count(R, S):
    k = [r[0] for r in R if all(b > 5 for a, b in S if a == r[0])]
    e = [r[0] for r in R if any(a == r[0] and b > 5 for a, b in S)]
    return ("""%s

%s

How many tuples does $\\{t\\mid t\\in R\\wedge\\forall s\\in S\\,(s[A]=t[A]\\to s[Q]>5)\\}$ return?""" % (table("R", "A B", R), table("S", "A Q", S)),
        N(len(k), 2, 1, 4),
        "**Look for a counterexample.** A tuple is lost only if one partner has $Q\\le5$. $A=2$ has the partner $(2,4)$ and is lost. **No partner.** $A=3$ has no partner in $S$, so nothing can fail and it stays. **Left.** $A=%s$: %d tuples. Leaving $A=3$ out gives 2." % (",".join(map(str, k)), len(k)))


@paper(1)
def p_formula_words():
    return ("$Student(sid,name)$ has the key $sid$, and $Enrol(sid,course,grade)$ refers to it. What does $\\{t\\mid t\\in Student\\wedge\\neg\\exists e\\in Enrol\\,(e[sid]=t[sid]\\wedge e[grade]=\\text{F})\\}$ return?", ask(
        "The students without any grade F, also those who take no course", "The students who take a course and have no grade F",
        "The students who have at least one grade that is not F", "The students who failed every course"),
        "**Read the inside.** “There is an enrolment of this student with grade F.” **Negate it.** There is none. **Who fits?** Also a student without any enrolment, because then no such row exists. <1> would need a second part $\\exists e\\in Enrol(e[sid]=t[sid])$. In <2> another course may still have the grade F.")


@paper(1, ((1, 5), (1, 5), (2, 5), (2, 7), (3, 6), (4, 8), (4, 9), (4, 8)))
def p_two_witnesses(S):
    S = sorted(set(S))
    A = sorted({a for a, _ in S})
    k = [a for a in A if len({b for x, b in S if x == a}) >= 2]
    return ("""%s

$R(A)$ holds the values 1, 2, 3, 4. How many tuples does $\\{t\\mid t\\in R\\wedge\\exists s\\in S\\,\\exists u\\in S\\,(s[A]=t[A]\\wedge u[A]=t[A]\\wedge s[B]\\ne u[B])\\}$ return?""" % table("S", "A B", S),
        N(len(k), 4, 3, 1),
        "**Two witnesses.** $s$ and $u$ must have the same $A$ and **different** $B$. **Check each value.** $A=1$ has only $B=5$, $A=2$ has 5 and 7, $A=3$ has only 6, $A=4$ has 8 and 9. **Count.** %d. Without the last part, $s$ and $u$ could be the same row, and all 4 values would come back." % len(k))


@paper(1, [4, 6, 2, 5, 1, 3], 3)
def p_selection_state(a, k):
    f = lambda x: "$%s$" % lst(x)
    r = selection(a, k)[1]
    return ("Selection sort swaps the smallest remaining key to the front of the unsorted part. What is the array $%s$ after **%d** passes?" % (lst(a), k), ask(f(r[-1]), f(insertion(a, k)[0]), f(bubble(a, k)[0]), f(front_bubble(a, k)[0])),
        "**Pass by pass.** %s. **Compare.** <1> is insertion sort: its first four keys are only sorted among themselves. <2> is bubble sort from the left: its largest keys stand at the end. <3> carries the small keys to the front by swaps of neighbours, which leaves another order behind them." % ", then ".join("$%s$" % lst(x) for x in r))


@paper(1, 12)
def p_selection_work(n):
    return ("Selection sort is run on %d different keys. How many comparisons between keys does it make?" % n, ask(
        "$%d$ for every starting order" % (n * (n - 1) // 2), "$%d$ for a sorted list, more for the others" % (n - 1), "$%d$ for every starting order" % (n * n), "between $0$ and $%d$, depending on the order" % (n * (n - 1) // 2)),
        "**Pass 1** looks at all keys: %d comparisons. **Every further pass** needs one less. **Add.** $%d+%d+\\dots+1=\\tfrac{%d\\cdot%d}{2}=%d$. Selection sort always reads the whole rest, so the order does not matter. <1> fits insertion sort, which can stop early." % (n - 1, n - 1, n - 2, n, n - 1, n * (n - 1) // 2))


@paper(1, 9, 3)
def p_insertion_certain(n, k):
    return ("Insertion sort is run on %d different keys, and pass 1 inserts the second key. Which statement is **always** true after %d passes?" % (n, k), ask(
        "The first %d keys are in order among themselves" % (k + 1), "The %d smallest keys stand at the front" % k, "The %d largest keys stand at the end" % k, "The first %d keys stand in their final places" % (k + 1)),
        "**What was read?** Only the first %d keys. The other keys are still in their old places. **What is certain?** The first %d keys are sorted among themselves. **Not final.** The smallest key of all may still be the last one, so <1> and <3> can fail. <2> fits bubble sort." % (k + 1, k + 1))


@paper(1, ([3, 1, 4, 2, 5, 6], [2, 3, 1, 5, 4, 6], [1, 2, 6, 3, 4, 5], [4, 3, 2, 1, 6, 5]))
def p_impossible_state(c):
    reach = {tuple(bubble(p, 2)[0]) for p in permutations(range(1, 7))}
    ok = [tuple(x) in reach for x in c]
    assert sum(ok) == 1, ok
    return ("Bubble sort (from left to right) has made exactly **two** passes on a list of the keys 1 to 6. Which list is possible?", [("$%s$" % lst(x), k) for x, k in zip(c, ok)],
        "**After two passes** the two largest keys are final: 5 and 6 stand at the end in this order. **Check the ends.** Only <0> ends with 5, 6. <1> would fit one pass, because only the 6 is in its place. <2> and <3> do not end with 6 at all.")


@paper(1)
def p_factor_out():
    p = [0, 0, 18, -8, 1]
    assert kind(der(p), 0) == "min" and kind(der(p), 3) == "none"
    return ("Let $f(x)=x^4-8x^3+18x^2$ for $x\\in\\mathbb{R}$. Which ONE of the following is correct?", ask(
        "$f$ has exactly one local extreme value, a local minimum at $x=0$", "$f$ has local minima at $x=0$ and at $x=3$", "$f$ has a local minimum at $x=0$ and a local maximum at $x=3$", "$f$ has a local maximum at $x=0$ and a local minimum at $x=3$"),
        "**Factor.** $f'(x)=4x^3-24x^2+36x=4x(x-3)^2$. **Signs.** The square never changes its sign, so $f'$ has the sign of $x$: $-,+,+$. **Read.** A minimum at 0 and nothing at 3. The curve is flat at 3 and keeps rising.")


@paper(1)
def p_odd_even_powers():
    rt = [-1, -1, 2, 2, 2, 4]
    dp = from_roots(rt)
    k = [kind(dp, r) for r in (-1, 2, 4)]
    assert k == ["none", "max", "min"]
    return ("The derivative of $f$ is $f'(x)=(x+1)^2(x-2)^3(x-4)$. How many local maxima and how many local minima has $f$?", ask(
        "One local maximum and one local minimum", "Two local maxima and one local minimum", "One local maximum and two local minima", "No local maximum and one local minimum"),
        "**Which factors change the sign?** Those with an odd power: $(x-2)^3$ and $(x-4)$. At $-1$ the sign stays. **Signs of $f'$.** $%s$ on the four parts. **Read.** $+\\to-$ at 2 is a maximum, $-\\to+$ at 4 is a minimum." % chart(dp, rt))


@paper(1)
def p_third_derivative():
    p = from_roots([1, 1, 1])
    assert ev(der(p), 1) == 0 and ev(der(der(p)), 1) == 0 and ev(der(der(der(p))), 1) == 6 and kind(der(p), 1) == "none"
    return ("$f$ is a polynomial with $f'(1)=0$, $f''(1)=0$ and $f'''(1)=6$. What happens at $x=1$?", ask(
        "$f$ has no local extreme value at $1$", "$f$ has a local minimum at $1$", "$f$ has a local maximum at $1$", "All three cases are possible"),
        "**The slope near 1.** $f'(x)$ behaves like $\\tfrac{6}{2}(x-1)^2=3(x-1)^2$. **Sign.** This is positive on both sides, so $f$ rises before and after 1. **So** there is no extreme value. An example is $(x-1)^3$. <3> would be right if only $f'(1)=f''(1)=0$ were known.")


@paper(1, (1, 2, 3, 4))
def p_parameter_extremes(aa):
    ok = [4 * a * a - 36 > 0 for a in aa]
    return ("For which value of $a$ does $f(x)=x^3+ax^2+3x$ have a local maximum **and** a local minimum?", [("$a=%d$" % a, k) for a, k in zip(aa, ok)],
        "**Derivative.** $f'(x)=3x^2+2ax+3$. **Two sign changes** need two different roots: $4a^2-36>0$, so $|a|>3$. **The border case.** For $a=3$, $f'(x)=3(x+1)^2$ has one double root, and the sign does not change. **So** only $a=4$ fits.")


@paper(1, [0, 0, -18, -8, 3], (-1, 0, 3))
def p_gap_of_minima(p, rt):
    dp = der(p)
    assert [kind(dp, r) for r in rt] == ["min", "max", "min"]
    a, b, c = (ev(p, r) for r in rt)
    return ("Let $f(x)=%s$ for $x\\in\\mathbb{R}$. By how much do the two local minimum values of $f$ differ?" % poly(p), N(abs(a - c), abs(c), abs(a), rt[2] - rt[0]),
        "**Flat points.** $f'(x)=12x(x-3)(x+1)$, zero at $-1,0,3$. **Signs.** $%s$: minima at $-1$ and $3$. **Values.** $f(-1)=%s$ and $f(3)=%s$. **Difference.** $%s$. The number %d is the distance of the points, not of the values." % (chart(dp, rt), fr(a), fr(c), fr(abs(a - c)), rt[2] - rt[0]))


@paper(1, 6)
def p_center_null(n):
    return ("Let $M=I_%d-\\tfrac1%d\\mathbf{1}\\mathbf{1}^T$. What is the set of all solutions of $Mx=0$?" % (n, n), ask(
        "All multiples of $\\mathbf{1}$, a line", "Only $x=0$", "All vectors whose entries add up to 0, of dimension %d" % (n - 1), "All of $\\mathbb{R}^%d$" % n),
        "**What does $M$ do?** It subtracts the mean from every entry. **When is nothing left?** Only if all entries are equal: $x=c\\mathbf{1}$. **Check with the rank.** $M$ has rank %d, so the solutions have the dimension $%d-%d=1$. <2> is the set that $M$ leaves unchanged." % (rank(center(n)), n, n - 1))


@paper(1)
def p_reflection_inverse():
    a = [1, 2, 2]
    P = [[x / dot(a, a) for x in r] for r in outer(a, a)]
    H = lin((1, eye(3)), (-2, P))
    assert mm(H, H) == eye(3) and mm(lin((1, eye(3)), (2, P)), H) != eye(3)
    return ("$P=\\dfrac{aa^T}{a^Ta}$ with $a\\ne0$ in $\\mathbb{R}^n$, $n\\ge2$. What is the inverse of $H=I-2P$?", ask("$I-2P$", "$I+2P$", "$I-\\tfrac12P$", "$H$ has no inverse"),
        "**Square it.** $H^2=I-4P+4P^2$. **Use $P^2=P$.** $H^2=I-4P+4P=I$. **So** $H$ is its own inverse: a mirror used twice gives back the vector. <3> would be right for $I-P$, which loses the part along $a$.")


@paper(1)
def p_inverse_plus():
    a = [1, 1, 0]
    P = [[x / dot(a, a) for x in r] for r in outer(a, a)]
    assert mm(lin((1, eye(3)), (1, P)), lin((1, eye(3)), (F(-1, 2), P))) == eye(3)
    return ("$P$ is a projection matrix, so $P^2=P$. What is $(I+P)^{-1}$?", ask("$I-\\tfrac12P$", "$I-P$", "$I-2P$", "$I+P$"),
        "**Try $I+cP$.** $(I+P)(I+cP)=I+(1+c)P+cP^2$. **Use $P^2=P$.** This is $I+(1+2c)P$. **Make it $I$.** $1+2c=0$ gives $c=-\\tfrac12$. <1> forgets the term $cP^2$.")


@paper(1, (1, 2, 3), (2, 0, -1))
def p_trace_outer(u, v):
    A = outer(u, v)
    return ("Let $u=%s$, $v=%s$ and $A=uv^T$. What are the rank and the trace of $A$?" % (vec(u), vec(v)), ask(
        "Rank 1 and trace $%s$" % fr(trace(A)), "Rank 1 and trace $%s$" % fr(sum(map(sum, A))), "Rank 3 and trace $%s$" % fr(trace(A)), "Rank 2 and trace $%s$" % fr(-trace(A) + 1)),
        "**Rank.** Every row of $uv^T$ is a multiple of $v^T$: rank 1. **Diagonal.** The entries are $u_iv_i$: $%s$. **Trace.** Their sum is $v^Tu=%s$. The number %s is the sum of **all** entries of $A$." % (",".join(fr(a * b) for a, b in zip(u, v)), fr(trace(A)), fr(sum(map(sum, A)))))


@paper(1, ([[F(1, 5), F(2, 5)], [F(2, 5), F(4, 5)]], [[1, 1], [0, 0]], [[0, 1], [1, 0]], [[F(1, 2), F(-1, 2)], [F(1, 2), F(1, 2)]]))
def p_is_projection(ms):
    ok = [mm(m, m) == [[F(x) for x in r] for r in m] and T(m) == [list(r) for r in m] for m in ms]
    return ("Which of these matrices projects every vector of $\\mathbb{R}^2$ **at a right angle** onto a line?", [("$%s$" % mat(m), k) for m, k in zip(ms, ok)],
        "**Two tests.** $P^2=P$ and $P^T=P$. **<0>** passes both; it is $\\tfrac{aa^T}{a^Ta}$ with $a=(1,2)^T$. **<1>** has $P^2=P$ but is not symmetric: it projects at a slant. **<2>** has $P^2=I$, a mirror. **<3>** is not symmetric and turns the vector.")


@paper(1, (1, 2, 3, 6))
def p_center_length(x):
    n = len(x)
    m = F(sum(x), n)
    v = quad(center(n), x)
    return ("Let $M=I_4-\\tfrac14\\mathbf{1}\\mathbf{1}^T$ and $x=%s$. What is $\\lVert Mx\\rVert^2$?" % vec(x), N(v, dot(x, x), v / n, 0),
        "**Mean.** $%s$. **Entries of $Mx$.** $%s$. **Squares.** $%s=%s$. The number %s is $\\lVert x\\rVert^2$, and %g is the variance, which divides by 4 as well. The **sum** of the entries of $Mx$ is 0." % (
            fr(m), vec([a - m for a in x]), "+".join(fr((a - m) ** 2) for a in x), fr(v), fr(dot(x, x)), float(v / n)))


# ======================================================================================= S2 · Day 2
@paper(2, [7, -9, -3, 1], -2, 2, (-1, 3))
def p_min_inside(p, a, b, rt):
    c, v, _, _ = extremes(p, a, b, rt)
    return ("Let $f(x)=%s$ for $x\\in[%d,%d]$. What is the absolute **minimum** value of $f$?" % (poly(p), a, b), N(min(v), ev(p, 3), ev(p, -2), ev(p, -1)),
        "**Flat points.** $f'(x)=3(x+1)(x-3)$: $-1$ is inside, 3 is **outside** and drops out. **Candidates.** %s. **Smallest.** $%s$, at the end $x=2$. The number $%s$ is $f(3)$, a value that is not reached on this interval." % (cand_text(c, v), fr(min(v)), fr(ev(p, 3))))


@paper(2)
def p_sum_reciprocal():
    f = lambda x: x + F(4) / x
    assert max(f(F(k, 100)) for k in range(100, 501)) == f(5)
    return ("Let $f(x)=x+\\dfrac4x$ for $x\\in[1,5]$. What are the smallest and the largest value of $f$?", ask(
        "$4$ and $5.8$", "$4$ and $5$", "$5$ and $5.8$", "$2$ and $5$"),
        "**Flat point.** $f'(x)=1-\\tfrac4{x^2}=0$ gives $x=2$ ($-2$ is outside). **Values.** $f(1)=5$, $f(2)=4$, $f(5)=5.8$. **Answer.** Smallest 4, largest 5.8. <1> forgets the right end, <2> forgets the flat point, and <3> mixes the points 2 and 5 with the values.")


@paper(2)
def p_log_interval():
    f = lambda x: x * x - 8 * log(x)
    assert max(f(1 + k * (exp(1) - 1) / 1000) for k in range(1001)) == f(1)
    return ("What is the absolute **maximum** value of $f(x)=x^2-8\\ln x$ on $[1,e]$?", ask("$1$", "$e^2-8$", "$4-8\\ln2$", "$0$"),
        "**Flat point.** $f'(x)=2x-\\tfrac8x=0$ gives $x=2$, inside. **Values.** $f(1)=1$, $f(2)=4-8\\ln2\\approx-1.5$, $f(e)=e^2-8\\approx-0.6$. **Largest.** 1, at the left end. <2> is the minimum: a flat point is not always the maximum.")


@paper(2)
def p_flat_piece():
    f = lambda x: abs(x) + abs(x - 2)
    assert min(f(F(k, 10)) for k in range(-10, 31)) == 2 == f(0) == f(1) == f(F(1, 2))
    return ("Let $f(x)=|x|+|x-2|$ for $x\\in[-1,3]$. At how many points does $f$ take its absolute **minimum** value?", ask("Infinitely many", "One", "Two", "Three"),
        "**Between 0 and 2.** $f(x)=x+(2-x)=2$, a flat piece. **Outside.** $f$ is larger: $f(-1)=4$ and $f(3)=4$. **So** every $x\\in[0,2]$ gives the minimum value 2. The minimum **value** is one number, but it may be taken at many points. <2> counts only the corners 0 and 2.")


@paper(2, (1, 2, 4, 8))
def p_equal_ends(aa):
    ok = [0 == 16 - 8 * a for a in aa]
    return ("Let $f(x)=x^2-2ax$ for $x\\in[0,4]$. For which $a$ is the absolute maximum attained at **both** ends?", [("$a=%d$" % a, k) for a, k in zip(aa, ok)],
        "**Shape.** The parabola opens upwards, so the maximum stands at an end. **Values.** $f(0)=0$ and $f(4)=16-8a$. **Equal.** $16-8a=0$ gives $a=2$: the flat point $x=a$ is then the middle of the interval. For $a=4$ the flat point is the right end, and the maximum is only at 0.")


@paper(2)
def p_open_interval():
    return ("Let $f(x)=x^2$ for $x$ in the **open** interval $(-1,2)$. Which statement is correct?", ask(
        "$f$ has the absolute minimum 0 and no absolute maximum", "$f$ has the absolute minimum 0 and the absolute maximum 4", "$f$ has the absolute minimum 1 and the absolute maximum 4", "$f$ has neither an absolute minimum nor an absolute maximum"),
        "**Minimum.** $x=0$ is inside, and $f(0)=0$ is the smallest value. **Maximum.** The values come as near to 4 as you like for $x\\to2$, but 2 does not belong to the interval. **So** there is no largest value. On the closed interval $[-1,2]$ the maximum would be 4.")


@paper(2, 7, 9)
def p_reversed_inversions(n, k):
    t = n * (n - 1) // 2
    seen = {t - inversions(p) for p in permutations(range(n)) if inversions(p) == k}
    assert seen == {t - k}
    return ("An array of %d different keys has %d inversions. How many inversions has the array when it is written **backwards**?" % (n, k), N(t - k, k, t, t + k if t + k != t else 1),
        "**All pairs.** $\\binom%d2=%d$. **One pair.** It is in the wrong order either in the array or in the reversed array, never in both. **Subtract.** $%d-%d=%d$." % (n, t, t, k, t - k))


@paper(2, 6)
def p_far_swap(n):
    a = list(range(1, n + 1))
    a[0], a[-1] = a[-1], a[0]
    v = inversions(a)
    return ("In the sorted array $[1,2,\\dots,%d]$ the first and the last key are exchanged. How many swaps of neighbours does insertion sort then need?" % n, N(v, 1, n - 1, n * (n - 1) // 2),
        "**The array.** $%s$. **Inversions.** The %d in front is larger than %d keys behind it. The 1 at the end is smaller than %d keys before it. The pair (%d, 1) was counted twice. **Count.** $%d+%d-1=%d$. One far swap can cost many swaps of neighbours." % (lst(a), n, n - 1, n - 1, n, n - 1, n - 1, v))


@paper(2, 5)
def p_mean_inversions(n):
    ps = list(permutations(range(n)))
    v = F(sum(map(inversions, ps)), len(ps))
    return ("All $%d!$ orders of %d different keys are equally likely. What is the **mean** number of swaps that insertion sort makes?" % (n, n), N(v, n * (n - 1) // 2, F(n - 1, 2), F(n * n, 2)),
        "**Swaps = inversions.** There are $\\binom%d2=%d$ pairs. **One pair** stands in the wrong order in half of all orders. **Mean.** $%d\\cdot\\tfrac12=%s$. The number %d belongs to the reversed list, the worst case." % (n, n * (n - 1) // 2, n * (n - 1) // 2, fr(v), n * (n - 1) // 2))


@paper(2, 8, 3)
def p_some_multiple(n, m):
    c = sum(1 for s in subsets(n) if any(x % m == 0 for x in s))
    k = n // m
    return ("How many subsets of $\\{1,2,\\dots,%d\\}$ contain **at least one** multiple of %d?" % (n, m), N(c, 2 ** (n - k), 2 ** k - 1, 2 ** n - 1),
        "**Multiples of %d.** %s. **None of them.** The other %d numbers are free: $2^{%d}=%d$ subsets. **Subtract.** $2^{%d}-2^{%d}=%d-%d=%d$. The number %d counts the opposite." % (
            m, " and ".join(str(m * i) for i in range(1, k + 1)), n - k, n - k, 2 ** (n - k), n, n - k, 2 ** n, 2 ** (n - k), c, 2 ** (n - k)))


@paper(2, 6, 2)
def p_smallest_is(n, m):
    s = [x for x in subsets(n) if x]
    v = F(sum(1 for x in s if min(x) == m), len(s))
    return ("A **non-empty** subset of $\\{1,2,\\dots,%d\\}$ is chosen at random. What is the probability that its smallest element is %d?" % (n, m), N(v, F(2 ** (n - m), 2 ** n), F(1, n), F(2 ** (n - m) - 1, 2 ** n - 1)),
        "**What is fixed?** 1 is not in the set, 2 is in it. **What is free?** The numbers 3 to %d: $2^{%d}=%d$ sets. **All sets.** $2^{%d}-1=%d$ non-empty ones. **Probability.** $%s$. <1> forgets that the empty set is not allowed, and <3> also leaves out the set $\\{2\\}$." % (n, n - m, 2 ** (n - m), n, 2 ** n - 1, fr(v)))


@paper(2, 7, 3)
def p_triples_even(n, k):
    t = [s for s in combinations(range(1, n + 1), k)]
    c = sum(1 for s in t if any(x % 2 == 0 for x in s))
    o = (n + 1) // 2
    return ("How many subsets with exactly **three** elements has $\\{1,2,\\dots,%d\\}$ whose product is even?" % n, N(c, comb(o, k), comb(n, k), 2 ** n - 2 ** o),
        "**All triples.** $\\binom%d3=%d$. **Odd product.** All three from the %d odd numbers: $\\binom%d3=%d$. **Subtract.** $%d-%d=%d$. <3> counts subsets of every size." % (n, comb(n, k), o, o, comb(o, k), comb(n, k), comb(o, k), c))


@paper(2, 4)
def p_nested_subsets(n):
    s = subsets(n)
    c = sum(1 for a in s for b in s if set(a) <= set(b))
    return ("How many pairs $(A,B)$ of subsets of $\\{1,2,3,%d\\}$ satisfy $A\\subseteq B$?" % n, N(c, 4 ** n, 2 ** n, comb(2 * n, n)),
        "**Look at one number.** It has three allowed places: in both sets, only in $B$, or in neither. The fourth place, only in $A$, is forbidden. **All numbers.** $3^{%d}=%d$. <1> would allow all four places." % (n, c))


@paper(2)
def p_max_quad():
    A = [[2, 2], [2, 5]]
    assert det(lin((1, A), (-6, eye(2)))) == 0 and trace(A) == 7
    return ("What is the largest value of $x^TAx$ over all unit vectors $x$, for $A=%s$?" % mat(A), N(6, 5, 7, 9),
        "**Largest value = largest eigenvalue.** **Find it.** Sum 7 and product $2\\cdot5-2\\cdot2=6$: the eigenvalues are 6 and 1. **Answer.** 6, reached along $(1,2)$. The number 5 is only the value at $(0,1)$, 7 is the trace, and 9 is $x^TAx$ at $x=(0,1)$ plus the two entries beside the diagonal.")


@paper(2, (1, 3), 4)
def p_scaled_sphere(d, r2):
    return ("$A=%s$. What is the largest value of $x^TAx$ over all $x$ with $x^Tx=%d$?" % (mat([[d[0], 0], [0, d[1]]]), r2), N(max(d) * r2, max(d), max(d) * 2, r2),
        "**Unit vectors.** The largest value is the largest eigenvalue, %d. **Here** $x=%du$ with a unit vector $u$, because $x^Tx=%d$. **Scale.** $x^TAx=%d\\,u^TAu$, so the largest value is $%d\\cdot%d=%d$. The factor enters **squared**: <2> multiplies only once." % (max(d), int(sqrt(r2)), r2, r2, r2, max(d), max(d) * r2))


@paper(2, 4)
def p_positive_for(n):
    for c, pos in ((n + 1, True), (n, False), (2, False)):
        B = lin((c, eye(n)), (-1, [[1] * n] * n))
        assert (quad(B, [1] * n) > 0) == pos
    return ("Let $B=cI_%d-\\mathbf{1}\\mathbf{1}^T$ with $\\mathbf{1}\\in\\mathbb{R}^%d$. For which $c$ is $x^TBx>0$ for **every** $x\\ne0$?" % (n, n), ask("$c>%d$" % n, "$c>1$", "$c>0$", "$c>\\tfrac1%d$" % n),
        "**Eigenvalues of $\\mathbf{1}\\mathbf{1}^T$.** %d along $\\mathbf{1}$, and 0 for the vectors perpendicular to it. **Eigenvalues of $B$.** $c-%d$ and $c$. **All positive** needs $c>%d$. Test $x=\\mathbf{1}$: $x^TBx=%dc-%d$, which is negative for $c=2$." % (n, n, n, n, n * n))


@paper(2, (2, 3, 6))
def p_best_dot(u):
    s = int(dot(u, u))
    return ("Let $u=%s$. What is the largest value of $(u^Tx)^2$ over all unit vectors $x\\in\\mathbb{R}^3$?" % vec(u), N(s, int(sqrt(s)), sum(u), max(u) ** 2),
        "**Write it as a form.** $(u^Tx)^2=x^T(uu^T)x$. **Eigenvalues of $uu^T$.** $u^Tu=%d$ along $u$, else 0. **Largest.** %d, for $x=u/\\lVert u\\rVert$. The number %d is $\\lVert u\\rVert$, the largest value of $u^Tx$ without the square, and %d belongs to the unit vector $(0,0,1)$." % (s, s, int(sqrt(s)), max(u) ** 2))


@paper(2, 4, 1, (F(11, 2), 3, 4, 5))
def p_not_reachable(a, b, vals):
    lo, hi = a - b, a + b
    ok = [not lo <= v <= hi for v in vals]
    return ("Let $A=%s$. Which number is **not** a value of $x^TAx$ for any unit vector $x\\in\\mathbb{R}^2$?" % mat([[a, b], [b, a]]), [("$%g$" % float(v), k) for v, k in zip(vals, ok)],
        "**Eigenvalues.** $%d-%d=%d$ along $(1,-1)$ and $%d+%d=%d$ along $(1,1)$. **All values.** While $x$ turns round the circle, $x^TAx$ takes every number from %d to %d, the ends included. **Outside.** Only $5.5$." % (a, b, lo, a, b, hi, lo, hi))


# ======================================================================================= S3 · Day 3
@paper(3, 10, 4, 3)
def p_grid_runs(k, a, b):
    return ("%d-fold cross-validation compares every combination of %d values of one setting with %d values of another. How many times is a model trained, before the final training on all the data?" % (k, a, b), N(k * a * b, k * (a + b), a * b, (k - 1) * a * b),
        "**Combinations.** $%d\\cdot%d=%d$ candidates. **Each candidate** is trained once for each fold: %d times. **Together.** $%d\\cdot%d=%d$. <1> adds the two settings, but every value of one is tried with every value of the other." % (a, b, a * b, k, a * b, k, k * a * b))


@paper(3, ((1, "P"), (2, "P"), (4, "Q"), (8, "P"), (13, "Q"), (15, "Q")), 3)
def p_loocv_three(d, k):
    miss, say = 0, []
    for i, (x, c) in enumerate(d):
        o = sorted((abs(x - u), v) for j, (u, v) in enumerate(d) if j != i)
        assert o[k - 1][0] < o[k][0] or o[k - 1][1] == o[k][1], (x, o)
        got = [v for _, v in o[:k]]
        g = max(set(got), key=got.count)
        miss += g != c
        say.append("%d gets %s" % (x, g))
    return ("""%s

A classifier takes the majority of the **three** nearest training samples (distance $|x-x'|$). It is judged by leave-one-out cross-validation. How many of the 6 samples are classified wrongly?""" % bare(["$x$"] + [str(x) for x, _ in d], [["Class"] + [c for _, c in d]]), N(miss, miss + 1, miss + 2, 0),
        "**Leave the sample out** and look at its three nearest neighbours among the others. **One by one.** %s. **Compare with the true classes.** %d wrong. A sample must never vote for itself." % (", ".join(say), miss))


@paper(3, (1, 4, 7))
def p_loocv_mean(y):
    n = len(y)
    e = [y[i] - F(sum(y) - y[i], n - 1) for i in range(n)]
    v = sum(x * x for x in e) / n
    m = F(sum(y), n)
    t = sum((a - m) ** 2 for a in y) / n
    return ("A model answers every question with the **mean** of its training values. The data are $y=%s$. What is the mean squared error by leave-one-out cross-validation?" % ", ".join(map(str, y)), N(float(v), t, float(sum(x * x for x in e)), 0),
        "**Leave one out, take the mean of the other two.** %s. **Errors.** $%s$. **Mean of the squares.** $%s$. The number %s is the error on the training data itself: it is smaller, because each value helped to make its own answer." % (
            ", ".join("%d: $%g$" % (y[i], float(y[i] - e[i])) for i in range(n)), ",\\ ".join("%g" % float(x) for x in e), "%g" % float(v), fr(t)))


@paper(3, ((1, "a"), (2, "b"), (3, None), (4, "a")), (("a", 10), ("b", 20), ("c", 30)))
def p_null_join(R, S):
    n = len(rows_of([("R", "K A", R), ("S", "A V", S)], "SELECT * FROM R, S WHERE R.A = S.A"))
    return ("""%s

%s

How many rows does `SELECT * FROM R, S WHERE R.A = S.A` return?""" % (table("R", "K A", R), table("S", "A V", S)), N(n, 4, 12, 5),
        "**Row by row of R.** $K=1$ finds a, $K=2$ finds b, $K=4$ finds a. **NULL.** A comparison with NULL is unknown, not true, so $K=3$ finds nothing. **Count.** %d. The row c of S has no partner and is lost too. The full product would have $4\\cdot3=12$ rows." % n)


@paper(3, 5, 4)
def p_missing_join(a, b):
    R = [(i, i % 2) for i in range(1, a + 1)]
    S = [(i, i) for i in range(1, b + 1)]
    n = len(rows_of([("R", "K F", R), ("S", "K G", S)], "SELECT * FROM R, S WHERE R.F = 1"))
    q1 = sum(f for _, f in R)
    return ("$R$ has %d rows, and in %d of them $F=1$. $S$ has %d rows. How many rows does `SELECT * FROM R, S WHERE R.F = 1` return?" % (a, q1, b), N(n, q1, a * b, min(q1, b) + b),
        "**No join condition.** The query never compares R with S, so every row of R meets every row of S. **After the filter.** %d rows of R are left. **Product.** $%d\\cdot%d=%d$. <1> would need a condition that gives each row of R one partner." % (q1, q1, b, n))


@paper(3, (("p", 5, "x"), ("q", 12, "y"), ("r", 20, "x"), ("s", 8, "y"), ("t", 15, "z")))
def p_not_or(R):
    q = "SELECT * FROM R WHERE NOT (B > 10 OR C = 'x')"
    n = len(rows_of([("R", "A B C", R)], q))
    w = len(rows_of([("R", "A B C", R)], "SELECT * FROM R WHERE NOT B > 10 OR NOT C = 'x'"))
    return ("""%s

How many rows does `%s` return?""" % (table("R", "A B C", R), q), N(n, w, 3, 0),
        "**Move the NOT inside.** NOT ($p$ OR $q$) is (NOT $p$) AND (NOT $q$). **So** the row needs $B\\le10$ **and** $C\\ne x$. **Check.** Only s, with 8 and y. **Count.** %d. Keeping the OR after moving the NOT gives %d rows." % (n, w))


@paper(3, 3)
def p_sigmoid_log(k):
    assert abs(sig(log(k)) - k / (k + 1)) < 1e-12
    return ("Let $f(x)=\\dfrac{1}{1+e^{-x}}$. What is $f(\\ln%d)$?" % k, N(F(k, k + 1), F(1, k + 1), k, F(1, k)),
        "**The exponential.** $e^{-\\ln%d}=\\tfrac1%d$. **Put it in.** $\\dfrac1{1+\\frac1%d}=\\tfrac%d%d$. **Check.** $\\ln%d>0$, so the value must lie between $\\tfrac12$ and 1. <1> is $f(-\\ln%d)$." % (k, k, k, k, k + 1, k, k))


@paper(3)
def p_sigmoid_back():
    assert abs(sig(log(4)) - .8) < 1e-12
    return ("Let $f(x)=\\dfrac{1}{1+e^{-x}}$. For which $a$ is $f(a)=0.8$?", ask("$a=\\ln4$", "$a=\\ln0.8$", "$a=\\ln1.25$", "$a=4$"),
        "**Turn it round.** $1+e^{-a}=\\tfrac1{0.8}=1.25$. **So** $e^{-a}=0.25$ and $a=\\ln4$. **Short way.** $a=\\ln\\tfrac{f}{1-f}=\\ln\\tfrac{0.8}{0.2}$. <3> forgets the logarithm: 4 is the ratio itself.")


@paper(3)
def p_log_sigmoid():
    h = 1e-6
    for x in (-1.3, .4, 2.2):
        assert abs((log(sig(x + h)) - log(sig(x - h))) / (2 * h) - (1 - sig(x))) < 1e-6
    return ("Let $f(x)=\\dfrac{1}{1+e^{-x}}$. What is the derivative of $\\ln f(x)$?", ask("$1-f(x)$", "$f(x)\\,(1-f(x))$", "$f(x)$", "$\\dfrac{1}{f(x)}$"),
        "**Chain rule.** $\\left(\\ln f\\right)'=\\dfrac{f'}{f}$. **Put in $f'=f(1-f)$.** $\\dfrac{f(1-f)}{f}=1-f$. <1> is $f'$ alone, and <3> forgets the inner derivative.")


@paper(3)
def p_shift_odds():
    x = log(.5)
    assert abs(sig(x) - 1 / 3) < 1e-12 and abs(sig(x + log(2)) - .5) < 1e-12
    return ("Let $f(x)=\\dfrac{1}{1+e^{-x}}$, and let $f(a)=\\tfrac13$. What is $f(a+\\ln2)$?", ask("$\\tfrac12$", "$\\tfrac23$", "$\\tfrac13+\\ln2$", "$\\tfrac16$"),
        "**The ratio** $\\tfrac{f}{1-f}$ is $e^{x}$. At $a$ it is $\\tfrac{1/3}{2/3}=\\tfrac12$. **Add $\\ln2$.** The ratio is multiplied by 2 and becomes 1. **Back.** $f=1-f$ gives $f=\\tfrac12$. <1> doubles the value $f$ instead of the ratio.")


@paper(3)
def p_tangent_height():
    return ("The tangent line to $f(x)=\\dfrac{1}{1+e^{-x}}$ at $x=0$ reaches the height 1 at", ask("$x=2$", "$x=1$", "$x=4$", "no $x$, because $f(x)<1$ for all $x$"),
        "**Point and slope.** $f(0)=\\tfrac12$ and $f'(0)=\\tfrac14$. **Line.** $y=\\tfrac12+\\tfrac x4$. **Height 1.** $\\tfrac x4=\\tfrac12$ gives $x=2$. The curve stays below 1, but its tangent line does not.")


@paper(3, (4, 9, 2))
def p_gram_distance(t):
    a, b, c = t
    d = a + b - 2 * c
    return ("For two vectors, $A_{ij}=x_i^Tx_j$ gives $A=%s$. What is the distance $\\lVert x_1-x_2\\rVert$?" % mat([[a, c], [c, b]]), ask("$3$", "$\\sqrt{13}$", "$\\sqrt{17}$", "$1$"),
        "**Multiply out.** $\\lVert x_1-x_2\\rVert^2=x_1^Tx_1-2x_1^Tx_2+x_2^Tx_2$. **Numbers.** $%d-2\\cdot%d+%d=%d$. **Root.** $%d$. <1> leaves the middle term out, <2> has its sign wrong, and <3> subtracts the lengths $3-2$." % (a, c, b, d, int(sqrt(d))))


@paper(3, (4, 9, 3))
def p_gram_angle(t):
    a, b, c = t
    assert F(c, 1) / 6 == F(1, 2)
    return ("For two vectors, $A_{ij}=x_i^Tx_j$ gives $A=%s$. What is the angle between $x_1$ and $x_2$?" % mat([[a, c], [c, b]]), ask("$60^\\circ$", "$30^\\circ$", "$45^\\circ$", "$90^\\circ$"),
        "**Lengths.** The diagonal holds the squares: $\\lVert x_1\\rVert=%d$, $\\lVert x_2\\rVert=%d$. **Cosine.** $\\tfrac{%d}{%d\\cdot%d}=\\tfrac12$. **Angle.** $60^\\circ$. Forgetting the roots would give $\\tfrac{3}{36}$, which is no known angle." % (int(sqrt(a)), int(sqrt(b)), c, int(sqrt(a)), int(sqrt(b))))


@paper(3, ([[1, 2], [2, 1]], [[2, 1], [1, 2]], [[1, 1], [1, 1]], [[4, 0], [0, 0]]))
def p_not_gram(ms):
    ok = [det(m) < 0 or m[0][0] < 0 or m[1][1] < 0 for m in ms]
    return ("Which matrix **cannot** be a matrix of dot products $A_{ij}=x_i^Tx_j$ of two real vectors?", [("$%s$" % mat(m), k) for m, k in zip(ms, ok)],
        "**The test.** $z^TAz=\\lVert Xz\\rVert^2$ is never negative, so $\\det A\\ge0$. **Determinants.** <0>: $-3$. <1>: 3. <2>: 0, two equal vectors. <3>: 0, the second vector is zero. **So** <0> is impossible: with length 1 each, the dot product cannot be 2.")


@paper(3, 12, 2)
def p_gram_scaled(d, k):
    return ("Three vectors in $\\mathbb{R}^5$ have the matrix $A_{ij}=x_i^Tx_j$ with $\\det A=%d$. Then $x_1$ is replaced by $%dx_1$. What is $\\det A$ now?" % (d, k), N(d * k * k, d * k, d, d * k ** 3),
        "**What changes?** The first row and the first column of $A$ are each multiplied by %d. **Determinant.** One factor for the row and one for the column: $%d\\cdot%d=%d$. **New value.** $%d\\cdot%d=%d$. <1> counts the row only." % (k, k, k, k * k, k * k, d, d * k * k))


@paper(3, 3, 5)
def p_gram_free(m, n):
    return ("$X$ is a $%d\\times%d$ matrix of rank %d. What is the dimension of the set of all $z$ with $X^TXz=0$?" % (m, n, m), N(n - m, 0, m, n),
        "**Same solutions.** $X^TXz=0$ gives $z^TX^TXz=\\lVert Xz\\rVert^2=0$, so $Xz=0$. **Dimension.** $n-\\operatorname{rank}X=%d-%d=%d$. <1> would hold for independent columns, but five columns in $\\mathbb{R}^3$ cannot be independent." % (n, m, n - m))


@paper(3, (2, 3, 4))
def p_orthogonal_columns(l):
    p = l[0] * l[1] * l[2]
    X = [[l[i] if i == j else 0 for j in range(3)] for i in range(3)] + [[0, 0, 0]]
    v = det(mm(T(X), X))
    return ("The three columns of the $4\\times3$ matrix $X$ are perpendicular to each other and have the lengths %d, %d and %d. What is $\\det(X^TX)$?" % l, N(v, p, sum(x * x for x in l), 0),
        "**Entries.** Beside the diagonal the dot products are 0. On it stand the **squares** of the lengths: %s. **Product.** $%s=%s$. <1> multiplies the lengths, <2> adds the squares. $XX^T$, of size $4\\times4$, would have the determinant 0." % (", ".join(str(x * x) for x in l), "\\cdot".join(str(x * x) for x in l), fr(v)))


@paper(3)
def p_stretch():
    G = [[5, 2], [2, 2]]
    assert det(lin((1, G), (-6, eye(2)))) == 0 and det(lin((1, G), (-1, eye(2)))) == 0
    return ("$X^TX=%s$. What is the largest length of $Xz$ over all unit vectors $z$?" % mat(G), ask("$\\sqrt6$", "$6$", "$\\sqrt5$", "$\\sqrt7$"),
        "**Square of the length.** $\\lVert Xz\\rVert^2=z^TX^TXz$. **Largest value.** The largest eigenvalue of $X^TX$: sum 7, product 6, so 6 and 1. **Length.** $\\sqrt6$. <1> forgets the root, and $\\sqrt5$ is only the length for $z=(1,0)$.")


# ======================================================================================= S4 · Day 4
@paper(4, 2000)
def p_search_max(n):
    m = max(bs_absent(n))
    return ("What is the largest number of three-way comparisons of binary search in a sorted array of %d keys?" % n, N(m, m - 1, m + 1, n // 2),
        "**Powers of two.** $2^{%d}=%d\\le%d<%d=2^{%d}$. **Rule.** $\\lfloor\\lg n\\rfloor+1=%d+1=%d$. **Why plus one?** After %d halvings one key is left, and it must still be compared." % (m - 1, 2 ** (m - 1), n, 2 ** m, m, m - 1, m, m - 1))


@paper(4, 7)
def p_search_mean(n):
    c = [len(bs_path(n, k)) for k in range(n)]
    v = F(sum(c), n)
    return ("Each of the %d keys of a sorted array is searched equally often by binary search. What is the **mean** number of three-way comparisons?" % n, N(v, 3, 2, F(sum(bs_absent(n)), n)),
        "**Found with 1 comparison:** 1 key. **With 2:** 2 keys. **With 3:** 4 keys. **Mean.** $\\dfrac{1\\cdot1+2\\cdot2+4\\cdot3}{%d}=%s$. The number 2 is the mean of 1, 2 and 3, which forgets that most keys lie deep." % (n, fr(v)))


@paper(4, 20, 4)
def p_keys_at_level(n, k):
    c = [len(bs_path(n, i)) for i in range(n)]
    v = c.count(k)
    return ("A sorted array has %d different keys. How many of them does binary search find with **exactly %d** three-way comparisons?" % (n, k), N(v, 2 ** k, c.count(k + 1), k),
        "**Levels.** One comparison finds 1 key, two find 2, three find 4, four find 8. **Do they exist?** $1+2+4+8=15\\le%d$, so the fourth level is full. **Answer.** %d. The other $%d-15=%d$ keys need five comparisons." % (n, v, n, c.count(k + 1)))


@paper(4, 45, ([20, 70, 50, 30, 45], [60, 25, 48, 20, 45], [10, 90, 30, 80, 45], [80, 60, 20, 40, 45]))
def p_impossible_path(y, seqs):
    def ok(s):
        lo, hi = float("-inf"), float("inf")
        for x in s:
            if not lo < x < hi:
                return False
            if x < y:
                lo = x
            elif x > y:
                hi = x
        return True
    bad = [not ok(s) for s in seqs]
    assert bad == [False, True, False, False]
    return ("Binary search looks for %d in a sorted array. Which list **cannot** be the keys it reads, in this order?" % y, [("$%s$" % ",\\ ".join(map(str, s)), b) for s, b in zip(seqs, bad)],
        "**Keep the limits.** After a smaller key everything must be larger than it, after a larger key everything must be smaller. **<1>** After 25 every key must be larger than 25, but 20 comes later. The other three stay between their limits; big jumps are allowed.")


@paper(4, 4, 10)
def p_positive_four(n, s):
    c = len(solutions(n, s, 1))
    return ("How many solutions has $x_1+x_2+x_3+x_4=%d$ in **positive** integers?" % s, N(c, len(solutions(n, s)), comb(s, n - 1), comb(s - 1, n)),
        "**Give 1 to each.** %d are left for %d variables that may be 0. **Stars and bars.** $\\binom{%d+3}{3}=\\binom93=%d$. **Short way.** Choose 3 of the 9 gaps between 10 stars. <1> counts the solutions with zeros." % (s - n, n, s - n, c))


@paper(4, 3, 8, 5)
def p_upper_bound(n, s, u):
    al = solutions(n, s)
    c = sum(1 for x in al if max(x) <= u)
    w = comb(s - u - 1 + n - 1, n - 1)
    return ("How many solutions has $x_1+x_2+x_3=%d$ in integers with $0\\le x_i\\le%d$?" % (s, u), N(c, len(al), len(al) - w, comb(s - 1, n - 1)),
        "**Without the upper limit.** $\\binom{10}2=%d$. **One variable too large.** Give it 6 first: 2 are left, $\\binom42=%d$ ways. Two variables cannot both reach 6. **Subtract for each of the three.** $%d-3\\cdot%d=%d$. <2> subtracts only once." % (len(al), w, len(al), w, c))


@paper(4, 5, 3)
def p_different_gifts(g, c):
    return ("%d **different** gifts are given to %d children, and a child may get any number of them, also none. In how many ways?" % (g, c), N(c ** g, g ** c, comb(g + c - 1, c - 1), comb(g, c)),
        "**Different gifts** are not stars and bars. **One gift** has %d choices. **All gifts.** $%d^{%d}=%d$. <1> has the base and the exponent the wrong way round. <2> would be right for **equal** gifts, where only the numbers count." % (c, c, g, c ** g))


@paper(4, 3, 12)
def p_even_parts(n, s):
    c = sum(1 for x in solutions(n, s) if all(v % 2 == 0 for v in x))
    return ("How many solutions has $x_1+x_2+x_3=%d$ in non-negative **even** integers?" % s, N(c, len(solutions(n, s)), comb(s // 2 - 1, 2), comb(s - 1, 2)),
        "**Write** $x_i=2y_i$. **New equation.** $y_1+y_2+y_3=%d$ with $y_i\\ge0$. **Count.** $\\binom{%d}{2}=%d$. <2> would need $y_i\\ge1$, and <1> forgets the word “even”." % (s // 2, s // 2 + 2, c))


TREE = [[6, 9, 7], [5, 8, 10], [8, 4, 3]]


@paper(4, TREE)
def p_leaves_read(t):
    v, r = alphabeta(t)
    return ("The root is a MAX node, and its three children are MIN nodes with the leaves $%s$ from left to right. How many leaves does alpha-beta pruning read?" % ",\\ ".join("(%s)" % ",".join(map(str, c)) for c in t), N(len(r), 9, 5, 7),
        "**First child.** All 3 leaves: value 6, so $\\alpha=6$. **Second child.** The leaf 5 is $\\le6$: stop after 1 leaf. **Third child.** 8 is no reason to stop, then $4\\le6$: stop after 2 leaves. **Together.** $3+1+2=%d$. The root value is %d." % (len(r), v))


@paper(4, [[[3, 8], [5, 2]], [[7, 1], [9, 6]]])
def p_three_levels(t):
    v = alphabeta(t)[0]
    w = alphabeta(t, False)[0]
    return ("The root is a **MAX** node, its two children are MIN nodes, and their children are MAX nodes with two leaves each: $\\{(3,8),(5,2)\\}$ on the left and $\\{(7,1),(9,6)\\}$ on the right. What is the minimax value of the root?", N(v, 9, w, 5),
        "**Lowest MAX nodes.** 8 and 5 on the left, 7 and 9 on the right. **MIN nodes.** $\\min(8,5)=5$ and $\\min(7,9)=7$. **Root.** $\\max(5,7)=%d$. <1> is the largest leaf: MIN will not let MAX reach it." % v)


@paper(4, [[7, 5], [4, 9], [6, 2]])
def p_skipped_leaves(t):
    r = alphabeta(t)[1]
    assert r == [7, 5, 4, 6, 2]
    return ("The root is a MAX node. Its children are MIN nodes with the leaves $(7,5),\\ (4,9),\\ (6,2)$ from left to right. Which leaves does alpha-beta pruning **not** read?", ask("Only 9", "9 and 2", "9, 6 and 2", "Only 2"),
        "**First child.** $\\min(7,5)=5$, so $\\alpha=5$. **Second child.** $4\\le5$: stop, 9 is not read. **Third child.** $6>5$ is no reason to stop, so 2 is read as well. **Skipped.** Only 9. A cut needs a leaf that is $\\le\\alpha$, and it can only skip leaves that come **after** it.")


@paper(4)
def p_pruning_effect():
    return ("The children of the nodes of a game tree are put into another order. What can change when alpha-beta pruning is run again?", ask(
        "The number of leaves that are read, but not the root value", "The root value, but not the number of leaves that are read", "Both the root value and the number of leaves", "Neither of them"),
        "**Root value.** It is a maximum of minima, and these do not depend on the order. Pruning skips only leaves that cannot change it. **Work.** If the good moves come first, the limits become sharp early and more leaves are skipped. **So** only the work changes.")


@paper(4, (6, 3, 8, 4))
def p_value_is_x(xs):
    ok = [alphabeta([[5, 8], [x, 7]])[0] == x for x in xs]
    return ("The root is a MAX node with two MIN children. Their leaves are $(5,8)$ and $(x,7)$. For which $x$ is the root value equal to $x$?", [("$x=%d$" % x, k) for x, k in zip(xs, ok)],
        "**Children.** $\\min(5,8)=5$ and $\\min(x,7)$. **Root.** $\\max(5,\\min(x,7))$. **It equals $x$** only if $5\\le x\\le7$: below 5 the first child wins, above 7 the leaf 7 is smaller. **So** $x=6$. For $x=8$ the root value is 7.")


@paper(4, 4, 9, (10, 3, 5, 8))
def p_window(a, b, xs):
    ok = [x >= b for x in xs]
    return ("Alpha-beta pruning reaches a **MAX** node with $\\alpha=%d$ and $\\beta=%d$. Its first child returns the value $v$. For which $v$ are the other children skipped?" % (a, b), [("$v=%d$" % x, k) for x, k in zip(xs, ok)],
        "**A MAX node can only grow.** Its value will be at least $v$. **Who stops it?** The MIN node above already has a choice worth %d. It will not come here if the value is $\\ge%d$. **So** $v=10$. A small value such as 3 stops a MIN node, not a MAX node." % (b, b))


@paper(4, (1, 2, 3), (2, 3, 7))
def p_fit_origin(x, y):
    w = dot(x, y) / dot(x, x)
    r = [F(b, a) for a, b in zip(x, y)]
    return ("The model $y=wx$ is fitted by least squares to the points $(1,2),\\ (2,3),\\ (3,7)$. What is the best $w$?", N(w, F(sum(y), sum(x)), sum(r) / 3, F(5, 2)),
        "**Two sums.** $\\sum xy=2+6+21=29$ and $\\sum x^2=1+4+9=14$. **Divide.** $w=\\tfrac{29}{14}\\approx2.07$. <1> is $\\tfrac{\\sum y}{\\sum x}$, <2> is the mean of the three ratios, and <3> is the slope of a line that may also have an intercept.")


@paper(4, (1, 2, 3, 6), (3, 2, 5, 10))
def p_fit_intercept(x, y):
    n = len(x)
    mx, my = F(sum(x), n), F(sum(y), n)
    sxy, sxx = sum((a - mx) * (b - my) for a, b in zip(x, y)), sum((a - mx) ** 2 for a in x)
    b = sxy / sxx
    a = my - b * mx
    return ("The model $y=a+bx$ is fitted by least squares to $(1,3),\\ (2,2),\\ (3,5),\\ (6,10)$. What is the best slope $b$?", N(b, dot(x, y) / dot(x, x), F(sum(y), sum(x)), F(y[-1] - y[0], x[-1] - x[0])),
        "**Means.** $\\bar x=%s$ and $\\bar y=%s$. **Deviations.** $\\sum(x-\\bar x)(y-\\bar y)=%s$ and $\\sum(x-\\bar x)^2=%s$. **Slope.** $b=%s$. **Intercept.** $a=\\bar y-b\\bar x=%s$. <1> forgets the intercept: it uses $\\tfrac{\\sum xy}{\\sum x^2}$." % (fr(mx), fr(my), fr(sxy), fr(sxx), fr(b), fr(a)))


@paper(4)
def p_point_on_line():
    x, y = [1, 2], [1, 5]
    w = dot(x, y) / dot(x, x)
    assert dot(x + [4], y + [4 * w]) / dot(x + [4], x + [4]) == w
    return ("The model $y=wx$ is fitted by least squares, and the best slope is $w$. Then a new point $(x_0,wx_0)$ with $x_0\\ne0$ is added and the model is fitted again. What happens to the best slope?", ask(
        "It stays the same", "It becomes larger if $x_0>0$", "It moves towards 0", "It cannot be known without the data"),
        "**The new point lies on the old line,** so its squared error is 0 for $w$. **For any other slope** the old errors are larger and the new one is not 0. **So** $w$ is still best. **In formulas.** $\\tfrac{S+wx_0^2}{Q+x_0^2}=w$, because $S=wQ$.")


@paper(4, (1, 2, 3), 5)
def p_move_a_point(x, d):
    q = sum(a * a for a in x)
    v = F(x[-1] * d, q)
    return ("The model $y=wx$ is fitted by least squares to three points with $x=1,2,3$. The $y$ of the point with $x=3$ is raised by %d. By how much does the best $w$ grow?" % d, N(v, F(d, q), F(d, 3), d),
        "**Formula.** $w=\\dfrac{\\sum xy}{\\sum x^2}$. **What changes?** Only the top, by $3\\cdot%d=%d$. **Bottom.** $1+4+9=%d$. **Growth.** $%s$. A point far from 0 pulls more: the same change at $x=1$ would move $w$ by $%s$ only." % (d, 3 * d, q, fr(v), fr(F(d, q))))


# ======================================================================================= S5 · Week 3 repair
@paper(5, (("Ann", "x"), ("Ann", "y"), ("Ann", "z"), ("Bob", "x"), ("Bob", "z"), ("Cid", "x"), ("Cid", "y"), ("Dan", "z")), ("x", "y"))
def p_division(r, s):
    n = sorted({a for a, _ in r})
    k = [a for a in n if all((a, b) in r for b in s)]
    return ("""%s

$s(skill)$ holds the values %s. How many tuples has $r\\div s$?""" % (table("r", "name skill", r), " and ".join(s)), N(len(k), len(n), 1, 3),
        "**The question.** Which names stand with **every** skill of $s$? **Check.** Ann has x and y, Bob lacks y, Cid has both, Dan has neither. **Count.** %d. More skills than needed, like Ann's z, do no harm. Counting the names with at least one of the skills gives 3." % len(k))


@paper(5)
def p_select_union():
    return ("Which expression is equal to $\\sigma_{p\\,\\vee\\,q}(r)$ for every relation $r$ and all conditions $p$ and $q$?", ask(
        "$\\sigma_p(r)\\cup\\sigma_q(r)$", "$\\sigma_p(\\sigma_q(r))$", "$\\sigma_p(r)\\cap\\sigma_q(r)$", "$r\\setminus\\sigma_{p\\wedge q}(r)$"),
        "**Or.** A tuple stays if it meets $p$, or $q$, or both: the union. **And.** <1> and <2> both keep only the tuples that meet the two conditions, which is $\\sigma_{p\\wedge q}(r)$. **<3>** keeps the tuples that miss at least one condition, also those that miss both.")


@paper(5, ((1, 5), (1, 6), (2, 5), (3, 9)), ((1, 7), (1, 8), (2, 7), (2, 9), (4, 1)))
def p_join_no_key(R, S):
    n = sum(1 for a in R for b in S if a[0] == b[0])
    return ("""%s

%s

How many tuples has $r\\bowtie s$?""" % (table("r", "A B", R), table("s", "A C", S)), N(n, 3, 4, 20),
        "**Shared column.** $A$, and it is a key of neither table. **Multiply for each value.** $A=1$: $2\\cdot2=4$. $A=2$: $1\\cdot2=2$. 3 and 4 have no partner. **Add.** %d. The limit “at most as many rows as $r$” holds only if $A$ is a key of $s$." % n)


@paper(5)
def p_double_difference():
    A, B = {1, 2, 3}, {2, 3, 4}
    assert A - (A - B) == A & B
    return ("$A$ and $B$ are relations with the same attributes. What is $A\\setminus(A\\setminus B)$?", ask("$A\\cap B$", "$A\\cup B$", "$B\\setminus A$", "$B$"),
        "**Inside.** $A\\setminus B$ is the part of $A$ that is not in $B$. **Take it away from $A$.** The part of $A$ that **is** in $B$ is left: $A\\cap B$. **Test.** $A=\\{1,2,3\\}$, $B=\\{2,3,4\\}$: $A\\setminus\\{1\\}=\\{2,3\\}$. <3> holds only if $B\\subseteq A$.")


@paper(5)
def p_degree_attribute():
    return ("A person can have several degrees, and each degree has a title, a college and a year. How is the attribute **degree** of the entity set $person$ described?", ask(
        "Composite and multivalued", "Composite and derived", "Multivalued, but not composite", "Derived and multivalued"),
        "**Several values?** Yes, one for each degree: multivalued. **Parts?** Title, college and year: composite. **Computed from another attribute?** No, so it is not derived. The two words answer different questions, and an attribute can be both.")


@paper(5, ((1, None), (2, 1), (3, 1), (4, 2), (5, 3), (6, 1)), 1)
def p_set_null(rows, d):
    n = sum(1 for a, b in rows if a != d and (b is None or b == d))
    return ("""%s

$mgr$ references the primary key $id$ of the same table with **ON DELETE SET NULL**. The row with $id=%d$ is deleted. How many rows have $mgr=$ NULL afterwards?""" % (table("staff", "id mgr", rows), d), N(n, 0, 1, 5),
        "**SET NULL** deletes only the row itself. **Who pointed to it?** The rows 2, 3 and 6: their $mgr$ becomes NULL. **The rest.** 4 and 5 point to rows that still exist. **Count.** %d. With CASCADE all five other rows would have been deleted." % n)


@paper(5)
def p_x_abs():
    h = 1e-6
    for x in (-2., -.3, 0., 1.5):
        g = lambda t: t * abs(t)
        assert abs((g(x + h) - g(x - h)) / (2 * h) - 2 * abs(x)) < 1e-5
    return ("What is the derivative of $f(x)=x\\,|x|$ for $x\\in\\mathbb{R}$?", ask("$2|x|$ for every $x$", "$2x$ for every $x$", "$2|x|$ for $x\\ne0$, and it does not exist at 0", "$|x|$ for every $x$"),
        "**Two pieces.** $x^2$ for $x\\ge0$ with the slope $2x$, and $-x^2$ for $x<0$ with the slope $-2x$. **Together.** $2|x|$. **At 0.** $\\tfrac{h|h|}{h}=|h|\\to0$, so the derivative exists and is 0. The factor $x$ removes the corner of $|x|$.")


@paper(5)
def p_limit_at_zero():
    from math import sin
    assert abs((3e-4 - sin(1e-4)) / (1e-4 + sin(1e-4)) - 1) < 1e-6
    return ("What is $\\displaystyle\\lim_{x\\to0}\\frac{3x-\\sin x}{x+\\sin x}$?", N(1, 3, 0, 2),
        "**Divide by $x$.** $\\dfrac{3-\\frac{\\sin x}x}{1+\\frac{\\sin x}x}$. **For $x\\to0$** the quotient $\\tfrac{\\sin x}x$ goes to 1. **Limit.** $\\tfrac{3-1}{1+1}=1$. The number 3 is the limit for $x\\to\\infty$, where $\\tfrac{\\sin x}x$ goes to 0. Look first where $x$ goes.")


@paper(5)
def p_square_hump():
    f = lambda x: x * x * exp(-x)
    assert max(f(k / 100) for k in range(2000)) <= f(2) + 1e-12
    return ("What is the absolute maximum value of $f(x)=x^2e^{-x}$ on $[0,\\infty)$?", ask("$\\dfrac{4}{e^2}$", "$2$", "$\\dfrac1e$", "It does not exist"),
        "**Derivative.** $f'(x)=x(2-x)e^{-x}$. **Signs.** $+$ on $(0,2)$ and $-$ after 2. **So** the maximum is at $x=2$. **Value.** $f(2)=4e^{-2}\\approx0.54$. <1> is the point, not the value. <2> is $f(1)$.")


@paper(5)
def p_triple_root():
    p = [0, 0, 0, 0, -5, 1]
    assert kind(der(p), 0) == "max" and kind(der(p), 4) == "min"
    return ("Let $f(x)=x^5-5x^4$. What happens at $x=0$?", ask("A local maximum", "A local minimum", "No extreme value, because $f''(0)=0$", "No extreme value, because $f'$ keeps its sign"),
        "**Factor.** $f'(x)=5x^4-20x^3=5x^3(x-4)$. **Near 0** the factor $x-4$ is negative and $x^3$ changes its sign. **Signs of $f'$.** $+$ before and $-$ after 0: a local maximum. $f''(0)=0$ says nothing. The power 3 is odd; with $x^2$ in its place the sign would stay.")


@paper(5)
def p_two_halves():
    T_ = {1: 1}
    for k in range(1, 12):
        T_[2 ** k] = 2 * T_[2 ** (k - 1)] + 1
    assert T_[1024] == 2047
    return ("$T(1)=1$ and $T(n)=2T(n/2)+1$ for $n=2,4,8,\\dots$ What is $T(n)$?", ask("$\\Theta(n)$", "$\\Theta(\\lg n)$", "$\\Theta(n\\lg n)$", "$\\Theta(1)$"),
        "**Unroll.** 1 call, then 2, then 4, down to $n$ calls of size 1. **Add.** $1+2+4+\\dots+n=2n-1$. **So** $\\Theta(n)$. <1> belongs to $T(n)=T(n/2)+1$, with one half only, and <2> to $T(n)=2T(n/2)+n$.")


@paper(5, "x = [1, 2]\ny = [x, x[:]]\nx.append(3)\ny[1].append(4)\nprint(y)")
def p_alias_or_copy(code):
    out = run(code)
    o = ["[[1, 2, 3], [1, 2, 4]]", "[[1, 2, 3, 4], [1, 2, 3, 4]]", "[[1, 2], [1, 2, 4]]", "[[1, 2, 3], [1, 2, 3, 4]]"]
    return ("""What is printed?
```python
%s
```""" % code, [("`%s`" % x, x == out) for x in o],
        "**Same list.** `y[0]` is `x` itself, so `x.append(3)` is seen there. **Own list.** `x[:]` made a copy with 1 and 2 before the append, so `y[1]` does not get the 3. **Last append.** It changes only the copy. **Result.** `%s`." % out)


@paper(5, 2, 3)
def p_ids_left(b, d):
    full = [sum(b ** i for i in range(k + 1)) for k in range(d)]
    v = sum(full) + d + 1
    return ("Every node of a tree has 2 children, and the only goal is the **leftmost** node of depth 3. Iterative deepening with the limits 0, 1, 2, 3 tests a node when it is removed. How many removals are made, the goal included?", N(v, d + 1, sum(full), sum(full) + 15),
        "**Limits 0, 1, 2.** No goal inside, so each round removes its whole tree: $1+3+7=11$. **Limit 3.** Depth-first goes straight down the left side: 4 nodes. **Together.** %d. <1> counts the last round only, and <3> forgets that the last round stops at the goal." % v)


@paper(5)
def p_negate_formula():
    return ("Which formula is equivalent to $\\neg\\,\\exists x\\,\\forall y\\,\\big(P(x,y)\\to Q(y)\\big)$?", ask(
        "$\\forall x\\,\\exists y\\,\\big(P(x,y)\\wedge\\neg Q(y)\\big)$", "$\\forall x\\,\\exists y\\,\\big(P(x,y)\\to\\neg Q(y)\\big)$", "$\\exists x\\,\\forall y\\,\\big(P(x,y)\\wedge\\neg Q(y)\\big)$", "$\\forall x\\,\\exists y\\,\\big(\\neg P(x,y)\\wedge Q(y)\\big)$"),
        "**Move the $\\neg$ to the right.** $\\exists$ becomes $\\forall$, $\\forall$ becomes $\\exists$. **Negate the implication.** $\\neg(P\\to Q)$ is $P\\wedge\\neg Q$. <1> negates only the second part and keeps the arrow. <2> forgets to turn the quantifiers.")


@paper(5)
def p_only_if():
    return ("“A page is shown **only if** the user is signed in.” Which sentence says the same?", ask(
        "If the user is not signed in, the page is not shown.", "If the user is signed in, the page is shown.", "If the page is not shown, the user is not signed in.", "The page is shown, or the user is signed in."),
        "**“$p$ only if $q$”** means $p\\to q$: shown implies signed in. **Contrapositive.** $\\neg q\\to\\neg p$: not signed in implies not shown. <1> is the converse and <2> the inverse. They say the same as each other, but not the same as the sentence.")


@paper(5)
def p_length_kept():
    Q = [[F(3, 5), 0], [F(4, 5), 0], [0, 1]]
    assert mm(T(Q), Q) == eye(2)
    y = [4, -3, 0]
    assert dot(mv(T(Q), y), mv(T(Q), y)) < dot(y, y)
    return ("$Q$ is a $3\\times2$ matrix with orthonormal columns. Which statement is true for **all** $x\\in\\mathbb{R}^2$ and $y\\in\\mathbb{R}^3$?", ask(
        "$\\lVert Qx\\rVert=\\lVert x\\rVert$", "$\\lVert Q^Ty\\rVert=\\lVert y\\rVert$", "$QQ^Ty=y$", "$Qx=0$ for some $x\\ne0$"),
        "**Use $Q^TQ=I_2$.** $\\lVert Qx\\rVert^2=x^TQ^TQx=x^Tx$, so lengths are kept. **The other way** a part of $y$ can be lost: if $y$ is perpendicular to both columns, $Q^Ty=0$. That is a counterexample to <1> and <2>. **Independent columns** rule out <3>.")


@paper(5, 4, 6, 3)
def p_rank_below(m, n, r):
    return ("$A$ is a $%d\\times%d$ matrix of rank %d. How many solutions can $Ax=b$ have, for the different $b\\in\\mathbb{R}^%d$?" % (m, n, r, m), ask(
        "None or infinitely many", "Infinitely many for every $b$", "None or exactly one", "Exactly one for every $b$"),
        "**Rows.** The rank %d is less than %d, so some $b$ cannot be reached: no solution. **Columns.** The rank is less than %d, so $%d-%d=%d$ unknowns are free: if there is a solution, there are infinitely many. **Together.** None or infinitely many. <1> would need rank %d." % (r, m, n, n, r, n - r, m))


@paper(5, 3)
def p_exactly_two(n):
    al = list(product(range(6), repeat=3))
    v = F(sum(1 for d in al if len(set(d)) == 2), len(al))
    return ("Three fair dice are thrown. What is the probability that **exactly two** of them show the same number?", N(v, F(4, 9), F(5, 9), F(5, 72)),
        "**All results.** $6^3=216$. **The pair.** 6 numbers, and $\\binom32=3$ choices of the two dice. **The third die.** 5 other numbers. **Probability.** $\\tfrac{6\\cdot3\\cdot5}{216}=%s$. <1> also counts three equal dice, <2> is “all different”." % fr(v))


# ======================================================================================= S6 · Spaced
@paper(6, 2, 1, 2, 3)
def p_var_mix(vx, vy, a, b):
    return ("$X$ and $Y$ are independent with $\\mathrm{Var}(X)=%d$ and $\\mathrm{Var}(Y)=%d$. What is $\\mathrm{Var}(%dX-%dY)$?" % (vx, vy, a, b), N(a * a * vx + b * b * vy, a * vx - b * vy, a * a * vx - b * b * vy, a * vx + b * vy),
        "**Rule.** $\\mathrm{Var}(aX+bY)=a^2\\mathrm{Var}(X)+b^2\\mathrm{Var}(Y)$ for independent variables. **Numbers.** $%d\\cdot%d+%d\\cdot%d=%d$. The factors are squared, so the minus sign disappears. A variance can never be negative, which rules out <2>." % (a * a, vx, b * b, vy, a * a * vx + b * b * vy))


@paper(6, 7, 10)
def p_eigen_pair(t, d):
    return ("A $2\\times2$ matrix has the trace %d and the determinant %d. What are its eigenvalues?" % (t, d), ask("$2$ and $5$", "$1$ and $10$", "$7$ and $10$", "$-2$ and $-5$"),
        "**Two facts.** The sum of the eigenvalues is the trace, the product is the determinant. **Find them.** $\\lambda^2-%d\\lambda+%d=(\\lambda-2)(\\lambda-5)$. **Check.** $2+5=7$ and $2\\cdot5=10$. <1> has the right product but the sum 11." % (t, d))


@paper(6)
def p_two_urns():
    return ("Urn 1 holds 3 red and 1 blue ball, urn 2 holds 1 red and 4 blue balls. An urn is chosen by a fair coin, and one ball is drawn. It is red. What is the probability that it came from urn 1?", N(F(3, 4) / (F(3, 4) + F(1, 5)), F(3, 4), F(1, 2), F(3, 8)),
        "**Red from urn 1.** $\\tfrac12\\cdot\\tfrac34=\\tfrac38$. **Red from urn 2.** $\\tfrac12\\cdot\\tfrac15=\\tfrac1{10}$. **Divide.** $\\tfrac{3/8}{3/8+1/10}=\\tfrac{15}{19}$. <1> is the probability of red when urn 1 is known, the other way round.")


@paper(6)
def p_count_keys():
    fds = [("A", "B"), ("B", "C"), ("C", "A")]

    def clo(s):
        s = set(s)
        while True:
            n = s | {b for a, b in fds if a in s}
            if n == s:
                return s
            s = n
    keys = []
    for k in range(1, 5):
        for s in combinations("ABCD", k):
            if clo(s) == set("ABCD") and not any(set(x) <= set(s) for x in keys):
                keys.append(s)
    return ("$R(A,B,C,D)$ has the dependencies $A\\to B$, $B\\to C$ and $C\\to A$, and no others except those they imply. How many candidate keys has $R$?", N(len(keys), 1, 4, 2),
        "**$D$ is on no right side,** so it must be in every key. **With one more.** $A$, $B$ and $C$ give each other in a circle, so each of them is enough. **Keys.** $AD$, $BD$, $CD$: %d. $D$ alone gives only itself." % len(keys))


@paper(6)
def p_gain():
    H = lambda *p: -sum(x * log(x, 2) for x in p if x)
    g = H(.5, .5) - H(.75, .25)
    return ("A node has 4 samples of class P and 4 of class Q. A split sends 3 P and 1 Q to the left, and 1 P and 3 Q to the right. What is the information gain in bits, with $H\\!\\left(\\tfrac14,\\tfrac34\\right)\\approx0.81$?", ask("$%.2f$" % g, "$0.81$", "$1$", "$0.62$"),
        "**Before.** Half and half: $H=1$ bit. **After.** Both sides have the shares $\\tfrac34$ and $\\tfrac14$: 0.81 bits each, and so is the weighted mean. **Gain.** $1-0.81=%.2f$. <1> is what is left after the split, not what was gained." % g)


@paper(6)
def p_root_limit():
    assert abs((sqrt(9 + 1e-6) - 3) / 1e-6 - 1 / 6) < 1e-6
    return ("What is $\\displaystyle\\lim_{x\\to0}\\frac{\\sqrt{x+9}-3}{x}$?", N(F(1, 6), F(1, 3), 0, F(1, 9)),
        "**Multiply** top and bottom by $\\sqrt{x+9}+3$. **Top.** $(x+9)-9=x$, which cancels. **Limit.** $\\dfrac1{\\sqrt9+3}=\\tfrac16$. It is also the slope of $\\sqrt x$ at 9: $\\tfrac1{2\\sqrt9}$. <1> forgets the 2.")


@paper(6)
def p_two_heuristics():
    return ("$h_1$ and $h_2$ are two **admissible** heuristics (they never overestimate the cost to the goal). Which of these is certainly admissible too?", ask(
        "$\\max(h_1,h_2)$", "$h_1+h_2$", "$2h_1$", "$h_1\\cdot h_2$"),
        "**Test at one node.** Both values are at most the true cost $h^*$. **Maximum.** It is one of the two values, so it is at most $h^*$ as well. **The others** can be larger than $h^*$: with $h^*=5$ and $h_1=h_2=4$ they give 8, 8 and 16. The maximum is also the best choice, because it is nearer to $h^*$.")


@paper(6, 4, 2)
def p_heads(n, k):
    v = F(comb(n, k), 2 ** n)
    return ("A fair coin is thrown %d times. What is the probability of **exactly %d** heads?" % (n, k), N(v, F(1, 2), F(1, 4), F(11, 16)),
        "**All results.** $2^{%d}=%d$. **Which throws are heads?** $\\binom%d%d=%d$ choices. **Probability.** $\\tfrac{%d}{%d}=%s$. <3> is the probability of at least two heads. Two heads are the most likely number, but still less likely than all the others together." % (n, 2 ** n, n, k, comb(n, k), comb(n, k), 2 ** n, fr(v)))


@paper(6, 5, 12, 20, 10)
def p_wrong_reading(n, m, right, wrong):
    v = F(n * m - wrong + right, n)
    return ("The mean of %d numbers was found as %d. Then it turned out that one number, %d, had been read as %d. What is the correct mean?" % (n, m, right, wrong), N(v, m + right - wrong, m, 13),
        "**Wrong sum.** $%d\\cdot%d=%d$. **Correct it.** $%d-%d+%d=%d$. **Divide.** $%d/%d=%s$. The error of %d is spread over all %d numbers, so the mean moves by %d only." % (n, m, n * m, n * m, wrong, right, n * m - wrong + right, n * m - wrong + right, n, fr(v), right - wrong, n, (right - wrong) // n))


@paper(6, "def f(n):\n    if n < 2:\n        return 1\n    return f(n - 1) + f(n - 2)\nprint(f(5))")
def p_recursion(code):
    out = run(code)
    return ("""What is printed?
```python
%s
```""" % code, N(int(out), 5, 13, 6),
        "**Start.** $f(0)=f(1)=1$. **Build up.** $f(2)=2$, $f(3)=3$, $f(4)=5$, $f(5)=%s$. **The trap.** With the start value `return n` the result would be 5: always read the first case. " % out)
