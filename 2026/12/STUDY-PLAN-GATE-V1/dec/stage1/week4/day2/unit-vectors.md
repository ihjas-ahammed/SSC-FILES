# The most a unit vector can keep

## Previous-year question

Let $A=\left(I_n-\dfrac{1}{n}\mathbf{1}\mathbf{1}^T\right)$ be a matrix, where $\mathbf{1}=(1,1,1,\dots,1)^T\in\mathbb{R}^n$ and $I_n$ is the identity matrix of order $n$.

The value of $\displaystyle\max_{S}\,x^TAx$, where $S=\{x\in\mathbb{R}^n\mid x^Tx=1\}$, is ______ . (Answer in **integer**)

## Reading

### Length, and one number from a matrix

A vector $x\in\mathbb{R}^n$ is a column of $n$ real numbers. Its **length** is ==$\lVert x\rVert=\sqrt{x_1^2+x_2^2+\dots+x_n^2}$==, by the theorem of Pythagoras. The squared length is $x_1^2+\dots+x_n^2$.

![An arrow stands on a flat base with a measuring rod of the same length beside it.](assets/term-cues/vector-length.jpg)

> [check 1]
> What is the length of $x=(3,4)^T$?
> (a) 7  (b) 25  (c) 5  (d) 12

> [twin 1]
> What is the length of $x=(6,8)^T$?
> (a) 10  (b) 14  (c) 100  (d) 48
> Answer: **(a)** $\sqrt{36+64}=\sqrt{100}=10$.

The **dot product** of $x$ and $y$ is ==$x^Ty=x_1y_1+x_2y_2+\dots+x_ny_n$, one number.== The small $T$ turns the column $x$ into a row. With $y=x$ we get $x^Tx=\lVert x\rVert^2$, the squared length.

![Two arrows from one point; a drop line from the tip of the shorter one meets the longer one.](assets/term-cues/dot-product.jpg)

> [check 2]
> $x=(1,2,3)^T$ and $y=(4,0,-1)^T$. What is $x^Ty$?
> (a) 5  (b) 1  (c) 7  (d) 0

> [twin 2]
> $x=(2,1,1)^T$ and $y=(1,3,-2)^T$. What is $x^Ty$?
> (a) 7  (b) 2  (c) 6  (d) 3
> Answer: **(d)** $2\cdot1+1\cdot3+1\cdot(-2)=3$.

A **unit vector** is ==a vector of length 1, that is, $x^Tx=1$.== In the plane the tips of all unit vectors make a circle of radius 1; in space they make a sphere. To make a unit vector from any $x\ne0$, divide it by its length.

![Five equal arrows from the centre of a transparent globe; each tip touches the surface.](assets/term-cues/unit-vector.jpg)

> [check 3]
> Which vector is a unit vector?
> (a) $(1,1)^T$  (b) $(\tfrac12,\tfrac12)^T$  (c) $(2,0)^T$  (d) $(\tfrac35,\tfrac45)^T$

> [twin 3]
> Which vector is a unit vector?
> (a) $(1,-1)^T$  (b) $(\tfrac{5}{13},\tfrac{12}{13})^T$  (c) $(\tfrac13,\tfrac13)^T$  (d) $(0,2)^T$
> Answer: **(b)** $\tfrac{25}{169}+\tfrac{144}{169}=1$.

A square matrix $A$ and a vector $x$ give one number, $x^TAx$. As $x$ changes, this number is a **quadratic form**: ==first compute the vector $Ax$, then take its dot product with $x$.==

![An arrow goes into a small machine and one ball comes out onto a height scale.](assets/term-cues/quadratic-form.jpg)

> [see] xᵀAx for one matrix and one vector
> $A=\begin{bmatrix}2&1\\1&3\end{bmatrix},\quad x=\begin{bmatrix}1\\2\end{bmatrix}$
> <->
> $Ax=\begin{bmatrix}2\cdot1+1\cdot2\\1\cdot1+3\cdot2\end{bmatrix}=\begin{bmatrix}4\\7\end{bmatrix}$
>
> $x^TAx=1\cdot4+2\cdot7=18$

> [check 4]
> $A=\begin{bmatrix}2&0\\0&5\end{bmatrix}$ and $x=(1,2)^T$. What is $x^TAx$?
> (a) 22  (b) 12  (c) 7  (d) 27

