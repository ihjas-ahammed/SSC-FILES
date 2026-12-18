# Which combinations stay smooth at c

## Previous-year question

Consider two functions $f:\mathbb{R}\to\mathbb{R}$ and $g:\mathbb{R}\to(1,\infty)$. Both functions are differentiable at a point $c$. Which of the following functions is/are **ALWAYS** differentiable at $c$? The symbol $\cdot$ denotes product and the symbol $\circ$ denotes composition of functions.

- (A) $f\pm g$
- (B) $f\cdot g$
- (C) $\dfrac{f}{g}$
- (D) $f\circ g+g\circ f$

## Reading

### What the question promises about f and g

A **function** $f$ gives exactly one output $f(x)$ for each input $x$ of its domain. The arrow notation tells where inputs come from and where outputs go:

$$f:\ \underbrace{\mathbb{R}}_{\text{inputs}}\ \to\ \underbrace{\mathbb{R}}_{\text{outputs lie here}}$$

The set after the arrow is the **codomain**: ==every output of the function lies in it.== $\mathbb{R}$ is the set of real numbers. The interval $(1,\infty)$ is the set of all numbers **greater than 1** (round brackets: 1 itself is left out, and $\infty$ only means "no upper end").

![A machine that drops its gold output balls only into a tray raised high above a floor line.](assets/term-cues/codomain.jpg)

So $h:\mathbb{R}\to(1,\infty)$ promises $h(x)>1$ for **every** input $x$. In particular $h(x)$ is never 0.

> [check 1]
> $k:\mathbb{R}\to(2,\infty)$. Which value can $k(5)$ take?
> (a) 2  (b) 2.01  (c) 0  (d) −3

> [check 2]
> $m:\mathbb{R}\to(0,\infty)$. Which statement is always true?
> (a) $m(x)\ne0$ for every $x$  (b) $m(x)>1$ for every $x$  (c) $m(0)=0$ at the origin  (d) $m(x)<0$ for some $x$

**Differentiable at a point.** The **derivative** of $f$ at $c$ is the slope of the tangent line there:

$$f'(c)=\lim_{h\to0}\frac{f(c+h)-f(c)}{h}. \tag{1}$$

If this limit exists, $f$ is **differentiable at $c$**. Two facts from Day 2 come back: ==differentiable at $c$ implies continuous at $c$==, and a corner (two different one-sided slopes) is not differentiable.

