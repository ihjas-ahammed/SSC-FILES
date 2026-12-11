# Test the all-ones vector

## Previous-year question

The sum of the elements in each row of $A\in\mathbb{R}^{n\times n}$ is 1. If

$$B=A^{3}-2A^{2}+A,$$

which one of the following statements is correct (for $x\in\mathbb{R}^{n}$)?

- (A) The equation $Bx=0$ has no solution
- (B) The equation $Bx=0$ has exactly two solutions
- (C) The equation $Bx=0$ has infinitely many solutions
- (D) The equation $Bx=0$ has a unique solution

## Reading

### Multiply a matrix by a vector, one row at a time

A **matrix** is a rectangular array of numbers, its entries. When $A$ has $m$ rows and $n$ columns, it is an "$m$ by $n$" matrix. The entry in row $i$ and column $j$ is $a_{ij}$. The set of all real $n$ by $n$ matrices is $\mathbb R^{n\times n}$, and a vector $x\in\mathbb R^{n}$ has $n$ real components.

![A grid of coloured tiles in rows and columns, with one tile lifted out of its place.](assets/term-cues/matrix.jpg)

> [check 1]
> A matrix has 3 rows and 4 columns. Which description is correct?
> (a) 4 by 3  (b) 3 by 4  (c) 7 by 1  (d) 12 by 1

The **dot product** of two vectors with the same number of components multiplies the matching components and adds the results. For example, $(1,2,3)\cdot(4,5,6)=4+10+18=32$.

![Two rows of beads face each other; matching pairs are joined, and the pair results drop into one cup.](assets/term-cues/dot-product.jpg)

> [check 2]
> What is $(2,-1,3)\cdot(4,0,1)$?
> (a) 5  (b) 11  (c) 8  (d) 3

==Multiply $Ax$ by rows.== Component $i$ of $Ax$ is the dot product of row $i$ of $A$ with $x$. For example,

$$\begin{bmatrix}1&2\\3&4\end{bmatrix}\begin{bmatrix}5\\6\end{bmatrix}=\begin{bmatrix}(1,2)\cdot(5,6)\\(3,4)\cdot(5,6)\end{bmatrix}=\begin{bmatrix}17\\39\end{bmatrix}.$$

> [check 3]
> What is $\begin{bmatrix}2&0\\1&3\end{bmatrix}\begin{bmatrix}1\\2\end{bmatrix}$?
> (a) $(2,7)$  (b) $(2,6)$  (c) $(4,3)$  (d) $(3,5)$

### The all-ones vector adds up each row

Take $A=\begin{bmatrix}0.2&0.8\\0.5&0.5\end{bmatrix}$ and multiply it by $(1,1)$. Row 1 gives $0.2+0.8=1$ and row 2 gives $0.5+0.5=1$, so the result is $(1,1)$ again.

The **all-ones vector** $\mathbf 1=(1,1,\dots,1)$ has every component equal to 1. The dot product of a row with $\mathbf 1$ adds the entries of the row. This sum is the **row sum**. So ==$A\mathbf 1$ is the vector of the row sums of $A$==. If every row sum of $A$ is the same number $s$, then $A\mathbf 1=s\mathbf 1$.

![A stick with a 1 bead in every slot; each row of tiles that it meets drops all its tiles into one cup.](assets/term-cues/all-ones-vector.jpg)

> [check 4]
> Let $M=\begin{bmatrix}2&5&-1\\0&3&3\\4&4&-2\end{bmatrix}$. What is $M\mathbf 1$, with $\mathbf 1$ the all-ones vector?
> (a) $(6,6,6)$  (b) $(6,12,2)$  (c) $(2,5,-1)$  (d) $(1,1,1)$

Each row of a matrix has its own **row sum**: add the entries along that row.

![Three rows of tiles, and at the right end of each row a stack that holds all the tiles of that row.](assets/term-cues/row-sum.jpg)

> [check 5]
> Which matrix gives $P\mathbf 1=\mathbf 1$, with $\mathbf 1=(1,1)$?
> (a) $\begin{bmatrix}1&1\\0&1\end{bmatrix}$  (b) $\begin{bmatrix}0.3&0.7\\0.9&0.1\end{bmatrix}$  (c) $\begin{bmatrix}0.5&0\\0&0.5\end{bmatrix}$  (d) $\begin{bmatrix}1&0\\1&1\end{bmatrix}$

A **weighted average** of numbers $x_1,\dots,x_n$ uses weights $w_1,\dots,w_n$ that are not negative and add to 1. It is $w_1x_1+\dots+w_nx_n$. For example, with weights $0.25$ and $0.75$, the weighted average of 4 and 8 is $0.25\cdot4+0.75\cdot8=7$.

