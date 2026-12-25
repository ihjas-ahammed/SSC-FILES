# The slope needs only the height

## Previous-year question

Let $f:\mathbb{R}\to\mathbb{R}$ be the function $f(x)=\dfrac{1}{1+e^{-x}}$.

The value of the derivative of $f$ at $x$ where $f(x)=0.4$ is ______ (rounded off to two decimal places).

*Note:* $\mathbb{R}$ denotes the set of real numbers.

## Reading

### Slopes of functions made of two steps

The **derivative** $f'(x)$ is ==the slope of the graph at the point $x$: how much $f$ rises for each small step to the right.== For a small step $h$ it is close to $\dfrac{f(x+h)-f(x)}{h}$, and it is the limit of this number when $h\to0$. A negative slope means that $f$ falls.

![A rising curve with a wedge that lies along it.](assets/term-cues/derivative.jpg)

> [check 1]
> When $x$ goes from $1$ to $1.02$, $f$ goes from $2$ to $2.06$. What is the slope near $x=1$, about?
> (a) $0.06$  (b) $3$  (c) $0.02$  (d) $2.06$

> [twin 1]
> When $x$ goes from $2$ to $2.01$, $f$ goes from $5$ to $4.96$. What is the slope near $x=2$, about?
> (a) $0.04$  (b) $4$  (c) $0.01$  (d) $-4$
> Answer: **(d)** $\dfrac{4.96-5}{2.01-2}=\dfrac{-0.04}{0.01}=-4$. The function falls.

A **tangent line** is ==the straight line through a point of the graph that has the same slope as the graph at that point.== If the point is $(a,f(a))$, the line is $y=f(a)+f'(a)(x-a)$.

![A round arc and a straight bar that touches it at one point.](assets/term-cues/tangent-line.jpg)

> [check 2]
> The graph passes through $(2,5)$ with the slope $3$. What is the tangent line there?
> (a) $y=3x+5$  (b) $y=5x-5$  (c) $y=2x+1$  (d) $y=3x-1$

> [twin 2]
> The graph passes through $(1,4)$ with the slope $-2$. What is the tangent line there?
> (a) $y=-2x+6$  (b) $y=-2x+4$  (c) $y=4x$  (d) $y=2x+2$
> Answer: **(a)** $y=4-2(x-1)=-2x+6$. Test: at $x=1$ it gives 4.

**Rules for slopes that you need today:** a constant has the slope 0; $x$ has the slope 1; a sum has the sum of the slopes; a constant factor stays in front.

The **exponential function** $e^x$ (with $e\approx2.718$) has a special property: ==at every point its slope is equal to its height, $(e^x)'=e^x$.== So you do not need $x$ to know its slope. The height is enough. It is always positive, $e^0=1$, and $e^{-x}=1/e^x$.

![Six columns; each one is higher than the one before by the same factor.](assets/term-cues/exponential-function.jpg)

> [check 3]
> What is the slope of the graph of $e^x$ at the point where $e^x=7$?
> (a) $1$  (b) $e$  (c) $7$  (d) $\ln7$

> [twin 3]
> What is the slope of the graph of $e^x$ at the point where $e^x=4$?
> (a) $e^4$  (b) $4$  (c) $1$  (d) $\ln4$
> Answer: **(b)** The slope is equal to the height, 4.

A **composite function** ==does two steps one after the other: an inner function $u=g(x)$, then an outer function $y=F(u)$.== For $(3x+1)^2$ the inner function is $u=3x+1$ and the outer function is $u^2$.

![A disc goes through two machines and comes out as a triangle.](assets/term-cues/composite-function.jpg)

> [check 4]
> $e^{-x}$ is worked out in two steps. Which one is the inner function?
> (a) $-x$  (b) $e$  (c) $e^u$  (d) $x+1$

> [twin 4]
> $(5x-2)^3$ is worked out in two steps. Which one is the inner function?
> (a) $u^3$  (b) $5x$  (c) $5x-2$  (d) $3x$
> Answer: **(c)** First $5x-2$ is worked out, then its third power.

The **chain rule** says: ==the slope of a composite function is (slope of the outer function at $u$) × (slope of the inner function at $x$).== Like gear wheels, the two rates multiply.

![Three gear wheels of different sizes turn one another.](assets/term-cues/chain-rule.jpg)

