# A flat point at the bottom of a cup

## Previous-year question

For any twice differentiable function $f:\mathbb{R}\to\mathbb{R}$, if at some $x^*\in\mathbb{R}$, $f'(x^*)=0$ and $f''(x^*)>0$, then the function $f$ necessarily has a ______ at $x=x^*$.

Note: $\mathbb{R}$ denotes the set of real numbers.

- (A) local minimum
- (B) global minimum
- (C) local maximum
- (D) global maximum

## Reading

### Lowest nearby, lowest everywhere

$f:\mathbb{R}\to\mathbb{R}$ means that $f$ takes every real number $x$ as an input and gives a real number $f(x)$. An **open interval** $(a,b)$ is the set of all $x$ with $a<x<b$: the ends are left out. "An open interval containing $c$" means a short stretch of the axis around $c$, with some room on both sides of $c$.

Thomas gives two kinds of lowest point. A function $f$ has a **local minimum** at $c$ if ==$f(x)\ge f(c)$ for all $x$ in some open interval containing $c$==: no nearby point is lower. The value $f(c)$ is a *local minimum value*.

![A ball resting in a small dip of a wavy road: the road rises a little on both sides of the ball.](assets/term-cues/local-minimum.jpg)

> [check 1]
> $f(1)=3$, and $f(x)\ge3$ for all $x$ in $(0.5,\,1.5)$, but $f(10)=-7$. What does $f$ have at $x=1$?
> (a) a local minimum  (b) a global minimum  (c) a local maximum  (d) no extreme value

A **local maximum** at $c$ is the opposite: ==$f(x)\le f(c)$ for all $x$ in some open interval containing $c$==: no nearby point is higher.

![A ball balanced on a small hump of a wavy road: the road falls a little on both sides of the ball.](assets/term-cues/local-maximum.jpg)

> [check 2]
> On $(1,3)$, $g(x)\le g(2)=5$. What does $g$ have at $x=2$?
> (a) a local maximum  (b) a local minimum  (c) a global minimum  (d) no extreme value

$f$ has an **absolute minimum** (a **global minimum**) at $c$ if ==$f(x)\ge f(c)$ for **every** $x$ in the domain==, not only near $c$. The absolute maximum is defined in the same way with $\le$.

![A long wavy road with several dips; one ball rests in the deepest dip of the whole road.](assets/term-cues/absolute-minimum.jpg)

**Global gives local, local does not give global.** The lowest point of the whole domain is also the lowest point of its neighbourhood, so every absolute minimum is a local minimum. The reverse fails: a dip can be the lowest point of its neighbourhood while another part of the graph goes lower.

At an end of a closed interval $[a,b]$ there is room on one side only, so Thomas uses a half-open interval there: $f$ has a local minimum at the end $a$ if $f(x)\ge f(a)$ for all $x$ in some $[a,a+\delta)$.

![A curve on the closed interval from a to b: local maxima at c and d, local minima at a, e and b; the absolute minimum is at a and the absolute maximum at d.](assets/setup-extrema.png)

> [check 3]
> In the figure, which point is a local minimum but **not** the absolute minimum?
> (a) $x=e$  (b) $x=a$  (c) $x=d$  (d) $x=c$

> [check 4 msq]
> $f:\mathbb{R}\to\mathbb{R}$ has an absolute minimum at $c$. Which statements are always true?
> (a) $f$ has a local minimum at $c$  (b) $f(x)\ge f(c)$ for every real $x$  (c) $f$ has no other local minimum  (d) $f$ has a local maximum at $c$

### Where the tangent is flat

The **derivative** $f'(c)$ is the slope of the tangent line at $c$:

$$f'(c)=\lim_{x\to c}\frac{f(x)-f(c)}{x-c}. \tag{1}$$

The fraction is the slope of the **secant**, the straight line through $(c,f(c))$ and $(x,f(x))$. Thomas proves that ==at a local maximum or minimum of an interior point $c$, where $f'(c)$ exists, $f'(c)=0$== (Theorem 2, the First Derivative Theorem for Local Extreme Values).

> [look] Why the slope is 0 at a local maximum
> $$\begin{aligned}&f(x)-f(c)\le0\ \text{ near }c &&\text{local maximum at }c\\ &x>c:\ \frac{f(x)-f(c)}{x-c}\le0 &&\text{top}\le0,\ \text{bottom}>0\\ &x<c:\ \frac{f(x)-f(c)}{x-c}\ge0 &&\text{top}\le0,\ \text{bottom}<0\\ &0\le f'(c)\le0,\ \text{so } f'(c)=0 &&\text{both one-sided limits}\end{aligned}$$
> For a local minimum the inequalities turn round, and again $f'(c)=0$.

