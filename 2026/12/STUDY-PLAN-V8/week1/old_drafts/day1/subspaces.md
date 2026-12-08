# Span, closure, and shifted lines

> GATE Week 2 reading retained as a format example for the FYUG notes.

## Previous-year question

Select all choices that are subspaces of $\mathbb R^3$.

Note: $\mathbb R$ denotes the set of real numbers.

- (A) $\{\mathbf x=(x_1,x_2,x_3)^T\in\mathbb R^3:\;\mathbf x=\alpha(1,1,0)^T+\beta(1,0,0)^T,\;\alpha,\beta\in\mathbb R\}$
- (B) $\{\mathbf x=(x_1,x_2,x_3)^T\in\mathbb R^3:\;\mathbf x=\alpha^2(1,2,0)^T+\beta^2(1,0,1)^T,\;\alpha,\beta\in\mathbb R\}$
- (C) $\{\mathbf x=(x_1,x_2,x_3)^T\in\mathbb R^3:\;5x_1+2x_3=0,\;4x_1-2x_2+3x_3=0\}$
- (D) $\{\mathbf x=(x_1,x_2,x_3)^T\in\mathbb R^3:\;5x_1+2x_3+4=0\}$

## Reading

### Test the origin and closure

A vector in $\mathbb R^3$ has three real coordinates. The superscript $T$ turns the written row into a column. In a **linear combination** $au+bv$, scale each vector by a number and add the resulting vectors.

![The two scaled arrows join head to tail to give their sum.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/linear-combination.png)

A set is **closed** under linear combinations when every such combination of vectors in it stays in the set. A **subspace** contains the zero vector and has this closure property.

![Two arrows on a line combine to reach a third point on the same line.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/closed.png)
![A line through the origin extends in both directions.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/subspace.png)

The **span** of listed vectors consists of all their linear combinations with real coefficients. For example, the span of $(2,1)$ is the full line through $(2,1)$ and the origin. The coefficients $-1,0,1$ reach $(-2,-1)$, $(0,0)$, and $(2,1)$.

![Positive and negative multiples fill the same line through the origin.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/span.png)

### See what an offset changes

![A solid line through the origin and a parallel dashed line through (3,0)](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/shifted-lines.jpg)

For the solid line $x-2y=0$, substituting $(0,0)$ works. Adding $(3,0)$ to every point gives the dashed line $x-2y=3$. An **affine set** can be written as a subspace plus a fixed offset. Here the offset moves the whole line away from the origin, so the dashed line fails the zero-vector test.

![A translation carries a line through the origin to a parallel shifted line.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/affine-set.png)

### A zero right-hand side and a restricted coefficient

A homogeneous system is a system of linear equations whose right-hand sides are all zero. For $x-2y+z=0$, take $u=(2,1,0)$ and $v=(1,0,-1)$. The combination $3u-2v=(4,3,2)$ gives $4-6+2=0$. In general, evaluating the left side at $au+bv$ gives $a(0)+b(0)$. This works row by row in a system of several equations.

Now consider $\{t^2(2,-1):t\in\mathbb R\}$. It contains $0$ and $(2,-1)$. Getting the opposite vector $(-2,1)$ would require $t^2=-1$. This one failed multiplication by $-1$ disproves closure.

## Practice

1. Test $3x-y=0$ and $3x-y=6$ for origin membership and subspace status.
2. Verify that $2(1,0,1)-3(0,1,1)$ satisfies $x+y-z=0$.
3. Explain why $\{t(2,-1,3):t\in\mathbb R\}$ is a span.
4. Find a vector and its excluded opposite in $\{s^2(1,1)+t^2(0,1):s,t\in\mathbb R\}$.
5. Solve $x+y=0$ and $y-z=0$. Write the set as the span of one vector.
