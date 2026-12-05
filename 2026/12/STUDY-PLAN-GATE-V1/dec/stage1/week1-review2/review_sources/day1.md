# 1.1 Increasing and decreasing functions

> **Discipline:** Calculus & Optimization · **Source:** GATE DA 2025 Q.7

## Exam Question & Solution

Weight of a person can be expressed as a function of their age. The function usually varies from person to person. Suppose this function is identical for two brothers, and it monotonically increases till the age of 50 years and then it monotonically decreases. Let $a_1$ and $a_2$ (in years) denote the ages of the brothers and $a_1 < a_2$.

Which one of the following statements is correct about their age on the day when they attain the same weight?

- (A) $a_1 < a_2 < 50$
- (B) $a_1 < 50 < a_2$
- (C) $50 < a_1 < a_2$
- (D) Either $a_1 = 50$ or $a_2 = 50$

**Worked solution.** Picture walking up a hill until age $50$ (the peak) and then walking down the other side after age $50$. Since both brothers follow the exact same weight curve $W(a)$ and $a_1 < a_2$, the younger brother ($a_1$) and older brother ($a_2$) are at two *different* places on the path that happen to sit at the *same* height $W(a_1) = W(a_2)$.

![Weight curve hill peaking at age 50 showing a1 before 50 and a2 after 50](review_sources/diagrams/sol_1_1_hill.svg)

- Could both brothers still be walking uphill ($a_1 < a_2 \le 50$)? No! On the strictly monotone increasing stretch $[0, 50]$, every step forward puts you strictly higher ($W(a_1) < W(a_2)$), so they could never have the same weight.
- Could both brothers already be walking downhill ($50 \le a_1 < a_2$)? No! On the strictly monotone decreasing stretch $[50, \infty)$, every step forward puts you strictly lower ($W(a_1) > W(a_2)$), so again they could not tie.
- That also rules out either brother standing right at the unique summit ($50$), because no other point is as tall as the peak.

Therefore, the younger brother must still be on the way up while the older brother is already on the way down: **$a_1 < 50 < a_2$ (Option B)**.

## Similar GATE-Style Question

A reaction yield $Y(T)$ is identical for two trials and strictly increases with temperature $T$ for $T \le 80^\circ\text{C}$, then strictly decreases for $T \ge 80^\circ\text{C}$. If two trials at temperatures $T_1 < T_2$ produce the exact same yield $Y(T_1) = Y(T_2)$, which statement MUST be true?

- (A) $T_1 < T_2 \le 80$
- (B) $T_1 < 80 < T_2$
- (C) $80 \le T_1 < T_2$
- (D) $T_1 + T_2 = 160$

**Answer check:** (B) $T_1 < 80 < T_2$ (equal outputs cannot occur on the same strictly monotone side, and symmetry is not required).

## Concept Review

To sketch functions reliably without memorizing isolated cases, start from standard calculus toolkit curves ($x, x^2, x^3, 1/x, 1/x^2, \sqrt{x}, |x|, x^{2/3}$) and apply four checks.

The **domain** of $f$ is the set of all real inputs $x$ for which $f(x)$ is a real number—never divide by zero, and keep expressions inside even roots ($\sqrt{\cdot}$) nonnegative. Cube roots and odd powers allow all real inputs.

Adding a constant $k$ outside ($f(x)+k$) produces a **vertical shift** of the graph up by $k$ units (or down if $k<0$). Adding $h$ inside ($f(x+h)$) shifts the graph horizontally left by $h$ units (or right if $h<0$).

A **reflection** mirrors a graph across a coordinate axis: $-f(x)$ flips the curve vertically across the $x$-axis (reversing increasing and decreasing intervals), whereas $f(-x)$ flips it horizontally across the $y$-axis (reversing both the domain side and the left-to-right direction). Multiplying by $c > 1$ stretches vertically in $cf(x)$ or compresses horizontally in $f(cx)$.

*Asymptotes & cusps:* Where a denominator hits zero (e.g., $x=a$ in $1/(x-a)$), mark a possible vertical asymptote. A cancelled factor may give a hole instead. Check for divergence and examine the sign of $y$ on each side separately—a gap in the domain splits monotonicity checks into separate open intervals. For $t^{2/3} = (\sqrt[3]{t})^2$, outputs stay nonnegative with a sharp cusp at $t=0$.

**Worked example 1.** Sketch $y = |x - 2| - 1$. Start from $y = |x|$, shift right by $2$, then down by $1$. The vertex moves from $(0,0)$ to $(2,-1)$. For $x < 2$ the slope is $-1$ (decreasing on $(-\infty, 2]$); for $x > 2$ the slope is $+1$ (increasing on $[2, \infty)$).

![Worked example 1 curve sketch for |x-2|-1](review_sources/diagrams/ex_1_1_1.svg)

**Worked example 2.** Sketch $y = 1 - \sqrt{x}$. Domain is $x \ge 0$. Reflect $\sqrt{x}$ across the $x$-axis to get $-\sqrt{x}$ (decreasing on $[0,\infty)$), then shift up by $1$. Anchor points: $(0,1)$, $(1,0)$, $(4,-1)$.

![Worked example 2 curve sketch for 1-sqrt(x)](review_sources/diagrams/ex_1_1_2.svg)

**Worked example 3.** Sketch $y = \frac{1}{(x-1)^2}$. Domain excludes $x=1$ (vertical asymptote). On $(-\infty,1)$, as $x \to 1^-$ the denominator shrinks toward $0^+$, so $y$ increases toward $+\infty$. On $(1,\infty)$, $y$ decreases from $+\infty$ toward $0$.

![Worked example 3 curve sketch for 1/(x-1)^2](review_sources/diagrams/ex_1_1_3.svg)

**Worked example 4.** Sketch $y = (x+1)^{2/3}$. Domain is $(-\infty,\infty)$ since cube roots accept negatives. Shift $y = x^{2/3}$ left by $1$ to place the cusp at $(-1,0)$. Anchor points: $(-9,4)$, $(-2,1)$, $(-1,0)$, $(0,1)$, $(7,4)$. Decreasing on $(-\infty,-1]$, increasing on $[-1,\infty)$.

![Worked example 4 curve sketch for (x+1)^(2/3)](review_sources/diagrams/ex_1_1_4.svg)

## Practice Review

### Q1
**Prompt.** A piecewise tent graph connects $(0,0)$ to $(1,1)$ and then $(1,1)$ to $(2,0)$ with straight line segments. Find a formula for the function, state its increasing and decreasing intervals, and find all inputs where the output is $\tfrac12$.

**Solution.** Think of a tent with two straight roof slopes meeting at $(1,1)$:

1. *Left slope $[0,1]$:* Going from $(0,0)$ to $(1,1)$ rises $1$ step up for $1$ step right (slope $+1$), so $y = x$. Because it climbs uphill left-to-right, it is strictly increasing on $[0,1]$.
2. *Right slope $[1,2]$:* Going from $(1,1)$ to $(2,0)$ drops $1$ step down for $1$ step right (slope $-1$). Using point $(2,0)$ gives $y = 2 - x$. It goes downhill left-to-right, so it is strictly decreasing on $[1,2]$.
3. *Finding height $y = \tfrac12$:* Slice the tent horizontally at height $\tfrac12$. The left side hits $x = \tfrac12$, and the right side hits $2 - x = \tfrac12 \implies x = \tfrac32$.

