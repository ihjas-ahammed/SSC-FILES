# One matrix, different solution counts

## Previous-year question

Which of the following statements is/are TRUE?

Note: $\mathbb R$ denotes the set of real numbers.

- (A) There exist $\mathbf M\in\mathbb R^{3\times3}$, $\mathbf p\in\mathbb R^3$, and $\mathbf q\in\mathbb R^3$ such that $\mathbf M\mathbf x=\mathbf p$ has a unique solution and $\mathbf M\mathbf x=\mathbf q$ has infinite solutions.
- (B) There exist $\mathbf M\in\mathbb R^{3\times3}$, $\mathbf p\in\mathbb R^3$, and $\mathbf q\in\mathbb R^3$ such that $\mathbf M\mathbf x=\mathbf p$ has no solutions and $\mathbf M\mathbf x=\mathbf q$ has infinite solutions.
- (C) There exist $\mathbf M\in\mathbb R^{2\times3}$, $\mathbf p\in\mathbb R^2$, and $\mathbf q\in\mathbb R^2$ such that $\mathbf M\mathbf x=\mathbf p$ has a unique solution and $\mathbf M\mathbf x=\mathbf q$ has infinite solutions.
- (D) There exist $\mathbf M\in\mathbb R^{3\times2}$, $\mathbf p\in\mathbb R^3$, and $\mathbf q\in\mathbb R^3$ such that $\mathbf M\mathbf x=\mathbf p$ has a unique solution and $\mathbf M\mathbf x=\mathbf q$ has no solutions.

## Reading

### Separate existence from uniqueness

In $Mx=b$, the matrix $M$ contains the coefficients of the equations. It has one row per equation and one column per unknown. Write its size as $m\times n$, where $m$ counts the rows and $n$ counts the columns. The vector $x$ holds the unknowns. The vector $b$ holds the right-hand sides.

To calculate $Mx$, multiply each column of $M$ by its entry in $x$. Add these scaled columns. The **column space** contains all the outputs that these combinations can produce. A system is **consistent** if it has a solution. This occurs when $b$ is in the column space.

![The columns point along one line; their linear combinations fill that line.](assets/term-cues/column-space.png)
![One target lies on the attainable line while another lies outside it.](assets/term-cues/consistent.png)

Elimination adds a multiple of one equation to another. Apply this operation to both sides. The goal is a staircase of leading coefficients. If necessary, swap equations to move a nonzero coefficient into position.

A **pivot** is the first nonzero coefficient in a row of the staircase. The **rank** is the number of pivots in the coefficient matrix.

![In the staircase matrix, highlighted coefficients show where the two pivot rows begin.](assets/term-cues/pivot.png)
![Two highlighted columns lead to two steps; the zero row adds no step.](assets/term-cues/rank.png)

### Change the right side and reuse the row operation

Use the same left sides $x+2y$ and $2x+4y$ with two choices for $b$. In each case, subtract twice row 1 from row 2. The coefficients of $x$ and $y$ in row 2 become zero.

![Elimination gives a redundant row for b=(3,6) and a contradiction for b=(3,7)](assets/elimination.jpg)

For $b=(3,6)$, the new row is $0=0$. Choose any real number $t$ for $y$. The first equation gives $x=3-2t$. The pairs $(3,0)$ and $(1,1)$ both work. For $b=(3,7)$, the new row is $0=1$. Thus the system has no solution.

Both systems have one pivot in the coefficient matrix. In a consistent system, each column without a pivot gives a **free variable**. You can choose any real value for it. To find the other variables, solve the pivot equations from the bottom row up. This is back substitution.

![Three points on the solution line show that different values of y give different solutions.](assets/term-cues/free-variable.png)

### Count the solutions from the pivots

The **nullspace** contains all vectors $z$ for which $Mz=0$. If $x_0$ solves $Mx=b$, then $M(x_0+z)=b+0=b$. Thus $x_0+z$ also solves the system. If two vectors solve the system, subtract them. Their outputs subtract to $b-b=0$, so their difference is in the nullspace.

![Several input vectors on a line map to the same zero output.](assets/term-cues/nullspace.png)

Let $r$ be the rank. There are $n-r$ columns without pivots. If the system is consistent and $n-r=0$, there is one solution. If the system is consistent and $n-r>0$, there are infinitely many solutions. Changing $b$ can make the system inconsistent. It cannot change the number of pivots in $M$.

### Check a system with more rows than columns

![The inputs 2 and 3 give output coordinates 2, 3, and 5. A target with third coordinate 6 lies outside the column space.](assets/matrix-targets.png)

Use the left sides $x$, $y$, and $x+y$. For the right side $(2,3,5)$, the first two equations give $x=2$ and $y=3$. The last equation gives $2+3=5$, so this pair is the sole solution. For the right side $(2,3,6)$, the first two equations give the same pair. The last equation would require $2+3=6$, so the system has no solution.

## Practice

1. For $x+3y=4$ and $2x+6y=8$, give two solutions and identify the free variable.
2. Eliminate $x$ in $x+3y=4$ and $2x+6y=9$. State what the resulting row implies.
3. A consistent $2\times4$ system has two pivots. Give its solution count and number of free variables.
4. For left sides $x$, $2y$, $x+y$, construct one attainable and one unattainable right side.
5. If $Mx=b$ has a unique solution, explain why $Mx=c$ cannot have two distinct solutions.
