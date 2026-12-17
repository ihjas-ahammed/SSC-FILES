# Match the value and the slope at every seam

## Previous-year question

Let $f:\mathbb{R}\to\mathbb{R}$ be a function. Note: $\mathbb{R}$ denotes the set of real numbers.

$$f(x)=\begin{cases}-x, & \text{if } x<-2\\ ax^{2}+bx+c, & \text{if } x\in[-2,2]\\ x, & \text{if } x>2\end{cases}$$

Which **ONE** of the following choices gives the values of $a$, $b$, $c$ that make the function $f$ continuous and differentiable?

- (A) $a=\tfrac14,\ b=0,\ c=1$
- (B) $a=\tfrac12,\ b=0,\ c=0$
- (C) $a=0,\ b=0,\ c=0$
- (D) $a=1,\ b=1,\ c=-4$

## Reading

### Functions in pieces

A **function** $f$ gives exactly one value $f(x)$ for each number $x$ of its domain. The notation $f:\mathbb{R}\to\mathbb{R}$ says that $f$ takes any real number and gives a real number.

An **interval** is a stretch of the number line. A square bracket means the end point is included; a round bracket means it is left out:

![A ruler segment with a filled bead fixed on each end, next to a ruler segment with a hollow ring at each end.](assets/term-cues/interval.jpg)

> [check 1]
> Which number is in $[1,4)$ but not in $(1,4)$?
> (a) 1  (b) 2.5  (c) 4  (d) 0

The notation in one table:

| notation | meaning | example |
| --- | --- | --- |
| $[a,b]$ | $a\le x\le b$, both ends included (*closed*) | $[0,3]$ holds 0 and 3 |
| $(a,b)$ | $a<x<b$, both ends left out (*open*) | $(0,3)$ holds 2.9 but not 3 |
| $x\in[a,b]$ | "$x$ is a member of $[a,b]$" | $1\in[0,3]$ |

A **piecewise-defined function** uses different formulas on different parts of its domain. It is still one function: each $x$ gets one value, from the formula of the part that holds $x$. The points where one formula stops and the next starts are the **seams** (the *break points*).

![Three short paper strips of different shapes, a straight one, a curved one and a flat one, laid end to end along one line.](assets/term-cues/piecewise-function.jpg)

> [check 2]
> A function uses one formula for $x<0$, another for $0\le x\le5$ and a third for $x>5$. How many seams has it?
> (a) 1  (b) 2  (c) 3  (d) 5

**How to read the graph.** A graph of a piecewise function uses two dot marks at a seam. ==A filled dot ● means the point belongs to that piece. A hollow dot ○ means the point is left out of that piece.== At each seam exactly one piece owns the point, so exactly one dot there is filled (unless the two pieces meet at the same point).

> [see] Which formula gives the value at a seam?
> $$g(x)=\begin{cases}x+1, & x<1\\ 3, & x\ge1\end{cases}$$
> <->
> ![Graph of g: the line y = x + 1 for x < 1 ends in a hollow dot at (1, 2); the flat line y = 3 starts at a filled dot at (1, 3).](assets/setup-step-g.png)
> <->
> The seam is $x=1$. The sign $\ge$ puts $x=1$ in the second piece, so $g(1)=3$ (filled dot). The first piece only comes near $(1,2)$; it never reaches it (hollow dot).

> [check 3]
> $h(x)=x^{2}$ for $x\le2$ and $h(x)=5-x$ for $x>2$. What is $h(2)$?
> (a) 3  (b) 4  (c) 7  (d) $h(2)$ is not defined

> [check 4]
> $k(x)=2x$ for $x<0$, $k(x)=x^{2}$ for $x\in[0,3]$, $k(x)=9$ for $x>3$. Which formula gives $k(3)$, and what is $k(3)$?
> (a) $2x$, 6  (b) $x^{2}$, 9  (c) $9$, 9  (d) no formula

### One-sided limits and continuity

Suppose we walk along the graph towards $x=c$. We can come from the left (through values $x<c$) or from the right (through values $x>c$).

The **left-hand limit** $\lim_{x\to c^-}f(x)=M$ says: when $x$ comes close to $c$ ==from the left only== ($x<c$), $f(x)$ comes close to $M$. The small minus sign in $c^-$ means "from below $c$".

![A toy car drives along a track from the left towards a flag in the middle and stops just before the flag.](assets/term-cues/left-hand-limit.jpg)

