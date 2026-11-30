# 6.5 Positive Definite Matrices

## Core Definitions

* **Transpose**: The **transpose** $A^{\mathrm{T}}$ of a matrix $A$ swaps its rows and columns.
* **Symmetric matrix**: A **symmetric matrix** is a square matrix that equals its transpose ($A = A^{\mathrm{T}}$).
* **Eigenvalue and eigenvector**: For a square matrix $A$, a nonzero vector $x$ is an **eigenvector** and a number $\lambda$ is an **eigenvalue** when $Ax = \lambda x$.
* **Positive definite matrix**: A **positive definite matrix** is a symmetric matrix whose eigenvalues are all positive ($\lambda > 0$).
* **Negative definite matrix**: A **negative definite matrix** is a symmetric matrix whose eigenvalues are all negative ($\lambda < 0$).
* **Indefinite matrix**: An **indefinite matrix** is a symmetric matrix that has both positive and negative eigenvalues.
* **Determinant**: The **determinant** ($\det A$) is a single number computed from a square matrix. For a $2 \times 2$ symmetric matrix $A = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$, $\det A = ac - b^2$.
* **Trace**: The **trace** of a square matrix is the sum of its main diagonal entries.
* **Pivot and multiplier**: During elimination, a **pivot** is the nonzero diagonal entry used to clear entries below it. A **multiplier** is the number that multiplies a pivot row to subtract it from a lower row.
* **Invertible and singular matrices**: An **invertible matrix** has a nonzero determinant and an inverse $A^{-1}$. A **singular matrix** has determinant $0$ and no inverse.

---

## Recognizing Positive Definite Matrices

Symmetric matrices with positive eigenvalues appear in many applications. We want quick tests to identify positive definite matrices without computing their eigenvalues. Computing eigenvalues takes much work.

This section has two goals:
1. Find quick tests on a symmetric matrix that guarantee positive eigenvalues.
2. Explain important applications of positive definiteness.

The eigenvalues $\lambda$ are always real numbers because $A$ is symmetric.

### The 2 by 2 Determinant Test

Start with a $2 \times 2$ symmetric matrix $A = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$. When does $A$ have $\lambda_1 > 0$ and $\lambda_2 > 0$?

> **2 by 2 Determinant Test:** The eigenvalues of $A$ are positive if and only if $a > 0$ and $ac - b^2 > 0$.

**Examples:**
* $A_1 = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ is not positive definite because $ac - b^2 = 1 - 4 < 0$.
* $A_2 = \begin{bmatrix} 1 & -2 \\ -2 & 6 \end{bmatrix}$ is positive definite because $a = 1 > 0$ and $ac - b^2 = 6 - 4 > 0$.
* $A_3 = \begin{bmatrix} -1 & 2 \\ 2 & -6 \end{bmatrix}$ is not positive definite (even though $\det A = +2$) because $a = -1 < 0$.

We did not compute the eigenvalues $3$ and $-1$ of $A_1$. Matrix $A_1$ has a positive trace $3 - 1 = 2$ and a negative determinant $(3)(-1) = -3$. Matrix $A_3 = -A_2$ is negative definite. Matrix $A_2$ has two positive eigenvalues, and $A_3$ has two negative eigenvalues.

**Proof (forward direction):** Suppose $\lambda_1 > 0$ and $\lambda_2 > 0$. Their product $\lambda_1 \lambda_2$ equals the determinant, so $ac - b^2 > 0$. Their sum $\lambda_1 + \lambda_2$ equals the trace, so $a + c > 0$. Then $a$ and $c$ are both positive. If one of $a$ or $c$ is not positive, then $ac - b^2 > 0$ fails. Problem 1 reverses this reasoning to prove that the tests guarantee $\lambda_1 > 0$ and $\lambda_2 > 0$.

This test uses the $1 \times 1$ determinant $a$ and the $2 \times 2$ determinant $ac - b^2$. When $A$ is $3 \times 3$, $\det A > 0$ is the third part of the test.

### The Pivot Test

> **Pivot Test:** The eigenvalues of $A = A^{\mathrm{T}}$ are positive if and only if the pivots are positive:
> $$a > 0 \quad \text{and} \quad \frac{ac - b^2}{a} > 0.$$

Both tests require $a > 0$. Therefore, both the determinant test and the pivot test require $ac > b^2$. The ratio $\frac{ac - b^2}{a}$ is the second pivot of $A$:

$$\begin{bmatrix} a & b \\ b & c \end{bmatrix} \xrightarrow{\text{First pivot is } a, \text{ multiplier is } b/a} \begin{bmatrix} a & b \\ 0 & c - \frac{b}{a}b \end{bmatrix}$$

The second pivot is:
$$c - \frac{b^2}{a} = \frac{ac - b^2}{a}.$$

For symmetric matrices of any size, positive eigenvalues give positive pivots, and positive pivots give positive eigenvalues. Pivots give a quick test for $\lambda > 0$, and you compute them much faster than eigenvalues.

**Examples:**
* $A_1 = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ has pivots $1$ and $-3$ (indefinite).
* $A_2 = \begin{bmatrix} 1 & -2 \\ -2 & 6 \end{bmatrix}$ has pivots $1$ and $2$ (positive definite).
* $A_3 = \begin{bmatrix} -1 & 2 \\ 2 & -6 \end{bmatrix}$ has pivots $-1$ and $-2$ (negative definite).

---

## Energy-Based Definition

Multiply $Ax = \lambda x$ on the left by $x^{\mathrm{T}}$ to get $x^{\mathrm{T}}Ax = \lambda x^{\mathrm{T}}x$. On the right side, a positive $\lambda$ multiplies the positive number $x^{\mathrm{T}}x = \|x\|^2$. Therefore, $x^{\mathrm{T}}Ax$ is positive for any eigenvector $x$.

