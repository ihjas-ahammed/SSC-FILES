# The median has half on each side

## Previous-year question

Let $X$ be a continuous random variable whose cumulative distribution function (CDF) $F_X(x)$, for some $t$, is given as follows:

$$F_X(x)=\begin{cases}0&x\le t\\[2pt]\dfrac{x-t}{4-t}&t\le x\le4\\[6pt]1&x\ge4\end{cases}$$

If the median of $X$ is 3, then what is the value of $t$?

- (A) 2
- (B) 1
- (C) −1
- (D) 0

## Reading

### How much lies to the left

The **cumulative function** (CDF) of a random variable $X$ is ==$F(x)=P(X\le x)$: the probability of all values up to $x$.== So $F(x)$ says how much lies to the left of $x$.

![An S-shaped curve; the left half below it is coloured.](assets/term-cues/cumulative-function.jpg)

> [check 1]
> A waiting time $X$ in minutes has $F(10)=0.6$. What does this say?
> (a) 60 % of the waits last 10 minutes  (b) 60 % of the waits are at most 10 minutes  (c) 60 % of the waits are above 10 minutes  (d) 10 % of the waits are at most 60 minutes

> [twin 1]
> A height $X$ in cm has $F(170)=0.75$. What does this say?
> (a) 75 % of the people are above 170 cm  (b) 75 % of the people have exactly 170 cm  (c) 75 % of the people have at most 170 cm  (d) 25 % of the people have at most 170 cm
> Answer: **(c)** $F(170)$ counts everything up to 170 cm.

The **climb** is ==the interval on which $F$ rises from 0 to 1.== To the left of it $F=0$, to the right of it $F=1$. All values of $X$ lie on the climb.

![A line that is flat, then rises, then is flat again.](assets/term-cues/climb.jpg)

> [check 2]
> $F$ is 0 up to $x=5$, rises from there, and reaches 1 at $x=9$. What is $F(12)$?
> (a) 0  (b) 0.5  (c) 0.9  (d) 1

> [twin 2]
> $F$ is 0 up to $x=-2$, rises from there, and reaches 1 at $x=6$. What is $F(-3)$?
> (a) 0  (b) 1  (c) 0.5  (d) −3
> Answer: **(a)** The point −3 lies to the left of the climb, so nothing is on its left side.

A continuous variable has a function $F$ without jumps. Then a single point has the probability 0, and it does not matter whether we write $<$ or $\le$.

The **interval probability** is ==$P(a<X\le b)=F(b)-F(a)$: all up to $b$, without all up to $a$.==

![A hill; one strip in it is coloured.](assets/term-cues/interval-probability.jpg)

> [check 3]
> $F(2)=0.25$ and $F(6)=0.85$. What is $P(2<X\le6)$?
> (a) 0.6  (b) 1.1  (c) 0.85  (d) 0.4

> [twin 3]
> $F(1)=0.3$ and $F(4)=0.7$. What is $P(1<X\le4)$?
> (a) 1  (b) 0.7  (c) 0.21  (d) 0.4
> Answer: **(d)** $0.7-0.3=0.4$.

The **right side** of $x$ has the probability ==$P(X>x)=1-F(x)$: everything that is not on the left.==

![A hill cut by a line; the right part is coloured.](assets/term-cues/right-side.jpg)

> [check 4]
> $F(4)=0.35$. What is $P(X>4)$?
> (a) 0.35  (b) 0.5  (c) 0.65  (d) 0.15

> [twin 4]
> $P(X>7)=0.2$. What is $F(7)$?
> (a) 0.2  (b) 0.8  (c) 0.5  (d) 0.7
> Answer: **(b)** Left side and right side together give 1.

### Read the curve backwards

So far $x$ was given and we asked for $F(x)$. Now the probability is given, and we look for the $x$.

The **median** $m$ is ==the point with $F(m)=\frac12$: half of the probability lies to its left and half to its right.==

![A post in a row of balls, four on each side.](assets/term-cues/median.jpg)

![A hill cut by a line into two parts of the same area.](assets/teach-halves.jpg)

> [check 5]
> $F(1)=0.2$, $F(3)=0.5$ and $F(8)=0.9$. What is the median?
> (a) 3  (b) 1  (c) 8  (d) 4

> [twin 5]
> $F(2)=0.1$, $F(4)=0.25$ and $F(7)=0.5$. What is the median?
> (a) 2  (b) 4  (c) 7  (d) 4.5
> Answer: **(c)** Look for the value $\frac12$ among the values of $F$. It belongs to $x=7$.

