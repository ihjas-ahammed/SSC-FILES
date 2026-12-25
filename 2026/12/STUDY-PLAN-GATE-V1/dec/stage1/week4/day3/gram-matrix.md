# Independent vectors make an invertible matrix

## Previous-year question

Let $\{x_1,x_2,\dots,x_n\}$ be a set of linearly independent vectors in $\mathbb{R}^n$. Let the $(i,j)$-th element of matrix $A\in\mathbb{R}^{n\times n}$ be given by $A_{ij}=x_i^Tx_j$, $1\le i,j\le n$. Which one of the following statements is correct?

- (A) $A$ is invertible
- (B) $0$ is a singular value of $A$
- (C) Determinant of $A$ is $0$
- (D) $z^TAz=0$ for some non-zero $z\in\mathbb{R}^n$

## Reading

### Independent or dependent

A **linear combination** of $x_1,\dots,x_k$ is ==the vector $z_1x_1+z_2x_2+\dots+z_kx_k$ for some numbers $z_1,\dots,z_k$.== Stretch each vector by its number, then add.

![Two arrows placed tip to tail and one arrow from the start to the end.](assets/term-cues/linear-combination.jpg)

> [check 1]
> $x_1=(1,0)^T$ and $x_2=(1,1)^T$. What is $2x_1+3x_2$?
> (a) $(5,3)^T$  (b) $(3,5)^T$  (c) $(2,3)^T$  (d) $(5,6)^T$

> [twin 1]
> $x_1=(1,2)^T$ and $x_2=(1,1)^T$. What is $3x_1-x_2$?
> (a) $(4,7)^T$  (b) $(3,6)^T$  (c) $(2,5)^T$  (d) $(2,1)^T$
> Answer: **(c)** $(3,6)^T-(1,1)^T=(2,5)^T$.

**A matrix does the same work.** Write the vectors as the columns of a matrix $X$. Then the product $Xz$ is exactly the linear combination $z_1x_1+\dots+z_kx_k$.

**Linearly independent** vectors are vectors of which ==none can be made from the others: $Xz=0$ holds only for $z=0$.== So every non-zero $z$ gives a non-zero vector $Xz$. This one sentence answers the question of today.

![Three arrows from one point in three clearly different directions; one leaves the flat base.](assets/term-cues/independent-vectors.jpg)

> [check 2]
> Which pair of vectors is linearly independent?
> (a) $(1,2)^T,\ (2,4)^T$  (b) $(0,0)^T,\ (1,3)^T$  (c) $(3,-3)^T,\ (-1,1)^T$  (d) $(1,2)^T,\ (2,1)^T$

> [twin 2]
> Which pair of vectors is linearly independent?
> (a) $(2,6)^T,\ (1,3)^T$  (b) $(1,4)^T,\ (4,1)^T$  (c) $(5,0)^T,\ (0,0)^T$  (d) $(-2,4)^T,\ (1,-2)^T$
> Answer: **(b)** Neither is a multiple of the other. In (a) and (d) one is a multiple of the other, and (c) contains the zero vector.

**Linearly dependent** vectors are vectors for which ==some non-zero $z$ gives $Xz=0$.== Then one of them is a combination of the others and brings no new direction.

![Three arrows that lie in one flat plate; the third lies between the other two.](assets/term-cues/dependent-vectors.jpg)

> [check 3]
> The vectors $(1,1,0)^T$, $(0,1,1)^T$ and $(1,2,a)^T$ are linearly dependent. What is $a$?
> (a) $2$  (b) $1$  (c) $0$  (d) $-1$

> [twin 3]
> The vectors $(1,0,1)^T$, $(0,1,1)^T$ and $(2,1,a)^T$ are linearly dependent. What is $a$?
> (a) $3$  (b) $2$  (c) $1$  (d) $0$
> Answer: **(a)** The first two entries force $2x_1+x_2=(2,1,3)^T$.

The **rank** of a matrix is ==the largest number of linearly independent columns.== For $n$ independent columns the rank is $n$, the highest possible. In $\mathbb{R}^n$ there are never more than $n$ independent vectors.

![Four arrows from one point; all of them lie in one flat tile.](assets/term-cues/rank.jpg)

> [check 4]
> What is the rank of $\begin{bmatrix}1&2&0\\2&4&1\end{bmatrix}$?
> (a) $1$  (b) $3$  (c) $2$  (d) $0$

