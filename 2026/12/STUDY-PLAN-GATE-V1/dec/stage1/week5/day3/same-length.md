# A matrix that keeps every length

## Previous-year question

An $n\times n$ matrix $A$ with real entries satisfies the property $\lVert Ax\rVert_2=\lVert x\rVert_2$ for all $x\in\mathbb R^n$, where $\lVert\cdot\rVert_2$ denotes the Euclidean norm. Which of the following statements is/are ALWAYS correct?

- (A) $A$ must be orthogonal
- (B) $A=I$, where $I$ denotes the identity matrix, is the only solution
- (C) The eigenvalues of $A$ are either $+1$ or $-1$
- (D) $A$ has full rank

## Reading

### One product tells you everything

The length of a vector is $\lVert x\rVert=\sqrt{x_1^2+\dots+x_n^2}$, so $\lVert x\rVert^2=x^Tx$. In this reading all matrices are square and real.

A **length-preserving matrix** ==changes the direction of vectors, but never the length: $\lVert Ax\rVert=\lVert x\rVert$ for every $x$.== "For every $x$" is a strong condition: one good vector is not enough.

![Two sticks of equal length in different directions.](assets/term-cues/length-preserving-matrix.jpg)

> [check 1]
> $A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ and $x=\begin{pmatrix}3\\4\end{pmatrix}$. What is the length of $Ax$?
> (a) 5  (b) 7  (c) 1  (d) 25

> [twin 1]
> $A=\begin{pmatrix}0&2\\-2&0\end{pmatrix}$ and $x=\begin{pmatrix}3\\4\end{pmatrix}$. What is the length of $Ax$?
> (a) 5  (b) 14  (c) 20  (d) 10
> Answer: **(d)** $Ax=(8,-6)^T$, and $\sqrt{64+36}=10$.

The squared length of $Ax$ is $(Ax)^T(Ax)=x^T(A^TA)x$. So everything depends on one product. The **test product** of $A$ is ==the matrix $A^TA$: its entries are the dot products of the columns of $A$.==

![Two boards of tiles are laid on each other.](assets/term-cues/test-product.jpg)

An **orthogonal matrix** is ==a square matrix with $A^TA=I$: every column has length 1, and any two columns are perpendicular.== Such a matrix keeps every length, because $x^TIx=x^Tx$. The other direction is true as well: a square matrix that keeps every length is orthogonal.

![Three sticks of equal length stand at right angles.](assets/term-cues/orthogonal-matrix.jpg)

> [check 2]
> Which matrix keeps every length?
> (a) $\begin{pmatrix}1&1\\0&1\end{pmatrix}$  (b) $\begin{pmatrix}0.6&-0.8\\0.8&0.6\end{pmatrix}$  (c) $\begin{pmatrix}2&0\\0&0.5\end{pmatrix}$  (d) $\begin{pmatrix}1&1\\1&-1\end{pmatrix}$

> [twin 2]
> Which matrix keeps every length?
> (a) $\begin{pmatrix}0.8&0.6\\0.6&-0.8\end{pmatrix}$  (b) $\begin{pmatrix}0.5&0.5\\0.5&0.5\end{pmatrix}$  (c) $\begin{pmatrix}1&0\\1&1\end{pmatrix}$  (d) $\begin{pmatrix}0.6&0.6\\0.8&0.8\end{pmatrix}$
> Answer: **(a)** Both columns have length 1, and $0.8\cdot0.6-0.6\cdot0.8=0$.

> [check 3]
> $\lVert Ax\rVert=\lVert x\rVert$ holds for every $x$. What is $A^TA$?
> (a) $A$  (b) $0$  (c) $A^2$  (d) $I$

> [twin 3]
> $\lVert Ax\rVert=3\lVert x\rVert$ holds for every $x$. What is $A^TA$?
> (a) $I$  (b) $3I$  (c) $9I$  (d) $3A$
> Answer: **(c)** $x^TA^TAx=9\,x^Tx$ for every $x$. The squared length has the factor $3^2$.

