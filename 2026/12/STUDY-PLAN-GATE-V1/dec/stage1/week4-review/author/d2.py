"""Part A, Day 2: extreme values on a closed interval, inversions, random subsets, x^T A x on unit vectors."""
from engine import q
from lib import *


# ================================================================ 2.1 closed interval
def setup(rt, lead, c, a, b):
    dp = from_roots(rt, lead)
    p = integ(dp, c)
    return (dp, p) + extremes(p, a, b, rt)


def why_out(rt, a, b):
    out = [r for r in rt if not a <= r <= b]
    return " %s %s outside the interval and drop%s out." % (" and ".join("$%d$" % r for r in out), "lies" if len(out) == 1 else "lie", "s" if len(out) == 1 else "") if out else ""


def ptlist(ps):
    return " and ".join("$x=%s$" % fr(x) for x in ps)


@q("MSQ", "New · like P1", ([-1, 3], 1, 2, -4, 4), ([-2, 2], 1, 1, -5, 3))
def ends_and_flats(rt, lead, c, a, b):
    dp, p, cd, v, hi, lo = setup(rt, lead, c, a, b)
    d2 = der(dp)
    vx = -F(d2[0]) / d2[1]
    return ("Consider $f(x)=%s$ for $x\\in[%d,%d]$. Which of the following statements is/are correct?" % (poly(p), a, b), [
        ("The maximum value of $f$ is attained at %s" % ptlist([rt[0]]), hi == [rt[0]]),
        ("The minimum value of $f$ is attained at %s" % ptlist([a]), lo == [a]),
        ("The minimum value of $f$ is $%s$" % fr(min(v)), True),
        ("The minimum value of $f'$ is attained at %s" % ptlist([vx + 1]), False)],
        "Make one list: both ends and the flat points inside. Then compute $f$ at every point of the list.",
        "**Flat points.** $f'(x)=%s=%s$. **List of candidates:** the two ends and the flat points inside. **Values.** %s. The maximum is at %s, so <0> is %s. The minimum is at %s, so <1> is true, and its value makes <2> true. "
        "**$f'$ itself** is a parabola that opens upwards. Its lowest point is where $f''(x)=%s=0$: at $x=%s$. <3> is false." % (
            poly(dp), factors(rt, lead), cand_text(cd, v), ptlist(hi), tf(hi == [rt[0]]), ptlist(lo), poly(d2), fr(vx)))


@q("MCQ", "New · like P1", ([-2, 2], 3, 5, 0, 3), ([-1, 1], 3, 2, 0, 3))
def outside_drops(rt, lead, c, a, b):
    dp, p, cd, v, hi, lo = setup(rt, lead, c, a, b)
    allv = {r: ev(p, r) for r in rt}
    out = [r for r in rt if not a <= r <= b][0]
    opts = [max(v), allv[out], F(hi[0]), ev(p, b) if hi[0] != b else ev(p, a)]
    return ("Let $f(x)=%s$ for $x\\in[%d,%d]$. What is the **maximum value** of $f$?" % (poly(p), a, b), [
        ("$%s$" % fr(x), i == 0) for i, x in enumerate(opts)],
        "Which of the two flat points lies in $[%d,%d]$? The other one is not allowed." % (a, b),
        "**Flat points.** $f'(x)=%s$, so $x=%d$ and $x=%d$.%s **Candidates.** %s. **Largest value:** $%s$, at %s. <1> is the value at the point outside, and <2> is the point, not the value." % (
            factors(rt, lead), rt[0], rt[1], why_out(rt, a, b), cand_text(cd, v), fr(max(v)), ptlist(hi)))


@q("NAT", "New · like P1", ([1, 5], 3, 0, 0, 7), ([-2, 4], 3, 6, -3, 7))
def spread_of_values(rt, lead, c, a, b):
    dp, p, cd, v, hi, lo = setup(rt, lead, c, a, b)
    return ("Let $f(x)=%s$ for $x\\in[%d,%d]$. The difference between the absolute maximum value and the absolute minimum value of $f$ is ______ ." % (poly(p), a, b), max(v) - min(v),
        "You need the values of $f$ at four points: two ends and two flat points.",
        "**Flat points.** $f'(x)=%s$. **Four candidates.** %s. **Largest and smallest.** $%s$ at %s and $%s$ at %s. **Subtract.** $%s-(%s)=\\mathbf{%s}$." % (
            factors(rt, lead), cand_text(cd, v), fr(max(v)), ptlist(hi), fr(min(v)), ptlist(lo), fr(max(v)), fr(min(v)), fr(max(v) - min(v))))


@q("NAT", "New · like P2", ([2, 3], 6, 0, 1, 4), ([1, 3], 6, 0, 0, 5))
def largest_value(rt, lead, c, a, b):
    dp, p, cd, v, hi, lo = setup(rt, lead, c, a, b)
    return ("Let $f(x)=%s$ for $x\\in[%d,%d]$. The absolute maximum value of $f$ is ______ ." % (poly(p), a, b), max(v),
        "A local maximum inside is only a candidate. Look at the ends too.",
        "**Flat points.** $f'(x)=%s$. **Candidates.** %s. **Largest.** $\\mathbf{%s}$, at %s. The local maximum at $x=%d$ has the value $%s$." % (
            factors(rt, lead), cand_text(cd, v), fr(max(v)), ptlist(hi), rt[0], fr(ev(p, rt[0]))))