> [twin 4]
> What is the rank of $\begin{bmatrix}1&2&3\\2&4&6\end{bmatrix}$?
> (a) $2$  (b) $3$  (c) $0$  (d) $1$
> Answer: **(d)** Every column is a multiple of $(1,2)^T$.

### The table of all dot products

The dot product of $x$ and $y$ is $x^Ty=x_1y_1+\dots+x_ny_n$, one number. The **Gram matrix** of $x_1,\dots,x_n$ is ==the table of all their dot products: $A_{ij}=x_i^Tx_j$.== On the diagonal stand the squared lengths $x_i^Tx_i=\lVert x_i\rVert^2$. Because $x_i^Tx_j=x_j^Tx_i$, the table is symmetric: $A^T=A$.

![A board of nine tiles whose colours are mirrored about the diagonal.](assets/term-cues/gram-matrix.jpg)

> [see] The Gram matrix of two vectors
> $x_1=\begin{bmatrix}1\\2\end{bmatrix},\quad x_2=\begin{bmatrix}3\\1\end{bmatrix}$
>
> Squared lengths: $x_1^Tx_1=5$ and $x_2^Tx_2=10$.
>
> The dot product: $x_1^Tx_2=5$.
> <->
> $A=\begin{bmatrix}5&5\\5&10\end{bmatrix}$
>
> In one step: $A=X^TX$ with $X=\begin{bmatrix}1&3\\2&1\end{bmatrix}$. The vectors are the columns of $X$ and the rows of $X^T$.

> [check 5]
> $x_1=(1,2)^T$ and $x_2=(3,0)^T$. What is $A_{12}$ in their Gram matrix?
> (a) $5$  (b) $9$  (c) $6$  (d) $3$

> [twin 5]
> $x_1=(2,1)^T$ and $x_2=(1,4)^T$. What is $A_{12}$ in their Gram matrix?
> (a) $5$  (b) $6$  (c) $17$  (d) $8$
> Answer: **(b)** $2\cdot1+1\cdot4=6$.

> [check 6]
> $x_1=(1,0)^T$ and $x_2=(1,1)^T$. What is their Gram matrix?
> (a) $\begin{bmatrix}1&1\\1&2\end{bmatrix}$  (b) $\begin{bmatrix}1&1\\0&1\end{bmatrix}$  (c) $\begin{bmatrix}1&0\\0&2\end{bmatrix}$  (d) $\begin{bmatrix}2&1\\1&1\end{bmatrix}$

> [twin 6]
> $x_1=(2,0)^T$ and $x_2=(1,1)^T$. What is their Gram matrix?
> (a) $\begin{bmatrix}2&1\\0&1\end{bmatrix}$  (b) $\begin{bmatrix}2&2\\2&4\end{bmatrix}$  (c) $\begin{bmatrix}4&2\\2&2\end{bmatrix}$  (d) $\begin{bmatrix}4&0\\0&2\end{bmatrix}$
> Answer: **(c)** $x_1^Tx_1=4$, $x_1^Tx_2=2$, $x_2^Tx_2=2$.

> [look] What the number zᵀAz means for a Gram matrix
> $$\begin{aligned}&A=\qa{X^T}\qa{X} &&\text{Gram matrix}\\ &z^TAz=z^T\qa{X^T}\,\qa{X}z &&\text{put it in}\\ &=(\qb{Xz})^T(\qb{Xz}) &&(Xz)^T=z^TX^T\\ &=\qc{\lVert Xz\rVert^2} &&\text{dot product with itself}\end{aligned}$$
> <->
> ![Two arrows tip to tail, z₁x₁ and z₂x₂; the arrow from start to end is Xz, with its length marked.](assets/setup-energy.png)
> <#>
> Take $x_1=(1,0)^T$, $x_2=(1,1)^T$ and $z=(1,1)^T$. Then [[b:Xz = (2, 1)ᵀ]], and its squared length is [[c:4 + 1 = 5]]. The long way gives the same: $z^TAz=1+1+1+2=5$, the sum of all four entries of $A$.
>
> $z^TAz$ is a squared length. It is never negative, and it is 0 only when the combination $Xz$ is the zero vector.

> [check 7]
> $x_1=(1,0)^T$, $x_2=(0,2)^T$, and $A$ is their Gram matrix. What is $z^TAz$ for $z=(3,1)^T$?
> (a) $5$  (b) $13$  (c) $25$  (d) $11$