> [check 4]
> A 2×2 matrix keeps the lengths of $(1,0)^T$ and $(0,1)^T$. What else is needed so that it keeps every length?
> (a) Nothing  (b) The matrix must be symmetric  (c) The two columns must be perpendicular  (d) All entries must be positive

> [twin 4]
> The two columns of a 2×2 matrix are perpendicular. What else is needed so that it keeps every length?
> (a) Nothing  (b) Both columns must have length 1  (c) The matrix must be symmetric  (d) The first column must be $(1,0)^T$
> Answer: **(b)** Perpendicular columns of another length give a stretch, as in $2I$.

### Turn, mirror, shuffle

There are many orthogonal matrices, not only $I$. Three kinds are easy to see.

A **rotation matrix** ==turns every vector by the same angle $\theta$: $\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$.== The turn goes against the clock.

![A hand of a dial is turned to a new place.](assets/term-cues/rotation-matrix.jpg)

A **reflection matrix** ==mirrors every vector in a line through 0.== For example, $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ mirrors in the horizontal axis.

![A shape and its mirror picture on the two sides of a line.](assets/term-cues/reflection-matrix.jpg)

A **permutation matrix** ==has one 1 in each row and in each column and only zeros elsewhere: it changes the order of the entries of $x$.== The same numbers in another order have the same length.

![Three blocks change places.](assets/term-cues/permutation-matrix.jpg)

> [see] Three matrices act on (3, 4)
> | matrix | result | length |
> | --- | --- | --- |
> | turn by 90° | (−4, 3) | 5 |
> | mirror | (3, −4) | 5 |
> | swap | (4, 3) | 5 |
> | $2I$ | (6, 8) | 10 |
> <->
> **The first three** change the place of the numbers or their sign. The sum of the squares stays $9+16$.
>
> **The last one** is not orthogonal: its columns have length 2.

> [check 5]
> The vector $(2,0)^T$ is turned by 90° against the clock. What is the result?
> (a) $(0,-2)^T$  (b) $(0,2)^T$  (c) $(-2,0)^T$  (d) $(2,2)^T$

> [twin 5]
> The vector $(0,3)^T$ is turned by 90° against the clock. What is the result?
> (a) $(-3,0)^T$  (b) $(3,0)^T$  (c) $(0,-3)^T$  (d) $(3,3)^T$
> Answer: **(a)** Up becomes left.

> [check 6]
> $\begin{pmatrix}0.6&b\\0.8&0.6\end{pmatrix}$ is orthogonal. What is $b$?
> (a) 0.8  (b) 0.6  (c) $-0.6$  (d) $-0.8$

> [twin 6]
> $\begin{pmatrix}c&-0.28\\0.28&0.96\end{pmatrix}$ is orthogonal. What is $c$?
> (a) $-0.96$  (b) 0.96  (c) 0.28  (d) 0.72
> Answer: **(b)** The columns are perpendicular: $-0.28c+0.28\cdot0.96=0$.

The **inverse** of an orthogonal matrix costs nothing: ==from $A^TA=I$ follows $A^{-1}=A^T$, so only change rows into columns.== The transpose turns back, mirrors back, or shuffles back.

![A board of tiles is flipped over its diagonal.](assets/term-cues/inverse.jpg)

> [check 7]
> $Q=\begin{pmatrix}0.6&-0.8\\0.8&0.6\end{pmatrix}$. What is the upper right entry of $Q^{-1}$?
> (a) 0.8  (b) $-0.8$  (c) 0.6  (d) $-1.25$

> [twin 7]
> $Q=\begin{pmatrix}0.6&-0.8\\0.8&0.6\end{pmatrix}$. What is the lower left entry of $Q^{-1}$?
> (a) 0.8  (b) 1.25  (c) $-0.8$  (d) 0.6
> Answer: **(c)** $Q^{-1}=Q^T$, so this is the upper right entry of $Q$.

