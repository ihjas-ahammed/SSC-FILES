# Squeeze the gap to zero

## Previous-year question

Let $f:\mathbb{R}\to\mathbb{R}$ be such that

$$|f(x)-f(y)|\le(x-y)^{2}\quad\text{for all }x,y\in\mathbb{R}.$$

Then $f(1)-f(0)=$ __________ (Answer in integer)

## Reading

### Distance on the number line

The **absolute value** of a number $x$ is $|x|=x$ if $x\ge0$ and $|x|=-x$ if $x<0$. It is the distance from $x$ to 0 on the number line, so it is never negative. For example, $|3|=3$, $|0|=0$ and $|-5|=5$.

![A number line with a ruler laid from zero to a point on the left and the same ruler laid from zero to a point on the right; both rulers are the same length.](assets/term-cues/absolute-value.jpg)

> [check 1]
> What is $|-7|+|2|$?
> (a) $-5$  (b) 5  (c) 9  (d) $-9$

The **distance** between two numbers $x$ and $y$ on the number line is $|x-y|$. For example, the distance between 1 and 4 is $|1-4|=3$. The order does not matter: $|x-y|=|y-x|$.

![Two pins on a number line with a measuring tape stretched between them.](assets/term-cues/distance.jpg)

> [check 2]
> What is the distance between $-2$ and $5$?
> (a) 3  (b) 7  (c) $-7$  (d) 10

The **triangle inequality** says $|a+b|\le|a|+|b|$ for all numbers $a$ and $b$. If $a$ and $b$ have different signs, part of $b$ cancels part of $a$, and $|a+b|$ is smaller than $|a|+|b|$. Otherwise the two sides are equal. For example, $|-3+5|=2<|-3|+|5|=8$.

![Two walks: one walker goes forward and then back, and ends nearer the start than the total length walked; a second walker goes forward twice and ends at the full length.](assets/term-cues/triangle-inequality.jpg)

> [check 3]
> For $a=4$ and $b=-6$, which is true?
> (a) $|a+b|=|a|+|b|$  (b) $|a+b|<|a|+|b|$  (c) $|a+b|>|a|+|b|$

> [look] The triangle inequality for many terms
> $$\begin{aligned}|a+b+c|&\le|a+b|+|c| &&\text{two terms: }(a+b)\text{ and }c\\ &\le|a|+|b|+|c| &&\text{use it again on }a+b\end{aligned}$$

One step more each time gives $|a_1+a_2+\dots+a_n|\le|a_1|+|a_2|+\dots+|a_n|$: the size of a sum is at most the sum of the sizes.

Now one key fact. Suppose a number $d$ is not negative, and $d\le0.1$, $d\le0.01$, $d\le0.001$, and so on, below every small positive number that we choose. The only number that does this is 0.

==If $0\le d\le\varepsilon$ for every number $\varepsilon>0$, then $d=0$.== If $d$ were positive, the choice $\varepsilon=d/2$ would give $d\le d/2$, which is false for a positive $d$.

> [check 4]
> A number $d$ is not negative, and $d\le10^{-k}$ for every whole number $k\ge1$. What is $d$?
> (a) $10^{-1}$  (b) 0  (c) any number between 0 and 1  (d) it cannot be found

### Split one change into many small steps

A **partition** of the interval $[a,b]$ into $n$ equal parts uses the points $x_k=a+kh$ for $k=0,1,\dots,n$. The *step* $h=(b-a)/n$ is the width of each part. So $x_0=a$ and $x_n=b$.

![A long plank cut by evenly spaced saw marks into equal short pieces.](assets/term-cues/partition.jpg)

> [check 5]
> We split $[2,5]$ into $n=6$ equal parts. What are $h$ and $x_2$?
> (a) $h=0.5,\ x_2=3$  (b) $h=3,\ x_2=8$  (c) $h=0.5,\ x_2=2.5$  (d) $h=6,\ x_2=14$

**Sigma notation** writes a long sum in short form. $\sum_{k=1}^{n}a_k$ means $a_1+a_2+\dots+a_n$: put $k=1,2,\dots,n$ in turn and add the terms.

![A row of numbered building blocks slides along a track into one collecting box at the end.](assets/term-cues/sigma-notation.jpg)

> [check 6]
> What is $\sum_{k=1}^{4}k^{2}$?
> (a) 10  (b) 16  (c) 30  (d) 100