> [check 5]
> For $\lim_{x\to3^-}f(x)$, which values of $x$ do we use?
> (a) 2.9, 2.99, 2.999  (b) 3.1, 3.01, 3.001  (c) only 3  (d) any values

The **right-hand limit** $\lim_{x\to c^+}f(x)=L$ says the same for $x$ close to $c$ ==from the right only== ($x>c$).

![A toy car drives along a track from the right towards a flag in the middle and stops just before the flag.](assets/term-cues/right-hand-limit.jpg)

> [check 6]
> For $\lim_{x\to3^+}f(x)$, which values of $x$ do we use?
> (a) 2.9, 2.99, 2.999  (b) 3.1, 3.01, 3.001  (c) only 3  (d) any values

!!Say which side you read.!! For a left-hand limit, use the formula that holds just to the left of $c$, not the one that owns the point $c$. For $g$ in the box above: $\lim_{x\to1^-}g(x)=1+1=2$ (first piece) and $\lim_{x\to1^+}g(x)=3$ (second piece), although $g(1)=3$.

The two-sided **limit** $\lim_{x\to c}f(x)=L$ exists exactly when both one-sided limits exist and are equal to $L$.

> [check 7]
> $p(x)=4-x$ for $x<2$ and $p(x)=x^{2}$ for $x\ge2$. What is $\lim_{x\to2^-}p(x)$?
> (a) 2  (b) 4  (c) 6  (d) it does not exist

> [check 8]
> For the same $p$, what is $\lim_{x\to2^+}p(x)$?
> (a) 2  (b) 4  (c) 6  (d) it does not exist

A function $f$ is **continuous at** $c$ if $\lim_{x\to c}f(x)=f(c)$. The graph then has no break at $c$: we can draw it through $c$ without lifting the pen. The test has three conditions:

1. $f(c)$ exists ($c$ is in the domain);
2. $\lim_{x\to c}f(x)$ exists (the left and right limits are equal);
3. $\lim_{x\to c}f(x)=f(c)$ (the limit equals the value).

At a seam, the three conditions become one short rule: ==left limit = right limit = value at the seam.==

![A paper strip and a second strip laid end to end so that their edges meet with no gap and no step between them.](assets/term-cues/continuous.jpg)

> [check 9]
> At a seam $c$, which condition makes $f$ continuous at $c$?
> (a) left limit = right limit = $f(c)$  (b) left limit = right limit, whatever $f(c)$ is  (c) $f(c)$ exists

A **jump discontinuity** is a seam where both one-sided limits exist but are different. The graph steps up or down there. The function $g$ above has a jump at $x=1$ (from 2 to 3).

![Two flat paper strips at different heights; the right strip starts higher than the end of the left strip, leaving a step.](assets/term-cues/jump.jpg)

> [check 10]
> $q(x)=x+2$ for $x<1$ and $q(x)=4x-1$ for $x\ge1$. Is $q$ continuous at $x=1$?
> (a) yes: $3=3=3$  (b) no: the left limit is 3 and the right limit is 4  (c) no: $q(1)$ is not defined

> [check 11]
> $s(x)=x^{2}$ for $x<3$ and $s(x)=2x$ for $x\ge3$. What happens at $x=3$?
> (a) $s$ is continuous  (b) a jump from 9 to 6  (c) a jump from 6 to 9  (d) $s(3)$ is not defined

**Find a constant from continuity.** When a formula holds an unknown constant, the rule "left limit = right limit" gives an equation for it.

> [see] For which k is u continuous?
> $$u(x)=\begin{cases}kx, & x<2\\ x^{2}+1, & x\ge2\end{cases}$$
>
> Left limit at 2: $k\cdot2=2k$. Right limit and value: $2^{2}+1=5$. Continuity needs $2k=5$, so $k=\tfrac52$.

> [check 12]
> For which $m$ is $w(x)=mx-1$ for $x<3$, $w(x)=8$ for $x\ge3$ continuous at $x=3$?
> (a) $m=2$  (b) $m=3$  (c) $m=\tfrac83$  (d) no value

#### Check answers · Functions in pieces

1. **(a)** $[1,4)$ includes 1; $(1,4)$ leaves it out. Neither includes 4.
2. **(b)** The formula changes at $x=0$ and at $x=5$.
3. **(b)** $x\le2$ puts 2 in the first piece: $2^{2}=4$.
4. **(b)** $[0,3]$ includes 3, so $k(3)=3^{2}=9$.