@q("MCQ", "New · like P2", (-8, 5, 0, 3), (-2, 3, -1, 2))
def even_quartic(b2, c, a, b):
    # x^4 + b2 x^2 + c
    p = [c, 0, b2, 0, 1]
    r = int(sqrt(-b2 / 2))
    rt = [-r, 0, r]
    cd, v, hi, lo = extremes(p, a, b, rt)
    inside = [x for x in rt if a <= x <= b]
    return ("Let $f(x)=%s$ for $x\\in[%d,%d]$. Which ONE of the following is correct?" % (poly(p), a, b), [
        ("The maximum value is $%s$ and the minimum value is $%s$" % (fr(max(v)), fr(min(v))), True),
        ("The maximum value is $%s$ and the minimum value is $%s$" % (fr(c), fr(min(v))), max(v) == c),
        ("The maximum value is $%s$ and the minimum value is $%s$" % (fr(max(v)), fr(c)), min(v) == c),
        ("The maximum value is $%s$ and the minimum value is $%s$" % (fr(b), fr(r)), False)],
        "Take $4x$ out of $f'$. Then list every candidate in $[%d,%d]$ with its value." % (a, b),
        "**Flat points.** $f'(x)=%s$, so $x=0$ and $x=\\pm%d$. In the interval: %s. **Values.** %s. **Read.** The largest value $%s$ is at %s, the smallest value $%s$ at %s. <1> stops at the local maximum $x=0$, and <3> gives points in place of values." % (
            factors(rt, 4), r, ", ".join("$%d$" % x for x in inside), cand_text(cd, v), fr(max(v)), ptlist(hi), fr(min(v)), ptlist(lo)))


@q("NAT", "New · like P2", (-3, 1, 9), (-2, 4, 16))
def on_a_piece(a, b, k):
    # f = x^2 - 2 h x + c form with abs: f(x) = |x^2 - k| on [a, b]
    pts = [F(a), F(b)] + [F(x) for x in (0,) if a < x < b]
    val = lambda x: abs(x * x - k)
    m = max(val(x) for x in pts)
    at = [x for x in pts if val(x) == m]
    return ("Let $f(x)=x^2-%d$ for $x\\in[%d,%d]$. The largest value of $|f(x)|$ on this interval is ______ ." % (k, a, b), m,
        "$|f|$ is large where $f$ is very high **or** very low. So you need both the maximum and the minimum of $f$.",
        "**Candidates for $f$.** $f'(x)=2x$, so the flat point is $x=0$. **Values.** $f(%d)=%d$, $f(0)=%d$, $f(%d)=%d$. **Take the sizes.** $%d$, $%d$ and $%d$. The largest size is $\\mathbf{%d}$, at $x=%s$: it comes from the **minimum** of $f$." % (
            a, a * a - k, -k, b, b * b - k, abs(a * a - k), k, abs(b * b - k), m, fr(at[0])))


@q("MCQ", "New · like P3", ([-1, 1], 3, 2, -2, 2), ([1, 3], 3, 1, 0, 4))
def two_places(rt, lead, c, a, b):
    dp, p, cd, v, hi, lo = setup(rt, lead, c, a, b)
    say = lambda ps: ("only at $x=%s$" % fr(ps[0])) if len(ps) == 1 else "at $x=%s$ and $x=%s$" % (fr(ps[0]), fr(ps[1]))
    return ("Let $f(x)=%s$ for $x\\in[%d,%d]$. At which points is the absolute **minimum** of $f$ attained?" % (poly(p), a, b), [
        (say(lo), True), (say([lo[0]]), False), (say([lo[1]]), False), (say(rt), False)],
        "Two candidates can share the smallest value. Compute all four values before you choose.",
        "**Flat points.** $f'(x)=%s$. **Values.** %s. **Smallest value.** $%s$ appears twice: %s. A minimum is one value, but it can be attained at several points. <3> names the two flat points, and one of them is the maximum." % (
            factors(rt, lead), cand_text(cd, v), fr(min(v)), ptlist(lo)))


@q("NAT", "New · like P3", (-3, 3, 9), (-1, 4, 4))
def how_often_max(a, b, h):
    # f = x^4 - 2h x^2 : flats 0, +-sqrt h
    p = [0, 0, -2 * h, 0, 1]
    r = int(sqrt(h))
    cd, v, hi, lo = extremes(p, a, b, [-r, 0, r])
    return ("Let $f(x)=%s$ for $x\\in[%d,%d]$. The number of points of the interval at which $f$ takes its absolute **minimum** value is ______ ." % (poly(p), a, b), len(lo),
        "The curve has the same height at $x$ and $-x$. But are both points in the interval?",
        "**Flat points.** $f'(x)=%s$. **Values.** %s. **Smallest value.** $%s$, at %s. **Count.** **%d** point%s." % (
            factors([-r, 0, r], 4), cand_text(cd, v), fr(min(v)), ptlist(lo), len(lo), "s" if len(lo) > 1 else ""))


