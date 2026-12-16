# Right angles make independence automatic

## Previous-year question

Which of the following statements is/are correct?

- (A) $\mathbb{R}^{n}$ has a unique set of orthonormal basis vectors
- (B) $\mathbb{R}^{n}$ does not have a unique set of orthonormal basis vectors
- (C) Linearly independent vectors in $\mathbb{R}^{n}$ are orthonormal
- (D) Orthonormal vectors $\mathbb{R}^{n}$ are linearly independent

## Reading

### Length and right angles

A **vector** in $\mathbb{R}^{n}$ is an ordered list of $n$ real numbers, its components. For example, $v=(3,4)$ is in $\mathbb{R}^{2}$. We draw it as an arrow from the origin $(0,0)$ to the point $(3,4)$. The **zero vector** $0=(0,\dots,0)$ has every component equal to 0.

![An arrow on squared paper from a corner dot to a point three squares across and four squares up.](assets/term-cues/vector.jpg)
![A dot on squared paper with no arrow at all leaving it.](assets/term-cues/zero-vector.jpg)

> [check 1]
> How many components does a vector in $\mathbb{R}^{5}$ have?
> (a) 1  (b) 2  (c) 5  (d) 25

The **dot product** of $u=(u_1,\dots,u_n)$ and $v=(v_1,\dots,v_n)$ is $u\cdot v=u_1v_1+u_2v_2+\dots+u_nv_n$. Multiply the matching components and add the results. Matrix books also write it $u^{T}v$.

![Two rows of beads face each other; matching pairs are joined, and the pair results drop into one cup.](assets/term-cues/dot-product.jpg)

> [check 2]
> What is $(2,-1,3)\cdot(1,4,2)$?
> (a) 4  (b) 6  (c) 12  (d) 0

The **length** (or norm) of $v$ is $\|v\|=\sqrt{v\cdot v}=\sqrt{v_1^{2}+\dots+v_n^{2}}$. In $\mathbb{R}^{2}$ this is the theorem of Pythagoras: $(3,4)$ has length $\sqrt{9+16}=5$.

![A right-angled triangle on squared paper whose long side is an arrow, with a measuring tape laid along the arrow.](assets/term-cues/length.jpg)

> [check 3]
> What is the length of $(1,2,2)$?
> (a) 5  (b) 3  (c) 9  (d) $\sqrt{5}$

A **unit vector** has length 1. To make a unit vector from a nonzero vector $v$, divide $v$ by its length: $v/\|v\|$. For example, $(3,4)/5=(0.6,0.8)$.

![A long arrow and a short arrow that point the same way; the short arrow exactly fits one marked unit on a ruler.](assets/term-cues/unit-vector.jpg)

> [check 4]
> Which vector is a unit vector?
> (a) $(1,1)$  (b) $(0.6,0.8)$  (c) $(3,4)$  (d) $(0.5,0.5)$

Two vectors $u$ and $v$ are **orthogonal** if $u\cdot v=0$. In $\mathbb{R}^{2}$ and $\mathbb{R}^{3}$ this means they meet at a right angle. The zero vector is orthogonal to every vector, because $0\cdot v=0$.

![Two arrows from one dot meet at a perfect right angle, with a small square marked in the corner.](assets/term-cues/orthogonal.jpg)

> [check 5]
> Which pair is orthogonal?
> (a) $(1,2)$ and $(2,1)$  (b) $(1,2)$ and $(-2,1)$  (c) $(1,2)$ and $(1,2)$  (d) $(1,0)$ and $(1,1)$

Vectors $q_1,\dots,q_k$ are **orthonormal** if each pair is orthogonal and each one is a unit vector: $q_i\cdot q_j=0$ when $i\ne j$, and $q_i\cdot q_i=1$.

![Two arrows of exactly the same short length meet at a right angle, each arrow fitting one marked unit on a ruler.](assets/term-cues/orthonormal.jpg)

> [check 6]
> Which pair is orthonormal?
> (a) $(1,0)$ and $(0,2)$  (b) $(1,1)$ and $(1,-1)$  (c) $(0,1)$ and $(-1,0)$  (d) $(1,0)$ and $(1,0)$

