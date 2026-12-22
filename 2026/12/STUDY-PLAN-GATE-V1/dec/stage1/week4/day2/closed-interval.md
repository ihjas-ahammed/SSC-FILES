# Check the two ends as well

## Previous-year question

Consider the function

$$f(x)=\frac{x^3}{3}+\frac{7}{2}x^2+10\,x+\frac{133}{2},\quad x\in[-8,0].$$

Which of the following statements is/are correct?

- (A) The maximum value of $f$ is attained at $x=-5$
- (B) The minimum value of $f$ is attained at $x=-2$
- (C) The maximum value of $f$ is $\dfrac{133}{2}$
- (D) The minimum value of the derivative of $f$ is attained at $x=-\dfrac{7}{2}$

## Reading

### Highest and lowest on a closed interval

The symbol $\in$ means "is in". A **closed interval** $[a,b]$ is ==the set of all numbers from $a$ to $b$, with $a$ and $b$ included.== The open interval $(a,b)$ leaves both of them out, and $(a,b]$ leaves out only $a$. A square bracket keeps the number beside it; a round bracket drops it.

![A walkway plank between two solid end posts; the plank reaches both posts.](assets/term-cues/closed-interval.jpg)

> [check 1]
> Which number lies in $[-3,4]$ but not in $(-3,4)$?
> (a) $-4$  (b) $4$  (c) $0$  (d) $5$

> [twin 1]
> Which number lies in $[-1,6]$ but not in $(-1,6)$?
> (a) $0$  (b) $7$  (c) $-1$  (d) $3$
> Answer: **(c)** $-1$ is an end of the interval. The square bracket keeps it and the round bracket drops it.

An **endpoint** is ==a number at the end of the interval: $a$ or $b$.== Every other number of $[a,b]$ is an *interior point*: it has room on both sides. At an endpoint there is room on one side only.

![A walkway plank whose last tile at the right end is copper; the other tiles are pale.](assets/term-cues/endpoint.jpg)

> [check 2]
> A function is defined on $[-2,6]$. What are the endpoints?
> (a) only $-2$  (b) only $6$  (c) $-2$ and $6$  (d) $0$ and $6$

> [twin 2]
> A function is defined on $[1,9]$. What are the endpoints?
> (a) $1$ and $9$  (b) only $9$  (c) $0$ and $9$  (d) only $1$
> Answer: **(a)** The endpoints are the two ends of the interval, 1 and 9.

The **absolute maximum** of $f$ on a set is ==the largest value $f(x)$ for $x$ in that set.== It is a value of $f$. The point $x$ where $f$ takes this value is where the maximum **is attained**.

![Five columns of different heights on a plank; a small flag stands on the tallest one.](assets/term-cues/absolute-maximum.jpg)

> [check 3]
> What is the absolute maximum of $f(x)=x^2$ on $[-1,3]$?
> (a) $1$  (b) $3$  (c) $0$  (d) $9$

> [twin 3]
> What is the absolute maximum of $f(x)=x^2$ on $[-4,2]$?
> (a) $4$  (b) $16$  (c) $2$  (d) $0$
> Answer: **(b)** $f(-4)=16$ and $f(2)=4$. The larger value is 16, at the left end.

The **absolute minimum** of $f$ on a set is ==the smallest value $f(x)$ for $x$ in that set.==

![Five columns of different heights; a small ball rests on the shortest one.](assets/term-cues/absolute-minimum.jpg)

> [check 4]
> At which $x$ is the absolute minimum of $f(x)=x^2$ on $[1,4]$ attained?
> (a) $x=1$  (b) $x=0$  (c) $x=4$  (d) $x=2$

> [twin 4]
> At which $x$ is the absolute minimum of $f(x)=x^2$ on $[-5,-2]$ attained?
> (a) $x=-5$  (b) $x=0$  (c) $x=-3$  (d) $x=-2$
> Answer: **(d)** $x=0$ is not in the interval. On $[-5,-2]$ the value $x^2$ falls as $x$ moves right, so the smallest value is $f(-2)=4$.

