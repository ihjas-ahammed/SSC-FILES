# Week 2 repair — what the practice paper showed {tab=WEEK 2}

The Week 2 practice paper (100 questions, in `/review/gate-2/`, Practice tab) gave **77 right, 20 wrong, 3 blank**. Day 2 was strongest (17 of 18); the spaced set was weakest (5 of 10). The 20 wrong answers fall into four groups and a few one-off slips. Each section below names what slipped, gives the rules, works one example, and ends with new GATE-level questions. Redo the listed paper items in `/review/gate-2/` after each section.

| Section | Topic | Paper items wrong | What slipped |
| --- | --- | --- | --- |
| B1 | Python lists | Q14, Q15, Q16, Q17 | mutate or rebind; shared default list; shallow copy; `or []` |
| B2 | Search: updates and counts | Q2, Q39, Q40 | A* keeps the **cheaper** $g$; IDS restarts each depth; BFS against DLS space |
| B3 | Logic and quantifiers | Q66, Q78, Q79 | contrapositive; negating "every … who … was …"; $\forall\exists$ against $\exists\forall$ |
| B4 | Vectors and systems | Q10, Q19, Q84, Q91, Q99 | norms; angle; subspace test; convex weights; nearest mean; solution counts |
| B5 | Short repairs | Q44, Q48, Q95, Q97, Q98 | antonym analogy; "at least two"; bounce series; mean; digit counting |

## B1 · Python lists: one object, many names {disc=Programming, DS & Algorithms | q=Paper Q14–Q17}

### What slipped and the rules

**What slipped.** All four Python items were wrong (Q14–Q17). Each turns on whether a line changes the **object** or only moves a **name**.

:::theorem Rule 1 · Mutate or rebind
`append`, `extend`, `x[i] = v` and `+=` on a list **mutate** the object: every name for it sees the change. `name = ...` (including `a = a + [x]`) **rebinds** only that name to a new object.
:::

:::theorem Rule 2 · A default list is made once
`def f(x, acc=[])` creates one list when the function is defined. Every call that omits `acc` uses **that same list**, so it keeps growing; a call that passes its own list leaves the default alone.
:::

:::theorem Rule 3 · A slice copy is shallow
`b = a[:]` or `list(a)` makes a new outer list holding the **same inner objects**. Appending to `b` does not touch `a`; mutating `b[0]` does; rebinding `b[0] = ...` does not.
:::

:::theorem Rule 4 · `x or []` tests truth, not None
An empty list is falsy, so `lst = lst or []` replaces a passed-in **empty** list by a new one: the caller's list is not changed.
:::

### Worked example

:::example Trace table · Paper Q15 and Q16
```python
a = [1, 2]; b = a
b += [3]; b = b + [4]; a.append(5)
print(a, b)
```
| Line | `a` → | `b` → | Objects |
| --- | --- | --- | --- |
| `b = a` | $L_1$ | $L_1$ | $L_1=[1,2]$ |
| `b += [3]` | $L_1$ | $L_1$ | $L_1=[1,2,3]$ (mutate) |
| `b = b + [4]` | $L_1$ | $L_2$ | $L_2=[1,2,3,4]$ (new) |
| `a.append(5)` | $L_1$ | $L_2$ | $L_1=[1,2,3,5]$ |

Output `[1, 2, 3, 5] [1, 2, 3, 4]`: key (B). For Q16, `b = a[:]` shares the inner `[1]`, so `b[0].append(9)` shows in `a`: `[[1, 9], [2]] 3`, key (C).
:::

### New questions

:::pq MCQ|D|B1.1 · like Q14
What is printed?
```python
def f(x, acc=[]):
    acc.append(x)
    return acc
p = f(1)
q = f(2, [])
r = f(3)
print(p, q, p is r)
```
- (A) `[1] [2] False`
- (B) `[1] [2] True`
- (C) `[1, 3] [2, 3] True`
- (D) `[1, 3] [2] True`
:::

:::ans Solution
`p` is the default list $D=[1]$. `q` uses a fresh list: `[2]`. `r = f(3)` appends to $D$: $D=[1,3]$, and `r` is $D$, the same object as `p`. Answer **(D)**.
:::

