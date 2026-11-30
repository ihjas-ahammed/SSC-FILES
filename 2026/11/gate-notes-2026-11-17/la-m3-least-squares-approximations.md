# 4.3 Least Squares Approximations

A linear system $Ax = b$ contains a matrix $A$, an unknown vector $x$, and a known vector $b$. Often, the system $Ax = b$ has no solution. The usual reason is too many equations. The matrix $A$ has $m$ rows and $n$ columns, with $m$ greater than $n$. There are more equations than unknowns.

Vectors *span* a space when their linear combinations fill that space. The *column space* of $A$ is the set of all linear combinations of the columns of $A$. The $n$ columns span only a small part of $m$-dimensional space $\mathbf{R}^m$. Unless all measurements are perfect, $b$ lies outside that column space.

*Elimination* is a step-by-step method that removes variables to solve linear equations. Elimination reaches an impossible equation and stops. However, we cannot stop just because measurements include noise.

The *error vector* is $e = b - Ax$. We cannot always reduce the error $e = b - Ax$ to zero. When $e$ is zero, $x$ is an exact solution to $Ax = b$. The *least squares solution* $\widehat{x}$ is a vector $x$ that makes the length of $e$ as small as possible. Our goal in this section is to compute $\widehat{x}$ and use it. These are real problems, and they need an answer.

The *projection* $p$ is the vector in the column space of $A$ that is closest to $b$. Section 4.2 focused on $p$. This section focuses on the least squares solution $\widehat{x}$. The equation $p = A\widehat{x}$ connects them.

The *transpose* $A^T$ is the matrix formed when the rows of $A$ become its columns. The *normal equations* are the fundamental equations $A^T A \widehat{x} = A^T b$. Here is a quick way to reach this equation:

> **When $Ax = b$ has no solution, multiply by $A^T$ and solve $A^T A \widehat{x} = A^T b$.**

### Example 1

An important application of least squares is fitting a straight line to $m$ points. Start with three points: find the closest line to $(0, 6)$, $(1, 0)$, and $(2, 0)$.

No straight line $b = C + Dt$ passes through those three points. We ask for two numbers, $C$ and $D$, that satisfy three equations. Here are the equations at times $t = 0, 1, 2$ to match the given values $b = 6, 0, 0$:

$$t = 0 \quad \text{The first point is on the line } b = C + Dt \text{ if } \quad C + D \cdot 0 = 6$$
$$t = 1 \quad \text{The second point is on the line } b = C + Dt \text{ if } \quad C + D \cdot 1 = 0$$
$$t = 2 \quad \text{The third point is on the line } b = C + Dt \text{ if } \quad C + D \cdot 2 = 0.$$

This $3$ by $2$ system has no solution. The vector $b = (6, 0, 0)$ is not a combination of the columns $(1, 1, 1)$ and $(0, 1, 2)$. We write $A$, $x$, and $b$ from those equations:

$$A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}, \quad x = \begin{bmatrix} C \\ D \end{bmatrix}, \quad b = \begin{bmatrix} 6 \\ 0 \\ 0 \end{bmatrix}.$$

The system $Ax = b$ has no solution.

Example 3 in Section 4.2 used the same numbers. We computed $\widehat{x} = (5, -3)$. Those numbers are the best $C$ and $D$. Therefore, $5 - 3t$ is the best line for the $3$ points.

We must connect projections to least squares. To do this, we explain why $A^T A \widehat{x} = A^T b$.

In practical problems, there can easily be $m = 100$ points instead of $m = 3$. Those points do not match any straight line $C + Dt$ exactly. Our numbers $6, 0, 0$ exaggerate the error so you can see $e_1$, $e_2$, and $e_3$ in Figure 4.6.

## Minimizing the Error

How do we make the error $e = b - Ax$ as small as possible? This important question has a clear answer. We can find the best $x$ (called $\widehat{x}$) by geometry, algebra, or calculus.

A *projection matrix* $P$ is a matrix that multiplies a vector $b$ to produce its projection $p = Pb$. The three methods use a $90^\circ$ angle, a projection with $P$, or a zero derivative of the error.

### By Geometry

Every vector $Ax$ lies in the plane of the columns $(1, 1, 1)$ and $(0, 1, 2)$. In that plane, we look for the point closest to $b$. The nearest point is the projection $p$.

The best choice for $Ax$ is $p$. The smallest possible error is $e = b - p$. The three points at heights $(p_1, p_2, p_3)$ lie on a line because $p$ is in the column space. In fitting a straight line, $\widehat{x}$ gives the best choice for $(C, D)$.

### By Algebra

The *nullspace* $N(A^T)$ is the set of all vectors $y$ that satisfy $A^T y = 0$. This space is also called the *left nullspace* of $A$. Two vectors are *perpendicular* (or *orthogonal*) when they meet at a $90^\circ$ angle.

Every vector $b$ splits into two parts. The part in the column space is $p$. The perpendicular part in the nullspace of $A^T$ is $e$. We cannot solve $Ax = b$. Instead, we solve $A\widehat{x} = p$ by removing $e$:

$$Ax = b = p + e \text{ is impossible;} \qquad A\widehat{x} = p \text{ is solvable.} \tag{1}$$

The solution to $A\widehat{x} = p$ leaves the smallest possible error, which is $e$:

$$\text{Squared length for any } x: \qquad \|Ax - b\|^2 = \|Ax - p\|^2 + \|e\|^2. \tag{2}$$

