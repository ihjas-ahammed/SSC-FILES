# An end that is not there

## Previous-year question

Let $f(x)=x^3-3x^2+2$ be a function defined on $(-1,3]$.

Which of the following statements is/are correct?

- (A) $f(x)$ has exactly two roots in $[-0.9,0]$.
- (B) $f(x)$ has a minimum at 2 only.
- (C) $f(x)$ has maximum at 0 only.
- (D) $f(x)$ has a root at 1.

## Reading

### One end in, one end out

The set of all numbers between two ends is an *interval*. A square bracket means that the end belongs to it, and a round bracket means that it does not. A **half-open interval** ==has one end that belongs to it and one end that does not.== For example, $(-1,3]$ holds 3, but not $-1$. In a drawing a full dot marks an end that belongs, and an open ring marks an end that does not.

![A rod with an open ring at its left end and a full disc at its right end.](assets/term-cues/half-open-interval.jpg)

> [check 1]
> Which number is in the interval $(2,5]$?
> (a) $2$  (b) $5$  (c) $1.9$  (d) $5.1$

> [twin 1]
> Which number is in the interval $[-3,1)$?
> (a) $1$  (b) $-3.1$  (c) $1.2$  (d) $-3$
> Answer: **(d)** The square bracket keeps $-3$. The round bracket drops $1$.

A **missing end** is ==an end of the interval at which the function has no value, because this end does not belong to the interval.== Near it the values come as close as you like to one number, the *edge value*. But the function does not reach the edge value there.

![A path rises to the right and stops just before an open ring.](assets/term-cues/missing-end.jpg)

> [see] f(x) = x² on (−2, 1]
> | $x$ | $-1.9$ | $-1.99$ | $-1.999$ |
> | --- | --- | --- | --- |
> | $f(x)$ | $3.61$ | $3.9601$ | $3.996$ |
> <->
> The missing end is $-2$, and its edge value is **4**. The values come close to 4, but no $x$ in the interval gives exactly 4.

> [check 2]
> $f(x)=x^2$ is defined on $(-2,1]$. Which value does $f$ **not** take?
> (a) $0$  (b) $1$  (c) $3$  (d) $4$

> [twin 2]
> $f(x)=x^2$ is defined on $[-1,3)$. Which value does $f$ **not** take?
> (a) $9$  (b) $0$  (c) $1$  (d) $8$
> Answer: **(a)** Only $x=3$ and $x=-3$ give 9, and both are outside. For 8 take $x=\sqrt8\approx2.83$.

The **absolute maximum** is ==the largest value that the function really takes on its interval.== The *absolute minimum* is the smallest value that it takes. An edge value that is not taken cannot be a maximum or a minimum.

![A mountain line with two peaks; a flag stands on the higher one.](assets/term-cues/absolute-maximum.jpg)

> [check 3]
> $f(x)=2x+1$ is defined on $(0,3]$. What is its absolute minimum value?
> (a) there is none  (b) it is $1$  (c) it is $7$  (d) it is $0$

> [twin 3]
> $f(x)=2x+1$ is defined on $[0,3)$. What is its absolute maximum value?
> (a) it is $7$  (b) it is $6$  (c) there is none  (d) it is $1$
> Answer: **(c)** The values rise towards 7 and never reach it. For each value there is a larger one a little further right.

A **tie** is ==the case in which the function takes its largest (or smallest) value at two or more points.== Then "the maximum is at $a$ only" is **false**, even when $a$ is one of these points. The word *only* asks you to look at every other candidate.

![Two peaks of the same height; a flag stands on each.](assets/term-cues/tie.jpg)

> [check 4]
> $f(x)=x^2$ is defined on $[-2,2]$. At how many points does $f$ take its absolute maximum?
> (a) $0$  (b) $1$  (c) $2$  (d) $4$

> [twin 4]
> $f(x)=x^2$ is defined on $(-2,2]$. At how many points does $f$ take its absolute maximum?
> (a) $2$  (b) $1$  (c) $0$  (d) $4$
> Answer: **(b)** The end $2$ gives 4. The end $-2$ would give 4 too, but it is missing.

> [check 5 msq]
> $f(x)=x^2$ is defined on $(-3,3]$. Which statements are true?
> (a) $f$ has its maximum at 3 only.  (b) $f$ has its maximum at −3 and 3.  (c) $f$ has its minimum at 0 only.  (d) $f$ has no absolute maximum.

