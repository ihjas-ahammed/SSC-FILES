# Rewrite the difference, then let t grow

## Previous-year question

$$\lim_{t\to+\infty}\sqrt{t^{2}+t}-t\;=\;\underline{\hspace{28mm}}$$

(Round off to one decimal place)

## Reading

### What a limit means

Sometimes we cannot put a number into a formula, because the formula then divides by zero. We can still ask how the values of the formula behave near that number.

The formula $f(x)=\dfrac{x^{2}-1}{x-1}$ has no value at $x=1$. Near $x=1$ its values are easy to find:

| $x$ | 0.9 | 0.99 | 0.999 | 1.001 | 1.01 | 1.1 |
| --- | --- | --- | --- | --- | --- | --- |
| $f(x)$ | 1.9 | 1.99 | 1.999 | 2.001 | 2.01 | 2.1 |

The values come as near to 2 as we like when $x$ comes near enough to 1. Suppose that $f(x)$ is defined for all $x$ near $c$, but possibly not at $c$. If $f(x)$ comes **as near to a number $L$ as we like** for all $x$ sufficiently near $c$ (but not equal to $c$), then $L$ is the **limit** of $f(x)$ as $x$ approaches $c$. We write $\lim_{x\to c}f(x)=L$. The value of $f$ at $c$ itself does not count.

![An arrow of dots moves along a track toward a marked post and gets nearer and nearer without landing on it.](assets/term-cues/limit.jpg)

> [check 1]
> A function $g$ has these values: $g(2.9)=5.9$, $g(2.99)=5.99$, $g(3.01)=6.01$, $g(3.1)=6.1$. What is $\lim_{x\to3}g(x)$?
> (a) 3  (b) 5.9  (c) 6  (d) no limit

==Factor, cancel, then substitute.== For $x\neq1$ the top of $f$ has the factor $x-1$, and the factor cancels.

> [look] Why the values of $f$ approach 2
> $$\begin{aligned}\frac{x^{2}-1}{x-1}&=\frac{(x-1)(x+1)}{x-1} &&\text{factor the top}\\ &=x+1 &&\text{cancel, as }x\neq1\\ &\to 1+1=2 &&\text{let }x\to1\end{aligned}$$

> [check 2]
> What is $\lim_{x\to2}\dfrac{x^{2}-4}{x-2}$?
> (a) 0  (b) 2  (c) 4  (d) no limit

### Limits at infinity

A limit can also ask what happens when $x$ becomes **larger than any number**. The values of $\dfrac1x$ are $0.1$ at $x=10$, $0.01$ at $x=100$ and $0.001$ at $x=1000$. They come as near to 0 as we like.

![A runner on an endless track comes closer and closer to a level fence beside the track but never touches it.](assets/teach-approach.jpg)

We say that $f(x)$ has the **limit at infinity** $L$, and write $\lim_{x\to\infty}f(x)=L$, if $f(x)$ comes as near to $L$ as we like for all sufficiently large $x$. Two basic facts are $\lim_{x\to\infty}\dfrac1x=0$ and $\lim_{x\to\infty}k=k$ for a constant $k$.

![A path runs to the right toward the far horizon, and a marker on the path gets closer and closer to a level line.](assets/term-cues/limit-at-infinity.jpg)

> [check 3]
> What is $\lim_{x\to\infty}\dfrac{5}{x^{2}}$?
> (a) 5  (b) 0  (c) $\infty$  (d) $\tfrac15$

### Limit laws: split a hard limit into easy parts

The **limit laws** let us find the limit of a combination from the limits of its parts. Suppose $\lim f(x)=L$ and $\lim g(x)=M$, where $L$ and $M$ are numbers and $x\to c$, $x\to\infty$ or $x\to-\infty$. Then:

| Rule | Limit | Condition |
| --- | --- | --- |
| Sum | $\lim\,(f+g)=L+M$ | |
| Difference | $\lim\,(f-g)=L-M$ | |
| Constant multiple | $\lim\,kf=kL$ | |
| Product | $\lim\,fg=LM$ | |
| Quotient | $\lim\,\dfrac fg=\dfrac LM$ | $M\neq0$ |
| Root | $\lim\sqrt[n]{f}=\sqrt[n]{L}$ | $L\ge0$ if $n$ is even |

In words, the limit of a sum is the sum of the limits, and so on for each rule. For example, $\lim_{x\to\infty}\left(5+\dfrac1x\right)=5+0=5$ by the sum rule.

![Two gears combine into one machine, and each gear shows its own small dial reading.](assets/term-cues/limit-laws.jpg)

