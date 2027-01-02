# All pairs together know the spread

## Previous-year question

For a given data set $\{x_1,x_2,\dots,x_n\}$, where $n=100$, it is known that

$$\frac{1}{2000}\sum_{i=1}^{n}\sum_{j=1}^{n}(x_i-x_j)^2=99$$

Let us denote $\bar x=\frac1n\sum_{i=1}^{n}x_i$. The value of $\frac{1}{99}\sum_{i=1}^{n}(x_i-\bar x)^2$ is ______ . (Answer in integer)

## Reading

### How far from the mean

The **mean** $\bar x$ is ==the sum of all values divided by their number $n$.== The data 1, 3, 8 have the mean $\frac{12}{3}=4$.

![A level beam in balance on one support, with three weights on it.](assets/term-cues/mean.jpg)

The **deviation** of a value is ==the value minus the mean: $d_i=x_i-\bar x$.== For 1, 3, 8 the deviations are −3, −1 and 4. All deviations together always add to 0.

![A mark on a rod and one point at a distance from it.](assets/term-cues/deviation.jpg)

> [check 1]
> The data are 2, 4 and 9. What is the deviation of the value 9?
> (a) 5  (b) 4  (c) 9  (d) −4

> [twin 1]
> The data are 3, 5 and 10. What is the deviation of the value 3?
> (a) 3  (b) −2  (c) 6  (d) −3
> Answer: **(d)** The mean is 6, and $3-6=-3$.

> [check 2]
> Three values have a mean. Two of the deviations are −5 and 2. What is the third one?
> (a) 3  (b) −3  (c) 7  (d) 0

> [twin 2]
> Four values have a mean. Three of the deviations are −1, −4 and 3. What is the fourth one?
> (a) −2  (b) 8  (c) 2  (d) 0
> Answer: **(c)** The four deviations add to 0, and $-1-4+3=-2$.

Because the deviations cancel, we square them first. The **sum of squares** $S$ is ==the sum of all squared deviations: $S=\sum(x_i-\bar x)^2$.== For 1, 3, 8 it is $9+1+16=26$.

![Three square tiles of different sizes in one row.](assets/term-cues/sum-of-squares.jpg)

> [check 3]
> What is the sum of squares $S$ of the data 1, 5 and 6?
> (a) 62  (b) 9  (c) 0  (d) 14

> [twin 3]
> What is the sum of squares $S$ of the data 1, 2 and 9?
> (a) 86  (b) 38  (c) 12  (d) 0
> Answer: **(b)** The mean is 4, and $9+4+25=38$.

You do not need the single deviations. The **square shortcut** is ==$S=\sum x_i^2-n\,\bar x^2$: add the squares of the values, then take away $n$ times the squared mean.== For 1, 3, 8: $74-3\cdot16=26$.

![A long path with many bends and a straight one between the same two points.](assets/term-cues/square-shortcut.jpg)

> [check 4]
> Four values have $\sum x_i=12$ and $\sum x_i^2=50$. What is $S$?
> (a) 38  (b) 41  (c) 14  (d) 26

> [twin 4]
> Five values have $\sum x_i=20$ and $\sum x_i^2=100$. What is $S$?
> (a) 20  (b) 80  (c) 16  (d) 84
> Answer: **(a)** The mean is 4, and $100-5\cdot16=20$.

### Compare every value with every value

Now we do not use the mean at all. We take two values and look at their difference.

An **ordered pair** $(i,j)$ is ==a choice of a first and a second place: $(1,2)$ and $(2,1)$ are two pairs, and $(1,1)$ counts too.== So $n$ values give $n^2$ ordered pairs.

![Two pegs with one arrow in each direction.](assets/term-cues/ordered-pair.jpg)

A **double sum** $\sum_i\sum_j$ ==adds one term for every ordered pair: all cells of a square table.==

![A square board of three by three tiles; the diagonal is grey.](assets/term-cues/double-sum.jpg)

> [see] All squared differences of 1, 3, 8
> | $(x_i-x_j)^2$ | 1 | 3 | 8 |
> | --- | --- | --- | --- |
> | **1** | 0 | 4 | 49 |
> | **3** | 4 | 0 | 25 |
> | **8** | 49 | 25 | 0 |
> <->
> **The diagonal is 0:** a value has no distance to itself.
>
> **Both sides are equal:** the order does not change a square.
>
> **All nine cells:** $2\cdot(4+49+25)=156$. And $2\cdot3\cdot26=156$ too.

