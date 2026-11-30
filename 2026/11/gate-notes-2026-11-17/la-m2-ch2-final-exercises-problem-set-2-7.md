# 2.7 Transposes and Permutations

## Basic Definitions and Transpose Rules

A **matrix** is a rectangular array of numbers. The **transpose** $A^T$ puts the rows of $A$ into the columns of $A^T$. Thus, entry $(i, j)$ of $A^T$ equals entry $(j, i)$ of $A$, written $(A^T)_{ij} = A_{ji}$.

The **reverse order rule** gives the transpose of a product: $(AB)^T = B^T A^T$. The product $B^T A^T$ forms one row at a time. Here is a numerical example:

$$AB = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} 5 & 0 \\ 4 & 1 \end{bmatrix} = \begin{bmatrix} 5 & 0 \\ 9 & 1 \end{bmatrix} \quad \text{and} \quad B^T A^T = \begin{bmatrix} 5 & 4 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 5 & 9 \\ 0 & 1 \end{bmatrix}.$$

The reverse order rule extends to three or more factors:

$$(ABC)^T = C^T B^T A^T.$$

A **main diagonal** contains the entries from the top left to the bottom right of a square matrix. A **lower triangular matrix** $L$ has only zeros above the main diagonal. An **upper triangular matrix** $U$ has only zeros below the main diagonal. A **diagonal matrix** $D$ has only zeros outside the main diagonal. A **pivot** is the first nonzero entry in a row during elimination. A **factorization** writes a matrix as a product of matrices.

If $A = LDU$, then $A^T = U^T D^T L^T$. The diagonal pivot matrix $D$ satisfies $D = D^T$.

The **identity matrix** $I$ is a square matrix with $1$s on the main diagonal and $0$s elsewhere. An **invertible matrix** $A$ is a square matrix that has an **inverse** $A^{-1}$ with $A^{-1} A = I$ and $A A^{-1} = I$.

Apply the product rule to both sides of $A^{-1} A = I$. On the right side, $I^T$ equals $I$. This shows that $(A^{-1})^T$ is the inverse of $A^T$:

$$\text{Transpose of inverse:} \quad A^{-1} A = I \quad \text{transposes to} \quad A^T (A^{-1})^T = I. \tag{5}$$

Similarly, $A A^{-1} = I$ gives $(A^{-1})^T A^T = I$. You can invert the transpose, or you can transpose the inverse. Note that $A^T$ is invertible if and only if $A$ is invertible.

**Example 1.** The inverse of $A = \begin{bmatrix} 1 & 0 \\ 6 & 1 \end{bmatrix}$ is $A^{-1} = \begin{bmatrix} 1 & 0 \\ -6 & 1 \end{bmatrix}$. The transpose is $A^T = \begin{bmatrix} 1 & 6 \\ 0 & 1 \end{bmatrix}$. Both $(A^{-1})^T$ and $(A^T)^{-1}$ equal $\begin{bmatrix} 1 & -6 \\ 0 & 1 \end{bmatrix}$.

## The Meaning of Inner Products

The **inner product** (or **dot product**) of two vectors $x$ and $y$ is the sum $\sum x_i y_i$. Write $x^T y$ instead of $x \cdot y$.

* **$T$ is inside:** The **dot product** or **inner product** is $x^T y$, with sizes $(1 \times n)(n \times 1)$.
* **$T$ is outside:** The **rank one product** or **outer product** is $x y^T$, with sizes $(n \times 1)(1 \times n)$.

The inner product $x^T y$ is a number. The outer product $x y^T$ is a matrix. Quantum mechanics writes $\langle x \mid y \rangle$ for the inner product and $\lvert x \rangle \langle y \rvert$ for the outer product.

Here are three examples where the inner product has physical or economic meaning:

* **From mechanics:** $\text{Work} = (\text{Movements})(\text{Forces}) = x^T f$.
* **From circuits:** $\text{Heat loss} = (\text{Voltage drops})(\text{Currents}) = e^T y$.
* **From economics:** $\text{Income} = (\text{Quantities})(\text{Prices}) = q^T p$.

There is a deeper mathematical definition of the transpose $A^T$. Instead of reflecting entries across the main diagonal, define $A^T$ using inner products. For every vector $x$ and every vector $y$, $A^T$ makes these two inner products equal:

$$(Ax)^T y = x^T (A^T y) \quad (\text{Inner product of } Ax \text{ with } y = \text{Inner product of } x \text{ with } A^T y).$$