Now we require $x^{\mathrm{T}}Ax$ to be positive for all nonzero vectors $x$, not only eigenvectors.

* **Energy**: In many applications, the scalar number $x^{\mathrm{T}}Ax$ (or $\frac{1}{2}x^{\mathrm{T}}Ax$) is the **energy** in the system.

Requiring positive energy gives the main definition of a positive definite matrix. Eigenvalues and pivots give two other ways to test $x^{\mathrm{T}}Ax > 0$.

> **Definition:** Matrix $A$ is **positive definite** if $x^{\mathrm{T}}Ax > 0$ for every nonzero vector $x$:
> $$x^{\mathrm{T}}Ax = \begin{bmatrix} x & y \end{bmatrix} \begin{bmatrix} a & b \\ b & c \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = ax^2 + 2bxy + cy^2 > 0. \quad (1)$$

The four entries $a, b, b, c$ give the four terms of $x^{\mathrm{T}}Ax$. Entries $a$ and $c$ give the pure squares $ax^2$ and $cy^2$. Off-diagonal entries $b$ and $b$ give the cross terms $bxy$ and $byx$, which are equal. Adding these four terms gives $x^{\mathrm{T}}Ax$.

> **Addition Property:** If $A$ and $B$ are symmetric positive definite, then $A + B$ is also symmetric positive definite.

**Reason:** Expand $x^{\mathrm{T}}(A + B)x = x^{\mathrm{T}}Ax + x^{\mathrm{T}}Bx$. For $x \neq 0$, both terms are positive, so $A + B$ is positive definite. Pivots and eigenvalues are hard to track when you add matrices, but energies simply add.

---

## Least Squares Connection ($A = R^{\mathrm{T}}R$) and Five Equivalent Properties

* **Independent columns**: The columns of a matrix $R$ are **independent** when no column is a linear combination of the other columns. Equivalently, $Rx = 0$ only when $x = 0$.
* **Upper left determinants**: For an $n \times n$ matrix $A$, the **upper left determinants** are the determinants of the $1 \times 1$, $2 \times 2$, ..., $n \times n$ submatrices in the top-left corner of $A$. The last one is $\det A$.

Start with any matrix $R$ (possibly rectangular). The matrix $A = R^{\mathrm{T}}R$ is square and symmetric.

> **Least Squares Rule:** If the columns of $R$ are independent, then $A = R^{\mathrm{T}}R$ is positive definite.

**Proof:** Rewrite $x^{\mathrm{T}}Ax = x^{\mathrm{T}}R^{\mathrm{T}}Rx = (Rx)^{\mathrm{T}}(Rx)$ using parentheses. When $x \neq 0$, the vector $Rx$ is nonzero because $R$ has independent columns. Then $x^{\mathrm{T}}Ax = \|Rx\|^2 > 0$, so $A$ is positive definite.

> **Five Equivalent Properties:** When a symmetric matrix $A$ has one of these five properties, it has all five:
> 1. All $n$ pivots are positive.
> 2. All $n$ upper left determinants are positive.
> 3. All $n$ eigenvalues are positive.
> 4. $x^{\mathrm{T}}Ax$ is positive except at $x = 0$ (the energy-based definition).
> 5. $A$ equals $R^{\mathrm{T}}R$ for a matrix $R$ with independent columns.

### Example 1

Test these matrices $A$ and $B$ for positive definiteness:
$$A = \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix} \quad \text{and} \quad B = \begin{bmatrix} 2 & -1 & b \\ -1 & 2 & -1 \\ b & -1 & 2 \end{bmatrix}.$$

**Solution for $A$:**
1. **Pivots (Test 1):** The pivots of $A$ are $2$, $\frac{3}{2}$, and $\frac{4}{3}$. All three are positive.
2. **Upper left determinants (Test 2):** The upper left determinants are $2$, $3$, and $4$. All three are positive.
3. **Eigenvalues (Test 3):** The eigenvalues of $A$ are $2 - \sqrt{2}$, $2$, and $2 + \sqrt{2}$. All three are positive.
4. **Energy / Sum of squares (Test 4):** We write $x^{\mathrm{T}}Ax$ as a sum of three squares. The pivots $2, \frac{3}{2}, \frac{4}{3}$ appear outside the squares. The multipliers $-\frac{1}{2}$ and $-\frac{2}{3}$ from elimination appear inside the squares:
   $$x^{\mathrm{T}}Ax = 2(x_1^2 - x_1 x_2 + x_2^2 - x_2 x_3 + x_3^2)$$
   $$= 2\left(x_1 - \frac{1}{2}x_2\right)^2 + \frac{3}{2}\left(x_2 - \frac{2}{3}x_3\right)^2 + \frac{4}{3}(x_3)^2.$$
   This sum is positive for every $x \neq 0$.