![Two arrows from the origin: q1 = (0.6, 0.8) and q2 = (−0.8, 0.6), with a right-angle mark between them and a unit circle through both tips.](assets/setup-q-pair.png)

The picture shows $q_1=(0.6,0.8)$ and $q_2=(-0.8,0.6)$. Both tips lie on the circle of radius 1.

> [check 7]
> For $q_1=(0.6,0.8)$ and $q_2=(-0.8,0.6)$ in the picture, what is $q_1\cdot q_2$?
> (a) 1  (b) 0  (c) $-0.96$  (d) 0.96

> [check 8]
> For $q_1=(0.6,0.8)$ and $q_2=(-0.8,0.6)$ in the picture, are $q_1$ and $q_2$ orthonormal?
> (a) yes  (b) no, they are only orthogonal  (c) no, they are not orthogonal

### Combinations, independence and a basis

A **linear combination** of $v_1,\dots,v_n$ is a sum $c_1v_1+\dots+c_nv_n$, where $c_1,\dots,c_n$ are numbers. For example, $2(1,0)+3(0,1)=(2,3)$.

![Two coloured paint pots pour different measured amounts into one mixing bowl.](assets/term-cues/linear-combination.jpg)

> [check 9]
> What is $3(1,2)-2(0,1)$?
> (a) $(3,4)$  (b) $(3,8)$  (c) $(1,1)$  (d) $(3,6)$

Vectors $v_1,\dots,v_n$ are **linearly independent** if the only combination that gives the zero vector is the one with all numbers zero. In symbols, (1) says: $c_1v_1+\dots+c_nv_n=0$ only when $c_1=\dots=c_n=0$.

![Three arrows pointing in three directions that do not lie in one flat sheet; no mix of them returns to the start dot except standing still.](assets/term-cues/linearly-independent.jpg)

> [check 10]
> Are $(1,0)$ and $(0,1)$ linearly independent?
> (a) yes  (b) no

The vectors are **linearly dependent** if some combination with numbers that are not all zero gives the zero vector. Then one vector is a combination of the others. For example, $(1,1)$ and $(-1,-1)$ are dependent, because $1(1,1)+1(-1,-1)=(0,0)$.

![Two arrows on the same line, pointing in opposite directions; walking along one and then the other brings you back to the start dot.](assets/term-cues/linearly-dependent.jpg)

> [check 11]
> Which set is linearly dependent?
> (a) $(1,0),(0,1)$  (b) $(1,2),(2,4)$  (c) $(1,0),(1,1)$  (d) $(2,0),(0,3)$

The vectors **span** a space if their linear combinations fill the whole space. $(1,0)$ and $(0,1)$ span $\mathbb{R}^{2}$, because $(a,b)=a(1,0)+b(0,1)$.

![Two arrows on squared paper and, around them, every point of the paper lightly shaded as reachable.](assets/term-cues/span.jpg)

> [check 12]
> What do the vectors $(1,1)$ and $(2,2)$ span?
> (a) all of $\mathbb{R}^{2}$  (b) only a line through the origin  (c) only the origin

A **basis** of a space is a set of vectors with two properties: the vectors are linearly independent, and they span the space. Every basis of $\mathbb{R}^{n}$ has exactly $n$ vectors. The **standard basis** of $\mathbb{R}^{n}$ is the set of columns of the identity matrix. In $\mathbb{R}^{2}$ it is $i=(1,0)$ and $j=(0,1)$.

![A frame of two rods at a right angle, fixed to the corner of a sheet of squared paper, one along the bottom edge and one up the side.](assets/term-cues/basis.jpg)
![The same corner frame drawn as two short arrows along the two edges of squared paper, one across and one up.](assets/term-cues/standard-basis.jpg)

> [check 13]
> How many vectors are in a basis of $\mathbb{R}^{4}$?
> (a) 2  (b) 3  (c) 4  (d) 16

