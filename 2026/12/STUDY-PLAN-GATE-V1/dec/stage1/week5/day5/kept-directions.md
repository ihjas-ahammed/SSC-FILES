# Keep some directions, lose the rest

## Previous-year question

Let $x_1,x_2,x_3,x_4,x_5$ be a system of orthonormal vectors in $\mathbb R^{10}$. Consider the matrix $A=x_1x_1^T+\dots+x_5x_5^T$. Which of the following statements is/are correct?

- (A) Singular values of $A$ are also its eigenvalues
- (B) Singular values of $A$ are either 0 or 1
- (C) Determinant of $A$ is 1
- (D) $A$ is invertible

## Reading

### One direction, one matrix

The **outer product** of a column $x$ is ==the matrix $xx^T$: its entry in row $i$ and column $j$ is $x_ix_j$.== The other order, $x^Tx$, is only a number, the squared length.

![A column and a row, and between them a square board.](assets/term-cues/outer-product.jpg)

> [check 1]
> $x=\begin{pmatrix}1\\2\end{pmatrix}$. What is $xx^T$?
> (a) $\begin{pmatrix}1&0\\0&4\end{pmatrix}$  (b) $\begin{pmatrix}5&0\\0&5\end{pmatrix}$  (c) $\begin{pmatrix}1&2\\1&2\end{pmatrix}$  (d) $\begin{pmatrix}1&2\\2&4\end{pmatrix}$

> [twin 1]
> $x=\begin{pmatrix}2\\-1\end{pmatrix}$. What is $xx^T$?
> (a) $\begin{pmatrix}4&-2\\-2&1\end{pmatrix}$  (b) $\begin{pmatrix}4&0\\0&1\end{pmatrix}$  (c) $\begin{pmatrix}4&2\\2&1\end{pmatrix}$  (d) $\begin{pmatrix}2&-1\\2&-1\end{pmatrix}$
> Answer: **(a)** The entries are $2\cdot2$, $2\cdot(-1)$, $(-1)\cdot2$ and $(-1)\cdot(-1)$.

> [check 2]
> $x$ is a column in $\mathbb R^4$. What is the size of $xx^T$?
> (a) $1\times1$  (b) $4\times4$  (c) $4\times1$  (d) $8\times8$

> [twin 2]
> $x$ is a column in $\mathbb R^6$. What is the size of $x^Tx$?
> (a) $6\times6$  (b) $6\times1$  (c) $1\times1$  (d) $12\times12$
> Answer: **(c)** A row times a column is one number.

From now on $u$ is a unit vector, so $u^Tu=1$. The **coordinate** of $v$ along $u$ is ==the number $u^Tv$: it says how far $v$ reaches in the direction $u$.==

![A slanted arrow over a line; its piece on the line is coloured.](assets/term-cues/coordinate.jpg)

Now put both together: $(uu^T)v=u(u^Tv)$. The matrix $uu^T$ takes the coordinate and puts it back on $u$. Everything perpendicular to $u$ is gone.

> [check 3]
> $u$ is a unit vector and $u^Tv=5$. What is $uu^Tv$?
> (a) $5$  (b) $v$  (c) $5u$  (d) $25u$

> [twin 3]
> $u$ is a unit vector and $u^Tv=0$. What is $uu^Tv$?
> (a) $v$  (b) $u$  (c) $1$  (d) The zero vector
> Answer: **(d)** The coordinate is 0, and $0\cdot u$ is the zero vector.

> [check 4]
> $u$ is a unit vector. What is $uu^Tu$?
> (a) $u$  (b) $1$  (c) $2u$  (d) The zero vector

> [twin 4]
> $u$ is a unit vector and $v=3u$. What is $uu^Tv$?
> (a) $u$  (b) $3u$  (c) $9u$  (d) $3$
> Answer: **(b)** The coordinate is $u^T(3u)=3$. A vector along $u$ is not changed.

### A few directions together

An **orthonormal system** is ==a set of unit vectors, any two of them perpendicular: $u_i^Tu_i=1$ and $u_i^Tu_j=0$.==

