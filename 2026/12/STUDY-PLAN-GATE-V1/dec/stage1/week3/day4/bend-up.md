# A curve that only bends upward

## Previous-year question

Let $f:\mathbb{R}\to\mathbb{R}$ be a twice-differentiable function and suppose its second derivative satisfies $f''(x)>0$ for all $x\in\mathbb{R}$. Which of the following statements is/are **ALWAYS** correct?

- (A) $f$ has a local minima
- (B) There does not exist $x$ and $y$, $x\ne y$, such that $f'(x)=f'(y)=0$
- (C) $f$ has at most one global minimum
- (D) $f$ has at most one local minimum

## Reading

### A slope that only grows

A function $g$ is **strictly increasing** on an interval if ==a larger input always gives a larger output: $x_1<x_2$ implies $g(x_1)<g(x_2)$.== Its graph rises all the way from left to right, with no flat part and no drop.

![A staircase where every step is higher than the one before it, climbing from left to right.](assets/term-cues/strictly-increasing.jpg)

> [check 1]
> $g$ is strictly increasing, and $g(2)=5$. Which value can $g(3)$ take?
> (a) 6  (b) 5  (c) 4  (d) −1

How do we know that a function increases without checking every pair of points? Thomas uses the **Mean Value Theorem**: if $g$ is continuous on $[a,b]$ and differentiable on $(a,b)$, then ==some point $c$ between $a$ and $b$ has a tangent parallel to the chord: $g(b)-g(a)=g'(c)(b-a)$.==

![A curved arch with a straight chord between its two ends, and a tangent line touching the arch at one point, parallel to the chord.](assets/term-cues/mean-value.jpg)

> [look] Positive slope everywhere gives a rising graph (Thomas, Corollary 3)
> $$\begin{aligned}&x_1<x_2,\ g'>0\ \text{everywhere} &&\text{given}\\ &g(x_2)-g(x_1)=g'(c)\,(x_2-x_1) &&\text{Mean Value Theorem}\\ &g'(c)>0,\quad x_2-x_1>0 &&\text{both factors positive}\\ &g(x_2)>g(x_1) &&\text{so } g \text{ is strictly increasing}\end{aligned}$$

> [check 2]
> $g'(x)=x^{2}+1$ for every $x$. Which statement is true?
> (a) $g$ is strictly increasing  (b) $g$ is strictly decreasing  (c) $g$ has a local maximum  (d) $g$ is constant somewhere

**Use the same corollary on $f'$.** The derivative of $f'$ is $f''$. So ==$f''>0$ everywhere makes $f'$ strictly increasing everywhere==: the slope of the tangent grows as we move to the right.

![A row of tangent sticks along a bowl, each stick tilted a little more steeply upward than the stick to its left.](assets/term-cues/growing-slope.jpg)

> [check 3]
> $f''(x)>0$ for every $x$, and $f'(0)=0$. What is the sign of $f'(2)$?
> (a) positive  (b) negative  (c) zero  (d) unknown sign

A strictly increasing function **takes each value at most once**. If it took the value $v$ at two inputs $x_1<x_2$, then $g(x_1)<g(x_2)$ would give $v<v$, which is impossible. ==At most once means once or not at all.==

![A rising line crosses a level water line at exactly one point; a second rising line stays above the water and never crosses it.](assets/term-cues/at-most-once.jpg)

> [check 4]
> $g$ is strictly increasing on $\mathbb{R}$. How many solutions can $g(x)=0$ have?
> (a) zero or one  (b) exactly one  (c) exactly two  (d) any number

> [check 5 msq]
> $f''(x)>0$ for every real $x$. Which statements are always true?
> (a) $f'$ is strictly increasing  (b) $f'(x)=0$ for at most one $x$  (c) $f'(x)=0$ for exactly one $x$  (d) $f'(x)>0$ for every $x$

### Chords above, tangents below

Boyd defines convexity with chords. A **chord** is the straight segment between two points $(x,f(x))$ and $(y,f(y))$ of the graph. $f$ is **convex** if ==every chord lies on or above the graph between its two ends:==

$$f(\theta x+(1-\theta)y)\le\theta f(x)+(1-\theta)f(y)\quad\text{for all }x,y\text{ and }0\le\theta\le1. \tag{1}$$

Here $\theta x+(1-\theta)y$ is a point between $x$ and $y$, and the right side is the height of the chord above that point.

![A bowl curve with a straight stick laid across it from one rim point to another; the stick stays above the curve.](assets/term-cues/convex.jpg)

