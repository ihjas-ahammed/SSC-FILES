# Give one to each first

## Previous-year question

Suppose that a computer program provides a non-negative and integer-valued random solution to the equation $n_1+n_2+n_3+n_4=20$.

Which of the following is the probability that all of $n_1,n_2,n_3,n_4$ in the provided solution are positive?

- (A) $\binom{19}{3}/\binom{23}{3}$
- (B) $\binom{20}{4}/\binom{24}{4}$
- (C) $\binom{20}{3}/\binom{23}{3}$
- (D) $\binom{19}{4}/\binom{24}{4}$

## Reading

### What counts as a solution

An *integer* is a whole number: …, −2, −1, 0, 1, 2, … A **non-negative solution** of $x_1+x_2+x_3=6$ is ==a list of three integers, each of them 0 or more, whose sum is 6.== So **0 is allowed**. For example, $(4,0,2)$ is one.

![Three bowls with four balls, two balls and no ball.](assets/term-cues/non-negative-solution.jpg)

> [check 1]
> Which list is a non-negative solution of $x_1+x_2+x_3=7$?
> (a) $(5,-1,3)$  (b) $(3,0,4)$  (c) $(2,2,2)$  (d) $(4,4,1)$

> [twin 1]
> Which list is a non-negative solution of $x_1+x_2+x_3=9$?
> (a) $(3,3,2)$  (b) $(10,-1,0)$  (c) $(5,5,1)$  (d) $(0,9,0)$
> Answer: **(d)** $0+9+0=9$, and no entry is below 0. In (a) and (c) the sum is wrong, and (b) has a negative entry.

A **positive solution** is ==a solution in which every number is 1 or more.== Here **0 is not allowed**. *Positive* means greater than 0. *Non-negative* means 0 or greater. The whole question of today is the difference between these two words.

![Three bowls; every bowl holds at least one ball.](assets/term-cues/positive-solution.jpg)

> [check 2 msq]
> Which lists are positive solutions of $x_1+x_2+x_3=6$?
> (a) $(0,3,3)$  (b) $(1,1,4)$  (c) $(6,0,0)$  (d) $(2,2,2)$

> [twin 2]
> Which lists are positive solutions of $x_1+x_2+x_3=8$?
> (a) $(6,1,1)$  (b) $(4,4,0)$  (c) $(3,3,2)$  (d) $(0,0,8)$
> Answer: **(a), (c)** Both have the sum 8 and no zero. (b) and (d) contain a zero.

An **ordered solution** is ==a list in which the place counts: $(1,3)$ and $(3,1)$ are two different solutions.== The first number belongs to $x_1$ and the second to $x_2$, so you may not swap them. In this reading every solution is ordered.

![One and three balls in two bowls, and three and one in two others, with a cross between them.](assets/term-cues/ordered-solution.jpg)

> [check 3]
> How many non-negative solutions does $x_1+x_2=4$ have?
> (a) 3  (b) 4  (c) 6  (d) 5

> [twin 3]
> How many non-negative solutions does $x_1+x_2=6$ have?
> (a) 7  (b) 6  (c) 5  (d) 4
> Answer: **(a)** $x_1$ can be 0, 1, 2, 3, 4, 5 or 6, and then $x_2$ is fixed: 7 solutions.

"Random" means here that every solution has the same chance. Then
$$P(\text{event})=\frac{\text{number of solutions in the event}}{\text{number of all solutions}}.$$

> [see] A random non-negative solution of $x_1+x_2=3$
> | Solution | (0, 3) | (1, 2) | (2, 1) | (3, 0) |
> | --- | --- | --- | --- | --- |
> | All positive? | no | yes | yes | no |
> <->
> All solutions: **4**.
>
> Solutions with only positive numbers: **2**.
>
> The probability that both numbers are positive is $2/4=1/2$.

> [check 4]
> A random non-negative solution of $x_1+x_2=5$ is chosen. What is the probability that both numbers are positive?
> (a) $2/3$  (b) $4/5$  (c) $5/6$  (d) $1/3$