@q("MSQ", "New · like P3", (6, 0, 4), (8, 1, 5))
def flat_line_ends(s, a, b):
    # f = x(s-x): vertex s/2
    f = lambda x: x * (s - x)
    vx = F(s, 2)
    vals = {F(a): f(a), F(b): f(b)}
    if a < vx < b:
        vals[vx] = f(vx)
    mx, mn = max(vals.values()), min(vals.values())
    lo = [x for x in vals if vals[x] == mn]
    return ("Let $f(x)=x(%d-x)$ for $x\\in[%d,%d]$. Which of the following statements is/are correct?" % (s, a, b), [
        ("The maximum value of $f$ is $%s$" % fr(mx), True),
        ("The maximum of $f$ is attained at the end $x=%d$" % b, f(b) == mx),
        ("The minimum of $f$ is attained at the end $x=%d$" % a, F(a) in lo),
        ("$f$ has no minimum on the interval, since $f'$ is zero only once", False)],
        "$f$ is a parabola that opens downwards. Where is its top, and which end is farther from it?",
        "**One flat point.** $f'(x)=%d-2x=0$ at $x=%s$, inside the interval. **Values.** %s. The top value $%s$ makes <0> true. **Ends.** The smallest value $%s$ is at %s, so <2> is true. "
        "**Always there.** A continuous function on a closed interval has a maximum **and** a minimum: <3> is false." % (
            s, fr(vx), ", ".join("$f(%s)=%s$" % (fr(x), fr(y)) for x, y in sorted(vals.items())), fr(mx), fr(mn), ptlist(lo)))


@q("NAT", "New · like P4", ([-2, 3], 6, 0, -3, 5), ([-3, 1], 3, 2, -4, 2))
def places_in_order(rt, lead, c, a, b):
    dp, p, cd, v, hi, lo = setup(rt, lead, c, a, b)
    assert len(hi) == len(lo) == 1
    return ("Let $f(x)=%s$ for $x\\in[%d,%d]$. The absolute maximum of $f$ is attained at $x=a$ and the absolute minimum at $x=b$. Find $a$ and $b$. (Answer format: a,b in this order)" % (poly(p), a, b), ("ordered", hi[0], lo[0]),
        "Write the four candidates with their values in one row. The question asks for the **points**.",
        "**Flat points.** $f'(x)=%s$. **Values.** %s. **Largest** at $a=%s$, **smallest** at $b=%s$. **Answer:** **%s,%s**, in this order." % (
            factors(rt, lead), cand_text(cd, v), fr(hi[0]), fr(lo[0]), fr(hi[0]), fr(lo[0])))


@q("MCQ", "New · like P4", (3, 9), (2, 5))
def end_decides(r, t):
    # f = x^3 - 3 r^2 x on [0, b]; f(b) > f(0)=0 iff b > r sqrt3
    p = [0, -3 * r * r, 0, 1]
    return ("Let $f(x)=%s$ on $[0,b]$ with $b>%d$. For which $b$ is the absolute maximum of $f$ attained at the end $x=b$ and **not** at $x=0$?" % (poly(p), r), [
        ("$b>%s\\sqrt3$" % ("" if r == 1 else r), True), ("every $b>%d$" % r, False), ("$b>%d$" % (3 * r), False), ("no $b$ at all", False)],
        "Only the two ends compete for the maximum. When is $f(b)$ larger than $f(0)$?",
        "**Inside.** $f'(x)=%s$: the flat point $x=%d$ is a local minimum, so the maximum is at an end. **Compare the ends.** $f(0)=0$ and $f(b)=b(b^2-%d)$. **When larger?** $b^2>%d$, that is $b>%d\\sqrt3$." % (
            factors([-r, r], 3), r, 3 * r * r, 3 * r * r, r))


@q("MSQ", "New · like P4", ([0, 4], 3, 7, -1, 5), ([0, 2], 3, 4, -1, 4))
def values_and_places(rt, lead, c, a, b):
    dp, p, cd, v, hi, lo = setup(rt, lead, c, a, b)
    return ("Let $f(x)=%s$ for $x\\in[%d,%d]$. Which of the following statements is/are correct?" % (poly(p), a, b), [
        ("The absolute maximum value of $f$ is $%s$" % fr(ev(p, rt[0])), max(v) == ev(p, rt[0])),
        ("The absolute minimum of $f$ is attained at $x=%d$" % rt[1], rt[1] in lo),
        ("$f'$ is zero at every point where $f$ takes its absolute maximum", all(ev(dp, x) == 0 for x in hi)),
        ("The absolute maximum of $f$ is attained at the right end", F(b) in hi)],
        "Is the largest value at a flat point or at an end? At an end $f'$ need not be zero.",
        "**Flat points.** $f'(x)=%s$. **Values.** %s. **Maximum.** $%s$ at %s. **Minimum.** $%s$ at %s. **Check the four.** <0> is %s, <1> is %s, <2> is %s, <3> is %s." % (
            factors(rt, lead), cand_text(cd, v), fr(max(v)), ptlist(hi), fr(min(v)), ptlist(lo),
            tf(max(v) == ev(p, rt[0])), tf(rt[1] in lo), tf(all(ev(dp, x) == 0 for x in hi)), tf(F(b) in hi)))


# ================================================================ 2.2 inversions
def per_key(a):
    return [sum(1 for y in a[:i] if y > x) for i, x in enumerate(a)]


@q("NAT", "New · like P1", ([7, 3, 8, 1, 6, 2],), ([4, 9, 2, 7, 1, 8],))
def swaps_total(a):
    k = per_key(a)
    assert sum(k) == insertion(a)[2] == inversions(a)
    return ("Insertion sort with adjacent swaps is applied to the array $%s$. The total number of swaps is ______ ." % lst(a), sum(k),
        "Do not run the sort. For each key count the larger keys that stand **before** it.",
        "**One key at a time.** %s. **Add.** $%s=\\mathbf{%d}$." % (
            ", ".join("%d has %d larger before it" % (x, n) for x, n in list(zip(a, k))[1:]), "+".join(map(str, k[1:])), sum(k)))