![A see-saw with a small weight on one side and a big weight on the other; the balance point sits nearer the big weight.](assets/term-cues/weighted-average.jpg)

> [check 6]
> What is the weighted average $0.3\cdot5+0.7\cdot5$?
> (a) 3.5  (b) 5  (c) 10  (d) 1.5

> [look] A weighted average of equal numbers
> $$\begin{aligned}w_1c+w_2c+\dots+w_nc&=(w_1+w_2+\dots+w_n)\,c &&\text{take out }c\\ &=1\cdot c=c &&\text{weights add to }1\end{aligned}$$

![Three pots of the same blue paint feed three mixing bowls through pipes of different widths, and every bowl comes out the same blue.](assets/teach-paint.jpg)

So if the entries of each row are not negative and add to 1, each component of $Ax$ is a weighted average of the components of $x$. A vector with equal components, such as $\mathbf 1$, then comes out unchanged.

### Powers of a matrix keep the all-ones vector

The **matrix power** $A^{2}$ is $AA$, and $A^{3}$ is $AAA$. The ==associative law== $(AB)C=A(BC)$ lets us multiply in any grouping, so $A^{2}x=A(Ax)$: multiply by $A$, then by $A$ again.

![A vector passes through the same machine two times in a row and changes a little each time.](assets/term-cues/matrix-power.jpg)

> [look] If $A\mathbf 1=s\mathbf 1$, then $A^{2}\mathbf 1=s^{2}\mathbf 1$
> $$\begin{aligned}A^{2}\mathbf 1&=A(A\mathbf 1) &&\text{associative law}\\ &=A(s\mathbf 1)=s(A\mathbf 1) &&\text{every row sum is }s\\ &=s(s\mathbf 1)=s^{2}\mathbf 1 &&\text{use the row sums again}\end{aligned}$$

Here $\mathbf 1$ is the all-ones vector and $s$ is the common row sum. One more step of the same kind gives $A^{3}\mathbf 1=s^{3}\mathbf 1$.

> [check 7]
> Every row of a matrix $A$ adds to 2. What is $A^{2}\mathbf 1$?
> (a) $2\mathbf 1$  (b) $4\mathbf 1$  (c) $\mathbf 1$  (d) $8\mathbf 1$

> [check 8]
> Every row of a matrix $A$ adds to 3. What is $A^{3}\mathbf 1$?
> (a) $9\mathbf 1$  (b) $3\mathbf 1$  (c) $27\mathbf 1$  (d) $6\mathbf 1$

The **identity matrix** $I$ has 1 in each place on the main diagonal and 0 everywhere else. For every $x$, $Ix=x$, so each row sum of $I$ is 1.

![A clear window frame through which an arrow passes without any change.](assets/term-cues/identity-matrix.jpg)

> [check 9]
> What is $(3I)\mathbf 1$ for the 4 by 4 identity matrix $I$?
> (a) $(3,0,0,0)$  (b) $(3,3,3,3)$  (c) $(1,1,1,1)$  (d) $(12,12,12,12)$

A **matrix polynomial** is a sum of powers of $A$ with number coefficients, such as $C=A^{2}-5A+6I$. Matrix multiplication spreads over a sum, so $Cx=A^{2}x-5Ax+6x$.

![Three machines in parallel, each a different number of passes through the same box, feed one adding tray.](assets/term-cues/matrix-polynomial.jpg)

> [check 10]
> Every row of a 3 by 3 matrix $A$ adds to 2, and $C=A^{2}-5A+6I$. What is $C\mathbf 1$?
> (a) $12\mathbf 1$  (b) $\mathbf 1$  (c) $0$, the zero vector  (d) $-6\mathbf 1$

> [check 11]
> Every row of a 3 by 3 matrix $A$ adds to 3, and $D=A^{2}-2A$. What is $D\mathbf 1$?
> (a) $0$  (b) $3\mathbf 1$  (c) $9\mathbf 1$  (d) $-3\mathbf 1$

### Solutions of Ax = 0: the nullspace

An equation $Ax=0$, with zero on the right side, is a **homogeneous equation**. It always has the **zero solution** $x=0$, because $A0=0$. A solution $x\neq0$ is a nonzero solution.

![A balance scale with an empty right pan marked zero, the target of every homogeneous equation.](assets/term-cues/homogeneous-equation.jpg)
![A seesaw that stays level when nothing sits on it.](assets/term-cues/zero-solution.jpg)

> [check 12]
> $A$ is any 5 by 5 matrix. Which vector always solves $Ax=0$?
> (a) $\mathbf 1$  (b) the zero vector  (c) the first column of $A$  (d) no vector