> [twin 4]
> $A=\begin{bmatrix}3&0\\0&1\end{bmatrix}$ and $x=(2,1)^T$. What is $x^TAx$?
> (a) 7  (b) 4  (c) 13  (d) 10
> Answer: **(c)** $Ax=(6,1)^T$, and $2\cdot6+1\cdot1=13$.

**Why the set of allowed $x$ matters.** If $x$ becomes 10 times longer, $x^TAx$ becomes 100 times larger. So a question about the largest $x^TAx$ makes sense only when the length of $x$ is fixed. The usual choice is $x^Tx=1$: only unit vectors are allowed.

### What the centering matrix keeps

Let $\mathbf{1}=(1,1,\dots,1)^T$. Then $\mathbf{1}^Tx=x_1+\dots+x_n$ is the sum of the entries. The mean of $x$ is $\bar x=\tfrac1n\mathbf{1}^Tx$. The **centering matrix** is $M=I_n-\tfrac1n\mathbf{1}\mathbf{1}^T$, where $I_n$ is the identity matrix. It subtracts the mean from every entry: $Mx=x-\bar x\,\mathbf{1}$.

Two vectors are **perpendicular** ==when their dot product is 0.==

![Two arrows that meet at a right angle with a square tile in the corner.](assets/term-cues/perpendicular.jpg)

> [check 5]
> Which vector is perpendicular to $(1,1,1)^T$?
> (a) $(1,1,0)^T$  (b) $(2,-1,-1)^T$  (c) $(1,0,1)^T$  (d) $(3,0,0)^T$

> [twin 5]
> Which vector is perpendicular to $(1,1,1,1)^T$?
> (a) $(1,1,1,0)^T$  (b) $(2,0,-1,0)^T$  (c) $(4,0,0,0)^T$  (d) $(1,-1,3,-3)^T$
> Answer: **(d)** $1-1+3-3=0$. The other sums are 3, 1 and 4.

A **mean-zero vector** ==has entries that add to 0: $\mathbf{1}^Tx=0$.== It is perpendicular to $\mathbf{1}$. Its mean is already 0, so $M$ changes nothing: $Mx=x$.

![A level balance beam: weights hang below the line on the left, blocks stand above it on the right.](assets/term-cues/mean-zero-vector.jpg)

> [check 6]
> The vector $(4,a,-1)^T$ has mean 0. What is $a$?
> (a) 3  (b) 0  (c) $-3$  (d) $-5$

> [twin 6]
> The vector $(a,2,5)^T$ has mean 0. What is $a$?
> (a) $-7$  (b) $7$  (c) $3$  (d) $-3$
> Answer: **(a)** $a+2+5=0$ gives $a=-7$.

> [look] What xᵀMx is
> $$\begin{aligned}&x^TMx=x^T\big(x-\tfrac1n\mathbf{1}\mathbf{1}^Tx\big) &&\text{put in }M\\ &=x^Tx-\tfrac1n(x^T\mathbf{1})(\mathbf{1}^Tx) &&\text{multiply out}\\ &=x^Tx-\tfrac1n(\mathbf{1}^Tx)^2 &&x^T\mathbf{1}=\mathbf{1}^Tx\end{aligned}$$
> In words: **the squared length minus $\tfrac1n$ times the squared sum.** The part we subtract is a square, so it is never negative.

> [see] Two unit vectors in the plane (n = 2)
> $x=\tfrac{1}{\sqrt2}(1,1)^T$: the sum is $\tfrac{2}{\sqrt2}=\sqrt2$.
>
> $x^TMx=1-\tfrac12(\sqrt2)^2=0$
>
> This $x$ lies along $\mathbf{1}$. Centering destroys it.
> <->
> $x=\tfrac{1}{\sqrt2}(1,-1)^T$: the sum is $0$.
>
> $x^TMx=1-\tfrac12\cdot0^2=1$
>
> This $x$ is perpendicular to $\mathbf{1}$. Centering keeps all of it.

![The unit circle with the direction (1,1), where the value is 0, and the perpendicular direction (1,-1), where the value is 1.](assets/setup-circle.png)

> [check 7]
> $M$ is the centering matrix of order 2 and $x=(1,3)^T$. What is $x^TMx$?
> (a) 10  (b) 8  (c) 4  (d) 2