The **quantile** for a number $p$ is ==the point $x$ with $F(x)=p$: the part $p$ of the probability lies to its left.== The median is the quantile for $p=\frac12$.

![A bar divided by a post at one quarter.](assets/term-cues/quantile.jpg)

> [check 6]
> $F(x)=\frac x{20}$ for $0\le x\le20$. Which $x$ has 30 % of the probability on its left?
> (a) 3  (b) 14  (c) 30  (d) 6

> [twin 6]
> $F(x)=\frac x{50}$ for $0\le x\le50$. Which $x$ has 80 % of the probability on its left?
> (a) 10  (b) 40  (c) 80  (d) 45
> Answer: **(b)** $\frac x{50}=0.8$ gives $x=40$.

A **uniform distribution** from $a$ to $b$ has ==a straight climb: $F(x)=\frac{x-a}{b-a}$ for $a\le x\le b$.== Pieces of the same length have the same probability.

![A flat rectangle on a line.](assets/term-cues/uniform-distribution.jpg)

> [check 7]
> $X$ is uniform from 3 to 8. What is $F(5)$?
> (a) $\frac58$  (b) $\frac25$  (c) $\frac35$  (d) $\frac12$

> [twin 7]
> $X$ is uniform from −2 to 6. What is $F(0)$?
> (a) $\frac14$  (b) $\frac13$  (c) $0$  (d) $\frac12$
> Answer: **(a)** From −2 to 0 it is 2 of 8 units.

The **midpoint** of $a$ and $b$ is ==$\frac{a+b}2$: the same distance from both ends.==

![A bar with a dot at its centre.](assets/term-cues/midpoint.jpg)

> [look] From the probability back to the point
> Let $X$ be uniform from $\qa{a}$ to $\qb{b}$. We look for the point $x$ that has the part $\qc{p}$ of the probability on its left. The climb is straight:
> $$\frac{x-\qa{a}}{\qb{b}-\qa{a}}=\qc{p}.$$
> Multiply by $\qb{b}-\qa{a}$ and add $\qa{a}$:
> $$x=\qa{a}+\qc{p}\,(\qb{b}-\qa{a}).$$
> For the median the part is $\qc{\tfrac12}$. This is the midpoint:
> $$m=\qa{a}+\qc{\tfrac12}(\qb{b}-\qa{a})=\frac{\qa{a}+\qb{b}}2.$$
> <->
> ![A straight climb from a to b; the height p leads to the point x, and the height one half leads to the midpoint m.](assets/setup-straight.png)
> <#>
> From [[a:2]] to [[b:10]], part [[c:0.25]]: $x=2+0.25\cdot8=4$. Test it: $\frac{4-2}{10-2}=0.25$. The median is $\frac{2+10}2=6$.
>
> On a straight climb the part of the **way** is the part of the **probability**.

> [check 8 msq]
> $X$ is uniform from −4 to 8. Which statements are true?
> (a) The median is 2  (b) $F(0)=\frac12$  (c) $P(X>5)=\frac34$  (d) $P(X\le-1)=\frac14$

> [twin 8]
> $X$ is uniform from −6 to 10. Which statements are true?
> (a) $F(0)=\frac12$  (b) The median is 2  (c) $P(X>6)=\frac14$  (d) $P(X\le-2)=\frac12$
> Answer: **(b), (c)** The climb is 16 long. $F(0)=\frac6{16}$ and $P(X\le-2)=\frac4{16}$, so (a) and (d) are false.

#### Check answers · How much lies to the left

1. **(b)** $F(10)$ is the probability of all waits up to 10 minutes.
2. **(d)** The point 12 lies to the right of the climb, so everything is on its left side.
3. **(a)** $0.85-0.25=0.6$.
4. **(c)** $1-0.35=0.65$.

### When the climb is bent

The **density** is ==$f(x)=F'(x)$: the slope of $F$.== Where $F$ is steep, much probability lies on a short piece.

![A rising curve with a short line at the steep part.](assets/term-cues/slope-density.jpg)

On a bent climb the midpoint is not the median any more. Go back to the definition: solve $F(m)=\frac12$.

The **mean** is ==$E[X]=\int x\,f(x)\,dx$: the balance point, where far values count more.== The median only asks how much lies on each side, not how far away it is.

![A beam in balance: three near blocks and one far block.](assets/term-cues/mean.jpg)

> [see] Three climbs from 0 to 1
> | $F(x)$ | median | mean |
> | --- | --- | --- |
> | $x$ | 0.5 | 0.5 |
> | $x^2$ | 0.707 | 0.667 |
> | $\sqrt x$ | 0.25 | 0.333 |
> <->
> **Straight:** both are the midpoint.
>
> **Slow start:** most values are large, so the median is above 0.5.
>
> **Fast start:** most values are small, so the median is below 0.5.