![A smooth curve with a straight ruler touching it at exactly one point, along the curve's direction there.](assets/term-cues/differentiable.jpg)

!!"Differentiable at $c$" is a promise about the point $c$ only.!! It says nothing about other points. The function $u(x)=|x-3|$ is differentiable at $1$ (near 1 it is the line $3-x$, slope $-1$) but not at $3$ (a corner).

> [check 3]
> $u(x)=|x-3|$. At which point is $u$ **not** differentiable?
> (a) $x=0$  (b) $x=1$  (c) $x=3$  (d) $x=-3$

> [check 4]
> $p$ is differentiable at $x=2$. What do we know about $p$ at $x=5$?
> (a) it is differentiable there  (b) it is continuous there  (c) it is zero there  (d) nothing at all

**Four ways to combine two functions.** For functions $f$ and $g$, at each $x$:

| new function | its value at $x$ | name |
| --- | --- | --- |
| $f\pm g$ | $f(x)\pm g(x)$ | sum, difference |
| $f\cdot g$ | $f(x)\,g(x)$ | product |
| $\dfrac fg$ | $\dfrac{f(x)}{g(x)}$, only where $g(x)\ne0$ | quotient |
| $f\circ g$ | $f\bigl(g(x)\bigr)$ | composite |

The **composite function** $f\circ g$ ("$f$ composed with $g$") uses the output of $g$ as the input of $f$: ==first find $g(x)$, then find $f(g(x))$.== The order matters: $g\circ f$ means $g(f(x))$, and the two are usually different.

![Two machines in a line: a ball goes into the first, comes out changed, and goes straight into the second.](assets/term-cues/composite-function.jpg)

> [check 5]
> $f(x)=2x$ and $g(x)=x+1$. What is $(f\circ g)(3)$?
> (a) 7  (b) 8  (c) 6  (d) 4

> [check 6]
> For the same $f(x)=2x$ and $g(x)=x+1$, what is $(g\circ f)(3)$?
> (a) 7  (b) 8  (c) 6  (d) 4

> [check 7]
> In $(f\circ g)(c)$, at which input is $f$ used?
> (a) at $c$  (b) at $g(c)$  (c) at $f(c)$  (d) at $0$

### Sums, products and quotients keep the promise

Thomas proves one rule for each combination. Each rule says: if the parts are differentiable at $c$, the combination is differentiable at $c$, and it gives the derivative.

The **Sum Rule**: if $u$ and $v$ are differentiable at $c$, then $u+v$ is differentiable at $c$ and $(u+v)'(c)=u'(c)+v'(c)$. With $v$ replaced by $-v$ the same holds for the difference $u-v$.

![Two smooth curves stacked on each other add up to one taller smooth curve.](assets/term-cues/sum-rule.jpg)

> [look] The Sum Rule from equation (1)
> $$\begin{aligned}&\frac{(u+v)(c+h)-(u+v)(c)}{h} &&\text{difference quotient}\\ &=\frac{u(c+h)-u(c)}{h}+\frac{v(c+h)-v(c)}{h} &&\text{regroup the four terms}\\ &\to u'(c)+v'(c)\ \text{ as }h\to0 &&\text{each part has a limit}\end{aligned}$$

> [check 8]
> $u'(1)=4$ and $v'(1)=-1$. What is $(u-v)'(1)$?
> (a) 3  (b) 5  (c) −5  (d) −4

The **Product Rule**: if $u$ and $v$ are differentiable at $c$, then $uv$ is differentiable at $c$ and

$$(uv)'(c)=u(c)\,v'(c)+v(c)\,u'(c). \tag{2}$$

![A rectangle whose width and height both grow a little; the added strips along the top and the right edge are coloured.](assets/term-cues/product-rule.jpg)

> [look] Why the Product Rule holds
> $$\begin{aligned}&\frac{u(c+h)v(c+h)-u(c)v(c)}{h} &&\text{difference quotient}\\ &=u(c+h)\frac{v(c+h)-v(c)}{h}+v(c)\frac{u(c+h)-u(c)}{h} &&\text{add and subtract }u(c+h)v(c)\\ &\to u(c)\,v'(c)+v(c)\,u'(c) &&u\text{ continuous at }c\end{aligned}$$
> The last step needs $u(c+h)\to u(c)$. It holds because differentiable at $c$ implies continuous at $c$.

> [check 9]
> $u(0)=5$, $u'(0)=-3$, $v(0)=-1$, $v'(0)=2$. What is $(uv)'(0)$?
> (a) 13  (b) 7  (c) −6  (d) −13

The **Quotient Rule**: if $u$ and $v$ are differentiable at $c$ **and $v(c)\ne0$**, then $\dfrac uv$ is differentiable at $c$ and

$$\Bigl(\frac uv\Bigr)'(c)=\frac{v(c)\,u'(c)-u(c)\,v'(c)}{v(c)^{2}}. \tag{3}$$

![A pillar that stands on a raised platform, lifted above a floor line, so the pillar never touches the floor.](assets/term-cues/quotient-rule.jpg)

!!The extra condition is the bottom.!! If $v(c)=0$, the quotient is not even defined at $c$. A codomain such as $(1,\infty)$ makes this condition automatic: the bottom is always above 1.

![A slender pillar holds up a slab; it stands on a tall platform that lifts it well above the floor line.](assets/teach-raised-floor.jpg)

> [check 10]
> $u$ and $v$ are differentiable at $c$. In which case is $\dfrac uv$ **sure** to be differentiable at $c$?
> (a) when $v(c)=0$  (b) when $u(c)=0$  (c) when $v(c)=5$  (d) when $u'(c)=0$

> [check 11]
> $u(0)=5$, $u'(0)=-3$, $v(0)=-1$, $v'(0)=2$. What is $\bigl(\tfrac uv\bigr)'(0)$?
> (a) 7  (b) −7  (c) 13  (d) −13

> [card] Combinations that are differentiable at c (u and v differentiable at c)
> 1. **Sum and difference: always.** $(u\pm v)'=u'\pm v'$. Example: $u'(1)=4,\ v'(1)=-1$ give $(u-v)'(1)=5$.
> 2. **Constant multiple: always.** $(ku)'=k\,u'$. Example: $(3x^{2})'=6x$.
> 3. **Product: always.** $(uv)'=uv'+vu'$. Example: $u(0)=5,\,u'(0)=-3,\,v(0)=-1,\,v'(0)=2$ give $(uv)'(0)=13$.
> 4. **Quotient: when $v(c)\ne0$.** $(u/v)'=(vu'-uv')/v^{2}$. Example: the same numbers give $(u/v)'(0)=-7$.

#### Check answers · What the question promises about f and g

1. **(b)** Every output is greater than 2; only 2.01 is.
2. **(a)** All outputs are positive, so none is 0.
3. **(c)** $|x-3|$ has a corner at $x=3$.
4. **(d)** Differentiability at 2 is a fact about the point 2 only.
5. **(b)** $g(3)=4$, then $f(4)=8$.
6. **(a)** $f(3)=6$, then $g(6)=7$.
7. **(b)** $f$ receives the output of $g$, so it is used at $g(c)$.

### Composition needs f at the right point

For a composite, Thomas gives the **Chain Rule**: ==if $g$ is differentiable at $c$ and $f$ is differentiable at the point $g(c)$, then $f\circ g$ is differentiable at $c$==, and

$$(f\circ g)'(c)=f'\bigl(g(c)\bigr)\cdot g'(c). \tag{4}$$

![A chain of three gears turning together: the first drives the middle, which drives the last.](assets/term-cues/chain-rule.jpg)

!!Read the point at which $f$ must be smooth.!! The Chain Rule needs $f$ at $g(c)$, **not** at $c$. If we only know that $f$ is differentiable at $c$, and $g(c)\ne c$, the Chain Rule says nothing.

![Two machines on a bench joined by a chute: the output of the first machine is the input of the second.](assets/teach-machines.jpg)

> [check 12]
> $q(x)=x^{2}$ and $w(x)=3x+1$. What is $(q\circ w)'(1)$, by equation (4)?
> (a) 6  (b) 12  (c) 24  (d) 8

> [check 13]
> To use the Chain Rule for $f\circ g$ at $c=2$ with $g(2)=7$, where must $f$ be differentiable?
> (a) at 2  (b) at 7  (c) at 9  (d) at 5

**When the condition fails.** A rule that has a condition does not say the opposite when the condition fails: it is silent. To show that a statement "is not *always* true", one example where it is false is enough. Such an example is a **counterexample**.

![A row of white swans with one black swan in the middle: one exception is enough.](assets/term-cues/counterexample.jpg)

A statement about functions is **always** true when it holds for *every* choice of functions that meet the given conditions. "Always" in a question means: if you can build one pair of functions that meets the conditions and breaks the statement, the answer is "not always".

![A closed padlock beside a shield with a green tick: a promise that holds every time.](assets/term-cues/always.jpg)

> [see] f differentiable at c, g differentiable at c, yet f∘g is not
> Take $c=1$, $u(x)=|x-3|$ and $v(x)=x+2$.
>
> - $v$ is differentiable at 1 (a line, slope 1), and $v(1)=3$.
> - $u$ is differentiable at 1 (slope $-1$ there), but **not at 3**.
> - $(u\circ v)(x)=|x+2-3|=|x-1|$, which has a corner at $x=1$.
>
> So $u\circ v$ is not differentiable at $c=1$. The Chain Rule did not apply, because $u$ is not differentiable at $v(1)=3$.

![Graph of u∘v(x) = |x − 1|: two straight edges meet in a corner at (1, 0), slope −1 on the left and +1 on the right.](assets/setup-corner.png)

> [check 14]
> In the box above, which value decides whether $u\circ v$ is differentiable at 1?
> (a) $u$ at $1$  (b) $u$ at $v(1)=3$  (c) $v$ at $3$  (d) $u\circ v$ at $0$

> [check 15]
> $u(x)=|x|$, $v(x)=x-2$ and $c=2$. Is $u$ differentiable at $c$, and is $u\circ v$ differentiable at $c$?
> (a) yes and yes  (b) yes and no  (c) no and yes  (d) no and no

**A smooth part cannot hide a corner.** Suppose $S=P+Q$ where $P$ is differentiable at $c$ but $Q$ is not. Then $S$ is not differentiable at $c$:

> [look] Smooth plus corner is a corner
> $$\begin{aligned}&S=P+Q,\ P\text{ differentiable at }c &&\text{given}\\ &\text{suppose }S\text{ differentiable at }c &&\text{assume the opposite}\\ &Q=S-P &&\text{rearrange}\\ &Q\text{ differentiable at }c &&\text{difference rule}\end{aligned}$$
> This contradicts "$Q$ is not differentiable at $c$". So $S$ is not differentiable at $c$.

!!But two corners can cancel.!! $|x|+(-|x|)=0$ is differentiable everywhere. So when **both** parts may fail, nothing is sure; you must test the sum itself.

> [check 16]
> $P(x)=x^{2}$ and $Q(x)=|x|$. Is $P+Q$ differentiable at 0?
> (a) yes, $P$ is smooth  (b) no, smooth plus corner  (c) yes, corners cancel  (d) no, $P$ has a corner

> [check 17]
> $A(x)=|x|$ and $B(x)=2x-|x|$. Is $A+B$ differentiable at 0?
> (a) yes, the sum is $2x$  (b) no, $A$ has a corner  (c) no, $B$ has a corner  (d) no, two corners add

> [check 18]
> "If $u$ and $v$ are differentiable at $c$, then $u\circ v$ is differentiable at $c$." Which reply is correct?
> (a) always true, by the Chain Rule  (b) not always, see $|x-3|$ and $x+2$  (c) always true, if $v(c)>1$  (d) never true, compositions fail

> [card] Is the combination ALWAYS differentiable at c?
> 1. **Sum, difference, product: yes.** The rules need only $u$, $v$ differentiable at $c$. Example: $x^{2}+|x-3|$ at $c=1$.
> 2. **Quotient: yes when the bottom is not 0 at $c$.** A codomain above 0 makes this sure. Example: $u/v$ with $v:\mathbb{R}\to(1,\infty)$.
> 3. **Composite $f\circ g$: only if $f$ is smooth at $g(c)$.** Knowing $f$ at $c$ is not enough. Example: $|x-3|\circ(x+2)$ at $c=1$ has a corner.
> 4. **To say "not always", give one counterexample.** Check that it meets every condition of the question. Example: $u$, $v$ above are both differentiable at 1.

#### Check answers · Sums, products and quotients keep the promise

8. **(b)** $(u-v)'(1)=4-(-1)=5$.
9. **(a)** $u(0)v'(0)+v(0)u'(0)=5\cdot2+(-1)(-3)=10+3=13$.
10. **(c)** The Quotient Rule needs only $v(c)\ne0$.
11. **(b)** $\dfrac{v(0)u'(0)-u(0)v'(0)}{v(0)^{2}}=\dfrac{(-1)(-3)-5\cdot2}{1}=3-10=-7$.

## Practice

> [card] Is the combination ALWAYS differentiable at c?
> 1. **Sum, difference, product: yes.** Example: $x^{2}+|x-3|$ at $c=1$.
> 2. **Quotient: yes when the bottom is not 0 at $c$.** Example: $u/v$ with $v:\mathbb{R}\to(1,\infty)$.
> 3. **Composite $f\circ g$: only if $f$ is smooth at $g(c)$.** Example: $|x-3|\circ(x+2)$ at $c=1$.
> 4. **To say "not always", give one counterexample.** Example: check every condition of the question.

1. Suppose $u$ and $v$ are differentiable at $x=1$, with $u(1)=2$, $u'(1)=0$, $v(1)=5$, $v'(1)=-1$. Find the derivative at $x=1$ of:
   a) $uv$
   b) $\dfrac uv$
   c) $\dfrac vu$
   d) $7v-2u$
