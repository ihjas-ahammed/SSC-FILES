# The zeros are there already

## Previous-year question

The number of additions and multiplications involved in performing Gaussian elimination on any $n\times n$ upper triangular matrix is of the order

- (A) $O(n)$
- (B) $O(n^2)$
- (C) $O(n^3)$
- (D) $O(n^4)$

## Reading

### Zeros below the diagonal

An $n\times n$ matrix is a square table of numbers with $n$ rows and $n$ columns. Its **main diagonal** is ==the line of entries from the upper left corner to the lower right corner.== On it the row number and the column number are equal.

![A board of four by four tiles; the four tiles from the upper left to the lower right are marked.](assets/term-cues/main-diagonal.jpg)

> [check 1]
> How many entries are on the main diagonal of a $4\times4$ matrix?
> (a) 4  (b) 16  (c) 8  (d) 6

> [twin 1]
> How many entries are on the main diagonal of a $6\times6$ matrix?
> (a) 36  (b) 12  (c) 6  (d) 15
> Answer: **(c)** One entry in each of the 6 rows.

An **upper triangular matrix** ==has only zeros below its main diagonal.== The entries on the diagonal and above it can be any numbers, also 0.

![A board of four by four tiles; the six tiles below the diagonal are empty.](assets/term-cues/upper-triangular-matrix.jpg)

> [check 2]
> How many entries are below the main diagonal of a $4\times4$ matrix?
> (a) 4  (b) 10  (c) 8  (d) 6

> [twin 2]
> How many entries are below the main diagonal of a $5\times5$ matrix?
> (a) 5  (b) 10  (c) 15  (d) 20
> Answer: **(b)** The rows 2 to 5 have 1, 2, 3 and 4 such entries: together 10.

> [check 3 msq]
> Which matrices are upper triangular?
> (a) $\begin{bmatrix}1&2\\0&3\end{bmatrix}$  (b) $\begin{bmatrix}1&0\\2&3\end{bmatrix}$  (c) $\begin{bmatrix}0&5\\0&0\end{bmatrix}$  (d) $\begin{bmatrix}0&0\\1&0\end{bmatrix}$

> [twin 3]
> Which matrices are upper triangular?
> (a) $\begin{bmatrix}2&1\\1&2\end{bmatrix}$  (b) $\begin{bmatrix}4&0\\0&0\end{bmatrix}$  (c) $\begin{bmatrix}0&0\\3&0\end{bmatrix}$  (d) $\begin{bmatrix}7&1\\0&0\end{bmatrix}$
> Answer: **(b), (d)** Only the entry in row 2, column 1 counts. It is 0 in (b) and (d).

A system of $n$ equations with $n$ unknowns is easy to solve when its matrix is upper triangular. *Gaussian elimination* brings a full matrix to this form. It works from the left column to the right column. In each column it uses one row to make zeros in the rows below.

A **pivot** is ==the diagonal entry, not 0, that is used to make the zeros below it.== The **multiplier** is ==the number $m=\dfrac{\text{entry to remove}}{\text{pivot}}$: so many times the pivot row is subtracted.==

![A door leaf that turns around one pin.](assets/term-cues/pivot.jpg)

![A row of three blocks and the same row stretched to double width.](assets/term-cues/multiplier.jpg)

> [check 4]
> The pivot row is $[2,3,1]$ and the row below is $[6,1,5]$. Which multiplier removes the 6?
> (a) $2$  (b) $3$  (c) $6$  (d) $4$

> [twin 4]
> The pivot row is $[4,2,6]$ and the row below is $[2,5,1]$. Which multiplier removes the 2?
> (a) $\frac{1}{2}$  (b) $2$  (c) $4$  (d) $-2$
> Answer: **(a)** $m=\frac24=\frac12$: entry to remove divided by pivot.

An **elimination step** ==replaces a row by this row minus $m$ times the pivot row.== The entry below the pivot becomes 0, and every other entry of the row to the right of it changes too.

![A board of three by three tiles; an arrow goes from row one to row two, where the first tile becomes empty.](assets/term-cues/elimination-step.jpg)