### Derivatives from the left and from the right

The **derivative** $f'(c)$ is the slope of the tangent line to the graph at $x=c$. It is the limit of the slopes of short chords from $(c,f(c))$ to a nearby point $(c+h,f(c+h))$:

$$f'(c)=\lim_{h\to0}\frac{f(c+h)-f(c)}{h}. \tag{1}$$

If this limit exists, $f$ is **differentiable** at $c$. The graph is smooth there: it has one tangent direction.

![A smooth paper curve with a straight thin stick touching it at one point, lying along the curve's direction at that point.](assets/term-cues/derivative.jpg)

> [check 13]
> What does $f'(c)$ measure?
> (a) the value of $f$ at $c$  (b) the slope of the tangent line at $c$  (c) the area under the graph  (d) the height of the graph

We need the derivatives of polynomials. The rules are $\frac{d}{dx}(x^{n})=nx^{n-1}$, the derivative of a constant is 0, and we differentiate a sum term by term with the constants kept as factors.

> [look] The derivative of x² from equation (1)
> $$\begin{aligned}\frac{(c+h)^{2}-c^{2}}{h}&=\frac{c^{2}+2ch+h^{2}-c^{2}}{h} &&\text{expand the square}\\ &=\frac{2ch+h^{2}}{h}=2c+h &&\text{cancel, divide by }h\\ \lim_{h\to0}(2c+h)&=2c &&\text{let }h\to0\end{aligned}$$
> So $\frac{d}{dx}x^{2}=2x$. In the same way $\frac{d}{dx}(ax^{2}+bx+c)=2ax+b$.

> [check 14]
> What is the derivative of $3x^{2}-5x+7$?
> (a) $6x-5$  (b) $3x-5$  (c) $6x+7$  (d) $6x^{2}-5$

At a seam the chord can lean to the left or to the right, so we look at each side alone. The **right-hand derivative** at $c$ uses only $h>0$, and the **left-hand derivative** uses only $h<0$.

![A paper curve with a short thin stick touching it on its right side only, pointing along the right part of the curve.](assets/term-cues/right-hand-derivative.jpg)
![A paper curve with a short thin stick touching it on its left side only, pointing along the left part of the curve.](assets/term-cues/left-hand-derivative.jpg)

> [check 15]
> $v(x)=3x$ for $x\ge0$ and $v(x)=x$ for $x<0$. What are the right-hand and the left-hand derivatives of $v$ at 0?
> (a) 3 and 1  (b) 1 and 3  (c) 3 and 3  (d) 0 and 0

As formulas:

$$\begin{aligned}f'_{+}(c)&=\lim_{h\to0^+}\frac{f(c+h)-f(c)}{h},\\ f'_{-}(c)&=\lim_{h\to0^-}\frac{f(c+h)-f(c)}{h}.\end{aligned} \tag{2}$$


==$f$ is differentiable at an inner point $c$ exactly when both one-sided derivatives exist and are equal.== If they differ, the graph has a **corner** at $c$: two straight edges that meet at an angle, as $|x|$ does at 0 (slope $-1$ on the left, $+1$ on the right).

![Two straight paper strips meet at one point at a sharp angle, like a roof ridge seen from the side.](assets/term-cues/corner.jpg)

> [check 16]
> $|x|$ has the left-hand derivative $-1$ and the right-hand derivative $+1$ at 0. Is $|x|$ differentiable at 0?
> (a) yes, with derivative 0  (b) no, the graph has a corner  (c) no, $|x|$ is not continuous at 0

![A toy car drives on a track that turns smoothly on one side and has a sharp corner on the other; at the corner the car points in two different directions.](assets/teach-car-corner.jpg)

Two facts connect the ideas:

- ==Differentiable at $c$ means continuous at $c$.== A jump can never have a derivative.
- !!The converse is false.!! $|x|$ is continuous at 0 but not differentiable there.

So "continuous and differentiable" at a seam needs the values to meet first and then the slopes to agree.

**Slopes of the pieces at a seam.** When the pieces are polynomials and the function is continuous at the seam, each one-sided derivative is just the derivative of that side's formula, evaluated at the seam.

> [look] Why continuity must come first
> $$\begin{aligned}f(x)&=p(x)\ \text{for }x\ge c,\ \ f(c)=p(c) &&\text{right piece owns }c\\ f'_{+}(c)&=\lim_{h\to0^+}\frac{p(c+h)-p(c)}{h}=p'(c) &&\text{equation (2)}\\ f(x)&=q(x)\ \text{for }x<c &&\text{left piece}\\ f'_{-}(c)&=\lim_{h\to0^-}\frac{q(c+h)-p(c)}{h} &&\text{value is still }p(c)\\ &=q'(c)\ \text{only if }q(c)=p(c) &&\text{else the top stays }\ne0\end{aligned}$$
> If $q(c)\ne p(c)$, the top of the fraction tends to $q(c)-p(c)\ne0$ while $h\to0$, so the left-hand derivative does not exist.

![Graph of v: v(x) = x squared for x < 1 and v(x) = 2x − 1 for x ≥ 1; both pieces pass through (1, 1) with the same tangent of slope 2.](assets/setup-smooth-v.png)

The picture shows $v(x)=x^{2}$ for $x<1$ and $v(x)=2x-1$ for $x\ge1$.

> [check 17]
> For $v$ in this picture, what are the left-hand and right-hand derivatives at $x=1$?
> (a) 1 and 2  (b) 2 and 2  (c) 2 and 1  (d) 1 and 1

> [check 18]
> For $v$ in this picture, is $v$ differentiable at $x=1$?
> (a) yes  (b) no: corner  (c) no: jump

> [check 19]
> $r(x)=2x+1$ for $x<0$ and $r(x)=x^{2}+2x$ for $x\ge0$. Both pieces have slope 2 at $x=0$. Is $r$ differentiable at 0?
> (a) yes, the slopes agree  (b) no: the values $1$ and $0$ differ, so $r$ jumps  (c) no: corner

#### Check answers · One-sided limits and continuity

5. **(a)** The minus sign means "from below 3".
6. **(b)** The plus sign means "from above 3".
7. **(a)** Left of 2 the formula is $4-x$: $4-2=2$.
8. **(b)** Right of 2 the formula is $x^{2}$: $4$.
9. **(a)** All three conditions of the test must hold.
10. **(a)** Left limit $1+2=3$; right limit and value $4-1=3$.
11. **(b)** Left limit $3^{2}=9$, right limit and value $2\cdot3=6$: a step down.
12. **(b)** Left limit $3m-1$ must equal 8, so $m=3$.

### Fit the pieces: two conditions at every seam

Now we can choose unknown constants so that a piecewise function is continuous and differentiable everywhere. Inside each piece a polynomial is already smooth. Only the seams can go wrong, and each seam gives two equations.

![Three ways to join two paper strips: with a gap between them, with a sharp bend at the join, and so smoothly that the edge runs straight through the join.](assets/teach-joins.jpg)

> [card] Make a piecewise function smooth
> 1. **List the seams.** Write down every point where the formula changes.
> 2. **Value rule at each seam:** left formula at $c$ = right formula at $c$ (continuity).
> 3. **Slope rule at each seam:** derivative of the left formula at $c$ = derivative of the right formula at $c$ (differentiability).
> 4. **Solve** the equations together. With two seams there are four equations; check that the answer satisfies every one.

> [see] One seam: y(x) = x² for x < 1, ax + b for x ≥ 1
> | rule at $c=1$ | left side | right side | equation |
> | --- | --- | --- | --- |
> | value | $1^{2}=1$ | $a+b$ | $a+b=1$ |
> | slope | $2x\to2$ | $a$ | $a=2$ |
>
> So $a=2$ and $b=1-2=-1$. The line $y=2x-1$ is the tangent to $x^{2}$ at $x=1$, as in the picture of $v$ above.

To solve several linear equations, use **elimination**: subtract one equation from another to remove an unknown, then put the result back.

> [look] Eliminate one unknown
> $$\begin{aligned}2p+q&=7 &&\text{equation (i)}\\ 2p-q&=1 &&\text{equation (ii)}\\ 2q&=6\Rightarrow q=3 &&\text{(i) minus (ii)}\\ 2p+3&=7\Rightarrow p=2 &&\text{put }q\text{ in (i)}\end{aligned}$$

![Graph of z: z(x) = 3 for x < 0 and z(x) = mx squared + nx + 3 for x ≥ 0, joined at (0, 3).](assets/setup-seam-z.png)

The picture shows $z(x)=3$ for $x<0$ and $z(x)=mx^{2}+nx+3$ for $x\ge0$. It must be smooth at the seam $x=0$.

> [check 20]
> For $z$ in this picture, what does the value rule at $x=0$ give?
> (a) $3=3$, true for every $m,n$  (b) $m+n=0$  (c) $n=3$  (d) $m=3$

> [check 21]
> For $z$ in this picture, what does the slope rule at $x=0$ give?
> (a) $m=0$  (b) $n=0$  (c) $2m+n=3$  (d) $n=3$

> [check 22]
> $t(x)=1-x$ for $x<1$ and $t(x)=a(x-1)^{2}+b(x-1)$ for $x\ge1$. Which value of $b$ makes $t$ continuous and differentiable at 1, whatever $a$ is?
> (a) $b=-1$  (b) $b=1$  (c) $b=0$  (d) no value of $b$

**Two seams.** A middle piece $ax^{2}+bx+c$ between two outer pieces meets two seams. That gives four equations for three unknowns. Usually the four equations agree; if they do not, no choice of constants works.

![Graph of the middle piece of e: e(x) = 2 for x < 0, a quadratic from 0 to 4, and e(x) = 2 for x > 4, with seams marked at x = 0 and x = 4.](assets/setup-two-seams.png)

The picture shows $e(x)=2$ for $x<0$, $e(x)=ax^{2}+bx+c$ for $x\in[0,4]$ and $e(x)=2$ for $x>4$.

> [check 23]
> For $e$ in this picture, what do the value and slope rules at $x=0$ give?
> (a) $c=2$ and $b=0$  (b) $c=0$ and $b=2$  (c) $a=2$ and $c=0$  (d) $b=2$ and $a=0$

> [check 24]
> For $e$ in this picture, with $b=0$ and $c=2$, what does the slope rule at $x=4$ give?
> (a) $8a=0$, so $a=0$  (b) $8a=2$  (c) $16a=0$  (d) $a=2$

#### Check answers · Derivatives from the left and from the right

13. **(b)** It is the limit of the chord slopes at $c$.
14. **(a)** $3\cdot2x-5+0=6x-5$.
15. **(a)** Right of 0 the slope of $3x$ is 3; left of 0 the slope of $x$ is 1. Both pieces give 0 at 0, so equation (2) gives these slopes.
16. **(b)** The one-sided derivatives differ.
17. **(b)** Left: $2x$ at 1 is 2. Right: the slope of $2x-1$ is 2.
18. **(a)** The values meet ($1=1$) and the slopes agree ($2=2$).
19. **(b)** Equal slopes are not enough: $2(0)+1=1$ but $0^{2}+0=0$, so $r$ is not continuous at 0, and then it cannot be differentiable.

## Practice

1. For what values of $a$ and $b$ is the function below **continuous at every** $x$?
   $$f(x)=\begin{cases}-2, & x\le-1\\ ax-b, & -1<x<1\\ 3, & x\ge1\end{cases}$$
   a) Write the value rule at $x=-1$ and at $x=1$.
   b) Solve for $a$ and $b$.
   c) Is $f$ also differentiable at $x=1$? Give the reason.