**The set decides the answer.** The same formula has different extremes on different sets.

> [see] One formula, y = x², on four sets
> | Set of allowed $x$ | Absolute maximum | Absolute minimum |
> | --- | --- | --- |
> | $[0,2]$ | 4 at $x=2$ | 0 at $x=0$ |
> | $(0,2]$ | 4 at $x=2$ | none |
> | $(0,2)$ | none | none |
> | all real $x$ | none | 0 at $x=0$ |
> <->
> On $(0,2]$ the values come as close to 0 as we like, but $x=0$ is not allowed, so no $x$ gives the value 0. **A value that is never taken is not a minimum.**

A curve without a break (a *continuous* function) on a **closed** interval always has both an absolute maximum and an absolute minimum. Every polynomial is continuous.

> [check 5 msq]
> On which sets does $f(x)=x^2$ have an absolute maximum?
> (a) $[0,3]$  (b) $(0,3)$  (c) $(0,3]$  (d) all real $x$

> [twin 5]
> On which sets does $f(x)=x^2$ have an absolute minimum?
> (a) $[0,5]$  (b) $(0,5)$  (c) $(0,5]$  (d) all real $x$
> Answer: **(a), (d)** The value 0 is taken only at $x=0$. The sets $[0,5]$ and "all real $x$" contain 0. The other two leave it out.

### Compare the ends with the flat points

Where can a maximum or a minimum sit? At an interior point where the slope is not 0, the curve rises on one side and falls on the other. Then a neighbour is higher and another is lower, so this point is not an extreme. Only two kinds of point are left.

A **critical point** is ==an interior point $c$ where $f'(c)=0$ or $f'(c)$ does not exist.== Here $f'$ is the derivative of $f$: its value is the slope of the curve. For a polynomial, $f'$ always exists, so its critical points are the roots of $f'$ **inside** the interval.

![A road that rises to a level crest and falls again; a flat tile lies level on the crest.](assets/term-cues/critical-point.jpg)

> [check 6]
> $f'(x)=(x-1)(x-6)$ on the interval $[0,4]$. Which critical points does $f$ have there?
> (a) $1$ and $6$  (b) only $6$  (c) only $1$  (d) $0$ and $4$

> [twin 6]
> $f'(x)=(x+3)(x-2)$ on the interval $[-1,5]$. Which critical points does $f$ have there?
> (a) only $2$  (b) $-3$ and $2$  (c) only $-3$  (d) $-1$ and $5$
> Answer: **(a)** The roots are $-3$ and $2$, and $-3$ is not in $[-1,5]$. The ends $-1$ and $5$ are endpoints, not critical points.

The **candidate list** is ==the two endpoints together with every critical point inside the interval.== The absolute maximum and the absolute minimum are always on this list.

![A tray with four pegs: two at the ends and two in the middle.](assets/term-cues/candidate-list.jpg)

> [check 7]
> $f'(x)=(x+1)(x-3)$ on $[-4,5]$. How many points are on the candidate list?
> (a) 2  (b) 4  (c) 3  (d) 5

> [twin 7]
> $f'(x)=(x+1)(x-3)$ on $[0,5]$. How many points are on the candidate list?
> (a) 2  (b) 4  (c) 5  (d) 3
> Answer: **(d)** The list is 0, 3, 5. The root $-1$ is outside $[0,5]$.

**The closed interval method.**

1. **Find $f'$ and its roots.** Keep only the roots inside the interval.
2. **Write the candidate list:** the two endpoints and those roots.
3. **Compute $f$, not $f'$, at each candidate.** The largest value is the absolute maximum and the smallest is the absolute minimum.