> [see] One elimination step
> | | $x$ | $y$ | $z$ |
> | --- | --- | --- | --- |
> | pivot row | 1 | 2 | 3 |
> | row below | 4 | 9 | 5 |
> <->
> The multiplier is $m=\frac41=4$. Subtract 4 times $[1,2,3]$, that is $[4,8,12]$:
>
> $[4,9,5]-[4,8,12]=[0,1,-7]$.
>
> The work: two multiplications ($4\cdot2$ and $4\cdot3$) and two subtractions. The 0 is known without any work.

> [check 5]
> The pivot row is $[2,3,1]$, the row below is $[6,1,5]$ and $m=3$. What is the new row?
> (a) $[0,10,8]$  (b) $[0,-8,4]$  (c) $[0,-8,2]$  (d) $[4,-2,4]$

> [twin 5]
> The pivot row is $[1,2,4]$, the row below is $[5,3,6]$ and $m=5$. What is the new row?
> (a) $[0,13,26]$  (b) $[0,-7,2]$  (c) $[4,1,2]$  (d) $[0,-7,-14]$
> Answer: **(d)** $[5,3,6]-[5,10,20]=[0,-7,-14]$.

**What if the entry below the pivot is 0 already?** Then the multiplier is 0 and the row stays as it is. So an upper triangular matrix needs no elimination step that changes a row. The work that is left is the second part of the method: to find the unknowns.

![The six tiles below the diagonal are empty; a small broom rests beside them.](assets/teach-broom.jpg)

### Solve from the bottom

The last equation of an upper triangular system has only one unknown. **Back substitution** ==finds the unknowns from the last equation up to the first one, and puts each known value into the equations above.==

![A ball climbs a staircase from the lowest step to the highest one.](assets/term-cues/back-substitution.jpg)

> [look] Three equations, solved from the bottom
> Solve the system
> $$\qc{x}+2\qb{y}-\qa{z}=5,\qquad 2\qb{y}+\qa{z}=8,\qquad 3\qa{z}=6.$$
> The last equation has one unknown. Dividing by 3 gives
> $$\qa{z}=\frac{6}{3}=\qa{2}.$$
> We put $\qa{z}=2$ into the second equation. Now only $\qb{y}$ is unknown there:
> $$\qb{y}=\frac{8-\qa{2}}{2}=\qb{3}.$$
> We put both values into the first equation and obtain
> $$\qc{x}=5-2\cdot\qb{3}+\qa{2}=\qc{1}.$$
> <->
> ![Three rows of an upper triangular system; the row at the bottom has one unknown, the top row three.](assets/setup-system.png)
> <#>
> Test it in the first equation: [[c:1]] + 2 · [[b:3]] − [[a:2]] = 5.
>
> Each row further up has one more known value, so it costs one more multiplication and one more addition or subtraction.

> [check 6]
> $4z=12$ and $2y+z=11$. What is $y$?
> (a) $3$  (b) $4$  (c) $7$  (d) $8$

> [twin 6]
> $5z=10$ and $3y-z=4$. What is $y$?
> (a) $6$  (b) $1$  (c) $2$  (d) $3$
> Answer: **(c)** $z=2$, so $3y=4+2=6$ and $y=2$.

> [check 7]
> $x+2y-z=6$, with $y=4$ and $z=3$ known. What is $x$?
> (a) $5$  (b) $17$  (c) $-5$  (d) $1$

> [twin 7]
> $x-y+2z=9$, with $y=2$ and $z=2$ known. What is $x$?
> (a) $7$  (b) $3$  (c) $11$  (d) $15$
> Answer: **(a)** $x=9+2-4=7$.

An **operation count** is ==the number of additions, subtractions, multiplications and divisions that a method does.== We count for a general matrix, with no lucky zeros. A row with $k$ known values needs $k$ multiplications and $k$ additions or subtractions, and at most one division.

![An abacus with three wires; the counted beads are at the right.](assets/term-cues/operation-count.jpg)