**Example 2.** Start with $A = \begin{bmatrix} -1 & 1 & 0 \\ 0 & -1 & 1 \end{bmatrix}$, $x = \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}$, and $y = \begin{bmatrix} y_1 \\ y_2 \end{bmatrix}$.

On the left side, $Ax$ multiplies $y$ to give $(x_2 - x_1)y_1 + (x_3 - x_2)y_2$. Rearrange the terms to get $x_1(-y_1) + x_2(y_1 - y_2) + x_3(y_2)$. Now $x$ multiplies $A^T y$:

$$A^T y = \begin{bmatrix} -y_1 \\ y_1 - y_2 \\ y_2 \end{bmatrix} \quad \text{which gives} \quad A^T = \begin{bmatrix} -1 & 0 \\ 1 & -1 \\ 0 & 1 \end{bmatrix}.$$

**Example 3.** You can apply linear algebra to functions $x(t)$. The difference matrix changes to a derivative operator $A = d/dt$. Its transpose comes from $(dx/dt, y) = (x, -dy/dt)$. The inner product changes from a finite sum of $x_k y_k$ to an integral of $x(t) y(t)$:

$$\text{Inner product of functions:} \quad x^T y = (x, y) = \int_{-\infty}^{\infty} x(t) y(t) \, dt \quad \text{by definition.}$$

$$\text{Transpose rule } (Ax)^T y = x^T (A^T y): \quad \int_{-\infty}^{\infty} \frac{dx}{dt} y(t) \, dt = \int_{-\infty}^{\infty} x(t) \left( -\frac{dy}{dt} \right) dt \quad \text{shows } A^T. \tag{6}$$

This uses integration by parts. The derivative moves from $x(t)$ to $y(t)$, and a minus sign appears. Therefore, the transpose of the derivative is minus the derivative.

An **anti-symmetric matrix** satisfies $A^T = -A$. A **symmetric matrix** satisfies $A^T = A$. The derivative operator is anti-symmetric because $A = d/dt$ and $A^T = -d/dt$. The $2 \times 3$ difference matrix in Example 2 follows a similar pattern. The $3 \times 2$ matrix $A^T$ is minus a difference matrix. It gives $y_1 - y_2$ in the middle component of $A^T y$ instead of $y_2 - y_1$.

## Symmetric Matrices

A **symmetric matrix** does not change when you transpose it.

> **Definition:** A **symmetric matrix** has $A^T = A$. This means that $a_{ji} = a_{ij}$.

Here are examples of symmetric matrices:

$$A = \begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix} = A^T \quad \text{and} \quad D = \begin{bmatrix} 1 & 0 \\ 0 & 10 \end{bmatrix} = D^T.$$

The inverse of an invertible symmetric matrix is also symmetric. Check the transpose of $A^{-1}$:

$$(A^{-1})^T = (A^T)^{-1} = A^{-1}.$$

Thus, $A^{-1}$ is symmetric when $A$ is symmetric and invertible:

$$A^{-1} = \begin{bmatrix} 5 & -2 \\ -2 & 1 \end{bmatrix} \quad \text{and} \quad D^{-1} = \begin{bmatrix} 1 & 0 \\ 0 & 0.1 \end{bmatrix}.$$

## Symmetric Products $R^T R$ and $R R^T$ and $L D L^T$

Choose any matrix $R$ of size $m \times n$. Multiply $R^T$ times $R$. The product $R^T R$ is always a square symmetric matrix:

$$\text{The transpose of } R^T R \text{ is } R^T (R^T)^T = R^T R. \tag{7}$$

You can also inspect entry $(i, j)$ of $R^T R$. It is the dot product of row $i$ of $R^T$ (column $i$ of $R$) with column $j$ of $R$. Entry $(j, i)$ is the same dot product of column $j$ with column $i$. Thus, $R^T R$ is symmetric.

The matrix $R R^T$ is also symmetric, because the shapes of $R$ and $R^T$ allow multiplication. However, $R R^T$ differs from $R^T R$. Scientific problems that start with a rectangular matrix $R$, such as least squares, often use $R^T R$ or $R R^T$.

**Example 4.** Multiply $R = \begin{bmatrix} -1 & 1 & 0 \\ 0 & -1 & 1 \end{bmatrix}$ and $R^T = \begin{bmatrix} -1 & 0 \\ 1 & -1 \\ 0 & 1 \end{bmatrix}$ in both orders:

$$R R^T = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix} \quad \text{and} \quad R^T R = \begin{bmatrix} 1 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{bmatrix}.$$

Both products are symmetric matrices. The product $R^T R$ has size $n \times n$, and $R R^T$ has size $m \times m$. Both have positive entries on the main diagonal (why?). Even when $m = n$, $R^T R = R R^T$ rarely occurs.

### Symmetric Matrices in Elimination

**Elimination** subtracts multiples of rows from lower rows to put zeros below pivots. Symmetry ($A^T = A$) makes elimination faster because you work with only half the matrix plus the main diagonal. The upper triangular matrix $U$ is usually not symmetric. Symmetry appears in the triple product $A = LDU$, where you divide out the diagonal pivot matrix $D$ to leave $1$s on the main diagonal of $L$ and $U$:

$$\begin{bmatrix} 1 & 2 \\ 2 & 7 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix} \begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix} \quad (LU \text{ misses the symmetry of } A)$$

$$\begin{bmatrix} 1 & 2 \\ 2 & 7 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 0 & 3 \end{bmatrix} \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix} \quad (LDU \text{ captures symmetry; } U = L^T).$$

When $A$ is symmetric and elimination uses no row exchanges, $U$ equals $L^T$. Both $L$ and $L^T$ have $1$s on the main diagonal. The diagonal matrix $D$ contains the pivots and is symmetric.

> If $A = A^T$ factors into $LDU$ with no row exchanges, then $U$ equals $L^T$.
> The symmetric factorization of a symmetric matrix is $A = L D L^T$.

Check the transpose of $L D L^T$: $(L D L^T)^T = (L^T)^T D^T L^T = L D L^T$.

Symmetry reduces elimination work by half, from $n^3 / 3$ multiplications to $n^3 / 6$ multiplications. It also reduces storage by half because you store only $L$ and $D$, not $U$.

## Permutation Matrices

A **permutation matrix** $P$ has a single $1$ in every row and every column, and $0$s elsewhere. Its transpose $P^T$ is also a permutation matrix. Any product $P_1 P_2$ of permutation matrices is a permutation matrix.

The simplest permutation matrix is $P = I$ (no row exchanges). A **row exchange matrix** $P_{ij}$ exchanges rows $i$ and $j$ of $I$. All possible row exchanges on $I$ create all possible permutation matrices.

> **Definition:** A **permutation matrix** $P$ has the rows of the identity $I$ in any order.

**Example 5.** There are six $3 \times 3$ permutation matrices (the textbook display omits the zeros):

$$I = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad P_{21} = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad P_{32} P_{21} = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{bmatrix},$$

$$P_{31} = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{bmatrix}, \quad P_{32} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}, \quad P_{21} P_{32} = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}.$$

The **factorial** $n!$ is the product $(1)(2)\cdots(n)$. There are $n!$ permutation matrices of order $n$. For $n = 3$, there are $3! = (1)(2)(3) = 6$ matrices. For $n = 4$, there are $4! = 24$ matrices. For $n = 5$, there are $5! = 120$ matrices.

There are two permutation matrices of order $2$: $\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$ and $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$.

The inverse $P^{-1}$ is also a permutation matrix. In Example 5, the four matrices on the left equal their own inverses. Each single row exchange equals its own inverse, because repeating the exchange returns $I$. The two matrices on the right are inverses of each other. For $P_{32} P_{21}$, the inverse reverses the order to give $P_{21} P_{32}$.

More importantly, $P^{-1}$ always equals $P^T$:

1. In $P P^T$, the $1$ in row $1$ of $P$ multiplies the $1$ in column $1$ of $P^T$ (the first row of $P$). It multiplies $0$s in all other columns. Therefore, $P P^T = I$.
2. Write $P$ as a product of row exchanges. Every row exchange equals its own transpose and its own inverse. Both $P^T$ and $P^{-1}$ equal the product of those row exchanges in reverse order. Thus, $P^T = P^{-1}$.

## The $PA = LU$ Factorization with Row Exchanges

Without row exchanges, elimination gives $A = (E_{21}^{-1} \cdots E_{ij}^{-1} \cdots) U = LU$. Here, $E_{ij}$ performs an elimination step, and $E_{ij}^{-1}$ inverts it. Sometimes you need row exchanges $P_{ij}$ to produce nonzero pivots:

$$A = (E^{-1} \cdots P^{-1} \cdots E^{-1} \cdots P^{-1} \cdots) U.$$

You can collect the row exchanges in two ways:

1. **Before elimination ($PA = LU$):** Do all row exchanges in advance. Their product $P$ puts the rows of $A$ in order so that $PA$ needs no row exchanges. Then $PA = LU$.
2. **After elimination ($A = L_1 P_1 U_1$):** Hold row exchanges until after elimination. Then $P_1$ puts the pivot rows into upper triangular order in $U_1$, giving $A = L_1 P_1 U_1$.

Computer software, including MATLAB, uses $PA = LU$. The most important case has $P = I$, where $A = LU$ with no row exchanges.

**Example.** For this matrix $A$, exchange rows $1$ and $2$ to place the first pivot, then eliminate on $PA$:

$$A = \begin{bmatrix} 0 & 1 & 1 \\ 1 & 2 & 1 \\ 2 & 7 & 9 \end{bmatrix} \to PA = \begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 1 \\ 2 & 7 & 9 \end{bmatrix} \to \begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 1 \\ 0 & 3 & 7 \end{bmatrix} \; (\ell_{31}=2) \to \begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 4 \end{bmatrix} \; (\ell_{32}=3).$$

Now $PA$ factors into $LU$:

$$P = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad PA = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 2 & 3 & 1 \end{bmatrix} \begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 4 \end{bmatrix} = LU. \tag{8}$$

> If $A$ is invertible, a permutation $P$ reorders its rows to factor $PA = LU$.
> An invertible matrix $A$ must have a full set of pivots after row exchanges.

### MATLAB Implementation and Sign of $P$

In MATLAB, `A([r k], :) = A([k r], :)` exchanges row $k$ with row $r$ below it, where the $k$th pivot sits. The `lu` command updates $L$, $P$, and the sign of $P$:

```matlab
% Part of [L, U, P] = lu(A)
A([r k], :) = A([k r], :);
L([r k], 1 : k - 1) = L([k r], 1 : k - 1);
P([r k], :) = P([k r], :);
sign = -sign
```

The **sign** of $P$ tells if the number of row exchanges is even ($\text{sign} = +1$) or odd ($\text{sign} = -1$). At the start, $P = I$ and $\text{sign} = +1$. Each row exchange reverses the sign. The **determinant** is a single number computed from a square matrix. The final value of $\text{sign}$ is the determinant of $P$, and it does not depend on the order of row exchanges.

**Partial pivoting** searches down a column for the largest pivot instead of taking the first nonzero pivot. Computers use partial pivoting to reduce rounding error (Section 9.1). Then $P$ may include exchanges that are not strictly required by algebra, but $PA = LU$ still holds.

The Teaching Code `splu(A)` factors $PA = LU$ and stops if column $k$ has no pivot (meaning $A$ is not invertible). The code `splv(A, b)` solves $Ax = b$ for any invertible matrix $A$.

## Review of the Key Ideas

1. The transpose puts the rows of $A$ into the columns of $A^T$. Thus, $(A^T)_{ij} = A_{ji}$.
2. The transpose of $AB$ is $B^T A^T$. The transpose of $A^{-1}$ is $(A^T)^{-1}$.
3. The dot product is $x \cdot y = x^T y$. Then $(Ax)^T y$ equals $x^T (A^T y)$.
4. When $A$ is symmetric ($A^T = A$), its $LDU$ factorization is symmetric: $A = L D L^T$.
5. A permutation matrix $P$ has a single $1$ in each row and column, and $P^T = P^{-1}$.
6. There are $n!$ permutation matrices of size $n$. Half are even and half are odd.
7. If $A$ is invertible, a permutation matrix $P$ reorders its rows to give $PA = LU$.

## Worked Examples

### Example 2.7 A

**Problem:** Applying the permutation $P$ to the rows of $A$ destroys the symmetry of $A$:

$$P = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{bmatrix}, \quad A = \begin{bmatrix} 1 & 4 & 5 \\ 4 & 2 & 6 \\ 5 & 6 & 3 \end{bmatrix}, \quad PA = \begin{bmatrix} 4 & 2 & 6 \\ 5 & 6 & 3 \\ 1 & 4 & 5 \end{bmatrix}.$$

Find a permutation $Q$ applied to the columns of $PA$ that restores symmetry in $PAQ$. The numbers $1, 2, 3$ must return to the main diagonal (not necessarily in order). Show that $Q = P^T$, so $PAQ = P A P^T$.