> [look] The slope of e⁻ˣ
> $$\begin{aligned}&y=e^{\qa{u}},\quad \qa{u=-x} &&\text{name the inner step}\\ &\text{outer slope: }\qb{e^{u}} &&\text{slope of }e^u\text{ is its height}\\ &\text{inner slope: }\qc{-1} &&\text{slope of }-x\\ &y'=\qb{e^{-x}}\cdot(\qc{-1})=-e^{-x} &&\text{multiply}\end{aligned}$$
> <#>
> At $x=0$: the inner value is [[a:0]], the outer slope is $e^0=$ [[b:1]], the inner slope is [[c:−1]]. So the slope is $1\cdot(-1)=-1$.
>
> The graph of $e^{-x}$ falls, so its slope must be negative. The minus sign comes from the inner function.

> [check 5]
> What is the derivative of $e^{-x}$?
> (a) $e^{-x}$  (b) $-e^{-x}$  (c) $e^{x}$  (d) $-xe^{-x}$

> [twin 5]
> What is the derivative of $e^{3x}$?
> (a) $3e^{3x}$  (b) $e^{3x}$  (c) $3xe^{3x}$  (d) $e^{3}$
> Answer: **(a)** Outer slope $e^{3x}$, inner slope 3.

> [check 6]
> The slope of $u^3$ is $3u^2$. What is the slope of $(2x+1)^3$ at $x=1$?
> (a) $27$  (b) $18$  (c) $54$  (d) $9$

> [twin 6]
> The slope of $u^2$ is $2u$. What is the slope of $(3x-1)^2$ at $x=1$?
> (a) $4$  (b) $12$  (c) $6$  (d) $2$
> Answer: **(b)** $u=2$. Outer slope $2\cdot2=4$, inner slope 3, and $4\cdot3=12$.

### The sigmoid and its slope

The **reciprocal** of $u$ is ==the number $\dfrac1u$, and its slope is $-\dfrac1{u^2}$.== It falls when $u$ grows, so the slope is negative.

![A tall narrow bar turns into a low wide bar.](assets/term-cues/reciprocal.jpg)

> [check 7]
> What is the slope of $\dfrac{1}{x+1}$ at $x=1$?
> (a) $\tfrac14$  (b) $\tfrac12$  (c) $-\tfrac12$  (d) $-\tfrac14$

> [twin 7]
> What is the slope of $\dfrac{1}{x+2}$ at $x=1$?
> (a) $\tfrac13$  (b) $\tfrac19$  (c) $-\tfrac19$  (d) $-\tfrac13$
> Answer: **(c)** $u=3$, so $-\tfrac1{3^2}\cdot1=-\tfrac19$.

The **sigmoid** is the function $f(x)=\dfrac{1}{1+e^{-x}}$. ==It turns every real number into a number between 0 and 1.== For large $x$ the part $e^{-x}$ is almost 0 and $f$ is almost 1. For very negative $x$ the part $e^{-x}$ is huge and $f$ is almost 0. It never reaches 0 or 1.

![An S-shaped ribbon between a low bar and a high bar.](assets/term-cues/sigmoid.jpg)

> [check 8]
> $f(x)=\dfrac{1}{1+e^{-x}}$. What is $f(0)$?
> (a) $0.5$  (b) $0$  (c) $1$  (d) $0.25$

> [twin 8]
> $f(x)=\dfrac{1}{1+e^{-x}}$. What is $f(\ln3)$? (Use $e^{-\ln3}=\tfrac13$.)
> (a) $3$  (b) $0.25$  (c) $0.5$  (d) $0.75$
> Answer: **(d)** $\dfrac{1}{1+\tfrac13}=\dfrac{1}{\tfrac43}=\tfrac34$.

> [look] The slope of the sigmoid, from the start
> $$\begin{aligned}&f=\frac1u,\quad u=1+e^{-x} &&\text{two steps}\\ &f'=-\frac1{u^2}\cdot(-e^{-x})=\frac{e^{-x}}{u^2} &&\text{chain rule}\\ &f'=\qa{\frac1u}\cdot\qb{\frac{e^{-x}}{u}} &&\text{split the fraction}\\ &\qa{\frac1u}=\qa{f} &&\text{this is }f\text{ itself}\\ &\qb{\frac{e^{-x}}{u}}=\frac{u-1}{u}=\qb{1-f} &&e^{-x}=u-1\\ &f'=\qa{f}\,\qb{(1-f)} &&\text{put together}\end{aligned}$$
> <->
> ![Three bars of height 1, cut at 0.1, 0.4 and 0.5, and a rectangle with the two parts as its sides beside each bar.](assets/setup-bars.png)
> <#>
> At the height [[a:f = 0.1]] the rest is [[b:1 − f = 0.9]], and the slope is $0.1\cdot0.9=0.09$.
>
> Cut a bar of height 1 at the height [[a:f]]. The slope is the area of the rectangle whose sides are the two parts. The number $x$ is not needed.