> [check 6]
> $f(x)=x^{2}$, $x=0$, $y=2$, $\theta=\tfrac12$. What are the left and right sides of (1)?
> (a) 1 and 2  (b) 2 and 1  (c) 1 and 1  (d) 4 and 2

$f$ is **strictly convex** if ==the inequality (1) is strict ($<$) whenever $x\ne y$ and $0<\theta<1$==: the chord is strictly above the graph between its ends and touches it only at the ends. A straight line is convex but not strictly convex: its chords lie on the graph.

![A bowl with a stick across it touching only at its two ends, next to a straight ramp with a stick lying flat along it.](assets/term-cues/strictly-convex.jpg)

Boyd's second-order condition: ==if $f''(x)>0$ for all $x$ (on an interval), then $f$ is strictly convex.== The converse is not true: $f(x)=x^{4}$ is strictly convex, but $f''(0)=0$.

> [check 7]
> Which function on $\mathbb{R}$ is convex but **not** strictly convex?
> (a) $3x+1$  (b) $x^{2}$  (c) $e^{x}$  (d) $x^{4}$

**Tangents stay below.** For a differentiable function, Boyd's first-order condition says that $f$ is convex exactly when

$$f(y)\ge f(x)+f'(x)(y-x)\quad\text{for all }x,y, \tag{2}$$

and strictly convex exactly when the inequality is strict for $y\ne x$. The right side of (2) is the **tangent line** at $x$, evaluated at $y$. So ==the tangent line at any point lies below the whole graph, not only near the point.== Boyd: "from local information about a convex function ... we can derive global information."

![A bowl curve with one straight tangent line touching it at a single point; the whole bowl stays above the line.](assets/term-cues/tangent-below.jpg)

![A convex curve with a chord above it between two points and a tangent line below it, touching at one point.](assets/setup-chord-tangent.png)

> [check 8]
> $f$ is strictly convex and differentiable, $f(1)=2$ and $f'(1)=3$. Which value can $f(2)$ take?
> (a) 6  (b) 5  (c) 4  (d) 2

A **stationary point** is a point $x^*$ where ==$f'(x^*)=0$: the tangent there is horizontal.==

![A bowl with a flat horizontal ruler touching it at its lowest point.](assets/term-cues/stationary-point.jpg)

> [look] A stationary point of a strictly convex function is the lowest point
> $$\begin{aligned}&f(y)>f(x^*)+f'(x^*)(y-x^*)\ \ (y\ne x^*) &&\text{strict form of (2)}\\ &f'(x^*)=0 &&\text{stationary point}\\ &f(y)>f(x^*)\ \text{ for every } y\ne x^* &&\text{the tangent is flat}\end{aligned}$$
> So $x^*$ is the **only** point where $f$ takes its smallest value: a global minimum, and the only one.

![Two balls roll from the two rims of one bowl to the same single lowest point.](assets/teach-one-bottom.jpg)

> [check 9]
> $f$ is strictly convex and $f'(4)=0$. Which statement is true?
> (a) $f(x)>f(4)$ for every $x\ne4$  (b) $f(x)<f(4)$ for every $x\ne4$  (c) $f$ has a maximum at 4  (d) $f(4)=0$ at that point

### What f″ > 0 does not promise