> [twin 7]
> $M$ is the centering matrix of order 2 and $x=(2,6)^T$. What is $x^TMx$?
> (a) 40  (b) 8  (c) 32  (d) 16
> Answer: **(b)** The squared length is $4+36=40$ and the sum is 8, so $40-\tfrac{64}{2}=8$.

**Two facts about $M$ to keep apart.** Centering twice is the same as centering once, so $M^2=M$ (and $M^3=M$). This is not $M^2=I$: $M\mathbf{1}=0$, so $M$ cannot be undone and has no inverse. The *trace* (the sum of the diagonal entries) is $n\big(1-\tfrac1n\big)=n-1$, not $n$.

> [see] The centering matrix of order 3
> $M=\begin{bmatrix}\tfrac23&-\tfrac13&-\tfrac13\\-\tfrac13&\tfrac23&-\tfrac13\\-\tfrac13&-\tfrac13&\tfrac23\end{bmatrix}$
> <->
> Trace: $\tfrac23+\tfrac23+\tfrac23=2=3-1$.
>
> Each row adds to 0, so $M\mathbf{1}=0$.

> [check 8 msq]
> $M$ is the centering matrix of order 4. Which statements are true?
> (a) $M^2=M$  (b) $M^2=I_4$  (c) the trace of $M$ is 3  (d) the trace of $M$ is 4

> [twin 8]
> $M$ is the centering matrix of order 7. Which statements are true?
> (a) the trace of $M$ is 7  (b) $M^3=M$  (c) $M$ has an inverse  (d) the trace of $M$ is 6
> Answer: **(b), (d)** $M^3=M^2M=MM=M$, and the trace is $7-1=6$. $M\mathbf{1}=0$, so there is no inverse.

#### Check answers · Length, and one number from a matrix

1. **(c)** $\sqrt{9+16}=\sqrt{25}=5$.
2. **(b)** $1\cdot4+2\cdot0+3\cdot(-1)=1$.
3. **(d)** $\tfrac{9}{25}+\tfrac{16}{25}=1$. For (b): $\tfrac14+\tfrac14=\tfrac12$.
4. **(a)** $Ax=(2,10)^T$, and $1\cdot2+2\cdot10=22$.

### The largest value over all unit vectors

For most vectors, $Ax$ points in a new direction. An **eigenvector** of $A$ is ==a vector $x\ne0$ whose direction $A$ keeps: $Ax=\lambda x$ for some number $\lambda$== (lambda).

![An arrow passes through a square frame and comes out in the same direction, only longer.](assets/term-cues/eigenvector.jpg)

> [check 9]
> $A=\begin{bmatrix}2&1\\1&2\end{bmatrix}$. Which vector is an eigenvector of $A$?
> (a) $(1,0)^T$  (b) $(2,1)^T$  (c) $(1,1)^T$  (d) $(0,1)^T$

> [twin 9]
> $A=\begin{bmatrix}3&1\\1&3\end{bmatrix}$. Which vector is an eigenvector of $A$?
> (a) $(1,-1)^T$  (b) $(1,0)^T$  (c) $(1,2)^T$  (d) $(0,3)^T$
> Answer: **(a)** $A(1,-1)^T=(2,-2)^T=2\,(1,-1)^T$. The other three change direction.

The **eigenvalue** is ==the number $\lambda$ in $Ax=\lambda x$: the factor by which $A$ stretches this eigenvector.==

![Two parallel arrows on one line, the second twice as long as the first.](assets/term-cues/eigenvalue.jpg)

> [check 10]
> $A=\begin{bmatrix}2&1\\1&2\end{bmatrix}$ has the eigenvector $(1,1)^T$. What is its eigenvalue?
> (a) 3  (b) 2  (c) 6  (d) 1

> [twin 10]
> $A=\begin{bmatrix}4&2\\2&4\end{bmatrix}$ has the eigenvector $(1,-1)^T$. What is its eigenvalue?
> (a) 6  (b) 4  (c) 2  (d) $-2$
> Answer: **(c)** $A(1,-1)^T=(2,-2)^T=2\,(1,-1)^T$.

If $x$ is a **unit** eigenvector, then $x^TAx=x^T(\lambda x)=\lambda\,x^Tx=\lambda$. So every eigenvalue is a value of $x^TAx$ on the unit sphere. For a symmetric matrix ($A^T=A$) no unit vector gives more than the largest one.