> [twin 7]
> $x_1=(1,1)^T$, $x_2=(0,1)^T$, and $A$ is their Gram matrix. What is $z^TAz$ for $z=(1,-2)^T$?
> (a) $5$  (b) $1$  (c) $0$  (d) $2$
> Answer: **(d)** $Xz=x_1-2x_2=(1,-1)^T$, and $1+1=2$.

#### Check answers · Independent or dependent

1. **(a)** $(2,0)^T+(3,3)^T=(5,3)^T$.
2. **(d)** Neither is a multiple of the other. In (a) and (c) one is a multiple of the other, and (b) contains the zero vector.
3. **(b)** The first two entries force $x_1+x_2=(1,2,1)^T$.
4. **(c)** $(1,2)^T$ and $(0,1)^T$ are independent. The middle column is $2\cdot(1,2)^T$. Two entries allow at most rank 2.

### Every way to say "invertible"

The **null space** of $A$ is ==the set of all vectors $z$ with $Az=0$.== The zero vector is always in it. The question is whether there is another one.

![Several arrows enter a machine; one of them ends inside as a dot.](assets/term-cues/null-space.jpg)

> [check 8]
> Which vector is in the null space of $\begin{bmatrix}1&2\\2&4\end{bmatrix}$?
> (a) $(1,2)^T$  (b) $(1,-2)^T$  (c) $(2,-1)^T$  (d) $(0,1)^T$

> [twin 8]
> Which vector is in the null space of $\begin{bmatrix}1&3\\2&6\end{bmatrix}$?
> (a) $(3,-1)^T$  (b) $(1,3)^T$  (c) $(1,-3)^T$  (d) $(3,1)^T$
> Answer: **(a)** $1\cdot3+3\cdot(-1)=0$ and $2\cdot3+6\cdot(-1)=0$.

An **invertible** matrix is a square matrix $A$ whose work ==can be undone: there is a matrix $A^{-1}$ with $A^{-1}A=I$.== This is possible exactly when only $z=0$ goes to 0. If a non-zero $z$ also went to 0, nothing could tell afterwards which vector it was.

![A square becomes a slanted shape, and a second machine makes the square again.](assets/term-cues/invertible-matrix.jpg)

> [look] Independent vectors make the Gram matrix invertible
> $$\begin{aligned}&\text{suppose }\qa{Az=0} &&\text{look for a bad }z\\ &z^T\qa{Az}=0 &&\text{multiply by }z^T\\ &\qc{\lVert Xz\rVert^2}=0 &&\text{it is a squared length}\\ &\qb{Xz=0} &&\text{only 0 has length 0}\\ &\qd{z=0} &&\text{independent columns}\end{aligned}$$
> <->
> ![Two arrows that span a large slanted area.](assets/teach-area.jpg)
> <#>
> $x_1=(1,0)^T$ and $x_2=(1,1)^T$ give $A=\begin{bmatrix}1&1\\1&2\end{bmatrix}$. [[a:Az = 0]] means $z_1+z_2=0$ and $z_1+2z_2=0$. Subtract: $z_2=0$, and then $z_1=0$. Only [[d:z = 0]] is left.
>
> Only independence was used. The lengths of the vectors and the angles between them do not matter.

> [check 9]
> Which matrix is invertible?
> (a) $\begin{bmatrix}1&2\\2&4\end{bmatrix}$  (b) $\begin{bmatrix}0&0\\1&5\end{bmatrix}$  (c) $\begin{bmatrix}3&3\\3&3\end{bmatrix}$  (d) $\begin{bmatrix}2&1\\1&2\end{bmatrix}$

> [twin 9]
> Which matrix is invertible?
> (a) $\begin{bmatrix}2&6\\1&3\end{bmatrix}$  (b) $\begin{bmatrix}1&4\\4&1\end{bmatrix}$  (c) $\begin{bmatrix}0&1\\0&2\end{bmatrix}$  (d) $\begin{bmatrix}5&5\\1&1\end{bmatrix}$
> Answer: **(b)** Its columns are independent. In the others one column is a multiple of the other, or 0.

**The determinant says the same.** For $\begin{bmatrix}a&b\\c&d\end{bmatrix}$ the determinant is $ad-bc$. Its size is the area that the two columns span. It is 0 exactly when the columns are dependent, because then there is no area. For a square $X$ the rule $\det(X^TX)=\det(X)\cdot\det(X)$ gives $\det A=(\det X)^2$. So the determinant of a Gram matrix is never negative.

![Two arrows on one straight line: there is no area between them.](assets/teach-flat.jpg)