The **nullspace** $N(A)$ of a matrix $A$ consists of all solutions to $Ax=0$. If $x$ and $y$ are in the nullspace, then $x+y$ and $cx$ are also in the nullspace, for every number $c$.

![A press flattens some arrows to a single dot at the origin, while other arrows pass through unchanged.](assets/term-cues/nullspace.jpg)

> [check 13]
> $Ax=0$ and $Ay=0$. Which vector must also be in $N(A)$?
> (a) $x+y$  (b) $x+\mathbf 1$  (c) $x-\mathbf 1$  (d) none of these

> [look] Sums and multiples stay in the nullspace
> $$\begin{aligned}A(x+y)&=Ax+Ay=0+0=0 &&\text{both solve }Ax=0\\ A(cx)&=c(Ax)=c\,0=0 &&\text{a number moves out}\end{aligned}$$

So one nonzero solution $x$ gives a whole line of solutions $cx$. The points $x$, $2x$, $3x$, $\dots$ are all different, and there is no end to them.

![The line x₁ + 2x₂ = 0 through the origin, with the points −s, s and 2s marked on it.](assets/setup-nullline.png)

Let $A=\begin{bmatrix}1&2\\3&6\end{bmatrix}$. The second row is 3 times the first, so $Ax=0$ is only one equation, $x_1+2x_2=0$. Choose $x_2=1$; then $x_1=-2$. This *special solution* $s=(-2,1)$ is one point of the line; all multiples $cs$ are on it.

> [check 14]
> For this $A$, is $(-4,2)$ in $N(A)$?
> (a) yes  (b) no

> [check 15]
> For this $A$, is $(2,1)$ in $N(A)$?
> (a) yes  (b) no

> [check 16]
> For this $A$, how many solutions does $Ax=0$ have?
> (a) none  (b) one  (c) two  (d) infinitely many

### Invertible or singular

A square matrix $A$ is **invertible** if a matrix $A^{-1}$ exists with $A^{-1}A=I$ and $AA^{-1}=I$. Then $Ax=0$ has only the zero solution, and $N(A)$ is only the zero vector.

![A key turns in a lock and turns back again, and the door returns to how it was.](assets/term-cues/invertible.jpg)

> [check 17]
> Which matrix is invertible?
> (a) $\begin{bmatrix}1&2\\2&4\end{bmatrix}$  (b) $\begin{bmatrix}1&0\\0&2\end{bmatrix}$  (c) $\begin{bmatrix}0&0\\0&1\end{bmatrix}$  (d) $\begin{bmatrix}1&1\\1&1\end{bmatrix}$

A square matrix that is not invertible is **singular**. If $Ax=0$ for a nonzero vector $x$, then $A$ has no inverse.

![A machine that squashes a whole line of arrows to one dot, so nothing can rebuild them.](assets/term-cues/singular.jpg)

> [check 18]
> A square matrix $S$ gives $S(2,-1)=(0,0)$. Is $S$ invertible?
> (a) yes  (b) no

> [look] A nonzero solution blocks an inverse
> $$\begin{aligned}x&=A^{-1}(Ax) &&\text{if }A^{-1}\text{ exists}\\ &=A^{-1}0=0 &&\text{as }Ax=0\\ &\text{but }x\neq0 &&\text{so no }A^{-1}\end{aligned}$$

When all rows of a matrix add to zero, the row-sum rule gives a nonzero solution at once. A clear signal: such a matrix cannot be inverted.

> [check 19]
> Every row of a 3 by 3 matrix $K$ adds to 0. Which vector is in $N(K)$?
> (a) $(1,1,1)$  (b) $(1,0,0)$  (c) $(0,0,1)$  (d) $(1,2,3)$

> [check 20]
> For the same $K$ (every row adds to 0), is $K$ invertible?
> (a) yes  (b) no

### How many solutions can a linear system have

A system $Ax=b$ has one of three numbers of solutions. A system of lines in the plane shows each form.

==Form 1: exactly one solution.== Two lines cross at one point.

![Two straight roads cross at exactly one point.](assets/term-cues/one-solution.jpg)

> [check 21]
> A 3 by 3 matrix $P$ is invertible. How many solutions does $Px=0$ have?
> (a) none  (b) one  (c) three  (d) infinitely many

==Form 2: infinitely many solutions.== The two lines are the same line.

![Two roads lie exactly on top of each other along their whole length.](assets/term-cues/infinitely-many-solutions.jpg)

> [check 22]
> The equation $Rx=b$ has two different solutions $u$ and $v$. How many solutions does it have?
> (a) exactly two  (b) exactly three  (c) infinitely many  (d) it depends on $b$

