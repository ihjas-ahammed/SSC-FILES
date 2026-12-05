# 3.1 Counting equally likely outcomes and the binomial distribution

> **Discipline:** Probability & Statistics · **Source:** GATE DA 2024 Q.7

## Exam Question & Solution

The probability of a boy or a girl being born is $1/2$. For a family having only three children, what is the probability of having two girls and one boy?

- (A) $3/8$
- (B) $1/8$
- (C) $1/4$
- (D) $1/2$

**Worked solution.** Imagine writing down the 3 children in birth order like 3 coin flips (`B` or `G`). Each flip has $2$ equally likely choices, so there are $2\times 2\times 2 = 8$ equally likely sequences in total (each with probability $1/8$). How many of those 8 sequences have 1 boy and 2 girls? The single boy can be the 1st, 2nd, or 3rd child—just $\binom{3}{1} = 3$ ways (`BGG`, `GBG`, `GGB`).

![Eight equally likely 3-child birth orders highlighting BGG, GBG, GGB](review_sources/diagrams/sol_3_1_children3.svg)

So the probability is $3 \times \frac18 =$ **3/8 (Option A)**.

## Similar GATE-Style Question

A fair coin is tossed independently $4$ times. What is the probability of obtaining exactly $3$ heads and $1$ tail?

- (A) $1/16$
- (B) $1/4$
- (C) $3/8$
- (D) $1/2$

**Answer check:** (B) $1/4$ ($\binom{4}{3}(1/2)^4 = 4/16 = 1/4$).

## Concept Review

Let us build the binomial distribution step by step from first principles.

A **Bernoulli trial** is a single random experiment with exactly two outcomes—labeled "success" (probability $p$) and "failure" (probability $1-p$). Examples include one flip of a coin or checking whether a transmitted bit flips.

Perform $n$ *independent* Bernoulli trials with the *same* success probability $p$ on every trial, and let $X$ count the total number of successes. Then $X$ follows a **binomial distribution** with parameters $(n, p)$.

*Why the formula works:* Any single ordered sequence containing $k$ successes and $n-k$ failures has probability $p^k (1-p)^{n-k}$ by independence. There are $\binom{n}{k} = \frac{n!}{k!(n-k)!}$ distinct ways to place those $k$ successes among the $n$ positions. Adding over all $\binom{n}{k}$ mutually exclusive sequences gives:

$$P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}, \qquad k = 0, 1, \ldots, n.$$

*Watch the assumptions:* If trials are drawn *without replacement* from a small finite population, $p$ changes after each draw, so the binomial formula does *not* apply!

**Worked example 1 (Genetic carrier model).** Each child of two carriers inherits a condition independently with probability $p=0.25$. Across $n=4$ children, the chance that exactly $k=2$ inherit it is $\binom{4}{2}(0.25)^2(0.75)^2 = 6 \cdot \frac{1}{16} \cdot \frac{9}{16} = \frac{54}{256} \approx 0.211$.

![Binomial carrier model across 4 children giving 0.211](review_sources/diagrams/ex_3_1_1.jpg)

**Worked example 2 (Majority bit decoder).** A bit is sent $n=5$ times independently, each copy corrupted with probability $p=0.1$. The majority vote is correct whenever at most $2$ errors occur: $\binom{5}{0}(0.9)^5 + \binom{5}{1}(0.1)(0.9)^4 + \binom{5}{2}(0.1)^2(0.9)^3 \approx 0.9914$.

![5-bit packet decoder majority vote with 0, 1, or 2 bit errors](review_sources/diagrams/ex_3_1_2.jpg)

**Worked example 3 ("At least one" via complement).** With $n=4$ independent tests each detecting a flaw with probability $p=0.2$, the probability of *at least one* detection is $1 - P(X=0) = 1 - (0.8)^4 = 1 - 0.4096 = 0.5904$.

![Complement bar splitting 1 into all-miss 0.4096 and at-least-one 0.5904](review_sources/diagrams/ex_3_1_3.jpg)

**Worked example 4 (When binomial fails — sampling without replacement).** An urn holds $2$ red and $1$ blue ball; draw $2$ balls *without* replacement. True $P(2\text{ red}) = \frac{2}{3}\cdot\frac{1}{2} = \frac13$. Blindly plugging $n=2, p=2/3$ into binomial gives $(2/3)^2 = 4/9$—wrong because draws are dependent!

![Urn without replacement giving 1/3 rather than binomial 4/9](review_sources/diagrams/ex_3_1_4.jpg)

## Practice Review

### Q1
**Prompt.** A fair six-sided die is rolled independently $4$ times and the sequence of faces is recorded. How many ordered outcomes are in the sample space, and what is the probability of one specific sequence?

**Solution.** Each roll has $6$ choices, and the rolls do not affect one another, so the multiplication principle gives $6\times 6\times 6\times 6 = 6^4 = 1296$ equally likely ordered outcomes. Because every single sequence gets an equal share of $1$, any one specified sequence has probability $1/1296$.

**Try independently:**
- **1.1** A fair die is rolled independently $3$ times. Find the probability of obtaining the exact sequence $(2, 4, 6)$. || $1/216$.

### Q2
**Prompt.** A fair coin is tossed independently $3$ times. List all outcomes in the sample space, identify those with strictly more heads than tails, and find the probability of that event.

**Solution.** Write out all $2^3 = 8$ sequences cleanly: $\{HHH, HHT, HTH, THH, HTT, THT, TTH, TTT\}$. "More heads than tails" in 3 tosses means either 2 heads or 3 heads—that matches the first $4$ sequences ($HHH, HHT, HTH, THH$). Dividing $4$ winning outcomes by $8$ equally likely outcomes gives $4/8 = 1/2$.