**Solution:** To move $2$ back to the $(1, 1)$ position, move column $2$ of $PA$ to column $1$. Move column $3$ of $PA$ (containing $3$) to column $2$. Then $1$ moves to position $(3, 3)$. The column permutation matrix is $Q$:

$$PA = \begin{bmatrix} 4 & 2 & 6 \\ 5 & 6 & 3 \\ 1 & 4 & 5 \end{bmatrix}, \quad Q = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}, \quad PAQ = \begin{bmatrix} 2 & 6 & 4 \\ 6 & 3 & 5 \\ 4 & 5 & 1 \end{bmatrix} \text{ is symmetric.}$$

Here $Q$ equals $P^T$. The matrix $P A P^T$ is always symmetric because $(P A P^T)^T = (P^T)^T A^T P^T = P A P^T$. Also $Q$ equals $P^{-1}$.

If $D$ is diagonal, $P D P^T$ is also diagonal. When $P$ moves row $1$ to row $3$, $P^T$ on the right moves column $1$ to column $3$. Thus, entry $(1, 1)$ moves to $(3, 1)$ and then to $(3, 3)$.

### Example 2.7 B

**Problem:** Find the symmetric factorization $A = L D L^T$ for $A$ in Example 2.7 A. Is $A$ invertible? Also find the $PQ = LU$ factorization for $Q$, which requires row exchanges.

**Solution:** Eliminate below the pivots of $A$:

$$A = \begin{bmatrix} 1 & 4 & 5 \\ 4 & 2 & 6 \\ 5 & 6 & 3 \end{bmatrix} \to \begin{bmatrix} 1 & 4 & 5 \\ 0 & -14 & -14 \\ 0 & -14 & -22 \end{bmatrix} \to \begin{bmatrix} 1 & 4 & 5 \\ 0 & -14 & -14 \\ 0 & 0 & -8 \end{bmatrix} = U.$$

The multipliers are $\ell_{21} = 4$, $\ell_{31} = 5$, and $\ell_{32} = 1$. The pivots $1, -14, -8$ form $D$. Dividing the rows of $U$ by those pivots gives $L^T$:

$$A = L D L^T = \begin{bmatrix} 1 & 0 & 0 \\ 4 & 1 & 0 \\ 5 & 1 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 & 0 \\ 0 & -14 & 0 \\ 0 & 0 & -8 \end{bmatrix} \begin{bmatrix} 1 & 4 & 5 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}.$$

The matrix $A$ is invertible because it has three pivots. Its inverse is $(L^T)^{-1} D^{-1} L^{-1}$, which is symmetric. The numbers $14$ and $8$ appear in the denominators of $A^{-1}$. The determinant of $A$ is the product of the pivots: $(1)(-14)(-8) = 112$.

Any permutation matrix $Q$ is invertible. Elimination on $Q$ requires two row exchanges:

$$Q = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix} \xrightarrow{\text{rows } 1 \leftrightarrow 2} \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix} \xrightarrow{\text{rows } 2 \leftrightarrow 3} \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} = I.$$

For $A = Q$, the $PQ = LU$ factorization is $Q^{-1} Q = (I)(I)$.

### Example 2.7 C

**Problem:** A **saddle-point matrix** is a symmetric block matrix of size $m + n$:

$$S = \begin{bmatrix} I & A \\ A^T & 0 \end{bmatrix} = S^T.$$

Use block elimination to find a block factorization $S = L D L^T$. Then show:

$$S \text{ is invertible} \iff A^T A \text{ is invertible} \iff Ax \neq 0 \text{ whenever } x \neq 0.$$

**Solution:** The first block pivot is $I$. Multiply block row $1$ by $A^T$ and subtract from block row $2$:

$$S = \begin{bmatrix} I & A \\ A^T & 0 \end{bmatrix} \to \begin{bmatrix} I & A \\ 0 & -A^T A \end{bmatrix} = U.$$

The block pivot matrix $D$ contains $I$ and $-A^T A$. The matrices $L$ and $L^T$ contain $A^T$ and $A$:

$$S = L D L^T = \begin{bmatrix} I & 0 \\ A^T & I \end{bmatrix} \begin{bmatrix} I & 0 \\ 0 & -A^T A \end{bmatrix} \begin{bmatrix} I & A \\ 0 & I \end{bmatrix}.$$

The matrix $L$ is always invertible because its diagonal entries are $1$s. The inverse of $D$ requires $(A^T A)^{-1}$. A matrix $A$ has **independent columns** when $Ax = 0$ holds only for $x = 0$. In Section 4.2, $A^T A$ is invertible if and only if $A$ has independent columns. If $Ax = 0$ for some $x \neq 0$, then $A^T A x = 0$, so $A^T A$ is not invertible.

