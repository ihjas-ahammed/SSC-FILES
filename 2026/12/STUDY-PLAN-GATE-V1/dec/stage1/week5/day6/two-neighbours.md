# Two neighbours and their squares

## Previous-year question

$P$, $Q$, $R$, $S$, $X$, and $Y$ are distinct single-digit whole numbers taking values from 0 to 9.

$PQ$ is a two-digit number with $Q$ being in the units place and $P$ in the tens place. Similarly, $RS$ is a two-digit number.

It is known that $PQ$ and $RS$ are consecutive numbers and $(PQ)^2+(RS)^2=XYP$, with $XYP$ being a three-digit number.

The value of $Y$ is ______

- (A) 4
- (B) 5
- (C) 6
- (D) 7

## Reading

### Letters in the place of digits

**Place value** means: ==a digit counts by its place, so the two-digit number $AB$ is $10A+B$.== It is not $A\cdot B$. For three digits, $ABC=100A+10B+C$.

![Three long sticks and four small cubes.](assets/term-cues/place-value.jpg)

> [check 1]
> $AB$ is a two-digit number. What is the number with the digits turned round?
> (a) $A+B$  (b) $10A+B$  (c) $A\cdot B$  (d) $10B+A$

> [twin 1]
> $XYZ$ is a three-digit number. What is its value?
> (a) $X+Y+Z$  (b) $100X+10Y+Z$  (c) $10X+10Y+Z$  (d) $100Z+10Y+X$
> Answer: **(b)** The first digit stands in the hundreds place.

**Distinct digits** are ==digits of which no two are equal.== Different letters then stand for different digits, and the same letter always for the same digit. The first digit of a number is not 0.

![Five different shapes in a row.](assets/term-cues/distinct-digits.jpg)

> [check 2]
> $A$, $B$ and $C$ are distinct digits. Which number can be $ABC$?
> (a) 272  (b) 338  (c) 419  (d) 500

> [twin 2]
> $A$ and $B$ are distinct digits. Which number can be $ABA$?
> (a) 474  (b) 744  (c) 555  (d) 447
> Answer: **(a)** The first and the last digit are equal, and the middle one is different.

**Digit bounds** turn the number of digits into limits: ==a three-digit number lies from 100 to 999.== Limits for a square give limits for the number itself.

![A line with two posts; the part between them is thick.](assets/term-cues/digit-bounds.jpg)

> [check 3]
> $n^2$ has three digits. What is the largest $n$?
> (a) 31  (b) 32  (c) 33  (d) 30

> [twin 3]
> $n^3$ has three digits. What is the smallest $n$?
> (a) 4  (b) 6  (c) 3  (d) 5
> Answer: **(d)** $4^3=64$ is too small, and $5^3=125$ has three digits.

### Two numbers side by side

**Consecutive numbers** are ==whole numbers that follow each other: $n$ and $n+1$.== One letter is enough for both.

![Two balls on two steps next to each other.](assets/term-cues/consecutive-numbers.jpg)

**Crossing a ten** means: ==the tens digit changes between $n$ and $n+1$. This happens only when $n$ ends in 9, and then $n+1$ ends in 0.== The numbers 39 and 40 are such a pair. In all other cases the tens digit stays the same.

![A long stick of ten cubes, and one more cube beside it.](assets/term-cues/crossing-ten.jpg)

![A wall with one ball close to its left side and one close to its right side.](assets/teach-wall.jpg)

> [check 4]
> Two consecutive numbers have the sum 47. What is the smaller one?
> (a) 24  (b) 23  (c) 22  (d) 25

> [twin 4]
> Two consecutive numbers have the sum 65. What is the larger one?
> (a) 32  (b) 34  (c) 33  (d) 31
> Answer: **(c)** $2n+1=65$ gives $n=32$, and the next one is 33.

> [check 5]
> In which pair are the tens digits different?
> (a) 45 and 46  (b) 50 and 51  (c) 68 and 69  (d) 79 and 80