> [check 10]
> $x_1=(1,0)^T$ and $x_2=(1,2)^T$. What is the determinant of their Gram matrix?
> (a) $4$  (b) $2$  (c) $8$  (d) $0$

> [twin 10]
> $x_1=(3,0)^T$ and $x_2=(1,1)^T$. What is the determinant of their Gram matrix?
> (a) $3$  (b) $6$  (c) $9$  (d) $0$
> Answer: **(c)** $\det X=3\cdot1-1\cdot0=3$, and $3^2=9$.

> [graph] area Turn the second vector: the determinant of the Gram matrix

A **singular value** of $A$ is ==one of the stretch factors of $A$: the square root of an eigenvalue of $A^TA$.== The matrix turns the unit circle into an ellipse, and the singular values are its half-axes. The smallest one is 0 exactly when some direction is flattened to 0, that is, when $A$ is not invertible.

![A circle becomes an ellipse; its long and its short axis are marked.](assets/term-cues/singular-value.jpg)

> [check 11]
> Which matrix has $0$ as a singular value?
> (a) $\begin{bmatrix}2&1\\1&2\end{bmatrix}$  (b) $\begin{bmatrix}1&2\\2&4\end{bmatrix}$  (c) $\begin{bmatrix}1&0\\0&-3\end{bmatrix}$  (d) $\begin{bmatrix}0&1\\1&0\end{bmatrix}$

> [twin 11]
> Which matrix has $0$ as a singular value?
> (a) $\begin{bmatrix}1&1\\0&1\end{bmatrix}$  (b) $\begin{bmatrix}0&2\\2&0\end{bmatrix}$  (c) $\begin{bmatrix}3&1\\1&3\end{bmatrix}$  (d) $\begin{bmatrix}2&4\\1&2\end{bmatrix}$
> Answer: **(d)** Its columns are dependent: $4=2\cdot2$ and $2=2\cdot1$. The other determinants are $1$, $-4$ and $8$.

> [look] Every eigenvalue is a value of zᵀAz for a unit vector
> $$\begin{aligned}&A\qa{v}=\qc{\lambda}\,\qa{v} &&v\text{ is a unit eigenvector}\\ &\qa{v}^TA\qa{v}=\qa{v}^T(\qc{\lambda}\,\qa{v}) &&\text{multiply by }v^T\\ &=\qc{\lambda}\,(\qa{v}^T\qa{v}) &&\lambda\text{ is a number}\\ &=\qc{\lambda} &&v^Tv=1\end{aligned}$$
> <->
> ![A circle of unit vectors for the matrix with the rows 2, 1 and 1, 2: along (1,1) the value is 3, along (1,−1) it is 1.](assets/setup-eigen.png)
> <#>
> $A=\begin{bmatrix}2&1\\1&2\end{bmatrix}$ and [[a:v = (1, 1)ᵀ/√2]]. Then $Av=\tfrac{1}{\sqrt2}(3,3)^T=$ [[c:3]] $v$, so $v^TAv=$ [[c:3]]. For $(1,-1)^T/\sqrt2$ the value is 1, the other eigenvalue.
>
> For a Gram matrix this value is also $\lVert Xv\rVert^2$, a squared length. So its eigenvalues are never negative, and with independent vectors they are all positive.

**Positive definite** describes a symmetric matrix $A$ for which ==$z^TAz>0$ for every $z\ne0$; this is the same as: all eigenvalues are positive.== The Gram matrix of independent vectors is positive definite. For such a matrix the singular values are the eigenvalues themselves, so 0 is not among them.

![A round bowl with a ball at its one lowest point.](assets/term-cues/positive-definite.jpg)

> [check 12 msq]
> $A$ is the Gram matrix of $n$ linearly independent vectors in $\mathbb{R}^n$. Which statements are always true?
> (a) $A^T=A$  (b) $z^TAz>0$ for every $z\ne0$  (c) $\det A=1$  (d) the rank of $A$ is less than $n$

> [twin 12]
> $A$ is the Gram matrix of three linearly dependent vectors in $\mathbb{R}^3$. Which statements are always true?
> (a) $\det A=0$  (b) $A$ has an inverse  (c) the rank of $A$ is 3  (d) $z^TAz=0$ for some $z\ne0$
> Answer: **(a), (d)** Some $z\ne0$ gives $Xz=0$. For this $z$ also $Az=X^T(Xz)=0$ and $z^TAz=0$. So $A$ has no inverse, its determinant is 0, and its rank is less than 3.

