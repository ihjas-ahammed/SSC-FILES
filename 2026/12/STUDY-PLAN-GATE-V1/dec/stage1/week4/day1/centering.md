# Subtract the mean, twice changes nothing

## Previous-year question

Let $M=\left(I_n-\dfrac{1}{n}\mathbf{1}\mathbf{1}^T\right)$ be a matrix, where $\mathbf{1}=(1,1,1,\dots,1)^T\in\mathbb{R}^n$ and $I_n$ is the identity matrix of order $n$.

Which of the following options is/are correct?

- (A) $M^T=M$
- (B) $M^2=I_n$
- (C) $Trace(M)=n$
- (D) $M$ is a projection matrix

## Reading

### The all-ones matrix takes the mean

The **ones vector** $\mathbf{1}\in\mathbb{R}^n$ is ==the column of $n$ ones, $(1,1,\dots,1)^T$.== Its use: $\mathbf{1}^Tx=x_1+x_2+\dots+x_n$ is the **sum** of the entries of $x$, and $\mathbf{1}^T\mathbf{1}=n$.

![A vertical column of identical small brass weights stacked in a slim rack.](assets/term-cues/ones-vector.jpg)

> [check 1]
> $x=(2,5,8)^T$. What is $\mathbf{1}^Tx$?
> (a) 3  (b) 15  (c) 40  (d) 5

The **outer product** $uv^T$ of two columns $u,v\in\mathbb{R}^n$ is ==the $n\times n$ matrix whose entry $(i,j)$ is $u_iv_j$.== It is a column times a row, so its rank is 1 (when $u,v\ne0$). For $u=v=\mathbf{1}$ every entry is $1\cdot1=1$: $\mathbf{1}\mathbf{1}^T$ is the all-ones matrix, often written $J$.

![A square grid made by crossing a row of threads with a column of threads, every crossing tied with an identical knot.](assets/term-cues/outer-product.jpg)

> [look] The all-ones matrix for n = 3
> $$\mathbf{1}\mathbf{1}^T=\begin{bmatrix}1\\1\\1\end{bmatrix}\begin{bmatrix}1&1&1\end{bmatrix}=\begin{bmatrix}1&1&1\\1&1&1\\1&1&1\end{bmatrix}$$
> Each row of $\mathbf{1}\mathbf{1}^T x$ is $\mathbf{1}^Tx$, the sum of the entries of $x$.

> [check 2]
> For $u=(1,2)^T$ and $v=(3,1)^T$, what is the entry $(2,1)$ of $uv^T$?
> (a) 3  (b) 2  (c) 1  (d) 6

The **mean** of $x$ is ==$\bar{x}=\dfrac{1}{n}\mathbf{1}^Tx$, the sum divided by $n$.== So $\dfrac{1}{n}\mathbf{1}\mathbf{1}^Tx=\mathbf{1}\big(\tfrac1n\mathbf{1}^Tx\big)=\bar{x}\,\mathbf{1}$: the matrix $\tfrac1n\mathbf{1}\mathbf{1}^T$ turns every vector into the vector whose every entry is its mean.

![Blocks of different heights with a single gold thread stretched level across them at their middle height.](assets/term-cues/mean.jpg)

> [check 3]
> $x=(2,4,9)^T$. What is $\tfrac13\mathbf{1}\mathbf{1}^Tx$?
> (a) $(2,4,9)^T$  (b) $(15,15,15)^T$  (c) $(5,5,5)^T$  (d) $(\tfrac23,\tfrac43,3)^T$

**Centering** a vector means ==subtracting its mean from every entry==: $x-\bar{x}\,\mathbf{1}$. As a matrix product,

$$x-\bar{x}\,\mathbf{1}=x-\tfrac1n\mathbf{1}\mathbf{1}^Tx=\Big(I_n-\tfrac1n\mathbf{1}\mathbf{1}^T\Big)x=Mx \tag{1}$$