:::pq MCQ|A|B1.2 · like Q15
What is printed?
```python
a = [5]; b = a
a = a + [6]
b += [7]
a.append(8)
print(a, b)
```
- (A) `[5, 6, 8] [5, 7]`
- (B) `[5, 6, 7, 8] [5, 6, 7, 8]`
- (C) `[5, 6, 8] [5, 6, 7]`
- (D) `[5, 7, 6, 8] [5, 7]`
:::

:::ans Solution
`a = a + [6]` makes $L_2=[5,6]$ for `a`; `b` stays on $L_1=[5]$. `b += [7]` mutates $L_1$ to `[5, 7]`. `a.append(8)`: $L_2=[5,6,8]$. Answer **(A)**.
:::

:::pq MCQ|C|B1.3 · like Q16
What is printed?
```python
a = [[0], [1]]
b = list(a)
b[1].append(5)
b[0] = [7]
print(a, b)
```
- (A) `[[0], [1]] [[7], [1, 5]]`
- (B) `[[7], [1, 5]] [[7], [1, 5]]`
- (C) `[[0], [1, 5]] [[7], [1, 5]]`
- (D) `[[0], [1, 5]] [[0], [1, 5]]`
:::

:::ans Solution
`list(a)` is shallow: both outer lists hold the same `[0]` and `[1]`. `b[1].append(5)` mutates the shared `[1]`. `b[0] = [7]` rebinds a slot of `b` only. Answer **(C)**.
:::

:::pq MCQ|B|B1.4 · like Q17
What is printed?
```python
def g(x, lst=None):
    lst = lst or []
    lst.append(x)
    return lst
a = []
b = [0]
r = g(1, a)
s = g(2, b)
print(a, b, r is a, s is b)
```
- (A) `[1] [0, 2] True True`
- (B) `[] [0, 2] False True`
- (C) `[] [0] False False`
- (D) `[1] [0] True False`
:::

:::ans Solution
`a` is empty, hence falsy: `lst` becomes a new list, `a` stays `[]` and `r is a` is False. `b = [0]` is truthy: it is mutated to `[0, 2]` and returned. Answer **(B)**.
:::

## B2 · Search: updates and counts {disc=Artificial Intelligence | q=Paper Q2, Q39, Q40}

### What slipped and the rules

**What slipped.** Q2: A* keeps the **cheapest** $g$ found so far, and the largest admissible $h$ is the true remaining cost. Q39: iterative deepening **restarts** from the root at every limit, so the removals of all the rounds add up. Q40: BFS holds a whole level; depth-limited search holds one path and its siblings.

:::theorem Rule 1 · A* on a node already on the frontier
A new path to $P$ replaces the old one only if its $g$ is smaller; then $f(P)=g_{\text{new}}+h(P)$. $h$ is **admissible** when $h(P)\le h^{*}(P)$, the true cheapest cost from $P$ to a goal; so the largest admissible value is $h^{*}(P)$.
:::

:::theorem Rule 2 · Counting iterative deepening
Run depth-limited search for $\ell=0,1,2,\dots$; each round starts again at the root. Count the removals of every full round, plus the removals of the last round up to and including the goal.
:::

:::theorem Rule 3 · Space
BFS: $O(b^{d})$ (a whole level). DFS: $O(bm)$. Depth-limited: $O(b\ell)$. Iterative deepening: $O(bd)$.
:::

### Worked example

:::example Paper Q39 · IDS removals
Tree: $S\to A,B$; $A\to C,D$; $B\to E$; $C\to G$.

| Limit | Removals | Count |
| --- | --- | --- |
| $\ell=0$ | $S$ | 1 |
| $\ell=1$ | $S,A,B$ | 3 |
| $\ell=2$ | $S,A,C,D,B,E$ | 6 |
| $\ell=3$ | $S,A,C,G$ | 4 |

Total $1+3+6+4=14$: key (C). Q2: $g$ falls from 8 to 5 (the path of cost 10 is ignored), $f=5+4=9$; $h^{*}(P)=3+4+2=9$: key (A).
:::

### New questions

