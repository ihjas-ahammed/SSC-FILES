# One matrix, different solution counts

## Previous-year question

Which of the following statements is/are TRUE? Note: $\mathbb R$ denotes the set of real numbers.

- (A) There exist $M\in\mathbb R^{3\times3}$, $p\in\mathbb R^3$, and $q\in\mathbb R^3$ such that $Mx=p$ has a unique solution and $Mx=q$ has infinite solutions.
- (B) There exist $M\in\mathbb R^{3\times3}$, $p\in\mathbb R^3$, and $q\in\mathbb R^3$ such that $Mx=p$ has no solutions and $Mx=q$ has infinite solutions.
- (C) There exist $M\in\mathbb R^{2\times3}$, $p\in\mathbb R^2$, and $q\in\mathbb R^2$ such that $Mx=p$ has a unique solution and $Mx=q$ has infinite solutions.
- (D) There exist $M\in\mathbb R^{3\times2}$, $p\in\mathbb R^3$, and $q\in\mathbb R^3$ such that $Mx=p$ has a unique solution and $Mx=q$ has no solutions.

## Reading

### Separate existence from uniqueness

In an $m\times n$ system $Mx=b$, there are $m$ equations and $n$ unknowns. The **column space** is the collection of attainable right-hand sides $Mx$. A system is **consistent** when $b$ is attainable. In elimination a **pivot** is the leading nonzero coefficient in a nonzero echelon row. The **rank** is the number $r$ of pivots.

### Change the right side and reuse the row operation

Use the same left sides $x+2y$ and $2x+4y$ with two different choices of $b$. In both cases subtract twice row 1 from row 2.

![Elimination gives a redundant row for b=(3,6) and a contradiction for b=(3,7)](assets/elimination.jpg)

For $(3,6)$, any $y=t$ works if $x=3-2t$. For example $(3,0)$ and $(1,1)$ both work. For $(3,7)$ the contradiction $0=1$ makes every candidate fail. Both coefficient matrices have the same one pivot. In any consistent system, each nonpivot column gives a free variable. Over the reals, a free variable yields infinitely many solutions. A pivot in every column instead gives one solution.

### Why a unique solution rules out a pair elsewhere

The **nullspace** consists of vectors $z$ with $Mz=0$. If $x_0$ solves $Mx=b$, every $x_0+z$ also solves it. Conversely, the difference of any two solutions is a nullspace vector. So changing $b$ can remove all solutions. Among attainable right-hand sides, the number of free variables stays $n-r$.

For a tall example use left sides $x$, $y$, $x+y$. With right side $(2,3,5)$ the first two equations determine $(2,3)$ and the last checks it. With $(2,3,6)$ the last fails.

## Practice

1. For $x+3y=4$ and $2x+6y=8$, give two solutions and identify the free variable.
2. Replace $8$ by $9$ in Exercise 1. Show the contradictory row.
3. A consistent $2\times4$ system has two pivots. Give its solution count and number of free variables.
4. For left sides $x$, $2y$, $x+y$, construct one attainable and one unattainable right side.
5. If $Mx=b$ has a unique solution, explain why $Mx=c$ cannot have two distinct solutions.