> [look] Two solutions give infinitely many
> $$\begin{aligned}Au=b,\ Av&=b &&\text{two different solutions}\\ A(v-u)&=b-b=0 &&v-u\text{ is in }N(A)\\ A\bigl(u+c(v-u)\bigr)&=b+0=b &&\text{for every number }c\end{aligned}$$

==Form 3: no solution.== The two lines are parallel and never meet. This form needs $b\neq0$, because $x=0$ always solves a homogeneous equation.

![Two straight parallel roads that never meet.](assets/term-cues/no-solution.jpg)

> [check 23]
> Does $\begin{bmatrix}1&1\\1&1\end{bmatrix}x=\begin{bmatrix}1\\2\end{bmatrix}$ have a solution?
> (a) yes, one  (b) yes, infinitely many  (c) no

The complete solution of $Ax=b$ is one particular solution plus any vector of the nullspace: $x=x_p+x_n$. So the nullspace $N(A)$ decides between "exactly one" and "infinitely many" whenever a solution exists.

## Check answers

1. **(b)** Rows come first: 3 by 4.
2. **(b)** $8+0+3=11$.
3. **(a)** Row 1: $2\cdot1+0\cdot2=2$. Row 2: $1\cdot1+3\cdot2=7$.
4. **(a)** The row sums are $2+5-1=6$, $0+3+3=6$, $4+4-2=6$. So $M\mathbf 1=6\mathbf 1$.
5. **(b)** Both rows add to 1: $0.3+0.7=1$ and $0.9+0.1=1$.
6. **(b)** The weights add to 1 and both numbers are 5.
7. **(b)** $s^{2}=2^{2}=4$.
8. **(c)** $s^{3}=3^{3}=27$.
9. **(b)** $I\mathbf 1=\mathbf 1$, so $(3I)\mathbf 1=3\mathbf 1$.
10. **(c)** $C\mathbf 1=A^{2}\mathbf 1-5A\mathbf 1+6\mathbf 1=(4-10+6)\mathbf 1=0$.
11. **(b)** $D\mathbf 1=(9-6)\mathbf 1=3\mathbf 1$, which is not zero.
12. **(b)** $A0=0$ for every matrix.
13. **(a)** $A(x+y)=Ax+Ay=0+0=0$.
14. **(a)** $-4+2\cdot2=0$. It is $2s$.
15. **(b)** $2+2\cdot1=4\neq0$.
16. **(d)** Every multiple $cs$ is a solution.

    ![The nullspace line with the points −s, s and 2s, and the point (2, 1) off the line.](assets/worked-nullline.png)

17. **(b)** Its inverse has $1$ and $\tfrac12$ on the diagonal. The others send a nonzero vector to zero: (a) sends $(2,-1)$, (c) sends $(1,0)$ and (d) sends $(1,-1)$.
18. **(b)** $(2,-1)$ is a nonzero solution of $Sx=0$, so $S$ is singular.
19. **(a)** $K(1,1,1)$ is the vector of row sums, which is $(0,0,0)$.
20. **(b)** $K$ has the nonzero solution $(1,1,1)$, so it has no inverse.
21. **(b)** An invertible matrix has only the zero solution.
22. **(c)** $v-u$ is a nonzero vector of $N(R)$, and $u+c(v-u)$ is a solution for every number $c$.
23. **(c)** The two rows ask $x_1+x_2=1$ and $x_1+x_2=2$ at once, which is impossible.

## Practice

1. A 3 by 3 magic matrix $M_3$ has the entries $1,2,\dots,9$, and all its rows, columns and diagonals add to 15. The first row could be $8,3,4$. What is $M_3$ times $(1,1,1)$? What is $M_4$ times $(1,1,1,1)$ if a 4 by 4 magic matrix has the entries $1,\dots,16$?
2. Let $A=\begin{bmatrix}1&-1&0\\0&1&-1\\-1&0&1\end{bmatrix}$. (a) Show that every row adds to 0. (b) Give one nonzero vector in $N(A)$. (c) Is $A$ invertible? Give a reason. (d) Describe all solutions of $Ax=0$.
3. Every row of a 3 by 3 matrix $A$ adds to 4. Let $C=A^{2}-3A-4I$. (a) Find $C\mathbf 1$. (b) How many solutions does $Cx=0$ have? (c) Is $C$ invertible? (d) Factor $C$ as $(A-4I)(A+I)$ and use $(A-4I)\mathbf 1$ to check your answer to (a).
4. The vectors $u=(1,0,2)$ and $v=(3,1,2)$ both solve $Ax=b$. (a) Show that $w=v-u$ solves $Ax=0$. (b) Write three more solutions of $Ax=b$. (c) Can $Ax=b$ have exactly two solutions? Explain.