5. **Factorization $A = R^{\mathrm{T}}R$ (Test 5):** We can choose $R$ in three ways:
   * *Rectangular first difference matrix ($4 \times 3$):* It produces the second differences $-1, 2, -1$ in $A$:
     $$A = R^{\mathrm{T}}R: \quad \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix} = \begin{bmatrix} 1 & -1 & 0 & 0 \\ 0 & 1 & -1 & 0 \\ 0 & 0 & 1 & -1 \end{bmatrix} \begin{bmatrix} 1 & 0 & 0 \\ -1 & 1 & 0 \\ 0 & -1 & 1 \\ 0 & 0 & -1 \end{bmatrix}.$$
     The three columns of $R$ are independent, so $A$ is positive definite.
   * *Cholesky factor:* A **Cholesky factor** is the unique upper triangular matrix $R$ with positive diagonal entries such that $A = R^{\mathrm{T}}R$. Factor $A = LDL^{\mathrm{T}}$ (the symmetric version of $A = LU$). Elimination puts pivots $2, \frac{3}{2}, \frac{4}{3}$ in $D$ and multipliers $-\frac{1}{2}, 0, -\frac{2}{3}$ in $L$. Combine $\sqrt{D}$ with $L$:
     $$LDL^{\mathrm{T}} = \begin{bmatrix} 1 & 0 & 0 \\ -\frac{1}{2} & 1 & 0 \\ 0 & -\frac{2}{3} & 1 \end{bmatrix} \begin{bmatrix} 2 & 0 & 0 \\ 0 & \frac{3}{2} & 0 \\ 0 & 0 & \frac{4}{3} \end{bmatrix} \begin{bmatrix} 1 & -\frac{1}{2} & 0 \\ 0 & 1 & -\frac{2}{3} \\ 0 & 0 & 1 \end{bmatrix} = (L\sqrt{D})(L\sqrt{D})^{\mathrm{T}} = R^{\mathrm{T}}R. \quad (2)$$
     Here $R = (L\sqrt{D})^{\mathrm{T}}$ is the Cholesky factor of $A$. It contains square roots, and it is the only $3 \times 3$ upper triangular choice for $R$. MATLAB computes it with `R = chol(A)`. In applications, a rectangular $R$ builds $A$, and the Cholesky factor $R$ splits $A$ apart.
   * *Symmetric square root:* An **orthogonal matrix** $Q$ is a square matrix whose columns are orthonormal unit vectors ($Q^{\mathrm{T}}Q = I$ and $Q^{-1} = Q^{\mathrm{T}}$). Eigenvalues give the symmetric choice $R = Q\sqrt{\Lambda}Q^{\mathrm{T}}$, which satisfies $R^{\mathrm{T}}R = Q\Lambda Q^{\mathrm{T}} = A$.

**Solution for $B$:**
In $B$, the $(1, 3)$ and $(3, 1)$ entries are $b$. The determinant test is easiest here.
* The $1 \times 1$ upper left determinant is $2 > 0$.
* The $2 \times 2$ upper left determinant is $3 > 0$.
* The $3 \times 3$ determinant must be positive:
  $$\det B = 4 + 2b - 2b^2 = (1 + b)(4 - 2b) > 0.$$
At $b = -1$ and $b = 2$, $\det B = 0$. Between $b = -1$ and $b = 2$ ($-1 < b < 2$), the matrix $B$ is positive definite. Matrix $A$ has $b = 0$, which lies safely inside this interval.

---

## Positive Semidefinite Matrices

* **Positive semidefinite matrix**: A **positive semidefinite matrix** is a symmetric matrix whose eigenvalues are all greater than or equal to zero ($\lambda \ge 0$).
* **Rank**: The **rank** of a matrix is the number of pivots (or independent columns) in the matrix.
* **Nullspace**: The **nullspace** of a matrix $R$ is the set of all vectors $x$ that satisfy $Rx = 0$.

Sometimes a matrix sits at the boundary of positive definiteness. Its determinant is zero, and its smallest eigenvalue is zero. The energy in that eigenvector is $x^{\mathrm{T}}Ax = x^{\mathrm{T}}(0x) = 0$.

**Examples (singular, not invertible):**
$$A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix} \quad \text{and} \quad B = \begin{bmatrix} 2 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{bmatrix}.$$

* Matrix $A$ has eigenvalues $5$ and $0$. Its upper left determinants are $1$ and $0$. Its rank is $1$. Matrix $A$ factors into $R^{\mathrm{T}}R$ with dependent columns in $R$:
  $$\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 2 & 0 \end{bmatrix} \begin{bmatrix} 1 & 2 \\ 0 & 0 \end{bmatrix} = R^{\mathrm{T}}R.$$
  If you increase the entry $4$ by any small positive number, $A$ becomes positive definite.

* The cyclic matrix $B$ has $\det B = 0$ (this matches $b = -1$ from Example 1). It is singular. The eigenvector $x = (1, 1, 1)$ gives $Bx = 0$ and $x^{\mathrm{T}}Bx = 0$. All vectors $x$ in other directions give positive energy. You can write $B = R^{\mathrm{T}}R$ in many ways, and $R$ always has dependent columns with $(1, 1, 1)$ in its nullspace:
  $$\begin{bmatrix} 2 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{bmatrix} = \begin{bmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \\ -1 & 0 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 & -1 \\ -1 & 1 & 0 \\ 0 & -1 & 1 \end{bmatrix}.$$
  This builds the cyclic second difference matrix $A$ from the cyclic first difference matrix $R$.

Positive semidefinite matrices satisfy all $\lambda \ge 0$ and all $x^{\mathrm{T}}Ax \ge 0$. These weak inequalities ($\ge$ instead of $>$) include both positive definite matrices and singular matrices at the boundary.

---

## First Application: The Ellipse $ax^2 + 2bxy + cy^2 = 1$

Consider a tilted ellipse $x^{\mathrm{T}}Ax = 1$ centered at $(0, 0)$ (Figure 6.7a). Rotate it to align with new coordinate axes $X$ and $Y$ (Figure 6.7b). These two pictures show the geometry of $A = Q\Lambda Q^{-1} = Q\Lambda Q^{\mathrm{T}}$:

1. The tilted ellipse matches $A$. Its equation is $x^{\mathrm{T}}Ax = 1$.
2. The aligned ellipse matches $\Lambda$. Its equation is $X^{\mathrm{T}}\Lambda X = 1$.
3. The rotation matrix that aligns the ellipse is the eigenvector matrix $Q$.

### Example 2

Find the axes of the tilted ellipse $5x^2 + 8xy + 5y^2 = 1$.

**Solution:**
Write the equation with its positive definite matrix $A$:
$$\begin{bmatrix} x & y \end{bmatrix} \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = 1, \quad \text{so} \quad A = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}.$$