@q("MSQ", "New · like P2", ([3, 5, "x", 9, 12, 7], 3, (4, 6, 8, 13)), ([2, "x", 6, 11, 14, 8], 3, (1, 4, 7, 9)))
def fits_x(a, k, xs):
    fix = [y for y in a if y != "x"]
    pos = a.index("x")
    base = inversions(fix)
    n = {x: sum(1 for y in a[:pos] if y > x) + sum(1 for y in a[pos + 1:] if y < x) for x in xs}
    return ("Insertion sort takes exactly **three** swaps to sort the array $%s$. Which of the following values can $x$ have?" % lst(a),
        [("%d" % x, base + n[x] == k) for x in xs],
        "First count the inversions without $x$. How many must $x$ add?",
        "**Without $x$.** %s has %d inversions. **What $x$ must add:** $%d-%d=%d$. **Test each value** against the keys before and after it. %s." % (
            lst(fix), base, k, base, k - base, ", ".join("$x=%d$ adds %d" % (x, n[x]) for x in xs)))


@q("MCQ", "New · like P3", (8,), (12,))
def largest_smallest(n):
    m = n * (n - 1) // 2
    return ("Insertion sort with adjacent swaps is applied to an array of %d different keys. Which statement about the number of swaps is correct?" % n, [
        ("It lies between 0 and %d, and the order of the keys decides it" % m, True),
        ("It is always %d, since every pair is compared" % m, False),
        ("It lies between 0 and %d" % (n - 1), False), ("It lies between %d and %d" % (n - 1, m), False)],
        "Take the two extreme orders: already sorted, and sorted backwards.",
        "**Sorted array.** No pair is in the wrong order: 0 swaps. **Reversed array.** Every pair is in the wrong order: $\\tfrac{%d\\cdot%d}{2}=%d$ swaps. **In between.** The number of swaps is the number of inversions, so it depends on the starting order." % (n, n - 1, m))


@q("NAT", "New · like P4", ([2, 6, "x", 11, 8], 2, 1, 11), ([2, "x", 5, 12, 9], 2, 2, 12))
def count_x(a, k, lo, hi):
    fix = [y for y in a if y != "x"]
    pos = a.index("x")
    ok = [x for x in range(lo + 1, hi) if x not in fix and inversions(a[:pos] + [x] + a[pos + 1:]) == k]
    base = inversions(fix)
    return ("In the array $%s$, $x$ is an integer with $%d<x<%d$ that is different from the other keys. The number of values of $x$ for which insertion sort makes exactly **two** swaps is ______ ." % (lst(a), lo, hi), len(ok),
        "The fixed keys already give %d inversion. So $x$ must add exactly one." % base,
        "**Without $x$.** %d inversion, the pair (%d, %d). **$x$ must add one.** It stands after %s and before %s. **Go through the ranges.** Exactly one is added for $x\\in\\{%s\\}$. **Count.** **%d** values." % (
            base, a[3], a[4], " and ".join(map(str, a[:pos])), ", ".join(map(str, a[pos + 1:])), ",".join(map(str, ok)), len(ok)))


# ================================================================ 2.3 random subsets
def mult(s, d):
    return any(x % d == 0 for x in s)


def prod(s):
    r = 1
    for x in s:
        r *= x
    return r


@q("MCQ", "New · like P1", (10, 5), (12, 5))
def prime_product(n, d):
    m = n // d
    r = n - m
    S = [s for s in subsets(n) if s]
    got = F(sum(1 for s in S if prod(s) % d == 0), len(S))
    o = ["$2^{%d}(2^{%d}-1)/(2^{%d}-1)$" % (r, m, n), "$2^{%d}(2^{%d}-1)/2^{%d}$" % (r, m, n), "$(2^{%d}-1)/(2^{%d}-1)$" % (m, n), "$2^{%d}/(2^{%d}-1)$" % (r, n)]
    val = [F(2 ** r * (2 ** m - 1), 2 ** n - 1), F(2 ** r * (2 ** m - 1), 2 ** n), F(2 ** m - 1, 2 ** n - 1), F(2 ** r, 2 ** n - 1)]
    return ("Let $M$ be a randomly chosen **non-empty** subset of $\\{1,2,\\dots,%d\\}$. What is the probability that the product of all the elements of $M$ is a multiple of %d?" % (n, d),
        [(t, v == got) for t, v in zip(o, val)],
        "%d is prime. So how many multiples of %d must $M$ contain?" % (d, d),
        "**Turn the product into a rule.** %d is prime, so $M$ needs at least one multiple of %d: %s. **Choose them.** $2^{%d}-1$ non-empty choices. **The other %d numbers** are free: $2^{%d}$ choices, and here “none” is allowed. "
        "**Divide** by the $2^{%d}-1$ non-empty subsets. <1> still counts the empty set, <2> forgets the free numbers." % (
            d, d, ", ".join(str(x) for x in range(d, n + 1, d)), m, r, r, n))


@q("NAT", "New · like P1", (6, 4), (7, 4))
def multiple_of_four(n, d):
    S = [s for s in subsets(n) if s]
    c = sum(1 for s in S if prod(s) % d == 0)
    odd = [x for x in range(1, n + 1) if x % 2]
    return ("The number of **non-empty** subsets of $\\{1,2,\\dots,%d\\}$ whose product of elements is a multiple of 4 is ______ ." % n, c,
        "4 is not prime. Count the subsets that **fail**: which even numbers may they contain?",
        "**Count the failures.** The product is not a multiple of 4 when the subset has no even number, or exactly one of 2 and 6. **Odd numbers:** %s, with $2^{%d}=%d$ choices. **Failures with the empty set:** $%d\\cdot(1+2)=%d$. "
        "**Subtract from all.** $2^{%d}-%d=%d-%d=\\mathbf{%d}$. The empty set has the product 1, so it is among the failures and never counted." % (
            ", ".join(map(str, odd)), len(odd), 2 ** len(odd), 2 ** len(odd), 3 * 2 ** len(odd), n, 3 * 2 ** len(odd), 2 ** n, 3 * 2 ** len(odd), c))