> [look] Coordinates in one basis are unique
> $$\begin{aligned}v&=a_1v_1+\dots+a_nv_n=b_1v_1+\dots+b_nv_n &&\text{two ways}\\ 0&=(a_1-b_1)v_1+\dots+(a_n-b_n)v_n &&\text{subtract}\\ a_i-b_i&=0\ \text{ for every }i &&\text{independence (1)}\end{aligned}$$

So in one basis each vector has one and only one list of numbers, its coordinates. This does not say that the basis itself is unique.

![Basis vectors v1 = (1, 0) and v2 = (1, 1) drawn from the origin, not at a right angle; the point v = (3, 2) is reached by 1 step of v1 and 2 steps of v2.](assets/setup-skew-basis.png)

The picture shows the basis $v_1=(1,0)$ and $v_2=(1,1)$ of $\mathbb{R}^{2}$. They are independent, but not at a right angle.

> [check 14]
> In the basis $v_1=(1,0)$, $v_2=(1,1)$ of the picture, what are the coordinates of $v=(3,2)$?
> (a) $(3,2)$  (b) $(1,2)$  (c) $(2,1)$  (d) $(5,2)$

> [check 15]
> For $v_1=(1,0)$ and $v_2=(1,1)$ in the picture, what is $v_1\cdot v_2$?
> (a) 0  (b) 1  (c) 2  (d) $\sqrt2$

#### Check answers · Length and right angles

1. **(c)** One component for each of the 5 places.
2. **(a)** $2\cdot1+(-1)\cdot4+3\cdot2=2-4+6=4$.
3. **(b)** $\sqrt{1+4+4}=3$.
4. **(b)** $\sqrt{0.36+0.64}=1$.
5. **(b)** $1\cdot(-2)+2\cdot1=0$.
6. **(c)** $(0)(-1)+(1)(0)=0$ and both lengths are 1. In (b) the lengths are $\sqrt2$.
7. **(b)** $0.6(-0.8)+0.8(0.6)=-0.48+0.48=0$.
8. **(a)** They are orthogonal, and $0.36+0.64=1$ for each.

### Right angles make independence automatic

Take $q_1=\tfrac{1}{\sqrt2}(1,1)$ and $q_2=\tfrac{1}{\sqrt2}(1,-1)$. Then $q_1\cdot q_2=\tfrac12(1-1)=0$ and $q_1\cdot q_1=q_2\cdot q_2=\tfrac12(1+1)=1$, so they are orthonormal. Suppose $c_1q_1+c_2q_2=0$. Take the dot product of both sides with $q_1$. The term with $q_2$ drops out, because $q_1\cdot q_2=0$. What is left is $c_1(q_1\cdot q_1)=c_1=0$. The same step with $q_2$ gives $c_2=0$.

The case shows the rule. ==Orthonormal vectors are always linearly independent.== The dot product with $q_i$ picks out the number $c_i$ and makes every other term zero.

> [look] Dot both sides with q_i
> $$\begin{aligned}c_1q_1+\dots+c_kq_k&=0 &&\text{start from (1)}\\ q_i\cdot(c_1q_1+\dots+c_kq_k)&=q_i\cdot0=0 &&\text{dot with }q_i\\ c_i\,(q_i\cdot q_i)&=0 &&q_i\cdot q_j=0\text{ for }j\ne i\\ c_i&=0 &&q_i\cdot q_i=1\end{aligned}$$

![Three rods meeting at right angles at one corner, like the edges of a box; a spotlight shines straight down one rod and lights only that rod.](assets/teach-spotlight.jpg)

The same dot product gives the coordinates in an orthonormal basis. If $v=c_1q_1+\dots+c_nq_n$, then $c_i=q_i\cdot v$. No equations need to be solved.

> [check 16]
> $q_1=\tfrac{1}{\sqrt2}(1,1)$ and $q_2=\tfrac{1}{\sqrt2}(1,-1)$. If $c_1q_1+c_2q_2=0$, what does the dot product with $q_2$ give?
> (a) $c_1=0$  (b) $c_2=0$  (c) $c_1=c_2$  (d) $c_2=1$