> [graph] halves Left side and right side

> [check 9]
> $F(x)=x^2$ for $0\le x\le1$. What is the median?
> (a) $\frac14$  (b) $\frac12$  (c) $\frac1{\sqrt2}$  (d) $\frac34$

> [twin 9]
> $F(x)=x^3$ for $0\le x\le1$. What is the median?
> (a) $\frac18$  (b) $\frac12$  (c) $\frac1{\sqrt2}$  (d) $\frac1{\sqrt[3]2}$
> Answer: **(d)** $m^3=\frac12$, so take the third root.

> [check 10]
> $F(x)=\frac{x^2}{16}$ for $0\le x\le4$. What is $P(X\le2)$?
> (a) $\frac12$  (b) $\frac14$  (c) $\frac18$  (d) $\frac1{16}$

> [twin 10]
> $F(x)=\frac{x^2}{36}$ for $0\le x\le6$. What is $P(X>3)$?
> (a) $\frac14$  (b) $\frac12$  (c) $\frac34$  (d) $\frac13$
> Answer: **(c)** $F(3)=\frac9{36}=\frac14$, and the rest is on the right side.

> [check 11]
> $F(x)=\frac{x^2}9$ for $0\le x\le3$. What is the density at $x=1$?
> (a) $\frac19$  (b) $\frac13$  (c) $\frac23$  (d) $\frac29$

> [twin 11]
> $F(x)=\frac{x^2}{25}$ for $0\le x\le5$. What is the density at $x=2$?
> (a) $\frac2{25}$  (b) $\frac4{25}$  (c) $\frac45$  (d) $\frac1{25}$
> Answer: **(b)** $f(x)=\frac{2x}{25}$, and at $x=2$ this is $\frac4{25}$.

> [check 12]
> $F(x)=\sqrt x$ for $0\le x\le1$. What is the median?
> (a) $\frac14$  (b) $\frac12$  (c) $\frac1{\sqrt2}$  (d) $\frac18$

> [twin 12]
> $F(x)=\frac{\sqrt x}3$ for $0\le x\le9$. What is the median?
> (a) $3$  (b) $\frac92$  (c) $\frac32$  (d) $\frac94$
> Answer: **(d)** $\frac{\sqrt m}3=\frac12$ gives $\sqrt m=\frac32$. Then square it.

> [check 13]
> In the list 2, 3, 5, 8, 12 the largest value grows to 100. What changes?
> (a) Only the median  (b) Median and mean  (c) Only the mean  (d) Neither of them

> [twin 13]
> In the list 1, 4, 6, 9, 10 the smallest value falls to −50. What changes?
> (a) Only the mean  (b) Only the median  (c) Median and mean  (d) Neither of them
> Answer: **(a)** The middle value is still 6, but the sum is smaller.

#### Check answers · Read the curve backwards

5. **(a)** $F(3)=0.5$: half lies on each side of 3.
6. **(d)** $\frac x{20}=0.3$ gives $x=6$.
7. **(b)** From 3 to 5 it is 2 of 5 units.
8. **(a), (d)** The climb is 12 long, and its midpoint is 2. $P(X\le-1)=\frac3{12}$. $F(0)=\frac4{12}$ and $P(X>5)=\frac3{12}$, so (b) and (c) are false.

## Practice

1. [NAT] A continuous random variable has $F(x)=\frac{(x-1)^2}{16}$ for $1\le x\le5$, with $F(x)=0$ to the left and $F(x)=1$ to the right. The median of $X$ is ______ . (Round off to two decimal places)
   Answer: 3.83
   Hint: The climb is bent, so the midpoint does not help. Use the definition of the median and solve for $x$.
   Solution: **Definition.** Half of the probability lies on the left: $\frac{(m-1)^2}{16}=\frac12$. **Solve.** Multiply by 16 and take the root. **Choose.** On the climb $m-1$ is not negative, so only $+\sqrt8$ fits:
   $$m=1+\sqrt8=1+2.828=\mathbf{3.83}.$$
1b. [NAT] A continuous random variable has $F(x)=\frac{(x+2)^2}{36}$ for $-2\le x\le4$, with $F(x)=0$ to the left and $F(x)=1$ to the right. One quarter of the probability lies to the left of $x=$ ______ .
   Answer: 1
   Solution: **Definition.** $\frac{(x+2)^2}{36}=\frac14$. **Solve.** $(x+2)^2=9$, so $x+2=3$ and $x=\mathbf{1}$.