---

## Problem Set 2.7

### Questions 1–7: Rules for Transpose Matrices

**1.** Find $A^T$, $A^{-1}$, $(A^{-1})^T$, and $(A^T)^{-1}$ for:

$$A = \begin{bmatrix} 1 & 0 \\ 9 & 3 \end{bmatrix} \quad \text{and} \quad A = \begin{bmatrix} 1 & c \\ c & 0 \end{bmatrix}.$$

**2.** Verify that $(AB)^T$ equals $B^T A^T$, and show that both differ from $A^T B^T$:

$$A = \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix}, \quad B = \begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix}, \quad AB = \begin{bmatrix} 1 & 3 \\ 2 & 7 \end{bmatrix}.$$

When $AB = BA$ (which is usually false), how do you prove that $B^T A^T = A^T B^T$?

**3.**
(a) The matrix $((AB)^{-1})^T$ comes from $(A^{-1})^T$ and $(B^{-1})^T$. In what order do you multiply them?
(b) If $U$ is upper triangular, what kind of triangular matrix is $(U^{-1})^T$?

**4.** Show that $A^2 = 0$ is possible for a nonzero matrix $A$, but $A^T A = 0$ is impossible unless $A$ is the zero matrix.

**5.**
(a) The row vector $x^T$ times $A$ times the column vector $y$ gives what number?

$$x^T A y = \begin{bmatrix} 0 & 1 \end{bmatrix} \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix} \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix} = \_\_\_\_.$$

(b) Compute the row $x^T A = \_\_\_\_$ and multiply it by the column $y = (0, 1, 0)$.
(c) Compute the column $Ay = \_\_\_\_$ and multiply the row $x^T = \begin{bmatrix} 0 & 1 \end{bmatrix}$ by it.

**6.** Find the transpose $M^T = \_\_\_\_$ of the block matrix $M = \begin{bmatrix} A & B \\ C & D \end{bmatrix}$. Test your formula on an example. Under what conditions on $A, B, C, D$ is $M$ symmetric?

**7.** State if each statement is true or false:
(a) The block matrix $\begin{bmatrix} 0 & A \\ A & 0 \end{bmatrix}$ is always symmetric.
(b) If $A$ and $B$ are symmetric, then $AB$ is symmetric.
(c) If $A$ is not symmetric, then $A^{-1}$ is not symmetric.
(d) When $A, B, C$ are symmetric, the transpose of $ABC$ is $CBA$.

### Questions 8–15: Permutation Matrices

**8.** Why are there $n!$ permutation matrices of order $n$?

**9.** If $P_1$ and $P_2$ are permutation matrices, then $P_1 P_2$ is also a permutation matrix. Give examples with $P_1 P_2 \neq P_2 P_1$ and examples with $P_3 P_4 = P_4 P_3$.

**10.** There are $12$ even permutations of $(1, 2, 3, 4)$ that use an even number of exchanges. Two of them are $(1, 2, 3, 4)$ with zero exchanges and $(4, 3, 2, 1)$ with two exchanges. List the other ten by ordering the numbers.

**11.** Which permutation $P$ makes $PA$ upper triangular? Which permutations $P_1$ and $P_2$ make $P_1 A P_2$ lower triangular? Multiplying $A$ on the right by $P_2$ exchanges the \_\_\_\_ of $A$.

$$A = \begin{bmatrix} 0 & 0 & 6 \\ 1 & 2 & 3 \\ 0 & 4 & 5 \end{bmatrix}.$$

**12.** Explain why the dot product of $x$ and $y$ equals the dot product of $Px$ and $Py$. From $(Px)^T (Py) = x^T y$, prove that $P^T P = I$ for every permutation matrix $P$. For $x = (1, 2, 3)$ and $y = (1, 4, 2)$, choose $P$ to show that $Px \cdot y$ does not always equal $x \cdot Py$.

**13.**
(a) Find a $3 \times 3$ permutation matrix $P \neq I$ with $P^3 = I$.
(b) Find a $4 \times 4$ permutation matrix $\widehat{P}$ with $\widehat{P}^4 \neq I$.

**14.** The **antidiagonal** runs from position $(1, n)$ to position $(n, 1)$. If $P$ has $1$s on the antidiagonal and $0$s elsewhere, describe $PAP$. Note that $P = P^T$.

