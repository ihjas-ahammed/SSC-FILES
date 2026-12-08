# What a projection keeps

## Previous-year question

Let $\mathbb{R}$ be the set of real numbers, $U$ be a subspace of $\mathbb{R}^3$ and $M\in\mathbb{R}^{3\times 3}$ be the matrix corresponding to the projection on to the subspace $U$.

Which of the following statements is/are **TRUE**?

- (A) If $U$ is a 1-dimensional subspace of $\mathbb{R}^3$, then the null space of $M$ is a 1-dimensional subspace.
- (B) If $U$ is a 2-dimensional subspace of $\mathbb{R}^3$, then the null space of $M$ is a 1-dimensional subspace.
- (C) $M^2=M$
- (D) $M^3=M$

## Reading

### Measure a subspace with a basis

A vector in $\mathbb{R}^3$ has three real coordinates. A subspace of $\mathbb{R}^3$ contains the zero vector. It also contains every linear combination $cu+dv$ of its vectors $u$ and $v$. Lines and planes through the origin are subspaces.

A **basis** of a subspace is a list of vectors with two properties. The vectors are independent: no vector in the list is a combination of the others. The vectors span the subspace: their combinations give every vector of the subspace.

![Two arrows from one corner span a floor tile.](assets/term-cues/basis.jpg)

The **dimension** of a subspace is the number of vectors in a basis. Every basis of the same subspace has the same number of vectors. The $z$ axis has the basis $(0,0,1)$ and dimension 1. The $xy$ plane has the basis $(1,0,0)$, $(0,1,0)$ and dimension 2. The whole space $\mathbb{R}^3$ has dimension 3.

![A dot, a rod, a sheet and a cube in a row.](assets/term-cues/dimension.jpg)

==Example.== The plane $x+2y+3z=0$ goes through the origin. Choose $y=1,z=0$ to get $(-2,1,0)$. Choose $y=0,z=1$ to get $(-3,0,1)$. These two vectors form a basis, so the plane has dimension 2.

### Drop a vector onto a subspace

Two vectors $u$ and $v$ are **orthogonal** if their dot product is zero, $u^{T}v=0$. They make a right angle.

![Two rods meet at a right angle.](assets/term-cues/orthogonal.jpg)

The **projection** of a vector $b$ onto a subspace $U$ is the vector $p$ in $U$ that is closest to $b$. The error $e=b-p$ is orthogonal to every vector in $U$. Think of light that falls straight down onto a floor. The shadow of an arrow is its projection onto the floor.

![An arrow casts its shadow straight down onto a floor.](assets/term-cues/projection.jpg)

A **projection matrix** $P$ gives the projection of every vector: $p=Pb$. If $P$ projects onto a subspace of $\mathbb{R}^3$, it is a $3\times3$ matrix.

![A machine takes a slanted arrow and puts out a flat arrow on the floor.](assets/term-cues/projection-matrix.jpg)

### Worked example: a vector, the floor and the vertical axis

![A slanted arrow from the corner of a room, its shadow on the floor, and its height on the vertical axis.](assets/teach-room.jpg)

Start with $b=(2,3,4)$. Its projection onto the $z$ axis is $p_1=(0,0,4)$. Its projection onto the $xy$ plane is $p_2=(2,3,0)$. The matrices that give these projections are

$$P_1=\begin{bmatrix}0&0&0\\0&0&0\\0&0&1\end{bmatrix},\qquad P_2=\begin{bmatrix}1&0&0\\0&1&0\\0&0&0\end{bmatrix}.$$

$P_1$ keeps the $z$ component of every vector. $P_2$ keeps the $x$ and $y$ components. The two parts add back to $b$: $p_1+p_2=b$. The matrices add to the identity: $P_1+P_2=I$.

### Build the matrix for a line

Let a line through the origin have the direction $a$. The projection of $b$ is a multiple $p=\hat{x}\,a$. The error $b-\hat{x}a$ must be orthogonal to $a$:

$$a^{T}(b-\hat{x}a)=0 \quad\Longrightarrow\quad \hat{x}=\frac{a^{T}b}{a^{T}a},\qquad p=\frac{a^{T}b}{a^{T}a}\,a .$$

Write $p=\dfrac{a\,a^{T}}{a^{T}a}\,b$. ==The projection matrix onto the line is $P=\dfrac{a\,a^{T}}{a^{T}a}$.== It is a column times a row, divided by the number $a^{T}a$.