> [twin 5]
> $f(x)=x^2$ is defined on $[-3,3)$. Which statements are true?
> (a) $f$ has no absolute maximum.  (b) $f$ has its maximum at −3 only.  (c) $f$ has its maximum at 3 only.  (d) $f$ has its minimum at 0 only.
> Answer: **(b), (d)** The end $-3$ belongs to the interval and gives 9. The end 3 is missing. The smallest value 0 is taken at $x=0$ only.

### The candidates when an end is missing

The derivative $f'(x)$ is the slope of the curve at $x$. A **critical point** is ==a point inside the interval where the slope $f'$ is 0 or does not exist.== For a polynomial, a sum of powers of $x$, the slope always exists. So its critical points are the roots of $f'$ that lie inside the interval.

![A hill with a short level plank at its top.](assets/term-cues/critical-point.jpg)

> [check 6]
> $f'(x)=3(x-1)(x-4)$ on the interval $(1,6]$. What are the critical points of $f$ there?
> (a) 1 and 4  (b) only 1  (c) only 6  (d) only 4

> [twin 6]
> $f'(x)=(x+2)(x-3)$ on the interval $[-4,3)$. What are the critical points of $f$ there?
> (a) only −2  (b) −2 and 3  (c) only 3  (d) only −4
> Answer: **(a)** The roots are $-2$ and 3. The 3 is the missing end, so it is not in the interval.

The **candidate list** ==holds the ends that belong to the interval and all critical points.== An absolute maximum or minimum can stand only at a candidate.

![A tray with four holes: three hold a ball, the first one is empty.](assets/term-cues/candidate-list.jpg)

A missing end is **not** on the list, but you must still look at its edge value. If the edge value is larger than every candidate value, there is **no** maximum. If it is smaller than every candidate value, there is **no** minimum. If it is equal to a candidate value, nothing changes: the candidate really takes this value.

> [see] f(x) = x³ − 12x on (−3, 5]
> $f'(x)=3x^2-12=3(x-2)(x+2)$, with the roots $-2$ and $2$.
>
> | $x$ | $-3$ | $-2$ | $2$ | $5$ |
> | --- | --- | --- | --- | --- |
> | $f(x)$ | edge $9$ | $16$ | $-16$ | $65$ |
> <->
> **Maximum:** 65 at $x=5$. **Minimum:** $-16$ at $x=2$. The edge value 9 is between them, so it changes nothing.
> <==>
> **The same function on $(-5,3]$:**
>
> | $x$ | $-5$ | $-2$ | $2$ | $3$ |
> | --- | --- | --- | --- | --- |
> | $f(x)$ | edge $-65$ | $16$ | $-16$ | $-9$ |
> <->
> **Maximum:** 16 at $x=-2$. **Minimum:** there is none. The values go down towards $-65$, below $-16$, and do not reach it.

![A curve from an open ring over a hill and through a valley up to a full disc.](assets/teach-ring.jpg)

> [graph] ends The same curve, three intervals

> [check 7]
> $f(x)=x^3-12x$ is defined on $(-3,3]$. How many points are on its candidate list?
> (a) 2  (b) 4  (c) 3  (d) 5

> [twin 7]
> $f(x)=x^3-12x$ is defined on $[-1,6)$. How many points are on its candidate list?
> (a) 4  (b) 2  (c) 3  (d) 1
> Answer: **(b)** The end $-1$ and the critical point 2. The critical point $-2$ is outside, and the end 6 is missing.

> [check 8]
> $f$ is defined on $(0,6]$. The table shows its edge value at 0 and all candidate values. What is its absolute maximum?
> | $x$ | $0$ | $2$ | $5$ | $6$ |
> | --- | --- | --- | --- | --- |
> | $f(x)$ | edge $10$ | $4$ | $9$ | $8$ |
> (a) it is 10  (b) there is none  (c) it is 9  (d) it is 8

> [twin 8]
> $f$ is defined on $(0,6]$. The table shows its edge value at 0 and all candidate values. What is its absolute maximum?
> | $x$ | $0$ | $1$ | $4$ | $6$ |
> | --- | --- | --- | --- | --- |
> | $f(x)$ | edge $3$ | $7$ | $-2$ | $5$ |
> (a) it is 3  (b) there is none  (c) it is 5  (d) it is 7
> Answer: **(d)** The edge value 3 is below 7, so it changes nothing. The largest candidate value is 7.

