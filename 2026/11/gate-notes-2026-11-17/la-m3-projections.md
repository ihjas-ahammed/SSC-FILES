# 4.2 Projections (Pages 206–217)

*Source: Linear Algebra, Chapter 4 (Orthogonality). Module 3, pp 25–36 of the module file. This note was written directly from the source pages.*

## 1. What a projection is

A **projection** of a vector $\boldsymbol{b}$ is the part of $\boldsymbol{b}$ that lies in a chosen subspace. We call this part $\boldsymbol{p}$.

- When you project $\boldsymbol{b}$ onto a line, $\boldsymbol{p}$ is the part of $\boldsymbol{b}$ along that line.
- When you project $\boldsymbol{b}$ onto a plane, $\boldsymbol{p}$ is the part of $\boldsymbol{b}$ in that plane.

A **projection matrix** $P$ is a matrix that gives the projection: $\boldsymbol{p} = P\boldsymbol{b}$.

A projection matrix is symmetric and satisfies $P^2 = P$.

Two questions guide this section:

1. What are the projections of $\boldsymbol{b} = (2,3,4)$ onto the $z$ axis and onto the $xy$ plane?
2. What matrices give those projections onto a line and onto a plane?

## 2. First example: the $z$ axis and the $xy$ plane

Start with $\boldsymbol{b} = (2,3,4)$.

- The projection onto the $z$ axis is $\boldsymbol{p}_1 = (0,0,4)$.
- The projection onto the $xy$ plane is $\boldsymbol{p}_2 = (2,3,0)$.

Both matrices are 3 by 3. They multiply a vector with 3 components and give a vector with 3 components.

- Projection onto a line comes from a matrix of rank 1.
- Projection onto a plane comes from a matrix of rank 2.

$$\text{Onto the } z \text{ axis: } P_1 = \begin{bmatrix} 0&0&0\\0&0&0\\0&0&1 \end{bmatrix} \qquad \text{Onto the } xy \text{ plane: } P_2 = \begin{bmatrix} 1&0&0\\0&1&0\\0&0&0 \end{bmatrix}$$

$P_1$ picks out the $z$ component of every vector. $P_2$ picks out the $x$ and $y$ components.

We write the small letter $\boldsymbol{p}$ for the vector and the capital letter $P$ for the matrix that makes it.

$$\boldsymbol{p}_1 = P_1\boldsymbol{b} = \begin{bmatrix} 0\\0\\z \end{bmatrix}, \qquad \boldsymbol{p}_2 = P_2\boldsymbol{b} = \begin{bmatrix} x\\y\\0 \end{bmatrix}.$$

The vectors $\boldsymbol{p}_1$ and $\boldsymbol{p}_2$ are perpendicular. The $xy$ plane and the $z$ axis are **orthogonal subspaces**. Think of the floor of a room and the line between two walls.

> **Figure 4.4.** The vector $\boldsymbol{b} = (x,y,z)$ has two projections. One is $\boldsymbol{p}_1 = (0,0,z)$ on the $z$ axis. The other is $\boldsymbol{p}_2 = (x,y,0)$ in the $xy$ plane. A dashed vertical line joins $\boldsymbol{b}$ to $\boldsymbol{p}_2$.

The line and the plane are also **orthogonal complements**. Their dimensions add up to $1 + 2 = 3$. Every vector $\boldsymbol{b}$ is the sum of its two parts:

$$\boldsymbol{p}_1 + \boldsymbol{p}_2 = \boldsymbol{b}, \qquad P_1 + P_2 = I. \tag{1}$$

## 3. The general goal

We want the same result for any line, any plane and any $n$-dimensional subspace.

- We want the part $\boldsymbol{p}$ of $\boldsymbol{b}$ in the subspace.
- We want the matrix $P$ with $\boldsymbol{p} = P\boldsymbol{b}$.

Every subspace of $\mathbf{R}^m$ has its own $m$ by $m$ projection matrix. To compute $P$, we need a good description of the subspace.

The best description of a subspace is a **basis**. We put the basis vectors in the columns of a matrix $A$. So we are projecting onto the **column space of $A$**.

A subspace has many bases. Here are three matrices with the same column space for the $xy$ plane:

$$A_1 = \begin{bmatrix} 0\\0\\1 \end{bmatrix}\text{ (the } z \text{ axis)}, \quad A_2 = \begin{bmatrix} 1&0\\0&1\\0&0 \end{bmatrix}, \quad A_3 = \begin{bmatrix} 1&2\\2&3\\0&0 \end{bmatrix}.$$

($A_2$ and $A_3$ both have the $xy$ plane as column space. $A_1$ has the $z$ axis as column space.)

**Our problem:** project any $\boldsymbol{b}$ onto the column space of any $m$ by $n$ matrix $A$. We start with a line, where $n = 1$. Then $A$ has one column. We call it $\boldsymbol{a}$.

## 4. Projection onto a line

A line goes through the origin in the direction of $\boldsymbol{a} = (a_1,\dots,a_m)$. On that line, we want the point $\boldsymbol{p}$ closest to $\boldsymbol{b} = (b_1,\dots,b_m)$.

**The key is orthogonality.** The line from $\boldsymbol{b}$ to $\boldsymbol{p}$ is perpendicular to $\boldsymbol{a}$. We call this dotted line the **error** $\boldsymbol{e}$.

The projection $\boldsymbol{p}$ is a multiple of $\boldsymbol{a}$. We write $\boldsymbol{p} = \widehat{x}\,\boldsymbol{a}$ and read $\widehat{x}$ as "x hat". There are three steps:

1. Find $\widehat{x}$.
2. Find the vector $\boldsymbol{p}$.
3. Find the matrix $P$.

The error is $\boldsymbol{e} = \boldsymbol{b} - \boldsymbol{p} = \boldsymbol{b} - \widehat{x}\boldsymbol{a}$. The error is perpendicular to $\boldsymbol{a}$. So their dot product is zero:

$$\boldsymbol{a}\cdot(\boldsymbol{b} - \widehat{x}\boldsymbol{a}) = 0 \quad\text{or}\quad \boldsymbol{a}\cdot\boldsymbol{b} - \widehat{x}\,\boldsymbol{a}\cdot\boldsymbol{a} = 0.$$

$$\boxed{\widehat{x} = \frac{\boldsymbol{a}\cdot\boldsymbol{b}}{\boldsymbol{a}\cdot\boldsymbol{a}} = \frac{\boldsymbol{a}^{\mathrm T}\boldsymbol{b}}{\boldsymbol{a}^{\mathrm T}\boldsymbol{a}}} \tag{2}$$