So $M$ is the **centering matrix**. The entries of a centered vector always add to 0: $\mathbf{1}^T(x-\bar{x}\mathbf{1})=n\bar{x}-\bar{x}\,n=0$.

![The same blocks standing on a level line through their middle: parts above the line green, parts below red.](assets/term-cues/centering.jpg)

![Three bars of heights 2, 4, 9 with a dashed line at the mean 5; beside them the centered bars −3, −1, 4 above and below zero.](assets/setup-centering.png)

> [check 4]
> $x=(2,4,9)^T$, $n=3$. What is $Mx$?
> (a) $(-3,-1,4)^T$  (b) $(3,1,-4)^T$  (c) $(0,2,7)^T$  (d) $(-1,1,6)^T$

> [check 5]
> What is $M\mathbf{1}$, for the centering matrix $M$ of order $n$?
> (a) $\mathbf{1}$  (b) $n\,\mathbf{1}$  (c) $\tfrac1n\mathbf{1}$  (d) the zero vector

> [check 6 msq]
> $M$ is the centering matrix of order 3. Which statements are true?
> (a) every diagonal entry of $M$ is $\tfrac23$  (b) every off-diagonal entry of $M$ is $-\tfrac13$  (c) $M$ has an inverse  (d) the entries of $Mx$ add to 0

### Symmetric, and the same after two steps

The **transpose** $A^T$ is ==$A$ with rows and columns exchanged: $(A^T)_{ij}=A_{ji}$.== Strang's rules (§2.7): $(A+B)^T=A^T+B^T$, $(cA)^T=cA^T$, $(AB)^T=B^TA^T$. For an outer product, $(uv^T)^T=vu^T$.

![A square tile pattern flipped over its diagonal like turning a page; the top row becomes the left column.](assets/term-cues/transpose.jpg)

A **symmetric matrix** is ==one with $A^T=A$: it looks the same reflected in its main diagonal.==

![A square tile pattern that looks the same on both sides of its diagonal line.](assets/term-cues/symmetric-matrix.jpg)

The **identity matrix** $I_n$ has ==1 on the main diagonal and 0 elsewhere==, so $I_nx=x$ and $I_nA=AI_n=A$. It is symmetric.

![A square grid of empty cells with gold tiles only along the main diagonal.](assets/term-cues/identity-matrix.jpg)

> [check 7]
> $A=\begin{bmatrix}1&2\\0&3\end{bmatrix}$. What is $A^T$?
> (a) $\begin{bmatrix}1&0\\2&3\end{bmatrix}$  (b) $\begin{bmatrix}3&2\\0&1\end{bmatrix}$  (c) $\begin{bmatrix}1&2\\0&3\end{bmatrix}$  (d) $\begin{bmatrix}0&1\\3&2\end{bmatrix}$

> [check 8]
> $u,v\in\mathbb{R}^n$ are nonzero. When is $uv^T$ surely symmetric?
> (a) always  (b) never  (c) when $u^Tv=0$  (d) when $v=u$

A matrix is **idempotent** when ==$P^2=P$: doing it twice is the same as doing it once.== Centering twice changes nothing: once the mean is 0, subtracting it again subtracts 0.

![A rubber stamp presses a mark on paper; stamping the same spot again leaves the mark unchanged.](assets/term-cues/idempotent.jpg)

> [look] Two steps of M are one step (with 1ᵀ1 = n)
> $$\begin{aligned}&(\mathbf{1}\mathbf{1}^T)(\mathbf{1}\mathbf{1}^T)=\mathbf{1}(\mathbf{1}^T\mathbf{1})\mathbf{1}^T &&\text{regroup}\\ &=n\,\mathbf{1}\mathbf{1}^T &&\mathbf{1}^T\mathbf{1}=n\\ &M^2=I-\tfrac2n\mathbf{1}\mathbf{1}^T+\tfrac1{n^2}\,n\,\mathbf{1}\mathbf{1}^T &&(I-A)^2=I-2A+A^2\\ &=I-\tfrac1n\mathbf{1}\mathbf{1}^T=M &&\tfrac2n-\tfrac1n=\tfrac1n\end{aligned}$$
> In words: $\tfrac1n\mathbf{1}\mathbf{1}^T$ is idempotent, and $I-P$ is idempotent whenever $P$ is.

