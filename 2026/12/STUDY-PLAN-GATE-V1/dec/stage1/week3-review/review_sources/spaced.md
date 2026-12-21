# Spaced practice — come back to it {tab=SPACED}

A topic stays only if you **recall it again after a gap**, and each return should come a little later than the one before. Mix the topics in one sitting: a mixed set trains you to pick the method, which a block of one topic does not. Every item here is graded by the topic's Evaluate button.

## C1 · The return schedule {disc=Plan | q=Monday 21 December 2026 is day 0}

### When to come back

| Date | Gap | What to do | Time |
| --- | --- | --- | --- |
| Tue 22 Dec | +1 day | Set S1 (Week 3 recall), untimed. Mark each miss. | 30 min |
| Thu 24 Dec | +3 days | Week 2 retest: the 20 wrong and 3 blank items of the Week 2 paper (list in C4), at 1.5 min each, in `/review/gate-2/`. | 35 min |
| Mon 28 Dec | +7 days | Set S2 (keep-alive), timed. Redo the S1 items you marked. Then Sets 1–2 of the Week 3 practice paper. | 60 min |
| Mon 4 Jan | +14 days | Sets S1 and S2 again, mixed, timed. Sets 3–6 of the Week 3 practice paper. | 90 min |
| Mon 18 Jan | +28 days | One flagged problem of each Week 3 reading (Part A) and one question of each B section. | 60 min |

If the Python items (B1) or the "local against global" items (4.2) still score under 50% on 28 December, redo that section's worked example and its new questions before the 4 January sitting.

:::theorem How to use a set
1. Cover the solutions. 2. Answer every item; a guess is better than a blank. 3. Mark the items that took more than 2 minutes as well as the wrong ones. 4. At the next date, start with the marked items.
:::

## C2 · Set S1: Week 3 recall {disc=Mixed | q=16 items, one per Week 3 reading, shuffled}

### Set S1

:::pq MCQ|A|S1.1 · 4.4
Three fair dice are thrown. The probability that at least one shows a 6 is
- (A) $\tfrac{91}{216}$
- (B) $\tfrac12$
- (C) $\tfrac{125}{216}$
- (D) $\tfrac36$
:::

:::ans Solution
$1-\left(\tfrac56\right)^{3}=1-\tfrac{125}{216}=\tfrac{91}{216}$. (D) adds the parts. Answer **(A)**.
:::

:::pq NAT|0|S1.2 · 1.3
$\displaystyle\lim_{x\to0}x^{2}\sin\frac1x=$ ______.
:::

:::ans Solution
$-x^{2}\le x^{2}\sin\tfrac1x\le x^{2}$ and both bounds tend to 0: **0** by the squeeze theorem.
:::

:::pq NAT|2|S1.3 · 3.2
$r(name, skill)$ holds (A, x), (A, y), (B, x), (C, y), (C, x), and $s(skill)$ holds x and y. The number of tuples in $r\div s$ is ______.
:::

:::ans Solution
A ✓✓, B ✓✗, C ✓✓: **2**.
:::

:::pq NAT|-1|S1.4 · 2.3
$f(x)=x^{2}$ for $x\le1$ and $f(x)=ax+b$ for $x>1$. If $f$ is differentiable at 1, then $b=$ ______.
:::

:::ans Solution
Slope: $a=2$. Value: $a+b=1$, so $b=$ **−1**.
:::

:::pq MCQ|B|S1.5 · 1.4
$Q$ is a $3\times3$ matrix whose columns are orthonormal. Then $Q^{-1}$ is
- (A) $Q$
- (B) $Q^{T}$
- (C) $-Q$
- (D) not always defined
:::

:::ans Solution
$Q^{T}Q=I$ (each column has length 1 and is orthogonal to the others), so $Q^{-1}=Q^{T}$. Answer **(B)**.
:::

:::pq MCQ|D|S1.6 · 4.2
$f$ is twice differentiable with $f'(c)=0$ and $f''(c)=0$. What is certain at $c$?
- (A) a local minimum
- (B) a local maximum
- (C) no extreme value
- (D) none of these is certain
:::

:::ans Solution
$x^{4}$, $-x^{4}$ and $x^{3}$ at 0 give all three cases. Answer **(D)**.
:::