> [check 8]
> A row holds 4 unknowns, and 3 of them are known already. How many multiplications does this row need?
> (a) 4  (b) 2  (c) 3  (d) 1

> [twin 8]
> A row holds 6 unknowns, and 5 of them are known already. How many multiplications does this row need?
> (a) 6  (b) 5  (c) 4  (d) 15
> Answer: **(b)** One product for each of the 5 known values.

> [check 9]
> How many multiplications does back substitution need for a $4\times4$ upper triangular system?
> (a) 6  (b) 10  (c) 4  (d) 16

> [twin 9]
> How many multiplications does back substitution need for a $5\times5$ upper triangular system?
> (a) 5  (b) 25  (c) 15  (d) 10
> Answer: **(d)** From the bottom: $0+1+2+3+4=10$.

#### Check answers · Zeros below the diagonal

1. **(a)** One entry in each of the 4 rows.
2. **(d)** The rows 2, 3 and 4 have 1, 2 and 3 such entries: together 6.
3. **(a), (c)** Only the entry in row 2, column 1 counts. It is 0 in (a) and (c).
4. **(b)** $m=\frac62=3$: entry to remove divided by pivot.
5. **(c)** $[6,1,5]-[6,9,3]=[0,-8,2]$.

### Only the fastest part counts

The rows cost $0,1,2,\dots,n-1$ multiplications. A **triangular sum** is ==a sum $1+2+3+\dots+m$ in which each term is one larger than the term before.== Its value is $\dfrac{m(m+1)}{2}$.

![Balls in a triangle: one, two, three and four balls in the rows.](assets/term-cues/triangular-sum.jpg)

> [look] Add the rows of back substitution
> The rows need $0,1,2,\dots,n-1$ products. Call their sum $\qa{S}$ and write it twice, the second time backwards:
> $$\qa{S}=\qb{0+1+\dots+(n-1)},$$
> $$\qa{S}=\qc{(n-1)+(n-2)+\dots+0}.$$
> Add the two lines. There are $n$ pairs, and each pair adds to $n-1$. Therefore
> $$2\qa{S}=n\,\qd{(n-1)}.$$
> Dividing by 2 gives
> $$\qa{S}=\frac{n(n-1)}{2}=\frac{n^2}{2}-\frac n2.$$
> <->
> [graph] stairs One tile for each product
> <#>
> For $n=5$: [[b:0 + 1 + 2 + 3 + 4]] = [[a:10]], and 5 · [[d:4]] / 2 = [[a:10]].
>
> The sum is about **half of a square** with the side $n$. That is why it grows like $n^2$.

![Rows of one, two, three and four balls; every row starts at the same line.](assets/teach-rows.jpg)

> [check 10]
> What is $1+2+3+\dots+20$?
> (a) $190$  (b) $400$  (c) $200$  (d) $210$

> [twin 10]
> What is $1+2+3+\dots+10$?
> (a) $45$  (b) $55$  (c) $100$  (d) $50$
> Answer: **(b)** $\frac{10\cdot11}{2}=55$.

For a large $n$ the exact number is not important, but how fast it grows is. The **order of growth** of a count is ==its fastest-growing term without the constant in front of it.== We write $\frac{n^2}{2}-\frac n2=O(n^2)$ and say "of the order $n^2$". When $n$ doubles, a count of the order $n^2$ becomes about 4 times as large, and a count of the order $n^3$ about 8 times as large.

![Two curves from one corner: one stays low, the other bends up steeply.](assets/term-cues/order-of-growth.jpg)

> [check 11]
> A count is $\frac{n^2}{2}$. The size $n$ grows from 100 to 200. By which factor does the count grow?
> (a) 2  (b) 8  (c) 4  (d) 100

> [twin 11]
> A count is $\frac{n^3}{3}$. The size $n$ grows from 100 to 200. By which factor does the count grow?
> (a) 8  (b) 2  (c) 3  (d) 4
> Answer: **(a)** $2^3=8$. The constant $\frac13$ is in both counts, so it cancels.

> [check 12]
> A count is $\frac{n^2}{2}+50n$. What is its order of growth?
> (a) $O(n^2)$  (b) $O(n)$  (c) $O(n^3)$  (d) $O(1)$