@q("MSQ", "New · like P1", (8, 7), (9, 7))
def one_multiple(n, d):
    S = [s for s in subsets(n) if s]
    c = sum(1 for s in S if prod(s) % d == 0)
    p = F(c, len(S))
    e = sum(1 for s in S if prod(s) % 2)
    o = (n + 1) // 2
    return ("$M$ is a random **non-empty** subset of $\\{1,2,\\dots,%d\\}$, and every such subset has the same chance. Which of the following statements is/are correct?" % n, [
        ("The product of $M$ is a multiple of %d with probability $\\dfrac{%d}{%d}$" % (d, 2 ** (n - 1), 2 ** n - 1), p == F(2 ** (n - 1), 2 ** n - 1)),
        ("The product of $M$ is a multiple of %d with probability $\\dfrac12$" % d, p == F(1, 2)),
        ("There are $%d$ subsets $M$ with an odd product" % (2 ** o - 1), e == 2 ** o - 1),
        ("There are $%d$ subsets $M$ with an odd product" % 2 ** o, e == 2 ** o)],
        "How many subsets contain %d? And does the empty set belong to the subsets with an odd product here?" % d,
        "**Multiple of %d.** Only the number %d itself helps. It is in, the other %d numbers are free: $2^{%d}=%d$ subsets of $%d$. So <0> is true and <1> is false: without the empty set it is a little more than one half. "
        "**Odd product.** Only the %d odd numbers may be used: $2^{%d}-1=%d$ non-empty choices. <2> is true, and <3> still counts the empty set." % (d, d, n - 1, n - 1, 2 ** (n - 1), 2 ** n - 1, o, o, 2 ** o - 1))


@q("NAT", "New · like P2", (7,), (9,))
def even_product(n):
    S = [s for s in subsets(n) if s]
    o = (n + 1) // 2
    c = sum(1 for s in S if prod(s) % 2 == 0)
    return ("The number of **non-empty** subsets of $\\{1,2,\\dots,%d\\}$ whose product of elements is even is ______ ." % n, c,
        "All subsets minus the subsets with only odd numbers. Is the empty set in both counts?",
        "**All subsets.** $2^{%d}=%d$. **Without an even number.** The %d odd numbers give $2^{%d}=%d$ subsets, and the empty set is one of them. **Subtract.** $%d-%d=\\mathbf{%d}$. The empty set goes away with the odd ones, so nothing more is taken off." % (
            n, 2 ** n, o, o, 2 ** o, 2 ** n, 2 ** o, c))


@q("NAT", "New · like P2", (8, 1), (10, 1))
def even_sum(n, _):
    S = [s for s in subsets(n) if s]
    c = sum(1 for s in S if sum(s) % 2)
    return ("The number of subsets of $\\{1,2,\\dots,%d\\}$ whose **sum** of elements is odd is ______ ." % n, c,
        "Put the number 1 in or take it out. What happens to the sum each time?",
        "**Not a product now.** An odd sum needs an **odd number** of odd elements. **Pair the subsets.** Take any subset of the other %d numbers. With or without the 1: exactly one of the two sums is odd. **Count the pairs.** $2^{%d}=\\mathbf{%d}$. The empty set has the sum 0, so it is not counted." % (n - 1, n - 1, c))


@q("MCQ", "New · like P2", (9, 2, 3), (8, 2, 3))
def even_and_three(n, a, b):
    S = [s for s in subsets(n) if s]
    c = sum(1 for s in S if prod(s) % 6 == 0)
    N2 = 2 ** len([x for x in range(1, n + 1) if x % 2])
    N3 = 2 ** len([x for x in range(1, n + 1) if x % 3])
    N6 = 2 ** len([x for x in range(1, n + 1) if x % 2 and x % 3])
    return ("How many non-empty subsets of $\\{1,2,\\dots,%d\\}$ have a product that is a multiple of **6**?" % n, [
        (str(c), True), (str(2 ** n - N2 - N3), False), (str(2 ** n - N6), False), (str(c - 1), False)],
        "The product needs an even number **and** a multiple of 3. Count what fails, and do not take the common part off twice.",
        "**What fails.** No even number: $%d$ subsets. No multiple of 3: $%d$ subsets. Neither of them: $%d$ subsets, which stand in both counts. **Failures together.** $%d+%d-%d=%d$, with the empty set among them. **Subtract.** $%d-%d=%d$. "
        "<1> takes the common part off twice, and <2> only avoids numbers that are neither even nor a multiple of 3." % (N2, N3, N6, N2, N3, N6, N2 + N3 - N6, 2 ** n, N2 + N3 - N6, c))