> [look] No unit vector beats the largest eigenvalue
> $$\begin{aligned}&x=c_1q_1+\dots+c_nq_n &&q_i\text{: perpendicular unit eigenvectors}\\ &c_1^2+\dots+c_n^2=1 &&x\text{ is a unit vector}\\ &x^TAx=\lambda_1c_1^2+\dots+\lambda_nc_n^2 &&\text{a weighted average}\\ &x^TAx\le\lambda_{\max} &&\text{an average is not above the largest}\end{aligned}$$
> A symmetric matrix always has such a set of eigenvectors $q_1,\dots,q_n$.

An **upper bound** is ==a number that no allowed value passes.== To prove that a bound is the **maximum**, show two things: no value is larger, and **one allowed $x$ reaches it**.

![Five columns under a level ceiling; exactly one column touches it.](assets/term-cues/upper-bound.jpg)

> [check 11]
> A symmetric matrix $A$ has the eigenvalues $-4$, $1$, $3$. What is the largest value of $x^TAx$ over all unit vectors $x$?
> (a) $-4$  (b) $4$  (c) $0$  (d) $3$

> [twin 11]
> A symmetric matrix $A$ has the eigenvalues $-7$, $2$, $4$. What is the largest value of $x^TAx$ over all unit vectors $x$?
> (a) $7$  (b) $4$  (c) $6$  (d) $-1$
> Answer: **(b)** The maximum is the largest eigenvalue, 4. The size of $-7$ and the sum $-1$ play no part.

> [graph] sphere xᵀAx for every unit vector x = (cos θ, sin θ)

**A symmetric matrix with $P^2=P$** (a *projection matrix*) has only the eigenvalues 0 and 1.

> [look] Why only 0 and 1
> $$\begin{aligned}&Px=\lambda x &&\text{an eigenvector}\\ &P^2x=\lambda^2x &&\text{apply }P\text{ again}\\ &\lambda^2x=\lambda x &&P^2=P\\ &\lambda(\lambda-1)=0 &&x\ne0\end{aligned}$$
> The number of eigenvalues equal to 1 is the trace, because the trace of a matrix is the sum of its eigenvalues.

![A globe cut by a flat plate; an arrow that lies in the plate reaches the edge at full length.](assets/teach-inplane.jpg)

![The same globe and plate; an arrow points straight up, and only a dot lies below it on the plate.](assets/teach-upright.jpg)

> [check 12]
> $P$ is a projection matrix, $P\ne0$ and $P\ne I$. What is the smallest value of $x^TPx$ over all unit vectors?
> (a) $-1$  (b) $0$  (c) $1$  (d) $\tfrac12$

> [twin 12]
> $P$ is a projection matrix onto a plane in $\mathbb{R}^3$. What is the largest value of $x^TPx$ over all unit vectors?
> (a) 0  (b) 2  (c) 3  (d) 1
> Answer: **(d)** The eigenvalues are 1, 1 and 0, and the largest is 1. The number 2 is the trace, not the maximum.

> [check 13]
> $A=\begin{bmatrix}5&0&0\\0&2&0\\0&0&1\end{bmatrix}$. Which unit vector gives the largest $x^TAx$?
> (a) $(1,0,0)^T$  (b) $(0,1,0)^T$  (c) $(0,0,1)^T$  (d) $\tfrac{1}{\sqrt3}(1,1,1)^T$

> [twin 13]
> $A=\begin{bmatrix}1&0&0\\0&3&0\\0&0&7\end{bmatrix}$. Which unit vector gives the largest $x^TAx$?
> (a) $(1,0,0)^T$  (b) $(0,1,0)^T$  (c) $(0,0,1)^T$  (d) $\tfrac{1}{\sqrt3}(1,1,1)^T$
> Answer: **(c)** $x^TAx=x_1^2+3x_2^2+7x_3^2$, so all the length goes into the entry with the factor 7. The value is 7.