> [check 4]
> What is $\lim_{x\to\infty}\left(3-\dfrac2x\right)\left(1+\dfrac1x\right)$?
> (a) 3  (b) 1  (c) $-2$  (d) 0

> [check 5]
> What is $\lim_{x\to\infty}\sqrt{4+\dfrac1x}$?
> (a) 4  (b) 2  (c) 0  (d) $\infty$

!!The laws need numbers.!! Each rule starts from limits $L$ and $M$ that are numbers. If a part grows without bound, the rule cannot start.

### Divide by the highest power

A **rational function** is a quotient of two polynomials, for example $\dfrac{5x^{2}+8x-3}{3x^{2}+2}$. As $x\to\infty$, the top and the bottom both grow without bound, so the quotient rule cannot start.

![A fraction bar made of two stacks of blocks, one stack above and one below.](assets/term-cues/rational-function.jpg)

==Divide the top and the bottom by the highest power of $x$ in the bottom.== Each term of the form $\dfrac{k}{x^{m}}$ with $m\ge1$ then goes to 0, and the limit laws can start.

> [look] Divide by $x^{2}$, the highest power in the bottom
> $$\begin{aligned}\frac{5x^{2}+8x-3}{3x^{2}+2}&=\frac{5+\frac8x-\frac3{x^{2}}}{3+\frac2{x^{2}}} &&\text{divide every term by }x^{2}\\ &\to\frac{5+0-0}{3+0} &&\tfrac{k}{x^{m}}\to0\\ &=\frac53 &&\text{quotient rule}\end{aligned}$$

> [check 6]
> What is $\lim_{x\to\infty}\dfrac{4x+1}{2x-7}$?
> (a) 4  (b) 2  (c) $-\tfrac17$  (d) 0

> [check 7]
> What is $\lim_{x\to\infty}\dfrac{x+5}{x^{2}+1}$?
> (a) 1  (b) 5  (c) 0  (d) $\infty$

The highest power sets the size. At $x=1000$, $x^{2}=1\,000\,000$ but $8x=8000$, so the $x^{2}$ terms decide the value of the quotient.

### When the laws cannot start: indeterminate forms

Look at three differences. In each one, both parts grow without bound as $t\to\infty$:

| Difference | Rewritten | Limit |
| --- | --- | --- |
| $(t+5)-t$ | $5$ | $5$ |
| $t^{2}-t$ | $t(t-1)$ | $\infty$ |
| $\left(t+\frac1t\right)-t$ | $\frac1t$ | $0$ |

The three differences all have the shape "$\infty-\infty$", but the limits are 5, $\infty$ and 0. So the shape alone does not give the limit. An **indeterminate form** is a shape such as $\frac00$, $\frac\infty\infty$ or $\infty-\infty$ that the limit laws cannot evaluate, because the same shape can give different limits. ==Rewrite the formula first==, then use the laws.

==Form 1: $\frac00$.== The top and the bottom both go to 0.

![Two tiny weights shrink toward nothing on both sides of a fraction bar.](assets/term-cues/zero-over-zero.jpg)

> [check 8]
> Which limit starts with the form $\frac00$?
> (a) $\lim_{x\to3}\dfrac{x^{2}-9}{x-3}$  (b) $\lim_{x\to3}\dfrac{x+3}{x-1}$  (c) $\lim_{x\to0}\dfrac{5}{x+1}$  (d) $\lim_{x\to1}(x+4)$

==Form 2: $\frac\infty\infty$.== The top and the bottom both grow without bound.

![Two towers grow without end, one above and one below a fraction bar.](assets/term-cues/infinity-over-infinity.jpg)

> [check 9]
> What is $\lim_{x\to\infty}\dfrac{2x^{2}}{x^{2}+1}$?
> (a) 1  (b) 2  (c) 0  (d) $\infty$

==Form 3: $\infty-\infty$.== Two parts grow without bound and one is taken from the other.

![Two very tall towers of almost the same height stand side by side, with a small gap between their tops.](assets/term-cues/infinity-minus-infinity.jpg)

> [check 10]
> What is $\lim_{t\to\infty}\bigl((2t+3)-2t\bigr)$?
> (a) 0  (b) 3  (c) $\infty$  (d) 2

![Two very tall towers whose heights differ by a small, fixed gap at the top.](assets/teach-towers.jpg)

!!Watch out.!! "$\infty-\infty=0$" is false. Infinity is not a number, so the difference rule does not apply. Two huge numbers can differ by 0, by 3 or by a huge amount.

### Multiply by the conjugate

The **conjugate** of $\sqrt a-b$ is $\sqrt a+b$: the same two terms with the sign between them changed. Their product has no square root left in it.