An interior point where $f'$ is zero or does not exist is a **critical point**. ==A local extreme value of $f$ can occur only at a critical point or at an end of the domain.== On $\mathbb{R}$ there are no ends.

![A curve with three short flat ruler pieces lying on it: on a dip, on a hump, and on a flat step where the curve keeps rising.](assets/term-cues/critical-point.jpg)

!!A critical point is only a place to look.!! $y=x^{3}$ has $y'=3x^{2}=0$ at $x=0$, but $x^{3}<0$ to the left of 0 and $x^{3}>0$ to the right: no maximum and no minimum there.

> [check 5]
> What are the critical points of $f(x)=x^{2}-6x$?
> (a) $x=3$ only  (b) $x=0$ and $x=6$  (c) $x=-3$ only  (d) $x=0$ only

> [check 6]
> $f'(c)=0$ at an interior point $c$. What do we know for sure?
> (a) the tangent at $c$ is flat  (b) $f$ has a minimum at $c$  (c) $f$ has a maximum at $c$  (d) $f(c)=0$ at that point

**The First Derivative Test** reads the sign of $f'$ on the two sides of a critical point $c$. When $f'<0$ the function falls; when $f'>0$ it rises (Thomas, Corollary 3 of the Mean Value Theorem).

![Slopes on the two sides of a critical point: falling slopes on the left, rising slopes on the right, a flat tangent at the bottom.](assets/look-sign-change.png)

**Sign change** of $f'$ at $c$, from left to right: ==$-$ to $+$ gives a local minimum, $+$ to $-$ gives a local maximum, and no change gives no extreme value.==

![A path that goes downhill, touches the bottom and goes uphill, with a down arrow on the left half and an up arrow on the right half.](assets/term-cues/sign-change.jpg)

> [check 7]
> $f'(x)=(x-2)(x+1)$. What is the sign of $f'$ just left of 2 and just right of 2?
> (a) $-$ then $+$  (b) $+$ then $-$  (c) $+$ then $+$  (d) $-$ then $-$

> [check 8]
> For the same $f'(x)=(x-2)(x+1)$, what does $f$ have at $x=-1$?
> (a) a local maximum  (b) a local minimum  (c) no extreme value  (d) a corner point

### The second derivative reads the bend

The **second derivative** $f''$ is the derivative of $f'$: ==it measures how fast the slope itself changes.== Example: $f(x)=x^{3}-3x$ gives $f'(x)=3x^{2}-3$ and $f''(x)=6x$. "Twice differentiable" means that $f'$ and $f''$ both exist.

![A ramp drawn as a row of short tilted planks, each plank a little steeper than the one before it.](assets/term-cues/second-derivative.jpg)

> [check 9]
> $f(x)=x^{4}-2x^{2}$. What is $f''(x)$?
> (a) $12x^{2}-4$  (b) $4x^{3}-4x$  (c) $12x^{2}-4x$  (d) $4x^{2}-4$

The graph of $f$ is **concave up** on an interval where ==$f'$ is increasing==: the curve bends upward like a cup and lies above its tangent lines. By the Second Derivative Test for Concavity, $f''>0$ on an interval makes the graph concave up there. Thomas: "A function whose graph is concave up is also often called convex."

![A cup-shaped curve with a few tangent lines; each tangent touches the cup and stays below it.](assets/term-cues/concave-up.jpg)

The graph is **concave down** where ==$f'$ is decreasing==: it bends like a hill and lies below its tangents. $f''<0$ on an interval makes it concave down.

![A hill-shaped curve with a few tangent lines; each tangent touches the hill and stays above it.](assets/term-cues/concave-down.jpg)

> [check 10]
> For $f(x)=x^{3}-3x$ (so $f''(x)=6x$), where is the graph concave up?
> (a) for $x>0$  (b) for $x<0$  (c) for all $x$  (d) for no $x$

**The Second Derivative Test for Local Extrema** (Thomas, Theorem 5). Suppose $f''$ is continuous on an open interval that contains $c$.

1. If $f'(c)=0$ and $f''(c)>0$, then $f$ has a local minimum at $c$.
2. If $f'(c)=0$ and $f''(c)<0$, then $f$ has a local maximum at $c$.
3. If $f'(c)=0$ and $f''(c)=0$, the test fails: $f$ may have a local maximum, a local minimum, or neither.

![A ball at rest at the bottom of a teal cup, a flat bar touching the cup under it.](assets/teach-cup.jpg)