> [check 9]
> $J=\mathbf{1}\mathbf{1}^T$ of order 4. What is $J^2$?
> (a) $J$  (b) $16J$  (c) $4J$  (d) $I_4$

> [check 10 msq]
> Which of these $2\times2$ matrices are idempotent?
> (a) $I_2$  (b) $\begin{bmatrix}0&1\\1&0\end{bmatrix}$  (c) $\begin{bmatrix}1&0\\0&0\end{bmatrix}$  (d) the zero matrix

> [check 11]
> $P^2=P$. Which matrix is then also idempotent?
> (a) $2P$  (b) $I-P$  (c) $P+I$  (d) $-P$

An **involution** is ==a matrix with $A^2=I$: doing it twice brings every vector back.== A swap of two coordinates is one. An idempotent matrix is an involution only if it is $I$ itself: from $P^2=P$ and $P^2=I$ we get $P=I$.

![A light switch flicked twice returns to where it started; two curved arrows make a loop.](assets/term-cues/involution.jpg)

> [check 12]
> $M$ is the centering matrix of order $n\ge2$. Is $M^2=I_n$?
> (a) yes, $M$ is symmetric  (b) yes, $M^2=M$ and so $I$  (c) no, $M\mathbf{1}=0$ but $I\mathbf{1}=\mathbf{1}$  (d) only when $n=2$

#### Check answers · The all-ones matrix takes the mean

1. **(b)** $2+5+8=15$.
2. **(d)** $u_2v_1=2\cdot3=6$.
3. **(c)** The mean is $15/3=5$, so each entry is 5.
4. **(a)** Subtract the mean 5 from each entry.
5. **(d)** The mean of $\mathbf{1}$ is 1, and $\mathbf{1}-1\cdot\mathbf{1}=0$.
6. **(a), (b), (d)** $M=I-\tfrac13J$: diagonal $1-\tfrac13$, off-diagonal $-\tfrac13$. (c) fails: $M\mathbf{1}=0$ with $\mathbf{1}\ne0$, so $M$ is singular.

### Projection, and the trace counts its dimension

Strang (§4.2): a **projection matrix** $P$ ==sends each vector $b$ to its closest point $p=Pb$ in a subspace; it satisfies $P^2=P$ and $P^T=P$.== The first property says that projecting a second time changes nothing; the second makes the error $b-Pb$ perpendicular to the subspace. Any matrix with both properties is a projection matrix.

![A lamp shines straight down on a small wire cube above a shelf; the flat shadow lies on the shelf, and a flat card on the shelf casts no new shadow.](assets/term-cues/projection-matrix.jpg)

> [look] Projection onto the line through a (Strang §4.2)
> $$\begin{aligned}&p=\frac{a^Tb}{a^Ta}\,a &&\text{closest point on the line}\\ &P=\frac{aa^T}{a^Ta} &&p=Pb\\ &a=\mathbf{1}:\ P=\tfrac1n\mathbf{1}\mathbf{1}^T &&a^Ta=n\end{aligned}$$
> So $\tfrac1n\mathbf{1}\mathbf{1}^T$ projects onto the line of constant vectors, and $M=I-\tfrac1n\mathbf{1}\mathbf{1}^T$ projects onto the perpendicular subspace $\{x:\mathbf{1}^Tx=0\}$ of vectors with mean 0. Strang: "If $P$ projects onto one subspace, $I-P$ projects onto the perpendicular subspace."

![A lamp shines straight down on a wire cube hung above a shelf; its flat square shadow lies on the shelf beside a paper square of the same shape.](assets/teach-lamp.jpg)

> [check 13]
> Which pair of properties makes $P$ a projection matrix?
> (a) $P^2=I$ and $P^T=P$  (b) $P^2=P$ and $P^T=-P$  (c) $P^2=P$ and $P^T=P$  (d) $P$ invertible, $P^T=P$

