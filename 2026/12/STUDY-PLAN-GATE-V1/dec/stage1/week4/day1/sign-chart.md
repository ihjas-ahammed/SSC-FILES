# Test every flat point on its own

## Previous-year question

Consider the function $f:\mathbb{R}\to\mathbb{R}$ where $\mathbb{R}$ is the set of all real numbers.

$$f(x)=\frac{x^4}{4}-\frac{2x^3}{3}-\frac{3x^2}{2}+1$$

Which of the following statements is/are TRUE?

- (A) $x=0$ is a local maximum of $f$
- (B) $x=3$ is a local minimum of $f$
- (C) $x=-1$ is a local maximum of $f$
- (D) $x=0$ is a local minimum of $f$

## Reading

### Peaks, valleys and flat points

Thomas (§4.1) defines the two kinds of local extreme value. A function $f$ has a **local maximum** at an interior point $c$ ==when $f(c)\ge f(x)$ for every $x$ in some open interval around $c$.== The value $f(c)$ is the highest **nearby**; a taller hill further away does not matter.

![A rolling hill line with a small red flag on one rounded top that is lower than a taller hill behind it.](assets/term-cues/local-maximum.jpg)

$f$ has a **local minimum** at $c$ ==when $f(c)\le f(x)$ for every $x$ in some open interval around $c$.== A deeper valley somewhere else does not matter.

![A rolling valley line with a gold ball resting in one dip, while a deeper dip lies further away.](assets/term-cues/local-minimum.jpg)

> [check 1]
> A local maximum of $f$ at $c$ needs $f(c)\ge f(x)$ for which $x$?
> (a) for every real $x$  (b) for every $x$ near $c$  (c) for every $x>c$  (d) for one $x$ near $c$

At a smooth peak or valley the tangent line is level. Thomas, Theorem 2 (first derivative theorem): ==if $f$ has a local maximum or minimum at an interior point $c$ and $f'(c)$ exists, then $f'(c)=0$.== A **critical point** is ==an interior point where $f'(c)=0$ or $f'(c)$ does not exist.== For a polynomial $f'$ always exists, so the critical points are the roots of $f'$.

![A curved hill line with a short level ruler touching it at the very top of a hump.](assets/term-cues/critical-point.jpg)

**The theorem works one way only.** A local extreme value at $c$ makes $f'(c)=0$, but $f'(c)=0$ does **not** make $c$ a local extreme value. Thomas's example: $f(x)=x^3$ has $f'(0)=0$, yet $f$ rises on both sides of 0. So every critical point must be **tested**, each one on its own.

> [check 2]
> $f(x)=x^3$ has $f'(0)=0$. Is $x=0$ a local extreme value of $f$?
> (a) yes, a local minimum  (b) yes, a local maximum  (c) yes, $f'(0)=0$ is enough  (d) no, $f$ rises through 0

To find $f'$ of a polynomial, use the **power rule**: ==$\dfrac{d}{dx}x^n=n\,x^{n-1}$==, one term at a time, and a constant term gives 0.

![A tall stack of coins becomes a shorter stack; one coin taken off the top is placed in front of it as a multiplier.](assets/term-cues/power-rule.jpg)

> [look] The power rule on fractions of powers
> $$\begin{aligned}&\tfrac{d}{dx}\tfrac{x^5}{5}=\tfrac{5x^4}{5} &&n=5\\ &=x^4 &&\text{the 5s cancel}\\ &\tfrac{d}{dx}\tfrac{5x^2}{2}=\tfrac{5\cdot2x}{2} &&n=2\\ &=5x &&\text{the 2s cancel}\end{aligned}$$
> A term $\dfrac{a\,x^n}{n}$ always gives $a\,x^{n-1}$. This is why exam functions are often written with such fractions.

> [check 3]
> What is $\dfrac{d}{dx}\Big(\dfrac{x^4}{4}\Big)$?
> (a) $x^3$  (b) $x^4$  (c) $4x^3$  (d) $\tfrac{x^3}{4}$