**Figure 6.7 Description:**
* **Figure 6.7a (Left):** The tilted ellipse $5x^2 + 8xy + 5y^2 = 1$ ($x^{\mathrm{T}}Ax = 1$) in the $xy$-plane. Its center is $(0, 0)$. The shorter axis points along $(1/\sqrt{2}, 1/\sqrt{2})$ with endpoint $\frac{1}{3}\left(\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\right)$. The longer axis points along $(1/\sqrt{2}, -1/\sqrt{2})$ with endpoint $\left(\frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}}\right)$.
* **Figure 6.7b (Right):** The aligned ellipse $9X^2 + Y^2 = 1$ ($X^{\mathrm{T}}\Lambda X = 1$) in the $XY$-plane. Its shorter horizontal axis has endpoint $\left(\frac{1}{3}, 0\right)$. Its longer vertical axis has endpoint $(0, 1)$.

The eigenvectors of $A$ are $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$ and $\begin{bmatrix} 1 \\ -1 \end{bmatrix}$. Divide by $\sqrt{2}$ to get unit vectors. Then $A = Q\Lambda Q^{\mathrm{T}}$ is:
$$\begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix} = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} \begin{bmatrix} 9 & 0 \\ 0 & 1 \end{bmatrix} \frac{1}{\sqrt{2}} \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}.$$

Multiply on the left by $\begin{bmatrix} x & y \end{bmatrix}$ and on the right by $\begin{bmatrix} x \\ y \end{bmatrix}$ to get $x^{\mathrm{T}}Ax$ as a sum of squares:
$$5x^2 + 8xy + 5y^2 = 9\left(\frac{x+y}{\sqrt{2}}\right)^2 + 1\left(\frac{x-y}{\sqrt{2}}\right)^2. \quad (3)$$

The outer coefficients are the eigenvalues $9$ and $1$ from $\Lambda$, not the pivots $5$ and $9/5$ from $D$. Inside the squares are the unit eigenvectors $(1, 1)/\sqrt{2}$ and $(1, -1)/\sqrt{2}$.

The axes of the tilted ellipse point along the eigenvectors of $A$. For this reason, we call $A = Q\Lambda Q^{\mathrm{T}}$ the **principal axis theorem**. It shows both the axis directions (from eigenvectors) and the axis lengths (from eigenvalues).

Use capital letters $X$ and $Y$ for the aligned coordinates:
$$X = \frac{x+y}{\sqrt{2}}, \quad Y = \frac{x-y}{\sqrt{2}}, \quad 9X^2 + Y^2 = 1.$$

The largest value of $X^2$ is $1/9$. The endpoint of the shorter axis is $X = 1/3$ and $Y = 0$. The larger eigenvalue $\lambda_1 = 9$ gives the shorter axis with half-length $1/\sqrt{\lambda_1} = 1/3$. The smaller eigenvalue $\lambda_2 = 1$ gives the longer axis with half-length $1/\sqrt{\lambda_2} = 1$.

In the $xy$-plane, the axes align with the eigenvectors of $A$. In the $XY$-plane, the axes align with the eigenvectors of $\Lambda$ (the coordinate axes).

> **General Ellipse Rule:** Suppose $A = Q\Lambda Q^{\mathrm{T}}$ is positive definite, so $\lambda_i > 0$. The graph of $x^{\mathrm{T}}Ax = 1$ is an ellipse:
> $$\begin{bmatrix} x & y \end{bmatrix} Q\Lambda Q^{\mathrm{T}} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} X & Y \end{bmatrix} \Lambda \begin{bmatrix} X \\ Y \end{bmatrix} = \lambda_1 X^2 + \lambda_2 Y^2 = 1.$$
> The axes point along the eigenvectors, and their half-lengths are $1/\sqrt{\lambda_1}$ and $1/\sqrt{\lambda_2}$.

**Other signs of eigenvalues:**
* $A = I$ gives the circle $x^2 + y^2 = 1$.
* One negative eigenvalue (swap $4$ and $5$ in $A$) gives a difference of squares $9X^2 - Y^2 = 1$. This indefinite matrix gives a hyperbola.
* A negative definite matrix like $A = -I$ (both $\lambda < 0$) gives $-x^2 - y^2 = 1$, which has no real points.

---

## Review of the Key Ideas

1. Positive definite matrices have positive eigenvalues and positive pivots.
2. The upper left determinants give a quick test: $a > 0$ and $ac - b^2 > 0$.
3. The graph of $x^{\mathrm{T}}Ax$ is a bowl shape rising from $x = 0$: $x^{\mathrm{T}}Ax = ax^2 + 2bxy + cy^2$ is positive except at $(x, y) = (0, 0)$.
4. Matrix $A = R^{\mathrm{T}}R$ is positive definite if $R$ has independent columns.
5. The ellipse $x^{\mathrm{T}}Ax = 1$ has its axes along the eigenvectors of $A$ with half-lengths $1/\sqrt{\lambda}$.

---

## Worked Examples

### Worked Example 6.5 A

The two main factorizations of a symmetric matrix are $A = LDL^{\mathrm{T}}$ (from pivots and multipliers) and $A = Q\Lambda Q^{\mathrm{T}}$ (from eigenvalues and eigenvectors). Show that $x^{\mathrm{T}}Ax > 0$ for all nonzero $x$ exactly when the pivots and eigenvalues are positive. Test these $n \times n$ rules on `pascal(6)`, `ones(6)`, `hilb(6)`, and other matrices in MATLAB's gallery.

**Solution:**
Insert parentheses into $x^{\mathrm{T}}LDL^{\mathrm{T}}x$ and $x^{\mathrm{T}}Q\Lambda Q^{\mathrm{T}}x$:
$$x^{\mathrm{T}}Ax = (L^{\mathrm{T}}x)^{\mathrm{T}}D(L^{\mathrm{T}}x) \quad \text{and} \quad x^{\mathrm{T}}Ax = (Q^{\mathrm{T}}x)^{\mathrm{T}}\Lambda(Q^{\mathrm{T}}x).$$

