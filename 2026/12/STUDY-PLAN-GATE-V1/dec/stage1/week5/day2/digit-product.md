# Which digits hide in the product

## Previous-year question

The product of the digits of a three-digit number is 70. The sum of the digits of this three-digit number is ______

- (A) 12
- (B) 14
- (C) 16
- (D) 18

## Reading

### What the digits of a number tell

A digit is one of the ten signs 0, 1, 2, …, 9. In a number, the place of a digit matters. The **place value** is ==what a digit is worth at its place: ones, tens, hundreds.== For example, $472=4\cdot100+7\cdot10+2$. A three-digit number cannot start with 0.

![Three towers of blocks: big plates, rods and single cubes.](assets/term-cues/place-value.jpg)

> [check 1]
> A number has 3 hundreds, 0 tens and 8 ones. Which number is it?
> (a) 38  (b) 380  (c) 308  (d) 3008

> [twin 1]
> A number has 5 hundreds, 2 tens and 0 ones. Which number is it?
> (a) 52  (b) 520  (c) 502  (d) 5020
> Answer: **(b)** $5\cdot100+2\cdot10+0=520$.

The **digit sum** is ==all digits of a number added.== The digit sum of 472 is $4+7+2=13$.

![Three tiles slide together into one row.](assets/term-cues/digit-sum.jpg)

> [check 2]
> What is the digit sum of 583?
> (a) 16  (b) 120  (c) 15  (d) 8

> [twin 2]
> What is the digit sum of 649?
> (a) 216  (b) 18  (c) 9  (d) 19
> Answer: **(d)** $6+4+9=19$.

The **digit product** is ==all digits of a number multiplied.== The digit product of 472 is $4\cdot7\cdot2=56$.

![Three gears turn one another.](assets/term-cues/digit-product.jpg)

> [check 3]
> What is the digit product of 264?
> (a) 12  (b) 24  (c) 264  (d) 48

> [twin 3]
> What is the digit product of 357?
> (a) 15  (b) 35  (c) 105  (d) 357
> Answer: **(c)** $3\cdot5\cdot7=105$.

The order of the digits changes the number, but not the digit sum and not the digit product. So 472, 247 and 724 agree in both.

> [check 4]
> The digit product of a number is 0. What is certain?
> (a) All digits are 0.  (b) At least one digit is 0.  (c) The last digit is 0.  (d) The digit sum is 0.

> [twin 4]
> The digit product of a number is odd. What is certain?
> (a) Every digit is odd.  (b) Only the last digit is odd.  (c) The digit sum is even.  (d) Exactly one digit is odd.
> Answer: **(a)** One even digit would make the whole product even.

### Take the product apart

Now go backwards: the product is known, the digits are not. A **prime number** is ==a whole number larger than 1 that only 1 and itself divide without a rest.== The one-digit prime numbers are 2, 3, 5 and 7.

![A single solid block that cannot be cut.](assets/term-cues/prime-number.jpg)

The **prime factorization** of a number ==writes it as a product of prime numbers only.== For each number there is just one, apart from the order. For example, $56=2\cdot2\cdot2\cdot7=2^3\cdot7$.

![A big block is taken apart into small solid blocks.](assets/term-cues/prime-factorization.jpg)

> [check 5]
> What is the prime factorization of 84?
> (a) $4\cdot21$  (b) $2\cdot3\cdot14$  (c) $2^2\cdot3\cdot7$  (d) $2\cdot42$

> [twin 5]
> What is the prime factorization of 90?
> (a) $2\cdot3^2\cdot5$  (b) $9\cdot10$  (c) $2\cdot5\cdot9$  (d) $3\cdot30$
> Answer: **(a)** $90=2\cdot45=2\cdot3\cdot3\cdot5$. The numbers 9, 10 and 30 are not prime.

Every prime factor must go into one of the digits, and a digit is at most 9. So a product with a prime factor larger than 7, such as 11 or 13, can never be a digit product.

> [check 6]
> Which number can be the digit product of some number?
> (a) 56  (b) 26  (c) 33  (d) 34

> [twin 6]
> Which number can be the digit product of some number?
> (a) 22  (b) 39  (c) 51  (d) 45
> Answer: **(d)** $45=5\cdot9$. The others need the primes 11, 13 and 17.

A **digit split** is ==a way to put all prime factors into the digits, so that each digit is at most 9.== If there are not enough factors for all places, the empty places get a 1. If there are too many, some of them join into one digit, for example $2\cdot3=6$.

![Small blocks are put into three cups.](assets/term-cues/digit-split.jpg)

![Blocks with the marks of one factor each go into three cups; one cup gets a plain 1.](assets/teach-cups.jpg)