:::pq NAT|1.5|S1.7 · 2.1
An attribute has mean 40 and standard deviation 5. The z-score of the value 47.5 is ______.
:::

:::ans Solution
$(47.5-40)/5=$ **1.5**.
:::

:::pq NAT|9|S1.8 · 3.4
$S_1=\{x\in\mathbb{R}^{3}:x^{T}x\le9\}$ and $S_2$ is a subspace of $\mathbb{R}^{3}$ of dimension two. The area of $S_1\cap S_2$, divided by $\pi$, is ______.
:::

:::ans Solution
A plane through the centre cuts a disk of the full radius 3: area $9\pi$. Answer **9**.
:::

:::pq MCQ|C|S1.9 · 1.1
Two entity sets are joined by a **many-to-many** relationship set with no attributes of its own, and every attribute is single-valued. The minimum number of tables needed is
- (A) 1
- (B) 2
- (C) 3
- (D) 4
:::

:::ans Solution
Many-to-many needs its own table of the two keys: $2+1=3$. Answer **(C)**.
:::

:::pq NAT|10|S1.10 · 2.4
The largest number of comparisons that binary search makes on a sorted array of 1000 entries is ______.
:::

:::ans Solution
$\lfloor\lg1000\rfloor+1=9+1=$ **10**.
:::

:::pq MSQ|A,D|S1.11 · 3.1
$s(E, C)$ has the foreign key $E$ referencing the primary key $A$ of $r(A, B)$. Which operations can violate the foreign key constraint?
- (A) Inserting a row into $s$
- (B) Deleting a row from $s$
- (C) Inserting a row into $r$
- (D) Deleting a row from $r$
:::

:::ans Solution
$\Pi_E(s)\subseteq\Pi_A(r)$ can break when the left grows or the right shrinks. Answer **(A), (D)**.
:::

:::pq MCQ|C|S1.12 · 4.3
$f''(x)>0$ for every $x\in\mathbb{R}$. Which statement is always true?
- (A) $f$ has a minimum
- (B) $f$ is bounded below
- (C) $f'(x)=0$ for at most one $x$
- (D) $f$ has exactly one stationary point
:::

:::ans Solution
$f'$ is strictly increasing. (A), (D) fail for $e^{x}$; (B) fails for $e^{x}+x$. Answer **(C)**.
:::

:::pq MCQ|D|S1.13 · 1.2
Which expression checks that every name in relation $P$ also appears in relation $R$?
- (A) $\Pi_{name}(R)\setminus\Pi_{name}(P)=\phi$
- (B) $\Pi_{name}(P)\cap\Pi_{name}(R)=\phi$
- (C) $\Pi_{name}(P)\cup\Pi_{name}(R)=\Pi_{name}(P)$
- (D) $\Pi_{name}(P)\setminus\Pi_{name}(R)=\phi$
:::

:::ans Solution
$X\subseteq Y\iff X\setminus Y=\phi$ with $X$ the names of $P$. (A) and (C) test the reverse inclusion. Answer **(D)**.
:::

:::pq MCQ|B|S1.14 · 2.2
For a relation $r(A, B)$, which expression is **not** valid?
- (A) $\Pi_{A}(\sigma_{B=1}(r))$
- (B) $\sigma_{B=1}(\Pi_{A}(r))$
- (C) $\sigma_{B=1}(\Pi_{A,B}(r))$
- (D) $\Pi_{A}(r)$
:::

:::ans Solution
After $\Pi_A$ there is no column $B$ to test. Answer **(B)**.
:::

:::pq MCQ|C|S1.15 · 3.3
$f$ and $g$ are differentiable at $c$. Which of these need **not** be differentiable at $c$?
- (A) $f+g$
- (B) $f\cdot g$
- (C) $f\circ g$
- (D) $3f$
:::

:::ans Solution
$f\circ g$ needs $f$ smooth at $g(c)$, which is not given. Answer **(C)**.
:::

:::pq NAT|12|S1.16 · 4.1
$R(A, B)$ has 3 rows and $S(C, D)$ has 4 rows. The number of rows in $R\bowtie S$ is ______.
:::

:::ans Solution
No shared column: the natural join is the Cartesian product, $3\times4=$ **12**.
:::