:::pq MCQ|C|B2.1 · like Q2
In A* search, frontier node $P$ has $g(P)=12$ and $h(P)=5$. New paths then reach $P$ with costs 15 and 9, in that order. The only path from $P$ to a goal is $P\to X(2)\to Y(3)\to G(1)$. What are $f(P)$ after both arrivals and the largest admissible value of $h(P)$?
- (A) $17,\ 6$
- (B) $14,\ 5$
- (C) $14,\ 6$
- (D) $20,\ 6$
:::

:::ans Solution
15 is worse than 12, so it is ignored; 9 is better: $g=9$, $f=9+5=14$. $h^{*}(P)=2+3+1=6$. Answer **(C)**.
:::

:::pq NAT|16|B2.2 · like Q39
A tree has root $S$ with $S\to A,B$; $A\to C$; $B\to D,E$; $D\to G$ (children left to right; $G$ is the only goal). Iterative deepening runs with $\ell=0,1,2,3$, testing for the goal when a node is removed. The total number of node removals until $G$ is removed is ______.
:::

:::ans Solution
$\ell=0$: $S$ (1). $\ell=1$: $S,A,B$ (3). $\ell=2$: $S,A,C,B,D,E$ (6). $\ell=3$: $S,A,C,B,D,G$ (6). Total **16**.
:::

:::pq MCQ|D|B2.3 · like Q40
In a uniform tree with branching factor $b$, maximum depth $m$ and shallowest goal depth $d$, the worst-case **space** complexities of depth-first search and iterative deepening search are respectively
- (A) $O(b^{m}),\ O(b^{d})$
- (B) $O(bm),\ O(b^{d})$
- (C) $O(b^{d}),\ O(bd)$
- (D) $O(bm),\ O(bd)$
:::

:::ans Solution
DFS keeps one path of length $m$ with the siblings on it: $O(bm)$. IDS is DFS down to depth $d$: $O(bd)$. Answer **(D)**.
:::

:::pq NAT|26|B2.4 · like Q39
In a complete binary tree, the only goal is the **last** node (rightmost) at depth 3. Iterative deepening tests for the goal on removal. The total number of node removals, the goal included, is ______.
:::

:::ans Solution
Every round before the last removes the whole tree to its depth: $1+3+7=11$. The round $\ell=3$ removes all $15$ nodes, the goal last. Total $11+15=$ **26**.
:::

## B3 · Logic and quantifiers {disc=General Aptitude & Logic | q=Paper Q66, Q78, Q79}

### What slipped and the rules

**What slipped.** Q66 chose a converse or inverse in place of the contrapositive; Q78 negated "every" as "no"; Q79 swapped the order of $\forall$ and $\exists$.

:::theorem Rule 1 · The contrapositive is the only equivalent
$p\to q\equiv\neg q\to\neg p$. The converse $q\to p$ and the inverse $\neg p\to\neg q$ are **not** equivalent. $\neg(r\vee s)=\neg r\wedge\neg s$: "not (lost or delayed)" is "neither lost nor delayed".
:::

:::theorem Rule 2 · Negating "every"
$\neg\forall x\,(P(x)\to Q(x))\equiv\exists x\,(P(x)\wedge\neg Q(x))$: "some $P$ is not $Q$". "No $P$ is $Q$" is much stronger and is **not** the negation.
:::

:::theorem Rule 3 · The order of quantifiers
$\forall x\,\exists y$: $y$ may depend on $x$. $\exists y\,\forall x$: **one** $y$ must work for every $x$. Over $\mathbb{Z}$, $\forall x\exists y\,(x+y=5)$ is true ($y=5-x$) but $\exists y\forall x\,(x+y=5)$ is false.
:::

### New questions

:::pq MCQ|D|B3.1 · like Q66
Which statement is logically equivalent to "If it rains, then the match is cancelled or delayed"?
- (A) If the match is cancelled or delayed, it rained.
- (B) If it does not rain, the match is neither cancelled nor delayed.
- (C) If the match is not cancelled or not delayed, it did not rain.
- (D) If the match is neither cancelled nor delayed, it did not rain.
:::