> [twin 4]
> A random non-negative solution of $x_1+x_2=8$ is chosen. What is the probability that both numbers are positive?
> (a) $7/8$  (b) $8/9$  (c) $7/9$  (d) $2/9$
> Answer: **(c)** There are 9 solutions. Only $(0,8)$ and $(8,0)$ contain a zero, so $7/9$.

For more than two numbers a list is too long. You need a way to count choices. A **combination** $\binom{n}{k}$ is ==the number of ways to choose $k$ places out of $n$ places, when the order of the choice does not count.==
$$\binom{n}{k}=\frac{n(n-1)\cdots(n-k+1)}{k(k-1)\cdots1},\qquad\text{for example}\quad\binom{5}{2}=\frac{5\cdot4}{2\cdot1}=10.$$

![Five discs in a row; two of them are lifted out.](assets/term-cues/combination.jpg)

> [check 5]
> What is $\binom{7}{2}$?
> (a) 14  (b) 42  (c) 21  (d) 49

> [twin 5]
> What is $\binom{6}{3}$?
> (a) 18  (b) 20  (c) 120  (d) 216
> Answer: **(b)** $\dfrac{6\cdot5\cdot4}{3\cdot2\cdot1}=\dfrac{120}{6}=20$.

### Draw a solution as a row

**Stars and bars** is a way to ==draw a solution as one row: one star for each unit, and bars that cut the row into groups.== The groups are the numbers $x_1,x_2,\dots$ from left to right. For $k$ numbers you need $k-1$ bars.

![A row of balls with two sticks between them.](assets/term-cues/stars-and-bars.jpg)

![A row of balls that three sticks cut into groups of three, one, four and two.](assets/teach-bars.jpg)

> [check 6]
> Which solution does the row ★★|★★★★|★ show?
> (a) $(1,4,2)$  (b) $(2,6,7)$  (c) $(2,1,4)$  (d) $(2,4,1)$

> [twin 6]
> Which solution does the row ★|★★★|★★ show?
> (a) $(1,3,2)$  (b) $(2,3,1)$  (c) $(1,4,6)$  (d) $(1,2,3)$
> Answer: **(a)** The bars cut the row into groups of 1, 3 and 2 stars.

An **empty group** is ==a group with no star: two bars side by side, or a bar at an end of the row.== It stands for the number 0. So with zeros allowed, a bar may stand anywhere.

![Two sticks stand side by side with nothing between them.](assets/term-cues/empty-box.jpg)

> [check 7]
> Which solution does the row ★★||★★★ show?
> (a) $(2,3,0)$  (b) $(2,0,3)$  (c) $(0,2,3)$  (d) $(2,1,3)$

> [twin 7]
> Which solution does the row |★★★|★ show?
> (a) $(3,0,1)$  (b) $(3,1,0)$  (c) $(0,3,1)$  (d) $(1,3,1)$
> Answer: **(c)** The bar at the left end has no star before it, so $x_1=0$. Then come 3 stars and 1 star.

> [look] Count all non-negative solutions
> Draw each solution of $x_1+\dots+x_k=n$ as a row of $\qa{n}$ stars cut by $\qb{k-1}$ bars. Such a row has
> $$\qa{n}+\qb{k-1}$$
> places, and each place holds a star or a bar. Once we choose the places of the bars, the stars fill the rest. Every choice gives one solution, and every solution comes from one choice. Hence the number of solutions is
> $$\qc{\binom{n+k-1}{k-1}}.$$
> <->
> ![Eleven places in a row; the bars stand at the places 4 and 9; the groups are 3, 4 and 2.](assets/setup-stars.png)
> <#>
> $x_1+x_2+x_3=9$: [[a:9 stars]] and [[b:2 bars]] make 11 places. Choose the 2 places of the bars: [[c:11 · 10 / 2 = 55]] solutions.
>
> Counting solutions is the same as choosing places for the bars.

> [check 8]
> How many non-negative solutions does $x_1+x_2+x_3=6$ have?
> (a) 28  (b) 20  (c) 56  (d) 15

> [twin 8]
> How many non-negative solutions does $x_1+x_2+x_3=4$ have?
> (a) 12  (b) 6  (c) 20  (d) 15
> Answer: **(d)** 4 stars and 2 bars make 6 places, and $\binom{6}{2}=15$.