@q("MSQ", "New · like P3", (5,), (7,))
def member_chances(n):
    S = [s for s in subsets(n) if s]
    N = len(S)
    P = lambda t: F(sum(1 for s in S if t(s)), N)
    o = (n + 1) // 2
    return ("A **non-empty** subset $M$ of $\\{1,2,\\dots,%d\\}$ is chosen at random. Which of the following statements is/are correct?" % n, [
        ("$P(1\\in M)=\\tfrac{%d}{%d}$" % (2 ** (n - 1), N), P(lambda s: 1 in s) == F(2 ** (n - 1), N)),
        ("$P(1\\in M)=\\tfrac12$", P(lambda s: 1 in s) == F(1, 2)),
        ("$P(M\\text{ has exactly 2 elements})=\\tfrac{%d}{%d}$" % (comb(n, 2), N), P(lambda s: len(s) == 2) == F(comb(n, 2), N)),
        ("$P(1\\in M\\text{ and }2\\in M)=\\tfrac{%d}{%d}$" % (2 ** (n - 2), N), P(lambda s: 1 in s and 2 in s) == F(2 ** (n - 2), N))],
        "There are $2^{%d}-1$ equally likely subsets. Count the good ones for each statement." % n,
        "**Number of subsets.** $2^{%d}-1=%d$. **With 1.** The other %d numbers are free: $2^{%d}=%d$, so <0> is true and <1> is false. **Two elements.** $\\binom{%d}{2}=%d$: <2> is true. **With 1 and 2.** $2^{%d}=%d$ subsets: <3> is true. "
        "The value $\\tfrac12$ would be right if the empty set were allowed." % (n, N, n - 1, n - 1, 2 ** (n - 1), n, comb(n, 2), n - 2, 2 ** (n - 2)))


@q("NAT", "New · like P3", (6,), (8,))
def odd_given(n):
    S = [s for s in subsets(n) if s]
    o = n // 2
    A = [s for s in S if prod(s) % 2]
    B = [s for s in A if 1 in s]
    return ("A **non-empty** subset $M$ of $\\{1,2,\\dots,%d\\}$ is chosen at random, and its product turns out to be **odd**. Given this, the probability that $1\\in M$ is ______ (rounded off to three decimal places)." % n,
        (round(len(B) / len(A), 3), round(len(B) / len(A) - .001, 3), round(len(B) / len(A) + .001, 3)),
        "The condition makes the list of possible subsets shorter. Which subsets are left?",
        "**What is left.** Only non-empty subsets of the %d odd numbers: $2^{%d}-1=%d$. **Good ones.** With 1 in, the other %d odd numbers are free: $2^{%d}=%d$. **Divide.** $\\tfrac{%d}{%d}\\approx\\mathbf{%.3f}$." % (
            o, o, len(A), o - 1, o - 1, len(B), len(B), len(A), len(B) / len(A)))


@q("MCQ", "New · like P3", (6, 4), (8, 4))
def small_odd_chance(n, _):
    S = [s for s in subsets(n) if s]
    o = n // 2
    p = F(sum(1 for s in S if prod(s) % 2 == 0), len(S))
    assert p == F(2 ** n - 2 ** o, 2 ** n - 1)
    return ("$M$ is a random **non-empty** subset of $\\{1,2,\\dots,%d\\}$. What is the probability that the product of its elements is **even**?" % n, [
        ("$\\dfrac{%d}{%d}$" % (p.numerator, p.denominator), True), ("$\\dfrac{%d}{%d}$" % (2 ** n - 2 ** o, 2 ** n), False),
        ("$\\dfrac{%d}{%d}$" % (F(2 ** o - 1, 2 ** n - 1).numerator, F(2 ** o - 1, 2 ** n - 1).denominator), False), ("$\\dfrac{%d}{%d}$" % (2 ** n - 2 ** o - 1, 2 ** n - 1), False)],
        "Work with counts first: non-empty subsets, and among them those with only odd numbers.",
        "**All.** $2^{%d}-1=%d$ non-empty subsets. **Odd product.** $2^{%d}-1=%d$ of them. **Even product.** $%d-%d=%d$. **Divide.** $\\tfrac{%d}{%d}=\\tfrac{%d}{%d}$. <1> divides by all $2^{%d}$ subsets, <2> is the chance of an odd product, and <3> takes the empty set off twice." % (
            n, 2 ** n - 1, o, 2 ** o - 1, 2 ** n - 1, 2 ** o - 1, 2 ** n - 2 ** o, 2 ** n - 2 ** o, 2 ** n - 1, p.numerator, p.denominator, n))