:::ans Solution
Contrapositive: $\neg(c\vee d)\to\neg r$, and $\neg(c\vee d)$ is "neither cancelled nor delayed". (A) is the converse, (B) the inverse, (C) negates $c\wedge d$ instead. Answer **(D)**.
:::

:::pq MCQ|B|B3.2 · like Q78
The logical negation of "Every student who attended was given a certificate" is
- (A) No student who attended was given a certificate.
- (B) Some student who attended was not given a certificate.
- (C) Some student who was given a certificate did not attend.
- (D) Every student who attended was not given a certificate.
:::

:::ans Solution
$\neg\forall x(A(x)\to C(x))\equiv\exists x(A(x)\wedge\neg C(x))$. Answer **(B)**.
:::

:::pq MSQ|A,C,D|B3.3 · like Q79
Over the domain $\mathbb{Z}$, which of the following statements are true?
- (A) $\forall x\,\exists y\,(x<y)$
- (B) $\exists y\,\forall x\,(x<y)$
- (C) $\forall x\,\exists y\,(x+y=0)$
- (D) $\exists y\,\forall x\,(x\cdot y=0)$
:::

:::ans Solution
(A): $y=x+1$. (B): no integer is above all integers (try $x=y$). (C): $y=-x$. (D): $y=0$ works for every $x$. Answer **(A), (C), (D)**.
:::

:::pq MCQ|A|B3.4 · like Q78
$\neg\,\forall x\,\big(P(x)\to Q(x)\big)$ is equivalent to
- (A) $\exists x\,\big(P(x)\wedge\neg Q(x)\big)$
- (B) $\forall x\,\big(P(x)\wedge\neg Q(x)\big)$
- (C) $\exists x\,\big(\neg P(x)\wedge Q(x)\big)$
- (D) $\exists x\,\big(P(x)\to\neg Q(x)\big)$
:::

:::ans Solution
$\neg\forall=\exists\neg$, and $\neg(P\to Q)\equiv P\wedge\neg Q$. Answer **(A)**.
:::

## B4 · Vectors and linear systems {disc=Linear Algebra | q=Paper Q10, Q19, Q84, Q91, Q99}

### What slipped and the rules

**What slipped.** Five one-step computations: norms of a difference (Q84), an angle and a subspace test (Q99), convex weights at a crossing (Q19), the nearest-mean boundary (Q91), and which solution counts an $m\times n$ system can have (Q10).

:::theorem Rule 1 · Norms and angle
$\|w\|_1=\sum|w_i|$, $\|w\|_2=\sqrt{\sum w_i^{2}}$, $\|w\|_\infty=\max|w_i|$. $\cos\theta=\dfrac{u\cdot v}{\|u\|_2\|v\|_2}$.
:::

:::theorem Rule 2 · Subspace test
Contains 0, closed under $+$ and under scaling. $\{(x,y):xy=0\}$ (the two axes) fails $+$: $(1,0)+(0,1)=(1,1)$.
:::

:::theorem Rule 3 · Convex weights and nearest mean
A point on the segment from $a$ to $b$ is $\theta_1a+\theta_2b$ with $\theta_1+\theta_2=1$, $\theta_i\ge0$. Nearest-mean ($L_2$) boundary: the perpendicular bisector of $\mu_1\mu_2$.
:::

:::theorem Rule 4 · Solution counts of $Mx=p$, $M$ of size $m\times n$
Each system has 0, 1 or infinitely many solutions. A **unique** solution needs rank $n$, so $n\le m$; then no right side gives infinitely many. With $n>m$ a solution is never unique.
:::

### Worked example

:::example Paper Q19 and Q84
Q19: the segment from $(0,0)$ to $(4,4)$ is $y=x$; the one from $(0,3)$ to $(3,0)$ is $x+y=3$. They cross at $(1.5,1.5)=\tfrac58(0,0)+\tfrac38(4,4)$: key (A).
Q84: $u-v=(3,-4,0)$: $L_1=7$, $L_2=5$, $L_\infty=4$: key (A).
:::

### New questions

:::pq MCQ|A|B4.1 · like Q84
For $u=(3,0,4)$ and $v=(2,2,2)$, the $(L_1,L_2,L_\infty)$ norms of $u-v$ are
- (A) $(5,3,2)$
- (B) $(5,9,2)$
- (C) $(3,5,2)$
- (D) $(5,3,1)$
:::