**Try independently:**
- **1.1** A piecewise V-shaped graph joins $(0,2)$ to $(2,0)$ and $(2,0)$ to $(4,2)$. Write its piecewise formula, state its decreasing and increasing intervals, and find all $x$ where $y = \tfrac12$. || $y=2-x$ on $[0,2]$ (dec.) and $y=x-2$ on $[2,4]$ (inc.); $x = \tfrac32, \tfrac52$.

### Q2
**Prompt.** Sketch each of the 10 functions on its real domain, note any symmetry or asymptote, and state the intervals where it is strictly increasing or strictly decreasing: (1) $y=-x^3$, (2) $y=-1/x^2$, (3) $y=-1/x$, (4) $y=1/|x|$, (5) $y=\sqrt{|x|}$, (6) $y=\sqrt{-x}$, (7) $y=x^3/8$, (8) $y=-4\sqrt{x}$, (9) $y=-x^{3/2}$, (10) $y=(-x)^{2/3}$.

**Solution.** For every curve below, first check which $x$-values are legal (domain), then see how a minus sign or scale changes the parent shape:

- *(1) $y=-x^3$:* Every real $x$ works (domain $\mathbb R$). The minus sign flips $y=x^3$ upside down across the $x$-axis (odd, origin-symmetric), turning an always-rising S-curve into an always-falling curve on $(-\infty,\infty)$.
- *(2) $y=-1/x^2$:* You cannot divide by $0$, so domain is $x\ne 0$ (asymptotes $x=0$ and $y=0$). Squaring keeps $x^2 > 0$ on both sides, so the minus sign keeps both branches negative and even ($y$-axis symmetric): falling toward $-\infty$ on $(-\infty,0)$ and climbing back up toward $0$ on $(0,\infty)$.
- *(3) $y=-1/x$:* Domain $x\ne 0$ (asymptotes $x=0, y=0$). Flipping $1/x$ across the $x$-axis gives an odd curve rising from $0$ toward $+\infty$ on $(-\infty,0)$ and rising from $-\infty$ toward $0$ on $(0,\infty)$.
- *(4) $y=1/|x|$:* Domain $x\ne 0$. The asymptotes are $x=0$ and $y=0$. Taking $|x|$ keeps both sides positive and even ($y$-axis symmetric): rising up to $+\infty$ on $(-\infty,0)$ and falling toward $0$ on $(0,\infty)$.
- *(5) $y=\sqrt{|x|}$:* $|x|\ge 0$ for all $x \in \mathbb R$, so the entire real line is valid (even, sharp cusp at $(0,0)$). Left of $0$ it drops to $0$ on $(-\infty,0]$; right of $0$ it rises on $[0,\infty)$.
- *(6) $y=\sqrt{-x}$:* Under a square root we need $-x \ge 0$, which means $x \le 0$ (domain $(-\infty,0]$). This mirrors $\sqrt{x}$ across the $y$-axis: starting high at $(-4,2), (-1,1)$ and falling down to $(0,0)$, strictly decreasing on $(-\infty,0]$.
- *(7) $y=x^3/8$:* Dividing by $8$ squashes $y=x^3$ vertically (domain $\mathbb R$, odd), so it still rises everywhere on $(-\infty,\infty)$.
- *(8) $y=-4\sqrt{x}$:* Domain $[0,\infty)$. Stretching $\sqrt{x}$ by $4$ and reflecting across the $x$-axis sends it downward from $(0,0)$ through $(1,-4)$, strictly decreasing on $[0,\infty)$.
- *(9) $y=-x^{3/2}$:* Since $x^{3/2}=(\sqrt{x})^3$, we need $x\ge 0$ (domain $[0,\infty)$). Reflecting across the $x$-axis makes it strictly decreasing from $(0,0)$ downward on $[0,\infty)$.
- *(10) $y=(-x)^{2/3}$:* Cube roots work for negative numbers too, and squaring gives $|x|^{2/3}\ge 0$ (domain $\mathbb R$, even, cusp at $(0,0)$): falling on $(-\infty,0]$ and rising on $[0,\infty)$.

{{SKETCH_GRID}}

**Try independently:**
- **2.1** Sketch $y = 2 - |x|$, state its domain and symmetry, and identify its increasing and decreasing intervals. || Domain $\mathbb R$, even; increasing on $(-\infty,0]$, decreasing on $[0,\infty)$, peak at $(0,2)$.
- **2.2** Sketch $y = \frac{1}{x - 2}$, identify its vertical and horizontal asymptotes, and give its monotonicity intervals. || Domain $x\ne 2$; asymptotes $x=2, y=0$; decreasing on $(-\infty,2)$ and on $(2,\infty)$.
- **2.3** Sketch $y = -\sqrt{x + 1}$, find its domain and range, and state where it increases or decreases. || Domain $[-1,\infty)$, range $(-\infty,0]$; strictly decreasing on $[-1,\infty)$.
- **2.4** Sketch $y = 1 - x^{2/3}$, state its symmetry and turning point, and list all inputs where $y = 0$. || Even, peak $(0,1)$; increasing on $(-\infty,0]$, decreasing on $[0,\infty)$; $y=0$ at $x = \pm 1$.

---

# 1.2 Dot products, vector length, and linear classifiers

> **Discipline:** Linear Algebra · **Source:** GATE DA 2025 Q.22

## Exam Question & Solution

Consider designing a linear classifier $y = \operatorname{sign}(f(x; w, b))$, $f(x; w, b) = w^\top x + b$, on a dataset $D = \{(x_1,y_1), \ldots, (x_N,y_N)\}$ with $x_i \in \mathbb R^d$ and $y_i \in \{+1,-1\}$. Here $\operatorname{sign}(z) = +1$ if $z > 0$ and $-1$ if $z \le 0$. Whenever $\operatorname{sign}(f(x_n; w_{\mathrm{old}}, b_{\mathrm{old}})) \ne y_n$, parameters update as $w_{\mathrm{new}} = w_{\mathrm{old}} + y_n x_n$ and $b_{\mathrm{new}} = b_{\mathrm{old}} + y_n$. For the misclassified positive sample $(x_n, +1)$ with $f(x_n; w_{\mathrm{old}}, b_{\mathrm{old}}) < 0$, which statement holds?

- (A) $f(x_n; w_{\mathrm{new}}, b_{\mathrm{new}}) > f(x_n; w_{\mathrm{old}}, b_{\mathrm{old}})$
- (B) $f(x_n; w_{\mathrm{new}}, b_{\mathrm{new}}) < f(x_n; w_{\mathrm{old}}, b_{\mathrm{old}})$
- (C) $f(x_n; w_{\mathrm{new}}, b_{\mathrm{new}}) = f(x_n; w_{\mathrm{old}}, b_{\mathrm{old}})$
- (D) $y_n f(x_n; w_{\mathrm{old}}, b_{\mathrm{old}}) > 1$

**Worked solution.** Think of the score $f(x_n) = w^\top x_n + b$ as a thermometer reading: we want it above $0$ for $+1$ points and below $0$ for $-1$ points. Here a $+1$ point got a negative score (too cold!), so the perceptron update adds the input vector to $w$ and increases $b$ by one using $y_n = +1$:

$$w_{\mathrm{new}} = w_{\mathrm{old}} + x_n, \qquad b_{\mathrm{new}} = b_{\mathrm{old}} + 1.$$

Now plug $x_n$ into the new score and expand the dot product:

$$\begin{aligned}
f(x_n; w_{\mathrm{new}}, b_{\mathrm{new}}) &= (w_{\mathrm{old}} + x_n)^\top x_n + (b_{\mathrm{old}} + 1) \\
&= (w_{\mathrm{old}}^\top x_n + b_{\mathrm{old}}) + \|x_n\|^2 + 1.
\end{aligned}$$

Adding a squared length $\|x_n\|^2$ (which is never negative!) plus $1$ adds *at least* $+1$ to the old score—even in the edge case $x_n = 0$. So the updated score is strictly larger: **$f(x_n; w_{\mathrm{new}}, b_{\mathrm{new}}) > f(x_n; w_{\mathrm{old}}, b_{\mathrm{old}})$ (Option A)**. A larger score can still be negative. For instance, an old score of $-7$ and a gain of $3$ give $-4$.

![Two positive-sample updates of +3, one staying below zero and one crossing zero](review_sources/diagrams/sol_1_2_step.svg)

## Similar GATE-Style Question

In the same perceptron model ($y_i \in \{+1,-1\}$) with update $w_{\mathrm{new}} = w_{\mathrm{old}} + y_n x_n$, $b_{\mathrm{new}} = b_{\mathrm{old}} + y_n$, suppose a negative sample $(x_n, -1)$ is misclassified with $f(x_n; w_{\mathrm{old}}, b_{\mathrm{old}}) > 0$. What is the exact change $f(x_n; w_{\mathrm{new}}, b_{\mathrm{new}}) - f(x_n; w_{\mathrm{old}}, b_{\mathrm{old}})$?

- (A) $\|x_n\|^2 + 1$
- (B) $-\|x_n\|^2 - 1$
- (C) $-\|x_n\|^2 + 1$
- (D) $\|x_n\|^2 - 1$

**Answer check:** (B) $-\|x_n\|^2 - 1$ (plugging $y_n = -1$ gives $-x_n^\top x_n - 1$).

## Concept Review

In a linear binary classifier, an input $x \in \mathbb R^d$ is scored by $f(x) = w^\top x + b$. The **weight vector** $w$ assigns a signed weight to each feature coordinate and points perpendicular to the separating boundary toward the $+1$ region.

The **decision boundary** is the hyperplane $w^\top x + b = 0$, separating predictions $+1$ ($f(x)>0$) from $-1$ ($f(x)\le 0$). Shifting the bias $b$ slides the boundary parallel to itself without rotating $w$.

The dot product $w^\top x = \sum_{i=1}^d w_i x_i$ adds the products of corresponding coordinates. Taking a vector’s dot product with itself gives the square of its Euclidean length. Because the dot product is linear in either argument with the other fixed, any step $\Delta w = y_n x_n$ shifts the score at $x_n$ by $\Delta w^\top x_n + \Delta b = y_n(\|x_n\|^2 + 1)$, pushing the score toward the true sign $y_n$.

**Worked example 1.** Let $w = (2,-1)$ and $b = -3$. At $x=(2,0)$, $f(x) = 2(2)+(-1)(0)-3 = 1 > 0$, predicting $+1$. At $x=(1,1)$, $f(x) = 2(1)-1(1)-3 = -2 < 0$, predicting $-1$.

![Worked example 1 separating line 2x1-x2-3=0](review_sources/diagrams/ex_1_2_1.svg)

**Worked example 2.** With $w = (1,1)$ and $b = -4$, the decision boundary is $x_1 + x_2 = 4$, with normal $w=(1,1)$. Changing $b$ to $-2$ moves the boundary to $x_1 + x_2 = 2$ (closer to the origin, still perpendicular to $(1,1)$).

![Worked example 2 bias shifting parallel boundary](review_sources/diagrams/ex_1_2_2.svg)

**Worked example 3.** Suppose $w_{\mathrm{old}}=(0,0)$, $b_{\mathrm{old}}=-1$, and positive point $x_1=(2,1), y_1=+1$ arrives. Initial score is $-1$ (misclassified). Updating gives $w_{\mathrm{new}}=(2,1)$, $b_{\mathrm{new}}=0$, and new score $2(2)+1(1)+0 = 5$. The gain $5 - (-1) = 6$ equals $\|x_1\|^2 + 1 = (4+1)+1$.

![Worked example 3 perceptron update for positive sample](review_sources/diagrams/ex_1_2_3.svg)

**Worked example 4.** Suppose $w_{\mathrm{old}}=(1,2)$, $b_{\mathrm{old}}=1$, and negative point $x_2=(1,1), y_2=-1$ has score $1+2+1=4 > 0$ (misclassified). Updating gives $w_{\mathrm{new}}=(0,1)$, $b_{\mathrm{new}}=0$, reducing the score at $x_2$ to $1$, a drop of $\|x_2\|^2 + 1 = 3$.

![Worked example 4 perceptron update for negative sample](review_sources/diagrams/ex_1_2_4.svg)

## Practice Review

### Q1
**Prompt.** For $u=(-0.6,0.8)$, $v=(3,4)$, and $w=(8,6)$, compute $u\cdot v$, $u\cdot w$, $u\cdot(v+w)$, and $w\cdot v$.

**Solution.** To take a dot product, multiply matching slots (first times first, second times second) and add them up:

- $u\cdot v = (-0.6)(3) + (0.8)(4) = -1.8 + 3.2 = 1.4$.
- $u\cdot w = (-0.6)(8) + (0.8)(6) = -4.8 + 4.8 = 0$ (meaning $u$ and $w$ sit at $90^\circ$!).
- By distributivity, $u\cdot(v+w) = u\cdot v + u\cdot w = 1.4 + 0 = 1.4$ (matching $u\cdot(11,10) = -6.6 + 8.0 = 1.4$).
- Order doesn't matter (symmetry): $w\cdot v = 8(3) + 6(4) = 24 + 24 = 48$.

**Try independently:**
- **1.1** For $a=(1,-2,2)$ and $b=(3,4,-1)$, compute $a\cdot b$ and $a\cdot(a+b)$. || $a\cdot b = -7$; $a\cdot(a+b) = 9 - 7 = 2$.

### Q2
**Prompt.** For $u=(-0.6,0.8)$, $v=(3,4)$, and $w=(8,6)$, compute $\|u\|$, $\|v\|$, and $\|w\|$, and verify the Cauchy–Schwarz inequalities $|u\cdot v|\le\|u\|\|v\|$ and $|v\cdot w|\le\|v\|\|w\|$.

**Solution.** Think of $\|v\|$ as the straight arrow length via Pythagoras (square each coordinate, add, take the square root):

- $\|u\| = \sqrt{(-0.6)^2 + 0.8^2} = \sqrt{0.36 + 0.64} = \sqrt{1} = 1$ (a unit vector).
- $\|v\| = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5$.
- $\|w\| = \sqrt{8^2 + 6^2} = \sqrt{64 + 36} = \sqrt{100} = 10$.

Now test Cauchy–Schwarz, which says the dot product can never beat multiplying the two lengths: $|u\cdot v| = 1.4 \le 1\times 5 = 5$, and $|v\cdot w| = 48 \le 5\times 10 = 50$. Both hold!

**Try independently:**
- **2.1** Put $u=(0.6,0.8)$ and $v=(0.8,0.6)$ to check $|u\cdot v|\le \|u\|\|v\|$ and find $\cos\theta$. || $\cos\theta = u\cdot v = 0.96 \le 1$.