The product $\boldsymbol{a}^{\mathrm T}\boldsymbol{b}$ is the same as $\boldsymbol{a}\cdot\boldsymbol{b}$. The transpose form is better, because it also works for matrices.

> **Figure 4.5.** Left: $\boldsymbol{b}$, the line through $\boldsymbol{a}$, the projection $\boldsymbol{p} = \widehat{x}\boldsymbol{a} = \frac{\boldsymbol{a}^{\mathrm T}\boldsymbol{b}}{\boldsymbol{a}^{\mathrm T}\boldsymbol{a}}\boldsymbol{a}$, the error $\boldsymbol{e} = \boldsymbol{b}-\boldsymbol{p}$ and the angle $\theta$ between $\boldsymbol{a}$ and $\boldsymbol{b}$. Right: $\boldsymbol{b}$ is projected onto the plane $S$ (the column space of $A$). Here $\boldsymbol{p} = A\widehat{x} = A(A^{\mathrm T}A)^{-1}A^{\mathrm T}\boldsymbol{b} = P\boldsymbol{b}$.

**The projection of $\boldsymbol{b}$ onto the line through $\boldsymbol{a}$ is**

$$\boldsymbol{p} = \widehat{x}\,\boldsymbol{a} = \frac{\boldsymbol{a}^{\mathrm T}\boldsymbol{b}}{\boldsymbol{a}^{\mathrm T}\boldsymbol{a}}\,\boldsymbol{a}.$$

**Special case 1.** If $\boldsymbol{b} = \boldsymbol{a}$, then $\widehat{x} = 1$. The projection of $\boldsymbol{a}$ onto $\boldsymbol{a}$ is $\boldsymbol{a}$ itself. So $P\boldsymbol{a} = \boldsymbol{a}$.

**Special case 2.** If $\boldsymbol{b}$ is perpendicular to $\boldsymbol{a}$, then $\boldsymbol{a}^{\mathrm T}\boldsymbol{b} = 0$. The projection is $\boldsymbol{p} = \boldsymbol{0}$.

### Example 1

Project $\boldsymbol{b} = (1,1,1)$ onto $\boldsymbol{a} = (1,2,2)$ to find $\boldsymbol{p} = \widehat{x}\boldsymbol{a}$.

**Solution.**

- Find $\boldsymbol{a}^{\mathrm T}\boldsymbol{b} = 5$ and $\boldsymbol{a}^{\mathrm T}\boldsymbol{a} = 9$.
- So $\widehat{x} = \tfrac{5}{9}$ and $\boldsymbol{p} = \tfrac{5}{9}\boldsymbol{a}$.
- The error is $\boldsymbol{e} = \boldsymbol{b} - \boldsymbol{p}$.

$$\boldsymbol{p} = \tfrac59\boldsymbol{a} = \left(\tfrac59,\tfrac{10}9,\tfrac{10}9\right), \qquad \boldsymbol{e} = \boldsymbol{b}-\boldsymbol{p} = \left(\tfrac49,-\tfrac19,-\tfrac19\right).$$

Check: $\boldsymbol{e}^{\mathrm T}\boldsymbol{a} = \tfrac49 - \tfrac29 - \tfrac29 = 0$. So $\boldsymbol{e}$ is perpendicular to $\boldsymbol{a}$.

**Right triangle view.** The vector $\boldsymbol{b}$ splits into two parts. One part is $\boldsymbol{p}$, along the line. The other part is $\boldsymbol{e}$, perpendicular to the line. Together with $\boldsymbol{b}$ they make a right triangle. The sides have lengths $\|\boldsymbol{b}\|\cos\theta$ and $\|\boldsymbol{b}\|\sin\theta$.

$$\boldsymbol{p} = \frac{\boldsymbol{a}^{\mathrm T}\boldsymbol{b}}{\boldsymbol{a}^{\mathrm T}\boldsymbol{a}}\boldsymbol{a}\ \text{ has length }\ \|\boldsymbol{p}\| = \frac{\|\boldsymbol{a}\|\,\|\boldsymbol{b}\|\cos\theta}{\|\boldsymbol{a}\|^2}\|\boldsymbol{a}\| = \|\boldsymbol{b}\|\,|\cos\theta|. \tag{3}$$

The dot product is simpler than $\cos\theta$ and the length of $\boldsymbol{b}$. In Example 1, $\cos\theta = 5/(3\sqrt3)$ and $\|\boldsymbol{b}\| = \sqrt3$. These contain square roots. But the projection $\boldsymbol{p} = 5\boldsymbol{a}/9$ has none. The good way to find $5/9$ is $\boldsymbol{b}^{\mathrm T}\boldsymbol{a}/\boldsymbol{a}^{\mathrm T}\boldsymbol{a}$.

## 5. The projection matrix for a line

Put the number $\widehat{x}$ on the right side of $\boldsymbol{a}$. Then you see which matrix multiplies $\boldsymbol{b}$:

$$\boldsymbol{p} = \boldsymbol{a}\widehat{x} = \boldsymbol{a}\frac{\boldsymbol{a}^{\mathrm T}\boldsymbol{b}}{\boldsymbol{a}^{\mathrm T}\boldsymbol{a}} = P\boldsymbol{b} \quad\text{when}\quad \boxed{P = \frac{\boldsymbol{a}\boldsymbol{a}^{\mathrm T}}{\boldsymbol{a}^{\mathrm T}\boldsymbol{a}}}$$

- $P$ is a column times a row. The column is $\boldsymbol{a}$. The row is $\boldsymbol{a}^{\mathrm T}$.
- We divide by the number $\boldsymbol{a}^{\mathrm T}\boldsymbol{a}$.
- $P$ is $m$ by $m$, but its **rank is one**.
- We project onto a one-dimensional subspace. That subspace is the column space of $P$.

### Example 2

Find the projection matrix $P = \dfrac{\boldsymbol{a}\boldsymbol{a}^{\mathrm T}}{\boldsymbol{a}^{\mathrm T}\boldsymbol{a}}$ onto the line through $\boldsymbol{a} = (1,2,2)$.

**Solution.** Multiply the column $\boldsymbol{a}$ by the row $\boldsymbol{a}^{\mathrm T}$. Divide by $\boldsymbol{a}^{\mathrm T}\boldsymbol{a} = 9$.

$$P = \frac{\boldsymbol{a}\boldsymbol{a}^{\mathrm T}}{\boldsymbol{a}^{\mathrm T}\boldsymbol{a}} = \frac19\begin{bmatrix} 1\\2\\2 \end{bmatrix}\begin{bmatrix} 1&2&2 \end{bmatrix} = \frac19\begin{bmatrix} 1&2&2\\2&4&4\\2&4&4 \end{bmatrix}.$$