:::ans Solution
$u-v=(1,-2,2)$: $L_1=5$, $L_2=\sqrt9=3$, $L_\infty=2$. (B) forgets the square root. Answer **(A)**.
:::

:::pq NAT|90|B4.2 · like Q99
The angle, in degrees, between $u=(1,2,2)$ and $v=(2,-2,1)$ is ______.
:::

:::ans Solution
$u\cdot v=2-4+2=0$, so $\cos\theta=0$ and $\theta=$ **90**.
:::

:::pq MCQ|B|B4.3 · like Q19
Class $+1$ has the points $(0,0)$ and $(6,3)$; class $-1$ has $(0,3)$ and $(4,-1)$. Where do the two segments cross, and what are the convex weights $(\theta_1,\theta_2)$ on $(0,0)$ and $(6,3)$?
- (A) $(2,1)$; $(\tfrac13,\tfrac23)$
- (B) $(2,1)$; $(\tfrac23,\tfrac13)$
- (C) $(3,1.5)$; $(\tfrac12,\tfrac12)$
- (D) The segments do not cross
:::

:::ans Solution
$y=\tfrac x2$ and $y=3-x$ meet at $(2,1)$, which lies on both segments. $(2,1)=\theta_2(6,3)$ gives $\theta_2=\tfrac13$, $\theta_1=\tfrac23$. (A) swaps the weights. Answer **(B)**.
:::

:::pq MCQ|C|B4.4 · like Q91
Class means are $\mu_1=(2,1)$ and $\mu_2=(2,7)$. Under nearest-mean ($L_2$) classification, what is the decision boundary and which class gets $(10,3.5)$?
- (A) $x_2=4$; Class 2
- (B) $x_1=2$; Class 1
- (C) $x_2=4$; Class 1
- (D) $x_1+x_2=6$; Class 2
:::

:::ans Solution
The perpendicular bisector of $(2,1)$–$(2,7)$ is $x_2=4$. The point has $x_2=3.5<4$: nearer $\mu_1$. A large $x_1$ does not matter. Answer **(C)**.
:::

:::pq MCQ|D|B4.5 · like Q10
Which of the following statements is **FALSE**?
- (A) There is $M\in\mathbb{R}^{2\times3}$ and $p,q$ such that $Mx=p$ has no solution and $Mx=q$ has infinitely many
- (B) There is $M\in\mathbb{R}^{3\times2}$ and $p,q$ such that $Mx=p$ has a unique solution and $Mx=q$ has none
- (C) There is $M\in\mathbb{R}^{2\times2}$ and $p,q$ such that both $Mx=p$ and $Mx=q$ have unique solutions
- (D) There is $M\in\mathbb{R}^{2\times3}$ and $p$ such that $Mx=p$ has a unique solution
:::

:::ans Solution
(D): 3 unknowns and rank at most 2 leave a free variable, so a solution is never unique. (A): rank 1. (B): rank 2 with 3 equations. (C): any invertible $M$. Answer **(D)**.
:::

## B5 · Short repairs {disc=Mixed | q=Paper Q44, Q48, Q95, Q97, Q98}

### Antonym analogy · Q44

:::theorem Rule
Name the link of the first pair in one sentence ("frugal is the **opposite** of extravagant"), then pick the option that makes the same sentence true. Transparent : **Opaque**.
:::

:::pq MCQ|C|B5.1
Candid : Evasive :: Lucid : ______
- (A) Clear
- (B) Bright
- (C) Obscure
- (D) Brief
:::

:::ans Solution
Candid is the opposite of evasive; lucid (easy to understand) is the opposite of obscure. (A) is a synonym. Answer **(C)**.
:::

:::pq MCQ|B|B5.2
Benevolent : Malevolent :: Ephemeral : ______
- (A) Brief
- (B) Permanent
- (C) Fleeting
- (D) Ethereal
:::

:::ans Solution
Opposites: ephemeral (short-lived) against permanent. (A) and (C) are synonyms. Answer **(B)**.
:::

### At least two of three events · Q48