![A stick is turned, mirrored and moved; its length mark stays the same.](assets/teach-same-stick.jpg)

> [look] The test product of a turn
> Take the matrix with two columns
> $$A=\begin{pmatrix}\qa{0.6}&\qb{-0.8}\\\qa{0.8}&\qb{0.6}\end{pmatrix}.$$
> Each column has the length 1:
> $$\qa{0.6}^2+\qa{0.8}^2=\qc{1},\qquad(\qb{-0.8})^2+\qb{0.6}^2=\qc{1}.$$
> The two columns are perpendicular:
> $$\qa{0.6}\cdot(\qb{-0.8})+\qa{0.8}\cdot\qb{0.6}=\qd{0}.$$
> These four numbers are the entries of the test product:
> $$A^TA=\begin{pmatrix}\qc{1}&\qd{0}\\\qd{0}&\qc{1}\end{pmatrix}=I.$$
> So $A$ is orthogonal.
> <->
> ![Two perpendicular arrows of length 1 inside a circle; they are the columns.](assets/setup-columns.png)
> <#>
> For $x=(5,10)^T$: $Ax=(-5,10)^T$, and both squared lengths are $25+100=125$.
>
> The diagonal of $A^TA$ shows the **lengths** [[c:1]], the other entries [[d:0]] show the **right angles**.

> [check 8 msq]
> Which matrices are orthogonal?
> (a) $\begin{pmatrix}0&1\\1&0\end{pmatrix}$  (b) $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$  (c) $\begin{pmatrix}1&1\\1&1\end{pmatrix}$  (d) $\begin{pmatrix}0&1\\1&1\end{pmatrix}$

> [twin 8]
> Which matrices are orthogonal?
> (a) $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$  (b) $\begin{pmatrix}2&0\\0&1\end{pmatrix}$  (c) $\begin{pmatrix}-1&0\\0&-1\end{pmatrix}$  (d) $\begin{pmatrix}1&0\\1&1\end{pmatrix}$
> Answer: **(a), (c)** In (b) a column has length 2. In (d) the first column has length $\sqrt2$.

#### Check answers · One product tells you everything

1. **(a)** $Ax=(-4,3)^T$, and $\sqrt{16+9}=5$.
2. **(b)** Both columns have length 1, and $0.6\cdot(-0.8)+0.8\cdot0.6=0$.
3. **(d)** $x^TA^TAx=x^Tx$ for every $x$ gives $A^TA=I$.
4. **(c)** The lengths of the columns are 1 already. Without the right angle, the length of $(1,1)^T$ changes.

### What is fixed and what is free

An orthogonal matrix never makes a vector shorter. So no vector except 0 can become 0.

**Full rank** means: ==only $x=0$ gives $Ax=0$, so the columns are independent and $A$ has an inverse.== Every length-preserving matrix has it: if $Ax=0$, then $\lVert x\rVert=\lVert Ax\rVert=0$.

![A row of posts that all stand; none is flat.](assets/term-cues/full-rank.jpg)

The **determinant** of an orthogonal matrix ==is $1$ or $-1$, because $\det(A)^2=\det(A^TA)=\det I=1$.== A turn has 1, a mirror has $-1$. The number $-1$ or $1$ alone does not make a matrix orthogonal.

![Two equal squares; one of them is turned over.](assets/term-cues/determinant.jpg)

A **unit-size eigenvalue** is ==an eigenvalue $\lambda$ with $|\lambda|=1$; all eigenvalues of an orthogonal matrix are of this kind.== They need not be real. The turn by 90° has the eigenvalues $i$ and $-i$, because no real vector keeps its direction. In general, a turn by $\theta$ has $\cos\theta\pm i\sin\theta$.

![A ring with small balls that all lie on it.](assets/term-cues/unit-size-eigenvalue.jpg)