**15.** Every row exchange matrix is symmetric ($P^T = P$), so $P^T P = I$ becomes $P^2 = I$. Other permutation matrices may not be symmetric.
(a) If $P$ moves row $1$ to row $4$, then $P^T$ moves row \_\_\_\_ to row \_\_\_\_. When $P^T = P$, the row exchanges occur in non-overlapping pairs.
(b) Find a $4 \times 4$ permutation matrix with $P^T = P$ that moves all four rows.

### Questions 16–21: Symmetric Matrices and Their Factorizations

**16.** If $A = A^T$ and $B = B^T$, which of these matrices are always symmetric?
(a) $A^2 - B^2$
(b) $(A + B)(A - B)$
(c) $ABA$
(d) $ABAB$

**17.** Find $2 \times 2$ symmetric matrices $A = A^T$ with these properties:
(a) $A$ is not invertible.
(b) $A$ is invertible, but cannot factor into $LU$ (row exchanges are needed).
(c) $A$ factors into $L D L^T$, but not into $L L^T$ (because $D$ has a negative entry).

**18.**
(a) How many entries of a $5 \times 5$ symmetric matrix $A = A^T$ can you choose independently?
(b) How do $L$ and $D$ (both $5 \times 5$) give the same number of independent choices in $L D L^T$?
(c) How many entries can you choose independently in a $5 \times 5$ **skew-symmetric matrix** ($A^T = -A$)?

**19.** Let $R$ be an $m \times n$ matrix and $A$ be an $m \times m$ symmetric matrix.
(a) Transpose $R^T A R$ to prove it is symmetric. What is its size?
(b) Show why $R^T R$ has no negative numbers on its main diagonal.

**20.** Factor each symmetric matrix into $A = L D L^T$, where $D$ is diagonal:

$$A = \begin{bmatrix} 1 & 3 \\ 3 & 2 \end{bmatrix}, \quad A = \begin{bmatrix} 1 & b \\ b & c \end{bmatrix}, \quad A = \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix}.$$

**21.** Eliminate column $1$ below the first pivot. Find the symmetric $2 \times 2$ matrix in the lower right corner for:

$$A = \begin{bmatrix} 2 & 4 & 8 \\ 4 & 3 & 9 \\ 8 & 9 & 0 \end{bmatrix} \quad \text{and} \quad A = \begin{bmatrix} 1 & b & c \\ b & d & e \\ c & e & f \end{bmatrix}.$$

### Questions 22–24: $PA = LU$ and $A = L_1 P_1 U_1$

**22.** Find and check the $PA = LU$ factorizations for:

$$A = \begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 2 & 3 & 4 \end{bmatrix} \quad \text{and} \quad A = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 4 & 1 \\ 1 & 1 & 1 \end{bmatrix}.$$

**23.** Find a $4 \times 4$ permutation matrix $A$ that requires $3$ row exchanges during elimination. For this matrix $A$, find $P$, $L$, and $U$.

**24.** Factor this matrix into $PA = LU$. Also factor it into $A = L_1 P_1 U_1$ by holding the exchange of row $3$ until after subtracting $3$ times row $1$ from row $2$:

$$A = \begin{bmatrix} 0 & 1 & 2 \\ 0 & 3 & 8 \\ 2 & 1 & 1 \end{bmatrix}.$$

**25.** Extend the `slu` code in Section 2.6 to a code `splu` that factors $PA$ into $LU$.

**26.** Prove that the identity matrix $I$ cannot equal a product of three (or five) row exchanges. Show it can equal a product of two (or four) row exchanges.

**27.**
(a) Choose $E_{21}$ to remove the $3$ below the first pivot. Then compute $E_{21} A E_{21}^T$ to remove both $3$s:

$$A = \begin{bmatrix} 1 & 3 & 0 \\ 3 & 11 & 4 \\ 0 & 4 & 9 \end{bmatrix} \quad \text{reduces toward} \quad D = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 1 \end{bmatrix}.$$

(b) Choose $E_{32}$ to remove the $4$ below the second pivot. Then $E_{32} E_{21} A E_{21}^T E_{32}^T = D$. Invert the $E$ matrices to find $L$ in $A = L D L^T$.

**28.** Suppose every row of a $4 \times 4$ matrix contains the numbers $0, 1, 2, 3$ in some order. Can the matrix be symmetric?

**29.** Prove that no reordering of rows and columns can transpose a general matrix. (Watch the diagonal entries.)