![Two equal arrows with a right angle between them.](assets/term-cues/orthonormal-system.jpg)

> [check 5]
> $u_1,u_2$ are orthonormal. What is $u_1^T(u_1+u_2)$?
> (a) 0  (b) 2  (c) 1  (d) −1

> [twin 5]
> $u_1,u_2$ are orthonormal. What is the squared length of $u_1+u_2$?
> (a) 0  (b) 1  (c) 4  (d) 2
> Answer: **(d)** $1+0+0+1=2$. The mixed products are 0.

A **projection sum** is ==the matrix $A=u_1u_1^T+\dots+u_ku_k^T$ of an orthonormal system.== It works out all $k$ coordinates of $v$ and adds the pieces.

![Three thin sheets give one thick block.](assets/term-cues/projection-sum.jpg)

The **kept part** of $v$ is ==$Av$: all that $v$ has in the directions $u_1,\dots,u_k$.==

![The shadow of a slanted arrow on a floor.](assets/term-cues/kept-part.jpg)

The **lost part** is ==$v-Av$: it is perpendicular to every $u_i$.== The two parts meet at a right angle, so their squared lengths add to the squared length of $v$.

![The upright piece from the floor to the arrow tip.](assets/term-cues/lost-part.jpg)

![A slanted arrow and its shadow on a flat floor.](assets/teach-shadow.jpg)

> [look] The kept part keeps its coordinates
> Let $u_1,\dots,u_k$ be orthonormal. Take the coordinates $\qa{c_i}=u_i^Tv$ and call the rest $\qc{r}=v-\sum_i\qa{c_i}u_i$. Then $u_j^T\qc{r}=\qa{c_j}-\qa{c_j}=0$ for every $j$: the rest is perpendicular to all $u_j$. The matrix works out the coordinates and adds the pieces:
> $$Av=\sum_i u_i\,(u_i^Tv)=\sum_i\qa{c_i}u_i.$$
> So $\qc{r}$ is the lost part. The kept part has the same coordinates $\qa{c_i}$ again, and a second step gives
> $$A(Av)=\sum_i\qa{c_i}u_i=Av,\qquad A\qc{r}=0.$$
> <->
> ![A plane with the directions u1 and u2; an arrow v, its kept part in the plane and its lost part upright.](assets/setup-kept.png)
> <#>
> Let $A=u_1u_1^T+u_2u_2^T$ in $\mathbb R^4$ and $v=\qa{3}u_1+\qa{2}u_2+\qc{4}w$, with a unit vector $w$ perpendicular to both. Then $Av=\qa{3}u_1+\qa{2}u_2$ and $v-Av=\qc{4}w$. Squared lengths: $9+4=13$ is kept, $16$ is lost, and $13+16=29$ is $\lVert v\rVert^2$.
>
> **Inside** the kept directions $A$ changes nothing. **Perpendicular** to them $A$ gives 0.

> [check 6]
> $A=u_1u_1^T+u_2u_2^T$ with $u_1,u_2$ orthonormal, and $v=7u_1-2u_2$. What is $Av$?
> (a) $5u_1$  (b) $7u_1-2u_2$  (c) $7u_1$  (d) The zero vector

> [twin 6]
> $A=u_1u_1^T+u_2u_2^T$ with $u_1,u_2$ orthonormal, and $v=7u_1+5w$. The vector $w$ is perpendicular to both. What is $Av$?
> (a) $7u_1$  (b) $5w$  (c) $7u_1+5w$  (d) The zero vector
> Answer: **(a)** The part along $w$ is lost.

> [check 7]
> $e_1,e_2,e_3$ are the unit vectors of the axes in $\mathbb R^3$, and $A=e_1e_1^T+e_3e_3^T$. What is $A\begin{pmatrix}4\\5\\6\end{pmatrix}$?
> (a) $\begin{pmatrix}4\\5\\0\end{pmatrix}$  (b) $\begin{pmatrix}0\\5\\0\end{pmatrix}$  (c) $\begin{pmatrix}4\\5\\6\end{pmatrix}$  (d) $\begin{pmatrix}4\\0\\6\end{pmatrix}$