Let $y = L^{\mathrm{T}}x$ and $z = Q^{\mathrm{T}}x$. Because $L^{\mathrm{T}}$ and $Q^{\mathrm{T}}$ are invertible, $y \neq 0$ and $z \neq 0$ whenever $x \neq 0$. Thus $x^{\mathrm{T}}Ax = y^{\mathrm{T}}Dy = z^{\mathrm{T}}\Lambda z$ becomes a sum of squares, proving $A$ is positive definite when pivots $d_i > 0$ and eigenvalues $\lambda_i > 0$:
* **Pivots:** $x^{\mathrm{T}}Ax = y^{\mathrm{T}}Dy = d_1 y_1^2 + \dots + d_n y_n^2 > 0$.
* **Eigenvalues:** $x^{\mathrm{T}}Ax = z^{\mathrm{T}}\Lambda z = \lambda_1 z_1^2 + \dots + \lambda_n z_n^2 > 0$.

**MATLAB gallery examples (type `help gallery`):**
* `pascal(6)` is positive definite because all its pivots are $1$ (Worked Example 2.6 A).
* `ones(6)` is positive semidefinite because its eigenvalues are $0, 0, 0, 0, 0, 6$.
* `H = hilb(6)` (Hilbert matrix, $H_{ij} = 1/(i + j + 1)$) is positive definite even though `eig(H)` shows two eigenvalues very close to zero:
  $$x^{\mathrm{T}}Hx = \int_0^1 (x_1 + x_2 s + \dots + x_6 s^5)^2\,ds > 0.$$
* `rand(6) + rand(6)'` may or may not be positive definite. Experiments found only $2$ positive definite matrices in $20000$ trials:
  `n = 20000; p = 0; for k = 1:n, A = rand(6); p = p + all(eig(A + A') > 0); end, p / n`

---

### Worked Example 6.5 B

* **Schur complement**: For a block matrix $\begin{bmatrix} A & B \\ B^{\mathrm{T}} & C \end{bmatrix}$ with invertible $A$, the **Schur complement** is $S = C - B^{\mathrm{T}}A^{-1}B$.

When is the symmetric block matrix $M = \begin{bmatrix} A & B \\ B^{\mathrm{T}} & C \end{bmatrix}$ positive definite?

**Solution:**
Multiply the first block row of $M$ by $B^{\mathrm{T}}A^{-1}$ and subtract it from the second block row to create a block of zeros. The Schur complement $S = C - B^{\mathrm{T}}A^{-1}B$ appears in the bottom-right corner:
$$\begin{bmatrix} I & 0 \\ -B^{\mathrm{T}}A^{-1} & I \end{bmatrix} \begin{bmatrix} A & B \\ B^{\mathrm{T}} & C \end{bmatrix} = \begin{bmatrix} A & B \\ 0 & C - B^{\mathrm{T}}A^{-1}B \end{bmatrix} = \begin{bmatrix} A & B \\ 0 & S \end{bmatrix}. \quad (4)$$

Both blocks $A$ and $S$ must be positive definite. Their pivots are the pivots of $M$.

---

### Worked Example 6.5 C (Second Application: Test for a Minimum)

* **Second derivative matrix**: For a function $F(x, y)$, the **second derivative matrix** $H$ is the symmetric matrix containing all four second partial derivatives of $F$.

Does $F(x, y)$ have a minimum at $(x, y) = (0, 0)$ if $\partial F / \partial x = 0$ and $\partial F / \partial y = 0$ there?

**Solution:**
For a one-variable function $f(x)$, the test for a minimum requires $df/dx = 0$ and $d^2 f / dx^2 > 0$. For two variables $x$ and $y$, positive $f''$ becomes a positive definite second derivative matrix $H$:
$$H = \begin{bmatrix} \partial^2 F / \partial x^2 & \partial^2 F / \partial x \partial y \\ \partial^2 F / \partial y \partial x & \partial^2 F / \partial y^2 \end{bmatrix}.$$

Function $F(x, y)$ has a minimum if $H$ is positive definite. Near $(0, 0)$, matrix $H$ captures the quadratic terms $ax^2 + 2bxy + cy^2$. The second derivatives of $F$ are $2a, 2b, 2b, 2c$.

---

### Worked Example 6.5 D

* **Tridiagonal matrix**: A **tridiagonal matrix** has nonzero entries only on the main diagonal and the two diagonals directly next to it.
* **Eigenfunction**: An **eigenfunction** $y(x)$ satisfies a differential equation $y'' = \lambda y$ with given boundary conditions.
* **Sine matrix and Discrete Sine Transform**: The **sine matrix** $S$ has entries $S_{jk} = \sin(jk\pi h)$ and performs the **Discrete Sine Transform**.

Find the eigenvalues of the $-1, 2, -1$ tridiagonal $n \times n$ matrix $K$.

**Solution:**
Guess $\lambda$ and $x$, then check $Kx = \lambda x$. The solution comes from a differential equation because the second difference matrix $K$ acts like a second derivative:
$$\frac{d^2 y}{dx^2} = \lambda y(x) \quad \text{with} \quad y(0) = 0, \; y(1) = 0. \quad (5)$$

Here $\lambda_1, \lambda_2, \dots$ are eigenvalues and $y_1, y_2, \dots$ are eigenfunctions. Try $y = \sin cx$. Its second derivative is $y'' = -c^2 \sin cx$. Thus $\lambda = -c^2$ if $y$ satisfies $y(0) = 0 = y(1)$.