**Try independently:**
- **2.1** In $3$ independent fair coin tosses, list all outcomes having at least two tails and find the probability. || $\{HTT, THT, TTH, TTT\}$; probability $4/8 = 1/2$.

### Q3
**Prompt.** From a committee pool of $8$ women and $6$ men, how many distinct committees consist of $3$ women and $3$ men?

**Solution.** Build the committee in two independent steps: first pick $3$ women out of $8$ (order inside a committee doesn't matter, so $\binom{8}{3} = \frac{8\cdot 7\cdot 6}{3\cdot 2\cdot 1} = 56$ choices); next pick $3$ men out of $6$ ($\binom{6}{3} = \frac{6\cdot 5\cdot 4}{3\cdot 2\cdot 1} = 20$ choices). Any choice of women can pair with any choice of men, so multiply: $56 \times 20 = 1120$ committees.

**Try independently:**
- **3.1** From $5$ women and $4$ men, how many committees of $2$ women and $2$ men can be formed? || $\binom{5}{2}\binom{4}{2} = 10 \times 6 = 60$.

### Q4
**Prompt.** An independent trial succeeds with probability $p = 1/4$. Using the binomial distribution, find the probability of exactly $2$ successes in $4$ trials.

**Solution.** Break this into two simple questions:

1. Pick *one* specific pattern with 2 successes (`S`) and 2 failures (`F`), say `SSFF`. Since each `S` has probability $1/4$ and each `F` has probability $1 - 1/4 = 3/4$, independence gives $(1/4)^2(3/4)^2 = \frac{1}{16}\cdot\frac{9}{16} = \frac{9}{256}$.
2. How many patterns place 2 `S`s among 4 spots? $\binom{4}{2} = 6$ ways (`SSFF, SFSF, SFFS, FSSF, FSFS, FFSS`).

Adding all 6 equal-probability patterns gives $6 \times \frac{9}{256} = \frac{54}{256} = \frac{27}{128}$.

**Try independently:**
- **4.1** A fair coin is tossed independently $5$ times. Find $P(\text{exactly } 3 \text{ heads})$. || $\binom{5}{3}(1/2)^5 = 10/32 = 5/16$.
- **4.2** Four independent trials each succeed with probability $p = 1/3$. Find $P(\text{exactly } 1 \text{ success})$. || $\binom{4}{1}(1/3)(2/3)^3 = 32/81$.
- **4.3** Three independent trials each succeed with probability $p = 0.2$. Find $P(\text{at least } 1 \text{ success})$. || $1 - 0.8^3 = 0.488$.
- **4.4** In $6$ independent tosses of a biased coin with $p = 1/3$, compute and compare $P(X=2)$ and $P(X=4)$. || $P(X=2) = 15(1/9)(16/81) = 240/729$; $P(X=4) = 15(1/81)(4/9) = 60/729$.

---

# 3.2 Squared distance to class means and affine scores

> **Discipline:** Linear Algebra · **Source:** GATE DA 2025 Q.55

## Exam Question & Solution

Consider a two-class problem in $\mathbb R^d$ with labels *red* and *green* and class means $\mu_{\mathrm{red}}, \mu_{\mathrm{green}}$. A classifier computes $f(x) = \|\mu_{\mathrm{red}} - x\|^2 - \|\mu_{\mathrm{green}} - x\|^2$, assigning *red* if $f(x)<0$ and *green* otherwise. Which of the following statements is/are correct?

- (A) The sample $x = 0$ is assigned the label *green* if $\|\mu_{\mathrm{red}}\| < \|\mu_{\mathrm{green}}\|$
- (B) $f$ is a linear function of $x$
- (C) $f(x) = w^\top x + b$, where $w$ and $b$ are functions of $\mu_{\mathrm{red}}$ and $\mu_{\mathrm{green}}$
- (D) $f$ is a quadratic polynomial in $x$

**Worked solution.** At first glance $\|\mu - x\|^2$ looks quadratic in $x$, like $x^2$. Let us open up both squared distances using $\|a - x\|^2 = \|a\|^2 - 2a^\top x + \|x\|^2$:

$$\begin{aligned}
f(x) &= \left(\|\mu_{\mathrm{red}}\|^2 - 2\mu_{\mathrm{red}}^\top x + \cancel{\|x\|^2}\right) \\
&\quad - \left(\|\mu_{\mathrm{green}}\|^2 - 2\mu_{\mathrm{green}}^\top x + \cancel{\|x\|^2}\right).
\end{aligned}$$

Magic—the $+\|x\|^2$ terms are identical and cancel straight out! Grouping the remaining $x$-part and constant part gives:

$$f(x) = \underbrace{2(\mu_{\mathrm{green}} - \mu_{\mathrm{red}})^\top}_{w^\top} x + \underbrace{\left(\|\mu_{\mathrm{red}}\|^2 - \|\mu_{\mathrm{green}}\|^2\right)}_{b}.$$

![Perpendicular bisector separating class means red and green](review_sources/diagrams/sol_3_2_bisect.svg)

So **(C)** is true and **(D)** is false (no $x^2$ left!). For **(A)**, plug in $x = 0$: $f(0) = \|\mu_{\mathrm{red}}\|^2 - \|\mu_{\mathrm{green}}\|^2$. If *red*'s mean is closer to the origin ($\|\mu_{\mathrm{red}}\| < \|\mu_{\mathrm{green}}\|$), then $f(0) < 0$, which assigns *red*, not *green*! The official key accepts **both (B) and (C)** (using "linear" in the ML sense of a linear classifier $w^\top x + b$).

## Similar GATE-Style Question

In $\mathbb R^d$, let class means be $\mu_1$ and $\mu_2$, and define $g(x) = \|\mu_1 - x\|^2 - \|\mu_2 - x\|^2$. If $g(x) = w^\top x + b$, what are $w$ and $b$?

- (A) $w = \mu_2 - \mu_1,\quad b = \|\mu_1\|^2 - \|\mu_2\|^2$
- (B) $w = 2(\mu_2 - \mu_1),\quad b = \|\mu_1\|^2 - \|\mu_2\|^2$
- (C) $w = 2(\mu_1 - \mu_2),\quad b = \|\mu_2\|^2 - \|\mu_1\|^2$
- (D) $w = 2(\mu_2 - \mu_1),\quad b = \|\mu_2 - \mu_1\|^2$

**Answer check:** (B) $w = 2(\mu_2 - \mu_1),\ b = \|\mu_1\|^2 - \|\mu_2\|^2$.

## Concept Review

A score $f(x) = w^\top x + b$ is called an **affine transformation** (or affine function) whenever $b$ may be nonzero. In strict linear algebra, a *linear* function must map $0$ to $0$ ($L(0)=0$) and obey $L(u+v) = L(u)+L(v)$, whereas adding a nonzero intercept $b$ breaks $f(0)=0$. The word *affine* comes from Latin *affinis* ("neighboring" or "related"): an affine map takes a pure linear map $w^\top x$ and translates it by $b$, keeping lines flat and parallel planes parallel without fixing the origin!

*Role of $w$ and $b$:* In $f(x) = 2(\mu_{\mathrm{green}} - \mu_{\mathrm{red}})^\top x + (\|\mu_{\mathrm{red}}\|^2 - \|\mu_{\mathrm{green}}\|^2)$, $w = 2(\mu_{\mathrm{green}} - \mu_{\mathrm{red}})$ points from the *red* mean toward the *green* mean, and the bias $b = \|\mu_{\mathrm{red}}\|^2 - \|\mu_{\mathrm{green}}\|^2$ equals $f(0)$, shifting the equal-distance perpendicular bisector closer to whichever mean is nearer the origin.

**Worked example 1 (1D means).** Let $\mu_{\mathrm{red}} = 1$ and $\mu_{\mathrm{green}} = 5$. Then $w = 2(5-1) = 8$ and $b = 1^2 - 5^2 = -24$, so $f(x) = 8x - 24$. Setting $f(x)=0$ places the decision boundary at $x = 3$, the exact midpoint.

![1D nearest-mean separator at midpoint x=3](review_sources/diagrams/ex_3_2_1.svg)

**Worked example 2 (Shifted 1D means, same $w$).** Shift both means right by $2$: $\mu_{\mathrm{red}} = 3$, $\mu_{\mathrm{green}} = 7$. Their separation is unchanged, so $w = 2(7-3) = 8$ stays the same, while $b = 9 - 49 = -40$ moves the boundary to $x = 5$.

![Shifted 1D means keeping slope w=8 while moving b to -40](review_sources/diagrams/ex_3_2_2.svg)

**Worked example 3 (Equal-norm means in $\mathbb R^2$).** Let $\mu_{\mathrm{red}} = (1,0)$ and $\mu_{\mathrm{green}} = (0,1)$. Then $w = (-2, 2)$ and $b = 1 - 1 = 0$, giving $f(x_1, x_2) = -2x_1 + 2x_2$. Because $b = 0$, the decision boundary $x_1 = x_2$ passes through the origin, and here $f$ is strictly linear too!

![Equal-norm means giving linear boundary x1=x2 through origin](review_sources/diagrams/ex_3_2_3.svg)

**Worked example 4 (Origin test via $b$).** Let $\mu_{\mathrm{red}} = (0,0)$ and $\mu_{\mathrm{green}} = (2,2)$. Then $w = (4,4)$ and $b = 0 - 8 = -8$. At the origin, $f(0,0) = b = -8 < 0$, assigning *red*—matching intuition since $(0,0)$ lies at distance $0$ from $\mu_{\mathrm{red}}$.

![Origin test assigning (0,0) to closer red class mean](review_sources/diagrams/ex_3_2_4.svg)

## Practice Review

### Q1
**Prompt.** For $u = (3,4)$ and $v = (8,6)$, compute $u\cdot v$ and $\|u - v\|^2$.

**Solution.** Multiply matching slots and add for the dot product: $u\cdot v = 3(8) + 4(6) = 24 + 24 = 48$. For the squared distance between $u$ and $v$, first subtract coordinates: $u - v = (3-8, 4-6) = (-5, -2)$, then square each gap and add: $\|u-v\|^2 = (-5)^2 + (-2)^2 = 25 + 4 = 29$.

**Try independently:**
- **1.1** For $p=(2,4)$ and $q=(5,0)$, compute $p\cdot q$ and $\|p-q\|^2$. || $p\cdot q = 10$; $\|p-q\|^2 = 9+16 = 25$.

### Q2
**Prompt.** Using symmetry and distributivity of the dot product, derive the expansion for $\|v+w\|^2$.

**Solution.** Write $\|v+w\|^2$ as $(v+w)\cdot(v+w)$ and distribute step by step:

$$\|v+w\|^2 = v\cdot v + v\cdot w + w\cdot v + w\cdot w.$$

Since $w\cdot v = v\cdot w$ by symmetry and $v\cdot v = \|v\|^2$, $w\cdot w = \|w\|^2$, the two middle terms combine into $2v\cdot w$, giving $\|v\|^2 + 2v\cdot w + \|w\|^2$.

**Try independently:**
- **2.1** Compute $\|v+w\|^2$ when $\|v\|^2=9$, $\|w\|^2=4$, and $v\cdot w = 1$. || $9 + 2(1) + 4 = 15$.

### Q3
**Prompt.** Suppose class means are $p=(2,0)$ (class 1) and $q=(0,4)$ (class 2). Write $f(x) = \|p-x\|^2 - \|q-x\|^2$ in the form $w^\top x + b$, find the equal-distance boundary, and classify the origin $(0,0)$.

**Solution.** Use our exact formulas $w = 2(q - p)$ and $b = \|p\|^2 - \|q\|^2$:

1. $q - p = (0-2, 4-0) = (-2, 4)$, so $w = 2(-2, 4) = (-4, 8)$.
2. $\|p\|^2 = 2^2 + 0^2 = 4$ and $\|q\|^2 = 0^2 + 4^2 = 16$, so $b = 4 - 16 = -12$. Thus $f(x_1, x_2) = -4x_1 + 8x_2 - 12$.
3. The equal-distance boundary is where $f(x)=0$: $-4x_1 + 8x_2 = 12$, or dividing by $8$: $x_2 = \tfrac12 x_1 + \tfrac32$.
4. At the origin $(0,0)$, $f(0,0) = b = -12 < 0$, meaning squared distance to $p$ ($4$) is smaller than to $q$ ($16$), so $(0,0)$ belongs to class 1 ($p$).

**Try independently:**
- **3.1** For means $p=(0,0)$ and $q=(6,0)$, find $w$, $b$, and the equal-distance boundary. || $w=(12,0),\ b=-36$; boundary $x_1 = 3$.
- **3.2** For means $p=(1,1)$ and $q=(1,5)$, find $w$, $b$, and the equal-distance boundary. || $w=(0,8),\ b=2-26=-24$; boundary $x_2 = 3$.
- **3.3** For $p=(2,0)$ and $q=(0,2)$, find $w, b$ and classify $x=(3,1)$ by computing $f(x) = \|p-x\|^2 - \|q-x\|^2$. || $w=(-4,4),\ b=0$; $f(3,1)=-8 < 0$, closer to $p$.
- **3.4** Find $w, b$ and the equal-distance line for means $p=(-1,0)$ and $q=(3,2)$. || $w=(8,4),\ b=1-13=-12$; boundary $2x_1 + x_2 = 3$.

### Q4
**Prompt.** For two distinct class representatives $p$ and $q$ with equal norms ($\|p\| = \|q\|$), show that the equal-distance boundary passes through the origin and explain what happens to $w$ and $b$.

**Solution.** Think about standing right at the origin $(0,0)$: your distance to $p$ is $\|p\|$, and your distance to $q$ is $\|q\|$. When $\|p\| = \|q\|$, you are equally far from both points—so $(0,0)$ *must* sit right on the tie line! Algebraically, in $f(x) = 2(q-p)^\top x + (\|p\|^2 - \|q\|^2)$, equal norms kill the intercept ($b = \|p\|^2 - \|q\|^2 = 0$), so $f(0) = 0$ and the boundary $w^\top x = 0$ passes through the origin (turning $f$ into a strictly linear function!). Meanwhile, because $p$ and $q$ are distinct points ($p \ne q$), $w = 2(q-p) \ne 0$, so the boundary is a genuine hyperplane rather than zero everywhere.

**Try independently:**
- **4.1** Does the perpendicular bisector of $p=(3,4)$ and $q=(0,5)$ pass through $(0,0)$? Justify using $b$. || Yes; $\|p\|^2=25=\|q\|^2$, so $b=0$.
- **4.2** For $p=(1,0)$ and $q=(0,2)$, find $b=f(0)$ and determine which mean is closer to the origin. || $b = 1 - 4 = -3 < 0$, so $p$ is closer.
- **4.3** For $p=(a,0)$ and $q=(0,2)$, find all real $a$ for which the equal-distance boundary contains $(0,0)$. || $a^2 = 4 \implies a = \pm 2$.
- **4.4** Can two *distinct* equal-norm representatives $p \ne q$ yield $f(x)=0$ for *all* $x \in \mathbb R^d$? || No; $w = 2(q-p) \ne 0$, so $f(x)$ varies across space.

---

# 3.3 Nearest neighbours, distance ranking, and majority votes

> **Discipline:** Database Management & Warehousing · **Source:** GATE DA 2024 Q.63

## Exam Question & Solution

Given the 2D dataset of 5 labelled points shown below (using Euclidean distance), find the minimum odd value of $k$ in the $k$-nearest neighbor algorithm for which the diamond ($\diamond$) query point is assigned the label **square**.

{{Q63_PLOT}}

**Worked solution.** Stand at the query diamond $q = (2,1)$ and measure squared Euclidean distance $d^2 = (x_1 - 2)^2 + (x_2 - 1)^2$ to all 5 neighbors (no square roots needed since squaring keeps order!):

- Circle $(1,1)$: $(1-2)^2 + (1-1)^2 = 1$ (closest!).
- Circle $(1,2)$: $(1-2)^2 + (2-1)^2 = 2$.
- Square $(3,2)$: $(3-2)^2 + (2-1)^2 = 2$ (ties with circle $(1,2)$!).
- Square $(2,3)$: $(2-2)^2 + (3-1)^2 = 4$.
- Square $(3,3)$: $(3-2)^2 + (3-1)^2 = 5$.

Now grow $k$ through odd numbers $1, 3, 5$:

- *$k = 1$:* Only the single closest point $(1,1)$ votes $\implies$ *circle*.
- *$k = 3$:* Take the 3 closest points: $(1,1)$ [circle], $(1,2)$ [circle], and $(3,2)$ [square]. Notice there is no ambiguity because *both* tied $d^2=2$ points fit inside the top 3! Votes are $2$ circles vs. $1$ square $\implies$ still *circle*.
- *$k = 5$:* All 5 points vote $\implies 3$ squares vs. $2$ circles $\implies$ *square* wins!

So the smallest odd $k$ that flips the vote to square is **5**.

## Similar GATE-Style Question

Suppose 5 training points in $\mathbb R^2$ are: circles at $(0,0), (1,0), (0,2)$ and squares at $(2,1), (3,0)$. Using Euclidean distance for query $q = (2,0)$, break equal-distance ties by larger first coordinate, then larger second coordinate. What is the minimum odd $k$ in $k$-NN that assigns label **circle** to $q$?

**Answer check:** $5$ (distances squared to $q=(2,0)$: sq $(2,1)$ is $1$, sq $(3,0)$ is $1$, cir $(1,0)$ is $1$, cir $(0,0)$ is $4$, cir $(0,2)$ is $8$; for $k=3$, 2 squares vs 1 circle $\to$ square; the tie rule selects square $(3,0)$ at $k=1$; at $k=5$, 3 circles vs 2 squares $\to$ circle).

## Concept Review

In distance-based classification, follow three rules.

*Ranking without square roots:* Because $\sqrt{\cdot}$ strictly increases for nonnegative numbers, sorting training points by squared Euclidean distance $\sum_j (x_j - q_j)^2$ gives the exact same ranking as Euclidean distance $\sqrt{\sum_j (x_j - q_j)^2}$.

*Changing $k$:* Visualizing concentric circles centered at the query shows how increasing $k$ expands the neighborhood radius, keeping earlier neighbors and admitting new ones whose labels can flip the majority vote.

A **distance tie** occurs when two or more points sit at the exact same distance from the query straddling the $k$-th boundary slot (requiring a deterministic tie-break rule). Even with *all distinct distances*, a *vote tie* can still happen whenever there are $\ge 3$ classes (or when $k$ is even for $2$ classes).

{{TEACHING_KNN}}

**Worked example 1 (Sorting with $d^2$).** Query $(0,0)$ and training points $A=(1,2)$ circle, $B=(2,1)$ square, $C=(0,1)$ square. Squared distances: $C:1$, $A:5$, $B:5$. $k=1$ selects $C$ (square); $k=3$ gives 2 squares, 1 circle (square).

![2D k-NN squared distances around query (0,0)](review_sources/diagrams/ex_3_3_1.svg)

**Worked example 2 (Majority flips as $k$ grows).** Ordered labels by distance: *circle, square, square, circle, square*. Prefixes give: $k=1\to$ circle ($1$–$0$); $k=3\to$ square ($2$–$1$); $k=5\to$ square ($3$–$2$).

![Sorted k-NN label sequence flipping majority at k=3 and k=5](review_sources/diagrams/ex_3_3_2.svg)

**Worked example 3 (Distance tie breaking at $k=1$).** Query $(0,0)$ has $(1,0)$ labeled *red* and $(-1,0)$ labeled *blue*, both at distance $1$. Odd $k=1$ does *not* prevent ambiguity because the tie is in *distance* before voting starts!

![Distance tie between (-1,0) blue and (1,0) red at k=1](review_sources/diagrams/ex_3_3_3.svg)

**Worked example 4 (Vote tie with odd $k=3$ and 3 classes).** Distinct distances $1, 2, 3$ with labels *red, blue, green*. At $k=3$, each class gets $1$ vote—an unbreakable 3-way vote tie despite odd $k$.

![3-way 1-1-1 vote tie despite odd k=3 and distinct distances](review_sources/diagrams/ex_3_3_4.svg)

## Practice Review

### Q1
**Prompt.** Compute the squared Euclidean distance and Euclidean distance between $(22, 1, 42, 10)$ and $(20, 0, 36, 8)$.

**Solution.** Subtract matching coordinates one by one: $22-20=2$, $1-0=1$, $42-36=6$, $10-8=2$. Square each gap and add: $2^2 + 1^2 + 6^2 + 2^2 = 4 + 1 + 36 + 4 = 45$ (squared Euclidean distance). Taking the square root gives Euclidean distance $\sqrt{45} = 3\sqrt{5} \approx 6.71$.

**Try independently:**
- **1.1** Compute the squared Euclidean distance and Euclidean distance between $(1, 3, 0)$ and $(4, 3, 4)$. || Squared distance $9+0+16 = 25$; Euclidean distance $5$.

### Q2
**Prompt.** Rank the five points $x_1=(1.5,1.7)$, $x_2=(2,1.9)$, $x_3=(1.6,1.8)$, $x_4=(1.2,1.5)$, and $x_5=(1.5,1.0)$ in ascending Euclidean distance from $q=(1.4,1.6)$, noting any ties.

**Solution.** Find squared distances from $q=(1.4, 1.6)$ (squaring avoids square roots while keeping the exact ranking):

- $d^2(x_1) = (0.1)^2 + (0.1)^2 = 0.02$
- $d^2(x_2) = (0.6)^2 + (0.3)^2 = 0.45$
- $d^2(x_3) = (0.2)^2 + (0.2)^2 = 0.08$
- $d^2(x_4) = (-0.2)^2 + (-0.1)^2 = 0.05$
- $d^2(x_5) = (0.1)^2 + (-0.6)^2 = 0.37$

Sorting from smallest ($0.02$) to largest ($0.45$) gives **$x_1, x_4, x_3, x_5, x_2$**, with no ties.

**Try independently:**
- **2.1** Rank $(2,0)$, $(0,1)$, and $(1,1)$ by distance from the origin $(0,0)$. || $(0,1)$ ($d^2=1$), $(1,1)$ ($d^2=2$), $(2,0)$ ($d^2=4$).

### Q3
**Prompt.** Given query $(0,0)$, circles at $(0,1)$ and $(0,4)$, and squares at $(2,0)$, $(0,3)$, and $(5,0)$, find the $k$-NN prediction for $k = 1, 3, 5$.

**Solution.** First sort all 5 points by squared distance from $(0,0)$:

1. $(0,1)$ circle ($d^2 = 1$)
2. $(2,0)$ square ($d^2 = 4$)
3. $(0,3)$ square ($d^2 = 9$)
4. $(0,4)$ circle ($d^2 = 16$)
5. $(5,0)$ square ($d^2 = 25$)

Now count votes inside each prefix: $k=1$ takes `#1` $\implies$ *circle*; $k=3$ takes `#1–3` (1 circle, 2 squares) $\implies$ *square*; $k=5$ takes all 5 (2 circles, 3 squares) $\implies$ *square*.

**Try independently:**
- **3.1** Five neighbors sorted by distance have labels `A, B, A, B, B`. Predict the class for $k=1, 3, 5$. || $k=1 \to A$, $k=3 \to A$, $k=5 \to B$.

### Q4
**Prompt.** A query is equidistant from two nearest training points having opposite labels, and all other points are farther away. Explain why $k=1$ still requires a distance tie-breaking rule even though $k=1$ is odd.

**Solution.** People often think *"odd $k$ avoids all ties!"*—but odd $k$ only prevents a 2-class *vote* tie *after* you have already picked your $k$ neighbors! Here the tie happens *earlier* while picking who gets to vote: two points with opposite labels sit at the exact same nearest distance, both competing for the single $k=1$ seat. Because $k=1$ can invite only *one* of them, the algorithm needs a deterministic tie-break rule (such as smaller index or random seed) to pick one before voting begins.

**Try independently:**
- **4.1** Query $0$ on a line has $-2$ (red) and $+2$ (blue). With $k=1$ and a "smaller coordinate wins ties" rule, what is predicted? || Red.
- **4.2** Query $0$ has $-1$ (red), $+1$ (red), and $+3$ (blue). Is the $k=1$ prediction ambiguous? || No—both tied closest points have label red.
- **4.3** Four points sit at distances $1, 2, 2, 2$ with labels `A, A, B, B` respectively. Show why $k=3$ depends on tie order. || Picking `(A, A, B)` predicts `A`, whereas picking `(A, B, B)` predicts `B`.
- **4.4** Give a 3-class example with $k=3$ and *strictly distinct* distances where a vote tie occurs. || Three points at distances $1, 2, 3$ with labels Red, Blue, Green (1 vote each).

---

# 3.4 Entropy, conditional entropy, and information gain

> **Discipline:** Machine Learning · **Source:** GATE DA 2024 Q.62

## Exam Question & Solution

Ten cricket matches between "Green" and "Blue" are recorded in Table C with attributes `Pitch` ($S$ spin, $F$ pace) and `Format` ($O$ one-day, $T$ test). Compute $\mathrm{InformationGain}(C, \text{Pitch})$ with respect to `Winner` (rounded off to two decimal places).

| Match | Pitch | Format | Winner |
| :-: | :-: | :-: | :--- |
| 1 | $S$ | $T$ | Green |
| 2 | $S$ | $T$ | Blue |
| 3 | $F$ | $O$ | Blue |
| 4 | $S$ | $O$ | Blue |
| 5 | $F$ | $T$ | Green |
| 6 | $F$ | $O$ | Blue |
| 7 | $S$ | $O$ | Green |
| 8 | $F$ | $T$ | Blue |
| 9 | $F$ | $O$ | Blue |
| 10 | $S$ | $O$ | Green |

**Worked solution.** Imagine all 10 matches sitting in one big jar (4 Green marbles, 6 Blue marbles). We want to know how much *less* messy the jar becomes when we sort the matches into two smaller jars by `Pitch` ($S$ vs. $F$):

*Step 1 — Messiness before splitting (Parent entropy):* Out of $10$ matches, $4/10$ are Green and $6/10$ are Blue:

$$H(Y) = -\frac{4}{10}\log_2\frac{4}{10} - \frac{6}{10}\log_2\frac{6}{10} \approx 0.97095\text{ bits}.$$

*Step 2 — Spin jar ($S$, 5 matches):* Matches 1, 2, 4, 7, 10 have $3$ Green and $2$ Blue. Notice $(3/5, 2/5)$ is the same mix ratio as $(6/10, 4/10)$! So $H(Y\mid S) = -\frac35\log_2\frac35 - \frac25\log_2\frac25 \approx 0.97095\text{ bits}$.

*Step 3 — Pace jar ($F$, 5 matches):* Matches 3, 5, 6, 8, 9 have $1$ Green and $4$ Blue (much cleaner!). $H(Y\mid F) = -\frac15\log_2\frac15 - \frac45\log_2\frac45 \approx 0.72193\text{ bits}$.

*Step 4 — Weighted average messiness after splitting:* Each jar holds $5/10 = \frac12$ of the matches:

$$H(Y\mid \text{Pitch}) = \frac{5}{10}(0.97095) + \frac{5}{10}(0.72193) \approx 0.84644\text{ bits}.$$

![Cricket pitch split comparing Spin S and Pace F child entropies](review_sources/diagrams/sol_3_4_jar.svg)

*Step 5 — Information gain (messiness removed):* Subtract new from old: $0.97095 - 0.84644 = 0.12451\text{ bits} \approx$ **0.12**.

## Similar GATE-Style Question

A dataset $D$ of $8$ records has target labels `(4 Yes, 4 No)`. Splitting on attribute $A$ creates two branches: $A=1$ has `(3 Yes, 1 No)` and $A=0$ has `(1 Yes, 3 No)`. Compute $\mathrm{InformationGain}(D, A)$ in bits (rounded off to three decimal places).

**Answer check:** $0.189$ bits ($H(D)=1$; both branches have size $4$ and entropy $H(\tfrac34,\tfrac14)\approx 0.81128$; gain $= 1 - 0.81128 = 0.18872 \approx 0.189$).

## Concept Review

Using base-2 logarithms (units in bits):

**Entropy** $H(Y) = -\sum_y p(y)\log_2 p(y)$ measures average label uncertainty (using $0\log_2 0 = 0$). A *pure* node (all labels identical, e.g. $p=(1,0)$) has $H=0$ bits; a *50–50* binary node has maximum binary uncertainty $H=1$ bit.

**Conditional entropy** $H(Y\mid X) = \sum_x p(x)\,H(Y\mid X=x)$ takes the *weighted average* of the child entropies, where each child branch's weight $p(x) = n_x / N$ is its fraction of the parent's rows! Never take an unweighted mean of child entropies when branch sizes differ.

**Information gain** $\mathrm{Gain}(Y; X) = H(Y) - H(Y\mid X)$ measures how many bits of target uncertainty the split removes. Always $0 \le \mathrm{Gain}(Y; X) \le H(Y)$.

**Worked example 1 (Pure split $\implies$ maximum gain).** Parent has 4 Yes, 4 No ($H=1$ bit). Split into child 1 `(4 Yes, 0 No)` ($H=0$) and child 2 `(0 Yes, 4 No)` ($H=0$). Conditional entropy $= 0$, so $\mathrm{Gain} = 1 - 0 = 1$ bit.

![Pure split producing Gain = 1.0 bit](review_sources/diagrams/ex_3_4_1.svg)

**Worked example 2 (Uninformative split $\implies$ zero gain).** Parent `(4 Yes, 4 No)` splits into `(2 Yes, 2 No)` and `(2 Yes, 2 No)`. Every child stays 50–50 ($H=1$), so $H(Y\mid X) = \tfrac12(1) + \tfrac12(1) = 1$ and $\mathrm{Gain} = 0$.

![Uninformative 50-50 split yielding Gain = 0](review_sources/diagrams/ex_3_4_2.svg)

**Worked example 3 (Unequal branch sizes).** Parent `(4 Yes, 4 No)` splits into a small pure branch `(2 Yes, 0 No)` and a larger mixed branch `(2 Yes, 4 No)`. Weights are $2/8 = \tfrac14$ and $6/8 = \tfrac34$:

$$\begin{aligned}
H(Y\mid X) &= \frac14(0) + \frac34 H\!\left(\frac13, \frac23\right) \\
&\approx \tfrac34(0.9183) \approx 0.6887\text{ bits}, \\
\mathrm{Gain} &\approx 1 - 0.6887 = 0.3113\text{ bits}.
\end{aligned}$$

![Unequal branch split weighting pure 1/4 leaf and mixed 3/4 leaf](review_sources/diagrams/ex_3_4_3.svg)

**Worked example 4 (Multiclass entropy).** A 3-class node with counts `(2, 2, 2)` has probabilities $(\tfrac13, \tfrac13, \tfrac13)$, giving $H = -3(\frac13\log_2\frac13) = \log_2 3 \approx 1.585$ bits.

![Balanced 3-class node with entropy log2(3) bits](review_sources/diagrams/ex_3_4_4.svg)

## Practice Review

### Q1
**Prompt.** Compute the entropy (in bits) of groups with target counts $(5,5)$, $(9,1)$, and $(10,0)$, and order them from lowest to highest uncertainty.

**Solution.** Entropy asks *"how hard is it to guess a random item's label?"*

- *$(10,0)$:* All $10$ items have the exact same label—zero surprise! $H = -1\log_2 1 = 0$ bits.
- *$(9,1)$:* Almost everything is the first label ($0.9$ vs $0.1$), so guessing is easy: $H = -0.9\log_2 0.9 - 0.1\log_2 0.1 \approx 0.469$ bits.
- *$(5,5)$:* Half and half ($0.5$ vs $0.5$)—pure coin-flip uncertainty! $H = -0.5\log_2 0.5 - 0.5\log_2 0.5 = 1$ bit.

Order from cleanest to most uncertain: **$(10,0) < (9,1) < (5,5)$**.

**Try independently:**
- **1.1** Compute the entropy of a group with counts $(2, 2)$. || $1$ bit.
- **1.2** Compare the entropies of groups $(8, 2)$ and $(2, 8)$. || Identical: $-0.8\log_2 0.8 - 0.2\log_2 0.2 \approx 0.722$ bits.
- **1.3** Find the entropy of a pure group with counts $(0, 7)$. || $0$ bits.
- **1.4** Without full logs, which has greater entropy: $(7,3)$ or $(6,4)$? Why? || $(6,4)$, because its proportions lie closer to equal balance $(0.5,0.5)$.

### Q2
**Prompt.** Suppose $(X,Y)$ takes only the pairs $(0,0)$, $(0,1)$, and $(1,1)$, each with probability $1/3$. Find $H(Y)$, $H(Y\mid X)$, and $\mathrm{Gain}(Y;X)$.

**Solution.** Picture 3 equally likely cards: `(0,0)`, `(0,1)`, and `(1,1)`.

*Step 1 — Parent entropy $H(Y)$:* Look only at $Y$. One card has $Y=0$ ($1/3$) and two cards have $Y=1$ ($2/3$):

$$H(Y) = -\frac13\log_2\frac13 - \frac23\log_2\frac23 \approx 0.9183\text{ bits}.$$

*Step 2 — Split by $X$ (Conditional entropy $H(Y\mid X)$):* When $X=0$ (2 cards: `(0,0)` and `(0,1)` — weight $2/3$), $Y$ is 50–50, so $H(Y\mid X=0) = 1$ bit. When $X=1$ (1 card: `(1,1)` — weight $1/3$), $Y$ is *guaranteed* to be $1$, so $H(Y\mid X=1) = 0$ bits! Weighted average: $H(Y\mid X) = \frac23(1) + \frac13(0) = \frac23 \approx 0.6667$ bits.

*Step 3 — Information gain:* Knowing $X$ cuts uncertainty from $0.9183$ down to $0.6667$, gaining $0.9183 - 0.6667 \approx 0.2516$ bits.

**Try independently:**
- **2.1** If $X$ and $Y$ are independent fair bits ($0$ or $1$ with probability $1/2$), find $H(Y\mid X)$. || $1$ bit (knowing $X$ leaves $Y$ completely uncertain).
- **2.2** If $X$ is a fair bit and $Y = X$, find $H(Y) - H(Y\mid X)$. || $1 - 0 = 1$ bit.
- **2.3** Suppose $P(X=0)=1/4$ (when $Y$ is fair $50$–$50$) and $P(X=1)=3/4$ (when $Y=1$ always). Find $H(Y\mid X)$. || $\frac14(1) + \frac34(0) = 0.25$ bits.
- **2.4** Two equal-sized groups ($X=0, X=1$) have positive target fractions $1/4$ and $3/4$, respectively. Find $H(Y)$ and $H(Y\mid X)$. || $H(Y)=1$ bit; $H(Y\mid X) = H(1/4, 3/4) \approx 0.811$ bits.

### Q3
**Prompt.** A 12-row dataset has target counts $(6,6)$. Split $A$ yields child groups $(3,0)$ and $(3,6)$, whereas split $B$ yields $(3,3)$ and $(3,3)$. Compare their information gains.

**Solution.** Start with the 12-row parent `(6,6)`: 50–50 balance means $H(Y) = 1$ bit.

- *Split $A$:* Child 1 has $3$ rows `(3,0)` (weight $3/12 = \frac14$) and is completely pure ($H=0$). Child 2 has $9$ rows `(3,6)` (weight $9/12 = \frac34$) with fractions $(1/3, 2/3)$, giving $H(1/3, 2/3) \approx 0.9183$ bits. Weighted child entropy $= \frac14(0) + \frac34(0.9183) \approx 0.6887$ bits, so $\mathrm{Gain}_A = 1 - 0.6887 \approx 0.3113$ bits.
- *Split $B$:* Both children `(3,3)` stay 50–50 ($H=1$ bit each), so $H(Y\mid B) = \frac12(1) + \frac12(1) = 1$ bit $\implies \mathrm{Gain}_B = 0$ bits.

Split $A$ wins easily because it produces one pure group and tilts the other!

**Try independently:**
- **3.1** An 8-row balanced parent $(4,4)$ splits either into pure groups $(4,0),(0,4)$ or into balanced groups $(2,2),(2,2)$. Give both gains. || $1$ bit vs. $0$ bits.
- **3.2** A parent $(3,1)$ splits into $(2,0)$ and $(1,1)$. Compute the information gain. || $H(3/4,1/4) - \frac12(0) - \frac12(1) \approx 0.8113 - 0.5 = 0.3113$ bits.
- **3.3** On a $(4,4)$ parent, compare split $(3,1),(1,3)$ with $(2,2),(2,2)$. || First gains $1 - 0.8113 \approx 0.1887$ bits; second gains $0$.
- **3.4** A 9-row split gives one 3-row group with entropy $1$ bit and one 6-row pure group. Find $H(Y\mid X)$. || $\frac{3}{9}(1) + \frac{6}{9}(0) = \frac13$ bit.

### Q4
**Prompt.** If every nonempty child produced by splitting on attribute $X$ is pure (contains only one target label), express $\mathrm{Gain}(Y; X)$ in terms of $H(Y)$.

**Solution.** If every child jar contains *only one color* of marble, then once you look inside a child jar there is zero guessing left: every child has entropy $H(Y\mid X=x) = 0$. Multiplying each child's $0$ by its weight $p(x)$ and adding gives $H(Y\mid X) = 0$. Therefore $\mathrm{Gain}(Y;X) = H(Y) - 0 = H(Y)$—a completely pure split removes $100\%$ of the original uncertainty!

**Try independently:**
- **4.1** A 1-bit parent splits into two pure children. What is the information gain? || $1$ bit.
- **4.2** A pure parent splits into two nonempty children. What is the information gain? || $0$ bits (both parent and children have entropy $0$).
- **4.3** If $H(Y) = 0.72$ bits and $\mathrm{Gain}(Y;X) = 0.72$ bits, what must hold for every nonempty child? || Every nonempty child is pure ($H=0$).
- **4.4** A node with $4$ equally frequent classes is split into $4$ pure children (one per class). How many bits of information are gained? || $\log_2 4 = 2$ bits.
