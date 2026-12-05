# Day 1 · Calculus · GATE DA 2025 Q.7

## Previous-year question

Weight of a person can be expressed as a function of their age. The function usually varies from person to person. Suppose this function is identical for two brothers, and it monotonically increases till the age of 50 years and then it monotonically decreases. Let $a_1$ and $a_2$ (in years) denote the ages of the brothers and $a_1 < a_2$.

Which one of the following statements is correct about their age on the day when they attain the same weight?

- (A) $a_1 < a_2 < 50$
- (B) $a_1 < 50 < a_2$
- (C) $50 < a_1 < a_2$
- (D) Either $a_1 = 50$ or $a_2 = 50$

## Reading

### Functions, domains, and intervals

The set $D$ of all possible input values is called the **domain** of the function. The set of all values of $f(x)$ as $x$ varies throughout $D$ is called the **range**. The notation $f(x)$ names the one output assigned to input $x$. For a weight function, the input is age and the output is weight.

An **interval** contains every real number between any two of its points. The interval $[a,b]$ includes its endpoints, whereas $(a,b)$ excludes them. For example, $(-\infty,0)$ consists of all numbers smaller than zero. The symbol $\infty$ indicates an unbounded direction.

### Reading a function graph

For a function $f$ with domain $D$, the graph is $\{(x,f(x))\mid x\in D\}$. To read $f(x)$, locate the input $x$ on the horizontal axis and read the corresponding vertical coordinate. Two points with the same output lie on the same horizontal line.

**Example.** On $[-2,2]$, the graph of $f(x)=x^2$ passes through $(-2,4)$, $(-1,1)$, $(0,0)$, $(1,1)$ and $(2,4)$. The horizontal line $y=1$ meets the curve at $x=-1$ and $x=1$. Those inputs sit on opposite sides of the turning point at $0$.

![Parabola y equals x squared on the interval from −2 to 2](assets/thomas-fig-1-5.png)

### Strict increase and decrease

For **every** pair $x_1<x_2$ in an interval $I$:

- $f$ is strictly increasing on $I$ if $f(x_1)<f(x_2)$.
- $f$ is strictly decreasing on $I$ if $f(x_1)>f(x_2)$.

A function is **monotone** on an interval if it keeps one direction throughout that interval. In the strict sense used here, distinct inputs on that interval yield distinct outputs. A flat segment satisfies neither strict inequality. A **maximum** is a value at least as large as all other values on the interval.

**Example.** The graph below falls on $(-\infty,0)$, rises on $(0,1)$, and stays at $1$ on $(1,\infty)$. For instance, the first two pieces give the equal heights $f(-\tfrac14)=f(\tfrac12)=\tfrac14$, even though each piece is strictly monotone on its own interval.

![Graph showing a falling line, a rising parabola segment and a flat segment](assets/thomas-fig-1-9.png)

## Solve Q.7

Write $W(a)$ for the common weight function and use the strict interpretation of monotonicity in the question. If $a_2\le 50$, strict increase gives $W(a_1)<W(a_2)$. If $a_1\ge 50$, strict decrease gives $W(a_1)>W(a_2)$. Both contradict $W(a_1)=W(a_2)$. These cases also rule out either brother being exactly $50$, the age of the unique maximum. Therefore **(B) $a_1<50<a_2$**.

The strict inequalities are essential. With weak monotonicity, a flat interval could give the same weight at two ages on the same side of $50$.

## Practice

**Reading a graph.** Find a formula for the function shown in the graph. Also read off its increasing and decreasing intervals and identify the inputs at which the output is $\tfrac12$.

![Line segments from (0,0) to (1,1) to (2,0)](assets/thomas-ex-29a.png)

For the sketches below, $\lvert x\rvert$ is the distance from $x$ to $0$. A denominator must be nonzero, and a real square root requires a nonnegative quantity under the root. Read $t^{2/3}$ as $(\sqrt[3]{t})^2$, which is real even when $t<0$.

**Sketching functions.** Sketch each function on its real domain and give the intervals where it is strictly increasing or strictly decreasing. For domains with a gap, check the intervals on each side separately.

| Function | Function |
| --- | --- |
| $y=-x^3$ | $y=-1/x^2$ |
| $y=-1/x$ | $y=1/\lvert x\rvert$ |
| $y=\sqrt{\lvert x\rvert}$ | $y=\sqrt{-x}$ |
| $y=x^3/8$ | $y=-4\sqrt{x}$ |
| $y=-x^{3/2}$ | $y=(-x)^{2/3}$ |