> [see] f(x) = x³ − 3x on [−2, 3]
> $f'(x)=3x^2-3=3(x-1)(x+1)$, with roots $-1$ and $1$, both inside.
>
> | Candidate $x$ | Kind | $f(x)$ |
> | --- | --- | --- |
> | $-2$ | end | $-2$ |
> | $-1$ | flat | $2$ |
> | $1$ | flat | $-2$ |
> | $3$ | end | $18$ |
> <->
> The absolute maximum is **18, at the end** $x=3$. The local maximum at $-1$ has the value 2 only. The absolute minimum is $-2$, attained at **two** points: $x=-2$ and $x=1$.

![A path between two end posts: it climbs to a hump, dips, then climbs to the right post, the highest place, where a flag stands.](assets/teach-path.jpg)

> [graph] closed Another interval, other highest and lowest points

> [check 8]
> $f(x)=2x^3-3x^2-12x+5$ on $[-3,4]$ has these candidate values.
>
> | $x$ | $-3$ | $-1$ | $2$ | $4$ |
> | --- | --- | --- | --- | --- |
> | $f(x)$ | $-40$ | $12$ | $-15$ | $37$ |
>
> What is the absolute minimum value of $f$?
> (a) $-40$  (b) $-15$  (c) $-3$  (d) $2$

> [twin 8]
> $f(x)=2x^3-3x^2-12x+5$ on $[-2,3]$ has these candidate values.
>
> | $x$ | $-2$ | $-1$ | $2$ | $3$ |
> | --- | --- | --- | --- | --- |
> | $f(x)$ | $1$ | $12$ | $-15$ | $-4$ |
>
> What is the absolute minimum value of $f$?
> (a) $-4$  (b) $1$  (c) $-15$  (d) $2$
> Answer: **(c)** The smallest number in the $f(x)$ row is $-15$. The number 2 is the point where it is attained.

**A value or a point?** "The maximum value is …" asks for $f(x)$. "The maximum is attained at …" asks for $x$. Read each option for this word before you compare numbers.

> [check 9 msq]
> $g(x)=x^3-12x$ on $[-3,5]$ has these candidate values.
>
> | $x$ | $-3$ | $-2$ | $2$ | $5$ |
> | --- | --- | --- | --- | --- |
> | $g(x)$ | $9$ | $16$ | $-16$ | $65$ |
>
> Which statements are true?
> (a) the maximum is attained at $x=-2$  (b) the maximum value of $g$ is $65$  (c) the minimum is attained at $x=2$  (d) the minimum value of $g$ is $2$

> [twin 9]
> $g(x)=x^3-12x$ on $[-5,3]$ has these candidate values.
>
> | $x$ | $-5$ | $-2$ | $2$ | $3$ |
> | --- | --- | --- | --- | --- |
> | $g(x)$ | $-65$ | $16$ | $-16$ | $-9$ |
>
> Which statements are true?
> (a) the maximum value of $g$ is $16$  (b) the maximum is attained at $x=3$  (c) the minimum is attained at $x=-5$  (d) the minimum value of $g$ is $-16$
> Answer: **(a), (c)** The largest value is 16, at $x=-2$. The smallest is $-65$, at the left end $x=-5$.

#### Check answers · Highest and lowest on a closed interval

1. **(b)** $4$ is an end: $[-3,4]$ keeps it and $(-3,4)$ drops it. The number 0 is in both sets.
2. **(c)** The two ends are $-2$ and $6$.
3. **(d)** $f(-1)=1$ and $f(3)=9$. The larger value is 9.
4. **(a)** On $[1,4]$, $x^2$ rises, so its smallest value is $f(1)=1$. The point $x=0$ is not in the interval.
5. **(a), (c)** The value 9 is taken at $x=3$, which is in $[0,3]$ and in $(0,3]$. On $(0,3)$ the values come close to 9 and never reach it. On all real $x$ they grow without end.

### The slope has a minimum too

The derivative $f'$ is a function of $x$ like any other, so it has its own maximum and minimum on the interval. To find them, use the same method on $f'$: differentiate $f'$ and look for flat points of $f'$.

The **second derivative** $f''$ is ==the derivative of $f'$: it tells how the slope changes.== Where $f''>0$ the slope is increasing; where $f''<0$ it is decreasing.