2. The table gives values of $f$, $g$ and their derivatives:
   | $x$ | $f(x)$ | $g(x)$ | $f'(x)$ | $g'(x)$ |
   | --- | --- | --- | --- | --- |
   | 2 | 8 | 2 | 1/3 | −3 |
   | 3 | 3 | −4 | 2π | 5 |
   a) Find the derivative of $f(g(x))$ at $x=2$.
   b) Find the derivative of $g(f(x))$ at $x=3$.
   c) Find the derivative of $f(x)\,g(x)$ at $x=3$.
3. $p:\mathbb{R}\to\mathbb{R}$ and $q:\mathbb{R}\to\mathbb{R}$ are differentiable at $c=0$, and $q(0)=0$. Say **always** or **not always** for each, with a reason or a counterexample.
   a) $p-3q$ is differentiable at 0.
   b) $\dfrac pq$ is differentiable at 0.
   c) $p\cdot q$ is differentiable at 0.
4. Let $a(x)=|x-4|$ and $b(x)=x^{2}+3$, and let $c=1$.
   a) Show that $a$ and $b$ are both differentiable at $c=1$, and find $b(1)$.
   b) Write $(a\circ b)(x)$ and $(b\circ a)(x)$ as formulas valid near $x=1$.
   c) Is $a\circ b$ differentiable at 1? Is $b\circ a$? Is $a\circ b+b\circ a$? Give a reason for each.

#### Check answers · Composition needs f at the right point

12. **(c)** $w(1)=4$, $q'(4)=8$, $w'(1)=3$, so $8\cdot3=24$.
13. **(b)** $f$ must be differentiable at $g(2)=7$.
14. **(b)** The Chain Rule needs $u$ smooth at $v(1)=3$, and $u$ has its corner there.
15. **(b)** $|x|$ is smooth at 2, but $u\circ v=|x-2|$ has its corner at 2.
16. **(b)** $x^{2}$ is smooth and $|x|$ has a corner at 0, so the sum has a corner.
17. **(a)** $|x|+2x-|x|=2x$, a line. Here both parts have corners, and they cancel.
18. **(b)** $u$ must be differentiable at $v(c)$, which is not given; the box gives a pair that fails.