This formula is the law $c^2 = a^2 + b^2$ for a right triangle. The vector $Ax - p$ in the column space is perpendicular to $e$ in the left nullspace. We reduce $Ax - p$ to zero by choosing $x = \widehat{x}$. That choice leaves the smallest possible error $e = (e_1, e_2, e_3)$.

Notice what "smallest" means. We minimize the squared length of $Ax - b$:

> **The least squares solution $\widehat{x}$ makes $E = \|Ax - b\|^2$ as small as possible.**

**Figure 4.6: Best line and projection: Two pictures, same problem.**
- **Figure 4.6a** shows the closest line $b = 5 - 3t$ against the horizontal $t$-axis. At $t = 0$, the data point is $b_1 = 6$, the line height is $p_1 = 5$, and the vertical error is $e_1 = 1$. At $t = 1$, the data point is $b_2 = 0$, the line height is $p_2 = 2$, and the vertical error is $e_2 = -2$. At $t = 2$, the data point is $b_3 = 0$, the line height is $p_3 = -1$, and the vertical error is $e_3 = 1$. The label states that errors equal vertical distances to the line.
- **Figure 4.6b** shows a plane labeled "column space" that contains column vectors $a_1$ and $a_2$. Outside the plane is $b = \begin{bmatrix} 6 \\ 0 \\ 0 \end{bmatrix}$. Its projection on the plane is $p = \begin{bmatrix} 5 \\ 2 \\ -1 \end{bmatrix}$. The error vector $e = (1, -2, 1)$ connects $p$ to $b$ and forms a right angle ($90^\circ$ box) with the plane.
- **Caption details:** The line has heights $p = (5, 2, -1)$ with errors $e = (1, -2, 1)$. The equations $A^T A \widehat{x} = A^T b$ give $\widehat{x} = (5, -3)$. The best line is $b = 5 - 3t$, and the projection is $p = 5a_1 - 3a_2$.

Figure 4.6a shows the closest line. It misses the points by distances $e_1, e_2, e_3 = 1, -2, 1$. Those are vertical distances. The least squares line minimizes $E = e_1^2 + e_2^2 + e_3^2$.

Figure 4.6b shows the same problem in $3$-dimensional space ($bpe$ space). The vector $b$ is not in the column space of $A$. That is why we cannot solve $Ax = b$. No line passes through the three points. The smallest possible error is the perpendicular vector $e$. This is $e = b - A\widehat{x}$, the vector of errors $(1, -2, 1)$ in the three equations. Those are the distances from the best line. Behind both figures is the fundamental equation $A^T A \widehat{x} = A^T b$.

The *dot product* of two vectors is the sum of the products of their matching components. Notice that the errors $1, -2, 1$ add to zero. The error $e = (e_1, e_2, e_3)$ is perpendicular to the first column $(1, 1, 1)$ in $A$. The dot product gives $e_1 + e_2 + e_3 = 0$.

### By Calculus

Calculus minimizes most functions. At a minimum, the graph reaches its lowest point, and the derivative in every direction is zero. We minimize the error function $E$, which is a sum of squares $e_1^2 + e_2^2 + e_3^2$ (the square of the error in each equation):

$$E = \|Ax - b\|^2 = (C + D \cdot 0 - 6)^2 + (C + D \cdot 1)^2 + (C + D \cdot 2)^2. \tag{3}$$

The unknowns are $C$ and $D$. A *partial derivative* is the rate of change of a function with several variables when one variable changes and the others stay constant. With two unknowns, there are two partial derivatives. Both equal zero at the minimum. The partial derivative $\partial E / \partial C$ treats $D$ as constant, and $\partial E / \partial D$ treats $C$ as constant:

$$\partial E / \partial C = 2(C + D \cdot 0 - 6) + 2(C + D \cdot 1) + 2(C + D \cdot 2) = 0$$
$$\partial E / \partial D = 2(C + D \cdot 0 - 6)(0) + 2(C + D \cdot 1)(1) + 2(C + D \cdot 2)(2) = 0.$$

The *chain rule* is a calculus rule that finds the derivative of an outer function multiplied by the derivative of the inner function. The derivative $\partial E / \partial D$ contains the extra factors $0, 1, 2$ from the chain rule. For example, the last term $(C + 2D)^2$ has derivative $2(C + 2D)$ times that extra $2$. In the $C$ derivative, the factors are $1, 1, 1$ because $C$ is always multiplied by $1$. The factors $1, 1, 1$ and $0, 1, 2$ are the columns of $A$ for a clear reason.

Now cancel $2$ from every term and collect all $C$ terms and all $D$ terms:

$$\text{The } C \text{ derivative is zero:} \quad 3C + 3D = 6$$
$$\text{The } D \text{ derivative is zero:} \quad 3C + 5D = 0 \qquad \text{This matrix } \begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix} \text{ is } A^T A. \tag{4}$$

These equations are identical to $A^T A \widehat{x} = A^T b$. The best $C$ and $D$ are the components of $\widehat{x}$. The equations from calculus are the same as the "normal equations" from linear algebra. These are the key equations of least squares:

> **The partial derivatives of $\|Ax - b\|^2$ are zero when $A^T A \widehat{x} = A^T b$.**

The solution is $C = 5$ and $D = -3$. Therefore, $b = 5 - 3t$ is the best line. It comes closest to the three points. At $t = 0, 1, 2$, this line passes through $p = 5, 2, -1$. It cannot pass through $b = 6, 0, 0$. The errors are $1, -2, 1$, which form the vector $e$.

