# Span, closure, and shifted lines

## Previous-year question

Select all choices that are subspaces of $\mathbb R^3$. Note: $\mathbb R$ denotes the set of real numbers. In each option $\mathbf x=(x_1,x_2,x_3)^T\in\mathbb R^3$.

- (A) $\mathbf x=\alpha(1,1,0)^T+\beta(1,0,0)^T$, $\alpha,\beta\in\mathbb R$
- (B) $\mathbf x=\alpha^2(1,2,0)^T+\beta^2(1,0,1)^T$, $\alpha,\beta\in\mathbb R$
- (C) $5x_1+2x_3=0$, $4x_1-2x_2+3x_3=0$
- (D) $5x_1+2x_3+4=0$

## Reading

### Test the origin and closure

A vector in $\mathbb R^3$ has three real coordinates. The superscript $T$ writes an ordered row as a column. A scalar is a number that multiplies a vector. The expression $au+bv$ is a **linear combination** of $u$ and $v$. A subspace contains $0$ and is **closed** under linear combinations. Closure means that combining any two of its vectors with any real coefficients stays inside the set. The **span** of listed vectors allows all real coefficients.

### See what an offset changes

![A solid line through the origin and a parallel dashed line through (3,0)](assets/shifted-lines.jpg)

For the solid line $x-2y=0$, substituting $(0,0)$ works. Adding $(3,0)$ to every point on this line gives the dashed line $x-2y=3$. This translation is why the dashed line is **affine**. The word accommodates a fixed offset from a subspace. The offset here excludes the origin, so the dashed line fails the first test.

### A zero right-hand side and a restricted coefficient

For $x-2y+z=0$, take $u=(2,1,0)$ and $v=(1,0,-1)$. The combination $3u-2v=(4,3,2)$ gives $4-6+2=0$. Every combination works because the left side becomes $a(0)+b(0)$. Apply this reasoning to each equation of a homogeneous system, meaning a linear system with zero right-hand sides.

Now consider $\{t^2(2,-1):t\in\mathbb R\}$. It contains $0$ and $(2,-1)$. Getting the opposite vector $(-2,1)$ would require $t^2=-1$. This one failed multiplication by $-1$ disproves closure.

## Practice

1. Test $3x-y=0$ and $3x-y=6$ for origin membership and subspace status.
2. Verify that $2(1,0,1)-3(0,1,1)$ satisfies $x+y-z=0$.
3. Explain why $\{t(2,-1,3):t\in\mathbb R\}$ is a span.
4. Find a vector and its excluded opposite in $\{s^2(1,1)+t^2(0,1):s,t\in\mathbb R\}$.
5. Solve $x+y=0$ and $y-z=0$. Write the set as the span of one vector.