This matrix projects any vector $\boldsymbol{b}$ onto $\boldsymbol{a}$. Check with $\boldsymbol{b} = (1,1,1)$ from Example 1:

$$\boldsymbol{p} = P\boldsymbol{b} = \frac19\begin{bmatrix} 1&2&2\\2&4&4\\2&4&4 \end{bmatrix}\begin{bmatrix} 1\\1\\1 \end{bmatrix} = \frac19\begin{bmatrix} 5\\10\\10 \end{bmatrix}.$$

This answer is correct.

### Properties of a projection matrix (idempotent matrices)

- If you double $\boldsymbol{a}$, the matrix $P$ stays the same. It still projects onto the same line.
- If you square $P$, you get $P$ again. **Projecting a second time does not change anything.** So $P^2 = P$.
- A matrix with $P^2 = P$ is called **idempotent**.
- The diagonal entries of $P$ add up to $\tfrac19(1+4+4) = 1$. This sum is the trace. It equals the rank.
- The matrix $I - P$ is also a projection. It gives the other side $\boldsymbol{e}$ of the triangle, the part of $\boldsymbol{b}$ that is perpendicular to the line.
- We have $(I-P)\boldsymbol{b} = \boldsymbol{b} - \boldsymbol{p} = \boldsymbol{e}$. This $\boldsymbol{e}$ lies in the left nullspace.
- **When $P$ projects onto one subspace, $I - P$ projects onto the perpendicular subspace.** Here $I - P$ projects onto the plane perpendicular to $\boldsymbol{a}$.

## 6. Projection onto a subspace

Start with $n$ independent vectors $\boldsymbol{a}_1,\dots,\boldsymbol{a}_n$ in $\mathbf{R}^m$.

**Problem.** Find the combination $\boldsymbol{p} = \widehat{x}_1\boldsymbol{a}_1 + \dots + \widehat{x}_n\boldsymbol{a}_n$ that is closest to a given vector $\boldsymbol{b}$.

- With $n = 1$, this is projection onto a line. The line is the column space of $A$. $A$ has one column.
- In general, $A$ has $n$ columns $\boldsymbol{a}_1,\dots,\boldsymbol{a}_n$.
- The combinations are the vectors $A\boldsymbol{x}$ in the column space.
- We want the best choice $\widehat{\boldsymbol{x}}$. The hat shows the best choice.
- For $n = 1$, the best choice is $\boldsymbol{a}^{\mathrm T}\boldsymbol{b}/\boldsymbol{a}^{\mathrm T}\boldsymbol{a}$. For $n > 1$, we must find it now.

We use the same three steps: find the vector $\widehat{\boldsymbol{x}}$, find the projection $\boldsymbol{p} = A\widehat{\boldsymbol{x}}$, find the matrix $P$.

**The key is geometry.** The dotted line in Figure 4.5 goes from $\boldsymbol{b}$ to the nearest point $A\widehat{\boldsymbol{x}}$ in the subspace. This error vector $\boldsymbol{b} - A\widehat{\boldsymbol{x}}$ is perpendicular to the subspace.

The error makes a right angle with all the vectors $\boldsymbol{a}_1,\dots,\boldsymbol{a}_n$. These $n$ right angles give $n$ equations:

$$\begin{aligned}\boldsymbol{a}_1^{\mathrm T}(\boldsymbol{b}-A\widehat{\boldsymbol{x}}) &= 0\\ &\ \,\vdots\\ \boldsymbol{a}_n^{\mathrm T}(\boldsymbol{b}-A\widehat{\boldsymbol{x}}) &= 0\end{aligned}\qquad\text{or}\qquad\begin{bmatrix} -\boldsymbol{a}_1^{\mathrm T}-\\ \vdots\\ -\boldsymbol{a}_n^{\mathrm T}- \end{bmatrix}(\boldsymbol{b}-A\widehat{\boldsymbol{x}}) = \begin{bmatrix} 0\\ \vdots\\ 0 \end{bmatrix}. \tag{4}$$

The matrix with these rows $\boldsymbol{a}_i^{\mathrm T}$ is $A^{\mathrm T}$. So the $n$ equations are exactly $A^{\mathrm T}(\boldsymbol{b} - A\widehat{\boldsymbol{x}}) = \boldsymbol{0}$.

This is the famous form $A^{\mathrm T}A\widehat{\boldsymbol{x}} = A^{\mathrm T}\boldsymbol{b}$. It is called the **normal equation**.

### The three key equations

**The combination $\boldsymbol{p} = \widehat{x}_1\boldsymbol{a}_1 + \dots + \widehat{x}_n\boldsymbol{a}_n = A\widehat{\boldsymbol{x}}$ that is closest to $\boldsymbol{b}$ comes from**

$$A^{\mathrm T}(\boldsymbol{b} - A\widehat{\boldsymbol{x}}) = \boldsymbol{0} \quad\text{or}\quad \boxed{A^{\mathrm T}A\widehat{\boldsymbol{x}} = A^{\mathrm T}\boldsymbol{b}} \tag{5}$$

The matrix $A^{\mathrm T}A$ is symmetric and $n$ by $n$. It is invertible if the $\boldsymbol{a}$'s are independent. The solution is $\widehat{\boldsymbol{x}} = (A^{\mathrm T}A)^{-1}A^{\mathrm T}\boldsymbol{b}$. The projection of $\boldsymbol{b}$ onto the subspace is $\boldsymbol{p}$:

$$\boxed{\boldsymbol{p} = A\widehat{\boldsymbol{x}} = A(A^{\mathrm T}A)^{-1}A^{\mathrm T}\boldsymbol{b}} \tag{6}$$

This formula shows the $m$ by $m$ projection matrix that gives $\boldsymbol{p} = P\boldsymbol{b}$:

$$\boxed{P = A(A^{\mathrm T}A)^{-1}A^{\mathrm T}} \tag{7}$$

**Compare with a line ($n = 1$).** When $A$ has only one column $\boldsymbol{a}$:

$$\widehat{x} = \frac{\boldsymbol{a}^{\mathrm T}\boldsymbol{b}}{\boldsymbol{a}^{\mathrm T}\boldsymbol{a}}, \qquad \boldsymbol{p} = \boldsymbol{a}\frac{\boldsymbol{a}^{\mathrm T}\boldsymbol{b}}{\boldsymbol{a}^{\mathrm T}\boldsymbol{a}}, \qquad P = \frac{\boldsymbol{a}\boldsymbol{a}^{\mathrm T}}{\boldsymbol{a}^{\mathrm T}\boldsymbol{a}}.$$