@q("NAT", "New · like P4", (7, 3), (9, 3))
def empty_allowed(n, d):
    S = subsets(n)
    r = n - n // d
    p = F(sum(1 for s in S if prod(s) % d == 0), len(S))
    return ("A subset of $\\{1,2,\\dots,%d\\}$ is chosen at random, and the empty set is allowed too (its product is 1). The probability that the product is a multiple of %d is ______ (rounded off to three decimal places)." % (n, d), (float(p), round(float(p) - .001, 3), round(float(p) + .001, 3)),
        "Now all $2^{%d}$ subsets count, and each number is in or out with chance one half." % n,
        "**The other side.** The product is not a multiple of %d when the %d multiples (%s) are all out. **Each is out with chance $\\tfrac12$:** $\\left(\\tfrac12\\right)^{%d}=%s$. **Subtract.** $1-%s=\\mathbf{%s}$. With the empty set allowed, the other numbers play no part." % (
            d, n // d, ", ".join(str(x) for x in range(d, n + 1, d)), n // d, float(1 - p), float(1 - p), float(p)))


# ================================================================ 2.4 x^T A x on unit vectors
@q("NAT", "New · like P1", (3, 5, 2), (4, 1, 3))
def ones_matrix_max(n, a, b):
    B = lin((a, eye(n)), (b, [[1] * n] * n))
    return ("Let $B=%sI_%d+%s\\mathbf{1}\\mathbf{1}^T$ with $\\mathbf{1}=%s$. The largest value of $x^TBx$ over all $x\\in\\mathbb{R}^%d$ with $x^Tx=1$ is ______ ." % ("" if a == 1 else a, n, b, vec([1] * n), n), a + b * n,
        "$x^TBx$ on unit vectors is largest at the largest eigenvalue. Which vector does $\\mathbf{1}\\mathbf{1}^T$ stretch the most?",
        "**Eigenvalues of $\\mathbf{1}\\mathbf{1}^T$.** $\\mathbf{1}\\mathbf{1}^T\\mathbf{1}=%d\\cdot\\mathbf{1}$, and every $x$ with $\\mathbf{1}^Tx=0$ goes to 0. So they are $%d$ and $0$. **Eigenvalues of $B$.** $%d+%d\\cdot%d=%d$ and $%d$. **Largest value.** $\\mathbf{%d}$, at $x=\\tfrac1{\\sqrt{%d}}\\mathbf{1}$." % (
            n, n, a, b, n, a + b * n, a, a + b * n, n))


@q("MCQ", "New · like P1", (4, 6, 1), (5, 8, 1))
def minus_ones(n, a, b):
    return ("Let $B=%dI_%d-\\mathbf{1}\\mathbf{1}^T$ with $\\mathbf{1}\\in\\mathbb{R}^%d$. What are the **smallest** and the **largest** value of $x^TBx$ over all unit vectors $x$?" % (a, n, n), [
        ("$%d$ and $%d$" % (a - n, a), True), ("$%d$ and $%d$" % (a - 1, a), False), ("$0$ and $%d$" % a, False), ("$%d$ and $%d$" % (a, a + n), False)],
        "Put in $x=\\tfrac1{\\sqrt %d}\\mathbf{1}$, and then a unit vector whose entries add up to 0." % n,
        "**Expand.** For a unit vector $x^TBx=%d-(\\mathbf{1}^Tx)^2$. **Largest.** $\\mathbf{1}^Tx=0$ gives $%d$. **Smallest.** $x$ along $\\mathbf{1}$ gives $(\\mathbf{1}^Tx)^2=%d$, so $%d-%d=%d$. These are the two eigenvalues of $B$." % (a, a, n, a, n, a - n))


@q("NAT", "New · like P1", (2, 7, 1, 2, 2), (3, 5, 2, 1, 2))
def one_direction(a, b, p, r, s):
    u = [p, r, s]
    n2 = dot(u, u)
    return ("Let $u=%s$ and $B=%dI_3+%duu^T$. The largest value of $x^TBx$ over all $x\\in\\mathbb{R}^3$ with $x^Tx=1$ is ______ ." % (vec(u), a, b), a + b * n2,
        "For a unit vector $x^Tuu^Tx=(u^Tx)^2$. Which direction makes this square largest?",
        "**Expand.** $x^TBx=%d+%d(u^Tx)^2$. **Largest square.** $u^Tx$ is largest when $x$ points along $u$: then $(u^Tx)^2=u^Tu=%s$. **Value.** $%d+%d\\cdot%s=\\mathbf{%s}$. That is the eigenvalue of $B$ with the eigenvector $u$." % (a, b, fr(n2), a, b, fr(n2), fr(a + b * n2)))


@q("NAT", "New · like P2", ((3, 1, 5, 7), 2), ((2, 8, 5, 5), 3))
def quad_value(x, c):
    n = len(x)
    A = lin((c, eye(n)), (F(-c, n), [[1] * n] * n))
    m = F(sum(x), n)
    M = quad(center(n), x)
    return ("Let $A=%dI_%d-\\tfrac{%d}{%d}\\mathbf{1}\\mathbf{1}^T$ and $x=%s$. The value of $x^TAx$ is ______ ." % (c, n, c, n, vec(x)), quad(A, x),
        "$A$ is %d times the centering matrix. What does the centering matrix make of $x^T(\\cdot)x$?" % c,
        "**Split off the number.** $A=%dM$ with $M=I_%d-\\tfrac1%d\\mathbf{1}\\mathbf{1}^T$. **Center.** The mean is $%s$, so $Mx=%s$ and $x^TMx=%s$. **Times %d.** $\\mathbf{%s}$." % (
            c, n, n, fr(m), vec([v - m for v in x]), fr(M), c, fr(quad(A, x))))


@q("MSQ", "New · like P3", (3,), (5,))
def ends_of_quad(n):
    return ("Let $P=\\tfrac1%d\\mathbf{1}\\mathbf{1}^T$ with $\\mathbf{1}\\in\\mathbb{R}^%d$, and let $x$ run over all unit vectors in $\\mathbb{R}^%d$. Which of the following statements is/are correct?" % (n, n, n), [
        ("The maximum of $x^TPx$ is $1$", True), ("The maximum of $x^TPx$ is $%d$" % n, False),
        ("Every unit $x$ with $\\mathbf{1}^Tx=0$ gives the minimum", True), ("Exactly one unit vector gives the maximum", False)],
        "Write $x^TPx=\\tfrac1%d(\\mathbf{1}^Tx)^2$. How large can $\\mathbf{1}^Tx$ be for a unit vector?" % n,
        "**Short form.** $x^TPx=\\tfrac1%d(\\mathbf{1}^Tx)^2$. **Maximum.** Along $\\mathbf{1}$ the sum is $\\sqrt{%d}$, so the value is $\\tfrac1%d\\cdot%d=1$: <0> is true, <1> is false. **Minimum.** The value 0 comes for every $x$ with $\\mathbf{1}^Tx=0$: <2> is true. "
        "**How many?** $x$ and $-x$ give the same value, so two unit vectors reach the maximum: <3> is false." % (n, n, n, n))


@q("NAT", "New · like P3", (5, 1), (8, 2))
def three_projections(n, c):
    return ("Let $M=I_%d-\\tfrac1%d\\mathbf{1}\\mathbf{1}^T$ and $x\\in\\mathbb{R}^%d$ with $x^Tx=1$ and $\\mathbf{1}^Tx=%d$. The value of $x^TMx$ is ______ (answer to one decimal place)." % (n, n, n, c), 1 - F(c * c, n),
        "Expand $x^T\\left(I-\\tfrac1%d\\mathbf{1}\\mathbf{1}^T\\right)x$. Both parts are given." % n,
        "**Expand.** $x^TMx=x^Tx-\\tfrac1%d(\\mathbf{1}^Tx)^2$. **Put in.** $1-\\tfrac{%d}{%d}=\\mathbf{%s}$. The value is $0$ only when $x$ points along $\\mathbf{1}$, and $1$ only when $\\mathbf{1}^Tx=0$." % (n, c * c, n, ("%.2f" % (1 - c * c / n)).rstrip("0").rstrip(".")))


@q("MCQ", "New · like P3", ("max",), ("min",))
def which_vectors(who):
    o = [("All unit vectors whose entries add up to $0$", who == "max"), ("Only $\\pm\\tfrac1{\\sqrt n}\\mathbf{1}$", who == "min"),
         ("Only the unit vectors with one entry $\\pm1$ and the rest $0$", False), ("Every unit vector, since $M$ is a projection matrix", False)]
    return ("Let $M=I_n-\\tfrac1n\\mathbf{1}\\mathbf{1}^T$ with $n\\ge3$. For which unit vectors $x$ is $x^TMx$ %s?" % ("**largest**" if who == "max" else "**smallest**"), o,
        "$x^TMx=1-\\tfrac1n(\\mathbf{1}^Tx)^2$ for a unit vector. What must the sum of the entries be?",
        "**Short form.** $x^TMx=1-\\tfrac1n(\\mathbf{1}^Tx)^2$. " + ("**Largest** means that nothing is taken off: $\\mathbf{1}^Tx=0$. All these $x$ are eigenvectors with the eigenvalue 1." if who == "max" else
        "**Smallest** means that as much as possible is taken off: $x$ along $\\mathbf{1}$, where $(\\mathbf{1}^Tx)^2=n$ and the value is 0. These are the eigenvectors with the eigenvalue 0.") + " <2> gives $1-\\tfrac1n$, a value in between.")


@q("MCQ", "New · like P4", (5, 2), (6, 3))
def two_by_two_min(a, b):
    return ("Let $A=\\begin{bmatrix}%d&%d\\\\%d&%d\\end{bmatrix}$. What is the **smallest** value of $x^TAx$ over all $x\\in\\mathbb{R}^2$ with $x^Tx=1$?" % (a, b, b, a), [
        (str(a - b), True), (str(a), False), (str(a + b), False), ("0", False)],
        "For $\\begin{bmatrix}a&b\\\\b&a\\end{bmatrix}$ try the directions $(1,1)$ and $(1,-1)$.",
        "**Eigenvalues.** $A(1,1)^T=%d(1,1)^T$ and $A(1,-1)^T=%d(1,-1)^T$. **On unit vectors** $x^TAx$ moves between the smallest and the largest eigenvalue. **Smallest.** $%d$. <1> is the value at $x=(1,0)^T$, <2> is the largest value, and <3> would need a non-zero $x$ with $x^TAx=0$." % (a + b, a - b, a - b))


@q("NAT", "New · like P4", (3, 0, 7, (F(3, 5), F(4, 5))), (2, 0, 12, (F(4, 5), F(3, 5))))
def value_at_direction(a, b, c, x):
    A = [[a, b], [b, c]]
    v = quad(A, x)
    return ("Let $A=%s$ and $x=(%s,%s)^T$, a unit vector. The value of $x^TAx$ is ______ (rounded off to two decimal places)." % (mat(A), str(float(x[0])), str(float(x[1]))), (float(v), round(float(v) - .005, 4), round(float(v) + .005, 4)),
        "The matrix is diagonal: $x^TAx=a_{11}x_1^2+a_{22}x_2^2$.",
        "**Squares.** $x_1^2=%s$ and $x_2^2=%s$, together 1. **A weighted mean of the eigenvalues.** $%d\\cdot%s+%d\\cdot%s=\\mathbf{%s}$. So the value lies between the smallest eigenvalue %d and the largest eigenvalue %d." % (
            float(x[0] ** 2), float(x[1] ** 2), a, float(x[0] ** 2), c, float(x[1] ** 2), float(v), min(a, c), max(a, c)))


@q("MSQ", "New · like P4", (3, 1), (5, 2))
def reachable_values(a, b):
    lo, hi = a - b, a + b
    return ("Let $A=\\begin{bmatrix}%d&%d\\\\%d&%d\\end{bmatrix}$. Which of the following numbers is/are a value of $x^TAx$ for some $x\\in\\mathbb{R}^2$ with $x^Tx=1$?" % (a, b, b, a), [
        ("$%d$" % hi, True), ("$%d$" % a, True), ("$%s$" % (lo + .5), True), ("$%d$" % (hi + b), False)],
        "Find the smallest and the largest value first. Then ask whether everything between them is reached.",
        "**Ends.** The eigenvalues are $%d$ and $%d$. **Between them.** When $x$ turns round the unit circle, $x^TAx$ changes without a jump, so **every** number from $%d$ to $%d$ is a value. <0>, <1> and <2> are in this range. **Outside.** <3> is larger than the largest eigenvalue." % (lo, hi, lo, hi))