> [check 9]
> $f$ is the sigmoid. What is $f'(x)$ at the point where $f(x)=0.2$?
> (a) $0.8$  (b) $0.16$  (c) $0.2$  (d) $0.25$

> [twin 9]
> $f$ is the sigmoid. What is $f'(x)$ at the point where $f(x)=0.1$?
> (a) $0.9$  (b) $0.1$  (c) $0.09$  (d) $0.01$
> Answer: **(c)** $0.1\cdot(1-0.1)=0.09$.

![The sigmoid with its tangent lines at the heights 0.1, 0.5 and 0.9, and their slopes 0.09, 0.25 and 0.09.](assets/setup-sigmoid.png)

> [graph] slope Slide along the curve: height and slope

**Two other rules from the same steps.** The *natural logarithm* $\ln u$ has the slope $\dfrac1u$. With the chain rule, $\ln(u(x))$ has the slope $\dfrac{u'(x)}{u(x)}$.

#### Check answers · Slopes of functions made of two steps

1. **(b)** $\dfrac{2.06-2}{1.02-1}=\dfrac{0.06}{0.02}=3$.
2. **(d)** $y=5+3(x-2)=3x-1$. Test: at $x=2$ it gives 5.
3. **(c)** The slope is equal to the height, 7.
4. **(a)** First $-x$ is worked out, then $e$ to this power.
5. **(b)** Outer slope $e^{-x}$, inner slope $-1$.
6. **(c)** $u=3$. Outer slope $3\cdot9=27$, inner slope 2, and $27\cdot2=54$.

### Read everything from the height

The sigmoid has **half-turn symmetry** about the point $(0,\tfrac12)$: ==a half turn about this point gives the same graph, so $f(-x)=1-f(x)$.== When $x$ changes its sign, the two parts $f$ and $1-f$ change places. Their product stays the same, so $f'(-x)=f'(x)$.

![An S-shaped ribbon with a pin at its centre and two arrows that show a half turn.](assets/term-cues/half-turn-symmetry.jpg)

> [check 10]
> $f$ is the sigmoid and $f(a)=0.3$. What is $f(-a)$?
> (a) $-0.3$  (b) $0.3$  (c) $0.7$  (d) $1.3$

> [twin 10]
> $f$ is the sigmoid and $f(a)=0.85$. What is $f(-a)$?
> (a) $0.85$  (b) $0.15$  (c) $-0.85$  (d) $1.15$
> Answer: **(b)** $1-0.85=0.15$.

> [check 11]
> At the height $0.1$ the sigmoid has some slope. At which other height is the slope the same?
> (a) $0.5$  (b) $0.2$  (c) $0.01$  (d) $0.9$

> [twin 11]
> At the height $0.35$ the sigmoid has some slope. At which other height is the slope the same?
> (a) $0.7$  (b) $0.5$  (c) $0.15$  (d) $0.65$
> Answer: **(d)** $0.35\cdot0.65=0.65\cdot0.35$.

**Where is it steepest?** The slope $f(1-f)$ is a product of two parts that add to 1. It is largest when both parts are equal: $f=\tfrac12$, with the slope $\tfrac14$. This is at $x=0$. So no slope of the sigmoid is above $0.25$. This is a quick test of an answer.

> [check 12 msq]
> $f$ is the sigmoid. Which statements are true?
> (a) $f'$ is largest where $f=\tfrac12$.  (b) The largest slope is $1$.  (c) $f'(x)>0$ for every $x$.  (d) $f(x)=1$ for some large $x$.

> [twin 12]
> $f$ is the sigmoid. Which statements are true?
> (a) $f(x)=0$ for some $x$.  (b) The largest slope is $\tfrac14$.  (c) The slope at $x=0$ is $0$.  (d) $f$ rises at every $x$.
> Answer: **(b), (d)** $f(1-f)$ is at most $\tfrac12\cdot\tfrac12$, and it is always positive. At $x=0$ the slope is the largest one.

If you do want $x$ from the height $p$, use the **logit**: ==$x=\ln\dfrac{p}{1-p}$ is the point where the sigmoid has the height $p$.== For $p=0.4$ it gives $x=\ln\tfrac23\approx-0.405$. The slope does not need it.

![From a height a level line goes to the curve, and from there an arrow drops to the ground line.](assets/term-cues/logit.jpg)

> [check 13]
> $f$ is the sigmoid. At which $x$ is $f(x)=0.8$?
> (a) $\ln4$  (b) $\ln0.8$  (c) $0.8$  (d) $\ln5$

> [twin 13]
> $f$ is the sigmoid. At which $x$ is $f(x)=0.75$?
> (a) $\ln0.75$  (b) $\ln4$  (c) $\ln3$  (d) $3$
> Answer: **(c)** $\dfrac{0.75}{0.25}=3$, so $x=\ln3$.

**A sigmoid with another scale.** Let $g(x)=a\,f(kx)+b$. The chain rule gives $g'(x)=a\,k\,f(1-f)$, where $f$ is the height of the sigmoid **inside**, $f(kx)$. So first find this inner height from $g$, and then use the product. A shift, as in $f(x-2)$, moves the curve to the side and changes no slope at a given height.

> [see] Two curves made from the sigmoid
> $g(x)=f(x-2)$
>
> Inner slope 1. Where $g=0.3$, the slope is $0.3\cdot0.7=0.21$. The shift changes only the place.
> <->
> $g(x)=2f(x)-1$, so $f=\dfrac{1+g}{2}$
>
> Where $g=0$, the inner height is $f=\tfrac12$ and the slope is $2\cdot\tfrac14=\tfrac12$.

> [check 14]
> $f$ is the sigmoid and $g(x)=f(2x)$. What is $g'(x)$ at the point where $g(x)=0.5$?
> (a) $0.25$  (b) $0.5$  (c) $1$  (d) $2$

> [twin 14]
> $f$ is the sigmoid and $g(x)=f(3x)$. What is $g'(x)$ at the point where $g(x)=0.4$?
> (a) $0.24$  (b) $0.4$  (c) $1.2$  (d) $0.72$
> Answer: **(d)** Inner slope 3, and $3\cdot0.4\cdot0.6=0.72$.

```python
# Compare a measured slope with height x (1 - height). Change x and run it again.
from math import exp

def f(x):
    return 1 / (1 + exp(-x))

h = 0.000001
for x in [-2.2, -0.405, 0.0, 0.405, 2.2]:
    measured = (f(x + h) - f(x - h)) / (2 * h)
    rule = f(x) * (1 - f(x))
    print(x, " height", round(f(x), 3), " slope", round(measured, 4), round(rule, 4))
```

#### Check answers · The sigmoid and its slope

7. **(d)** $u=2$, so $-\tfrac1{2^2}\cdot1=-\tfrac14$.
8. **(a)** $e^0=1$, so $f(0)=\tfrac1{1+1}=\tfrac12$.
9. **(b)** $0.2\cdot(1-0.2)=0.16$.

## Practice

1. [NAT] Let $f(x)=\dfrac{1}{1+e^{-x}}$. The value of the second derivative $f''(x)$ at the point where $f(x)=0.3$ is ______ (rounded off to three decimal places).
   Answer: 0.084 (0.0835 to 0.0845)
   Solution: **First derivative.** $f'=f(1-f)=f-f^2$. **Second derivative.** By the chain rule $f^2$ has the slope $2f\cdot f'$, so $f''=f'-2f f'=f'(1-2f)=f(1-f)(1-2f)$. **Height 0.3.** $0.3\cdot0.7\cdot0.4=\mathbf{0.084}$. Again $x$ is not needed.
1b. [NAT] Let $f(x)=\dfrac{1}{1+e^{-x}}$. The value of the second derivative $f''(x)$ at the point where $f(x)=0.2$ is ______ (rounded off to three decimal places).
   Answer: 0.096 (0.0955 to 0.0965)
   Solution: **Second derivative.** $f''=f(1-f)(1-2f)$, from $f'=f-f^2$ and the chain rule. **Height 0.2.** $0.2\cdot0.8\cdot0.6=\mathbf{0.096}$.
2. [NAT] Let $g(x)=2f(2x)-1$, where $f(x)=\dfrac{1}{1+e^{-x}}$. The value of $g'(x)$ at the point where $g(x)=0.6$ is ______ (rounded off to two decimal places).
   Answer: 0.64 (0.635 to 0.645)
   Solution: **Inner height.** $2f-1=0.6$ gives $f=0.8$. **Slope.** $g'=2\cdot2\cdot f(1-f)=4\cdot0.8\cdot0.2=\mathbf{0.64}$. The first 2 stands in front of $f$, the second is the inner slope of $2x$. This $g$ is the function $\tanh x$, and $g'=1-g^2$ gives the same number: $1-0.36$.
2b. [NAT] Let $g(x)=2f(2x)-1$, where $f(x)=\dfrac{1}{1+e^{-x}}$. The value of $g'(x)$ at the point where $g(x)=0.8$ is ______ (rounded off to two decimal places).
   Answer: 0.36 (0.355 to 0.365)
   Solution: **Inner height.** $2f-1=0.8$ gives $f=0.9$. **Slope.** $g'=4f(1-f)=4\cdot0.9\cdot0.1=\mathbf{0.36}$. Check: $1-g^2=1-0.64$.
3. [MSQ] Let $f(x)=\dfrac{1}{1+e^{-x}}$. Which of the following statements is/are correct?
   (A) $f(-x)=1-f(x)$ for all $x$
   (B) $f'(-x)=f'(x)$ for all $x$
   (C) $f'(x)=f(x)\,(1+f(x))$ for all $x$
   (D) $f'(x)=0.25$ for exactly one $x$
   Answer: A, B, D
   Solution: **Symmetry.** $1-f(x)=\dfrac{e^{-x}}{1+e^{-x}}=\dfrac{1}{e^{x}+1}=f(-x)$: (A) is true. **Slope.** $f'=f(1-f)$, so (C) is false. When $x$ changes its sign, the two factors change places: (B) is true. **Largest slope.** $f(1-f)=0.25$ only for $f=\tfrac12$, and $f$ always rises, so it has this height once, at $x=0$: (D) is true. Answer **(A), (B), (D)**.
3b. [MSQ] Let $f(x)=\dfrac{1}{1+e^{-x}}$. Which of the following statements is/are correct?
   (A) $f'(-x)=-f'(x)$ for all $x$
   (B) $f'(x)=0.24$ for exactly two values of $x$
   (C) $f'(\ln4)=0.16$
   (D) $f(x)+f(-x)=0$ for all $x$
   Answer: B, C
   Solution: **Symmetry.** $f(x)+f(-x)=1$, so (D) is false. The slope is the same at $x$ and $-x$ and it is positive, so (A) is false. **Slope 0.24.** $f(1-f)=0.24$ gives $f=0.4$ or $f=0.6$. Each height is reached once: (B) is true. **At $\ln4$.** $f=\dfrac{1}{1+\tfrac14}=0.8$ and $0.8\cdot0.2=0.16$: (C) is true. Answer **(B), (C)**.
4. [MCQ] Let $f(x)=\dfrac{1}{1+e^{-x}}$ and $L(x)=\ln\left(1+e^{-x}\right)$. What is $L'(x)$ at the point where $f(x)=0.8$?
   (A) $0.16$
   (B) $-0.2$
   (C) $-0.8$
   (D) $0.2$
   Answer: B
   Solution: **Two steps.** $L=\ln u$ with $u=1+e^{-x}$. **Chain rule.** $L'=\dfrac{1}{u}\cdot(-e^{-x})=-\dfrac{e^{-x}}{1+e^{-x}}=-(1-f)$. **Height 0.8.** $-(1-0.8)=-0.2$. Answer **(B)**. The value 0.16 is the slope of $f$, not of $L$.
4b. [MCQ] Let $f(x)=\dfrac{1}{1+e^{-x}}$ and $M(x)=\ln\left(1+e^{x}\right)$. What is $M'(x)$ at the point where $f(x)=0.7$?
   (A) $0.21$
   (B) $0.3$
   (C) $0.7$
   (D) $-0.3$
   Answer: C
   Solution: **Two steps.** $M=\ln u$ with $u=1+e^{x}$. **Chain rule.** $M'=\dfrac{e^{x}}{1+e^{x}}$. Divide above and below by $e^x$: $M'=\dfrac{1}{e^{-x}+1}=f$. **Height 0.7.** The slope is 0.7. Answer **(C)**.

#### Check answers · Read everything from the height

10. **(c)** $1-0.3=0.7$.
11. **(d)** $0.1\cdot0.9=0.9\cdot0.1$.
12. **(a), (c)** $f(1-f)$ is largest for equal parts, with the value $\tfrac14$, not 1. It is always positive, because $f$ stays strictly between 0 and 1.
13. **(a)** $\dfrac{0.8}{0.2}=4$, so $x=\ln4$.
14. **(b)** Inner slope 2, and $2\cdot0.5\cdot0.5=0.5$.