## The Big Picture

The *row space* of $A$ is the set of all linear combinations of the rows of $A$. The *nullspace* $N(A)$ is the set of all vectors $x$ that satisfy $Ax = 0$.

Figure 4.3 in this book shows the four subspaces and the true action of a matrix. In that figure, the vector $x$ on the left went to $b = Ax$ on the right. There, $x$ split into $x_r + x_n$, where $x_r$ is in the row space and $x_n$ is in the nullspace. There were many solutions to $Ax = b$.

**Figure 4.7: The projection $p = A\widehat{x}$ is closest to $b$, so $\widehat{x}$ minimizes $E = \|b - Ax\|^2$.**
- On the left side, a box labeled "row space is $\mathbf{R}^n$" meets a line at $0$ labeled "Independent columns, Nullspace $= \{0\}$". The vector "best $\widehat{x}$" is in the row space.
- An arrow labeled "$A\widehat{x} = p$" (solvable, $p$ is in the column space) maps $\widehat{x}$ to $p$ in a box on the right labeled "column space inside $\mathbf{R}^m$".
- Below that arrow, a dashed arrow labeled "$Ax = b$" (not solvable, $b$ not in the column space) points to $b$ outside the column space.
- On the right side, the box "nullspace of $A^T$" meets the column space at a right angle. The vector $b$ splits as $b = p + e$, where $p = Pb$ is in the column space and $e$ is in the nullspace of $A^T$.

In this section, the situation is the opposite. There are no solutions to $Ax = b$. Instead of splitting $x$, we split $b$. Figure 4.7 shows the big picture for least squares. Instead of $Ax = b$, we solve $A\widehat{x} = p$. The error $e = b - p$ is unavoidable.

Columns of $A$ are *independent* when $Ax = 0$ has only the zero solution $x = 0$. A square matrix is *invertible* when it has an inverse matrix. Here, the nullspace $N(A)$ contains only one point, $0$. With independent columns, the only solution to $Ax = 0$ is $x = 0$. Then $A^T A$ is invertible. The equation $A^T A \widehat{x} = A^T b$ fully determines the best vector $\widehat{x}$. The error satisfies $A^T e = 0$.

Chapter 7 gives the complete picture with all four subspaces included. Every $x$ splits into $x_r + x_n$, and every $b$ splits into $p + e$. The best solution is $\widehat{x}_r$ in the row space. We cannot remove $e$, and we do not want $x_n$. This leaves $A\widehat{x} = p$.

## Fitting a Straight Line

Fitting a line is the clearest application of least squares. It starts with $m > 2$ points, hopefully near a straight line. At times $t_1, \dots, t_m$, those $m$ points are at heights $b_1, \dots, b_m$. The best line $C + Dt$ misses the points by vertical distances $e_1, \dots, e_m$. No line is perfect, and the least squares line minimizes $E = e_1^2 + \dots + e_m^2$.

The first example in this section used three points in Figure 4.6. Now we allow $m$ points, and $m$ can be large. The two components of $\widehat{x}$ are still $C$ and $D$.

A line passes through the $m$ points when we solve $Ax = b$ exactly. Usually, we cannot do that. Two unknowns, $C$ and $D$, determine a line, so $A$ has only $n = 2$ columns. To fit the $m$ points, we try to solve $m$ equations when we only want two:

$$Ax = b \quad \text{is} \quad \begin{matrix} C + Dt_1 = b_1 \\ C + Dt_2 = b_2 \\ \vdots \\ C + Dt_m = b_m \end{matrix} \quad \text{with} \quad A = \begin{bmatrix} 1 & t_1 \\ 1 & t_2 \\ \vdots & \vdots \\ 1 & t_m \end{bmatrix}. \tag{5}$$

The column space is so thin that $b$ almost certainly lies outside it. When $b$ happens to lie in the column space, the points lie on a line. In that case, $b = p$. Then $Ax = b$ has a solution, and the errors are $e = (0, \dots, 0)$.

> **The closest line $C + Dt$ has heights $p_1, \dots, p_m$ with errors $e_1, \dots, e_m$. Solve $A^T A \widehat{x} = A^T b$ for $\widehat{x} = (C, D)$. The errors are $e_i = b_i - C - Dt_i$.**

Fitting points by a straight line is very important. Therefore, we write the two equations $A^T A \widehat{x} = A^T b$ in one general form. The two columns of $A$ are independent unless all times $t_i$ are the same. So we turn to least squares and solve $A^T A \widehat{x} = A^T b$.

The dot-product matrix is:

$$A^T A = \begin{bmatrix} 1 & \dots & 1 \\ t_1 & \dots & t_m \end{bmatrix} \begin{bmatrix} 1 & t_1 \\ \vdots & \vdots \\ 1 & t_m \end{bmatrix} = \begin{bmatrix} m & \sum t_i \\ \sum t_i & \sum t_i^2 \end{bmatrix}. \tag{6}$$

On the right side of the normal equation is the $2$ by $1$ vector $A^T b$:

$$A^T b = \begin{bmatrix} 1 & \dots & 1 \\ t_1 & \dots & t_m \end{bmatrix} \begin{bmatrix} b_1 \\ \vdots \\ b_m \end{bmatrix} = \begin{bmatrix} \sum b_i \\ \sum t_i b_i \end{bmatrix}. \tag{7}$$