> [twin 5]
> How many pairs $n$, $n+1$ of two-digit numbers have different tens digits?
> (a) 8  (b) 9  (c) 10  (d) 80
> Answer: **(a)** $n$ ends in 9, from 19 to 89. The pair 99 and 100 does not count, because 100 has three digits.

The **odd sum**: ==$n+(n+1)=2n+1$ is always odd.== One of two neighbours is even and the other one is odd.

![Two rows of balls; one ball has no partner.](assets/term-cues/odd-sum.jpg)

The **square gap** is ==$(n+1)^2-n^2=2n+1$: from one square to the next you add the sum of the two neighbours.==

![A board of four by four tiles; its top row and its right column are coloured.](assets/term-cues/square-gap.jpg)

> [check 6]
> What is $51^2-50^2$?
> (a) 1  (b) 100  (c) 101  (d) 51

> [twin 6]
> The squares of two consecutive numbers differ by 35. What is the smaller number?
> (a) 18  (b) 17  (c) 35  (d) 16
> Answer: **(b)** $2n+1=35$ gives $n=17$.

> [look] Two neighbour squares together
> Start with the square of $\qa{n}$. The next square has one more row, one more column and one more corner:
> $$(\qa{n}+1)^2=\qa{n^2}+\qb{2n}+\qc{1}.$$
> Add the first square to it:
> $$\qa{n^2}+(\qa{n}+1)^2=2\qa{n^2}+\qb{2n}+\qc{1}.$$
> Take out the common part $2n$:
> $$\qa{n^2}+(\qa{n}+1)^2=2\,\qa{n}\,(\qa{n}+1)+\qc{1}.$$
> <->
> ![A square of side n; a strip of n on the top, a strip of n at the right and one small corner square make the next square.](assets/setup-gap.png)
> <#>
> For [[a:n = 6]]: $36+49=85$, and $2\cdot6\cdot7+1=85$.
>
> To go back from the sum, **take away 1 and halve**. What is left is a product of **two neighbours**.

> [check 7]
> What is $8^2+9^2$?
> (a) 145  (b) 144  (c) 289  (d) 17

> [twin 7]
> What is $11^2+12^2$?
> (a) 264  (b) 529  (c) 23  (d) 265
> Answer: **(d)** $2\cdot11\cdot12+1=265$.

> [check 8 msq]
> $S=n^2+(n+1)^2$ for a whole number $n\ge1$. Which statements are always true?
> (a) $S$ is odd  (b) $S$ is a square  (c) $S-1$ is divisible by 4  (d) $S$ ends in 5

> [twin 8]
> $D=(n+1)^2-n^2$ for a whole number $n\ge1$. Which statements are always true?
> (a) $D$ is even  (b) $D$ is the sum of $n$ and $n+1$  (c) $D$ is a prime number  (d) $D$ is odd
> Answer: **(b), (d)** $D=2n+1$. For $n=4$ it is 9, and this is not a prime number.

#### Check answers · Letters in the place of digits

1. **(d)** Now $B$ stands in the tens place.
2. **(c)** 4, 1 and 9 are all different. In the others two digits are equal.
3. **(a)** $31^2=961$, and $32^2=1024$ has four digits.

### Limits first, then test what is left

The **neighbour squares** ==$S(n)=n^2+(n+1)^2=2n(n+1)+1$ grow with $n$.== So a limit for the sum is a limit for $n$: try values from both sides until you are just inside.

![Two boards of tiles; the right one is one tile wider and higher.](assets/term-cues/neighbour-squares.jpg)

> [see] The first sums
> | $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | $n^2$ | 1 | 4 | 9 | 16 | 25 | 36 | 49 | 64 |
> | $S(n)$ | 5 | 13 | 25 | 41 | 61 | 85 | 113 | 145 |
> <->
> **Step in the middle row:** 3, 5, 7, … two more each time.
>
> **Step in the last row:** 8, 12, 16, … four more each time.

> [graph] squares A square and the sum with its neighbour