> [twin 12]
> A count is $\frac{n^3}{3}+9n^2$. What is its order of growth?
> (a) $O(n^2)$  (b) $O(n)$  (c) $O(n^3)$  (d) $O(n^5)$
> Answer: **(c)** For a large $n$ the term $\frac{n^3}{3}$ is much larger than $9n^2$.

**A full matrix costs much more.** In the first column, $n-1$ rows change, and each one needs about $n$ multiplications: about $n^2$. The next column costs about $(n-1)^2$, then $(n-2)^2$, and so on. The sum of all these squares is about $\frac{n^3}{3}$. So for a full matrix the elimination steps are the expensive part, and the back substitution with $\frac{n^2}{2}$ is the cheap part.

> [graph] cost What the three parts cost

> [check 13]
> For $n=30$, elimination on a full matrix needs about $\frac{n^3}{3}$ multiplications and back substitution about $\frac{n^2}{2}$. How many times as many are the first ones?
> (a) 2  (b) 20  (c) 30  (d) 900

> [twin 13]
> For $n=60$, elimination on a full matrix needs about $\frac{n^3}{3}$ multiplications and back substitution about $\frac{n^2}{2}$. How many times as many are the first ones?
> (a) 60  (b) 2  (c) 20  (d) 40
> Answer: **(d)** $\frac{60^3}{3}=72000$ and $\frac{60^2}{2}=1800$: 40 times as many.

> [check 14]
> At a meeting each of $n$ people shakes hands once with every other person. What is the order of the number of handshakes?
> (a) $O(n)$  (b) $O(1)$  (c) $O(n^3)$  (d) $O(n^2)$

> [twin 14]
> A program opens each of $n$ files exactly once. What is the order of the number of files that it opens?
> (a) $O(1)$  (b) $O(n)$  (c) $O(n^2)$  (d) $O(n^3)$
> Answer: **(b)** The number is $n$.

#### Check answers · Solve from the bottom

6. **(b)** $z=3$, so $2y=11-3=8$ and $y=4$.
7. **(d)** $x=6-8+3=1$.
8. **(c)** One product for each of the 3 known values.
9. **(a)** From the bottom: $0+1+2+3=6$.

## Practice

1. [NAT] An upper triangular system has 50 equations and 50 unknowns, and no entry on or above the diagonal is 0 or 1. The total number of multiplications and divisions in back substitution is ______ .
   Answer: 1275
   Hint: Count one row at a time from the bottom. A row with $k$ known values needs $k$ multiplications, and one more operation at its diagonal entry.
   Solution: **Multiplications.** $0+1+\dots+49=\frac{50\cdot49}{2}=1225$. **Divisions.** One for each row: 50. **Together.** $1225+50=\mathbf{1275}$.
1b. [NAT] An upper triangular system has 40 equations and 40 unknowns, and no entry on or above the diagonal is 0 or 1. The total number of multiplications and divisions in back substitution is ______ .
   Answer: 820
   Solution: **Multiplications.** $0+1+\dots+39=\frac{40\cdot39}{2}=780$. **Divisions.** One for each row: 40. **Together.** $780+40=\mathbf{820}$.
2. [MCQ] A matrix is written as $A=LU$, where $L$ has only zeros above its diagonal and $U$ has only zeros below it. $L$ and $U$ are known, and all their entries can be different from 0 elsewhere. To solve $Ax=b$ you first solve $Lc=b$ and then $Ux=c$. For $n$ unknowns, the number of multiplications is of the order
   (A) $O(n)$
   (B) $O(n^2)$
   (C) $O(n^3)$
   (D) $O(n^4)$
   Answer: B
   Hint: Each of the two systems is triangular. Count the products of the first one. Is the second one different? Then compare the order of growth, not the exact number.
   Solution: **$Lc=b$.** The first equation has one unknown, so solve from the top: $0+1+\dots+(n-1)$ products. **$Ux=c$.** Solve from the bottom: the same number. **Together.** $2\cdot\frac{n(n-1)}{2}=n^2-n$, of the order $n^2$. Two times the same order is still this order. Answer **(B)**.
   ![A lower and an upper triangle, each half of a square.](assets/sol-two.png)