> [check 17]
> With the same $q_1$ and $q_2$, what is the coordinate $c_1=q_1\cdot v$ of $v=(3,1)$?
> (a) $4/\sqrt2=2\sqrt2$  (b) $2/\sqrt2=\sqrt2$  (c) 4  (d) 3

!!The rule does not run backwards.!! Independent vectors need not be orthogonal or unit vectors. The basis $(1,0),(1,1)$ in the last section is independent, but $(1,0)\cdot(1,1)=1\ne0$.

> [check 18]
> Which pair is linearly independent but not orthonormal?
> (a) $(1,0),(0,1)$  (b) $(2,1),(1,3)$  (c) $(1,2),(2,4)$  (d) $(0,0),(1,0)$

!!Orthogonal alone is not enough.!! The zero vector is orthogonal to every vector, but a set that holds it is dependent: $1\cdot0+0\cdot v=0$. Unit length rules out the zero vector. That is why the rule needs orthonormal, or orthogonal and nonzero.

> [check 19]
> The vectors $(0,0)$ and $(3,1)$ are orthogonal. Are they linearly independent?
> (a) yes  (b) no

![An orthonormal set of three arrows in a box corner; a fourth arrow cannot find a new direction at a right angle to all three.](assets/teach-box-corner.jpg)

$n$ orthonormal vectors in $\mathbb{R}^{n}$ are $n$ independent vectors, so they span $\mathbb{R}^{n}$ and form a basis: an **orthonormal basis**.

![A clean frame of equal-length rods meeting at right angles in a box corner, with every rod the same short length.](assets/term-cues/orthonormal-basis.jpg)

> [check 20]
> At most how many vectors can an orthonormal set in $\mathbb{R}^{3}$ have?
> (a) 2  (b) 3  (c) 4  (d) no limit

#### Check answers · Combinations, independence and a basis

9. **(a)** $(3,6)-(0,2)=(3,4)$.
10. **(a)** $c_1(1,0)+c_2(0,1)=(c_1,c_2)=0$ only for $c_1=c_2=0$.
11. **(b)** $2(1,2)-(2,4)=0$.
12. **(b)** Every combination is a multiple of $(1,1)$.
13. **(c)** A basis of $\mathbb{R}^{n}$ has $n$ vectors.
14. **(b)** $1(1,0)+2(1,1)=(3,2)$.
15. **(b)** $1\cdot1+0\cdot1=1$: not orthogonal.

### One space, many orthonormal bases

Turn the standard basis of $\mathbb{R}^{2}$ through an angle $\theta$. The vectors $i=(1,0)$ and $j=(0,1)$ go to

$$q_1=(\cos\theta,\ \sin\theta),\qquad q_2=(-\sin\theta,\ \cos\theta). \tag{2}$$

> [look] The turned pair is orthonormal for every angle
> $$\begin{aligned}q_1\cdot q_2&=-\cos\theta\sin\theta+\sin\theta\cos\theta=0 &&\text{orthogonal}\\ q_1\cdot q_1&=\cos^{2}\theta+\sin^{2}\theta=1 &&\text{unit length}\\ q_2\cdot q_2&=\sin^{2}\theta+\cos^{2}\theta=1 &&\text{unit length}\end{aligned}$$

![Three orthonormal frames drawn from one origin: the standard frame at 0°, a frame turned through 30° and a frame turned through 60°, each pair of arrows with a right-angle mark.](assets/look-turned-frames.png)

Each angle $\theta$ gives a different pair, and there are infinitely many angles. So ==$\mathbb{R}^{2}$ has infinitely many orthonormal bases==. The same is true in $\mathbb{R}^{n}$ for $n\ge2$. Two more moves also give new orthonormal bases: change the sign of one vector, or change the order of the vectors.

> [check 21]
> What pair does equation (2) give for $\theta=90^{\circ}$?
> (a) $(1,0),(0,1)$  (b) $(0,1),(-1,0)$  (c) $(0,1),(1,0)$  (d) $(-1,0),(0,-1)$

> [check 22]
> How many orthonormal bases of $\mathbb{R}^{2}$ hold the vector $(1,0)$?
> (a) 1  (b) 2  (c) 4  (d) infinitely many

