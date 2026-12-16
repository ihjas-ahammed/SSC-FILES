# Spaced practice — come back to it {tab=SPACED}

A topic stays only if you **recall it again after a gap**. Each return should come a little later than the one before. Mix the topics in one sitting: a mixed set trains you to pick the method, which a block of one topic does not. Answers are at the back of the book.

## C1 · The return schedule {disc=Plan | q=Tuesday 15 December 2026 is day 0}

| Date | Gap | What to do | Time |
| --- | --- | --- | --- |
| Wed 16 Dec | +1 day | Set S1 (Week 2 recall), untimed. Mark each miss. | 30 min |
| Fri 18 Dec | +3 days | Week 1 retest: only the 28 wrong and 38 blank items, timed at 1.5 min each (question explorer). | 100 min |
| Tue 22 Dec | +7 days | Set S2 (Week 1 keep-alive), timed. Redo the S1 items you marked. | 40 min |
| Tue 29 Dec | +14 days | Sets S1 and S2 again, mixed together, timed. | 45 min |
| Tue 12 Jan | +28 days | One flagged problem of each Week 2 reading (Part A) and one practice item of each B section. | 60 min |

If Python (B1) or logic (B2, B3) still scores under 50% on 18 December, do one extra trace drill from B1 before Week 3 starts.

:::theorem How to use a set
1. Cover the answers. 2. Write an answer for every item; a guess is better than a blank. 3. Mark the items that took more than 2 minutes as well as the wrong ones. 4. At the next date, start with the marked items.
:::

## C2 · Set S1: Week 2 recall {disc=Mixed | q=16 items, one per Week 2 reading, shuffled}

:::new S1.1
A frontier holds $X$ ($g=3$, $h=5$) and $Y$ ($g=6$, $h=1$). Which node does A* remove first?
:::

:::ans S1.1
$Y$: $f=7<8$.
:::

:::new S1.2
Five integers have mean 10, median 12 and the single mode 15. Ignoring permutations, how many picks are there?
:::

:::ans S1.2
Sum 50; $x_4=x_5=15$; $x_1+x_2=8$ with $x_1<x_2$: $(0,8),(1,7),(2,6),(3,5)$. **4**.
:::

:::new S1.3
Three circles carry 1, 2 and 4; a region carries the sum of its circles. Which number is in "circles 2 and 4 only"?
:::

:::ans S1.3
6.
:::

:::new S1.4
Every row of $A$ adds to 3. $B=A^2-3A$. How many solutions has $B\mathbf x=\mathbf 0$?
:::

:::ans S1.4
$B\mathbf 1=(9-9)\mathbf 1=\mathbf 0$: infinitely many.
:::

:::new S1.5
A $3\times3$ matrix $M$ gives a unique solution of $M\mathbf x=\mathbf p$. Can $M\mathbf x=\mathbf q$ have no solution?
:::

:::ans S1.5
No. Rank 3, so every $\mathbf q$ is reached (exactly once).
:::

:::new S1.6
$P$ projects $\mathbb R^4$ onto a line. What is $\dim N(P)$?
:::

:::ans S1.6
$4-1=3$.
:::

:::new S1.7
Which search is informed: uniform-cost or greedy best-first?
:::

:::ans S1.7
Greedy best-first (it uses $h$).
:::

:::new S1.8
Box 1 (1 white, 1 black) and box 2 (2 white) are chosen with probability $\tfrac12$ each. A white ball is drawn. $P(\text{box 2}\mid\text{white})$?
:::

:::ans S1.8
$\dfrac{1/2}{1/4+1/2}=\tfrac23$.
:::

:::new S1.9
```python
def f(x, a=[]):
    a.append(x)
    return len(a)
print(f(1), f(2), f(3, []))
```
:::

:::ans S1.9
`1 2 1`.
:::

:::new S1.10
$Z$ is standard normal and $X=-3Z+2$. Find $E[(X-E[X])Z]$.
:::

:::ans S1.10
$-3$.
:::

:::new S1.11
`outer` makes `x = []` and returns `inner`, which appends to `x` and returns it. `g = outer(); g(1); h = outer()`. What does `print(h(2))` show?
:::

:::ans S1.11
`[2]`.
:::

:::new S1.12
Find $\lim_{x\to\infty}\left(\sqrt{x^2+8x}-x\right)$.
:::

:::ans S1.12
$\dfrac{8x}{\sqrt{x^2+8x}+x}\to4$.
:::

:::new S1.13
Is $\{(x,y):xy=0\}$ a subspace of $\mathbb R^2$?
:::

:::ans S1.13
No: $(1,0)$ and $(0,1)$ are in it, but their sum $(1,1)$ is not.
:::

:::new S1.14
Circles $(0,0)$, $(2,2)$; squares $(2,0)$, $(0,2)$. Linearly separable?
:::

:::ans S1.14
No: both segments pass through $(1,1)$.
:::

:::new S1.15
Whisper : Shout :: Drizzle : ?  (a) Mist (b) Downpour (c) Cloud (d) Drip
:::

:::ans S1.15
**(b)** Higher intensity.
:::

:::new S1.16
Is $\neg(p\to q)\equiv p\wedge\neg q$?
:::

:::ans S1.16
Yes: both are true only in the row $p=\mathrm T$, $q=\mathrm F$.
:::

## C3 · Set S2: Week 1 keep-alive {disc=Mixed | q=12 items from the topics you got right}

These topics scored well on the test. One item each keeps them from fading.

:::new S2.1
Class means $\mu_1=(0,0)$ and $\mu_2=(4,0)$. A point goes to the nearer mean. Where is the boundary? Which class gets $(1,5)$?
:::

:::ans S2.1
The line $x_1=2$; class 1.
:::

:::new S2.2
$P(A)=P(B)=0.5$, $P(A\cap B)=0.25$. Find $\operatorname{cov}(1_A,1_B)$.
:::

:::ans S2.2
$0.25-0.25=0$.
:::

:::new S2.3
$a^2+b^2+c^2=1$. Find the largest value of $2a+b+2c$.
:::

:::ans S2.3
Cauchy–Schwarz: $\|(2,1,2)\|=3$.
:::

:::new S2.4
10% have a condition. A test is positive for 90% of them and for 10% of the others. $P(\text{condition}\mid+)$?
:::

:::ans S2.4
$0.09/(0.09+0.09)=0.5$.
:::

:::new S2.5
Glance : Stare :: Sip : ?  (a) Gulp (b) Drink (c) Taste (d) Cup
:::

:::ans S2.5
**(a)**
:::

:::new S2.6
How many arrangements of the letters of LETTER?
:::

:::ans S2.6
$6!/(2!\,2!)=180$.
:::

:::new S2.7
Values 1, 2, 3 occur 2, 3 and 5 times. Find the mean.
:::

:::ans S2.7
$(2+6+15)/10=2.3$.
:::

:::new S2.8
Find $\sum_{n\ge0}\left(\tfrac13\right)^n$.
:::

:::ans S2.8
$\tfrac32$.
:::

:::new S2.9
Give the natural domain of $\dfrac1{\sqrt{x-2}}$.
:::

:::ans S2.9
$x>2$.
:::

:::new S2.10
What is the name of a heuristic with $h(n)\le h^*(n)$ for every $n$?
:::

:::ans S2.10
Admissible.
:::

:::new S2.11
Tree $S\to A,B$; $A\to C$; $B\to D$. Breadth-first order?
:::

:::ans S2.11
$S,A,B,C,D$.
:::

:::new S2.12
A node holds 7 positives and no negatives. Its entropy?
:::

:::ans S2.12
0.
:::