![Two matching puzzle pieces, one with a dent and one with a bump, join into a smooth flat bar.](assets/term-cues/conjugate.jpg)

> [look] The product of a conjugate pair
> $$\begin{aligned}(\sqrt a-b)(\sqrt a+b)&=(\sqrt a)^{2}+b\sqrt a-b\sqrt a-b^{2} &&\text{multiply out}\\ &=a-b^{2} &&\text{middle terms cancel}\end{aligned}$$

> [check 11]
> What is the conjugate of $\sqrt{x+9}-3$?
> (a) $\sqrt{x+9}+3$  (b) $3-\sqrt{x+9}$  (c) $\sqrt{x-9}-3$  (d) $x+6$

> [check 12]
> What is $\bigl(\sqrt{x+9}-3\bigr)\bigl(\sqrt{x+9}+3\bigr)$?
> (a) $x$  (b) $x+6$  (c) $x+18$  (d) $x-9$

To **rationalize** the top of a fraction, multiply the top and the bottom by the conjugate of the top. The value does not change, because we multiply by $\dfrac{\text{conjugate}}{\text{conjugate}}=1$ (where the conjugate is not zero). The square root leaves the top, and a common factor can appear.

![Water poured from a tangled glass tube into a straight measuring jar shows the same amount at a level that is easy to read.](assets/term-cues/rationalize.jpg)

Let $u(x)=\dfrac{\sqrt{x^{2}+100}-10}{x^{2}}$. At $x=0$ it has the form $\frac00$. A calculator gives about $0.05$ for $x$ near 0.01, but it gives $0$ for $x=0.0001$, because it cannot keep enough digits. Only algebra settles the limit.

> [check 13]
> Multiply the top and the bottom of $u(x)$ by $\sqrt{x^{2}+100}+10$. What is the new top?
> (a) $x^{2}$  (b) $x^{2}+100$  (c) $x^{2}+200$  (d) $100$

> [check 14]
> For $x\neq0$, $u(x)=\dfrac{1}{\sqrt{x^{2}+100}+10}$. What is $\lim_{x\to0}u(x)$?
> (a) $\tfrac1{10}$  (b) $\tfrac1{20}$  (c) 0  (d) $\tfrac1{100}$

### Rationalize, then let t grow

Let $h(t)=\sqrt{t^{2}+6t}-t$ for $t>0$. Both parts grow without bound, so $h$ has the form $\infty-\infty$. The values suggest a limit:

| $t$ | 10 | 100 | 1000 | 10 000 |
| --- | --- | --- | --- | --- |
| $h(t)$ | 2.6491 | 2.9563 | 2.9955 | 2.9996 |

![The graph of h(t) rises toward the dashed line y = 3 and stays below it.](assets/setup-graph.png)

A line $y=b$ is a **horizontal asymptote** of the graph of $y=f(x)$ if $\lim_{x\to\infty}f(x)=b$ or $\lim_{x\to-\infty}f(x)=b$. The graph comes as near to the line as we like far out to the right or the left.

![A long road runs beside a straight rail fence and comes closer and closer to it far ahead.](assets/term-cues/horizontal-asymptote.jpg)

> [check 15]
> Multiply the top and the bottom of $h(t)=\dfrac{\sqrt{t^{2}+6t}-t}{1}$ by the conjugate. Which form do you get?
> (a) $\dfrac{6t}{\sqrt{t^{2}+6t}+t}$  (b) $\dfrac{6t}{\sqrt{t^{2}+6t}-t}$  (c) $\dfrac{t^{2}+6t}{t}$  (d) $\dfrac6t$

> [check 16]
> Divide the top and the bottom by $t$ (with $t>0$): $h(t)=\dfrac{6}{\sqrt{1+\frac6t}+1}$. What does $\sqrt{1+\frac6t}$ approach as $t\to\infty$?
> (a) 0  (b) 1  (c) 6  (d) $\infty$

> [check 17]
> So what is $\lim_{t\to\infty}h(t)$, the height of the asymptote?
> (a) 6  (b) 3  (c) 0  (d) $\infty$

Check 16 moves $t$ inside the root. This step needs $t>0$, because $t=\sqrt{t^{2}}$ only when $t$ is not negative.

> [look] Move $t$ under the root, for $t>0$
> $$\begin{aligned}\frac{\sqrt{t^{2}+6t}}{t}&=\frac{\sqrt{t^{2}+6t}}{\sqrt{t^{2}}} &&t=\sqrt{t^{2}}\text{ as }t>0\\ &=\sqrt{\frac{t^{2}+6t}{t^{2}}} &&\text{root of a quotient}\\ &=\sqrt{1+\frac6t} &&\text{divide each term}\end{aligned}$$