A square matrix $Q$ whose columns are orthonormal is an **orthogonal matrix**. Then $Q^{T}Q=I$, so $Q^{-1}=Q^{T}$: the inverse is the transpose. Its columns are an orthonormal basis of $\mathbb{R}^{n}$. Each rotation of the plane, each reflection and each reordering of the axes gives one.

![A square frame of rods at right angles turned on a pin to a new position; the rods keep their lengths and their right angle.](assets/term-cues/orthogonal-matrix.jpg)

> [check 23]
> Is $Q=\begin{bmatrix}0&1\\1&0\end{bmatrix}$ an orthogonal matrix?
> (a) yes  (b) no

> [check 24]
> Which pair is an orthonormal basis of $\mathbb{R}^{2}$?
> (a) $(1,1),(1,-1)$  (b) $(0.8,0.6),(-0.6,0.8)$  (c) $(1,0),(0.6,0.8)$  (d) $(0.6,0.8),(0.6,0.8)$

#### Check answers · Right angles make independence automatic

16. **(b)** $q_2\cdot q_1=0$ and $q_2\cdot q_2=1$ leave $c_2=0$.
17. **(a)** $\tfrac{1}{\sqrt2}(3+1)=4/\sqrt2=2\sqrt2$.
18. **(b)** $(2,1)\cdot(1,3)=5\ne0$, and no multiple of $(2,1)$ gives $(1,3)$. (c) and (d) are dependent.
19. **(b)** $1\cdot(0,0)+0\cdot(3,1)=0$ with a nonzero number.
20. **(b)** They are independent, and $\mathbb{R}^{3}$ holds at most 3 independent vectors.

## Practice

1. For each pair, say if it is orthonormal, only orthogonal, or only independent.
   a) $\tfrac15(3,4)$ and $\tfrac15(-4,3)$
   b) $(1,1)$ and $(2,-2)$
   c) $(1,2)$ and $(2,1)$
   d) Change the second vector of b) so that the pair becomes orthonormal.
2. Let $q_1=\tfrac13(2,2,-1)$, $q_2=\tfrac13(-1,2,2)$ and $q_3=\tfrac13(2,-1,2)$.
   a) Show that $q_1,q_2,q_3$ are orthonormal.
   b) Suppose $c_1q_1+c_2q_2+c_3q_3=0$. Use dot products to show $c_1=c_2=c_3=0$.
   c) Write $v=(3,0,3)$ as $c_1q_1+c_2q_2+c_3q_3$.
3. Use equation (2) for the turned pair $q_1=(\cos\theta,\sin\theta)$, $q_2=(-\sin\theta,\cos\theta)$.
   a) Write the orthonormal basis for $\theta=60^{\circ}$.
   b) Find an orthonormal basis of $\mathbb{R}^{2}$ that holds $(0.6,0.8)$. Is there more than one?
   c) Is the orthonormal basis of $\mathbb{R}^{2}$ unique? Give a reason.
4. Answer each part and give a reason.
   a) Four vectors $v_1,v_2,v_3,v_4$ in $\mathbb{R}^{3}$ are dependent because ___.
   b) The vectors $v_1$ and $(0,0,0)$ are dependent because ___.
   c) Give two orthogonal vectors in $\mathbb{R}^{2}$ that are not linearly independent.
   d) Give two linearly independent vectors in $\mathbb{R}^{2}$ that are not orthogonal.

#### Check answers · One space, many orthonormal bases

21. **(b)** $(\cos90^{\circ},\sin90^{\circ})=(0,1)$ and $(-\sin90^{\circ},\cos90^{\circ})=(-1,0)$.
22. **(b)** The second vector must be a unit vector at a right angle to $(1,0)$: $(0,1)$ or $(0,-1)$.
23. **(a)** The columns $(0,1)$ and $(1,0)$ are orthonormal. $Q$ swaps the two axes.
24. **(b)** $0.8(-0.6)+0.6(0.8)=0$, and both lengths are 1. (a) has lengths $\sqrt2$; (c) is not orthogonal; (d) repeats one vector.