- These formulas are identical to (5), (6) and (7).
- The number $\boldsymbol{a}^{\mathrm T}\boldsymbol{a}$ becomes the matrix $A^{\mathrm T}A$.
- When it is a number, we divide by it. When it is a matrix, we invert it.
- The new formulas contain $(A^{\mathrm T}A)^{-1}$ instead of $1/\boldsymbol{a}^{\mathrm T}\boldsymbol{a}$.
- The independence of the columns $\boldsymbol{a}_1,\dots,\boldsymbol{a}_n$ guarantees that this inverse exists.

### The left nullspace view

The key step was $A^{\mathrm T}(\boldsymbol{b}-A\widehat{\boldsymbol{x}}) = \boldsymbol{0}$. We used geometry, because $\boldsymbol{e}$ is perpendicular to all the $\boldsymbol{a}$'s. Linear algebra gives the same equation quickly:

1. Our subspace is the column space of $A$.
2. The error vector $\boldsymbol{b} - A\widehat{\boldsymbol{x}}$ is perpendicular to that column space.
3. So $\boldsymbol{b} - A\widehat{\boldsymbol{x}}$ is in the nullspace of $A^{\mathrm T}$. This means $A^{\mathrm T}(\boldsymbol{b}-A\widehat{\boldsymbol{x}}) = \boldsymbol{0}$.

The left nullspace is important in projections. The nullspace of $A^{\mathrm T}$ contains the error vector $\boldsymbol{e} = \boldsymbol{b} - A\widehat{\boldsymbol{x}}$.

The vector $\boldsymbol{b}$ splits into the projection $\boldsymbol{p}$ and the error $\boldsymbol{e} = \boldsymbol{b}-\boldsymbol{p}$. Projection makes a right triangle with sides $\boldsymbol{p}$, $\boldsymbol{e}$ and $\boldsymbol{b}$ (Figure 4.5).

### Example 3

If $A = \begin{bmatrix} 1&0\\1&1\\1&2 \end{bmatrix}$ and $\boldsymbol{b} = \begin{bmatrix} 6\\0\\0 \end{bmatrix}$, find $\widehat{\boldsymbol{x}}$, $\boldsymbol{p}$ and $P$.

**Solution.** Compute the square matrix $A^{\mathrm T}A$ and the vector $A^{\mathrm T}\boldsymbol{b}$:

$$A^{\mathrm T}A = \begin{bmatrix} 3&3\\3&5 \end{bmatrix}, \qquad A^{\mathrm T}\boldsymbol{b} = \begin{bmatrix} 6\\0 \end{bmatrix}.$$

Solve the normal equation $A^{\mathrm T}A\widehat{\boldsymbol{x}} = A^{\mathrm T}\boldsymbol{b}$:

$$\begin{bmatrix} 3&3\\3&5 \end{bmatrix}\begin{bmatrix} \widehat{x}_1\\\widehat{x}_2 \end{bmatrix} = \begin{bmatrix} 6\\0 \end{bmatrix} \quad\text{gives}\quad \widehat{\boldsymbol{x}} = \begin{bmatrix} 5\\-3 \end{bmatrix}. \tag{8}$$

The combination $\boldsymbol{p} = A\widehat{\boldsymbol{x}}$ is the projection of $\boldsymbol{b}$ onto the column space of $A$:

$$\boldsymbol{p} = 5\begin{bmatrix} 1\\1\\1 \end{bmatrix} - 3\begin{bmatrix} 0\\1\\2 \end{bmatrix} = \begin{bmatrix} 5\\2\\-1 \end{bmatrix}, \qquad \boldsymbol{e} = \boldsymbol{b}-\boldsymbol{p} = \begin{bmatrix} 1\\-2\\1 \end{bmatrix}. \tag{9}$$

Two checks:

1. The error $\boldsymbol{e} = (1,-2,1)$ is perpendicular to both columns $(1,1,1)$ and $(0,1,2)$.
2. The matrix $P$ times $\boldsymbol{b} = (6,0,0)$ gives $\boldsymbol{p} = (5,2,-1)$ (see below).

To find $\boldsymbol{p} = P\boldsymbol{b}$ for every $\boldsymbol{b}$, compute $P = A(A^{\mathrm T}A)^{-1}A^{\mathrm T}$. The determinant of $A^{\mathrm T}A$ is $15 - 9 = 6$. So the inverse is easy. Multiply $A$ by $(A^{\mathrm T}A)^{-1}$ and then by $A^{\mathrm T}$:

$$(A^{\mathrm T}A)^{-1} = \frac16\begin{bmatrix} 5&-3\\-3&3 \end{bmatrix} \quad\text{and}\quad P = \frac16\begin{bmatrix} 5&2&-1\\2&2&2\\-1&2&5 \end{bmatrix}. \tag{10}$$

We must have $P^2 = P$. A second projection does not change the first projection.

### Warning: do not split the inverse

The matrix $P = A(A^{\mathrm T}A)^{-1}A^{\mathrm T}$ is deceptive. You might split $(A^{\mathrm T}A)^{-1}$ into $A^{-1}$ times $(A^{\mathrm T})^{-1}$. If you make that mistake and put it into $P$, everything cancels and you get $P = I$, the identity. This is wrong.

**The matrix $A$ is rectangular. It has no inverse matrix.** We cannot split $(A^{\mathrm T}A)^{-1}$ into $A^{-1}$ times $(A^{\mathrm T})^{-1}$, because $A^{-1}$ does not exist.

## 7. When is $A^{\mathrm T}A$ invertible?

A problem with a rectangular matrix almost always leads to $A^{\mathrm T}A$. This fact is very important.

> **$A^{\mathrm T}A$ is invertible if and only if $A$ has linearly independent columns.**

**Proof.** $A^{\mathrm T}A$ is a square matrix ($n$ by $n$). We show that **$A^{\mathrm T}A$ has the same nullspace as $A$**.

*Step 1.* Let $A$ be any matrix. Let $\boldsymbol{x}$ be in its nullspace. Then $A\boldsymbol{x} = \boldsymbol{0}$. Multiply by $A^{\mathrm T}$. This gives $A^{\mathrm T}A\boldsymbol{x} = \boldsymbol{0}$. So $\boldsymbol{x}$ is also in the nullspace of $A^{\mathrm T}A$.

*Step 2.* Now start with the nullspace of $A^{\mathrm T}A$. From $A^{\mathrm T}A\boldsymbol{x} = \boldsymbol{0}$, we must prove $A\boldsymbol{x} = \boldsymbol{0}$. We cannot multiply by $(A^{\mathrm T})^{-1}$, because it may not exist. Instead, multiply by $\boldsymbol{x}^{\mathrm T}$:

$$\boldsymbol{x}^{\mathrm T}A^{\mathrm T}A\boldsymbol{x} = 0 \quad\text{or}\quad (A\boldsymbol{x})^{\mathrm T}(A\boldsymbol{x}) = 0 \quad\text{or}\quad \|A\boldsymbol{x}\|^2 = 0.$$

This says: if $A^{\mathrm T}A\boldsymbol{x} = \boldsymbol{0}$, then $A\boldsymbol{x}$ has length zero. Therefore $A\boldsymbol{x} = \boldsymbol{0}$.

*Conclusion.* Every vector in one nullspace is in the other nullspace. If $A^{\mathrm T}A$ has dependent columns, so has $A$. If $A^{\mathrm T}A$ has independent columns, so has $A$. When the columns of $A$ are independent, the nullspace contains only the zero vector. Then $A^{\mathrm T}A$, with the same nullspace, is invertible. $\blacksquare$

**When $A$ has independent columns, $A^{\mathrm T}A$ is square, symmetric and invertible.**

- $A^{\mathrm T}A$ is $n$ by $n$. ($A$ is $m$ by $n$.)
- $A^{\mathrm T}A$ is symmetric, because its transpose is $A^{\mathrm T}(A^{\mathrm T})^{\mathrm T}$, which equals $A^{\mathrm T}A$.

Compare dependent and independent columns:

$$\underbrace{\begin{bmatrix} 1&1&0\\2&2&0 \end{bmatrix}\begin{bmatrix} 1&2\\1&2\\0&0 \end{bmatrix} = \begin{bmatrix} 2&4\\4&8 \end{bmatrix}}_{A^{\mathrm T}\ \ A\ \ =\ \ A^{\mathrm T}A\ \ (\text{dependent: singular})} \qquad \underbrace{\begin{bmatrix} 1&1&0\\2&2&1 \end{bmatrix}\begin{bmatrix} 1&2\\1&2\\0&1 \end{bmatrix} = \begin{bmatrix} 2&4\\4&9 \end{bmatrix}}_{A^{\mathrm T}\ \ A\ \ =\ \ A^{\mathrm T}A\ \ (\text{independent: invertible})}$$

## 8. Very brief summary

To find the projection $\boldsymbol{p} = \widehat{x}_1\boldsymbol{a}_1 + \dots + \widehat{x}_n\boldsymbol{a}_n$, solve $A^{\mathrm T}A\widehat{\boldsymbol{x}} = A^{\mathrm T}\boldsymbol{b}$.

- This gives $\widehat{\boldsymbol{x}}$.
- The projection is $A\widehat{\boldsymbol{x}}$.
- The error is $\boldsymbol{e} = \boldsymbol{b}-\boldsymbol{p} = \boldsymbol{b} - A\widehat{\boldsymbol{x}}$.
- The projection matrix $P = A(A^{\mathrm T}A)^{-1}A^{\mathrm T}$ gives $\boldsymbol{p} = P\boldsymbol{b}$.
- This matrix satisfies $P^2 = P$.
- **The distance from $\boldsymbol{b}$ to the subspace is $\|\boldsymbol{e}\|$.**

## 9. Review of the key ideas

1. The projection of $\boldsymbol{b}$ onto the line through $\boldsymbol{a}$ is $\boldsymbol{p} = \boldsymbol{a}\widehat{x} = \boldsymbol{a}(\boldsymbol{a}^{\mathrm T}\boldsymbol{b}/\boldsymbol{a}^{\mathrm T}\boldsymbol{a})$.
2. The rank one projection matrix $P = \boldsymbol{a}\boldsymbol{a}^{\mathrm T}/\boldsymbol{a}^{\mathrm T}\boldsymbol{a}$ multiplies $\boldsymbol{b}$ to give $\boldsymbol{p}$.
3. Projecting $\boldsymbol{b}$ onto a subspace leaves $\boldsymbol{e} = \boldsymbol{b}-\boldsymbol{p}$ perpendicular to the subspace.
4. When $A$ has full rank $n$, the equation $A^{\mathrm T}A\widehat{\boldsymbol{x}} = A^{\mathrm T}\boldsymbol{b}$ leads to $\widehat{\boldsymbol{x}}$ and $\boldsymbol{p} = A\widehat{\boldsymbol{x}}$.
5. The projection matrix $P = A(A^{\mathrm T}A)^{-1}A^{\mathrm T}$ has $P^{\mathrm T} = P$ and $P^2 = P$.

## 10. Worked examples

### 4.2 A

**Problem.** Project $\boldsymbol{b} = (3,4,4)$ onto the line through $\boldsymbol{a} = (2,2,1)$. Then project onto the plane that also contains $\boldsymbol{a}^* = (1,0,0)$. Check that the first error vector $\boldsymbol{b}-\boldsymbol{p}$ is perpendicular to $\boldsymbol{a}$. Check that the second error vector $\boldsymbol{e}^* = \boldsymbol{b}-\boldsymbol{p}^*$ is also perpendicular to $\boldsymbol{a}^*$. Find the 3 by 3 projection matrix $P$ onto that plane of $\boldsymbol{a}$ and $\boldsymbol{a}^*$. Find a vector whose projection onto the plane is the zero vector.

**Solution.**

*Onto a line.* The projection of $\boldsymbol{b} = (3,4,4)$ onto the line through $\boldsymbol{a} = (2,2,1)$ is $\boldsymbol{p} = 2\boldsymbol{a}$:

$$\boldsymbol{p} = \frac{\boldsymbol{a}^{\mathrm T}\boldsymbol{b}}{\boldsymbol{a}^{\mathrm T}\boldsymbol{a}}\boldsymbol{a} = \frac{18}{9}(2,2,1) = (4,4,2).$$

The error vector is $\boldsymbol{e} = \boldsymbol{b}-\boldsymbol{p} = (-1,0,2)$. It is perpendicular to $\boldsymbol{a}$. So $\boldsymbol{p}$ is correct.

*Onto a plane.* The plane of $\boldsymbol{a} = (2,2,1)$ and $\boldsymbol{a}^* = (1,0,0)$ is the column space of $A = [\boldsymbol{a}\ \boldsymbol{a}^*]$:

$$A = \begin{bmatrix} 2&1\\2&0\\1&0 \end{bmatrix}, \quad A^{\mathrm T}A = \begin{bmatrix} 9&2\\2&1 \end{bmatrix}, \quad (A^{\mathrm T}A)^{-1} = \frac15\begin{bmatrix} 1&-2\\-2&9 \end{bmatrix}, \quad P = \begin{bmatrix} 1&0&0\\0&.8&.4\\0&.4&.2 \end{bmatrix}.$$