![Two curved ramps: a valley that holds a ball, where the slope increases, and a hill, where the slope decreases.](assets/term-cues/second-derivative.jpg)

> [check 10]
> $f'(x)=x^2+4x+1$. What is $f''(x)$?
> (a) $2x$  (b) $x+4$  (c) $2x+1$  (d) $2x+4$

> [twin 10]
> $f'(x)=3x^2-6x+2$. What is $f''(x)$?
> (a) $6x-6$  (b) $3x-6$  (c) $6x+2$  (d) $6x$
> Answer: **(a)** $3\cdot2x-6=6x-6$. The constant 2 gives 0.

If $f$ is a cubic, then $f'(x)=ax^2+bx+c$ is a parabola. The **vertex** of the parabola is ==its lowest point when $a>0$, or its highest point when $a<0$.== There the parabola is flat.

![A U-shaped channel with a ball resting at its lowest point.](assets/term-cues/vertex.jpg)

> [look] Where the vertex of ax² + bx + c is
> $$\begin{aligned}&y=ax^2+bx+c &&\text{the parabola}\\ &y'=2ax+b &&\text{its slope}\\ &2ax+b=0 &&\text{flat at the vertex}\\ &x=-\tfrac{b}{2a} &&\text{solve for }x\end{aligned}$$
> Example: $x^2-6x+1$ has its vertex at $x=-\tfrac{-6}{2}=3$. This is also half-way between the two roots, when there are roots.

![A U-shaped channel with a ball at its lowest point and a rod that marks the middle; both arms are equally high.](assets/teach-channel.jpg)

> [check 11]
> At which $x$ does $y=x^2+6x+8$ take its smallest value?
> (a) $-3$  (b) $3$  (c) $-6$  (d) $8$

> [twin 11]
> At which $x$ does $y=x^2-10x+4$ take its smallest value?
> (a) $-5$  (b) $10$  (c) $5$  (d) $4$
> Answer: **(c)** $x=-\tfrac{-10}{2}=5$.

An **inflection point** of $f$ is ==a point where $f''$ changes sign: the curve stops bending one way and starts to bend the other way.== For a cubic with a positive $x^3$ term, the slope $f'$ has its smallest value exactly there.

![An S-shaped ramp with a pin where the bend changes from cap to cup.](assets/term-cues/inflection-point.jpg)

> [check 12]
> $f(x)=\dfrac{x^3}{3}-2x^2+x$ on all real $x$. At which $x$ is the slope $f'(x)$ smallest?
> (a) $0$  (b) $2$  (c) $4$  (d) $-2$

> [twin 12]
> $f(x)=\dfrac{x^3}{3}+3x^2+x$ on all real $x$. At which $x$ is the slope $f'(x)$ smallest?
> (a) $3$  (b) $-6$  (c) $0$  (d) $-3$
> Answer: **(d)** $f'(x)=x^2+6x+1$ and $f''(x)=2x+6=0$ at $x=-3$.

**The vertex must be allowed too.** If the vertex of $f'$ is outside the interval, the smallest slope sits at an endpoint. So use the full candidate list for $f'$ as well.

> [check 13]
> $f'(x)=x^2-8x+3$ on $[0,3]$. At which $x$ is the minimum of $f'$ attained?
> (a) $4$  (b) $0$  (c) $1$  (d) $3$

> [twin 13]
> $f'(x)=x^2+2x+5$ on $[0,4]$. At which $x$ is the minimum of $f'$ attained?
> (a) $-1$  (b) $0$  (c) $4$  (d) $1$
> Answer: **(b)** The vertex $x=-1$ is outside $[0,4]$. On $[0,4]$ the parabola rises, so its smallest value is at $x=0$.