2. [MCQ] $X$ is uniform from $a$ to $b$, with $P(X\le6)=\frac14$ and $P(X\le12)=\frac34$. What is $b$?
   (A) 18
   (B) 15
   (C) 16
   (D) 14
   Answer: B
   Hint: The climb is a straight line, and two of its points are given. Find its slope and go up to the height 1.
   Solution: **Slope.** From 6 to 12 the line rises by $\frac12$, so by $\frac14$ for every 3 units.
   ![A straight climb through the points 6 and 12; it starts at 3 and reaches 1 at 15.](assets/sol-straight.png)
   **Go up.** From $x=12$ only $\frac14$ is missing, and this takes 3 units more:
   $$b=12+3=15.$$
   Answer **(B)**.
2b. [MCQ] $X$ is uniform from $a$ to $b$, with $P(X\le5)=\frac15$ and $P(X\le14)=\frac45$. What is $a$?
   (A) 3
   (B) 1
   (C) 0
   (D) 2
   Answer: D
   Solution: **Slope.** From 5 to 14 the line rises by $\frac35$, so by $\frac15$ for every 3 units. **Go down.** From $x=5$ only $\frac15$ is left, and this takes 3 units: $a=5-3=2$. Answer **(D)**.
3. [NAT] The CDF of a continuous random variable has two straight pieces on its climb:

   $$F(x)=\begin{cases}\dfrac x{10}&0\le x\le3\\[6pt]\dfrac{7x-15}{20}&3\le x\le5\end{cases}$$

   The median of $X$ is ______ . (Round off to two decimal places)
   Answer: 3.57
   Hint: First find out on which of the two pieces $F$ passes the height that you need.
   Solution: **Which piece.** $F(3)=0.3$ is below $\frac12$, so the median is on the second piece. **Solve.** $\frac{7m-15}{20}=\frac12$ gives $7m=25$:
   $$m=\tfrac{25}7=\mathbf{3.57}.$$
3b. [NAT] The CDF of a continuous random variable has two straight pieces on its climb:

   $$F(x)=\begin{cases}\dfrac x8&0\le x\le2\\[6pt]\dfrac{x-1}4&2\le x\le5\end{cases}$$

   The median of $X$ is ______ .
   Answer: 3
   Solution: **Which piece.** $F(2)=0.25$ is below $\frac12$, so the median is on the second piece. **Solve.** $\frac{m-1}4=\frac12$ gives $m=\mathbf{3}$.
4. [MSQ] A continuous random variable has $F(x)=1-\frac4{x^2}$ for $x\ge2$ and $F(x)=0$ for $x<2$. Which statements are correct?
   (A) The median is $2\sqrt2$
   (B) $P(X>4)=\frac14$
   (C) $F(3)=\frac13$
   (D) The mean is 4
   Answer: A, B, D
   Hint: The right side has a short form here. For the mean you need the density first.
   Solution: **(A)** $\frac4{m^2}=\frac12$ gives $m^2=8$: right. **(B)** The right side of 4 is $\frac4{16}$: right. **(C)** $1-\frac49=\frac59$: wrong. **(D)** The density is the slope, $f(x)=\frac8{x^3}$:
   $$E[X]=\int_2^\infty x\cdot\frac8{x^3}\,dx=\Bigl[-\frac8x\Bigr]_2^\infty=4,$$
   right. Answer **(A), (B), (D)**.
4b. [MSQ] A continuous random variable has $F(x)=1-\frac{27}{x^3}$ for $x\ge3$ and $F(x)=0$ for $x<3$. Which statements are correct?
   (A) The median is 4.5
   (B) $P(X>6)=\frac18$
   (C) The mean is 4.5
   (D) The median is above the mean
   Answer: B, C
   Solution: **(B)** $\frac{27}{216}=\frac18$: right. **(C)** $f(x)=\frac{81}{x^4}$, and $\int_3^\infty\frac{81}{x^3}\,dx=\frac{81}{2\cdot9}=4.5$: right. **(A)** and **(D)** $m^3=54$ gives $m=3.78$, and this is below the mean: wrong. Answer **(B), (C)**.

#### Check answers · When the climb is bent

9. **(c)** $m^2=\frac12$, so $m=\frac1{\sqrt2}=0.707$.
10. **(b)** $F(2)=\frac4{16}$. Half of the way is not half of the probability here.
11. **(d)** $f(x)=\frac{2x}9$, and at $x=1$ this is $\frac29$.
12. **(a)** $\sqrt m=\frac12$. Then square it.
13. **(c)** The middle value is still 5, but the sum is larger.