> [twin 7]
> $e_1,e_2,e_3$ are the unit vectors of the axes in $\mathbb R^3$, and $A=e_2e_2^T+e_3e_3^T$. What is $A\begin{pmatrix}4\\5\\6\end{pmatrix}$?
> (a) $\begin{pmatrix}4\\0\\0\end{pmatrix}$  (b) $\begin{pmatrix}4\\5\\0\end{pmatrix}$  (c) $\begin{pmatrix}0\\5\\6\end{pmatrix}$  (d) $\begin{pmatrix}4\\5\\6\end{pmatrix}$
> Answer: **(c)** The second and the third entry are kept, the first one is lost.

The **repeated projection** changes nothing: ==$A^2=A$, because the kept part has nothing left to lose.==

![The same arrow on two floors.](assets/term-cues/repeated-projection.jpg)

> [check 8 msq]
> $u_1,u_2$ are orthonormal in $\mathbb R^5$, and $A=u_1u_1^T+u_2u_2^T$. Which statements are true?
> (a) $A^T=A$  (b) $A^2=A$  (c) $A=I$  (d) $Au_1=u_1$

> [twin 8]
> $u_1,u_2,u_3$ are orthonormal in $\mathbb R^3$, and $A=u_1u_1^T+u_2u_2^T+u_3u_3^T$. Which statements are true?
> (a) $A=I$  (b) $Av=0$ for some $v\neq0$  (c) $A^2=A$  (d) $A$ has an inverse
> Answer: **(a), (c), (d)** Three perpendicular directions fill the whole of $\mathbb R^3$. Nothing is lost, so $Av=v$ for every $v$.

#### Check answers · One direction, one matrix

1. **(d)** The entries are $1\cdot1$, $1\cdot2$, $2\cdot1$ and $2\cdot2$.
2. **(b)** A column with 4 entries times a row with 4 entries gives $4\times4$.
3. **(c)** $u(u^Tv)=u\cdot5$: a vector, not a number.
4. **(a)** $u(u^Tu)=u\cdot1$. The direction $u$ is kept.

### Eigenvalues 1 and 0

> [see] The two kinds of directions
> | $v$ | $Av$ | eigenvalue | how many |
> | --- | --- | --- | --- |
> | $u_1,\dots,u_k$ | $v$ | 1 | $k$ |
> | perpendicular | 0 | 0 | $n-k$ |
> <->
> $A$ is built from $k$ orthonormal vectors of $\mathbb R^n$.
>
> **Together:** $k+(n-k)=n$ eigenvalues. There are no others.

The **orthogonal complement** is ==the set of all vectors that are perpendicular to every $u_i$.== It has the dimension $n-k$.

![A pole that stands upright on a floor.](assets/term-cues/orthogonal-complement.jpg)

A **zero eigenvalue** means: ==some vector $v\ne0$ is sent to 0.== Then no matrix can bring it back: there is no inverse, and the determinant is 0.

![An upright arrow becomes a dot.](assets/term-cues/zero-eigenvalue.jpg)

> [graph] kept Turn a unit vector: how much is kept?

> [check 9]
> $A$ is the projection sum of 3 orthonormal vectors in $\mathbb R^7$. How often does the eigenvalue 1 occur?
> (a) 3  (b) 7  (c) 4  (d) 1

> [twin 9]
> $A$ is the projection sum of 3 orthonormal vectors in $\mathbb R^8$. How often does the eigenvalue 0 occur?
> (a) 3  (b) 5  (c) 8  (d) 0
> Answer: **(b)** The complement has the dimension $8-3$.

The **trace** is ==the sum of the diagonal entries; it is also the sum of the eigenvalues.== For $xx^T$ it is $x_1^2+\dots+x_n^2=x^Tx$. So each unit vector of a projection sum adds 1.

![A board with a coloured diagonal.](assets/term-cues/trace.jpg)

> [check 10]
> $A$ is the projection sum of 4 orthonormal vectors in $\mathbb R^9$. What is the trace of $A$?
> (a) 9  (b) 5  (c) 4  (d) 1