> [card] Extremes on a closed interval
> 1. **Look at the allowed set first.** Example: $x^2$ on $[1,4]$ has its minimum at 1, not at 0.
> 2. **Factor $f'$ and keep only the roots inside.** Example: $(x-1)(x-6)$ on $[0,4]$ leaves $x=1$.
> 3. **Compare $f$ at both ends and at those roots.** Example: $x^3-3x$ on $[-2,3]$ gives $-2,\,2,\,-2,\,18$.
> 4. **Separate the value from the point.** Example: the maximum value is 18; it is attained at $x=3$.
> 5. **For the extremes of $f'$, use $f''=0$ and the ends.** Example: $x^2-6x+1$ is smallest at $x=3$.

#### Check answers · Compare the ends with the flat points

6. **(c)** The roots are 1 and 6. Only 1 is inside $[0,4]$.
7. **(b)** The list is $-4$, $-1$, $3$, $5$: two ends and two critical points.
8. **(a)** The smallest number in the $f(x)$ row is $-40$, at the left end. The local minimum $-15$ is larger.
9. **(b), (c)** The largest value is 65, at the end $x=5$. The smallest is $-16$, and the point is $x=2$. So (a) names the wrong point and (d) names the point as a value.

## Practice

> [card] Extremes on a closed interval
> 1. **Look at the allowed set first.** Example: $x^2$ on $[1,4]$ has its minimum at 1, not at 0.
> 2. **Factor $f'$ and keep only the roots inside.** Example: $(x-1)(x-6)$ on $[0,4]$ leaves $x=1$.
> 3. **Compare $f$ at both ends and at those roots.** Example: $x^3-3x$ on $[-2,3]$ gives $-2,\,2,\,-2,\,18$.
> 4. **Separate the value from the point.** Example: the maximum value is 18; it is attained at $x=3$.
> 5. **For the extremes of $f'$, use $f''=0$ and the ends.** Example: $x^2-6x+1$ is smallest at $x=3$.

1. [MSQ] Consider the function $f(x)=\dfrac{x^3}{3}-x^2-8x+10$, $x\in[-3,6]$. Which of the following statements is/are correct?
   (A) The maximum value of $f$ is attained at $x=-2$
   (B) The minimum value of $f$ is attained at $x=-3$
   (C) The minimum value of $f$ is equal to $-2$
   (D) The minimum value of $f'$ is attained at $x=1$
   Answer: A, D
   Solution: **Differentiate.** $f'(x)=x^2-2x-8=(x-4)(x+2)$. Both roots, $-2$ and $4$, are inside. **Candidates.** $f(-3)=16$, $f(-2)=\tfrac{58}{3}\approx19.3$, $f(4)=-\tfrac{50}{3}\approx-16.7$, $f(6)=-2$. **Compare.** The largest value is at $x=-2$: (A) is true. The smallest is $-\tfrac{50}{3}$ at $x=4$: (B) and (C) are false. **Slope.** $f''(x)=2x-2=0$ at $x=1$, inside the interval, and $f'$ is a parabola that opens upward: (D) is true. Answer **(A), (D)**.
1b. [MSQ] Consider the function $f(x)=\dfrac{x^3}{3}-2x^2-5x+4$, $x\in[-2,9]$. Which of the following statements is/are correct?
   (A) The maximum value of $f$ is attained at $x=-1$
   (B) The maximum value of $f$ is equal to $40$
   (C) The minimum value of $f$ is attained at $x=5$
   (D) The minimum value of $f'$ is attained at $x=5$
   Answer: B, C
   Solution: **Differentiate.** $f'(x)=x^2-4x-5=(x-5)(x+1)$. **Candidates.** $f(-2)=\tfrac{10}{3}$, $f(-1)=\tfrac{20}{3}$, $f(5)=-\tfrac{88}{3}$, $f(9)=40$. The maximum is 40, at the end $x=9$, and the minimum is at $x=5$. **Slope.** $f''(x)=2x-4=0$ at $x=2$, so (D) is false. Answer **(B), (C)**.