At $x = 0$, $\sin 0 = 0$ (cosines are removed because $\cos 0 = 1$). At $x = 1$, we need $y(1) = \sin c = 0$. Therefore $c$ must be $k\pi$ (a multiple of $\pi$), and $\lambda = -c^2$:
$$\text{Eigenvalues } \lambda = -k^2 \pi^2, \quad \text{Eigenfunctions } y = \sin k\pi x, \quad \frac{d^2}{dx^2} \sin k\pi x = -k^2\pi^2 \sin k\pi x. \quad (6)$$

Now return to the matrix $K$ and sample $\sin k\pi x$ at $n$ equally spaced points $x = h, 2h, \dots, nh$ between $0$ and $1$. The spacing is $\Delta x = h = 1/(n + 1)$, so $(n + 1)h = 1$. Multiply the sine vector $s$ by $K$:
$$Ks = \lambda s = (2 - 2\cos k\pi h)s, \quad s = (\sin k\pi h, \dots, \sin nk\pi h). \quad (7)$$

Checking $Ks = \lambda s$ is left as a challenge problem. Two key facts follow:
1. All eigenvalues $2 - 2\cos k\pi h$ are positive, so $K$ is positive definite.
2. The sine matrix $S$ has orthogonal columns equal to the eigenvectors $s_1, \dots, s_n$ of $K$.

The $(j, k)$ entry of the Discrete Sine Transform matrix $S$ is $\sin jk\pi h$:
$$S = \begin{bmatrix} \sin \pi h & \dots & \sin k\pi h & \dots \\ \vdots & \ddots & \vdots & \ddots \\ \sin n\pi h & \dots & \sin nk\pi h & \dots \end{bmatrix}.$$

These eigenvectors are orthogonal just like the eigenfunctions: $\int_0^1 \sin j\pi x \sin k\pi x\,dx = 0$ (for $j \neq k$).

---

## Problem Set 6.5

* **Quadratic**: A **quadratic** (quadratic form) in two variables is a function $f(x, y) = ax^2 + 2bxy + cy^2$.
* **Saddle point**: A **saddle point** is a point where first derivatives are zero, and the function curves upward in one direction and downward in another direction.
* **Projection matrix**: A **projection matrix** $P$ is a symmetric matrix that satisfies $P^2 = P$.
* **Convex (concave up)**: A **convex** (or **concave up**) function curves upward everywhere and has a positive semidefinite or positive definite second derivative matrix.
* **Group and subgroup**: A **group** of invertible matrices contains $AB$ and $A^{-1}$ whenever it contains $A$ and $B$. A **subgroup** is a smaller group inside a larger group.
* **Matrix exponential**: The **matrix exponential** $e^{tA}$ is the infinite series $I + tA + \frac{t^2}{2!}A^2 + \dots$.

### Problems 1–13: Tests for Positive Definiteness

**1.** Suppose a $2 \times 2$ symmetric matrix passes the tests $a > 0$ and $ac - b^2 > 0$. Then $c > b^2/a$ is also positive.
* (i) $\lambda_1$ and $\lambda_2$ have the same sign because their product $\lambda_1 \lambda_2$ equals \_\_\_\_\_\_.
* (ii) That sign is positive because $\lambda_1 + \lambda_2$ equals \_\_\_\_\_\_.
* Conclusion: The tests $a > 0$ and $ac - b^2 > 0$ guarantee positive eigenvalues $\lambda_1, \lambda_2$.

**2.** Which of $A_1, A_2, A_3, A_4$ has two positive eigenvalues? Use the test without computing the eigenvalues. Find a vector $x$ such that $x^{\mathrm{T}}A_1 x < 0$ to show that $A_1$ fails the test.
$$A_1 = \begin{bmatrix} 5 & 6 \\ 6 & 7 \end{bmatrix}, \quad A_2 = \begin{bmatrix} -1 & -2 \\ -2 & -5 \end{bmatrix}, \quad A_3 = \begin{bmatrix} 1 & 10 \\ 10 & 100 \end{bmatrix}, \quad A_4 = \begin{bmatrix} 1 & 10 \\ 10 & 101 \end{bmatrix}.$$

**3.** For which numbers $b$ and $c$ are these matrices positive definite? With the pivots in $D$ and multiplier in $L$, factor each $A$ into $LDL^{\mathrm{T}}$.
$$A = \begin{bmatrix} 1 & b \\ b & 9 \end{bmatrix}, \quad A = \begin{bmatrix} 2 & 4 \\ 4 & c \end{bmatrix}, \quad A = \begin{bmatrix} c & b \\ b & c \end{bmatrix}.$$

**4.** Find the quadratic $f = ax^2 + 2bxy + cy^2$ for each matrix. Complete the square to write $f$ as a sum of one or two squares $d_1(\quad)^2 + d_2(\quad)^2$.
$$A = \begin{bmatrix} 1 & 2 \\ 2 & 9 \end{bmatrix} \quad \text{and} \quad A = \begin{bmatrix} 1 & 3 \\ 3 & 9 \end{bmatrix}.$$

**5.** Write $f(x, y) = x^2 + 4xy + 3y^2$ as a difference of squares. Find a point $(x, y)$ where $f$ is negative. The minimum is not at $(0, 0)$ even though $f$ has positive coefficients.

**6.** The function $f(x, y) = 2xy$ has a saddle point and not a minimum at $(0, 0)$. What symmetric matrix $A$ produces this $f$? What are its eigenvalues?

**7.** Test whether $R^{\mathrm{T}}R$ is positive definite in each case:
$$R = \begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}, \quad R = \begin{bmatrix} 1 & 1 \\ 1 & 2 \\ 2 & 1 \end{bmatrix}, \quad R = \begin{bmatrix} 1 & 1 & 2 \\ 1 & 2 & 1 \end{bmatrix}.$$

**8.** The function $f(x, y) = 3(x + 2y)^2 + 4y^2$ is positive except at $(0, 0)$. What is the matrix $A$ in $f = \begin{bmatrix} x & y \end{bmatrix} A \begin{bmatrix} x & y \end{bmatrix}^{\mathrm{T}}$? Check that the pivots of $A$ are $3$ and $4$.