> [check 9]
> $f$ is defined on $(1,6]$. The table shows its edge value at 1 and all candidate values. Where is its absolute minimum?
> | $x$ | $1$ | $3$ | $5$ | $6$ |
> | --- | --- | --- | --- | --- |
> | $f(x)$ | edge $-4$ | $7$ | $-4$ | $0$ |
> (a) at 5 only  (b) at 1 and 5  (c) at 1 only  (d) nowhere

> [twin 9]
> $f$ is defined on $[0,6)$. The table shows all candidate values and its edge value at 6. Where is its absolute maximum?
> | $x$ | $0$ | $2$ | $4$ | $6$ |
> | --- | --- | --- | --- | --- |
> | $f(x)$ | $5$ | $1$ | $5$ | edge $5$ |
> (a) at 4 only  (b) at 0, 4 and 6  (c) at 0 and 4  (d) nowhere
> Answer: **(c)** 0 and 4 both take the value 5: a tie. The end 6 is missing, so nothing is taken there.

#### Check answers · One end in, one end out

1. **(b)** The square bracket keeps 5. The round bracket drops 2.
2. **(d)** Only $x=2$ and $x=-2$ give 4, and both are outside. For 3 take $x=-\sqrt3\approx-1.73$.
3. **(a)** The values fall towards 1 and never reach it. For each value there is a smaller one a little further left.
4. **(c)** Both ends belong to the interval, and both give 4: a tie.
5. **(a), (c)** The end 3 belongs to the interval and gives 9. The end $-3$ is missing. The smallest value 0 is taken at $x=0$ only.

### How many roots in an interval

A **root** of $f$ is ==a number $x$ with $f(x)=0$: there the curve meets the $x$-axis.== To test one number, put it into $f$.

![A wavy line crosses a level line once, at a ball.](assets/term-cues/root.jpg)

> [check 10]
> Which number is a root of $f(x)=x^3-4x^2+x+6$?
> (a) $1$  (b) $-2$  (c) $3$  (d) $4$

> [twin 10]
> Which number is a root of $f(x)=x^3+2x^2-5x-6$?
> (a) $1$  (b) $-1$  (c) $0$  (d) $3$
> Answer: **(b)** $f(-1)=-1+2+5-6=0$. The others give $-8$, $-6$ and 24.

You can count roots without finding them. A **sign change** between $a$ and $b$ means that ==one of the values $f(a)$ and $f(b)$ is positive and the other is negative.== A polynomial has no jumps. So its curve must cross the axis between $a$ and $b$: there is **at least one** root.

![A line goes from a ball above the water line to a ball below it and crosses the water once.](assets/term-cues/sign-change.jpg)

At least one, but maybe three. The second step makes the number exact. A **monotone piece** is ==a part of the interval on which the function only rises or only falls.== A curve that only falls cannot come back to the axis, so a monotone piece has **at most one** root. The critical points cut the interval into its monotone pieces.

![A curve with a hill and a valley, cut into three pieces; the falling middle piece is marked.](assets/term-cues/monotone-piece.jpg)

> [look] One sign change on one monotone piece is exactly one root
> Let $f$ only rise or only fall from $a$ to $b$, without jumps, and let $\qa{f(a)}$ and $\qc{f(b)}$ have different signs. The curve goes from one side of the axis to the other side, so it meets the axis at some $\qb{r}$ between $a$ and $b$:
> $$f(\qb{r})=0.$$
> Take any other point $x$ of this piece. If $f$ only rises, then
> $$x<\qb{r}\ \Rightarrow\ f(x)<0,\qquad x>\qb{r}\ \Rightarrow\ f(x)>0.$$
> If $f$ only falls, the two signs change places. In both cases $f(x)\ne0$, so $\qb{r}$ is the only root of this piece.
> <->
> [graph] roots Signs at the ends and at the critical points
> <#>
> $f(x)=x^3-12x+5$ on $[-5,5]$: the values at $-5$, [[b:−2]], [[b:2]] and 5 are [[c:−60]], [[a:21]], [[c:−11]] and [[a:70]]. The sign changes 3 times, so there are 3 roots.
>
> Write the values at the ends and at the critical points in one row, and count the sign changes.

> [check 11]
> $f$ falls on the whole interval $[0,2]$, with $f(0)=5$ and $f(2)=-3$. How many roots does it have there?
> (a) none  (b) exactly one  (c) exactly two  (d) it is not certain