2. [NAT] Let $f(x)=2x^3-9x^2+12x$ for $x\in[0,3]$. The absolute maximum value of $f$ is ______ .
   Answer: 9
   Solution: **Differentiate.** $f'(x)=6x^2-18x+12=6(x-1)(x-2)$. **Candidates.** $f(0)=0$, $f(1)=5$, $f(2)=4$, $f(3)=54-81+36=9$. The largest value is **9**, at the end $x=3$. The local maximum value 5 is the trap.
2b. [NAT] Let $f(x)=2x^3-9x^2+12x$ for $x\in[0,2]$. The absolute maximum value of $f$ is ______ .
   Answer: 5
   Solution: **Same function, smaller set.** The candidates are now 0, 1, 2, with $f(0)=0$, $f(1)=5$, $f(2)=4$. The largest value is **5**, at $x=1$. The point $x=3$ is no longer allowed.
3. [MCQ] Let $f(x)=x^3-6x^2+9x+2$ for $x\in[-1,4]$. At which points is the absolute maximum of $f$ attained?
   (A) only at $x=1$
   (B) only at $x=4$
   (C) at $x=1$ and $x=4$
   (D) at $x=1$ and $x=3$
   Answer: C
   Solution: **Differentiate.** $f'(x)=3x^2-12x+9=3(x-1)(x-3)$. **Candidates.** $f(-1)=-14$, $f(1)=6$, $f(3)=2$, $f(4)=64-96+36+2=6$. The largest value, 6, is taken at a flat point **and** at an end: $x=1$ and $x=4$. Answer **(C)**.
3b. [MCQ] Let $f(x)=x^3-3x+1$ for $x\in[-2,1]$. At which points is the absolute minimum of $f$ attained?
   (A) only at $x=-2$
   (B) at $x=-2$ and $x=1$
   (C) only at $x=1$
   (D) at $x=-1$ and $x=1$
   Answer: B
   Solution: **Candidates.** $f'(x)=3(x-1)(x+1)$, so the list is $-2$, $-1$, $1$. The values are $f(-2)=-1$, $f(-1)=3$, $f(1)=-1$. The smallest value, $-1$, is taken at both ends. Answer **(B)**.
4. [NAT] Let $f(x)=\dfrac{x^3}{3}-x^2-3x+1$ for $x\in[-2,6]$. The absolute maximum of $f$ is attained at $x=a$ and the absolute minimum at $x=b$. Find $a$ and $b$. (Answer format: a,b in this order)
   Answer: 6,3 ordered
   Solution: **Differentiate.** $f'(x)=x^2-2x-3=(x-3)(x+1)$. **Candidates.** $f(-2)=\tfrac13$, $f(-1)=\tfrac83$, $f(3)=-8$, $f(6)=72-36-18+1=19$. The maximum is at the end, $a=6$, and the minimum at the flat point, $b=3$. Answer **6,3**.
4b. [NAT] Let $f(x)=\dfrac{x^3}{3}-x^2-3x+1$ for $x\in[-4,2]$. The absolute maximum of $f$ is attained at $x=a$ and the absolute minimum at $x=b$. Find $a$ and $b$. (Answer format: a,b in this order)
   Answer: -1,-4 ordered
   Solution: **Candidates.** The root 3 is outside $[-4,2]$, so the list is $-4$, $-1$, $2$. The values are $f(-4)=-\tfrac{73}{3}$, $f(-1)=\tfrac83$, $f(2)=-\tfrac{19}{3}$. So $a=-1$ and $b=-4$. Answer **-1,-4**.

#### Check answers · The slope has a minimum too

10. **(d)** The derivative of $x^2$ is $2x$, that of $4x$ is 4, and that of 1 is 0.
11. **(a)** $x=-\tfrac{6}{2}=-3$.
12. **(b)** $f'(x)=x^2-4x+1$ and $f''(x)=2x-4=0$ at $x=2$.
13. **(d)** The vertex $x=4$ is outside $[0,3]$. On $[0,3]$ the parabola still falls, so its smallest value is at the right end, $x=3$.