> [look] Why $f'(c)=0$ and $f''(c)>0$ give a local minimum
> $$\begin{aligned}&f''(c)>0 &&\text{given}\\ &f''(x)>0\ \text{on an interval } I\ni c &&f''\text{ continuous}\\ &f'\ \text{increasing on } I &&\text{Corollary 3 for }f'\\ &f'<0 \text{ left of } c,\ f'>0 \text{ right of } c &&f'(c)=0\\ &\text{local minimum at } c &&\text{First Derivative Test}\end{aligned}$$
> Every line uses only the interval $I$ near $c$. Nothing in it speaks about points far from $c$.

![A ball balanced at the top of a navy hill, a flat bar touching the hill under it.](assets/teach-hill.jpg)

> [check 11]
> $f'(4)=0$ and $f''(4)=-3$. What does $f$ have at $x=4$?
> (a) a local maximum  (b) a local minimum  (c) no extreme value  (d) a global minimum

When $f''(c)=0$, the **test fails**: ==it gives no answer, and a different method (the First Derivative Test) must decide.== Thomas shows three functions with $f'(0)=f''(0)=0$: $x^{4}$ has a local minimum at 0, $-x^{4}$ a local maximum, and $x^{3}$ neither.

![Three small curves side by side: a flat-bottomed cup, a flat-topped hill, and a curve that flattens and keeps rising.](assets/term-cues/test-fails.jpg)

> [check 12]
> $h'(0)=0$ and $h''(0)=0$. What does $h$ have at $0$?
> (a) cannot tell from these two  (b) a local minimum  (c) a local maximum  (d) no extreme value

**Local, not global.** The test looks only near $c$, so it never promises the lowest value of the whole function. Take $f(x)=x^{3}-3x$. At $x=1$: $f'(1)=0$ and $f''(1)=6>0$, so there is a local minimum, with value $f(1)=-2$. But $f(-3)=-27+9=-18$, which is lower. As $x\to-\infty$, $f(x)\to-\infty$: $f$ has **no** global minimum at all.

> [graph] cubic Move along y = x³ − 3x

> [check 13]
> $f(x)=x^{3}-3x$. What does $f$ have at $x=-1$?
> (a) a local maximum  (b) a local minimum  (c) a global maximum  (d) no extreme value

> [check 14 msq]
> $q:\mathbb{R}\to\mathbb{R}$ is twice differentiable, $q'(5)=0$ and $q''(5)=2$. Which statements are **always** true?
> (a) $q$ has a local minimum at 5  (b) $q$ has a global minimum at 5  (c) $q(x)\ge q(5)$ for $x$ near 5  (d) $q(x)\ge q(5)$ for every $x$

> [check 15]
> $p(x)=x^{4}-4x^{3}$ has $p'(x)=4x^{2}(x-3)$ and $p''(x)=12x^{2}-24x$. What does the Second Derivative Test say at $x=0$?
> (a) it fails, $p''(0)=0$  (b) a local minimum  (c) a local maximum  (d) a global minimum

> [check 16]
> For the same $p'(x)=4x^{2}(x-3)$, what does the First Derivative Test say at $x=0$?
> (a) no extreme value  (b) a local minimum  (c) a local maximum  (d) the test fails

> [card] Classify a point where f′ = 0
> 1. **Find the critical points.** Solve $f'(x)=0$ (and note where $f'$ does not exist). Example: $f'=3x^{2}-3$ gives $x=\pm1$.
> 2. **Second Derivative Test.** $f''(c)>0$: local minimum; $f''(c)<0$: local maximum. Example: $f''(1)=6>0$, local minimum at 1.
> 3. **If $f''(c)=0$, use the signs of $f'$.** $-$ to $+$: minimum; $+$ to $-$: maximum; no change: neither. Example: $x^{3}$ at 0, no change, neither.
> 4. **Local is not global.** Compare with far values and with the ends of the graph. Example: $x^{3}-3x$ has a local minimum $-2$ at 1 but $f(-3)=-18$.

#### Check answers · Lowest nearby, lowest everywhere

1. **(a)** No point near 1 is lower than 3; $f(10)=-7$ is lower, so it is not global.
2. **(a)** No point of $(1,3)$ is higher than $g(2)$.
3. **(a)** $e$ is a dip, but the absolute minimum is lower elsewhere.
4. **(a), (b)** (b) is the definition; the lowest point overall is lowest nearby, so (a). Another dip of the same height can exist, so (c) fails, and (d) fails for $x^{2}$.

#### Check answers · Where the tangent is flat

5. **(a)** $f'(x)=2x-6=0$ at $x=3$.
6. **(a)** $f'(c)=0$ says the tangent has slope 0; $x^{3}$ at 0 shows no extreme value need follow.
7. **(a)** At $x=1.9$: $(-)(+)<0$; at $x=2.1$: $(+)(+)>0$.
8. **(a)** At $x=-1.1$: $(-)(-)>0$; at $x=-0.9$: $(-)(+)<0$. $+$ to $-$ is a local maximum.

## Practice