Look at the sum $(5-2)+(9-5)+(4-9)$. Each middle number comes in once with $+$ and once with $-$, so 5 and 9 cancel. Only $4-2=2$ is left.

A **telescoping sum** is a sum of differences in which each middle term cancels. Its value is the last term minus the first term. The name comes from a pocket telescope, whose sections slide into one another.

![A pocket telescope in three positions, fully out, half closed and fully closed, so the many sections slide into one short tube.](assets/term-cues/telescoping-sum.jpg)

> [look] A telescoping sum
> $$\begin{aligned}\sum_{k=1}^{n}(b_k-b_{k-1})&=(b_1-b_0)+(b_2-b_1)+\dots+(b_n-b_{n-1}) &&\text{write it out}\\ &=b_n-b_0 &&\text{middle terms cancel}\end{aligned}$$

> [check 7]
> What is $\sum_{k=1}^{50}\bigl(\sqrt{k}-\sqrt{k-1}\bigr)$?
> (a) 0  (b) $\sqrt{50}$  (c) 50  (d) $\sqrt{49}$

So the change of any function $g$ from $a$ to $b$ is the sum of its changes over the small steps of a partition:

$$g(b)-g(a)=\sum_{k=1}^{n}\bigl(g(x_k)-g(x_{k-1})\bigr). \tag{1}$$

![A number line with points x0 = 0, x1 = 1, x2 = 2, x3 = 3 and the values g = 1, 4, 2, 6 above them; three hop arrows show the changes +3, −2, +4 between neighbouring points.](assets/setup-hops.png)

The picture shows the values of a function $g$ at the four points of a partition of $[0,3]$.

> [check 8]
> For the function $g$ in this picture, what is the sum of the three hop changes?
> (a) 9  (b) 5  (c) 3  (d) 6

> [check 9]
> For the function $g$ in this picture, which hop has the largest absolute value?
> (a) the first hop, $+3$  (b) the second hop, $-2$  (c) the third hop, $+4$

#### Check answers · Distance on the number line

1. **(c)** $7+2=9$.
2. **(b)** $|-2-5|=|-7|=7$.
3. **(b)** $|4-6|=2$, but $|4|+|-6|=10$. The signs differ, so part cancels.
4. **(b)** It is at most every small positive number, so it is 0.

### Bound every small step

An **upper bound** of a quantity is a number that the quantity never exceeds. A good bound is a small one.

![A ball bounces up and down under a low ceiling and never goes higher than the ceiling.](assets/term-cues/upper-bound.jpg)

> [check 10]
> We know $|g(3)-g(1)|\le0.2$. Which statement must be true?
> (a) $g(3)-g(1)=0.2$  (b) $-0.2\le g(3)-g(1)\le0.2$  (c) $g(3)>g(1)$  (d) $g(3)-g(1)\ge0.2$

Suppose a function $g$ obeys a condition of the form

$$|g(x)-g(y)|\le C\,|x-y|^{p}\quad\text{for all }x,y, \tag{2}$$

where $C>0$ and $p>0$ are fixed numbers. Here $C$ is a scale factor and $p$ is the power of the distance. For one step of a partition, the distance is $h$, so the change in that step is at most $C\,h^{p}$. Equation (1) and the triangle inequality then bound the whole change.

> [look] Add the bounds of the n steps
> $$\begin{aligned}|g(b)-g(a)|&=\Bigl|\sum_{k=1}^{n}\bigl(g(x_k)-g(x_{k-1})\bigr)\Bigr| &&\text{equation (1)}\\ &\le\sum_{k=1}^{n}\bigl|g(x_k)-g(x_{k-1})\bigr| &&\text{triangle inequality}\\ &\le n\,C\,h^{p}=n\,C\Bigl(\frac{b-a}{n}\Bigr)^{p} &&\text{condition (2), }n\text{ steps}\\ &=\frac{C\,(b-a)^{p}}{n^{\,p-1}} &&\text{collect the powers of }n\end{aligned}$$

![A tall climb drawn twice: once as one big step, and once as many very small steps whose tiny rises together reach almost nothing.](assets/teach-staircase.jpg)