In a specific problem, the problem gives these numbers. Equation (9) later gives the best $\widehat{x} = (C, D)$ directly when the columns are orthogonal.

> **The line $C + Dt$ minimizes $e_1^2 + \dots + e_m^2 = \|Ax - b\|^2$ when $A^T A \widehat{x} = A^T b$:**
> $$\begin{bmatrix} m & \sum t_i \\ \sum t_i & \sum t_i^2 \end{bmatrix} \begin{bmatrix} C \\ D \end{bmatrix} = \begin{bmatrix} \sum b_i \\ \sum t_i b_i \end{bmatrix}. \tag{8}$$

The *residual* is another name for the error vector $b - A\widehat{x}$. The vertical errors at the $m$ points on the line are the components of $e = b - p$. By geometry, this error vector (the residual) $b - A\widehat{x}$ is perpendicular to the columns of $A$. By linear algebra, the error is in the nullspace of $A^T$. The best $\widehat{x} = (C, D)$ minimizes the total error $E$, which is the sum of squares:

$$E(x) = \|Ax - b\|^2 = (C + Dt_1 - b_1)^2 + \dots + (C + Dt_m - b_m)^2.$$

When calculus sets the derivatives $\partial E / \partial C$ and $\partial E / \partial D$ to zero, it produces $A^T A \widehat{x} = A^T b$.

Other least squares problems have more than two unknowns. Fitting by the best parabola uses $n = 3$ coefficients $C, D, E$ (see below). In general, we fit $m$ data points using $n$ parameters $x_1, \dots, x_n$. The matrix $A$ has $n$ columns, and $n < m$. Setting the derivatives of $\|Ax - b\|^2$ to zero gives the $n$ equations $A^T A \widehat{x} = A^T b$. The derivative of a square is linear. This fact makes the method of least squares very popular.

### Example 2

A matrix $A$ has orthogonal columns when the measurement times $t_i$ add to zero.

Suppose $b = 1, 2, 4$ at times $t = -2, 0, 2$. Those times add to zero. The columns of $A$ have a dot product equal to zero:

$$\begin{matrix} C + D(-2) = 1 \\ C + D(0) = 2 \\ C + D(2) = 4 \end{matrix} \quad \text{or} \quad Ax = \begin{bmatrix} 1 & -2 \\ 1 & 0 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} C \\ D \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 4 \end{bmatrix}.$$

Look at the zeros in $A^T A$:

$$A^T A \widehat{x} = A^T b \quad \text{is} \quad \begin{bmatrix} 3 & 0 \\ 0 & 8 \end{bmatrix} \begin{bmatrix} C \\ D \end{bmatrix} = \begin{bmatrix} 7 \\ 6 \end{bmatrix}.$$

A *diagonal matrix* is a square matrix where all entries outside the main diagonal are zero. An *identity matrix* $I$ is a diagonal matrix with $1$s on the main diagonal and $0$s elsewhere.

The main point is that $A^T A$ is now diagonal. We can solve separately for $C = \frac{7}{3}$ and $D = \frac{6}{8}$. The zeros in $A^T A$ are dot products of perpendicular columns in $A$. The diagonal matrix $A^T A$, with entries $m = 3$ and $t_1^2 + t_2^2 + t_3^2 = 8$, is almost as simple as the identity matrix.

Orthogonal columns are so helpful that we should shift the zero point of time to produce them. The *average* (or *mean*) of a list of numbers is their sum divided by how many numbers are in the list. To shift time, subtract the average time $\widehat{t} = (t_1 + \dots + t_m) / m$. The shifted times $T_i = t_i - \widehat{t}$ add to $\sum T_i = m\widehat{t} - m\widehat{t} = 0$.

With the columns now orthogonal, $A^T A$ is diagonal. Its diagonal entries are $m$ and $T_1^2 + \dots + T_m^2$. The best $C$ and $D$ have direct formulas:

$$T \text{ is } t - \widehat{t} \qquad C = \frac{b_1 + \dots + b_m}{m} \quad \text{and} \quad D = \frac{b_1 T_1 + \dots + b_m T_m}{T_1^2 + \dots + T_m^2}. \tag{9}$$

The best line is $C + DT$, or $C + D(t - \widehat{t})$. The *Gram-Schmidt process* is a method that converts independent vectors into orthogonal vectors. The time shift that makes $A^T A$ diagonal is an example of the Gram-Schmidt process: orthogonalize the columns before solving.

## Fitting by a Parabola

If we throw a ball, it is wrong to fit its path by a straight line. A parabola $b = C + Dt + Et^2$ allows the ball to go up and come down again ($b$ is the height at time $t$). The actual path is not a perfect parabola, but the whole theory of projectiles starts with that approximation.

When Galileo dropped a stone from the Leaning Tower of Pisa, it accelerated. The distance contains a quadratic term $\frac{1}{2} g t^2$. (Galileo showed that the mass of the stone is not involved.) Without that $t^2$ term, we could never send a satellite into the right orbit. Even with a nonlinear function like $t^2$, the unknowns $C, D, E$ appear linearly. Choosing the best parabola is still a problem in linear algebra.

- **Problem:** Fit heights $b_1, \dots, b_m$ at times $t_1, \dots, t_m$ by a parabola $C + Dt + Et^2$.
- **Solution:** With $m > 3$ points, the $m$ equations for an exact fit usually have no solution:

$$\begin{matrix} C + Dt_1 + Et_1^2 = b_1 \\ \vdots \\ C + Dt_m + Et_m^2 = b_m \end{matrix} \quad \text{has the } m \text{ by } 3 \text{ matrix} \quad A = \begin{bmatrix} 1 & t_1 & t_1^2 \\ \vdots & \vdots & \vdots \\ 1 & t_m & t_m^2 \end{bmatrix}. \tag{10}$$

- **Least squares:** The closest parabola $C + Dt + Et^2$ chooses $\widehat{x} = (C, D, E)$ to satisfy the three normal equations $A^T A \widehat{x} = A^T b$.

Can you convert this to a problem of projection? Fill in the blanks below:

- The column space of $A$ has dimension \_\_\_\_.
- The projection of $b$ is $p = A\widehat{x}$, which combines the three columns using the coefficients $C, D, E$.
- The error at the first data point is $e_1 = b_1 - C - Dt_1 - Et_1^2$.
- The total squared error is $e_1^2 +$ \_\_\_\_.
- If you prefer to minimize by calculus, take the partial derivatives of $E$ with respect to \_\_\_\_, \_\_\_\_, \_\_\_\_.
- These three derivatives equal zero when $\widehat{x} = (C, D, E)$ solves the $3$ by $3$ system of equations \_\_\_\_.

Section 8.5 has more least squares applications. A *Fourier series* is a sum of sine and cosine functions that approximates a given function. That is the big application in Section 8.5, where we approximate functions instead of vectors. The function to minimize changes from a sum of squared errors $e_1^2 + \dots + e_m^2$ to an integral of the squared error.

### Example 3

For a parabola $b = C + Dt + Et^2$ to pass through the three heights $b = 6, 0, 0$ when $t = 0, 1, 2$, the equations are:

$$C + D \cdot 0 + E \cdot 0^2 = 6$$
$$C + D \cdot 1 + E \cdot 1^2 = 0 \tag{11}$$
$$C + D \cdot 2 + E \cdot 2^2 = 0.$$

This is $Ax = b$. We can solve it exactly. Three data points give three equations and a square matrix. The solution is $x = (C, D, E) = (6, -9, 3)$. The parabola through the three points in Figure 4.8a is $b = 6 - 9t + 3t^2$.

What does this mean for projection? The matrix has three columns, which span the whole space $\mathbf{R}^3$. The projection matrix is the identity matrix $I$. The projection of $b$ is $b$. The error is zero. We did not need $A^T A \widehat{x} = A^T b$ because we solved $Ax = b$. We can multiply by $A^T$, but there is no reason to do it.

Figure 4.8 also shows a fourth point $b_4$ at time $t_4$. If that point falls on the parabola, the new $Ax = b$ (four equations) still has a solution. When the fourth point is not on the parabola, we turn to $A^T A \widehat{x} = A^T b$. Will the least squares parabola stay the same, with all the error at the fourth point? No, it will not.

The smallest error vector $(e_1, e_2, e_3, e_4)$ is perpendicular to $(1, 1, 1, 1)$, the first column of $A$. Least squares balances the four errors, and they add to zero.

**Figure 4.8: From Example 3: An exact fit of the parabola at $t = 0, 1, 2$ means that $p = b$ and $e = 0$. The point $b_4$ off the parabola makes $m > n$, and we need least squares.**
- **Figure 4.8a** plots the parabola $b = 6 - 9t + 3t^2$ against the horizontal $t$-axis. The curve passes through $(0, 6)$, $(1, 0)$, and $(2, 0)$. A fourth point $(t_4, b_4)$ is marked with $\otimes$ below the curve between $t = 0$ and $t = 1$.
- **Figure 4.8b** shows the data vector $\begin{bmatrix} 6 \\ 0 \\ 0 \\ b_4 \end{bmatrix}$ in $\mathbf{R}^4$ and the three column vectors of $A$ starting from the same origin: $\begin{bmatrix} 1 \\ 1 \\ 1 \\ 1 \end{bmatrix}$, $\begin{bmatrix} 0 \\ 1 \\ 2 \\ t_4 \end{bmatrix}$, and $\begin{bmatrix} 0 \\ 1 \\ 4 \\ t_4^2 \end{bmatrix}$.

## Review of the Key Ideas

1. The least squares solution $\widehat{x}$ minimizes $E = \|Ax - b\|^2$. This is the sum of squares of the errors in the $m$ equations ($m > n$).
2. The best $\widehat{x}$ comes from the normal equations $A^T A \widehat{x} = A^T b$.
3. To fit $m$ points by a line $b = C + Dt$, the normal equations give $C$ and $D$.
4. The heights of the best line are $p = (p_1, \dots, p_m)$. The vertical distances to the data points are the errors $e = (e_1, \dots, e_m)$.
5. The *mean square error (MSE)* is the average of the squared errors. If we try to fit $m$ points by a combination of $n < m$ functions, the $m$ equations $Ax = b$ usually have no solution. The $n$ equations $A^T A \widehat{x} = A^T b$ give the least squares solution—the combination with the smallest MSE.

## Worked Examples

### 4.3 A

An *outlier* is a data point that lies far away from the other data points. Start with nine measurements $b_1$ to $b_9$, all zero, at times $t = 1, \dots, 9$. The tenth measurement $b_{10} = 40$ is an outlier. Find the best *horizontal line* $y = C$ to fit the ten points $(1, 0), (2, 0), \dots, (9, 0), (10, 40)$ using three measures for the error $E$:

1. Least squares $E_2 = e_1^2 + \dots + e_{10}^2$ (then the normal equation for $C$ is linear).
2. Least maximum error $E_\infty = |e_{\max}|$.
3. Least sum of errors $E_1 = |e_1| + \dots + |e_{10}|$.

**Solution:**

1. The least squares fit to $0, 0, \dots, 0, 40$ by a horizontal line is $C = 4$:
   $$A = \text{column of } 1\text{'s}, \quad A^T A = 10, \quad A^T b = \text{sum of } b_i = 40. \quad \text{So } 10C = 40.$$
2. The least maximum error requires $C = 20$, halfway between $0$ and $40$.
3. The least sum requires $C = 0$. The sum of errors $9|C| + |40 - C|$ increases if $C$ moves up from zero.

The *median* is the middle value in a sorted list of numbers. The least sum comes from the median measurement (the median of $0, \dots, 0, 40$ is zero). Many statisticians think that outliers like $b_{10} = 40$ influence the least squares solution too heavily, so they prefer the least sum. However, the equations for the least sum become nonlinear.

Now find the least squares straight line $C + Dt$ through those ten points:

$$A^T A = \begin{bmatrix} 10 & \sum t_i \\ \sum t_i & \sum t_i^2 \end{bmatrix} = \begin{bmatrix} 10 & 55 \\ 55 & 385 \end{bmatrix}, \qquad A^T b = \begin{bmatrix} \sum b_i \\ \sum t_i b_i \end{bmatrix} = \begin{bmatrix} 40 \\ 400 \end{bmatrix}.$$

Those matrices come from equation (8). Then $A^T A \widehat{x} = A^T b$ gives $C = -8$ and $D = 24 / 11$.

What happens to $C$ and $D$ if you multiply the $b_i$ by $3$ and then add $30$ to get $b_{\text{new}} = (30, 30, \dots, 150)$? Linearity lets us rescale $b = (0, 0, \dots, 40)$. Multiplying $b$ by $3$ multiplies $C$ and $D$ by $3$. Adding $30$ to all $b_i$ adds $30$ to $C$.

### 4.3 B

Find the parabola $C + Dt + Et^2$ that comes closest (least squares error) to the values $b = (0, 0, 1, 0, 0)$ at the times $t = -2, -1, 0, 1, 2$. First write the five equations $Ax = b$ in three unknowns $x = (C, D, E)$ for a parabola to pass through the five points. No solution exists because no such parabola exists. Solve $A^T A \widehat{x} = A^T b$.

I predict $D = 0$. Why should the best parabola be symmetric around $t = 0$? In $A^T A \widehat{x} = A^T b$, equation 2 for $D$ should separate from equations 1 and 3.

**Solution:**

A *Vandermonde matrix* is a matrix whose rows contain powers of the measurement times, such as $1, t_i, t_i^2$. The five equations $Ax = b$ have a rectangular Vandermonde matrix $A$:

$$\begin{matrix}
C + D(-2) + E(-2)^2 = 0 \\
C + D(-1) + E(-1)^2 = 0 \\
C + D(0) + E(0)^2 = 1 \\
C + D(1) + E(1)^2 = 0 \\
C + D(2) + E(2)^2 = 0
\end{matrix}
\qquad
A = \begin{bmatrix}
1 & -2 & 4 \\
1 & -1 & 1 \\
1 & 0 & 0 \\
1 & 1 & 1 \\
1 & 2 & 4
\end{bmatrix},
\qquad
A^T A = \begin{bmatrix}
5 & \mathbf{0} & 10 \\
\mathbf{0} & \mathbf{10} & \mathbf{0} \\
10 & \mathbf{0} & 34
\end{bmatrix}.$$

Those zeros in $A^T A$ mean that column 2 of $A$ is orthogonal to columns 1 and 3. We see this directly in $A$ because the times $-2, -1, 0, 1, 2$ are symmetric. The best $C, D, E$ in the parabola $C + Dt + Et^2$ come from $A^T A \widehat{x} = A^T b$, and $D$ separates from $C$ and $E$:

$$\begin{bmatrix} 5 & 0 & 10 \\ 0 & 10 & 0 \\ 10 & 0 & 34 \end{bmatrix} \begin{bmatrix} C \\ D \\ E \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix} \quad \text{leads to} \quad \begin{matrix} C = 34 / 70 \\ D = 0 \text{ as predicted} \\ E = -10 / 70. \end{matrix}$$

## Problem Set 4.3

Problems 1–11 use four data points $b = (0, 8, 8, 20)$ to show the key ideas.