> [check 4]
> $g(x)=\dfrac{x^3}{3}-\dfrac{5x^2}{2}+6x+2$. What is $g'(x)$?
> (a) $x^2-5x+8$  (b) $x^3-5x^2+6x$  (c) $x^2-5x+6$  (d) $3x^2-5x+6$

A **root** of a polynomial is ==a number that makes it zero.== To find all roots of $f'$, take out a common factor $x$ first, then factor what is left. For $x^2+bx+c$, look for two numbers with sum $b$ and product $c$: $x^2-5x+6=(x-2)(x-3)$, because $-2-3=-5$ and $(-2)(-3)=6$.

![A smooth curve crossing a water line, with gold pins stuck exactly where the curve meets the water.](assets/term-cues/polynomial-root.jpg)

> [check 5 msq]
> Which numbers are roots of $x(x-2)(x+5)$?
> (a) $0$  (b) $2$  (c) $5$  (d) $-5$

> [check 6]
> What are the critical points of $h(x)=\dfrac{x^3}{3}-x^2-3x$, where $h'(x)=x^2-2x-3$?
> (a) $x=3$ and $x=-1$  (b) $x=-3$ and $x=1$  (c) $x=3$ only  (d) $x=0$, $3$, $-1$

### Read the sign of f′ on each side

Between two neighbouring roots, a polynomial $f'$ keeps **one sign**: to change sign it would have to pass through 0, and there is no root in between. So one test value in each interval gives the sign on the whole interval. A **sign chart** is ==a number line marked at the roots of $f'$, with the sign of $f'$ written on each interval between them.== Where $f'>0$, $f$ increases; where $f'<0$, $f$ decreases.

![A long ruler with arrows above it pointing down, up, down, up in turn between three gold pins.](assets/term-cues/sign-chart.jpg)

> [see] A sign chart for f′(x) = (x − 1)(x − 4)
> | Interval | Test $x$ | $x-1$ | $x-4$ | $f'$ | $f$ |
> | --- | --- | --- | --- | --- | --- |
> | $x<1$ | 0 | − | − | + | rises |
> | $1<x<4$ | 2 | + | − | − | falls |
> | $x>4$ | 5 | + | + | + | rises |
> <->
> $f$ rises up to $x=1$ and falls after it: a **local maximum at 1**. $f$ falls up to $x=4$ and rises after it: a **local minimum at 4**. The sign of a product is $+$ when it has an even number of $-$ factors.

> [check 7]
> $f'(x)=(x-1)(x-4)$. What is the sign of $f'$ at $x=3$?
> (a) positive  (b) zero  (c) negative  (d) undefined

The **first derivative test** (Thomas §4.3) reads the chart at each critical point $c$: ==if $f'$ changes from $-$ to $+$ at $c$, $f$ has a local minimum at $c$; from $+$ to $-$, a local maximum; if $f'$ has the same sign on both sides, there is no local extreme value at $c$.==