Then $\boldsymbol{p}^* = P\boldsymbol{b} = (3,\,4.8,\,2.4)$. The error is $\boldsymbol{e}^* = \boldsymbol{b}-\boldsymbol{p}^* = (0,\,-.8,\,1.6)$. It is perpendicular to $\boldsymbol{a}$ and $\boldsymbol{a}^*$.

This $\boldsymbol{e}^*$ is in the nullspace of $P$. Its projection is zero. Note that $P^2 = P$.

### 4.2 B

**Problem.** You measure a pulse. At $x = 70$ it is 70 beats per minute. At $x = 80$ it is 80. At $x = 120$ it is 120. These three equations $A\boldsymbol{x} = \boldsymbol{b}$ in one unknown have $A^{\mathrm T} = [1\ 1\ 1]$ and $\boldsymbol{b} = (70,80,120)$. The best $\widehat{x}$ is the ______ of $70, 80, 120$. Use calculus and projection:

1. Minimize $E = (x-70)^2 + (x-80)^2 + (x-120)^2$ by solving $dE/dx = 0$.
2. Project $\boldsymbol{b} = (70,80,120)$ onto $\boldsymbol{a} = (1,1,1)$ to find $\widehat{x} = \boldsymbol{a}^{\mathrm T}\boldsymbol{b}/\boldsymbol{a}^{\mathrm T}\boldsymbol{a}$.

**Solution.** The closest horizontal line to the heights 70, 80, 120 is the **average** $\widehat{x} = 90$.

$$\frac{dE}{dx} = 2(x-70) + 2(x-80) + 2(x-120) = 0 \quad\text{gives}\quad \widehat{x} = \frac{70+80+120}{3} = 90.$$

$$\text{Projection: } \widehat{x} = \frac{\boldsymbol{a}^{\mathrm T}\boldsymbol{b}}{\boldsymbol{a}^{\mathrm T}\boldsymbol{a}} = \frac{(1,1,1)^{\mathrm T}(70,80,120)}{(1,1,1)^{\mathrm T}(1,1,1)} = \frac{70+80+120}{3} = 90.$$

### 4.2 C

**Problem.** In **recursive** least squares, a fourth measurement $130$ changes $\widehat{x}_{\text{old}}$ to $\widehat{x}_{\text{new}}$. Compute $\widehat{x}_{\text{new}}$ and verify the update formula $\widehat{x}_{\text{new}} = \widehat{x}_{\text{old}} + \tfrac14(130 - \widehat{x}_{\text{old}})$.

Going from 999 to 1000 measurements, $\widehat{x}_{\text{new}} = \widehat{x}_{\text{old}} + \tfrac1{1000}(b_{1000} - \widehat{x}_{\text{old}})$. This needs only $\widehat{x}_{\text{old}}$ and the latest value $b_{1000}$. We do not have to average all 1000 numbers.

**Solution.** The new measurement $b_4 = 130$ adds a fourth equation. Then $\widehat{x}$ is updated to $100$. You can average $b_1,b_2,b_3,b_4$. Or you can combine the average of $b_1,b_2,b_3$ with $b_4$:

$$\frac{70+80+120+130}{4} = 100 \quad\text{is also}\quad \widehat{x}_{\text{old}} + \tfrac14(b_4 - \widehat{x}_{\text{old}}) = 90 + \tfrac14(40).$$

The update from 999 to 1000 measurements shows the "gain matrix" $\tfrac1{1000}$ in a **Kalman filter**. The gain matrix multiplies the prediction error $b_{\text{new}} - \widehat{x}_{\text{old}}$. Notice that $\tfrac1{1000} = \tfrac1{999} - \tfrac1{999000}$:

$$\widehat{x}_{\text{new}} = \frac{b_1+\dots+b_{1000}}{1000} = \frac{b_1+\dots+b_{999}}{999} + \frac1{1000}\left(b_{1000} - \frac{b_1+\dots+b_{999}}{999}\right).$$

## 11. Problem Set 4.2

### Questions 1–9: projections onto lines. Also errors $\boldsymbol{e} = \boldsymbol{b}-\boldsymbol{p}$ and matrices $P$.

**1.** Project the vector $\boldsymbol{b}$ onto the line through $\boldsymbol{a}$. Check that $\boldsymbol{e}$ is perpendicular to $\boldsymbol{a}$:

- **(a)** $\boldsymbol{b} = \begin{bmatrix} 1\\2\\2 \end{bmatrix}$ and $\boldsymbol{a} = \begin{bmatrix} 1\\1\\1 \end{bmatrix}$.
- **(b)** $\boldsymbol{b} = \begin{bmatrix} 1\\3\\1 \end{bmatrix}$ and $\boldsymbol{a} = \begin{bmatrix} -1\\-3\\-1 \end{bmatrix}$.

**2.** Draw the projection of $\boldsymbol{b}$ onto $\boldsymbol{a}$. Also compute it from $\boldsymbol{p} = \widehat{x}\boldsymbol{a}$:

- **(a)** $\boldsymbol{b} = \begin{bmatrix} \cos\theta\\\sin\theta \end{bmatrix}$ and $\boldsymbol{a} = \begin{bmatrix} 1\\0 \end{bmatrix}$.
- **(b)** $\boldsymbol{b} = \begin{bmatrix} 1\\1 \end{bmatrix}$ and $\boldsymbol{a} = \begin{bmatrix} 1\\-1 \end{bmatrix}$.

**3.** In Problem 1, find the projection matrix $P = \boldsymbol{a}\boldsymbol{a}^{\mathrm T}/\boldsymbol{a}^{\mathrm T}\boldsymbol{a}$ onto the line through each vector $\boldsymbol{a}$. Verify in both cases that $P^2 = P$. Multiply $P\boldsymbol{b}$ in each case to compute the projection $\boldsymbol{p}$.

**4.** Construct the projection matrices $P_1$ and $P_2$ onto the lines through the $\boldsymbol{a}$'s in Problem 3. Is it true that $(P_1+P_2)^2 = P_1+P_2$? This *would* be true if $P_1P_2 = 0$.

**5.** Compute the projection matrices $\boldsymbol{a}\boldsymbol{a}^{\mathrm T}/\boldsymbol{a}^{\mathrm T}\boldsymbol{a}$ onto the lines through $\boldsymbol{a}_1 = (-1,2,2)$ and $\boldsymbol{a}_2 = (2,2,-1)$. Multiply those projection matrices and explain why their product $P_1P_2$ is what it is.