**The same count in other words.** Equal things that go to different receivers are the same problem: $x_i$ is the number of things that receiver $i$ gets.

> [check 9]
> 10 equal sweets are given to 4 children. A child may get none. In how many ways can this be done?
> (a) 210  (b) 1001  (c) 286  (d) 84

> [twin 9]
> 8 equal pens are given to 3 students. A student may get none. In how many ways can this be done?
> (a) 21  (b) 45  (c) 56  (d) 165
> Answer: **(b)** 8 stars and 2 bars make 10 places, and $\binom{10}{2}=45$.

#### Check answers · What counts as a solution

1. **(b)** $3+0+4=7$, and no entry is below 0. (a) has a negative entry, and in (c) and (d) the sum is wrong.
2. **(b), (d)** Both have the sum 6 and no zero. (a) and (c) contain a zero.
3. **(d)** $x_1$ can be 0, 1, 2, 3 or 4, and then $x_2$ is fixed: 5 solutions.
4. **(a)** There are 6 solutions. Only $(0,5)$ and $(5,0)$ contain a zero, so $4/6=2/3$.
5. **(c)** $\dfrac{7\cdot6}{2\cdot1}=21$.

### Every number at least one

Now 0 is forbidden. Do not look for a new formula. Make the problem smaller, until it is the old one. To **give one first** means: ==hand out 1 unit to each number before you count, then share the rest freely.== After that no number can be 0.

![Four bowls with one ball in each; a heap of other balls waits above.](assets/term-cues/give-one-first.jpg)

![Four bowls get one ball each; the others wait in a jar.](assets/teach-give.jpg)

> [look] Count the positive solutions
> In a positive solution each $x_i$ is at least 1. So we can write
> $$x_i=\qb{1}+\qa{y_i},\qquad \qa{y_i}\ge0.$$
> Adding the $k$ equations gives
> $$\qa{y_1+\dots+y_k}=n-\qb{k}.$$
> This is a non-negative problem with $n-k$ stars. By the count above, it has
> $$\binom{(n-\qb{k})+k-1}{k-1}=\qc{\binom{n-1}{k-1}}$$
> solutions.
> <->
> ![Four boxes: each has one unit from the first round; six free units are shared as 1, 3, 0 and 2.](assets/setup-give.png)
> <#>
> $x_1+x_2+x_3+x_4=10$: [[b:4]] units go out first, and [[a:6]] are left to share freely. That is $\binom{9}{3}=$ [[c:84]].
>
> Positive solutions of the sum $n$ are as many as non-negative solutions of the sum $n-k$.

> [check 10]
> How many positive solutions does $x_1+x_2+x_3=8$ have?
> (a) 45  (b) 21  (c) 28  (d) 56

> [twin 10]
> How many positive solutions does $x_1+x_2+x_3=10$ have?
> (a) 66  (b) 45  (c) 36  (d) 84
> Answer: **(c)** 3 units go out first, 7 are left: $\binom{7+2}{2}=\binom{9}{2}=36$.

You can also see the result directly. A **gap** is ==the space between two neighbouring stars.== When no group may be empty, each gap takes at most one bar, and no bar stands at an end. $n$ stars have $n-1$ gaps, and $k-1$ of them get a bar: $\binom{n-1}{k-1}$.

![Five balls with four spaces between them; two spaces hold a stick.](assets/term-cues/gap.jpg)

> [check 11]
> 9 equal books are put on 4 different shelves, and every shelf gets at least one. In how many ways can this be done?
> (a) 220  (b) 84  (c) 126  (d) 56

> [twin 11]
> 7 equal books are put on 3 different shelves, and every shelf gets at least one. In how many ways can this be done?
> (a) 15  (b) 36  (c) 20  (d) 35
> Answer: **(a)** 7 books in a row have 6 gaps, and 2 of them get a bar: $\binom{6}{2}=15$.

**Other lowest values work in the same way.** If $x_1$ must be at least 3, give 3 units to $x_1$ first. Then share the rest freely.