### Q3
**Prompt.** For any unit vectors $v$ and $w$, compute the dot products of (a) $v$ and $-v$, (b) $v+w$ and $v-w$, and (c) $v-2w$ and $v+2w$.

**Solution.** A unit vector has length $1$, meaning $v\cdot v = 1$ and $w\cdot w = 1$. Distribute just like regular algebra:

- *(a)* $v\cdot(-v) = -(v\cdot v) = -1$ (pointing completely opposite gives $-1$).
- *(b)* $(v+w)\cdot(v-w) = v\cdot v - v\cdot w + w\cdot v - w\cdot w$. Since $v\cdot w = w\cdot v$, the middle terms cancel out, leaving $1 - 1 = 0$! That means $v+w$ and $v-w$ are always perpendicular for unit vectors (diagonals of a rhombus!).
- *(c)* $(v-2w)\cdot(v+2w) = v\cdot v - 4(w\cdot w) = 1 - 4(1) = -3$.

**Try independently:**
- **3.1** For unit vectors $u$ and $v$, compute $(3u - v)\cdot(3u + v)$. || $9 - 1 = 8$.

### Q4
**Prompt.** Justify whether each statement holds: (a) If $u$ is perpendicular to both $v$ and $w$, then $u$ is perpendicular to $v+2w$. (b) If $u$ and $v$ are perpendicular unit vectors, then $\|u-v\|=\sqrt{2}$.

**Solution.** "Perpendicular" simply means dot product equals $0$:

- *(a) True.* Knowing $u\cdot v = 0$ and $u\cdot w = 0$, distribute: $u\cdot(v+2w) = u\cdot v + 2(u\cdot w) = 0 + 2(0) = 0$.
- *(b) True.* Use the squared-length expansion with $u\cdot v = 0$ and $\|u\|^2 = \|v\|^2 = 1$: $\|u-v\|^2 = (u-v)\cdot(u-v) = \|u\|^2 - 2(u\cdot v) + \|v\|^2 = 1 - 0 + 1 = 2$. Taking the positive square root gives $\|u-v\| = \sqrt{2}$ (the diagonal of a $1\times 1$ square!).

**Try independently:**
- **4.1** If $u$ and $v$ are perpendicular with $\|u\|=3$ and $\|v\|=4$, find $\|u+v\|$ and $\|u-v\|$. || Both equal $5$.

### Q5
**Prompt.** Interpret $v\cdot w < 0$ geometrically in terms of the angle $\theta$ between $v$ and $w$, and for a fixed nonzero $v \in \mathbb R^3$ describe the set of all $w$ satisfying $v\cdot w < 0$.

**Solution.** Remember $v\cdot w = \|v\|\|w\|\cos\theta$. Since lengths $\|v\|, \|w\|$ are positive, $v\cdot w < 0$ happens only when $\cos\theta < 0$, which means the angle $\theta$ is *wider than a right corner* ($90^\circ < \theta \le 180^\circ$). In 3D space, the flat plane $v\cdot w = 0$ slices through the origin at $90^\circ$ to $v$, and all vectors $w$ with $v\cdot w < 0$ fill the entire open half-space on the back side pointing away from $v$.

**Try independently:**
- **5.1** Describe all $w=(x,y,z)\in\mathbb R^3$ satisfying $v\cdot w < 0$ for $v=(0,1,-1)$. || The open half-space $y - z < 0$ (i.e. $y < z$).

### Q6
**Prompt.** Using symmetry and distributivity of the dot product, prove $\|v+w\|^2 = v\cdot v + 2v\cdot w + w\cdot w$.

**Solution.** Write $\|v+w\|^2$ as $(v+w)\cdot(v+w)$ and open the brackets piece by piece (distributivity):

$$(v+w)\cdot(v+w) = v\cdot v + v\cdot w + w\cdot v + w\cdot w.$$

Because dot products don't care about order ($w\cdot v = v\cdot w$), the two middle terms merge into $2(v\cdot w)$, giving $v\cdot v + 2v\cdot w + w\cdot w$.

**Try independently:**
- **6.1** Expand $\|2u - 3v\|^2$ in terms of $\|u\|^2$, $u\cdot v$, and $\|v\|^2$. || $4\|u\|^2 - 12 u\cdot v + 9\|v\|^2$.

### Q7
**Prompt.** Expand $(v_1^2+v_2^2)(w_1^2+w_2^2) - (v_1 w_1 + v_2 w_2)^2$, show it equals $(v_1 w_2 - v_2 w_1)^2$, and deduce the 2D Cauchy–Schwarz inequality.

**Solution.** Multiply out both pieces carefully and watch the matching squares cancel!

1. First product: $(v_1^2+v_2^2)(w_1^2+w_2^2) = v_1^2 w_1^2 + v_1^2 w_2^2 + v_2^2 w_1^2 + v_2^2 w_2^2$.
2. Second squared dot product: $(v_1 w_1 + v_2 w_2)^2 = v_1^2 w_1^2 + 2v_1 w_1 v_2 w_2 + v_2^2 w_2^2$.
3. Subtract the second from the first: $v_1^2 w_1^2$ and $v_2^2 w_2^2$ vanish completely, leaving:

$$v_1^2 w_2^2 - 2(v_1 w_2)(v_2 w_1) + v_2^2 w_1^2 = (v_1 w_2 - v_2 w_1)^2.$$

Because any real number squared is $\ge 0$, we immediately have $\|v\|^2\|w\|^2 - (v\cdot w)^2 \ge 0$, or $(v\cdot w)^2 \le \|v\|^2\|w\|^2$. Taking nonnegative square roots gives $|v\cdot w| \le \|v\|\|w\|$!

**Try independently:**
- **7.1** Compute $(v_1 w_2 - v_2 w_1)^2$ for $v=(2,5)$ and $w=(4,1)$, and verify $\|v\|^2\|w\|^2 - (v\cdot w)^2$ equals it. || $(2-20)^2 = 324$; $29\cdot 17 - 13^2 = 493 - 169 = 324$.
- **7.2** Let $v=(\sqrt{2},\sqrt{8})$ and $w=(\sqrt{8},\sqrt{2})$. Use Cauchy–Schwarz to show $\sqrt{xy} \le \frac{x+y}{2}$ for $x=2,y=8$ and find $\cos\theta$. || $v\cdot w = 8 \le \sqrt{10}\sqrt{10}=10$, so $\cos\theta = 0.8$; generalizes to $2\sqrt{xy} \le x+y$.
- **7.3** When does equality $|v\cdot w| = \|v\|\|w\|$ hold for nonzero $v,w \in \mathbb R^2$? Explain using $(v_1 w_2 - v_2 w_1)^2 = 0$. || Exactly when $v_1 w_2 = v_2 w_1$, meaning $v$ and $w$ are parallel or antiparallel.
- **7.4** Use Cauchy–Schwarz on $v=(3,4)$ and $w=(a,b)$ with $a^2+b^2=1$ to find the maximum value of $3a + 4b$. || $\sqrt{3^2+4^2}\sqrt{a^2+b^2} = 5$.

### Q8
**Prompt.** If $\|v\|=5$ and $\|w\|=3$, find the smallest and largest possible values of $v\cdot w$.

