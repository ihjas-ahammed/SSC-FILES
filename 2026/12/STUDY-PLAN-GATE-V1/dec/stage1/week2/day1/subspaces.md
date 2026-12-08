# Span, closure, and shifted lines

## Previous-year question

Select all choices that are subspaces of $\mathbb R^3$.

Note: $\mathbb R$ denotes the set of real numbers.

- (A) $\left\{\mathbf x=\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}\in\mathbb R^3:\;\mathbf x=\alpha\begin{bmatrix}1\\1\\0\end{bmatrix}+\beta\begin{bmatrix}1\\0\\0\end{bmatrix},\;\alpha,\beta\in\mathbb R\right\}$
- (B) $\left\{\mathbf x=\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}\in\mathbb R^3:\;\mathbf x=\alpha^2\begin{bmatrix}1\\2\\0\end{bmatrix}+\beta^2\begin{bmatrix}1\\0\\1\end{bmatrix},\;\alpha,\beta\in\mathbb R\right\}$
- (C) $\left\{\mathbf x=\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}\in\mathbb R^3:\;5x_1+2x_3=0,\;4x_1-2x_2+3x_3=0\right\}$
- (D) $\left\{\mathbf x=\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}\in\mathbb R^3:\;5x_1+2x_3+4=0\right\}$

## Reading

### Test the origin and closure

A vector in $\mathbb R^3$ has three real coordinates. The square brackets show them as a column. In a **linear combination** $au+bv$, $u$ and $v$ are vectors. The numbers $a$ and $b$ are their coefficients. Multiply each vector by its coefficient. Then add the results coordinate by coordinate.

![The two scaled arrows join head to tail to give their sum.](assets/term-cues/linear-combination.png)

A set is **closed** under linear combinations if every combination of its vectors stays in the set. A **subspace** contains the zero vector and is closed under these combinations. To disprove closure, find one combination that gives a vector outside the set.

![Two arrows on a line combine to reach a third point on the same line.](assets/term-cues/closed.png)
![A line through the origin extends in both directions.](assets/term-cues/subspace.png)

The **span** of a list of vectors contains all their linear combinations with real coefficients. The span of $(2,1)$ is the line through $(2,1)$ and the origin. With coefficients $-1,0,1$, the points are $(-2,-1)$, $(0,0)$, and $(2,1)$. The span is a subspace. Zero coefficients give the zero vector. Combining two vectors in the span only changes their coefficients.

![Positive and negative multiples fill the same line through the origin.](assets/term-cues/span.png)

### See what an offset changes

![A solid line through the origin and a parallel dashed line through (3,0)](assets/shifted-lines.jpg)

Put $(0,0)$ into $x-2y=0$ to check that the origin is on the solid line. Add $(3,0)$ to each point of the solid line to get the dashed line $x-2y=3$. An **affine set** can be written as a subspace plus a fixed offset. The two lines have the same direction. The dashed line misses the origin and fails the zero-vector test.

![A translation carries a line through the origin to a parallel shifted line.](assets/term-cues/affine-set.png)

### Test an equation with zero on the right

A homogeneous system has zero on the right of each linear equation. Thus the zero vector satisfies every equation. For $x-2y+z=0$, the vectors $u=(2,1,0)$ and $v=(1,0,-1)$ also satisfy the equation. The combination $3u-2v=(4,3,2)$ gives $4-6+2=0$.

![The sum of two vectors on a line stays on that line, as in the closure test for a zero right-hand side.](assets/term-cues/closed.png)

In general, put $au+bv$ into the left side. The result is $a$ times the value for $u$ plus $b$ times the value for $v$. This gives $a(0)+b(0)=0$. The same test works for each equation in a homogeneous system.

### Test a squared coefficient

![A solid ray contains the origin and (2, −1). Its dashed extension marks the excluded point (−2, 1).](assets/restricted-ray.png)

Consider $\{t^2(2,-1):t\in\mathbb R\}$. If $t=0$, the result is the origin. If $t=1$, the result is $(2,-1)$. Multiply $(2,-1)$ by $-1$ to test closure. To get $(-2,1)$, the square $t^2$ would have to equal $-1$. The square of a real number is zero or positive. The set contains one ray, so it fails the closure test.

## Practice

1. Test $3x-y=0$ and $3x-y=6$ for origin membership and subspace status.
2. Verify that $2(1,0,1)-3(0,1,1)$ satisfies $x+y-z=0$.
3. Explain why $\{t(2,-1,3):t\in\mathbb R\}$ is a span.
4. Find a vector and its excluded opposite in $\{s^2(1,1)+t^2(0,1):s,t\in\mathbb R\}$.
5. Solve $x+y=0$ and $y-z=0$. Write the set as the span of one vector.