The **absolute value** $|t|$ is the distance of $t$ from 0: $|t|=t$ if $t\ge0$ and $|t|=-t$ if $t<0$. In general $\sqrt{t^{2}}=|t|$, not $t$. For example, $\sqrt{(-4)^{2}}=\sqrt{16}=4=|-4|$.

![Two arrows of the same length point left and right from a zero mark, and both show the same length.](assets/term-cues/absolute-value.jpg)

> [check 18]
> What is $\sqrt{(-5)^{2}}$?
> (a) $-5$  (b) 5  (c) 25  (d) $\pm5$

The table shows that $h(t)$ stays a little below 3. A square shows why. The area $t^{2}+6t$ is a square of side $t$ with two strips of size $t\times3$. Put the strips on two sides, and a square of side $t+3$ is complete except for a small $3\times3$ corner.

> [look] Why $\sqrt{t^{2}+6t}$ is just below $t+3$
> ![A square of side t with two strips of width 3 on its right and top; a dashed 3 by 3 corner completes a square of side t + 3.](assets/look-square.png)
> $$\begin{aligned}(t+3)^{2}&=t^{2}+6t+9 &&\text{the full square}\\ t^{2}+6t&=(t+3)^{2}-9 &&\text{corner missing}\\ \sqrt{t^{2}+6t}&<t+3 &&\text{so }h(t)<3\end{aligned}$$

When $t$ is large, the missing corner of area 9 is very small next to the whole square, so $h(t)$ comes as near to 3 as we like.

> [check 19]
> Change $6t$ to $10t$: $k(t)=\sqrt{t^{2}+10t}-t$. What is $\lim_{t\to\infty}k(t)$?
> (a) 10  (b) 5  (c) 0  (d) $\sqrt{10}$

## Check answers

1. **(c)** The values come near 6 from both sides. The value at 3 itself does not matter.
2. **(c)** $\dfrac{(x-2)(x+2)}{x-2}=x+2\to4$.
3. **(b)** $\dfrac5{x^{2}}=5\cdot\dfrac1x\cdot\dfrac1x\to5\cdot0\cdot0=0$.
4. **(a)** Product rule: $(3-0)(1+0)=3$.
5. **(b)** Root rule: $\sqrt{4+0}=2$.
6. **(b)** Divide by $x$: $\dfrac{4+\frac1x}{2-\frac7x}\to\dfrac42=2$.
7. **(c)** Divide by $x^{2}$: $\dfrac{\frac1x+\frac5{x^{2}}}{1+\frac1{x^{2}}}\to\dfrac01=0$.
8. **(a)** At $x=3$ the top is $9-9=0$ and the bottom is $3-3=0$.
9. **(b)** Divide by $x^{2}$: $\dfrac{2}{1+\frac1{x^{2}}}\to2$.
10. **(b)** The difference is exactly 3 for every $t$.
11. **(a)** Change the minus sign between the two terms to a plus sign.
12. **(a)** $(x+9)-3^{2}=x$.
13. **(a)** $(x^{2}+100)-10^{2}=x^{2}$.
14. **(b)** Cancel $x^{2}$, then substitute $x=0$: $\dfrac1{10+10}=\dfrac1{20}=0.05$.
15. **(a)** The top becomes $(t^{2}+6t)-t^{2}=6t$; the bottom is the conjugate $\sqrt{t^{2}+6t}+t$.
16. **(b)** $\dfrac6t\to0$, so $\sqrt{1+\frac6t}\to\sqrt1=1$.
17. **(b)** $\dfrac{6}{1+1}=3$, the height of the dashed line in the graph.
18. **(b)** $\sqrt{25}=5$. A square root is never negative.
19. **(b)** The conjugate gives $\dfrac{10t}{\sqrt{t^{2}+10t}+t}\to\dfrac{10}{1+1}=5$.

## Practice

1. Find $\lim_{x\to\infty}\left(\sqrt{x+9}-\sqrt{x+4}\right)$. (Hint: multiply and divide by the conjugate.)
2. Find $\lim_{x\to\infty}\left(\sqrt{9x^{2}-x}-3x\right)$.
3. Find $\lim_{x\to\infty}\left(\sqrt{x^{2}+3x}-\sqrt{x^{2}-2x}\right)$.
4. Let $f(t)=\sqrt{t^{2}+4t}-t$ for $t>0$. (a) Find $f(10)$, $f(100)$ and $f(1000)$ to three decimal places. (b) Guess $\lim_{t\to\infty}f(t)$. (c) Prove your guess with the conjugate. (d) Use $(t+2)^{2}$ to show that $f(t)$ stays below your limit for every $t>0$.