**Solution.** Using $v\cdot w = \|v\|\|w\|\cos\theta = 5\times 3\cos\theta = 15\cos\theta$, remember $\cos\theta$ can only swing between $-1$ and $+1$. When both arrows point the exact same way ($\theta=0^\circ, \cos\theta=1$), $v\cdot w$ hits its maximum $+15$. When they point completely opposite ($\theta=180^\circ, \cos\theta=-1$), it hits its minimum $-15$.

**Try independently:**
- **8.1** If $\|v\|=5$ and $\|w\|=3$, find the smallest and largest possible values of $\|v - w\|$. || Smallest $5-3=2$, largest $5+3=8$.

---

# 1.3 Sample mean, likelihood, and sequential estimation

> **Discipline:** Database Management & Warehousing · **Source:** GATE DA 2024 Q.34

## Exam Question & Solution

The sample average of $50$ data points is $40$. The updated sample average after including a new data point taking the value of $142$ is ______.

**Worked solution.** Think of $50$ kids sharing snacks equally so each has $40$ snacks—that means the pile holds $50 \times 40 = 2000$ snacks in total. Now a 51st kid arrives carrying $142$ snacks! Put all snacks in one big pile: $2000 + 142 = 2142$ snacks shared among $51$ kids, giving $2142 / 51 =$ **42** each.

![Merging 50 kids averaging 40 with one newcomer carrying 142 yields mean 42](review_sources/diagrams/sol_1_3_snacks.svg)

*Shortcut (online update):* The new point brings $142 - 40 = 102$ extra units above the old mean, split evenly across all $51$ points: $40 + 102/51 = 42$.

## Similar GATE-Style Question

The sample mean of $39$ readings is $64$. After appending one additional reading of $104$, what is the new sample mean?

**Answer check:** $65$ (sum $2496 + 104 = 2600$ over $40$, or $64 + (104-64)/40 = 65$).

## Concept Review

Why does $\mu_{\mathrm{ML}}^{(N)}$ carry an $\mathrm{ML}$ subscript? Let us build likelihood from scratch.

Suppose a probability model depends on an unknown parameter $\theta$ (such as coin bias $p$, or Gaussian mean $\mu$). When we hold $\theta$ fixed and ask how probable different datasets are, we read $p(\mathcal D \mid \theta)$ as a probability distribution over data. Once the data $\mathcal D = \{x_1,\ldots,x_N\}$ are observed and fixed, viewing $L(\theta) = p(\mathcal D \mid \theta)$ as a function of $\theta$ defines the **likelihood function**—it scores how well each candidate parameter $\theta$ explains the data we actually saw.

*Gaussian likelihood & why maximizing it gives the sample mean:* Under an i.i.d. (independent and identically distributed) Gaussian model $\mathcal N(x \mid \mu, \sigma^2)$ with known variance $\sigma^2$, the joint density of $x_1,\ldots,x_N$ is the product $\prod_{n=1}^N \frac{1}{\sqrt{2\pi\sigma^2}}\exp\!\left(-\frac{(x_n-\mu)^2}{2\sigma^2}\right)$. Taking the natural logarithm turns products into sums:

$$\begin{aligned}
\ln p(x_1,\ldots,x_N \mid \mu, \sigma^2) &= -\frac{1}{2\sigma^2}\sum_{n=1}^N (x_n - \mu)^2 \\
&\quad - \frac{N}{2}\ln\sigma^2 - \frac{N}{2}\ln(2\pi).
\end{aligned}$$

To maximize this log-likelihood with respect to $\mu$, only the first term depends on $\mu$, so maximizing likelihood is identical to minimizing the sum of squared errors $\sum_{n=1}^N (x_n-\mu)^2$. Setting the derivative $\sum_{n=1}^N (x_n-\mu)=0$ yields $\mu_{\mathrm{ML}} = \frac{1}{N}\sum_{n=1}^N x_n$, the arithmetic sample mean! That is why the sample mean carries the subscript $\mathrm{ML}$ (maximum likelihood).

*Deriving the online (sequential) update:* Separating the $N$-th observation from the first $N-1$ observations whose mean is $\mu_{\mathrm{ML}}^{(N-1)}$:

$$\begin{aligned}
\mu_{\mathrm{ML}}^{(N)} &= \frac{1}{N}\left(x_N + \sum_{n=1}^{N-1} x_n\right) = \frac{x_N + (N-1)\mu_{\mathrm{ML}}^{(N-1)}}{N} \\
&= \mu_{\mathrm{ML}}^{(N-1)} + \frac{1}{N}\left(x_N - \mu_{\mathrm{ML}}^{(N-1)}\right).
\end{aligned}$$

In a streaming ML loop, you never need to store past data points—only the count $N$ and current estimate $\mu_{\mathrm{ML}}^{(N-1)}$, nudged toward the new observation by $1/N$ of the prediction error $(x_N - \mu_{\mathrm{ML}}^{(N-1)})$.

**Worked example 1.** Observe coin tosses `H, H, T` independently with head probability $p$. The likelihood is $L(p) = p^2(1-p)$. At $p=0.5$, $L(0.5) = 0.125$; at $p=2/3$, $L(2/3) = (4/9)(1/3) = 4/27 \approx 0.148$ (the MLE).

![Coin likelihood curve peaking at MLE p=2/3](review_sources/diagrams/ex_1_3_1.jpg)

**Worked example 2.** With observations $x_1=2$ and $x_2=8$ from $\mathcal N(\mu, 1)$, compare candidate means $\mu=4$ and $\mu=5$: squared errors are $(2-4)^2+(8-4)^2 = 20$ vs $(2-5)^2+(8-5)^2 = 18$. Smaller squared error gives larger Gaussian likelihood, maximized at $\mu_{\mathrm{ML}} = (2+8)/2 = 5$.

![Gaussian curves centered at 4 vs MLE 5 over data 2 and 8](review_sources/diagrams/ex_1_3_2.jpg)

**Worked example 3.** A sensor stream begins with $\mu^{(1)} = 10$. When $x_2 = 16$ arrives, $\mu^{(2)} = 10 + \frac{16-10}{2} = 13$. When $x_3 = 10$ arrives, $\mu^{(3)} = 13 + \frac{10-13}{3} = 12$.

![Streaming sequential mean update staircase from 10 to 13 to 12](review_sources/diagrams/ex_1_3_3.jpg)

**Worked example 4.** Grouping data by counts uses the same total-over-count idea: if two groups of sizes $n_1, n_2$ have means $\bar x_1, \bar x_2$, their combined mean is $\frac{n_1 \bar x_1 + n_2 \bar x_2}{n_1 + n_2}$, a weighted average by group size. For two groups of 10 and 30 with means 4 and 8, the pooled total is $10(4)+30(8)=280$; the combined mean is $280/40=7$.

![Combined group mean balance seesaw weighted by n1 and n2](review_sources/diagrams/ex_1_3_4.jpg)

## Practice Review

### Q1
**Prompt.** Find the sample mean of the 27 ages: 13, 15, 16, 16, 19, 20, 20, 21, 22, 22, 25, 25, 25, 25, 30, 33, 33, 35, 35, 35, 35, 36, 40, 45, 46, 52, 70.

**Solution.** Count how many times each age repeats so we don't miss one: $13 + 15 + 2(16) + 19 + 2(20) + 21 + 2(22) + 4(25) + 30 + 2(33) + 4(35) + 36 + 40 + 45 + 46 + 52 + 70 = 809$. Dividing the total $809$ by $27$ people gives $809/27 \approx 29.96$.