The **trace** of a square matrix is ==the sum of its diagonal entries.== It adds: $\mathrm{tr}(A-B)=\mathrm{tr}A-\mathrm{tr}B$ and $\mathrm{tr}(cA)=c\,\mathrm{tr}A$. Strang (§6.1): the trace equals the sum of the eigenvalues. A projection has eigenvalues 1 (on its subspace) and 0 (on the perpendicular one), so **the trace of a projection is the dimension of the subspace it projects onto**.

![A square grid of tiles with only the diagonal tiles lifted and stacked into a short column beside it.](assets/term-cues/trace.jpg)

> [look] The trace of M
> $$\begin{aligned}&\mathrm{tr}(I_n)=n &&n\text{ ones}\\ &\mathrm{tr}\big(\tfrac1n\mathbf{1}\mathbf{1}^T\big)=n\cdot\tfrac1n=1 &&\text{a line}\\ &\mathrm{tr}(M)=n-1 &&\text{mean-zero vectors}\end{aligned}$$

> [check 14]
> What is the trace of the centering matrix of order 5?
> (a) 5  (b) 1  (c) 0  (d) 4

> [check 15]
> $P$ is a $6\times6$ projection matrix onto a 2-dimensional subspace. What is $\mathrm{tr}(P)$?
> (a) 2  (b) 6  (c) 4  (d) 1

> [check 16]
> $P$ is a projection matrix of order $n$ and $P\ne I_n$. Which is true?
> (a) $P$ is invertible  (b) $P$ has no inverse  (c) $P^2=I_n$  (d) $\mathrm{tr}(P)=n$

> [card] Test each property of a matrix on its own
> 1. **Write $\mathbf{1}\mathbf{1}^T$ as the all-ones matrix $J$, and use $\mathbf{1}^T\mathbf{1}=n$.** Example: $J^2=nJ$.
> 2. **Symmetric: transpose each term.** $(I-cJ)^T=I-cJ^T=I-cJ$. Example: $(uv^T)^T=vu^T$.
> 3. **Idempotent: expand $P^2$ and compare with $P$.** $(I-A)^2=I-2A+A^2$. Example: $M^2=M$.
> 4. **$A^2=I$ is a different claim.** It fails as soon as $Av=0$ for some $v\ne0$. Example: $M\mathbf{1}=0$.
> 5. **Projection matrix: $P^2=P$ and $P^T=P$.** $I-P$ is one when $P$ is. Example: $\tfrac1nJ$ projects onto the line of $\mathbf{1}$.
> 6. **Trace: add the diagonal; for a projection it is the dimension.** Example: $\mathrm{tr}\,M=n-1$.

#### Check answers · Symmetric, and the same after two steps

7. **(a)** Row 1 of $A$, $(1,2)$, becomes column 1.
8. **(d)** $(uu^T)^T=uu^T$. For $u=(1,0)^T$, $v=(0,1)^T$, $uv^T$ is not symmetric.
9. **(c)** $J^2=nJ$ with $n=4$: each entry is $1+1+1+1$.
10. **(a), (c), (d)** (b) swaps the coordinates; its square is $I_2$, not itself.
11. **(b)** $(I-P)^2=I-2P+P^2=I-P$. For (a): $(2P)^2=4P\ne2P$ unless $P=0$.
12. **(c)** $M^2=M$, and $M\ne I$ because $M\mathbf{1}=0$.

## Practice

> [card] Test each property of a matrix on its own
> 1. **Write $\mathbf{1}\mathbf{1}^T$ as the all-ones matrix $J$, and use $\mathbf{1}^T\mathbf{1}=n$.** Example: $J^2=nJ$.
> 2. **Symmetric: transpose each term.** Example: $(uv^T)^T=vu^T$.
> 3. **Idempotent: expand $P^2$ and compare with $P$.** Example: $M^2=M$.
> 4. **$A^2=I$ is a different claim.** Example: $M\mathbf{1}=0$.
> 5. **Projection matrix: $P^2=P$ and $P^T=P$.** Example: $\tfrac1nJ$ projects onto the line of $\mathbf{1}$.
> 6. **Trace: add the diagonal; for a projection it is the dimension.** Example: $\mathrm{tr}\,M=n-1$.