1. With $b = 0, 8, 8, 20$ at $t = 0, 1, 3, 4$, set up and solve the normal equations $A^T A \widehat{x} = A^T b$. For the best straight line in Figure 4.9a, find its four heights $p_i$ and four errors $e_i$. What is the minimum value $E = e_1^2 + e_2^2 + e_3^2 + e_4^2$?
2. (Line $C + Dt$ passes through the $p$ values.) With $b = 0, 8, 8, 20$ at times $t = 0, 1, 3, 4$, write the four equations $Ax = b$ (which have no solution). Change the measurements to $p = 1, 5, 13, 17$ and find an exact solution to $A\widehat{x} = p$.
3. Check that $e = b - p = (-1, 3, -5, 3)$ is perpendicular to both columns of the same matrix $A$. What is the shortest distance $\|e\|$ from $b$ to the column space of $A$?
4. (By calculus) Write $E = \|Ax - b\|^2$ as a sum of four squares—the last one is $(C + 4D - 20)^2$. Find the derivative equations $\partial E / \partial C = 0$ and $\partial E / \partial D = 0$. Divide by $2$ to obtain the normal equations $A^T A \widehat{x} = A^T b$.
5. Find the height $C$ of the best horizontal line to fit $b = (0, 8, 8, 20)$. An exact fit would solve the unsolvable equations $C = 0$, $C = 8$, $C = 8$, $C = 20$. Find the $4$ by $1$ matrix $A$ in these equations and solve $A^T A \widehat{x} = A^T b$. Draw the horizontal line at height $\widehat{x} = C$ and the four errors in $e$.
6. Project $b = (0, 8, 8, 20)$ onto the line through $a = (1, 1, 1, 1)$. Find $\widehat{x} = a^T b / a^T a$ and the projection $p = \widehat{x} a$. Check that $e = b - p$ is perpendicular to $a$, and find the shortest distance $\|e\|$ from $b$ to the line through $a$.
7. Find the closest line $b = Dt$, through the origin, to the same four points. An exact fit would solve $D \cdot 0 = 0$, $D \cdot 1 = 8$, $D \cdot 3 = 8$, $D \cdot 4 = 20$. Find the $4$ by $1$ matrix and solve $A^T A \widehat{x} = A^T b$. Redraw Figure 4.9a showing the best line $b = Dt$ and the errors $e$.
8. Project $b = (0, 8, 8, 20)$ onto the line through $a = (0, 1, 3, 4)$. Find $\widehat{x} = D$ and $p = \widehat{x} a$. The best $C$ in Problems 5–6 and the best $D$ in Problems 7–8 do not agree with the best $(C, D)$ in Problems 1–4. That is because $(1, 1, 1, 1)$ and $(0, 1, 3, 4)$ are \_\_\_\_ perpendicular.
9. For the closest parabola $b = C + Dt + Et^2$ to the same four points, write the unsolvable equations $Ax = b$ in three unknowns $x = (C, D, E)$. Set up the three normal equations $A^T A \widehat{x} = A^T b$ (solution not required). In Figure 4.9a, you fit a parabola to $4$ points—what happens in Figure 4.9b?
10. For the closest cubic $b = C + Dt + Et^2 + Ft^3$ to the same four points, write the four equations $Ax = b$. Solve them by elimination. In Figure 4.9a, this cubic now passes directly through the points. What are $p$ and $e$?
11. The average of the four times is $\widehat{t} = \frac{1}{4}(0 + 1 + 3 + 4) = 2$. The average of the four $b$ values is $\widehat{b} = \frac{1}{4}(0 + 8 + 8 + 20) = 9$.
    - (a) Verify that the best line passes through the center point $(\widehat{t}, \widehat{b}) = (2, 9)$.
    - (b) Explain why $C + D\widehat{t} = \widehat{b}$ comes from the first equation in $A^T A \widehat{x} = A^T b$.

**Figure 4.9: Problems 1–11: The closest line $C + Dt$ matches $Ca_1 + Da_2$ in $\mathbf{R}^4$.**
- **Figure 4.9a** shows the four data points on a $t$-axis: at $t_1 = 0$, $b_1 = 0$ with line height $p_1$ and error $e_1$; at $t_2 = 1$, $b_2 = 8$ with line height $p_2$ and error $e_2$; at $t_3 = 3$, $b_3 = 8$ with line height $p_3$ and error $e_3$; at $t_4 = 4$, $b_4 = 20$ with line height $p_4$ and error $e_4$.
- **Figure 4.9b** shows vectors in $\mathbf{R}^4$: $a_1 = (1, 1, 1, 1)$ and $a_2 = (0, 1, 3, 4)$ span a plane, $p = Ca_1 + Da_2$ lies in that plane, and a dashed vector $e$ connects $p$ to $b = (0, 8, 8, 20)$.

Questions 12–16 introduce basic ideas of statistics—the foundation for least squares.

12. **(Recommended)** This problem projects $b = (b_1, \dots, b_m)$ onto the line through $a = (1, \dots, 1)$. We solve $m$ equations $ax = b$ in $1$ unknown by least squares. Here, the *variance* of the errors is $\|e\|^2$ and the *standard deviation* is $\|e\|$.
    - (a) Solve $a^T a \widehat{x} = a^T b$ to show that $\widehat{x}$ is the mean (the average) of the $b$ values.
    - (b) Find $e = b - a\widehat{x}$, the variance $\|e\|^2$, and the standard deviation $\|e\|$.
    - (c) The horizontal line $\widehat{b} = 3$ is closest to $b = (1, 2, 6)$. Check that $p = (3, 3, 3)$ is perpendicular to $e$ and find the $3$ by $3$ projection matrix $P$.