Here $a$ and $b$ are the ends of the interval, $n$ is the number of steps and $h=(b-a)/n$ is the step. The power $p-1$ on $n$ decides everything. A large $n$ makes each step short. When $p>1$, a short step changes $g$ by much less than its length, so many short steps can still give a tiny total.

![Bar chart of the bound against the number of steps n = 1 to 6: for power p = 2 the bars fall as 4, 2, 1.33, 1, 0.8, 0.67; for power p = 1 the bars stay at 2.](assets/look-bound-bars.png)

==When $p>1$, the bound shrinks as $n$ grows.== The step $h$ is small, and $h^{p}$ is much smaller than $h$ when $p>1$. So the $n$ small steps together still add up to little. When $p=1$, the bound is $C(b-a)$ for every $n$, and it does not shrink.

> [check 11]
> $g$ obeys $|g(x)-g(y)|\le3|x-y|^{2}$. Split $[0,2]$ into $n=4$ steps. What bound does the box give for $|g(2)-g(0)|$?
> (a) 12  (b) 3  (c) 0.75  (d) 48

> [check 12]
> $g$ obeys $|g(x)-g(y)|\le|x-y|^{3}$. Split $[1,3]$ into $n=10$ steps. What bound does the box give for $|g(3)-g(1)|$?
> (a) 0.8  (b) 0.08  (c) 8  (d) 0.008

![A straight line y = 5x on axes from 0 to 1, rising from 0 to 5.](assets/setup-line.png)

The function $g(x)=5x$ in the picture obeys $|g(x)-g(y)|=5|x-y|$, so condition (2) holds with $C=5$ and $p=1$.

> [check 13]
> For $g(x)=5x$ on $[0,1]$, what bound does the box give with $n=100$ steps?
> (a) 0.05  (b) 0.5  (c) 5  (d) 500

> [check 14]
> For $g(x)=5x$, what is $g(1)-g(0)$?
> (a) 0  (b) 1  (c) 5  (d) 25

#### Check answers · Split one change into many small steps

5. **(a)** $h=(5-2)/6=0.5$ and $x_2=2+2(0.5)=3$.
6. **(c)** $1+4+9+16=30$.
7. **(b)** It telescopes to $\sqrt{50}-\sqrt{0}=\sqrt{50}$.
8. **(b)** $3-2+4=5$, which is $g(3)-g(0)=6-1$.
9. **(c)** $|+4|=4$ is the largest.

### Let n grow: limits and the sandwich theorem

A sequence $s_n$ has the **limit** $L$ as $n\to\infty$ if $s_n$ gets as close to $L$ as we like when $n$ is large enough. We write $\lim_{n\to\infty}s_n=L$. The basic fact is $\lim_{n\to\infty}1/n=0$: the numbers $1,\ \tfrac12,\ \tfrac13,\ \dots$ come nearer and nearer to 0.

![A row of dots along a track that get closer and closer together as they approach a vertical post, the last dots almost touching it.](assets/term-cues/limit-at-infinity.jpg)

> [check 15]
> What is $\lim_{n\to\infty}\dfrac{7}{n^{2}}$?
> (a) 7  (b) 0  (c) $\infty$  (d) 1

The **sandwich theorem** (also the squeeze theorem) says this. Suppose $g(x)\le f(x)\le h(x)$ for all $x$ near $c$, except possibly at $c$, and $\lim_{x\to c}g(x)=\lim_{x\to c}h(x)=L$. Then $\lim_{x\to c}f(x)=L$. The values of $f$ are trapped between two functions that go to the same number, so they must go there too. The same rule holds for sequences as $n\to\infty$.

![A soft ball pressed between two slices of bread that close in from above and below toward one point.](assets/term-cues/sandwich-theorem.jpg)

> [check 16]
> Near $x=2$, $g(x)\le f(x)\le h(x)$, and $\lim_{x\to2}g(x)=\lim_{x\to2}h(x)=4$. What is $\lim_{x\to2}f(x)$?
> (a) 2  (b) 4  (c) 8  (d) it cannot be found

![Graphs of y = 2 + x² (above) and y = 2 − x² (below) meeting at (0, 2); a wavy curve u(x) runs between them and also passes through (0, 2).](assets/setup-sandwich.png)

In the picture, $2-x^{2}\le u(x)\le2+x^{2}$ for all $x$. The function $u$ is unknown, but it stays between the two curves.