> [check 5]
> How many terms does the double sum $\sum_i\sum_j(x_i-x_j)^2$ have for $n=4$ values?
> (a) 16  (b) 4  (c) 6  (d) 12

> [twin 5]
> How many terms does the double sum $\sum_i\sum_j(x_i-x_j)^2$ have for $n=6$ values?
> (a) 12  (b) 30  (c) 36  (d) 15
> Answer: **(c)** Six rows with six cells each.

> [check 6]
> What is $\sum_i\sum_j(x_i-x_j)^2$ for the two values 2 and 5?
> (a) 9  (b) 18  (c) 36  (d) 6

> [twin 6]
> What is $\sum_i\sum_j(x_i-x_j)^2$ for the two values 3 and 7?
> (a) 16  (b) 64  (c) 8  (d) 32
> Answer: **(d)** The pairs $(1,2)$ and $(2,1)$ give 16 each, the other two give 0.

The **pair rule** joins the two ways: ==the double sum of all squared differences is $2n$ times the sum of squares, $\sum_i\sum_j(x_i-x_j)^2=2nS$.==

![Many threads between points on one side, one bundle on the other side.](assets/term-cues/pair-rule.jpg)

![Five points, every two of them joined; beside it the same five points, each joined only to the mean.](assets/setup-threads.png)

> [look] Why the pairs know the sum of squares
> Write $d_i=x_i-\bar x$ for the deviations. The mean cancels in every difference:
> $$x_i-x_j=(x_i-\bar x)-(x_j-\bar x)=\qa{d_i}-\qb{d_j}.$$
> Square it:
> $$(x_i-x_j)^2=\qa{d_i^2}-2\,\qa{d_i}\qb{d_j}+\qb{d_j^2}.$$
> Now add over all ordered pairs. For a fixed $i$ there are $n$ choices of $j$, so every square comes $n$ times:
> $$\sum_i\sum_j\qa{d_i^2}=n\,\qc{S},\qquad\sum_i\sum_j\qb{d_j^2}=n\,\qc{S}.$$
> In the middle part take $d_i$ out of the inner sum. What is left is the sum of all deviations, and this is 0:
> $$\sum_i\sum_j\qa{d_i}\qb{d_j}=\sum_i\qa{d_i}\Big(\sum_j\qb{d_j}\Big)=\sum_i\qa{d_i}\cdot\qd{0}=\qd{0}.$$
> Only the two outer parts stay:
> $$\sum_i\sum_j(x_i-x_j)^2=2n\,\qc{S}.$$
> <->
> ![The values 14, 17, 29 on a line with their mean 20; the difference of 29 and 14 is made of two deviations.](assets/setup-pairs.png)
> <#>
> For 14, 17, 29 the mean is 20 and $S=36+9+81=$ [[c:126]]. The pairs give $2\cdot(9+225+144)=756$, and $2\cdot3\cdot126=756$ too.
>
> The **double sum** knows nothing about the mean. The **pair rule** still gives you $S$.

> [check 7]
> Four values have the sum of squares $S=10$. What is $\sum_i\sum_j(x_i-x_j)^2$?
> (a) 40  (b) 20  (c) 80  (d) 160

> [twin 7]
> Five values have the sum of squares $S=6$. What is $\sum_i\sum_j(x_i-x_j)^2$?
> (a) 60  (b) 30  (c) 12  (d) 150
> Answer: **(a)** $2\cdot5\cdot6=60$.

> [check 8 msq]
> Every value of a data set is increased by 5. Which statements are true?
> (a) The mean increases by 5.  (b) $S$ stays the same.  (c) $\sum_i\sum_j(x_i-x_j)^2$ stays the same.  (d) Every deviation increases by 5.

> [twin 8]
> Every value of a data set is doubled, and the values are not all equal. Which statements are true?
> (a) The deviations double.  (b) $S$ doubles.  (c) $\sum_i\sum_j(x_i-x_j)^2$ becomes 4 times as large.  (d) $S$ stays the same.
> Answer: **(a), (c)** Differences double, so their squares become 4 times as large, and $S$ too.

#### Check answers · How far from the mean