2b. [MCQ] $A$ and $B$ are full $n\times n$ matrices. Each entry of the product $AB$ is computed as one row of $A$ times one column of $B$. The number of multiplications is of the order
   (A) $O(n)$
   (B) $O(n^2)$
   (C) $O(n^3)$
   (D) $O(n^4)$
   Answer: C
   Solution: **One entry** needs $n$ products. **The matrix** $AB$ has $n^2$ entries. **Together.** $n^2\cdot n=n^3$. Answer **(C)**.
3. [MSQ] An upper triangular system has 10 equations and 10 unknowns, and all entries above the diagonal are different from 0. Which of the following statements about back substitution is/are correct?
   (A) It uses 45 multiplications
   (B) It uses 45 additions or subtractions
   (C) It needs 10 divisions even when all diagonal entries are 1
   (D) With 20 unknowns it uses 90 multiplications
   Answer: A, B
   Hint: Add the rows for 10 unknowns. For (C), ask whether a division by 1 is an operation you must do. For (D), put 20 into the formula instead of doubling.
   Solution: **(A)** $\frac{10\cdot9}{2}=45$: true. **(B)** One for each product: 45, true. **(C)** A division by 1 is not needed: false. **(D)** $\frac{20\cdot19}{2}=190$, about 4 times as many, not 2 times: false. Answer **(A), (B)**.
3b. [MSQ] An upper triangular system has 12 equations and 12 unknowns, and all entries above the diagonal are different from 0. Which of the following statements about back substitution is/are correct?
   (A) It uses 72 multiplications
   (B) It uses at most 12 divisions
   (C) The last row needs no multiplication
   (D) With 24 unknowns it uses 132 multiplications
   Answer: B, C
   Solution: **(A)** $\frac{12\cdot11}{2}=66$: false. **(B)** At most one for each row: true. **(C)** It has only one unknown: true. **(D)** $\frac{24\cdot23}{2}=276$: false. Answer **(B), (C)**.
4. [NAT] The unknowns $x_1,x_2,x_3,x_4$ satisfy the equations below. The value of $x_1$ is ______ .

   $$\begin{aligned}x_1+x_2-3x_3+2x_4&=10\\ x_2+2x_3-x_4&=5\\ 3x_3-x_4&=3\\ 2x_4&=6\end{aligned}$$

   Answer: 6
   Hint: Start with the equation that has one unknown. Move up one equation at a time, and put in every value you know, with its sign.
   Solution: **From the bottom.** $x_4=3$. $3x_3=3+3$, so $x_3=2$. $x_2=5-4+3=4$. **First equation.** $x_1=10-4+3\cdot2-2\cdot3=\mathbf{6}$.
4b. [NAT] The unknowns $x_1,x_2,x_3,x_4$ satisfy the equations below. The value of $x_1$ is ______ .

   $$\begin{aligned}x_1-2x_2+x_3+x_4&=1\\ 2x_2-x_3+x_4&=7\\ 2x_3+x_4&=8\\ 3x_4&=6\end{aligned}$$

   Answer: 4
   Solution: **From the bottom.** $x_4=2$. $2x_3=8-2$, so $x_3=3$. $2x_2=7+3-2=8$, so $x_2=4$. **First equation.** $x_1=1+2\cdot4-3-2=\mathbf{4}$.

#### Check answers · Only the fastest part counts

10. **(d)** $\frac{20\cdot21}{2}=210$.
11. **(c)** $2^2=4$. The constant $\frac12$ is in both counts, so it cancels.
12. **(a)** For a large $n$ the term $\frac{n^2}{2}$ is much larger than $50n$.
13. **(b)** $\frac{30^3}{3}=9000$ and $\frac{30^2}{2}=450$: 20 times as many.
14. **(d)** Person 1 shakes $n-1$ hands, the next one $n-2$ new hands, and so on: $\frac{n(n-1)}{2}$.