> [twin 11]
> $f$ rises on the whole interval $[1,4]$, with $f(1)=2$ and $f(4)=9$. How many roots does it have there?
> (a) exactly one  (b) exactly two  (c) it is not certain  (d) none
> Answer: **(d)** The values rise from 2 to 9, so all of them are positive.

> [check 12]
> The table shows $f(x)=x^3-12x+5$ at its critical points and at two more points. How many roots does $f$ have in $[-2,5]$?
> | $x$ | $-5$ | $-2$ | $2$ | $5$ |
> | --- | --- | --- | --- | --- |
> | $f(x)$ | $-60$ | $21$ | $-11$ | $70$ |
> (a) 2  (b) 1  (c) 3  (d) 0

> [twin 12]
> The table shows $f(x)=x^3-12x+20$ at its critical points and at two more points. How many roots does $f$ have in $[-5,5]$?
> | $x$ | $-5$ | $-2$ | $2$ | $5$ |
> | --- | --- | --- | --- | --- |
> | $f(x)$ | $-45$ | $36$ | $4$ | $85$ |
> (a) 3  (b) 2  (c) 1  (d) 0
> Answer: **(c)** The signs are −, +, +, +: one change. The valley at $x=2$ has the value 4 and does not reach the axis.

> [check 13]
> The balance of an account falls all the time from day 0 to day 10 and then rises all the time until day 30. It is 80 on day 0, −20 on day 10 and 50 on day 30, without jumps. How often is it exactly 0?
> (a) never  (b) once  (c) three times  (d) twice

> [twin 13]
> The temperature rises all the time from 6 h to 14 h and then falls all the time until 22 h. It is −4 at 6 h, 9 at 14 h and 3 at 22 h, without jumps. How often is it exactly 0?
> (a) once  (b) never  (c) twice  (d) three times
> Answer: **(a)** The signs are −, +, +: one change, on the rising piece.

#### Check answers · The candidates when an end is missing

6. **(d)** The roots of $f'$ are 1 and 4. The 1 is the missing end, so it is not in the interval.
7. **(c)** The critical points $-2$ and 2, and the end 3. The end $-3$ is missing.
8. **(b)** The values come close to 10 near the missing end, above the largest candidate value 9. But 10 is not taken.
9. **(a)** The smallest candidate value is $-4$, at $x=5$. The edge value is $-4$ too, but the end 1 is missing, so nothing is taken there.

## Practice

1. [MSQ] Let $f(x)=x^3-6x^2+9x+1$ be defined on $(0,4]$. Which of the following statements is/are correct?
   (A) $f$ has its maximum at 1 only
   (B) $f$ has its minimum at 3 only
   (C) $f$ has no root in $(0,4]$
   (D) $f$ has exactly one critical point in $(0,4]$
   Answer: B, C
   Hint: Make the list of candidates: the critical points and the ends that belong to the interval. Write the values in a row, and mark the edge value at the missing end.
   Solution: **Slope.** $f'(x)=3x^2-12x+9=3(x-1)(x-3)$: two critical points, so (D) is false. **Values.** edge value at 0: 1; $f(1)=5$; $f(3)=1$; $f(4)=5$. **(A)** The value 5 is taken at 1 and at 4: false. **(B)** The smallest value 1 is taken at 3; the end 0 is missing: true. **(C)** The smallest value is 1, so $f$ is never 0: true. Answer **(B), (C)**.
1b. [MSQ] Let $f(x)=2x^3-9x^2+12x$ be defined on $[0,2)$. Which of the following statements is/are correct?
   (A) $f$ has its minimum at 0 only
   (B) $f$ has its minimum at 2 only
   (C) $f$ has its maximum at 1 only
   (D) $f$ has no root in $[0,2)$
   Answer: A, C
   Solution: **Slope.** $f'(x)=6x^2-18x+12=6(x-1)(x-2)$: the critical point 1; the 2 is the missing end. **Values.** $f(0)=0$; $f(1)=5$; edge value at 2: 4. **(A)** The smallest value is 0, at 0: true. **(B)** 2 is not in the interval: false. **(C)** The largest value is 5, at 1: true. **(D)** $f(0)=0$ is a root: false. Answer **(A), (C)**.