> [check 9]
> What is the last digit of $47^2$?
> (a) 7  (b) 4  (c) 9  (d) 3

> [twin 9]
> What is the last digit of $68^2$?
> (a) 6  (b) 4  (c) 8  (d) 2
> Answer: **(b)** Only the 8 counts: $8^2=64$.

The **last digit** of a square ==depends only on the last digit of the number: 0, 1, 4, 9, 6, 5, 6, 9, 4, 1 for 0 to 9.== So no square ends in 2, 3, 7 or 8.

![A wheel with ten equal parts and a pointer.](assets/term-cues/last-digit.jpg)

> [check 10]
> Which number cannot be a square, because of its last digit?
> (a) 576  (b) 841  (c) 625  (d) 738

> [twin 10]
> Which number cannot be a square, because of its last digit?
> (a) 352  (b) 484  (c) 729  (d) 961
> Answer: **(a)** No square ends in 2.

> [check 11]
> $n^2+(n+1)^2$ has two digits. What is the largest $n$?
> (a) 7  (b) 6  (c) 9  (d) 5

> [twin 11]
> $n^2+(n+1)^2$ has three digits. What is the smallest $n$?
> (a) 6  (b) 10  (c) 8  (d) 7
> Answer: **(d)** The sum is 85 for $n=6$ and 113 for $n=7$.

> [check 12]
> $n$ ends in 4. What is the last digit of $n^2+(n+1)^2$?
> (a) 1  (b) 5  (c) 9  (d) 3

> [twin 12]
> $n$ ends in 2. What is the last digit of $n^2+(n+1)^2$?
> (a) 5  (b) 1  (c) 3  (d) 7
> Answer: **(c)** $4+9=13$.

**Elimination** means: ==write down the few cases that the limits leave, and strike out every case that breaks a condition.== Use the condition first that strikes out the most.

![Four cards; three are grey and one is coloured.](assets/term-cues/elimination.jpg)

> [check 13]
> $AB$ is a two-digit square with $A+B=9$ and $A>B$. Which number is it?
> (a) 36  (b) 63  (c) 81  (d) 72

> [twin 13]
> $AB$ is a two-digit square, $A$ is even, and $A$ and $B$ differ by 5. Which number is it?
> (a) 49  (b) 16  (c) 27  (d) 94
> Answer: **(a)** The two-digit squares are 16, 25, 36, 49, 64 and 81. The digits differ by 5 in 16 and 49, and only 4 is even.

#### Check answers · Two numbers side by side

4. **(b)** $2n+1=47$ gives $n=23$.
5. **(d)** 79 ends in 9, so the next number has a new tens digit.
6. **(c)** $50+51=101$.
7. **(a)** $2\cdot8\cdot9+1=145$.
8. **(a), (c)** $S-1=2n(n+1)$, and one of two neighbours is even. For $n=1$ the sum is 5, and for $n=2$ it is 13: so (b) and (d) are false.

## Practice

1. [NAT] The sum of the squares of two consecutive positive whole numbers is 421. The sum of the two numbers is ______ .
   Answer: 29
   Hint: Take away 1 and halve. Then look for two neighbours with this product.
   Solution: **Go back.** $n^2+(n+1)^2=2n(n+1)+1=421$, so
   $$n(n+1)=\tfrac{420}2=210=14\cdot15.$$
   **Sum.** $14+15=\mathbf{29}$.
1b. [NAT] The sum of the squares of two consecutive positive whole numbers is 613. The sum of the two numbers is ______ .
   Answer: 35
   Solution: **Go back.** $n(n+1)=\frac{612}2=306=17\cdot18$. **Sum.** $17+18=\mathbf{35}$.
2. [MCQ] $AB$ and $BA$ are two-digit numbers with $AB-BA=36$ and $A+B=10$. What is $AB$?
   (A) 84
   (B) 62
   (C) 73
   (D) 95
   Answer: C
   Hint: Write both numbers with place values. In the difference one common factor can be taken out.
   Solution: **Place values.** $10A+B-(10B+A)=9A-9B$, so
   $$9(A-B)=36,\qquad A-B=4.$$
   **Second condition.** With $A+B=10$ this gives $A=7$ and $B=3$. The other options also have the difference 36, but not the sum 10. Answer **(C)**.