> [check 12]
> How many integer solutions does $x_1+x_2+x_3=7$ have with $x_1\ge2$, $x_2\ge0$ and $x_3\ge0$?
> (a) 21  (b) 36  (c) 15  (d) 10

> [twin 12]
> How many integer solutions does $x_1+x_2+x_3=8$ have with $x_1\ge3$, $x_2\ge1$ and $x_3\ge0$?
> (a) 45  (b) 21  (c) 28  (d) 15
> Answer: **(d)** $3+1=4$ units go out first, and 4 are left: $\binom{4+2}{2}=15$.

**For a probability you need both counts:** the positive solutions above, all non-negative solutions below. Both have the same $k-1$ at the bottom.

> [check 13]
> A random non-negative solution of $x_1+x_2+x_3=6$ is chosen. What is the probability that all three numbers are positive?
> (a) $5/7$  (b) $1/2$  (c) $5/14$  (d) $3/14$

> [twin 13]
> A random non-negative solution of $x_1+x_2+x_3=5$ is chosen. What is the probability that all three numbers are positive?
> (a) $3/5$  (b) $2/7$  (c) $10/21$  (d) $1/7$
> Answer: **(b)** Positive: $\binom{4}{2}=6$. All: $\binom{7}{2}=21$. So $6/21=2/7$.

A **slack variable** is ==an extra number that takes what is left over.== It turns "at most" into "equal": $x_1+x_2\le n$ is the same as $x_1+x_2+s=n$ with $s\ge0$.

![Three bowls and one extra bowl that takes what is left over.](assets/term-cues/slack-variable.jpg)

> [check 14]
> How many non-negative solutions does $x_1+x_2\le4$ have?
> (a) 5  (b) 15  (c) 10  (d) 20

> [twin 14]
> How many non-negative solutions does $x_1+x_2\le5$ have?
> (a) 6  (b) 15  (c) 56  (d) 21
> Answer: **(d)** With $s$ there are three numbers with the sum 5: $\binom{7}{2}=21$.

```python
# count by trying every list: change n and k and run it again
from itertools import product
from math import comb
n, k = 8, 3
every = [x for x in product(range(n + 1), repeat=k) if sum(x) == n]
positive = [x for x in every if min(x) >= 1]
print("all:", len(every), " formula:", comb(n + k - 1, k - 1))
print("positive:", len(positive), " formula:", comb(n - 1, k - 1))
```

#### Check answers · Draw a solution as a row

6. **(d)** The bars cut the row into groups of 2, 4 and 1 stars.
7. **(b)** The two bars side by side have no star between them, so $x_2=0$.
8. **(a)** 6 stars and 2 bars make 8 places, and $\binom{8}{2}=28$.
9. **(c)** 10 stars and 3 bars make 13 places, and $\binom{13}{3}=286$.

## Practice

1. [NAT] The number of integer solutions of $x_1+x_2+x_3+x_4=12$ in which every $x_i\ge2$ is ______ .
   Answer: 35
   Hint: Make the lowest value 0 first: hand out the forced units before you count.
   Solution: **Give 2 to each first.** $4\cdot2=8$ units go out, and $12-8=4$ are left. **Share the rest freely** among 4 numbers: 4 stars and 3 bars make 7 places. **Count.** $\binom{7}{3}=\mathbf{35}$.
1b. [NAT] The number of integer solutions of $x_1+x_2+x_3=15$ in which every $x_i\ge3$ is ______ .
   Answer: 28
   Solution: **Give 3 to each first.** 9 units go out, and 6 are left. **Share the rest freely** among 3 numbers: 6 stars and 2 bars make 8 places. **Count.** $\binom{8}{2}=\mathbf{28}$.
2. [MCQ] A program gives a random non-negative integer solution of $x_1+x_2+x_3=7$, and every solution has the same chance. What is the probability that **at least one** of the numbers is 0?
   (A) $5/12$
   (B) $7/12$
   (C) $1/3$
   (D) $3/4$
   Answer: B
   Hint: “At least one is 0” is the opposite of “all are positive”.
   Solution: **All solutions.** $\binom{9}{2}=36$. **No zero** means all numbers are positive: $\binom{6}{2}=15$. **At least one zero** is everything else: $36-15=21$. The probability is $21/36=7/12$. Answer **(B)**.