## C3 · Set S2: keep-alive {disc=Mixed | q=8 items from Weeks 1–2 that were right}

### Set S2

:::pq MCQ|C|S2.1 · A* search
An A* frontier holds $X$ ($g=4$, $h=6$), $Y$ ($g=7$, $h=2$) and $Z$ ($g=2$, $h=9$). Which node is removed first?
- (A) $X$
- (B) $Z$
- (C) $Y$
- (D) a tie between $X$ and $Y$
:::

:::ans Solution
$f(X)=10$, $f(Y)=9$, $f(Z)=11$. Answer **(C)**.
:::

:::pq NAT|2.5|S2.2 · Projection
The projection of $b=(2,3)$ onto the line through $a=(1,1)$ is $p=(p_1,p_2)$. Then $p_1=$ ______.
:::

:::ans Solution
$p=\dfrac{a\cdot b}{a\cdot a}a=\dfrac52(1,1)$, so $p_1=$ **2.5**.
:::

:::pq NAT|0.08(0.08to0.09)|S2.3 · Bayes
A disease affects 1% of people. A test is positive for 90% of the sick and for 10% of the healthy. The probability that a person who tests positive is sick, to two decimal places, is ______.
:::

:::ans Solution
$\dfrac{0.01\cdot0.9}{0.01\cdot0.9+0.99\cdot0.1}=\dfrac{0.009}{0.108}\approx$ **0.08**.
:::

:::pq MCQ|B|S2.4 · Entropy
The entropy, in bits, of a variable with probabilities $\tfrac12,\tfrac14,\tfrac14$ is
- (A) 1
- (B) 1.5
- (C) 2
- (D) 0.75
:::

:::ans Solution
$\tfrac12\cdot1+\tfrac14\cdot2+\tfrac14\cdot2=1.5$. Answer **(B)**.
:::

:::pq MCQ|A|S2.5 · Tautology
Which of the following is a tautology?
- (A) $p\to(p\vee q)$
- (B) $(p\vee q)\to p$
- (C) $p\wedge\neg p$
- (D) $(p\to q)\to(q\to p)$
:::

:::ans Solution
If $p$ is true, $p\vee q$ is true. (B) and (D) fail at $p$ false, $q$ true; (C) is never true. Answer **(A)**.
:::

:::pq NAT|0.25|S2.6 · Limits
$\displaystyle\lim_{x\to4}\frac{\sqrt x-2}{x-4}=$ ______.
:::

:::ans Solution
$x-4=(\sqrt x-2)(\sqrt x+2)$, so the limit is $\dfrac1{\sqrt4+2}=$ **0.25**.
:::

:::pq MCQ|D|S2.7 · Nearest neighbour
Training points: $(0,0)$ red, $(4,0)$ blue, $(1,3)$ blue. With 1-nearest neighbour ($L_2$), the point $(1,1)$ is classified as
- (A) blue
- (B) a tie
- (C) it cannot be decided
- (D) red
:::

:::ans Solution
Distances: $\sqrt2\approx1.41$ to red, $\sqrt{10}$ and $2$ to the blues. Answer **(D)**.
:::

:::pq NAT|6|S2.8 · Median
The median of 3, 9, 1, 7, 5, 11 is ______.
:::

:::ans Solution
Sorted: 1, 3, 5, 7, 9, 11; the middle two average to $(5+7)/2=$ **6**.
:::

## C4 · Week 2 retest list {disc=Plan | q=Thursday 24 December, in /review/gate-2/}

### Items to redo

| Set | Items to redo | Repair section |
| --- | --- | --- |
| 1 (Day 1) | Q2, Q10, Q14, Q15, Q16, Q17 | B2, B4, B1 |
| 2 (Day 2) | Q19 | B4 |
| 3 (Day 3) | Q39, Q40, Q44, Q48 | B2, B5 |
| 4 (Day 4) | Q66 and the one blank item | B3 |
| 5 (Week 1 repair) | Q78, Q79, Q84 and the two blank items | B3, B4 |
| 6 (Spaced) | Q91, Q95, Q97, Q98, Q99 | B4, B5 |

The blank items are the unanswered ones on the paper's review screen in `/review/gate-2/`. Do the repair section first, then the items, at 1.5 minutes each.