:::theorem Rule
"At least two" = some pair both happen: $(A\cap B)\cup(B\cap C)\cup(A\cap C)$. "Exactly two" removes $A\cap B\cap C$; "exactly one" is the union of $A\cap B^{c}\cap C^{c}$ and its two partners.
:::

:::pq MCQ|B|B5.3
For events $A,B,C$, which expression equals "exactly one of $A,B,C$ occurs"?
- (A) $A\cup B\cup C$
- (B) $(A\cap B^{c}\cap C^{c})\cup(A^{c}\cap B\cap C^{c})\cup(A^{c}\cap B^{c}\cap C)$
- (C) $(A\cap B)\cup(B\cap C)\cup(C\cap A)$
- (D) $(A\cup B\cup C)\cap(A\cap B\cap C)^{c}$
:::

:::ans Solution
Each term is one event alone. (A) is "at least one", (C) "at least two", (D) "at least one but not all three". Answer **(B)**.
:::

:::pq NAT|0.5|B5.4
$A,B,C$ are independent events, each with probability $\tfrac12$. The probability that at least two of them occur is ______.
:::

:::ans Solution
Exactly two: $3\cdot\tfrac18$; all three: $\tfrac18$. Total $\tfrac48=$ **0.5**.
:::

### A bouncing ball · Q95

:::theorem Rule
Drop $h$, rebound ratio $r$: the ball goes down $h$, then up and down each rebound. Total $=h+2\cdot\dfrac{hr}{1-r}$. For Q95: $12+2\cdot\dfrac{3}{3/4}=12+8=20$.
:::

:::pq NAT|40|B5.5
A ball is dropped from 10 m and rebounds to $\tfrac35$ of its previous height each time. The total distance, in metres, that it travels before coming to rest is ______.
:::

:::ans Solution
$10+2\cdot\dfrac{6}{1-3/5}=10+2\cdot15=$ **40**.
:::

:::pq MCQ|A|B5.6
$1+\tfrac13+\tfrac19+\tfrac1{27}+\dots=$
- (A) $\tfrac32$
- (B) $\tfrac43$
- (C) $2$
- (D) $3$
:::

:::ans Solution
$\dfrac{1}{1-1/3}=\dfrac32$. Answer **(A)**.
:::

### Mean of the rest · Q97

:::theorem Rule
Work with **sums**: mean $\times$ count. In Q97: $5\cdot12=60$, $60-34=26$; two numbers with sum 26 and difference 6 are 16 and 10.
:::

:::pq NAT|14|B5.7
Six numbers have mean 10; four of them are 4, 9, 12 and 15. If the other two differ by 8, the larger of the two is ______.
:::

:::ans Solution
Sum $60$; the four add to 40; the other two add to 20 and differ by 8: 14 and 6. Answer **14**.
:::

:::pq MCQ|B|B5.8
The mean of 8 numbers is 15. When one number, 29, is removed, the mean of the other 7 is
- (A) 12
- (B) 13
- (C) 14
- (D) 15
:::

:::ans Solution
$(8\cdot15-29)/7=91/7=13$. Answer **(B)**.
:::

### Counting digits · Q98

:::theorem Rule
Fix the **last** digit first (it carries the divisibility), then the **first** (it cannot be 0), then the middle. Divisible by 6 = even and digit sum divisible by 3. Q98: the digit sets {0,1,2}, {0,2,4}, {1,2,3}, {2,3,4} give $3+4+2+4=13$.
:::

:::pq NAT|36|B5.9
How many 3-digit numbers with distinct digits from $\{0,1,2,3,4,5\}$ are divisible by 5?
:::

:::ans Solution
Last digit 0: first 5 ways, middle 4: 20. Last digit 5: first from $\{1,2,3,4\}$ (4 ways), middle 4: 16. Total **36**.
:::

:::pq MCQ|D|B5.10
How many 3-digit numbers with distinct digits from $\{1,2,3,4\}$ are divisible by 3?
- (A) 6
- (B) 8
- (C) 24
- (D) 12
:::

:::ans Solution
The digit sum must be a multiple of 3: {1,2,3} (6) and {2,3,4} (9). Each gives $3!=6$ numbers: 12. Answer **(D)**.
:::