> [look] Why 5 and 7 are digits of their own
> Let $\qb{p}$ be 5 or 7, and let $\qb{p}$ divide the digit product. A prime that divides a product divides one of its factors, so one digit is a multiple of $\qb{p}$. A second multiple is already too large for a digit:
> $$2\cdot\qb{p}\ge 2\cdot 5=10>9.$$
> So this digit is $\qb{p}$ itself. Only the factors 2 and 3 can share a digit.
> <->
> ![Two rows of three boxes: 2, 9, 7 and 3, 6, 7.](assets/setup-split.png)
> <#>
> $126=\qa{2}\cdot\qa{3}\cdot\qa{3}\cdot\qb{7}$. The 7 stays alone, and the other factors give [[c:2, 9]] or [[a:3, 6]]. The digit sums are 18 and 16.
>
> Write every split of the 2s and 3s before you add: the **digit sum** can differ.

> [check 7]
> The digit product of a two-digit number is 42. What is its digit sum?
> (a) 9  (b) 13  (c) 42  (d) 23

> [twin 7]
> The digit product of a two-digit number is 63. What is its digit sum?
> (a) 10  (b) 24  (c) 16  (d) 63
> Answer: **(c)** Two digits with the product 63 are 7 and 9: $7+9=16$.

> [check 8 msq]
> The digit product of a three-digit number is 35. Which statements are true?
> (a) One of the digits is 1.  (b) The digit sum is 12.  (c) One of the digits is 7.  (d) There is no such number.

> [twin 8]
> The digit product of a three-digit number is 14. Which statements are true?
> (a) The digit sum is 9.  (b) The digit sum is 10.  (c) One of the digits is 1.  (d) The number must be even.
> Answer: **(b), (c)** The only split is 1, 2, 7 with the sum 10. The number 127 is odd.

#### Check answers · What the digits of a number tell

1. **(c)** $3\cdot100+0\cdot10+8=308$.
2. **(a)** $5+8+3=16$.
3. **(d)** $2\cdot6\cdot4=48$.
4. **(b)** A product is 0 only when one of its factors is 0. An example is 507.

### More than one split, more than one number

If the digit product has several splits, the digit sum is not fixed. Then list all splits in order: first with the smallest digit 1, then with 2, and so on.

> [see] All splits of 24 into three digits
> | digits | digit sum |
> | --- | --- |
> | 1, 3, 8 | 12 |
> | 1, 4, 6 | 11 |
> | 2, 2, 6 | 10 |
> | 2, 3, 4 | 9 |
> <->
> **Smallest digit 1:** two digits with the product 24.
>
> **Smallest digit 2:** two digits, each at least 2, with the product 12.
>
> **Smallest digit 3:** $3\cdot3\cdot3=27$ is already too large. Stop.

One split can still give several numbers. An **arrangement** is ==one order of the chosen digits.== Three different digits have $3\cdot2\cdot1=6$ arrangements. If two of the three digits are equal, only 3 are left.

![Three different tiles in several orders.](assets/term-cues/arrangement.jpg)

> [graph] splits Digit products and their sums

> [check 9]
> How many three-digit numbers have exactly the digits 2, 5 and 9?
> (a) 3  (b) 9  (c) 1  (d) 6

> [twin 9]
> How many three-digit numbers have exactly the digits 3, 3 and 8?
> (a) 6  (b) 3  (c) 1  (d) 9
> Answer: **(b)** Only the place of the 8 matters: 833, 383, 338.

> [check 10]
> In how many ways can 12 be split into three digits, if the order does not matter?
> (a) 1  (b) 2  (c) 3  (d) 4

> [twin 10]
> In how many ways can 20 be split into three digits, if the order does not matter?
> (a) 3  (b) 1  (c) 4  (d) 2
> Answer: **(d)** 1, 4, 5 and 2, 2, 5.

For the smallest number, the **leading digit** counts first: it is ==the digit at the left end, and it has the largest place value.== So make the leading digit as small as possible, then the next one.

![A row of three tiles; the first one stands on a high step.](assets/term-cues/leading-digit.jpg)

> [check 11]
> What is the smallest three-digit number with the digit product 36?
> (a) 229  (b) 149  (c) 166  (d) 334

> [twin 11]
> What is the largest three-digit number with the digit product 36?
> (a) 941  (b) 922  (c) 661  (d) 632
> Answer: **(a)** The largest possible digit is 9. The rest is $4=4\cdot1=2\cdot2$, and 941 is larger than 922.

A **zero digit** needs care: ==it makes the whole digit product 0, and it cannot be the leading digit.==

![An empty tile that may not stand on the first place.](assets/term-cues/zero-digit.jpg)

> [check 12]
> How many three-digit numbers use each of the digits 0, 1 and 5 once?
> (a) 4  (b) 6  (c) 2  (d) 3

> [twin 12]
> How many three-digit numbers have exactly the digits 0, 0 and 7?
> (a) 3  (b) 2  (c) 1  (d) 6
> Answer: **(c)** Only 7 can stand at the left end: 700.

> [check 13]
> The digit product of a three-digit number is 24 and its digit sum is 9. Which digits does it have?
> (a) 1, 3, 8  (b) 1, 4, 6  (c) 2, 2, 6  (d) 2, 3, 4