1. **(b)** The mean is 5, and $9-5=4$.
2. **(a)** The three deviations add to 0, and $-5+2=-3$.
3. **(d)** The mean is 4, and $9+1+4=14$.
4. **(c)** The mean is 3, and $50-4\cdot9=14$.

### Divide by n or by n − 1

$S$ grows with the number of values. To compare data sets, divide it.

The **variance** of a complete data set is ==$\frac Sn$: the mean of the squared deviations.==

![One big tile is cut into equal strips, one for each value.](assets/term-cues/variance.jpg)

The **sample variance** $s^2$ is ==$\frac{S}{n-1}$: it is used when the data are only a sample.== It divides by one less, so it is a little larger.

![A row of pegs; the last one stands apart.](assets/term-cues/sample-variance.jpg)

> [graph] spread Squared distances from a point c

> [check 9]
> Five values have $S=40$. What is their sample variance?
> (a) 8  (b) 40  (c) 20  (d) 10

> [twin 9]
> Five values have $S=30$. What is their variance when you divide by $n$?
> (a) 7.5  (b) 6  (c) 30  (d) 5
> Answer: **(b)** $\frac{30}{5}=6$. The sample variance would be $\frac{30}{4}=7.5$.

> [check 10]
> Five values have $\sum_i\sum_j(x_i-x_j)^2=120$. What is their sample variance?
> (a) 3  (b) 12  (c) 24  (d) 30

> [twin 10]
> Four values have $\sum_i\sum_j(x_i-x_j)^2=96$. What is their sample variance?
> (a) 12  (b) 24  (c) 4  (d) 3
> Answer: **(c)** $S=\frac{96}{8}=12$, and $\frac{12}{3}=4$.

Sometimes each pair is taken only once, with $i<j$. This **half sum** is ==half of the double sum: $\sum_{i<j}(x_i-x_j)^2=nS$.==

![A square board; only the tiles above its diagonal are coloured.](assets/term-cues/half-sum.jpg)

> [check 11]
> Six values have $\sum_{i<j}(x_i-x_j)^2=60$. What is $S$?
> (a) 5  (b) 12  (c) 10  (d) 360

> [twin 11]
> Seven values have $\sum_{i<j}(x_i-x_j)^2=84$. What is $S$?
> (a) 6  (b) 14  (c) 84  (d) 12
> Answer: **(d)** The half sum is $nS$, and $\frac{84}{7}=12$.

The **standard deviation** $s$ is ==the square root of the variance.== It has the same unit as the values.

![One square tile; one of its sides is marked.](assets/term-cues/standard-deviation.jpg)

> [check 12]
> Thirteen values have $S=48$. What is the standard deviation $s$ of this sample?
> (a) 4  (b) 2  (c) 16  (d) 3

> [twin 12]
> Eleven values have $S=90$. What is the standard deviation $s$ of this sample?
> (a) 3  (b) 9  (c) 81  (d) 10
> Answer: **(a)** $s^2=\frac{90}{10}=9$, so $s=3$.

> [check 13]
> Every value of a sample is multiplied by 3. What happens to the sample variance?
> (a) It stays the same.  (b) It is multiplied by 3.  (c) It is multiplied by 6.  (d) It is multiplied by 9.

> [twin 13]
> Every value of a sample is increased by 7. What happens to the sample variance?
> (a) It increases by 49.  (b) It stays the same.  (c) It increases by 7.  (d) It is multiplied by 7.
> Answer: **(b)** The mean increases by 7 as well, so no deviation changes.

#### Check answers · Compare every value with every value

5. **(a)** Four rows with four cells each.
6. **(b)** The pairs $(1,2)$ and $(2,1)$ give 9 each, the other two give 0.
7. **(c)** $2\cdot4\cdot10=80$.
8. **(a), (b), (c)** The mean moves with the values, so no deviation and no difference changes.

## Practice

1. [NAT] A data set has $n=50$ values, and $\frac{1}{1000}\sum_i\sum_j(x_i-x_j)^2=98$. The value of $\frac{1}{49}\sum_i(x_i-\bar x)^2$ is ______ .
   Answer: 20
   Hint: Multiply to get the double sum alone. Then the pair rule gives $S$.
   Solution: **Double sum.** $1000\cdot98=98000$. **Pair rule.** $S=\frac{98000}{2\cdot50}=980$. **Divide.** $\frac{980}{49}=\mathbf{20}$.