> [twin 10]
> $x=\begin{pmatrix}1\\2\\3\end{pmatrix}$. What is the trace of $xx^T$?
> (a) 6  (b) 1  (c) 3  (d) 14
> Answer: **(d)** The diagonal is 1, 4, 9.

> [check 11]
> $A$ is the projection sum of 2 orthonormal vectors in $\mathbb R^6$. What is the rank of $A$?
> (a) 6  (b) 2  (c) 4  (d) 1

> [twin 11]
> $x\ne0$ is a column in $\mathbb R^6$. What is the rank of $xx^T$?
> (a) 1  (b) 6  (c) 0  (d) 5
> Answer: **(a)** Every column of $xx^T$ is a multiple of $x$.

> [check 12]
> $A$ is the projection sum of 3 orthonormal vectors in $\mathbb R^7$. What is $\det A$?
> (a) 1  (b) 3  (c) −1  (d) 0

> [twin 12]
> $A$ is the projection sum of 4 orthonormal vectors in $\mathbb R^4$. What is $\det A$?
> (a) 0  (b) 4  (c) 1  (d) 16
> Answer: **(c)** Four directions fill $\mathbb R^4$, so $A=I$.

A **symmetric matrix** has $S^T=S$. ==Its singular values are the absolute values of its eigenvalues.== When no eigenvalue is negative, the two lists are the same.

![A board with two halves that are mirror images.](assets/term-cues/symmetric-matrix.jpg)

> [check 13]
> A symmetric matrix has the eigenvalues 3, 0 and −2. What are its singular values?
> (a) 3, 2, 0  (b) 3, 0, −2  (c) 9, 4, 0  (d) 3, 0, 0

> [twin 13]
> A symmetric matrix has the eigenvalues −5 and 1. What are its singular values?
> (a) 1, −5  (b) 5, 1  (c) 25, 1  (d) 1, 0
> Answer: **(b)** Take the absolute values: 5 and 1. A singular value is never negative.

#### Check answers · A few directions together

5. **(c)** $u_1^Tu_1+u_1^Tu_2=1+0$.
6. **(b)** Both parts of $v$ lie in the kept directions.
7. **(d)** The first and the third entry are kept, the second one is lost.
8. **(a), (b), (d)** In $\mathbb R^5$ three directions are lost, so $A$ is not $I$.

## Practice

1. [MSQ] $u_1,u_2,u_3$ are orthonormal in $\mathbb R^8$, $A=u_1u_1^T+u_2u_2^T+u_3u_3^T$ and $B=I-A$. Which statements are correct?
   (A) $B^2=B$
   (B) The rank of $B$ is 5
   (C) $Bu_1=u_1$
   (D) $AB=0$
   Answer: A, B, D
   Hint: $B$ keeps exactly what $A$ loses. For each statement ask which directions stay and which go to 0.
   Solution: **Idea.** $Bv=v-Av$, so $B$ keeps the lost part of $A$. **(A)** $B$ is a projection too: right. **(B)** The complement has the dimension $8-3=5$: right. **(C)** $Bu_1=u_1-u_1=0$: wrong. **(D)** $A-A^2=0$: right. Answer **(A), (B), (D)**.
1b. [MSQ] $u_1,u_2$ are orthonormal in $\mathbb R^6$, $A=u_1u_1^T+u_2u_2^T$ and $C=I-2A$. Which statements are correct?
   (A) $C^2=I$
   (B) $C$ has an inverse
   (C) $Cu_1=u_1$
   (D) The trace of $C$ is 4
   Answer: A, B
   Solution: **Idea.** $C$ turns the kept directions round and leaves the others. **(A)** $I-4A+4A^2=I$: right. **(B)** $C$ is its own inverse: right. **(C)** $Cu_1=u_1-2u_1=-u_1$: wrong. **(D)** $6-2\cdot2=2$: wrong. Answer **(A), (B)**.
