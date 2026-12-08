# One matrix, different solution counts

> GATE Week 2 reading retained as a format example for the FYUG notes.

## Previous-year question

Which of the following statements is/are TRUE? Note: $\mathbb R$ denotes the set of real numbers.

- (A) There exist $M\in\mathbb R^{3\times3}$, $p\in\mathbb R^3$, and $q\in\mathbb R^3$ such that $Mx=p$ has a unique solution and $Mx=q$ has infinite solutions.
- (B) There exist $M\in\mathbb R^{3\times3}$, $p\in\mathbb R^3$, and $q\in\mathbb R^3$ such that $Mx=p$ has no solutions and $Mx=q$ has infinite solutions.
- (C) There exist $M\in\mathbb R^{2\times3}$, $p\in\mathbb R^2$, and $q\in\mathbb R^2$ such that $Mx=p$ has a unique solution and $Mx=q$ has infinite solutions.
- (D) There exist $M\in\mathbb R^{3\times2}$, $p\in\mathbb R^3$, and $q\in\mathbb R^3$ such that $Mx=p$ has a unique solution and $Mx=q$ has no solutions.

## Reading

### Separate existence from uniqueness

In an $m\times n$ system $Mx=b$, the coefficient matrix $M$ has $m$ rows and $n$ columns. The entries of $x$ weight the columns of $M$, one per column. The **column space** consists of the right-hand sides that these combinations can produce. A system is **consistent** when $b$ belongs to that space.

![The columns point along one line; their linear combinations fill that line.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/column-space.png)
![One target lies on the attainable line while another lies outside it.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/consistent.png)

Elimination adds multiples of equations to other equations to make a staircase of leading coefficients. A **pivot** is the first nonzero coefficient in one of those rows. The **rank** is the number of pivots in the coefficient matrix.

![In the staircase matrix, highlighted coefficients show where the two pivot rows begin.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/pivot.png)
![Two highlighted columns lead to two steps; the zero row adds no step.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/rank.png)

### Change the right side and reuse the row operation

Use the same left sides $x+2y$ and $2x+4y$ with two different choices of $b$. In both cases subtract twice row 1 from row 2.

![Elimination gives a redundant row for b=(3,6) and a contradiction for b=(3,7)](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/elimination.jpg)

For $(3,6)$, any $y=t$ works if $x=3-2t$. For example $(3,0)$ and $(1,1)$ both work. For $(3,7)$ the contradiction $0=1$ makes every candidate fail. Both systems have the same one coefficient pivot. In a consistent system, each column without a pivot gives a **free variable**, which can take any real value. If every column has a pivot, back substitution fixes every variable.

![Three points on the solution line show that different values of y give different solutions.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/free-variable.png)

### Why a unique solution rules out a pair elsewhere

The **nullspace** consists of vectors $z$ with $Mz=0$. If $x_0$ solves $Mx=b$, adding any such $z$ gives another solution since $M(x_0+z)=b+0$. Conversely, subtracting two solutions gives a vector in the nullspace. So changing $b$ can remove all solutions. Among attainable right-hand sides, the number of free variables stays $n-r$, where $r$ is the rank.

![Several input vectors on a line map to the same zero output.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/nullspace.png)

For a tall example use left sides $x$, $y$, $x+y$. With right side $(2,3,5)$ the first two equations determine $(2,3)$ and the last checks it. With $(2,3,6)$ the last fails.

## Practice

1. For $x+3y=4$ and $2x+6y=8$, give two solutions and identify the free variable.
2. Eliminate $x$ in $x+3y=4$ and $2x+6y=9$. State what the resulting row implies.
3. A consistent $2\times4$ system has two pivots. Give its solution count and number of free variables.
4. For left sides $x$, $2y$, $x+y$, construct one attainable and one unattainable right side.
5. If $Mx=b$ has a unique solution, explain why $Mx=c$ cannot have two distinct solutions.