**9.** Find the $3 \times 3$ matrix $A$ and its pivots, rank, eigenvalues, and determinant:
$$\begin{bmatrix} x_1 & x_2 & x_3 \end{bmatrix} \begin{bmatrix} A \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} = 4(x_1 - x_2 + 2x_3)^2.$$

**10.** Which $3 \times 3$ symmetric matrices $A$ and $B$ produce these quadratics?
* $x^{\mathrm{T}}Ax = 2(x_1^2 + x_2^2 + x_3^2 - x_1 x_2 - x_2 x_3)$. Why is $A$ positive definite?
* $x^{\mathrm{T}}Bx = 2(x_1^2 + x_2^2 + x_3^2 - x_1 x_2 - x_1 x_3 - x_2 x_3)$. Why is $B$ semidefinite?

**11.** Compute the three upper left determinants of $A$ to show positive definiteness. Check that their ratios give the second and third pivots (pivots equal ratios of determinants):
$$A = \begin{bmatrix} 2 & 2 & 0 \\ 2 & 5 & 3 \\ 0 & 3 & 8 \end{bmatrix}.$$

**12.** For what numbers $c$ and $d$ are $A$ and $B$ positive definite? Test the three upper left determinants:
$$A = \begin{bmatrix} c & 1 & 1 \\ 1 & c & 1 \\ 1 & 1 & c \end{bmatrix} \quad \text{and} \quad B = \begin{bmatrix} 1 & 2 & 3 \\ 2 & d & 4 \\ 3 & 4 & 5 \end{bmatrix}.$$

**13.** Find a $2 \times 2$ symmetric matrix with $a > 0$, $c > 0$, and $a + c > 2b$ that has a negative eigenvalue.

---

### Problems 14–20: Applications of the Tests

**14.** If $A$ is positive definite, then $A^{-1}$ is positive definite.
* Best proof: The eigenvalues of $A^{-1}$ are positive because \_\_\_\_\_\_.
* Second proof (only for $2 \times 2$): The entries of $A^{-1} = \frac{1}{ac - b^2}\begin{bmatrix} c & -b \\ -b & a \end{bmatrix}$ pass the determinant tests \_\_\_\_\_\_.

**15.** If $A$ and $B$ are positive definite, their sum $A + B$ is positive definite. Pivots and eigenvalues are hard to use for $A + B$. Prove $x^{\mathrm{T}}(A + B)x > 0$. Alternatively, if $A = R^{\mathrm{T}}R$ and $B = S^{\mathrm{T}}S$, show that $A + B = \begin{bmatrix} R \\ S \end{bmatrix}^{\mathrm{T}} \begin{bmatrix} R \\ S \end{bmatrix}$ (printed as $[R \;\; S]^{\mathrm{T}} \begin{bmatrix} R \\ S \end{bmatrix}$ in the text) has independent columns in $\begin{bmatrix} R \\ S \end{bmatrix}$.

**16.** A positive definite matrix cannot have a zero (or a negative number) on its main diagonal. Show that this matrix fails $x^{\mathrm{T}}Ax > 0$ by finding $(x_1, x_2, x_3)$ where the product is not positive:
$$\begin{bmatrix} x_1 & x_2 & x_3 \end{bmatrix} \begin{bmatrix} 4 & 1 & 1 \\ 1 & 0 & 2 \\ 1 & 2 & 5 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}.$$

**17.** A diagonal entry $a_{jj}$ of a symmetric matrix cannot be smaller than all the eigenvalues $\lambda$. If it were, then $A - a_{jj}I$ would have \_\_\_\_\_\_ eigenvalues and would be positive definite. However, $A - a_{jj}I$ has a \_\_\_\_\_\_ on the main diagonal.

**18.** If $Ax = \lambda x$, then $x^{\mathrm{T}}Ax =$ \_\_\_\_\_\_. If $x^{\mathrm{T}}Ax > 0$, prove that $\lambda > 0$.

**19.** Reverse Problem 18 to show that if all $\lambda > 0$, then $x^{\mathrm{T}}Ax > 0$ for every nonzero $x$, not only eigenvectors. Write $x$ as a linear combination of eigenvectors and explain why all cross terms satisfy $x_i^{\mathrm{T}}x_j = 0$. Then $x^{\mathrm{T}}Ax$ is:
$$(c_1 x_1 + \dots + c_n x_n)^{\mathrm{T}}(c_1 \lambda_1 x_1 + \dots + c_n \lambda_n x_n) = c_1^2 \lambda_1 x_1^{\mathrm{T}}x_1 + \dots + c_n^2 \lambda_n x_n^{\mathrm{T}}x_n > 0.$$

**20.** Give a quick reason why each statement is true:
* (a) Every positive definite matrix is invertible.
* (b) The only positive definite projection matrix is $P = I$.
* (c) A diagonal matrix with positive diagonal entries is positive definite.
* (d) A symmetric matrix with a positive determinant might not be positive definite.

---

### Problems 21–24 (Eigenvalues) and Problems 25–27 (Pivots)

**21.** For which $s$ and $t$ do $A$ and $B$ have all $\lambda > 0$ (and are therefore positive definite)?
$$A = \begin{bmatrix} s & -4 & -4 \\ -4 & s & -4 \\ -4 & -4 & s \end{bmatrix} \quad \text{and} \quad B = \begin{bmatrix} t & 3 & 0 \\ 3 & t & 4 \\ 0 & 4 & t \end{bmatrix}.$$

**22.** From $A = Q\Lambda Q^{\mathrm{T}}$, compute the positive definite symmetric square root $R = Q\Lambda^{1/2}Q^{\mathrm{T}}$ of each matrix. Check that $R^2 = A$:
$$A = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix} \quad \text{and} \quad A = \begin{bmatrix} 10 & 6 \\ 6 & 10 \end{bmatrix}.$$