2. [NAT] Let $f(x)=x^3-12x+c$ with an integer $c$. The number of integers $c$ for which $f$ has exactly three different real roots is ______ .
   Answer: 31
   Hint: Find the values at the two critical points in terms of $c$. Three roots need a sign change on each of the three monotone pieces.
   Solution: **Critical points.** $f'(x)=3(x-2)(x+2)$. **Values.** $f(-2)=16+c$ and $f(2)=-16+c$. Far to the left $f$ is negative, far to the right it is positive. **Three sign changes** need $16+c>0$ and $-16+c<0$, so $-16<c<16$. **Count.** From $-15$ to 15 there are $\mathbf{31}$ integers. For $c=16$ or $-16$ the curve only touches the axis at one critical point, and there are two different roots.
   ![The curve for c = 0 with its two critical points at the heights 16 and −16.](assets/sol-shift.png)
2b. [NAT] Let $f(x)=x^3-3x+c$ with an integer $c$. The number of integers $c$ for which $f$ has exactly three different real roots is ______ .
   Answer: 3
   Solution: **Critical points.** $f'(x)=3(x-1)(x+1)$. **Values.** $f(-1)=2+c$ and $f(1)=-2+c$. **Three sign changes** need $2+c>0$ and $-2+c<0$, so $-2<c<2$. **Count.** $c=-1,0,1$: $\mathbf{3}$ integers.
3. [MCQ] Let $f(x)=x+\dfrac{4}{x}$ be defined on $[1,5)$. Which statement is correct?
   (A) The maximum is 5.8 and the minimum is 4
   (B) The maximum is 5 and the minimum is 4
   (C) There is no maximum and the minimum is 4
   (D) There is no maximum and the minimum is 5
   Answer: C
   Hint: Compare the edge value at the missing end with the values that are really taken. What does it mean when the edge value is the largest one?
   Solution: **Slope.** $f'(x)=1-\dfrac{4}{x^2}=0$ at $x=2$. **Values.** $f(1)=5$; $f(2)=4$; edge value at 5: $5+0.8=5.8$. **Maximum.** The edge value 5.8 is larger than 5 and is not taken: there is none. **Minimum.** 4, at $x=2$. Answer **(C)**.
3b. [MCQ] Let $f(x)=x+\dfrac{9}{x}$ be defined on $(2,9]$. Which statement is correct?
   (A) The maximum is 10 and the minimum is 6
   (B) The maximum is 10 and there is no minimum
   (C) The maximum is 10 and the minimum is 6.5
   (D) There is no maximum and the minimum is 6
   Answer: A
   Solution: **Slope.** $f'(x)=1-\dfrac{9}{x^2}=0$ at $x=3$. **Values.** edge value at 2: $6.5$; $f(3)=6$; $f(9)=10$. The edge value lies between 6 and 10, so it changes nothing. Answer **(A)**.
4. [NAT] Let $f(x)=x^3-3x^2-9x+5$ be defined on $[-2,4)$. The absolute maximum value of $f$ minus its absolute minimum value is ______ .
   Answer: 32
   Hint: Four numbers matter: the end that belongs to the interval, the two critical points, and the edge value. Does the edge value lie outside the others?
   Solution: **Slope.** $f'(x)=3x^2-6x-9=3(x-3)(x+1)$. **Values.** $f(-2)=3$; $f(-1)=10$; $f(3)=-22$; edge value at 4: $-15$. The edge value lies between $-22$ and 10. **Difference.** $10-(-22)=\mathbf{32}$.
4b. [NAT] Let $f(x)=2x^3-3x^2-12x+1$ be defined on $[-2,3)$. The absolute maximum value of $f$ minus its absolute minimum value is ______ .
   Answer: 27
   Solution: **Slope.** $f'(x)=6x^2-6x-12=6(x-2)(x+1)$. **Values.** $f(-2)=-3$; $f(-1)=8$; $f(2)=-19$; edge value at 3: $-8$. The edge value lies between $-19$ and 8. **Difference.** $8-(-19)=\mathbf{27}$.

#### Check answers · How many roots in an interval

10. **(c)** $f(3)=27-36+3+6=0$. The others give 4, $-20$ and 10.
11. **(b)** The sign changes, so there is at least one root. The function only falls, so there is at most one.
12. **(a)** The signs at $-2$, 2 and 5 are +, −, +: two changes.
13. **(d)** The signs are +, −, +: one change on the falling piece and one on the rising piece.