> [card] Classify a point where f′ = 0
> 1. **Find the critical points.** Example: $f'=3x^{2}-3$ gives $x=\pm1$.
> 2. **Second Derivative Test.** Example: $f''(1)=6>0$, local minimum at 1.
> 3. **If $f''(c)=0$, use the signs of $f'$.** Example: $x^{3}$ at 0, no change, neither.
> 4. **Local is not global.** Example: $x^{3}-3x$ has a local minimum $-2$ at 1 but $f(-3)=-18$.

1. [MSQ] Let $f(x)=4x^{3}-x^{4}$, $x\in\mathbb{R}$. Which of the following statements is/are correct?
   (A) $f$ has a local maximum at $x=3$
   (B) $f$ has a local minimum at $x=0$
   (C) The Second Derivative Test fails at $x=0$
   (D) $f$ has a global maximum at $x=3$
   Answer: A, C, D
   Solution: **Critical points.** $f'(x)=12x^{2}-4x^{3}=4x^{2}(3-x)=0$ at $x=0$ and $x=3$. **Second derivative.** $f''(x)=24x-12x^{2}$: $f''(3)=72-108=-36<0$, a local maximum at 3, so (A). $f''(0)=0$: the test fails, so (C). **Signs of $f'$ at 0.** $4x^{2}\ge0$ and $3-x>0$ near 0, so $f'>0$ on both sides: no extreme value at 0, and (B) is false. **Global.** $f'>0$ for all $x<3$ ($x\ne0$) and $f'<0$ for $x>3$: $f$ rises up to 3 and falls after it, so $f(3)=27$ is the largest value, and (D) holds. Answer **(A), (C), (D)**.
2. [NAT] Let $f(x)=x^{4}-2x^{2}$, $x\in\mathbb{R}$. The sum of all the **local minimum values** of $f$ is ______.
   Answer: -2
   Solution: **Critical points.** $f'(x)=4x^{3}-4x=4x(x-1)(x+1)=0$ at $x=-1,\,0,\,1$. **Second Derivative Test.** $f''(x)=12x^{2}-4$: $f''(\pm1)=8>0$, local minima at $\pm1$; $f''(0)=-4<0$, a local maximum at 0. **Values.** $f(1)=1-2=-1$ and $f(-1)=-1$. The sum of the local minimum values is $-1+(-1)=\mathbf{-2}$.
3. [MCQ] $g:\mathbb{R}\to\mathbb{R}$ is twice differentiable, with $g'(2)=0$ and $g''(2)=0$. Which of the following is **necessarily** true?
   (A) $g$ has a local minimum at $x=2$
   (B) $g$ has a local maximum at $x=2$
   (C) $g$ has neither extreme at $x=2$
   (D) None of the other three is certain
   Answer: D
   Solution: **The test fails when $g''(2)=0$.** Shift Thomas's three examples to 2: $(x-2)^{4}$ has a local minimum at 2, $-(x-2)^{4}$ a local maximum, and $(x-2)^{3}$ neither. All three have $g'(2)=g''(2)=0$. Each of (A), (B), (C) is false for one of them, so **(D)**.
4. [MCQ] Let $f(x)=x^{3}-12x+1$, $x\in\mathbb{R}$. At $x=2$, the function $f$ has
   (A) a local minimum, not a global one
   (B) a global minimum on all of $\mathbb{R}$
   (C) a local maximum, not a global one
   (D) no local or global extreme value
   Answer: A
   Solution: **Second Derivative Test.** $f'(x)=3x^{2}-12=0$ at $x=\pm2$, and $f''(x)=6x$, so $f''(2)=12>0$: a local minimum at 2, with $f(2)=8-24+1=-15$. **Not global.** $f(-5)=-125+60+1=-64<-15$, and $f(x)\to-\infty$ as $x\to-\infty$, so there is no global minimum. Answer **(A)**.

#### Check answers · The second derivative reads the bend

9. **(a)** $f'(x)=4x^{3}-4x$, then $f''(x)=12x^{2}-4$.
10. **(a)** $6x>0$ exactly when $x>0$.
11. **(a)** $f'(4)=0$ and $f''(4)<0$: local maximum.
12. **(a)** With $f''=0$ the test fails; $x^{4}$, $-x^{4}$ and $x^{3}$ give all three cases.
13. **(a)** $f'(-1)=0$ and $f''(-1)=-6<0$; $f\to+\infty$ as $x\to\infty$, so not global.
14. **(a), (c)** (c) is what "local minimum" means. Nothing is known far from 5, so (b) and (d) are not sure.
15. **(a)** $p''(0)=0$.
16. **(a)** $4x^{2}\ge0$ and $x-3<0$ near 0, so $p'<0$ on both sides: no sign change.