> [card] The largest xᵀAx on the unit sphere
> 1. **Allowed vectors: $x^Tx=1$.** Example: $(\tfrac35,\tfrac45)^T$ is allowed, $(1,1)^T$ is not.
> 2. **For the centering matrix, $x^TMx=x^Tx-\tfrac1n(\text{sum})^2$.** Example: $(1,3)^T$ gives $10-8=2$.
> 3. **For a symmetric matrix the maximum is the largest eigenvalue.** Example: eigenvalues $-4,1,3$ give 3.
> 4. **Show one unit vector that reaches the bound.** Example: $(1,0,0)^T$ for the diagonal matrix 5, 2, 1.
> 5. **A projection matrix has only the eigenvalues 0 and 1.** Example: $M\mathbf{1}=0$, and $Mx=x$ when the entries of $x$ add to 0.
> 6. **The trace is the sum of the eigenvalues, not the largest one.** Example: $M$ of order 4 has trace 3.

#### Check answers · What the centering matrix keeps

5. **(b)** $2-1-1=0$. The other sums are 2, 2 and 3.
6. **(c)** $4+a-1=0$ gives $a=-3$.
7. **(d)** The squared length is $1+9=10$ and the sum is 4, so $10-\tfrac{16}{2}=2$. Check: $Mx=(-1,1)^T$, and $1\cdot(-1)+3\cdot1=2$.
8. **(a), (c)** Centering twice is the same as once, and the trace is $4-1=3$. $M^2=I_4$ is false, because $M\mathbf{1}=0$.

## Practice

> [card] The largest xᵀAx on the unit sphere
> 1. **Allowed vectors: $x^Tx=1$.** Example: $(\tfrac35,\tfrac45)^T$ is allowed, $(1,1)^T$ is not.
> 2. **For the centering matrix, $x^TMx=x^Tx-\tfrac1n(\text{sum})^2$.** Example: $(1,3)^T$ gives $10-8=2$.
> 3. **For a symmetric matrix the maximum is the largest eigenvalue.** Example: eigenvalues $-4,1,3$ give 3.
> 4. **Show one unit vector that reaches the bound.** Example: $(1,0,0)^T$ for the diagonal matrix 5, 2, 1.
> 5. **A projection matrix has only the eigenvalues 0 and 1.** Example: $M\mathbf{1}=0$, and $Mx=x$ when the entries of $x$ add to 0.
> 6. **The trace is the sum of the eigenvalues, not the largest one.** Example: $M$ of order 4 has trace 3.

1. [NAT] Let $B=2I_4+\mathbf{1}\mathbf{1}^T$, where $\mathbf{1}=(1,1,1,1)^T$. The largest value of $x^TBx$ over all $x\in\mathbb{R}^4$ with $x^Tx=1$ is ______ .
   Answer: 6
   Solution: **Write the form.** $x^TBx=2x^Tx+(\mathbf{1}^Tx)^2=2+(\mathbf{1}^Tx)^2$ for a unit vector. **Eigenvalues.** $B\mathbf{1}=2\cdot\mathbf{1}+4\cdot\mathbf{1}=6\cdot\mathbf{1}$, and $Bx=2x$ when the entries of $x$ add to 0. The eigenvalues are 6, 2, 2, 2. **Maximum.** The largest is **6**, reached at $x=\tfrac12(1,1,1,1)^T$.
1b. [NAT] Let $B=5I_3-\mathbf{1}\mathbf{1}^T$, where $\mathbf{1}=(1,1,1)^T$. The largest value of $x^TBx$ over all $x\in\mathbb{R}^3$ with $x^Tx=1$ is ______ .
   Answer: 5
   Solution: **Write the form.** $x^TBx=5-(\mathbf{1}^Tx)^2$ for a unit vector. The square is at least 0, so the value is at most 5. **Reach it.** $x=\tfrac{1}{\sqrt2}(1,-1,0)^T$ has the sum 0 and gives **5**. The eigenvalues are 2, 5, 5.
2. [NAT] Let $A=I_4-\tfrac14\mathbf{1}\mathbf{1}^T$ and $x=(1,2,3,6)^T$. The value of $x^TAx$ is ______ .
   Answer: 14
   Solution: **Squared length.** $1+4+9+36=50$. **Sum.** $1+2+3+6=12$. **Subtract.** $50-\tfrac{12^2}{4}=50-36=\mathbf{14}$. Check: $Ax=(-2,-1,0,3)^T$ and $4+1+0+9=14$.
2b. [NAT] Let $A=I_3-\tfrac13\mathbf{1}\mathbf{1}^T$ and $x=(2,2,5)^T$. The value of $x^TAx$ is ______ .
   Answer: 6
   Solution: **Squared length.** $4+4+25=33$. **Sum.** 9. **Subtract.** $33-\tfrac{81}{3}=\mathbf{6}$. Check: $Ax=(-1,-1,2)^T$ and $1+1+4=6$.