1b. [NAT] A data set has $n=20$ values, and $\frac{1}{400}\sum_i\sum_j(x_i-x_j)^2=57$. The value of $\frac{1}{19}\sum_i(x_i-\bar x)^2$ is ______ .
   Answer: 30
   Solution: **Double sum.** $400\cdot57=22800$. **Pair rule.** $S=\frac{22800}{2\cdot20}=570$. **Divide.** $\frac{570}{19}=\mathbf{30}$.
2. [NAT] A sample of 5 values has $\sum x_i=30$ and $\sum x_i^2=210$. Its sample variance is ______ .
   Answer: 7.5
   Hint: Find the mean first. Then use the square shortcut.
   Solution: **Mean.** $\frac{30}{5}=6$. **Shortcut.** $S=210-5\cdot36=30$. **Divide by $n-1$.** $\frac{30}{4}=\mathbf{7.5}$.
2b. [NAT] A sample of 6 values has $\sum x_i=12$ and $\sum x_i^2=54$. Its sample variance is ______ .
   Answer: 6
   Solution: **Mean.** $\frac{12}{6}=2$. **Shortcut.** $S=54-6\cdot4=30$. **Divide by $n-1$.** $\frac{30}{5}=\mathbf{6}$.
3. [MSQ] A data set has $n\ge2$ values that are not all equal. Which of the following statements is/are ALWAYS correct?
   (A) $\frac{S}{n-1}$ is larger than $\frac Sn$
   (B) $\sum_i\sum_j(x_i-x_j)^2$ can be negative
   (C) $\sum_i(x_i-\bar x)=0$
   (D) $\sum_i\sum_j(x_i-x_j)=0$
   Answer: A, C, D
   Hint: For (A) compare the two divisors. For (B) look at the sign of a square. For (C) and (D) write out the sum for two values.
   Solution: **(A)** $S>0$, and a smaller divisor gives a larger number: true. **(B)** A sum of squares is never negative: false. **(C)** The deviations add to 0: true. **(D)** Without the square, $(i,j)$ and $(j,i)$ cancel: true. Answer **(A), (C), (D)**.
3b. [MSQ] The sample variance of $n\ge2$ values is 0. Which of the following statements is/are ALWAYS correct?
   (A) All values are equal
   (B) The mean is 0
   (C) $\sum_i\sum_j(x_i-x_j)^2=0$
   (D) At least one value is 0
   Answer: A, C
   Solution: **$S=0$** is a sum of squares, so every deviation is 0. **(A)** Every value is the mean: true. **(B)** 5, 5, 5 has the mean 5: false. **(C)** $2nS=0$: true. **(D)** false for 5, 5, 5. Answer **(A), (C)**.
4. [MCQ] $s^2$ is the sample variance of $n$ values. What is $\sum_i\sum_j(x_i-x_j)^2$?
   (A) $2ns^2$
   (B) $2n(n-1)s^2$
   (C) $n(n-1)s^2$
   (D) $2(n-1)s^2$
   Answer: B
   Hint: Write $S$ with the help of $s^2$. Then use the pair rule.
   Solution: **Sum of squares.** $S=(n-1)s^2$. **Pair rule.** $2nS=2n(n-1)s^2$. Answer **(B)**.
   ![A square table of pairs: the diagonal is 0, and the other cells have the mean 2s².](assets/sol-cells.png)
4b. [MCQ] $s^2$ is the sample variance of $n$ values. What is $\sum_{i<j}(x_i-x_j)^2$?
   (A) $(n-1)s^2$
   (B) $2n(n-1)s^2$
   (C) $n^2s^2$
   (D) $n(n-1)s^2$
   Answer: D
   Solution: **Sum of squares.** $S=(n-1)s^2$. **Half sum.** $nS=n(n-1)s^2$. Answer **(D)**.

#### Check answers · Divide by n or by n − 1

9. **(d)** $\frac{40}{4}=10$. Divided by $n$ it would be 8.
10. **(a)** $S=\frac{120}{10}=12$, and $\frac{12}{4}=3$.
11. **(c)** The half sum is $nS$, and $\frac{60}{6}=10$.
12. **(b)** $s^2=\frac{48}{12}=4$, so $s=2$.
13. **(d)** Every deviation is multiplied by 3, so every square is multiplied by 9.