> [graph] turn The length of Ax while x goes round the unit circle

> [check 9]
> Which determinants can a real orthogonal matrix have?
> (a) Only 1  (b) Every number except 0  (c) 1 and −1  (d) Only 0

> [twin 9]
> $Q$ is a real orthogonal matrix. What is $\det(Q^2)$?
> (a) 0  (b) −1  (c) 1 or −1  (d) 1
> Answer: **(d)** $\det(Q^2)=\det(Q)^2=(\pm1)^2=1$.

> [check 10]
> Which eigenvalues does the turn by 90°, $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, have?
> (a) $1$ and $-1$  (b) $i$ and $-i$  (c) $0$ and $1$  (d) $1$ and $1$

> [twin 10]
> Which eigenvalues does the swap $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ have?
> (a) $i$ and $-i$  (b) $0$ and $1$  (c) $1$ and $-1$  (d) $1$ and $1$
> Answer: **(c)** $(1,1)^T$ stays, and $(1,-1)^T$ becomes its opposite.

> [check 11]
> What is the rank of a 5×5 orthogonal matrix?
> (a) 1  (b) 4  (c) It depends on the matrix  (d) 5

> [twin 11]
> $A$ is a 5×5 orthogonal matrix. How many solutions does $Ax=0$ have?
> (a) Exactly one  (b) None  (c) Five  (d) Infinitely many
> Answer: **(a)** Only $x=0$, because every other vector keeps its length.

> [check 12]
> What is the sum of the two eigenvalues of a turn by 60° in the plane?
> (a) 1  (b) 0  (c) 2  (d) 0.5

> [twin 12]
> What is the sum of the two eigenvalues of a turn by 120° in the plane?
> (a) 1  (b) −1  (c) 0  (d) −0.5
> Answer: **(b)** The sum is the trace $2\cos120^\circ=-1$.

> [check 13]
> $A$ and $B$ are orthogonal and of the same size. Which matrix is always orthogonal too?
> (a) $A+B$  (b) $2A$  (c) $AB$  (d) $A-B$

> [twin 13]
> $A$ is orthogonal. Which matrix is always orthogonal too?
> (a) $A+I$  (b) $\frac12A$  (c) $A-A^T$  (d) $A^T$
> Answer: **(d)** $A^T=A^{-1}$ does the step back, and it keeps lengths too.

#### Check answers · Turn, mirror, shuffle

5. **(b)** Right becomes up.
6. **(d)** The columns are perpendicular: $0.6b+0.8\cdot0.6=0$, so $b=-0.8$.
7. **(a)** $Q^{-1}=Q^T$, so this is the lower left entry of $Q$.
8. **(a), (b)** In (c) the columns have length $\sqrt2$. In (d) the second column has length $\sqrt2$.

## Practice

1. [MSQ] A real $n\times n$ matrix $A$ satisfies $\lVert Ax\rVert=\lVert x\rVert$ for all $x\in\mathbb R^n$. Which of the following statements is/are ALWAYS correct?
   (A) The columns of $A$ have length 1 and are perpendicular to each other
   (B) $A$ is symmetric
   (C) $Ax=b$ has exactly one solution for every $b$
   (D) The trace of $A$ is $n$
   Answer: A, C
   Hint: Keeping every length means one matrix equation. Test each statement on a turn.
   Solution: **Test product.** $A^TA=I$. **(A)** These are the entries of $A^TA$: true. **(B)** The turn by 90° is not symmetric: false. **(C)** $A$ has full rank: true. **(D)** The turn by 90° has the trace 0: false. Answer **(A), (C)**.