> [twin 13]
> The digit product of a three-digit number is 24 and its digit sum is 10. Which digits does it have?
> (a) 2, 3, 4  (b) 2, 2, 6  (c) 1, 4, 6  (d) 1, 3, 8
> Answer: **(b)** $2\cdot2\cdot6=24$ and $2+2+6=10$.

#### Check answers · Take the product apart

5. **(c)** $84=2\cdot42=2\cdot2\cdot21=2\cdot2\cdot3\cdot7$. The numbers 4, 14, 21 and 42 are not prime.
6. **(a)** $56=7\cdot8$. The others need the primes 13, 11 and 17.
7. **(b)** Two digits with the product 42 are 6 and 7: $6+7=13$.
8. **(a), (c)** The only split is 1, 5, 7. Its sum is 13.

## Practice

1. [MCQ] The product of the digits of a three-digit number is 105. The sum of its digits is
   (A) 15
   (B) 14
   (C) 13
   (D) 21
   Answer: A
   Hint: Write the product as a product of primes. Then ask which primes can share one digit.
   Solution: **Primes.** $105=3\cdot5\cdot7$. **Digits.** No two of them can join, because $3\cdot5=15>9$. So the digits are 3, 5, 7. **Sum.** $3+5+7=15$. Answer **(A)**.
1b. [MCQ] The product of the digits of a three-digit number is 315. The sum of its digits is
   (A) 19
   (B) 15
   (C) 23
   (D) 21
   Answer: D
   Solution: **Primes.** $315=3\cdot3\cdot5\cdot7$: four factors for three places. **Digits.** Only $3\cdot3=9$ can join. So the digits are 5, 7, 9. **Sum.** $5+7+9=21$. Answer **(D)**.
2. [NAT] The number of three-digit numbers whose digits have the product 30 is ______ .
   Answer: 12
   Hint: First find every set of three digits with this product. Then count the orders of each set.
   Solution: **Primes.** $30=2\cdot3\cdot5$. **Splits.** 2, 3, 5 and 1, 5, 6. **Arrangements.** Both splits have three different digits: $6+6=\mathbf{12}$.
2b. [NAT] The number of three-digit numbers whose digits have the product 45 is ______ .
   Answer: 9
   Solution: **Primes.** $45=3\cdot3\cdot5$. **Splits.** 3, 3, 5 and 1, 5, 9. **Arrangements.** $3+6=\mathbf{9}$.
3. [MSQ] The product of the digits of a three-digit number is 16. Which of the following statements is/are correct?
   (A) The digit sum can be 9
   (B) The digit sum is the same for all such numbers
   (C) There are 12 such numbers
   (D) Every such number is even
   Answer: A, C
   Hint: List all splits in order, the smallest digit first, before you judge any statement.
   Solution: **Splits.** 1, 2, 8 (sum 11); 1, 4, 4 (sum 9); 2, 2, 4 (sum 8). **(A)** true. **(B)** three different sums: false. **(C)** $6+3+3=12$: true. **(D)** 281 is odd: false. Answer **(A), (C)**.
3b. [MSQ] The product of the digits of a three-digit number is 50. Which of the following statements is/are correct?
   (A) The digit sum is 12
   (B) There are exactly 3 such numbers
   (C) One of the digits is 1
   (D) The largest such number is 552
   Answer: A, B, D
   Solution: **Split.** $50=2\cdot5\cdot5$, and nothing can join: only 2, 5, 5. **(A)** $2+5+5=12$: true. **(B)** 255, 525, 552: true. **(C)** false. **(D)** true. Answer **(A), (B), (D)**.
4. [NAT] The product of the digits of a three-digit number is 48. The largest possible digit sum is ______ .
   Answer: 15
   Hint: List all splits of the product into three digits and write the sum beside each one.
   Solution: **Splits.** 1, 6, 8 (15); 2, 3, 8 (13); 2, 4, 6 (12); 3, 4, 4 (11). The largest sum is $\mathbf{15}$.
   ![The four splits of 48 with their digit sums.](assets/sol-splits48.png)
4b. [NAT] The product of the digits of a three-digit number is 72. The smallest possible digit sum is ______ .
   Answer: 13
   Solution: **Splits.** 1, 8, 9 (18); 2, 4, 9 (15); 2, 6, 6 (14); 3, 3, 8 (14); 3, 4, 6 (13). The smallest sum is $\mathbf{13}$.

#### Check answers · More than one split, more than one number

9. **(d)** Three different digits have $3\cdot2\cdot1=6$ orders.
10. **(c)** 1, 2, 6 and 1, 3, 4 and 2, 2, 3.
11. **(b)** The leading digit 1 is possible. The rest is $36=4\cdot9=6\cdot6$, and 149 is smaller than 166.
12. **(a)** 105, 150, 501, 510. The numbers 015 and 051 do not have three digits.
13. **(d)** $2\cdot3\cdot4=24$ and $2+3+4=9$.