### Questions 30–32: Applications of $(Ax)^T y = x^T (A^T y)$

**30.** Wires connect Boston, Chicago, and Seattle at voltages $x_B, x_C, x_S$. With unit resistances between cities, the currents between cities are in $y$:

$$y = Ax \quad \text{is} \quad \begin{bmatrix} y_{BC} \\ y_{CS} \\ y_{BS} \end{bmatrix} = \begin{bmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \\ 1 & 0 & -1 \end{bmatrix} \begin{bmatrix} x_B \\ x_C \\ x_S \end{bmatrix}.$$

(a) Find the total currents $A^T y$ leaving the three cities.
(b) Verify that $(Ax)^T y$ equals $x^T (A^T y)$ by comparing all six terms in each expression.

**31.** Producing $x_1$ trucks and $x_2$ planes requires $x_1 + 50 x_2$ tons of steel, $40 x_1 + 1000 x_2$ pounds of rubber, and $2 x_1 + 50 x_2$ months of labor. The unit costs $y_1, y_2, y_3$ are $\$700$ per ton, $\$3$ per pound, and $\$3000$ per month. What are the values of one truck and one plane? Those are the components of $A^T y$.

**32.** In Problem 31, $Ax$ gives the amounts of steel, rubber, and labor to produce $x$. Find $A$. Then $Ax \cdot y$ is the \_\_\_\_ of inputs, while $x \cdot A^T y$ is the value of \_\_\_\_.

### Questions 33–36: Further Properties

**33.** The matrix $P$ that maps $(x, y, z)$ to $(z, x, y)$ is also a rotation matrix. Find $P$ and $P^3$. The rotation axis $a = (1, 1, 1)$ does not move, so $Pa = a$. Find the angle of rotation from $v = (2, 3, -5)$ to $Pv = (-5, 2, 3)$.

**34.** Write $A = \begin{bmatrix} 1 & 2 \\ 4 & 9 \end{bmatrix}$ as $E H$, where $E$ is an elementary row operation matrix and $H$ is a symmetric matrix.

**35.** Start from $A = LDU$ to factor $A$ as a triangular matrix (with $1$s on the diagonal) times a symmetric matrix:

$$A = L(U^T)^{-1} \text{ times } U^T D U.$$

Why is $L(U^T)^{-1}$ triangular with $1$s on the main diagonal? Why is $U^T D U$ symmetric?

**36.** A **group** of matrices includes $AB$ and $A^{-1}$ whenever it includes $A$ and $B$ (products and inverses remain in the group). Which of these sets are groups?
* Lower triangular matrices $L$ with $1$s on the main diagonal
* Symmetric matrices $S$
* Positive matrices $M$
* Diagonal invertible matrices $D$
* Permutation matrices $P$
* Matrices with $Q^T = Q^{-1}$

Invent two more matrix groups.

### Challenge Problems 37–40

**37.** A square **northwest matrix** $B$ has zeros in the southeast corner, below the antidiagonal from $(1, n)$ to $(n, 1)$. Are $B^T$ and $B^2$ northwest matrices? Is $B^{-1}$ northwest or **southeast** (zeros above the antidiagonal)? What is the shape of $BC$ when $B$ is northwest and $C$ is southeast?

**38.** If you take powers of a permutation matrix $P$, why does some power $P^k$ eventually equal $I$? Find a $5 \times 5$ permutation matrix $P$ so that $P^6$ is the smallest positive power equal to $I$.

**39.**
(a) Write any $3 \times 3$ matrix $A$. Split $A$ into $B + C$ where $B = B^T$ is symmetric and $C = -C^T$ is anti-symmetric.
(b) Find formulas for $B$ and $C$ in terms of $A$ and $A^T$ so that $A = B + C$, $B = B^T$, and $C = -C^T$.

**40.** Suppose $Q^T = Q^{-1}$, so $Q^T Q = I$. A **unit vector** $q_i$ has squared length $\|q_i\|^2 = q_i^T q_i = 1$. Two vectors $q_1$ and $q_2$ are **perpendicular** when $q_1^T q_2 = 0$.
(a) Show that the columns $q_1, \ldots, q_n$ of $Q$ are unit vectors: $\|q_i\|^2 = 1$.
(b) Show that any two distinct columns of $Q$ are perpendicular: $q_1^T q_2 = 0$.
(c) Find a $2 \times 2$ example of $Q$ with first entry $q_{11} = \cos \theta$.