![A walker's path: an arrow slopes down into a dip and an arrow slopes up out of it, with a ball at the bottom.](assets/term-cues/first-derivative-test.jpg)

![A road over rolling hills drawn as one line: a red ball on one hilltop and a gold ball in each of the two dips beside it.](assets/teach-hills.jpg)

> [check 8]
> At a critical point $c$, $f'$ changes from $-$ on the left to $+$ on the right. What does $f$ have at $c$?
> (a) a local maximum  (b) no extreme value  (c) a flat inflection  (d) a local minimum

**Why it works.** Just left of a minimum, $f$ comes down ($f'<0$); just right of it, $f$ goes up ($f'>0$). So $f(c)$ is below the values on both sides. The test uses only the **signs** of $f'$, so it works even when the second derivative tells us nothing.

> [look] Why x⁴ has a minimum at 0 (the test needs no f″)
> $$\begin{aligned}&f(x)=x^4,\quad f'(x)=4x^3 &&\text{power rule}\\ &x<0:\ 4x^3<0 &&\text{falls}\\ &x>0:\ 4x^3>0 &&\text{rises}\\ &-\ \text{to}\ + &&\text{local minimum at 0}\end{aligned}$$
> Directly: $x^4\ge0=f(0)$ for every $x$, so 0 is even the absolute minimum. $f''(0)=12\cdot0^2=0$ only means that the second derivative test cannot decide here; it does not mean "no minimum".

> [graph] signs The sign of f′ along four curves

> [check 9]
> $f(x)=x^3$, so $f'(x)=3x^2$. Which sign pattern does $f'$ have around $x=0$?
> (a) $-$ then $+$  (b) $+$ then $+$  (c) $+$ then $-$  (d) $-$ then $-$

> [check 10 msq]
> $f'(x)=(x+2)(x-1)^2$. Which statements are true?
> (a) $x=-2$ is a local minimum  (b) $x=1$ is a local minimum  (c) $x=1$ is not a local extreme  (d) $x=-2$ is a local maximum

> [check 11]
> $f'(x)=x(x-2)(x+3)$. On which interval does $f$ decrease?
> (a) $(-3,0)$  (b) $(2,\infty)$  (c) $(0,2)$  (d) $(0,\infty)$

**A repeated root does not change the sign.** A factor $(x-c)^2$ is $\ge0$ on both sides of $c$, so it cannot flip the sign of $f'$. A factor that appears once, $(x-c)$, does flip it. Check each critical point; never assume that maxima and minima simply take turns.

#### Check answers · Peaks, valleys and flat points

1. **(b)** "Local" compares $f(c)$ only with the values at points near $c$.
2. **(d)** $x^3<0$ for $x<0$ and $x^3>0$ for $x>0$, so $f(0)=0$ is neither highest nor lowest nearby.
3. **(a)** $\tfrac{4x^3}{4}=x^3$.
4. **(c)** $\tfrac{3x^2}{3}-\tfrac{5\cdot2x}{2}+6=x^2-5x+6$; the constant 2 gives 0.
5. **(a), (b), (d)** A product is zero when one factor is zero: $x=0$, $x=2$ or $x=-5$.
6. **(a)** $x^2-2x-3=(x-3)(x+1)$: sum $-2$ and product $-3$ from $-3$ and $+1$.

### The second derivative is a shortcut

The second derivative $f''$ tells which way the graph bends. The graph is **concave up** on an interval ==where $f''>0$: it bends like a cup, and its tangent lines lie below it.== It is **concave down** ==where $f''<0$: it bends like a cap.==

![A smooth bowl curve opening upward, holding water like a cup.](assets/term-cues/concave-up.jpg)

![A smooth dome curve opening downward, with water running off both sides.](assets/term-cues/concave-down.jpg)

The **second derivative test** (Thomas §4.4): suppose $f'(c)=0$. ==If $f''(c)>0$, $f$ has a local minimum at $c$. If $f''(c)<0$, a local maximum. If $f''(c)=0$, the test fails: use the first derivative test.==

![A cup shape holding a ball at its bottom beside an upside-down cup with a ball balanced on top.](assets/term-cues/second-derivative-test.jpg)

> [look] When the shortcut fails
> $$\begin{aligned}&x^4: &&f''(0)=0,\ \text{local min}\\ &-x^4: &&f''(0)=0,\ \text{local max}\\ &x^3: &&f''(0)=0,\ \text{no extreme}\end{aligned}$$
> Three functions with $f'(0)=f''(0)=0$ and three different answers. So $f''(c)=0$ tells nothing; the signs of $f'$ around $c$ decide.

> [check 12]
> $f'(c)=0$ and $f''(c)=5$. What does $f$ have at $c$?
> (a) a local maximum  (b) a local minimum  (c) no conclusion yet  (d) a point where $f''$ changes sign

> [check 13]
> $f(x)=x^3$. On which set is the graph concave up?
> (a) $x>0$  (b) $x<0$  (c) all real $x$  (d) no $x$ at all

> [check 14]
> $g(x)=-x^4$ has $g'(0)=0$ and $g''(0)=0$. What is $x=0$ for $g$?
> (a) a local minimum, $g''(0)=0$  (b) not an extreme, test fails  (c) a local maximum: $g'$ goes $+$ to $-$  (d) unknown without $g'''$

A local minimum need not be the lowest value of all. The **absolute minimum** of $f$ on a set is ==its smallest value on the whole set.== For a polynomial on all of $\mathbb{R}$ it is the smallest local minimum value, if the polynomial has one (an $x^4$ term with a positive coefficient makes sure it has). Compare the values $f(c)$, not the points $c$.

![A landscape line with several dips: a gold ball in the deepest dip and a small red ball in a shallower one.](assets/term-cues/absolute-minimum.jpg)

> [check 15]
> $f(x)=x^4-2x^2$ has critical points $-1$, $0$, $1$. What is the absolute minimum value of $f$?
> (a) $0$  (b) $1$  (c) $-2$  (d) $-1$

> [check 16]
> $f'(x)=x^2(x-3)$. Which point is a local extreme value of $f$?
> (a) only $x=0$  (b) only $x=3$  (c) both 0 and 3  (d) neither point

> [card] Classify every critical point
> 1. **Differentiate term by term.** $\tfrac{d}{dx}x^n=nx^{n-1}$. Example: $\tfrac{x^4}{4}-\tfrac{5x^2}{2}$ gives $x^3-5x$.
> 2. **Factor $f'$ completely and list its roots.** Take out $x$ first. Example: $x^3-5x+\dots$; $x^2-5x+6=(x-2)(x-3)$.
> 3. **Make a sign chart.** One test value per interval; an even number of $-$ factors gives $+$. Example: $(x-1)(x-4)$ is $-$ at $x=2$.
> 4. **Read each root on its own.** $-\to+$: local min; $+\to-$: local max; no change: neither. Example: $(x-1)^2$ never changes sign at 1.
> 5. **Or use $f''(c)$ as a shortcut.** $f''(c)>0$: min; $f''(c)<0$: max; $f''(c)=0$: go back to step 4. Example: $x^4$ has $f''(0)=0$ but a minimum at 0.
> 6. **For the absolute minimum, compare the values $f(c)$.** Example: $x^4-2x^2$ has $f(\pm1)=-1<f(0)=0$.

#### Check answers · Read the sign of f′ on each side

7. **(c)** $(3-1)(3-4)=2\cdot(-1)=-2<0$.
8. **(d)** $f$ falls into $c$ and rises after it.
9. **(b)** $3x^2>0$ on both sides of 0, so $f$ rises through 0: no extreme value.
10. **(a), (c)** $x<-2$: $(-)(+)=-$; $-2<x<1$: $(+)(+)=+$; $x>1$: $+$. So $-2$ is a minimum ($-\to+$), and at 1 the sign stays $+$.
11. **(c)** At $x=1$: $1\cdot(-1)\cdot4<0$. On $(-3,0)$ it is $+$ and on $(2,\infty)$ it is $+$; $(0,\infty)$ contains $(2,\infty)$, where $f$ rises.

## Practice

> [card] Classify every critical point
> 1. **Differentiate term by term.** Example: $\tfrac{x^4}{4}-\tfrac{5x^2}{2}$ gives $x^3-5x$.
> 2. **Factor $f'$ completely and list its roots.** Example: $x^2-5x+6=(x-2)(x-3)$.
> 3. **Make a sign chart.** Example: $(x-1)(x-4)$ is $-$ at $x=2$.
> 4. **Read each root on its own.** Example: $(x-1)^2$ never changes sign at 1.
> 5. **Or use $f''(c)$ as a shortcut.** Example: $x^4$ has $f''(0)=0$ but a minimum at 0.
> 6. **For the absolute minimum, compare the values $f(c)$.** Example: $x^4-2x^2$ has $f(\pm1)=-1<f(0)=0$.

1. [MSQ] Consider the function $f:\mathbb{R}\to\mathbb{R}$, $f(x)=\dfrac{x^4}{4}-\dfrac{x^3}{3}-x^2+5$. Which of the following statements is/are TRUE?
   (A) $x=0$ is a local maximum of $f$
   (B) $x=2$ is a local maximum of $f$
   (C) $x=-1$ is a local minimum of $f$
   (D) $f$ has exactly two local minima
   Answer: A, C, D
   Solution: **Differentiate.** $f'(x)=x^3-x^2-2x=x(x^2-x-2)=x(x-2)(x+1)$. **Roots:** $-1$, $0$, $2$. **Sign chart.** $x<-1$ (test $-2$): $(-)(-)(-)=-$. $-1<x<0$ (test $-\tfrac12$): $(-)(-)(+)=+$. $0<x<2$ (test 1): $(+)(-)(+)=-$. $x>2$: $+$. **Read each root.** $-1$: $-\to+$, local min. $0$: $+\to-$, local max. $2$: $-\to+$, local min. So (A) and (C) are true, (B) is false, and there are exactly two local minima, $-1$ and $2$: (D) is true. Answer **(A), (C), (D)**.
2. [NAT] Let $f(x)=x^4-4x^3+10$ for $x\in\mathbb{R}$. The number of points at which $f$ has a local extreme value (local maximum or local minimum) is ______ .
   Answer: 1
   Solution: **Differentiate.** $f'(x)=4x^3-12x^2=4x^2(x-3)$. **Roots:** $0$ (a double root) and $3$. **Sign chart.** $x<0$: $4x^2>0$, $x-3<0$, so $-$. $0<x<3$: still $-$. $x>3$: $+$. **Read.** At 0 the sign stays $-$: no extreme value, although $f'(0)=0$ (and $f''(0)=0$). At 3: $-\to+$, a local minimum. **1** point.
3. [MCQ] Let $g(x)=x^5-5x^4+7$. Which ONE of the following is correct?
   (A) $g$ has a local minimum at $x=0$ and a local maximum at $x=4$
   (B) $g$ has a local maximum at $x=0$ and a local minimum at $x=4$
   (C) $g$ has local minima at both $x=0$ and $x=4$
   (D) $g$ has no local extreme value at $x=0$, since $g''(0)=0$
   Answer: B
   Solution: **Differentiate.** $g'(x)=5x^4-20x^3=5x^3(x-4)$. **Sign chart.** $x<0$: $5x^3<0$ and $x-4<0$, so $+$. $0<x<4$: $5x^3>0$, $x-4<0$, so $-$. $x>4$: $+$. **Read.** At 0: $+\to-$, a local maximum. At 4: $-\to+$, a local minimum. **Trap.** $g''(x)=20x^3-60x^2$ gives $g''(0)=0$, but that only means the second derivative test fails; the odd power $x^3$ still changes sign. Answer **(B)**.
4. [NAT] Let $f(x)=\dfrac{x^4}{4}-\dfrac{5x^3}{3}+2x^2+1$ for $x\in\mathbb{R}$. Write all the points at which $f$ has a **local minimum**. (Answer format: the values of $x$ in increasing order, separated by commas, for example 1,2)
   Answer: 0,4
   Solution: **Differentiate.** $f'(x)=x^3-5x^2+4x=x(x^2-5x+4)=x(x-1)(x-4)$. **Roots:** $0$, $1$, $4$. **Sign chart.** $x<0$ (test $-1$): $(-)(-)(-)=-$. $0<x<1$ (test $\tfrac12$): $(+)(-)(-)=+$. $1<x<4$ (test 2): $(+)(+)(-)=-$. $x>4$: $+$. **Read each root.** $0$: $-\to+$, a local minimum. $1$: $+\to-$, a local maximum. $4$: $-\to+$, a local minimum. **Answer: 0,4.** Check with $f''(x)=3x^2-10x+4$: $f''(0)=4>0$ and $f''(4)=12>0$, both minima; $f''(1)=-3<0$, a maximum.

#### Check answers · The second derivative is a shortcut

12. **(b)** $f''(c)>0$ with $f'(c)=0$: the graph is a cup at $c$.
13. **(a)** $f''(x)=6x>0$ exactly when $x>0$.
14. **(c)** $g'(x)=-4x^3$ is $+$ for $x<0$ and $-$ for $x>0$.
15. **(d)** $f(\pm1)=1-2=-1$ and $f(0)=0$; the smaller value is $-1$. The leading $x^4$ makes $f$ large far away.
16. **(b)** $x^2\ge0$, so the sign of $f'$ is the sign of $x-3$: $-$ on both sides of 0, and $-\to+$ at 3.