2b. [MCQ] A program gives a random non-negative integer solution of $x_1+x_2+x_3=4$, and every solution has the same chance. What is the probability that **at least one** of the numbers is 0?
   (A) $1/5$
   (B) $2/3$
   (C) $3/5$
   (D) $4/5$
   Answer: D
   Solution: **All solutions.** $\binom{6}{2}=15$. **No zero:** $\binom{3}{2}=3$. **At least one zero:** $15-3=12$. The probability is $12/15=4/5$. Answer **(D)**.
3. [MSQ] Consider the integer solutions of $x_1+x_2+x_3=10$. Which of the following statements is/are correct?
   (A) There are 66 non-negative solutions
   (B) More than half of the non-negative solutions are positive
   (C) Exactly 10 non-negative solutions have $x_1=0$
   (D) There are as many positive solutions as non-negative solutions of $x_1+x_2+x_3=7$
   Answer: A, B, D
   Hint: Test each statement with its own count. For $x_1=0$, one number less is left to share.
   Solution: **All.** $\binom{12}{2}=66$: (A) is true. **Positive.** $\binom{9}{2}=36$, and 36 is more than 33: (B) is true. **$x_1=0$.** Then $x_2+x_3=10$ has 11 solutions, because 0 to 10 are possible: (C) is false. **Give one first.** 3 units go out and 7 are left, so the counts are equal, $\binom{9}{2}=36$: (D) is true. Answer **(A), (B), (D)**.
3b. [MSQ] Consider the integer solutions of $x_1+x_2+x_3=8$. Which of the following statements is/are correct?
   (A) There are 36 non-negative solutions
   (B) More than half of the non-negative solutions are positive
   (C) Exactly 9 non-negative solutions have $x_1=0$
   (D) There are as many positive solutions as non-negative solutions of $x_1+x_2+x_3=5$
   Answer: C, D
   Solution: **All.** $\binom{10}{2}=45$: (A) is false. **Positive.** $\binom{7}{2}=21$, less than half of 45: (B) is false. **$x_1=0$.** $x_2+x_3=8$ has 9 solutions: (C) is true. **Give one first.** 5 units are left, and $\binom{7}{2}=21$: (D) is true. Answer **(C), (D)**.
4. [NAT] The number of integer solutions of $x_1+x_2+x_3\le8$ with $x_1\ge1$, $x_2\ge1$ and $x_3\ge1$ is ______ .
   Answer: 56
   Hint: Turn “at most” into “equal” with one extra number. Which numbers may still be 0?
   Solution: **At most becomes equal.** Add $s\ge0$: $x_1+x_2+x_3+s=8$. **Give one first** to $x_1,x_2,x_3$, but not to $s$, because $s$ may be 0: 5 units are left. **Share them** among 4 numbers: 5 stars and 3 bars make 8 places. **Count.** $\binom{8}{3}=\mathbf{56}$.
4b. [NAT] The number of integer solutions of $x_1+x_2+x_3\le7$ with $x_1\ge1$, $x_2\ge1$ and $x_3\ge1$ is ______ .
   Answer: 35
   Solution: **At most becomes equal.** $x_1+x_2+x_3+s=7$ with $s\ge0$. **Give one first** to $x_1,x_2,x_3$: 4 units are left. **Share them** among 4 numbers: 4 stars and 3 bars make 7 places. **Count.** $\binom{7}{3}=\mathbf{35}$.

#### Check answers · Every number at least one

10. **(b)** 3 units go out first, 5 are left: $\binom{5+2}{2}=\binom{7}{2}=21$.
11. **(d)** 9 books in a row have 8 gaps, and 3 of them get a bar: $\binom{8}{3}=56$.
12. **(a)** 2 units go to $x_1$ first, and 5 are left: $\binom{5+2}{2}=21$.
13. **(c)** Positive: $\binom{5}{2}=10$. All: $\binom{8}{2}=28$. So $10/28=5/14$.
14. **(b)** With $s$ there are three numbers with the sum 4: $\binom{6}{2}=15$.