> [check 13]
> The eigenvalues of four symmetric matrices are listed. Which matrix is positive definite?
> (a) $0,\ 2,\ 5$  (b) $-1,\ 3,\ 4$  (c) $1,\ 2,\ 6$  (d) $-2,\ -3,\ -4$

> [twin 13]
> The eigenvalues of four symmetric matrices are listed. Which matrix is positive definite?
> (a) $1,\ 4,\ 9$  (b) $0,\ 1,\ 3$  (c) $-1,\ 2,\ 5$  (d) $0,\ 0,\ 7$
> Answer: **(a)** All three are greater than 0.

**When the number of vectors is not the number of entries.** The proof needs only independent columns. So for any $X$ with independent columns $X^TX$ is invertible, also when $X$ is a tall rectangle. If there are more vectors than entries, they are dependent, and $X^TX$ is not invertible.

> [check 14]
> $x_1,x_2,x_3$ are three vectors in $\mathbb{R}^2$. What is the determinant of their $3\times3$ Gram matrix?
> (a) $9$  (b) $3$  (c) it depends on the vectors  (d) $0$

> [twin 14]
> $x_1,x_2,x_3,x_4$ are four vectors in $\mathbb{R}^3$. What is the determinant of their $4\times4$ Gram matrix?
> (a) $1$  (b) $0$  (c) $4$  (d) it depends on the vectors
> Answer: **(b)** Four vectors with three entries are always dependent.

```python
# Gram matrix and its determinant for two vectors: change them and run it again
x1 = (1, 2)
x2 = (3, 1)

def dot(p, q):
    return sum(a * b for a, b in zip(p, q))

A = [[dot(x1, x1), dot(x1, x2)],
     [dot(x2, x1), dot(x2, x2)]]
det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
print("A =", A, " det =", det)
print("invertible" if det != 0 else "not invertible: the vectors are dependent")
```

#### Check answers · The table of all dot products

5. **(d)** $1\cdot3+2\cdot0=3$.
6. **(a)** $x_1^Tx_1=1$, $x_1^Tx_2=1$, $x_2^Tx_2=2$.
7. **(b)** $Xz=3x_1+x_2=(3,2)^T$, and $9+4=13$.

## Practice

1. [NAT] Let $x_1=(1,0,1)^T$ and $x_2=(0,1,1)^T$, and let $A$ be the $2\times2$ matrix with $A_{ij}=x_i^Tx_j$. The determinant of $A$ is ______ .
   Answer: 3
   Solution: **Dot products.** $x_1^Tx_1=2$, $x_1^Tx_2=1$, $x_2^Tx_2=2$. **Gram matrix.** $A=\begin{bmatrix}2&1\\1&2\end{bmatrix}$. **Determinant.** $2\cdot2-1\cdot1=\mathbf{3}$. $X$ is $3\times2$ here, so $\det X$ does not exist, but the Gram matrix is still square.
1b. [NAT] Let $x_1=(1,1,1)^T$ and $x_2=(1,0,2)^T$, and let $A$ be the $2\times2$ matrix with $A_{ij}=x_i^Tx_j$. The determinant of $A$ is ______ .
   Answer: 6
   Solution: **Dot products.** $x_1^Tx_1=3$, $x_1^Tx_2=3$, $x_2^Tx_2=5$. **Determinant.** $3\cdot5-3\cdot3=\mathbf{6}$.
2. [NAT] Let $x_1=(1,0,1)^T$, $x_2=(0,1,1)^T$, $x_3=(1,1,a)^T$, and let $A$ be the $3\times3$ matrix with $A_{ij}=x_i^Tx_j$. $A$ is **not** invertible for $a=$ ______ .
   Answer: 2
   Solution: **Translate.** $A=X^TX$ is not invertible exactly when the vectors are dependent. **Find the combination.** $x_1$ and $x_2$ are independent, so $x_3=z_1x_1+z_2x_2$. The first entry gives $z_1=1$, the second gives $z_2=1$. **Third entry.** $a=1+1=\mathbf{2}$.
2b. [NAT] Let $x_1=(1,1,0)^T$, $x_2=(1,0,1)^T$, $x_3=(3,2,a)^T$, and let $A$ be the $3\times3$ matrix with $A_{ij}=x_i^Tx_j$. $A$ is **not** invertible for $a=$ ______ .
   Answer: 1
   Solution: **Translate.** The vectors must be dependent: $x_3=z_1x_1+z_2x_2$. **Second entry.** $z_1=2$. **First entry.** $z_1+z_2=3$ gives $z_2=1$. **Third entry.** $a=z_2=\mathbf{1}$.