**6.** Project $\boldsymbol{b} = (1,0,0)$ onto the lines through $\boldsymbol{a}_1$ and $\boldsymbol{a}_2$ in Problem 5. Also project onto $\boldsymbol{a}_3 = (2,-1,2)$. Add up the three projections $\boldsymbol{p}_1+\boldsymbol{p}_2+\boldsymbol{p}_3$.

**7.** Continuing Problems 5–6, find the projection matrix $P_3$ onto $\boldsymbol{a}_3 = (2,-1,2)$. Verify that $P_1+P_2+P_3 = I$. The basis $\boldsymbol{a}_1,\boldsymbol{a}_2,\boldsymbol{a}_3$ is orthogonal.

> **Figure for Questions 5–7.** Three mutually perpendicular vectors $\boldsymbol{a}_1 = (-1,2,2)$, $\boldsymbol{a}_2 = (2,2,-1)$ and $\boldsymbol{a}_3 = (2,-1,2)$ drawn from the origin.

**8.** Project the vector $\boldsymbol{b} = (1,1)$ onto the lines through $\boldsymbol{a}_1 = (1,0)$ and $\boldsymbol{a}_2 = (1,2)$. Draw the projections $\boldsymbol{p}_1$ and $\boldsymbol{p}_2$ and add $\boldsymbol{p}_1+\boldsymbol{p}_2$. The projections do not add to $\boldsymbol{b}$, because the $\boldsymbol{a}$'s are not orthogonal.

**9.** In Problem 8, the projection of $\boldsymbol{b}$ onto the *plane* of $\boldsymbol{a}_1$ and $\boldsymbol{a}_2$ will equal $\boldsymbol{b}$. Find $P = A(A^{\mathrm T}A)^{-1}A^{\mathrm T}$ for $A = [\boldsymbol{a}_1\ \boldsymbol{a}_2] = \begin{bmatrix} 1&1\\0&2 \end{bmatrix}$.

**10.** Project $\boldsymbol{a}_1 = (1,0)$ onto $\boldsymbol{a}_2 = (1,2)$. Then project the result back onto $\boldsymbol{a}_1$. Draw these projections and multiply the projection matrices $P_1P_2$. Is this a projection?

> **Figure for Questions 8–10.** The vectors $\boldsymbol{a}_1 = (1,0)$, $\boldsymbol{a}_2 = (1,2)$ and $\boldsymbol{b} = (1,1)$. The figure shows $P_2\boldsymbol{a}_1$ on the line of $\boldsymbol{a}_2$ and $P_1P_2\boldsymbol{a}_1$ on the line of $\boldsymbol{a}_1$.

### Questions 11–20: projections and projection matrices onto subspaces.

**11.** Project $\boldsymbol{b}$ onto the column space of $A$ by solving $A^{\mathrm T}A\widehat{\boldsymbol{x}} = A^{\mathrm T}\boldsymbol{b}$ and $\boldsymbol{p} = A\widehat{\boldsymbol{x}}$:

- **(a)** $A = \begin{bmatrix} 1&1\\0&1\\0&0 \end{bmatrix}$ and $\boldsymbol{b} = \begin{bmatrix} 2\\3\\4 \end{bmatrix}$.
- **(b)** $A = \begin{bmatrix} 1&1\\1&1\\0&1 \end{bmatrix}$ and $\boldsymbol{b} = \begin{bmatrix} 4\\4\\6 \end{bmatrix}$.

Find $\boldsymbol{e} = \boldsymbol{b}-\boldsymbol{p}$. It should be perpendicular to the columns of $A$.

**12.** Compute the projection matrices $P_1$ and $P_2$ onto the column spaces in Problem 11. Verify that $P_1\boldsymbol{b}$ gives the first projection $\boldsymbol{p}_1$. Also verify $P_2^2 = P_2$.

**13.** (Quick and Recommended) Suppose $A$ is the 4 by 4 identity matrix with its last column removed. $A$ is 4 by 3. Project $\boldsymbol{b} = (1,2,3,4)$ onto the column space of $A$. What shape is the projection matrix $P$ and what is $P$?

**14.** Suppose $\boldsymbol{b}$ equals 2 times the first column of $A$. What is the projection of $\boldsymbol{b}$ onto the column space of $A$? Is $P = I$ for sure in this case? Compute $\boldsymbol{p}$ and $P$ when $\boldsymbol{b} = (0,2,4)$ and the columns of $A$ are $(0,1,2)$ and $(1,2,0)$.

**15.** If $A$ is doubled, then $P = 2A(4A^{\mathrm T}A)^{-1}2A^{\mathrm T}$. This is the same as $A(A^{\mathrm T}A)^{-1}A^{\mathrm T}$. The column space of $2A$ is the same as ______. Is $\widehat{\boldsymbol{x}}$ the same for $A$ and $2A$?

**16.** What linear combination of $(1,2,-1)$ and $(1,0,1)$ is closest to $\boldsymbol{b} = (2,1,1)$?

**17.** (Important) If $P^2 = P$, show that $(I-P)^2 = I-P$. When $P$ projects onto the column space of $A$, $I-P$ projects onto the ______.

**18.**

- **(a)** If $P$ is the 2 by 2 projection matrix onto the line through $(1,1)$, then $I-P$ is the projection matrix onto ______.
- **(b)** If $P$ is the 3 by 3 projection matrix onto the line through $(1,1,1)$, then $I-P$ is the projection matrix onto ______.

**19.** To find the projection matrix onto the plane $x - y - 2z = 0$, choose two vectors in that plane and make them the columns of $A$. The plane should be the column space. Then compute $P = A(A^{\mathrm T}A)^{-1}A^{\mathrm T}$.

**20.** To find the projection matrix $P$ onto the same plane $x - y - 2z = 0$, write down a vector $\boldsymbol{e}$ that is perpendicular to that plane. Compute the projection $Q = \boldsymbol{e}\boldsymbol{e}^{\mathrm T}/\boldsymbol{e}^{\mathrm T}\boldsymbol{e}$ and then $P = I - Q$.

### Questions 21–26: show that projection matrices satisfy $P^2 = P$ and $P^{\mathrm T} = P$.

**21.** Multiply the matrix $P = A(A^{\mathrm T}A)^{-1}A^{\mathrm T}$ by itself. Cancel to prove that $P^2 = P$. Explain why $P(P\boldsymbol{b})$ always equals $P\boldsymbol{b}$: the vector $P\boldsymbol{b}$ is in the column space, so its projection is ______.