1. [MSQ] Let $a=(1,2,2)^T$ and $P=\dfrac{aa^T}{a^Ta}$. Which of the following statements is/are correct?
   (A) $P^2=P$
   (B) $\mathrm{Trace}(P)=1$
   (C) $Pa=9a$
   (D) $P$ is symmetric
   Answer: A, B, D
   Solution: **$a^Ta=1+4+4=9$**, so $P=\tfrac19aa^T$. **(A)** $P^2=\tfrac1{81}a(a^Ta)a^T=\tfrac9{81}aa^T=P$. True. **(B)** The diagonal of $aa^T$ is $a_1^2,a_2^2,a_3^2=1,4,4$, so $\mathrm{tr}P=\tfrac{9}{9}=1$: a projection onto a line. True. **(C)** $Pa=\tfrac19a(a^Ta)=a$, not $9a$. False. **(D)** $(aa^T)^T=aa^T$. True. Answer **(A), (B), (D)**.
2. [NAT] Let $n=5$, $M=I_5-\tfrac15\mathbf{1}\mathbf{1}^T$ and $x=(3,1,4,1,6)^T$. The value of $x^TMx$ is ______ .
   Answer: 18
   Solution: **Use $M^T=M$ and $M^2=M$:** $x^TMx=x^TM^TMx=(Mx)^T(Mx)=\lVert Mx\rVert^2$. **Center.** The mean is $15/5=3$, so $Mx=(0,-2,1,-2,3)^T$. **Square and add.** $0+4+1+4+9=\mathbf{18}$. This is the sum of squared deviations from the mean, $(n-1)$ times the sample variance.
3. [MCQ] Let $u\in\mathbb{R}^n$ with $u^Tu=1$, and $H=I_n-2uu^T$. Which ONE of the following is correct?
   (A) $H^2=H$
   (B) $H^2=I_n$
   (C) $\mathrm{Trace}(H)=n$
   (D) $H^T\ne H$
   Answer: B
   Solution: **Expand.** $H^2=I-4uu^T+4u(u^Tu)u^T=I-4uu^T+4uu^T=I$. So (B) is true and $H$ is an involution (a reflection), not a projection: $H^2=I\ne H$, so (A) is false. **Trace.** $\mathrm{tr}H=n-2\,\mathrm{tr}(uu^T)=n-2u^Tu=n-2$, so (C) is false. **Transpose.** $H^T=I-2(uu^T)^T=H$, so (D) is false. Answer **(B)**. Compare $M=I-\tfrac1n\mathbf{1}\mathbf{1}^T$: the factor $\tfrac1n=\tfrac{1}{\mathbf{1}^T\mathbf{1}}$ makes it a projection; the factor 2 would make it a reflection.
4. [NAT] Let $n=6$ and $M=I_6-\tfrac16\mathbf{1}\mathbf{1}^T$. The value of $\mathrm{Trace}(M)+\mathrm{Trace}(M^2)+\mathrm{Trace}(M^3)$ is ______ .
   Answer: 15
   Solution: **Idempotent.** $M^2=M$, so $M^3=M^2M=MM=M$. **Trace.** $\mathrm{tr}\,M=6-6\cdot\tfrac16=5$. **Add.** $5+5+5=\mathbf{15}$. If $M^2=I$ were true, the sum would be $5+6+5=16$: that is the trap.

#### Check answers · Projection, and the trace counts its dimension

13. **(c)** Strang: $P^2=P$ and $P^T=P$.
14. **(d)** $\mathrm{tr}\,M=n-1=4$.
15. **(a)** The trace of a projection is the dimension of its subspace.
16. **(b)** $P\ne I$ projects onto a smaller subspace, so some $v\ne0$ has $Pv=0$.