3. [MSQ] Let $A=I_n-\tfrac1n\mathbf{1}\mathbf{1}^T$ with $n\ge2$, and let $x$ run over all unit vectors in $\mathbb{R}^n$. Which of the following statements is/are correct?
   (A) The minimum of $x^TAx$ is $0$
   (B) The maximum of $x^TAx$ is $n-1$
   (C) Every unit $x$ with $\mathbf{1}^Tx=0$ gives the maximum
   (D) The unit vector $\tfrac{1}{\sqrt n}\mathbf{1}$ gives the maximum
   Answer: A, C
   Solution: **Form.** $x^TAx=1-\tfrac1n(\mathbf{1}^Tx)^2$ for a unit vector. **Maximum.** The square is smallest, 0, when $\mathbf{1}^Tx=0$: then the value is 1. So (C) is true. (B) is false: $n-1$ is the trace. **Minimum.** $x=\tfrac{1}{\sqrt n}\mathbf{1}$ gives $A x=0$, so the value is 0, and no eigenvalue is below 0: (A) is true and (D) is false. Answer **(A), (C)**.
3b. [MSQ] Let $P=\tfrac1n\mathbf{1}\mathbf{1}^T$ with $n\ge2$, and let $x$ run over all unit vectors in $\mathbb{R}^n$. Which of the following statements is/are correct?
   (A) The maximum of $x^TPx$ is $n$
   (B) The maximum of $x^TPx$ is $1$
   (C) The unit vector $\tfrac{1}{\sqrt n}\mathbf{1}$ gives the maximum
   (D) The minimum of $x^TPx$ is $-1$
   Answer: B, C
   Solution: **Form.** $x^TPx=\tfrac1n(\mathbf{1}^Tx)^2$. $P$ is a projection matrix, so its eigenvalues are 0 and 1. **Maximum.** 1, reached at $\tfrac{1}{\sqrt n}\mathbf{1}$, whose sum is $\sqrt n$: $\tfrac1n\cdot n=1$. **Minimum.** A square is never negative, so the minimum is 0. Answer **(B), (C)**.
4. [MCQ] Let $A=\begin{bmatrix}4&1\\1&4\end{bmatrix}$. What is the largest value of $x^TAx$ over all $x\in\mathbb{R}^2$ with $x^Tx=1$?
   (A) 4
   (B) 8
   (C) 6
   (D) 5
   Answer: D
   Solution: **Eigenvectors.** $A(1,1)^T=(5,5)^T$, eigenvalue 5. $A(1,-1)^T=(3,-3)^T$, eigenvalue 3. **Maximum.** $A$ is symmetric, so the maximum is the largest eigenvalue, 5, reached at $\tfrac{1}{\sqrt2}(1,1)^T$. Answer **(D)**. The value 8 is the trace, and 4 is reached at $(1,0)^T$ only.
4b. [MCQ] Let $A=\begin{bmatrix}1&3\\3&1\end{bmatrix}$. What is the largest value of $x^TAx$ over all $x\in\mathbb{R}^2$ with $x^Tx=1$?
   (A) 4
   (B) 1
   (C) 7
   (D) 6
   Answer: A
   Solution: **Eigenvectors.** $A(1,1)^T=(4,4)^T$, eigenvalue 4. $A(1,-1)^T=(-2,2)^T$, eigenvalue $-2$. The maximum is **4**, reached at $\tfrac{1}{\sqrt2}(1,1)^T$. Answer **(A)**.

#### Check answers · The largest value over all unit vectors

9. **(c)** $A(1,1)^T=(3,3)^T=3\,(1,1)^T$. The other three change direction: $A(1,0)^T=(2,1)^T$, $A(2,1)^T=(5,4)^T$, $A(0,1)^T=(1,2)^T$.
10. **(a)** $A(1,1)^T=(3,3)^T=3\,(1,1)^T$.
11. **(d)** The maximum is the largest eigenvalue, 3. The minimum is $-4$.
12. **(b)** The eigenvalues are 0 and 1. $P\ne I$, so 0 is one of them, and it is the smallest value.
13. **(a)** $x^TAx=5x_1^2+2x_2^2+x_3^2$, so all the length goes into the entry with the factor 5. The value is 5.