2. [NAT] $u_1=\frac13\begin{pmatrix}1\\2\\2\end{pmatrix}$, $u_2=\frac13\begin{pmatrix}2\\1\\-2\end{pmatrix}$, $A=u_1u_1^T+u_2u_2^T$ and $v=\begin{pmatrix}3\\3\\3\end{pmatrix}$. The value of $\lVert Av\rVert^2$ is ______ .
   Answer: 26
   Hint: Work out the two coordinates first. The directions are perpendicular, so the squared lengths of the pieces add.
   Solution: **Coordinates.** $u_1^Tv=\frac13(3+6+6)=5$ and $u_2^Tv=\frac13(6+3-6)=1$. **Kept part.** $Av=5u_1+u_2$. **Squared length.** The mixed products are 0:
   $$\lVert Av\rVert^2=5^2+1^2=\mathbf{26}.$$
2b. [NAT] $u_1=\frac13\begin{pmatrix}1\\2\\2\end{pmatrix}$, $u_2=\frac13\begin{pmatrix}2\\1\\-2\end{pmatrix}$, $A=u_1u_1^T+u_2u_2^T$ and $v=\begin{pmatrix}6\\0\\3\end{pmatrix}$. The value of $\lVert v-Av\rVert^2$ is ______ .
   Answer: 25
   Solution: **Coordinates.** $u_1^Tv=4$ and $u_2^Tv=2$. **Kept.** $16+4=20$. **All.** $36+0+9=45$. **Lost.** $45-20=\mathbf{25}$.
3. [NAT] $u_1,u_2,u_3$ are orthonormal in $\mathbb R^6$ and $M=2u_1u_1^T+5u_2u_2^T+3u_3u_3^T$. The trace of $M^2$ is ______ .
   Answer: 38
   Hint: What does $M$ do with $u_1$, and what does $M$ do with the result? The trace is the sum of the eigenvalues.
   Solution: **Eigenvalues of $M$.** $Mu_1=2u_1$, $Mu_2=5u_2$, $Mu_3=3u_3$, and three times 0. **Eigenvalues of $M^2$.** Each direction is multiplied twice: 4, 25, 9 and three times 0. **Trace.** Add them:
   $$4+25+9=\mathbf{38}.$$
3b. [NAT] $u_1,u_2,u_3$ are orthonormal in $\mathbb R^5$ and $M=u_1u_1^T-2u_2u_2^T+4u_3u_3^T$. The trace of $M^2$ is ______ .
   Answer: 21
   Solution: **Eigenvalues of $M$.** 1, −2, 4 and twice 0. **Eigenvalues of $M^2$.** 1, 4, 16 and twice 0. **Trace.** $1+4+16=\mathbf{21}$.
4. [MCQ] $A$ is the projection sum of $k$ orthonormal vectors in $\mathbb R^{12}$, and the null space of $A$ has the dimension 7. What is the trace of $A$?
   (A) 7
   (B) 5
   (C) 12
   (D) 1
   Answer: B
   Hint: The null space holds the lost directions. Kept and lost directions together fill the whole space.
   Solution: **Lost directions.** The null space has the dimension $12-k=7$, so $k=5$.
   ![Twelve boxes for the twelve eigenvalues: five times 1 and seven times 0.](assets/sol-kept.png)
   **Trace.** Each kept direction adds 1, each lost one adds 0: the sum is 5. Answer **(B)**.
4b. [MCQ] $A$ is the projection sum of orthonormal vectors in $\mathbb R^n$. Its trace is 4, and its null space has the dimension 5. What is $n$?
   (A) 4
   (B) 5
   (C) 20
   (D) 9
   Answer: D
   Solution: **Kept directions.** The trace 4 means $k=4$. **Lost directions.** 5. **Together.** $n=4+5=9$. Answer **(D)**.

#### Check answers · Eigenvalues 1 and 0

9. **(a)** Each of the three vectors is kept.
10. **(c)** Each unit vector adds 1.
11. **(b)** All results $Av$ are built from $u_1$ and $u_2$.
12. **(d)** Four directions are lost, so 0 is an eigenvalue.
13. **(a)** Take the absolute values: 3, 0 and 2.