**23.** An ellipse has standard equation $x^2/a^2 + y^2/b^2 = 1$. What are $a$ and $b$ when the equation is $\lambda_1 x^2 + \lambda_2 y^2 = 1$? The ellipse $9x^2 + 4y^2 = 1$ has axes with half-lengths $a =$ \_\_\_\_\_\_ and $b =$ \_\_\_\_\_\_.

**24.** Draw the tilted ellipse $x^2 + xy + y^2 = 1$. Find the half-lengths of its axes from the eigenvalues of the corresponding matrix $A$.

**25.** With positive pivots in $D$, $A = LDL^{\mathrm{T}}$ becomes $L\sqrt{D}\sqrt{D}L^{\mathrm{T}}$ because $D = \sqrt{D}\sqrt{D}$. Then $C = \sqrt{D}L^{\mathrm{T}}$ gives the Cholesky factorization $A = C^{\mathrm{T}}C$ (symmetrized $LU$):
* From $C = \begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$, find $A$.
* From $A = \begin{bmatrix} 4 & 8 \\ 8 & 25 \end{bmatrix}$, find $C = \text{chol}(A)$.

**26.** In the Cholesky factorization $A = C^{\mathrm{T}}C$ with $C^{\mathrm{T}} = L\sqrt{D}$, the square roots of the pivots lie on the diagonal of $C$. Find the upper triangular matrix $C$ for:
$$A = \begin{bmatrix} 9 & 0 & 0 \\ 0 & 1 & 2 \\ 0 & 2 & 8 \end{bmatrix} \quad \text{and} \quad A = \begin{bmatrix} 1 & 1 & 1 \\ 1 & 2 & 2 \\ 1 & 2 & 7 \end{bmatrix}.$$

**27.** The symmetric factorization $A = LDL^{\mathrm{T}}$ gives $x^{\mathrm{T}}Ax = x^{\mathrm{T}}LDL^{\mathrm{T}}x$:
$$\begin{bmatrix} x & y \end{bmatrix} \begin{bmatrix} a & b \\ b & c \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} x & y \end{bmatrix} \begin{bmatrix} 1 & 0 \\ b/a & 1 \end{bmatrix} \begin{bmatrix} a & 0 \\ 0 & (ac - b^2)/a \end{bmatrix} \begin{bmatrix} 1 & b/a \\ 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix}.$$
The left side is $ax^2 + 2bxy + cy^2$. The right side is $a\left(x + \frac{b}{a}y\right)^2 +$ \_\_\_\_\_\_ $y^2$. The second pivot completes the square. Test this identity with $a = 2$, $b = 4$, and $c = 10$.

---

### Problems 28–31: Applications

**28.** Without multiplying $A = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \begin{bmatrix} 2 & 0 \\ 0 & 5 \end{bmatrix} \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix}$, find:
* (a) the determinant of $A$
* (b) the eigenvalues of $A$
* (c) the eigenvectors of $A$
* (d) a reason why $A$ is symmetric positive definite.

**29.** For $F_1(x, y) = \frac{1}{4}x^4 + x^2 y + y^2$ and $F_2(x, y) = x^3 + xy - x$, find the second derivative matrices $H_1$ and $H_2$:
$$\text{Test for minimum: } H = \begin{bmatrix} \partial^2 F / \partial x^2 & \partial^2 F / \partial x \partial y \\ \partial^2 F / \partial y \partial x & \partial^2 F / \partial y^2 \end{bmatrix} \text{ is positive definite.}$$
Matrix $H_1$ is positive definite, so $F_1$ is concave up (convex). Find the minimum point of $F_1$ and the saddle point of $F_2$ (check only points where first derivatives are zero).

**30.** The graph of $z = x^2 + y^2$ is a bowl opening upward. The graph of $z = x^2 - y^2$ is a saddle. The graph of $z = -x^2 - y^2$ is a bowl opening downward. What is a test on $a, b, c$ for $z = ax^2 + 2bxy + cy^2$ to have a saddle point at $(0, 0)$?

**31.** Which values of $c$ give a bowl and which values of $c$ give a saddle point for the graph of $z = 4x^2 + 12xy + cy^2$? Describe this graph at the boundary value of $c$.

---

### Challenge Problems (32–35)

**32.** A group of invertible matrices includes $AB$ and $A^{-1}$ whenever it includes $A$ and $B$ (products and inverses remain in the group). Which of these sets are groups (as in Problem 2.7.37)? Create a subgroup of two of these groups (do not use $\{I\}$ alone, which is the smallest group):
* (a) Positive definite symmetric matrices $A$.
* (b) Orthogonal matrices $Q$.
* (c) All matrix exponentials $e^{tA}$ of a fixed matrix $A$.
* (d) Matrices $P$ with positive eigenvalues.
* (e) Matrices $D$ with determinant $1$.

**33.** When $A$ and $B$ are symmetric positive definite, $AB$ might not be symmetric. However, its eigenvalues are still positive. Start from $ABx = \lambda x$ and take the dot product with $Bx$. Then prove $\lambda > 0$.

**34.** Write down the $5 \times 5$ sine matrix $S$ from Worked Example 6.5 D containing the eigenvectors of $K$ when $n = 5$ and $h = 1/6$. Multiply $K$ times $S$ to observe the five positive eigenvalues. Their sum should equal the trace $10$. Their product should equal $\det K = 6$.

**35.** Suppose $C$ is positive definite ($y^{\mathrm{T}}Cy > 0$ whenever $y \neq 0$) and $A$ has independent columns ($Ax \neq 0$ whenever $x \neq 0$). Apply the energy test to $x^{\mathrm{T}}A^{\mathrm{T}}CAx$ to show that $A^{\mathrm{T}}CA$ is positive definite (the key matrix in engineering).