3. [MSQ] Let $x_1,\dots,x_n\in\mathbb{R}^n$ with $n\ge2$ be **non-zero** vectors that are linearly **dependent**, and let $A_{ij}=x_i^Tx_j$. Which of the following statements is/are always correct?
   (A) $0$ is an eigenvalue of $A$
   (B) The determinant of $A$ is $0$
   (C) $z^TAz<0$ for some $z\in\mathbb{R}^n$
   (D) Every diagonal entry of $A$ is positive
   Answer: A, B, D
   Solution: **A bad $z$ exists.** Dependent means $Xz=0$ for some $z\ne0$. Then $Az=X^TXz=0=0\cdot z$, so 0 is an eigenvalue: (A) is true, and with it $\det A=0$: (B) is true. **Sign.** $z^TAz=\lVert Xz\rVert^2\ge0$ for every $z$: (C) is false. **Diagonal.** $A_{ii}=\lVert x_i\rVert^2>0$, because $x_i\ne0$: (D) is true. Answer **(A), (B), (D)**.
3b. [MSQ] Let $x_1,\dots,x_n\in\mathbb{R}^n$ with $n\ge2$ be linearly **independent** vectors, and let $A_{ij}=x_i^Tx_j$. Which of the following statements is/are always correct?
   (A) Every diagonal entry of $A$ is $1$
   (B) The smallest singular value of $A$ is positive
   (C) $A$ is a diagonal matrix
   (D) $Az=0$ only for $z=0$
   Answer: B, D
   Solution: **Independent.** $Az=0$ gives $\lVert Xz\rVert^2=0$, so $Xz=0$ and $z=0$: (D) is true, and $A$ is invertible. **Singular values.** An invertible matrix has no singular value 0: (B) is true. **Entries.** $A_{ii}$ is the squared length, which is 1 only for unit vectors: (A) is false. $A_{ij}=0$ holds only for perpendicular vectors: (C) is false. Answer **(B), (D)**.
4. [MCQ] Let $X$ be a $5\times3$ real matrix of rank 3. Which one of the following statements is correct?
   (A) $XX^T$ is invertible
   (B) $X^TX$ is invertible
   (C) $X^TX$ is a $5\times5$ matrix
   (D) The determinant of $X^TX$ is $0$
   Answer: B
   Solution: **Columns.** Rank 3 with 3 columns means that the columns are independent. **$X^TX$.** It is $3\times3$, the Gram matrix of the columns, so it is invertible: (B) is true, (C) and (D) are false. **$XX^T$.** It is $5\times5$, the Gram matrix of the 5 rows. Five vectors in $\mathbb{R}^3$ are dependent, so it is not invertible: (A) is false. Answer **(B)**.
4b. [MCQ] Let $X$ be a $4\times6$ real matrix of rank 4. Which one of the following statements is correct?
   (A) $X^TX$ is invertible
   (B) $X^TX$ is a $4\times4$ matrix
   (C) $XX^T$ is invertible
   (D) The rank of $XX^T$ is $6$
   Answer: C
   Solution: **Rows.** Rank 4 with 4 rows means that the rows are independent. **$XX^T$.** It is $4\times4$, the Gram matrix of the rows, so it is invertible with rank 4: (C) is true, (D) is false. **$X^TX$.** It is $6\times6$, the Gram matrix of 6 columns in $\mathbb{R}^4$. They are dependent: (A) and (B) are false. Answer **(C)**.

#### Check answers · Every way to say "invertible"

8. **(c)** $1\cdot2+2\cdot(-1)=0$ and $2\cdot2+4\cdot(-1)=0$.
9. **(d)** Its columns are independent. In the others one column is a multiple of the other.
10. **(a)** $\det X=1\cdot2-1\cdot0=2$, and $2^2=4$. Check: $A=\begin{bmatrix}1&1\\1&5\end{bmatrix}$ has $5-1=4$.
11. **(b)** Its columns are dependent. The other determinants are $3$, $-3$ and $-1$.
12. **(a), (b)** $z^TAz=\lVert Xz\rVert^2>0$ for $z\ne0$. The determinant is $(\det X)^2$, positive but not always 1, and the rank is $n$.
13. **(c)** All three are greater than 0.
14. **(d)** Three vectors with two entries are always dependent.