13. An *unbiased* estimate is an estimate whose estimation errors average to zero. First assumption behind least squares: $Ax = b - (\text{noise } e \text{ with mean zero})$. Multiply the error vectors $e = b - Ax$ by $(A^T A)^{-1} A^T$ to get $\widehat{x} - x$ on the right. The estimation errors $\widehat{x} - x$ also average to zero. The estimate $\widehat{x}$ is unbiased.
14. A *covariance matrix* contains the average products of estimation errors. Second assumption behind least squares: the $m$ errors $e_i$ are independent with variance $\sigma^2$, so the average of $(b - Ax)(b - Ax)^T$ is $\sigma^2 I$. Multiply on the left by $(A^T A)^{-1} A^T$ and on the right by $A(A^T A)^{-1}$ to show that the average matrix $(\widehat{x} - x)(\widehat{x} - x)^T$ is $\sigma^2 (A^T A)^{-1}$. This is the covariance matrix $P$ in Section 8.6.
15. A doctor takes $4$ readings of your heart rate. The best solution to $x = b_1, \dots, x = b_4$ is the average $\widehat{x}$ of $b_1, \dots, b_4$. The matrix $A$ is a column of $1$'s. Problem 14 gives the expected error $(\widehat{x} - x)^2$ as $\sigma^2 (A^T A)^{-1} =$ \_\_\_\_. By averaging, the variance drops from $\sigma^2$ to $\sigma^2 / 4$.
16. *Recursive least squares* is a method that updates a least squares estimate when new data arrives, without recalculating from the start. If you know the average $\widehat{x}_9$ of $9$ numbers $b_1, \dots, b_9$, how can you quickly find the average $\widehat{x}_{10}$ with one more number $b_{10}$? The idea of recursive least squares is to avoid adding $10$ numbers. What number multiplies $\widehat{x}_9$ in computing $\widehat{x}_{10}$?
    $$\widehat{x}_{10} = \frac{1}{10} b_{10} + \_\_\_\_ \, \widehat{x}_9 = \frac{1}{10}(b_1 + \dots + b_{10}) \quad \text{as in Worked Example 4.2 C.}$$

Questions 17–24 give more practice with $\widehat{x}$, $p$, and $e$.

17. Write three equations for the line $b = C + Dt$ to pass through $b = 7$ at $t = -1$, $b = 7$ at $t = 1$, and $b = 21$ at $t = 2$. Find the least squares solution $\widehat{x} = (C, D)$ and draw the closest line.
18. Find the projection $p = A\widehat{x}$ in Problem 17. This gives the three heights of the closest line. Show that the error vector is $e = (2, -6, 4)$. Why is $Pe = 0$?
19. Suppose the measurements at $t = -1, 1, 2$ are the errors $2, -6, 4$ in Problem 18. Compute $\widehat{x}$ and the closest line to these new measurements. Explain the answer: $b = (2, -6, 4)$ is perpendicular to \_\_\_\_, so the projection is $p = 0$.
20. Suppose the measurements at $t = -1, 1, 2$ are $b = (5, 13, 17)$. Compute $\widehat{x}$, the closest line, and $e$. The error is $e = 0$ because this $b$ is \_\_\_\_.
21. Which of the four subspaces contains the error vector $e$? Which contains $p$? Which contains $\widehat{x}$? What is the nullspace of $A$?
22. Find the best line $C + Dt$ to fit $b = 4, 2, -1, 0, 0$ at times $t = -2, -1, 0, 1, 2$.
23. Is the error vector $e$ orthogonal to $b$, $p$, $e$, or $\widehat{x}$? Show that $\|e\|^2$ equals $e^T b$, which equals $b^T b - p^T b$. This is the smallest total error $E$.
24. The partial derivatives of $\|Ax\|^2$ with respect to $x_1, \dots, x_n$ fill the vector $2A^T A x$. The derivatives of $2b^T A x$ fill the vector $2A^T b$. So the derivatives of $\|Ax - b\|^2$ are zero when \_\_\_\_.

## Challenge Problems

25. What condition on $(t_1, b_1)$, $(t_2, b_2)$, $(t_3, b_3)$ puts those three points onto a straight line? A column space answer is: $(b_1, b_2, b_3)$ must be a combination of $(1, 1, 1)$ and $(t_1, t_2, t_3)$. Try to reach a specific equation connecting the $t$ values and $b$ values. (I should have asked this question earlier!)
26. Find the plane that gives the best fit to the $4$ values $b = (0, 1, 3, 4)$ at the corners $(1, 0)$, $(0, 1)$, $(-1, 0)$, and $(0, -1)$ of a square. The equations $C + Dx + Ey = b$ at those $4$ points are $Ax = b$ with $3$ unknowns $x = (C, D, E)$. What is $A$? At the center $(0, 0)$ of the square, show that $C + Dx + Ey$ equals the average of the $b$ values.
27. **(Distance between lines)** The points $P = (x, x, x)$ and $Q = (y, 3y, -1)$ lie on two lines in space that do not meet. Choose $x$ and $y$ to minimize the squared distance $\|P - Q\|^2$. The line connecting the closest $P$ and $Q$ is perpendicular to \_\_\_\_.
28. Suppose the columns of $A$ are not independent. How can you find a matrix $B$ so that $P = B(B^T B)^{-1} B^T$ gives the projection onto the column space of $A$? (The usual formula fails when $A^T A$ is not invertible.)
29. A *hyperplane* in $\mathbf{R}^n$ is a flat subspace of dimension $n - 1$. Usually there is one exact hyperplane in $\mathbf{R}^n$ that contains the $n$ given points $x = 0, a_1, \dots, a_{n-1}$. (Example for $n = 3$: There is one plane containing $0, a_1, a_2$ unless \_\_\_\_.) What is the test to have one exact plane in $\mathbf{R}^n$?