> [check 17]
> For the function $u$ in this picture, what is $\lim_{x\to0}u(x)$?
> (a) 0  (b) 1  (c) 2  (d) it cannot be found

The sandwich theorem also gives two basic limits: $\lim_{x\to0}\sin x=0$ and $\lim_{x\to0}\cos x=1$.

> [check 18]
> $1-x^{2}\le v(x)\le\cos x$ for all $x$. What is $\lim_{x\to0}v(x)$?
> (a) 0  (b) 1  (c) $-1$  (d) 2

![Two curved walls close in from above and below toward a single point and trap one ball exactly at that point.](assets/teach-squeeze.jpg)

Now put the pieces together. Let $D=|g(b)-g(a)|$. This number does not depend on $n$. When $p>1$, the bound of the last section holds for every $n$.

> [look] A fixed number squeezed by a shrinking bound
> $$\begin{aligned}0\le D&\le\frac{K}{n^{\,p-1}}\ \text{ for every }n &&K=C(b-a)^{p}\\ \lim_{n\to\infty}0=0,\ \ \lim_{n\to\infty}\frac{K}{n^{\,p-1}}&=0 &&p-1>0\\ D=\lim_{n\to\infty}D&=0 &&\text{sandwich theorem}\end{aligned}$$

So $g(b)=g(a)$. Because $a$ and $b$ were any two numbers, ==$g$ has the same value everywhere: it is a constant function==.

> [check 19]
> We know $|h(5)-h(1)|\le32/n^{2}$ for every whole number $n\ge1$. What is $h(5)-h(1)$?
> (a) 32  (b) 2  (c) 0  (d) it cannot be found

> [check 20]
> A function $g$ obeys $|g(x)-g(y)|\le2|x-y|^{3}$ for all $x,y$, and $g(0)=4$. What is $g(3)$?
> (a) 4  (b) 54  (c) 0  (d) 58

#### Check answers · Bound every small step

10. **(b)** $|t|\le0.2$ means $t$ lies between $-0.2$ and $0.2$.
11. **(b)** $C(b-a)^{p}/n^{p-1}=3\cdot2^{2}/4=3$.
12. **(b)** $1\cdot2^{3}/10^{2}=0.08$.
13. **(c)** With $p=1$: $5\cdot1/n^{0}=5$ for every $n$.
14. **(c)** $5-0=5$. A bound that does not shrink allows a real change.

## Practice

1. Suppose $\sqrt{5-2x^{2}}\le f(x)\le\sqrt{5-x^{2}}$ for $-1\le x\le1$.
   a) Find the limits of the lower and the upper function as $x\to0$.
   b) Find $\lim_{x\to0}f(x)$. Name the theorem you use.
2. Suppose $2-x^{2}\le g(x)\le2\cos x$ for all $x$.
   a) Find $\lim_{x\to0}(2-x^{2})$ and $\lim_{x\to0}2\cos x$.
   b) Find $\lim_{x\to0}g(x)$.
3. A function $h$ obeys $|h(x)-h(y)|\le3|x-y|^{2}$ for all $x,y$, and $h(2)=5$.
   a) Fix a number $t>0$. Split $[2,\,2+t]$ into $n$ equal steps and show $|h(2+t)-h(2)|\le3t^{2}/n$.
   b) Use the sandwich theorem to find $h(2+t)$.
   c) Use the same steps on $[-4,\,2]$ to find $h(-4)$.
4. Let $f(x)=2x$.
   a) Show that $|f(x)-f(y)|\le2|x-y|$ for all $x,y$.
   b) Split $[0,1]$ into $n$ steps. What bound does the method give for $|f(1)-f(0)|$?
   c) Why can the sandwich step not show $f(1)=f(0)$ here? Is $f(1)=f(0)$?

#### Check answers · Let n grow: limits and the sandwich theorem

15. **(b)** $7/n^{2}=7\cdot(1/n)^{2}$, and $1/n\to0$.
16. **(b)** $f$ is trapped between two functions that both go to 4.
17. **(c)** Both outer curves go to 2 as $x\to0$.
18. **(b)** $1-x^{2}\to1$ and $\cos x\to1$.
19. **(c)** $0\le|h(5)-h(1)|\le32/n^{2}\to0$.
20. **(a)** Here $p=3>1$, so $g$ is constant: $g(3)=g(0)=4$.