**Try independently:**
- **1.1** Find the sample mean of the data: $14, 14, 18, 20, 24$. || $90/5 = 18$.

### Q2
**Prompt.** The first $99$ observations in a dataset average $120$, and the last $99$ observations average $100$. Find the mean of all $198$ observations.

**Solution.** Because both halves have the exact same size ($99$ observations each), neither half pulls harder than the other! Sum $= 99(120) + 99(100) = 99\times 220$. Dividing by $198 = 2\times 99$ cancels $99$, giving $220/2 = 110$, right in the middle.

**Try independently:**
- **2.1** Thirty observations average $18$ and twenty observations average $23$. Find the combined mean of all $50$ observations. || $(540+460)/50 = 20$.

### Q3
**Prompt.** Given the average pay for workers in each of the 50 U.S. states, explain how to compute the national mean pay and what additional data are needed.

**Solution.** You *cannot* simply add up the 50 state averages and divide by 50—a huge state like California has millions more workers than a tiny state like Wyoming, so it carries far more weight! To get the true national mean:

1. Ask for one extra piece of data per state: its number of workers $n_s$ (or each state's share $n_s / N$ of the national workforce).
2. Multiply each state's average pay $\bar x_s$ by its worker count $n_s$ to recover that state's total payroll $n_s \bar x_s$.
3. Add all 50 payrolls together and divide by the total number of workers $\sum_{s=1}^{50} n_s$: $\bar x_{\text{nat}} = \frac{\sum_{s=1}^{50} n_s \bar x_s}{\sum_{s=1}^{50} n_s}$.

**Try independently:**
- **3.1** Two departments have average salaries ₹40k (for 30 staff) and ₹70k (for 20 staff). Find the company mean salary. || $(1200+1400)/50 =$ ₹52k.
- **3.2** A group of $10$ readings averages $14$, and a second group of $n$ readings averages $20$. Their combined mean is $18$. Find $n$. || $140+20n = 18(10+n) \implies n = 20$.
- **3.3** City A averages $30$ and City B averages $50$. Under what condition on their populations is their combined mean equal to $40$? || Equal populations ($n_A = n_B$).
- **3.4** Across a country the overall mean score is $62$. One region containing $1/5$ of all students averages $70$. Find the mean score of the remaining $4/5$. || $0.2(70) + 0.8\bar x_{\text{rest}} = 62 \implies \bar x_{\text{rest}} = 60$.

### Q4
**Prompt.** Update the sample mean sequentially for the stream $3, 4, 7, 2, 9, 6$, verify against the direct mean, and derive $\mu^{(N)} = \mu^{(N-1)} + \frac{1}{N}(x_N - \mu^{(N-1)})$.

**Solution.** Track the running mean after each number arrives using $\text{new} = \text{old} + \frac{x_N - \text{old}}{N}$:

- $N=1\ (x_1=3)$: $m_1 = 3$.
- $N=2\ (x_2=4)$: $m_2 = 3 + \frac{4-3}{2} = 3.5$.
- $N=3\ (x_3=7)$: $m_3 = 3.5 + \frac{7-3.5}{3} = \frac{14}{3} \approx 4.67$.
- $N=4\ (x_4=2)$: $m_4 = \frac{14}{3} + \frac{2 - 14/3}{4} = \frac{14}{3} - \frac{2}{3} = 4$.
- $N=5\ (x_5=9)$: $m_5 = 4 + \frac{9-4}{5} = 5$.
- $N=6\ (x_6=6)$: $m_6 = 5 + \frac{6-5}{6} = \frac{31}{6}$.

Direct check: $(3+4+7+2+9+6)/6 = 31/6$. *Why the formula works:* The old total is $(N-1)m_{N-1}$. Adding $x_N$ and dividing by $N$ gives $\frac{Nm_{N-1} - m_{N-1} + x_N}{N} = m_{N-1} + \frac{x_N - m_{N-1}}{N}$.

**Try independently:**
- **4.1** Track the running mean sequentially across the stream $5, 11, 8, 12$. || $5,\ 8,\ 8,\ 9$.

### Q5
**Prompt.** Suppose $n$ observations already have sample mean $m$. Under what condition on a new observation $x$ does appending $x$ strictly increase the sample mean?

**Solution.** Think of the current mean $m$ as the group's bar height. Using the update rule, appending $x$ changes the mean by $\frac{x - m}{n+1}$. Since $n+1 > 0$, this shift is positive ($> 0$) if and only if $x - m > 0$, i.e., $x > m$ (the newcomer is strictly larger than the existing average!).

**Try independently:**
- **5.1** Eight numbers have mean $15$. What single number must be added so the new mean becomes $17$? || $15 + (x-15)/9 = 17 \implies x = 33$.

### Q6
**Prompt.** Apply the one-point update idea to the average squared deviation $q_N = \frac{1}{N}\sum_{i=1}^N (x_i - \mu)^2$ about a known fixed mean $\mu$, expressing $q_N$ in terms of $q_{N-1}$, $x_N$, and $\mu$.

**Solution.** Because $\mu$ is fixed, each number $x_i$ simply produces one squared-error number $d_i = (x_i - \mu)^2$. Then $q_N$ is just the ordinary average of $d_1, \ldots, d_N$! Applying the exact same sequential rule gives:

$$q_N = q_{N-1} + \frac{(x_N - \mu)^2 - q_{N-1}}{N}.$$

**Try independently:**
- **6.1** About $\mu = 10$, four points have average squared deviation $q_4 = 7$. A fifth point $x_5 = 15$ arrives. Find $q_5$. || $7 + (25 - 7)/5 = 10.6$.

---

# 1.4 Bayes' theorem, sum rule, and product rule

> **Discipline:** Machine Learning · **Source:** GATE DA 2024 Q.58

## Exam Question & Solution

Consider two events $T$ and $S$, where $\bar T$ denotes the complement of $T$. Given $P(\bar T) = 0.6$, $P(S \mid T) = 0.3$, and $P(S \mid \bar T) = 0.6$, find $P(T \mid S)$ (rounded off to two decimal places).

**Worked solution.** Picture a town where every person is either in group $T$ or outside it ($\bar T$). Since $P(\bar T) = 0.6$, the remaining $1 - 0.6 = 0.4$ belong to $T$. Now imagine we see event $S$ happen—there are only two paths that can produce $S$:

1. *Path 1 (from $T$):* Choose $T$ ($0.4$) and then trigger $S$ ($0.3$) $\implies P(S \cap T) = 0.4 \times 0.3 = 0.12$ (by the product rule).
2. *Path 2 (from $\bar T$):* Choose $\bar T$ ($0.6$) and then trigger $S$ ($0.6$) $\implies P(S \cap \bar T) = 0.6 \times 0.6 = 0.36$.

![Two paths into observed event S yielding posterior 0.25](review_sources/diagrams/sol_1_4_town.svg)

By the sum rule, the total chance of seeing $S$ is $P(S) = 0.12 + 0.36 = 0.48$. Knowing $S$ happened shrinks our universe to just that $0.48$ slice—and Path 1's share of it is Bayes' posterior:

$$P(T \mid S) = \frac{P(S \cap T)}{P(S)} = \frac{0.12}{0.48} = \frac{1}{4} = \mathbf{0.25}.$$

## Similar GATE-Style Question

For events $A$ and $B$ with complement $\bar A$, suppose $P(A) = 0.2$, $P(B \mid A) = 0.8$, and $P(B \mid \bar A) = 0.3$. Find $P(A \mid B)$ (rounded off to two decimal places).

**Answer check:** $0.40$ (since $0.16 / (0.16 + 0.24) = 0.16/0.40 = 0.40$).

## Concept Review

In probability and Bayesian inference, every calculation relies on four connected concepts.

For two events or random variables $X$ and $Y$, the **joint probability** $P(X=x, Y=y)$ (or $P(A \cap B)$) is the probability that *both* hold simultaneously. Using the *product rule*, factor a joint probability into one base chance times a conditional chance:

$$P(A \cap B) = P(A \mid B)P(B) = P(B \mid A)P(A).$$

A **marginal probability** $P(X=x)$ concerns one variable alone, ignoring (summing out) the other. When $B_1,\ldots,B_k$ partition the sample space into mutually exclusive exhaustive cases, the *sum rule* (law of total probability) adds the joint probabilities across all cases:

$$P(A) = \sum_{i=1}^k P(A \cap B_i) = \sum_{i=1}^k P(A \mid B_i)P(B_i).$$

In Bayes' theorem, $P(B_j)$ is the *prior* belief in hypothesis $B_j$ before seeing evidence $A$, and $P(A \mid B_j)$ is the *likelihood* of observing evidence $A$ if $B_j$ is true. Dividing their joint probability by the marginal evidence probability $P(A)$ normalizes these weights into the **posterior** probability $P(B_j \mid A)$:

$$P(B_j \mid A) = \frac{P(A \mid B_j)P(B_j)}{\sum_{i=1}^k P(A \mid B_i)P(B_i)}.$$

**Worked example 1 (Joint & marginal from counts).** Out of $100$ students, $30$ study ML and $12$ of those also study AI, while $28$ non-ML students study AI. The joint probability of studying both is $P(\text{ML} \cap \text{AI}) = (30/100)(12/30) = 0.12$. Summing over ML and non-ML gives the marginal probability $P(\text{AI}) = 0.12 + 0.28 = 0.40$.

![2x2 grid showing joint ML & AI count 12 and marginal AI total 0.40](review_sources/diagrams/ex_1_4_1.jpg)

**Worked example 2 (Partition sum rule).** Two suppliers A (70% of parts) and B (30%) have defect rates 2% and 5%. Total marginal defect probability is $P(D) = 0.70(0.02) + 0.30(0.05) = 0.014 + 0.015 = 0.029$.

![Two-supplier probability tree summing defects to 0.029](review_sources/diagrams/ex_1_4_2.jpg)

**Worked example 3 (Prior $\to$ posterior).** Given a defective part in Example 2, the posterior probability it came from supplier B is $P(B \mid D) = \frac{0.015}{0.029} = \frac{15}{29} \approx 0.517$—higher than B's prior $0.30$ because B's likelihood ($0.05$) exceeds A's ($0.02$).

![Prior bars shifting to posterior bars after observing a defect](review_sources/diagrams/ex_1_4_3.jpg)

**Worked example 4 (Two-headed coin).** A "two-headed coin" is a trick coin with Heads on *both* sides, so $P(H \mid \text{2H}) = 1$ and $P(T \mid \text{2H}) = 0$. Pick equally between a fair coin ($P(H)=\tfrac12$) and a two-headed coin ($P(H)=1$). Seeing one Head gives joint weights $\tfrac12\cdot\tfrac12=\tfrac14$ (fair) and $\tfrac12\cdot 1=\tfrac12$ (2H), normalizing to posterior $P(\text{2H} \mid H) = \frac{1/2}{3/4} = \tfrac23$.

![Fair vs two-headed trick coin posterior calculation giving 2/3](review_sources/diagrams/ex_1_4_4.jpg)

## Practice Review

### Q1
**Prompt.** A box contains three coins: a two-headed coin (both faces are Heads), a two-tailed coin (both faces are Tails), and a fair coin (one Head, one Tail). Pick one coin at random and flip it; it shows Heads. (a) What is the probability the coin is two-headed? (b) If the same coin is flipped again, what is the probability the second flip is Heads? (c) If the second flip is also Heads, what is the probability the coin is two-headed?

**Solution.** First picture the three coins in the box (each chosen with prior $\frac13$):

- *Two-headed coin ($C_{2H}$):* A trick coin with Heads on *both* faces—every flip is guaranteed Heads ($P(H\mid C_{2H}) = 1$).
- *Two-tailed coin ($C_{2T}$):* Tails on both faces—can *never* land Heads ($P(H\mid C_{2T}) = 0$).
- *Fair coin ($C_F$):* Normal coin—half Heads, half Tails ($P(H\mid C_F) = \frac12$).

Now walk through the flips:

- *(a)* We saw $H_1$. That immediately knocks out $C_{2T}$ ($0$ chance)! The surviving joint weights are $\frac13 \times 1 = \frac13$ for $C_{2H}$ and $\frac13 \times \frac12 = \frac16$ for $C_F$. Total $P(H_1) = \frac13 + \frac16 = \frac12$. Notice $C_{2H}$ is twice as likely as $C_F$, so $P(C_{2H} \mid H_1) = \frac{1/3}{1/2} = \frac23$ (and $P(C_F \mid H_1) = \frac13$).
- *(b)* For the next flip of that *same* coin, use our updated posterior weights ($\frac23$ on $C_{2H}$, $\frac13$ on $C_F$): $P(H_2 \mid H_1) = \frac23(1) + \frac13(\frac12) = \frac56$.
- *(c)* Seeing *two* Heads in a row ($H_1 H_2$) makes the fair coin even less likely: $P(H_1 H_2 \mid C_{2H}) = 1^2 = 1$, while $P(H_1 H_2 \mid C_F) = (\frac12)^2 = \frac14$. Joint weights are $\frac13(1) = \frac13$ vs. $\frac13(\frac14) = \frac{1}{12}$. Dividing gives $P(C_{2H} \mid H_1 H_2) = \frac{1/3}{1/3 + 1/12} = \frac{4}{5}$.

**Try independently:**
- **1.1** From a box with one two-headed, one two-tailed and one fair coin, draw a coin uniformly and flip it *three* times, getting Heads all three times ($HHH$). Find $P(C_{2H} \mid HHH)$. || $\frac{1}{1 + 1/8} = \frac{8}{9}$.
- **1.2** A box holds one two-headed, one two-tailed and one fair coin. Draw one uniformly and flip it. The first flip lands *Tails*. What is the probability that a second flip of the same coin also lands Tails? || Posterior after $T_1$ is $\frac23$ ($C_{2T}$), $\frac13$ ($C_F$), giving $\frac23(1)+\frac13(\frac12) = \frac56$.
- **1.3** A bag holds one two-headed coin and three fair coins. One coin is drawn at random and flipped once, showing Heads. Find $P(C_{2H} \mid H)$. || $\frac{1/4}{1/4 + (3/4)(1/2)} = \frac{2}{5}$.
- **1.4** Choose equally between a two-headed coin and a fair coin. Flip twice and observe $HT$. What is the posterior probability the coin is two-headed? || $0$ (a two-headed coin has $P(T)=0$, so it must be the fair coin).

### Q2
**Prompt.** A factory runs three equally productive shifts whose defect rates are $1\%$, $2\%$, and $5\%$. What percentage of total output is defective, and if a randomly chosen item is defective, what is the probability it came from the third shift?

**Solution.** Since all three shifts make the same number of items, each shift has prior $\frac13$. Out of $300$ items ($100$ per shift), Shift 1 makes $1$ bad item, Shift 2 makes $2$, and Shift 3 makes $5$—that is $8$ defective items out of $300$, so the overall defect rate is $\frac{8}{300} = \frac{8}{3}\% \approx 2.67\%$. Given an item is defective, it is one of those $8$ bad items, and $5$ of them came from Shift 3, giving posterior $\frac{5}{8} = 0.625$.

**Try independently:**
- **2.1** High-, medium-, and low-risk insurance clients form shares $0.10, 0.20, 0.70$ with claim probabilities $0.02, 0.01, 0.0025$. What proportion of filed claims come from high-risk clients? || $\frac{0.002}{0.002+0.002+0.00175} = \frac{8}{23} \approx 0.348$.

### Q3
**Prompt.** Integrated-circuit chips are faulty with probability $0.005$. A test flags a faulty chip with probability $0.95$ and declares a sound chip sound with probability $0.97$. Given a chip is flagged as faulty, find the probability it is actually sound.

**Solution.** Imagine $100{,}000$ chips coming off the line so every number is whole:

- *Actually faulty ($0.5\%$):* $500$ chips. The test catches $95\%$ of them $\implies 475$ true alarms.
- *Actually sound ($99.5\%$):* $99{,}500$ chips. Because $97\%$ are cleared as sound, the remaining $3\%$ ($0.03$) are wrongly flagged $\implies 99{,}500 \times 0.03 = 2985$ false alarms!

Now look at all flagged chips together: $475 + 2985 = 3460$ alarms. Even though the test looks accurate, most alarms come from the much larger pool of healthy chips:

$$\begin{aligned}
P(\text{Sound} \mid \text{Flagged}) &= \frac{2985}{3460} \\
&= \frac{0.995 \times 0.03}{0.995 \times 0.03 + 0.005 \times 0.95} \\
&\approx 0.8627.
\end{aligned}$$

**Try independently:**
- **3.1** Urn A has 3 red, 2 white balls; Urn B has 2 red, 5 white balls. Toss a fair coin: Heads draws from A, Tails from B. Given a red ball is drawn, find the probability the coin landed Heads. || $\frac{(1/2)(3/5)}{(1/2)(3/5)+(1/2)(2/7)} = \frac{21}{31}$.
- **3.2** A condition has prevalence $0.10$. A test has sensitivity $0.90$ and false-positive rate $0.10$. Find $P(\text{Condition} \mid \text{Positive})$. || $\frac{0.09}{0.09 + 0.09} = 0.50$.
- **3.3** Among $500$ tested servers, $20$ actually fail; an alert triggers on $18$ failing servers and $24$ healthy servers. What fraction of alerts are false alarms? || $24/(18+24) = 4/7$.
- **3.4** A screening test has $80\%$ sensitivity and $90\%$ specificity on a population with $20\%$ prevalence. Find $P(\text{Disease} \mid \text{Positive})$. || $\frac{0.2(0.8)}{0.2(0.8)+0.8(0.1)} = \frac{0.16}{0.24} = \frac23$.

### Q4
**Prompt.** Suppose $P(A\mid E)\ge P(B\mid E)$ and $P(A\mid E^c)\ge P(B\mid E^c)$. Prove that $P(A)\ge P(B)$.

**Solution.** Think of $E$ and $E^c$ as two classrooms (say morning and afternoon) that together contain *every* student. Inside the morning class $E$, event $A$ beats event $B$: $P(A\mid E)\ge P(B\mid E)$. Inside the afternoon class $E^c$, $A$ *also* beats $B$: $P(A\mid E^c)\ge P(B\mid E^c)$. Now weight each class by its nonnegative size ($P(E)\ge 0$ and $P(E^c)\ge 0$):

$$\begin{aligned}
P(A\mid E)P(E) &\ge P(B\mid E)P(E), \\
P(A\mid E^c)P(E^c) &\ge P(B\mid E^c)P(E^c).
\end{aligned}$$

Adding both inequalities combines the two classrooms (the law of total probability $P(\cdot) = P(\cdot\mid E)P(E) + P(\cdot\mid E^c)P(E^c)$), so $A$ beats $B$ overall too: $P(A) \ge P(B)$!

**Try independently:**
- **4.1** A population is split into $E$ ($P(E)=0.3$) and $E^c$ ($0.7$). If $P(A\mid E)=0.8$ and $P(A\mid E^c)=0.4$, compute $P(A)$. || $0.3(0.8)+0.7(0.4) = 0.52$.
- **4.2** Across two equal-sized groups ($P(E)=0.5$), $P(A\mid E)=0.7, P(A\mid E^c)=0.3$ and $P(B\mid E)=0.5, P(B\mid E^c)=0.1$. Find $P(A) - P(B)$. || $0.5 - 0.3 = 0.2$.
- **4.3** If $P(A\mid E) - P(B\mid E) = 0.15$ and $P(A\mid E^c) - P(B\mid E^c) = 0.15$, what is $P(A) - P(B)$ for any $P(E)\in[0,1]$? || Always $0.15$.
- **4.4** Suppose $P(A\mid E) - P(B\mid E) = 0.3$ while $P(A\mid E^c) - P(B\mid E^c) = -0.1$. For what values of $p = P(E)$ is $P(A) > P(B)$? || $0.3p - 0.1(1-p) > 0 \implies p > 1/4$.

### Q5
**Prompt.** Three coloured boxes—red ($r$), blue ($b$), green ($g$)—are chosen with probabilities $0.2, 0.2, 0.6$. Box $r$ holds $3$ apples, $4$ oranges, $3$ limes; box $b$ holds $1$ apple, $1$ orange, $0$ limes; box $g$ holds $3$ apples, $3$ oranges, $4$ limes. One fruit is drawn uniformly from the chosen box. Find $P(\text{Apple})$ and $P(g \mid \text{Orange})$.

**Solution.** First count total fruits inside each box: Red has $3+4+3=10$, Blue has $1+1+0=2$, Green has $3+3+4=10$.

*Step 1 — Probability of an Apple (sum rule):* Multiply each box's chance by its apple fraction:

$$\begin{aligned}
P(A) &= 0.2\left(\frac{3}{10}\right) + 0.2\left(\frac{1}{2}\right) + 0.6\left(\frac{3}{10}\right) \\
&= 0.06 + 0.10 + 0.18 = 0.34.
\end{aligned}$$

*Step 2 — Given an Orange, probability of Green box (Bayes):* Do the same for Oranges across the three boxes:

$$\begin{aligned}
P(O) &= 0.2\left(\frac{4}{10}\right) + 0.2\left(\frac{1}{2}\right) + 0.6\left(\frac{3}{10}\right) \\
&= 0.08 + 0.10 + 0.18 = 0.36.
\end{aligned}$$

Green's contribution to that total $0.36$ is $0.18$—exactly half! Thus $P(g \mid O) = \frac{0.18}{0.36} = \frac12$.

**Try independently:**
- **5.1** Two boxes are chosen equally likely ($0.5$ each). Box 1 has 1 red and 3 blue tokens; Box 2 has 3 red and 1 blue tokens. Given a red token is drawn, find $P(\text{Box 2} \mid \text{Red})$. || $\frac{3/4}{1/4 + 3/4} = \frac{3}{4}$.