![A vector, its foot on a line, and a dashed error at a right angle to the line.](assets/teach-line.jpg)

==Example.== Take $a=(1,2,2)$ and $b=(1,1,1)$. Then $a^{T}b=5$ and $a^{T}a=9$. So $p=\tfrac59(1,2,2)$ and $e=b-p=\left(\tfrac49,-\tfrac19,-\tfrac19\right)$. Check: $a^{T}e=\tfrac49-\tfrac29-\tfrac29=0$. The matrix is

$$P=\frac19\begin{bmatrix}1&2&2\\2&4&4\\2&4&4\end{bmatrix}.$$

For a subspace with independent basis vectors in the columns of a matrix $A$, the same idea gives $P=A(A^{T}A)^{-1}A^{T}$.

### Project twice

The vector $Pb$ is already in $U$. Its projection is itself, so $P(Pb)=Pb$ for every $b$. Thus ==$P^2=P$==. A matrix with $P^2=P$ is **idempotent**: a second application changes nothing.

![An arrow on the floor has a shadow equal to itself.](assets/term-cues/idempotent.jpg)

For a line, check the algebra. The middle factor $a^{T}a$ is a number:

$$P^2=\frac{a\,(a^{T}a)\,a^{T}}{(a^{T}a)^2}=\frac{a\,a^{T}}{a^{T}a}=P.$$

Higher powers follow. $P^3=P^2P=PP=P^2=P$. For $P_2$ above, each diagonal entry is $1$ or $0$, and $1^2=1$, $0^2=0$. Also $I-P$ is a projection. It gives the error part $e=b-p$.

### Count what the projection sends to zero

The **nullspace** of a matrix $M$, written $N(M)$, is the set of all vectors $x$ with $Mx=0$. It is a subspace.

![Vertical arrows cast only a dot of shadow.](assets/term-cues/nullspace.jpg)

The **orthogonal complement** $U^{\perp}$ of a subspace $U$ contains every vector that is orthogonal to all vectors of $U$. In $\mathbb{R}^3$, $\dim U+\dim U^{\perp}=3$. The complement of a plane through the origin is its normal line. The complement of a line is the plane at a right angle to it.

![A floor tile and a pole through it at a right angle.](assets/term-cues/orthogonal-complement.jpg)

For an orthogonal projection onto $U$, $Px=0$ exactly when $x$ has no part in $U$. ==So $N(P)=U^{\perp}$.==

The **rank** of a matrix is the dimension of its column space, the set of all outputs $Mx$. For a projection onto $U$, every output is in $U$. Every $u$ in $U$ is an output, since $Pu=u$. So the rank equals $\dim U$.

![Three arrows lie in one flat sheet: only two directions.](assets/term-cues/rank.jpg)

The counting rule for an $m\times n$ matrix of rank $r$ gives $\dim N(M)=n-r$. ==For a $3\times3$ projection onto $U$, $\dim N(M)=3-\dim U$.== The rule uses only the rank, so it holds for any matrix with $M^2=M$ whose outputs fill $U$.

==Example.== $P_1$ projects onto the $z$ axis, with dimension 1. Its nullspace is the $xy$ plane, with dimension 2. $P_2$ projects onto the $xy$ plane, with dimension 2. Its nullspace is the $z$ axis, with dimension 1. The projection onto the line through $(1,2,2)$ has the nullspace $x+2y+2z=0$, a plane of dimension 2.

!!Check.!! Do not confuse $U$ with the nullspace. A projection keeps $U$ and sends $U^{\perp}$ to zero. A small $U$ gives a large nullspace.

## Practice

1. Let $P=\begin{bmatrix}1&0&0\\0&0&0\\0&0&0\end{bmatrix}$. Name the subspace $U$ that $P$ projects onto. Find the nullspace of $P$ and its dimension. Check that $P^2=P$.
2. Let $a=(1,1,0)$ and $b=(3,1,5)$. Find $P=\dfrac{aa^{T}}{a^{T}a}$, the projection $p=Pb$ and the error $e=b-p$. Check that $a^{T}e=0$.
3. Let $U$ be the plane $x+y+z=0$ in $\mathbb{R}^3$. Find a basis of $U$ and its dimension. The matrix $M$ projects onto $U$. Find the nullspace of $M$ and its dimension.
4. A $3\times3$ matrix $P$ has $P^2=P$. Show that $P^3=P$. Expand $(I-P)^2$ and show that it equals $I-P$.