2b. [MCQ] $AB$ and $BA$ are two-digit numbers with $AB-BA=27$ and $A\cdot B=28$. What is $AB$?
   (A) 74
   (B) 47
   (C) 85
   (D) 63
   Answer: A
   Solution: **Place values.** $9(A-B)=27$, so $A-B=3$. **Second condition.** The product 28 with the difference 3 gives 7 and 4, and $A$ is the larger one. Answer **(A)**.
3. [MSQ] $n-1$, $n$ and $n+1$ are three consecutive whole numbers, and $n\ge2$. Which statements are always true?
   (A) Their sum is divisible by 3
   (B) Their product is divisible by 6
   (C) $n^2-(n-1)(n+1)=1$
   (D) Their sum is odd
   Answer: A, B, C
   Hint: The middle number is the easiest letter for a sum. For the product ask what is certain among three numbers in a row.
   Solution: **(A)** The sum is $3n$: right. **(B)** One of three numbers in a row is divisible by 3, and at least one is even: right. **(C)** The product of the outer two is
   $$(n-1)(n+1)=n^2-1:$$
   right. **(D)** For 1, 2 and 3 the sum is 6: wrong. Answer **(A), (B), (C)**.
3b. [MSQ] $2k$ and $2k+2$ are two consecutive even numbers, and $k\ge1$. Which statements are always true?
   (A) Their product is divisible by 8
   (B) Their sum is divisible by 4
   (C) Their squares differ by a multiple of 4
   (D) Their squares differ by 4
   Answer: A, C
   Solution: **(A)** The product is $4k(k+1)$, and one of the neighbours $k$, $k+1$ is even: right. **(B)** For 2 and 4 the sum is 6: wrong. **(C)** $(2k+2)^2-(2k)^2=8k+4=4(2k+1)$: right. **(D)** For 2 and 4 the squares differ by 12: wrong. Answer **(A), (C)**.
4. [NAT] $A$, $B$ and $C$ are distinct digits. $AB$ is a two-digit number, and its square is the three-digit number $CAB$. The value of $C$ is ______ .
   Answer: 6
   Hint: The number and its square end in the same digit. Which digits can do that?
   Solution: **Last digit.** $B^2$ ends in $B$ only for 0, 1, 5 and 6.
   ![The digits 0 to 9 and below them the last digits of their squares; 0, 1, 5 and 6 stay the same.](assets/sol-digits.png)
   **Limits.** The square has three digits, so $AB$ is at most 31. **Test what is left.** The numbers are 10, 11, 15, 16, 20, 21, 25, 26, 30 and 31. The last two digits of the square must be the number itself. This holds only for
   $$25^2=625.$$
   So $C=\mathbf{6}$.
4b. [NAT] $A$, $B$, $C$ and $D$ are distinct digits. $AB$ is a two-digit number, and its square is the three-digit number $CBD$. The number $AB$ is ______ .
   Answer: 28
   Solution: **Limits.** $AB$ lies from 10 to 31. **Test.** The middle digit of the square must be $B$. This holds for $10^2=100$, $20^2=400$, $28^2=784$ and $30^2=900$. **Distinct.** With $B=0$ the last digit $D$ would be 0 as well. So the number is $\mathbf{28}$.

#### Check answers · Limits first, then test what is left

9. **(c)** Only the 7 counts: $7^2=49$.
10. **(d)** No square ends in 8.
11. **(b)** The sum is 85 for $n=6$ and 113 for $n=7$.
12. **(a)** $4^2$ ends in 6 and $5^2$ in 5, and $6+5=11$.
13. **(c)** The two-digit squares with the digit sum 9 are 36 and 81, and only 81 has the larger digit first.