2. Let $f(x)=2x-1$ for $x\ge0$ and $f(x)=x^{2}+2x+7$ for $x<0$.
   a) Find the derivative of each piece at $x=0$.
   b) Is $f$ differentiable at the origin? Give the reason.
3. Let $g(x)=ax^{2}$ for $x\le1$ and $g(x)=bx+2$ for $x>1$.
   a) Write the value rule and the slope rule at $x=1$.
   b) Find $a$ and $b$.
   c) Check your answer: find $g(1)$ and the slope of each piece at 1.
4. Let $h(x)=2x$ for $x<0$, $h(x)=px^{2}+qx+r$ for $x\in[0,1]$, and $h(x)=4x-1$ for $x>1$.
   a) Write the **four** equations from the two seams.
   b) Find $p$, $q$ and $r$.
   c) Show that your values satisfy all four equations.

#### Check answers · Fit the pieces: two conditions at every seam

20. **(a)** Both sides give 3 at $x=0$, so the value rule holds for every $m,n$.
21. **(b)** Left slope 0; right slope $2m(0)+n=n$. So $n=0$.
22. **(a)** Value: $1-1=0$ and $0+0=0$, true for every $a,b$. Slope: left $-1$, right $2a(0)+b=b$, so $b=-1$.
23. **(a)** Value: $c=2$. Slope: $0=2a(0)+b$, so $b=0$.
24. **(a)** Slope of $ax^{2}+2$ at 4 is $8a$; the right piece has slope 0. So $a=0$ and $e$ is the flat line 2.