1b. [MSQ] A real $n\times n$ matrix $A$ satisfies $\lVert Ax\rVert=2\lVert x\rVert$ for all $x\in\mathbb R^n$. Which of the following statements is/are ALWAYS correct?
   (A) $A^TA=4I$
   (B) $A$ has full rank
   (C) Every real eigenvalue of $A$ is $2$ or $-2$
   (D) $\det A=2^n$
   Answer: A, B, C
   Solution: **Half of it.** $\frac12A$ is orthogonal. **(A)** $A^TA=2^2I$: true. **(B)** Only 0 becomes 0: true. **(C)** $Ax=\lambda x$ gives $|\lambda|=2$: true. **(D)** The determinant can also be $-2^n$, as for a mirror times 2: false. Answer **(A), (B), (C)**.
2. [NAT] $\begin{pmatrix}a&0.8\\-0.8&b\end{pmatrix}$ is orthogonal and $a>0$. The value of $a+b$ is ______ .
   Answer: 1.2
   Hint: Each column has length 1, and the two columns are perpendicular.
   Solution: **Length of column 1.** $a^2+0.64=1$, so $a=0.6$. **Right angle.** $0.8a-0.8b=0$, so $b=a$. **Sum.** $0.6+0.6=\mathbf{1.2}$.
   ![Two perpendicular columns of length 1.](assets/sol-columns.png)
2b. [NAT] $\begin{pmatrix}a&0.96\\-0.96&b\end{pmatrix}$ is orthogonal and $a>0$. The value of $a+b$ is ______ .
   Answer: 0.56
   Solution: **Length of column 1.** $a^2+0.9216=1$, so $a=0.28$. **Right angle.** $0.96a-0.96b=0$, so $b=a$. **Sum.** $0.28+0.28=\mathbf{0.56}$.
3. [NAT] $Q$ is a 3×3 orthogonal matrix, $\lVert x\rVert=3$, $\lVert y\rVert=4$ and $x^Ty=5$. The value of $\lVert Q(x+y)\rVert^2$ is ______ .
   Answer: 35
   Hint: An orthogonal matrix keeps lengths, so it drops out. Expand the square of the sum.
   Solution: **Drop $Q$.** $\lVert Q(x+y)\rVert=\lVert x+y\rVert$. **Expand.** $\lVert x\rVert^2+2x^Ty+\lVert y\rVert^2=9+10+16=\mathbf{35}$.
3b. [NAT] $Q$ is a 3×3 orthogonal matrix, $\lVert x\rVert=2$, $\lVert y\rVert=5$ and $x^Ty=3$. The value of $\lVert Q(x-y)\rVert^2$ is ______ .
   Answer: 23
   Solution: **Drop $Q$.** $\lVert Q(x-y)\rVert=\lVert x-y\rVert$. **Expand.** $\lVert x\rVert^2-2x^Ty+\lVert y\rVert^2=4-6+25=\mathbf{23}$.
4. [MCQ] How many 2×2 orthogonal matrices have only whole numbers as entries?
   (A) 2
   (B) 4
   (C) 16
   (D) 8
   Answer: D
   Hint: What can a column of length 1 look like with whole numbers? Count the choices column by column.
   Solution: **Columns of length 1** with whole numbers have one entry $\pm1$ and one 0. **Column 1:** 4 choices. **Column 2** is perpendicular to it: 2 choices. $4\cdot2=8$. Answer **(D)**.
4b. [MCQ] How many 4×4 diagonal matrices are orthogonal?
   (A) 4
   (B) 8
   (C) 16
   (D) Infinitely many
   Answer: C
   Solution: **Diagonal entries** must be $1$ or $-1$, because each column has length 1. The right angles are there already. $2^4=16$. Answer **(C)**.

#### Check answers · What is fixed and what is free

9. **(c)** $\det(A)^2=1$. A turn has 1, a mirror has $-1$.
10. **(b)** $\lambda^2+1=0$. Both have the size 1, but they are not real.
11. **(d)** Only 0 becomes 0, so all five columns are independent.
12. **(a)** The sum is the trace $2\cos60^\circ=1$.
13. **(c)** First $B$ keeps the length, then $A$ keeps it again.