**22.** Prove that $P = A(A^{\mathrm T}A)^{-1}A^{\mathrm T}$ is symmetric by computing $P^{\mathrm T}$. Remember that the inverse of a symmetric matrix is symmetric.

**23.** If $A$ is square and invertible, the warning against splitting $(A^{\mathrm T}A)^{-1}$ does not apply. It is true that $AA^{-1}(A^{\mathrm T})^{-1}A^{\mathrm T} = I$. When $A$ is invertible, why is $P = I$? What is the error $\boldsymbol{e}$?

**24.** The nullspace of $A^{\mathrm T}$ is ______ to the column space $C(A)$. So if $A^{\mathrm T}\boldsymbol{b} = \boldsymbol{0}$, the projection of $\boldsymbol{b}$ onto $C(A)$ should be $\boldsymbol{p} = $ ______. Check that $P = A(A^{\mathrm T}A)^{-1}A^{\mathrm T}$ gives this answer.

**25.** The projection matrix $P$ onto an $n$-dimensional subspace has rank $r = n$. *Reason:* The projections $P\boldsymbol{b}$ fill the subspace $S$. So $S$ is the ______ of $P$.

**26.** If an $m$ by $m$ matrix has $A^2 = A$ and its rank is $m$, prove that $A = I$.

**27.** The important fact that ends the section is this: **If $A^{\mathrm T}A\boldsymbol{x} = \boldsymbol{0}$ then $A\boldsymbol{x} = \boldsymbol{0}$.** *New proof:* The vector $A\boldsymbol{x}$ is in the nullspace of ______. $A\boldsymbol{x}$ is always in the column space of ______. To be in both of those perpendicular spaces, $A\boldsymbol{x}$ must be zero.

**28.** Use $P^{\mathrm T} = P$ and $P^2 = P$ to prove that the length squared of column 2 of $P$ always equals the diagonal entry $P_{22}$. This number is $\tfrac26 = \tfrac4{36}+\tfrac4{36}+\tfrac4{36}$ for

$$P = \frac16\begin{bmatrix} 5&2&-1\\2&2&2\\-1&2&5 \end{bmatrix}.$$

**29.** If $B$ has rank $m$ (full row rank, independent rows), show that $BB^{\mathrm T}$ is invertible.

### Challenge Problems

**30.**

- **(a)** Find the projection matrix $P_C$ onto the column space of $A$ (after looking closely at the matrix!): $A = \begin{bmatrix} 3&6&6\\4&8&8 \end{bmatrix}$.
- **(b)** Find the 3 by 3 projection matrix $P_R$ onto the row space of $A$. Multiply $B = P_CAP_R$. Your answer $B$ should be a little surprising. Can you explain it?

**31.** In $\mathbf{R}^m$, suppose I give you $\boldsymbol{b}$ and $\boldsymbol{p}$, and $\boldsymbol{p}$ is a combination of $\boldsymbol{a}_1,\dots,\boldsymbol{a}_n$. How would you test if $\boldsymbol{p}$ is the projection of $\boldsymbol{b}$ onto the subspace spanned by the $\boldsymbol{a}$'s?

**32.** Suppose $P_1$ is the projection matrix onto the 1-dimensional subspace spanned by the first column of $A$. Suppose $P_2$ is the projection matrix onto the 2-dimensional column space of $A$. After thinking a little, compute the product $P_2P_1$.

$$A = \begin{bmatrix} 1&0\\2&1\\0&1 \end{bmatrix}.$$

**33.** $P_1$ and $P_2$ are projections onto subspaces $S$ and $T$. What is the requirement on those subspaces to have $P_1P_2 = P_2P_1$?

**34.** **If $A$ has $r$ independent columns and $B$ has $r$ independent rows, $AB$ is invertible.**

*Proof.* When $A$ is $m$ by $r$ with independent columns, we know that $A^{\mathrm T}A$ is invertible. If $B$ is $r$ by $n$ with independent rows, show that $BB^{\mathrm T}$ is invertible. (Take $A = B^{\mathrm T}$.)

*Now show that $AB$ has rank $r$.* Hint: Why does $A^{\mathrm T}ABB^{\mathrm T}$ have rank $r$? That matrix multiplication by $A^{\mathrm T}$ and $B^{\mathrm T}$ cannot increase the rank of $AB$, by Problem 3.6:26.

---

## 12. GATE quick sheet: Orthogonal projections and idempotent matrices

This section is a revision aid. It is not from the book pages. It collects the facts that GATE DA asks most (2024 Q.49, 2025 Q.50, 2026 Q.52, 2026 Q.65).

| Fact | Statement |
|---|---|
| Idempotent matrix | $P^2 = P$. |
| Orthogonal projection matrix | $P^2 = P$ and $P^{\mathrm T} = P$. |
| Eigenvalues of $P$ | Only $0$ and $1$. |
| Rank and trace | $\operatorname{rank}(P) = \operatorname{trace}(P)$. |
| $I - P$ | Also a projection. It projects onto the orthogonal complement. |
| Column space of $P$ | The subspace you project onto. $P\boldsymbol{v} = \boldsymbol{v}$ for each $\boldsymbol{v}$ in it. |
| Nullspace of $P$ | The orthogonal complement of the column space (when $P$ is symmetric). |
| Line projection | $P = \boldsymbol{a}\boldsymbol{a}^{\mathrm T}/\boldsymbol{a}^{\mathrm T}\boldsymbol{a}$ (rank 1). |
| Subspace projection | $P = A(A^{\mathrm T}A)^{-1}A^{\mathrm T}$ (columns of $A$ independent). |
| Orthonormal columns $Q$ | $P = QQ^{\mathrm T}$. |
| Distance to subspace | $\|\boldsymbol{b} - P\boldsymbol{b}\|$. |

**Why the eigenvalues are 0 or 1.** Let $P\boldsymbol{v} = \lambda\boldsymbol{v}$ with $\boldsymbol{v} \neq \boldsymbol{0}$. Then $P^2\boldsymbol{v} = \lambda^2\boldsymbol{v}$. Also $P^2\boldsymbol{v} = P\boldsymbol{v} = \lambda\boldsymbol{v}$. So $\lambda^2 = \lambda$. Therefore $\lambda = 0$ or $\lambda = 1$.

**Common traps.**

1. A matrix with $P^2 = P$ is not always symmetric. Only a symmetric one is an *orthogonal* projection.
2. Do not split $(A^{\mathrm T}A)^{-1}$ when $A$ is rectangular.
3. The projections onto non-orthogonal lines do not add up to $\boldsymbol{b}$ (Problem 8).
4. $P_1P_2$ is a projection only in special cases (for example, when $P_1P_2 = P_2P_1$).