**There may be no lowest point at all.** $f(x)=e^{x}$ has $f''(x)=e^{x}>0$ for every $x$. But $f'(x)=e^{x}>0$ is never 0, so $f$ has no stationary point, and by Thomas's Theorem 2 (a local extreme value at an interior point needs $f'=0$) it has **no local minimum**. The values get closer and closer to 0 as $x\to-\infty$ but never reach it: ==a function can bend upward everywhere and still have **no minimum**.==

![A curve that rises steeply on the right and flattens towards a floor line on the left; a ball rolls away to the left and never stops.](assets/term-cues/no-minimum.jpg)

![A teal curve that flattens out to the left above a mustard floor line; a coral ball rolls off to the left.](assets/teach-no-bottom.jpg)

> [check 10]
> $f(x)=e^{-x}$. Which statement is true?
> (a) $f''>0$, and $f$ has no minimum  (b) $f''>0$, and $f$ has a minimum  (c) $f''<0$, and $f$ has no minimum  (d) $f''<0$, and $f$ has a minimum

> [graph] convex Tangents of functions with f″ > 0

A **global minimizer** is a point $x^*$ with $f(x^*)\le f(x)$ for all $x$; the number $f(x^*)$ is the **global minimum value**. ==The value is always unique, but there can be many minimizers== (for example $f(x)=0$ for all $x$: every point is a minimizer). "At most one global minimum" therefore means at most one minimizing point. For a strictly convex function, two minimizers $x_1\ne x_2$ with the same value $m$ would give a chord at height $m$ strictly above the graph, so the graph would dip below $m$ between them: impossible.

![Two flat dips of equal depth on a wavy road, each holding one ball, next to a single bowl holding one ball.](assets/term-cues/global-minimizer.jpg)

> [check 11]
> $h(x)=(x^{2}-1)^{2}$ has $h(-1)=h(1)=0$ and $h(x)\ge0$. How many global minimizers does $h$ have?
> (a) two  (b) one  (c) none  (d) four

> [check 12]
> Why is $h(x)=(x^{2}-1)^{2}$ from check 11 **not** a counterexample to "at most one global minimizer when $f''>0$ everywhere"?
> (a) $h''(0)<0$, so $h''>0$ fails  (b) $h$ has no minimizer  (c) $h$ is a polynomial  (d) $h$ has a corner

**Local minima.** For a differentiable $f$ on $\mathbb{R}$, every local minimum is at a point where $f'=0$ (Theorem 2). With $f''>0$, $f'=0$ happens at most once. So $f$ has **at most one local minimum**, and if it has one, that point is also the global minimizer.

> [check 13 msq]
> $f:\mathbb{R}\to\mathbb{R}$ has $f''(x)>0$ for all $x$, and $f'(a)=0$. Which statements are always true?
> (a) $f$ has a local minimum at $a$  (b) $f(a)\le f(x)$ for every $x$  (c) $f'(b)=0$ for some $b\ne a$  (d) $f$ has a local maximum at $a$

> [check 14]
> $f''>0$ on $\mathbb{R}$, $f'(-1)=-2$ and $f'(3)=5$. Where is the global minimizer?
> (a) between $-1$ and $3$  (b) left of $-1$  (c) right of $3$  (d) there is none

> [check 15]
> Boyd's warning: $f(x)=1/x^{2}$ on the domain $x\ne0$ has $f''(x)=6/x^{4}>0$ there. Why does the reasoning above not apply to it?
> (a) its domain is not one interval  (b) $f''$ is not positive  (c) it is not differentiable  (d) it has two global minima

> [card] What f″ > 0 on all of ℝ gives, and what it does not
> 1. **$f'$ is strictly increasing.** Corollary 3 applied to $f'$. Example: $f=x^{2}$, $f'=2x$ rises.
> 2. **$f'=0$ at most once.** A strictly increasing function takes 0 at most once. Example: $2x=0$ only at $x=0$.
> 3. **A stationary point is the unique global minimizer.** The tangent there is flat and lies below the graph. Example: $x^{2}$ at 0.
> 4. **So at most one local and one global minimum.** Any local minimum needs $f'=0$. Example: $x^{2}+e^{x}$ has exactly one.
> 5. **But a minimum need not exist.** $f'$ may never reach 0. Example: $e^{x}$ has $f'>0$ always and no minimum.

#### Check answers · A slope that only grows

1. **(a)** $3>2$ forces $g(3)>5$; only 6 is.
2. **(a)** $g'=x^{2}+1>0$ everywhere.
3. **(a)** $f'$ is strictly increasing, so $f'(2)>f'(0)=0$.
4. **(a)** At most once: once, or never (e.g. $g(x)=e^{x}$ never reaches 0).
5. **(a), (b)** (c) and (d) fail for $e^{x}$ and $x^{2}$ respectively: $e^{x}$ has no zero of $f'$, and $x^{2}$ has $f'(-1)<0$.

#### Check answers · Chords above, tangents below

6. **(a)** Left: $f(1)=1$. Right: $\tfrac12\cdot0+\tfrac12\cdot4=2$.
7. **(a)** The chords of a line lie on the line itself.
8. **(a)** By (2), $f(2)>2+3\cdot1=5$; only 6 is above 5.
9. **(a)** The flat tangent at 4 lies strictly below the graph elsewhere.

## Practice

> [card] What f″ > 0 on all of ℝ gives, and what it does not
> 1. **$f'$ is strictly increasing.** Example: $f=x^{2}$, $f'=2x$ rises.
> 2. **$f'=0$ at most once.** Example: $2x=0$ only at $x=0$.
> 3. **A stationary point is the unique global minimizer.** Example: $x^{2}$ at 0.
> 4. **So at most one local and one global minimum.** Example: $x^{2}+e^{x}$ has exactly one.
> 5. **But a minimum need not exist.** Example: $e^{x}$ has $f'>0$ always and no minimum.

1. [MSQ] Let $f(x)=e^{x}+x^{2}$, $x\in\mathbb{R}$. Which of the following statements is/are correct?
   (A) $f$ has exactly one local minimum
   (B) The minimizer of $f$ lies in $(-1,0)$
   (C) $f$ has a local maximum somewhere
   (D) $f'(x)=0$ has two real solutions
   Answer: A, B
   Solution: **Second derivative.** $f''(x)=e^{x}+2>0$ for every $x$, so $f'(x)=e^{x}+2x$ is strictly increasing and has at most one zero. **A zero exists.** $f'(-1)=e^{-1}-2\approx-1.63<0$ and $f'(0)=1>0$; $f'$ is continuous, so it is 0 at one point $x^*$ in $(-1,0)$. **Classify.** $f'(x^*)=0$ and $f''(x^*)>0$: a local minimum, which is also the unique global minimizer. (A) and (B) hold. A local maximum would need another zero of $f'$, so (C) and (D) are false. Answer **(A), (B)**.
2. [MCQ] Which of the following functions $f:\mathbb{R}\to\mathbb{R}$ satisfies $f''(x)>0$ for all $x\in\mathbb{R}$ but has **no** global minimum?
   (A) $f(x)=x^{2}+1$
   (B) $f(x)=e^{-x}$
   (C) $f(x)=x^{4}+1$
   (D) $f(x)=e^{x}+e^{-x}$
   Answer: B
   Solution: **Check $f''>0$ everywhere.** (A) $f''=2$; (B) $f''=e^{-x}$; (D) $f''=e^{x}+e^{-x}$: all positive. (C) $f''=12x^{2}$ is 0 at $x=0$, so (C) fails the condition. **Check for a minimum.** (A) has its minimum at 0, (D) at 0 (there $f'=e^{x}-e^{-x}=0$). (B) has $f'=-e^{-x}<0$ everywhere, so it decreases forever and approaches 0 without reaching it: no minimum. Answer **(B)**.
3. [MSQ] Let $f(x)=\dfrac{1}{x^{2}}$ on the domain $D=\{x\in\mathbb{R}:x\ne0\}$. Which of the following statements is/are correct?
   (A) $f''(x)>0$ for every $x\in D$
   (B) $f$ is a convex function on $D$
   (C) $f$ has no global minimum on $D$
   (D) $f'(x)=0$ for exactly one $x\in D$
   Answer: A, C
   Solution: **Derivatives.** $f'(x)=-2x^{-3}$ and $f''(x)=6x^{-4}>0$ on $D$: (A) holds. **Convex?** Boyd requires the domain to be convex (one interval); $D$ has a gap at 0. The chord from $(-1,1)$ to $(1,1)$ passes over $x=0$, which is not in $D$, and points near 0 have $f$ huge, far above the chord: (B) is false (Boyd, Remark 3.1). **Minimum.** $f(x)>0$ and $f(x)\to0$ as $|x|\to\infty$, but 0 is never reached: (C) holds. $f'=-2/x^{3}$ is never 0: (D) is false. Answer **(A), (C)**.
4. [NAT] Let $f(x)=x^{4}+2x^{2}-8x$, $x\in\mathbb{R}$. The minimum value of $f$ on $\mathbb{R}$ is ______.
   Answer: -5
   Solution: **Second derivative.** $f''(x)=12x^{2}+4>0$ for every $x$, so a stationary point, if it exists, is the unique global minimizer. **Stationary point.** $f'(x)=4x^{3}+4x-8=4(x^{3}+x-2)=4(x-1)(x^{2}+x+2)$. The quadratic $x^{2}+x+2$ has discriminant $1-8<0$, so $x=1$ is the only zero. **Value.** $f(1)=1+2-8=\mathbf{-5}$.

#### Check answers · What f″ > 0 does not promise

10. **(a)** $f''=e^{-x}>0$, and $f'=-e^{-x}<0$ is never 0.
11. **(a)** $x=-1$ and $x=1$ both give the smallest value 0.
12. **(a)** $h''(x)=12x^{2}-4$, so $h''(0)=-4<0$: the condition fails.
13. **(a), (b)** $f'(a)=0$ and $f''(a)>0$ give a local minimum, which is the unique global minimizer; no second zero of $f'$ exists.
14. **(a)** $f'$ is continuous and goes from $-2$ to $5$, so it is 0 at one point between; that point is the minimizer.
15. **(a)** The domain has a gap at 0; Corollary 3 and Boyd's condition need an interval.
