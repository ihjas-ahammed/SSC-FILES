# Week 1 · Day 1 readings

Each reading starts with its questions (printed by the builder from the index), then teaches everything they need, then gives Check answers and Practice.

## Vector operations and component form
@ Electrodynamics I: EM1

### Why we need vector arithmetic

Walk 4 miles due north and then 3 miles due east. You have walked 7 miles, but you are only 5 miles from where you set out. Displacements do not add like ordinary numbers, because each one has a direction as well as a length.

@ wide w-walk | Two walks, 4 mi north and 3 mi east, end 5 mi from the start: the coral arrow is the sum of the two blue arrows.

@ cue c-scalar | A **scalar** has magnitude only, no direction. Examples: mass, charge, density, temperature. A temperature of 30 °C points nowhere.
@ check | Which one is a scalar: (a) velocity, (b) force, (c) charge, (d) momentum?

@ cue c-vector | A **vector** has magnitude and direction. We print vectors in bold ($\mathbf A$) and write the magnitude as $|\mathbf A|$ or $A$. In a diagram a vector is an arrow: its length gives the magnitude and its head gives the direction. A vector has no fixed location: you may slide the arrow anywhere, provided you keep its length and direction.
@ check | A displacement of 4 mi north from Kochi and a displacement of 4 mi north from Kozhikode. Are they the same vector? (yes / no)

@ cue c-minus | **Minus A** ($-\mathbf A$) is the vector with the same magnitude as $\mathbf A$ and the opposite direction.
@ check | $\mathbf A$ is 6 m due east. Give the magnitude and direction of $-\mathbf A$.

### Four vector operations

There are four operations: addition and three kinds of multiplication.

**(i) Addition.** Place the tail of $\mathbf B$ at the head of $\mathbf A$. The sum $\mathbf A+\mathbf B$ is the vector from the tail of $\mathbf A$ to the head of $\mathbf B$. This is the rule for combining two displacements. Addition is **commutative**, $\mathbf A+\mathbf B=\mathbf B+\mathbf A$ (3 mi east then 4 mi north ends at the same place as 4 mi north then 3 mi east), and **associative**, $(\mathbf A+\mathbf B)+\mathbf C=\mathbf A+(\mathbf B+\mathbf C)$. To subtract a vector, add its opposite: $\mathbf A-\mathbf B=\mathbf A+(-\mathbf B)$.

@ wide t-add | Addition head to tail: both orders give the same diagonal, so $\mathbf A+\mathbf B=\mathbf B+\mathbf A$. Subtraction: $\mathbf A-\mathbf B=\mathbf A+(-\mathbf B)$.

**(ii) Multiplication by a scalar.** A positive scalar $a$ multiplies the magnitude and keeps the direction; a negative $a$ also reverses the direction. It is distributive: $a(\mathbf A+\mathbf B)=a\mathbf A+a\mathbf B$. For example, $2\mathbf A$ is twice as long as $\mathbf A$, and $-\tfrac12\mathbf A$ is half as long and points the other way.

**(iii) Dot product.** Put the two vectors tail to tail and let $\theta$ be the angle between them ($0\le\theta\le180^\circ$).

@ cue c-dot | The **dot product** (scalar product) is $\mathbf A\cdot\mathbf B\equiv AB\cos\theta$. It is a scalar. Geometrically it is $A$ times the **projection** of $\mathbf B$ along $\mathbf A$ (the length of the shadow $B\cos\theta$ that $\mathbf B$ casts on the line of $\mathbf A$).
@ check | $A=4$, $B=5$ and $\theta=60^\circ$. Find $\mathbf A\cdot\mathbf B$.

$$\mathbf A\cdot\mathbf B\equiv AB\cos\theta \tag{1.1}$$

The dot product is commutative, $\mathbf A\cdot\mathbf B=\mathbf B\cdot\mathbf A$, and distributive, $\mathbf A\cdot(\mathbf B+\mathbf C)=\mathbf A\cdot\mathbf B+\mathbf A\cdot\mathbf C$. Two special cases follow from $\cos0=1$ and $\cos90^\circ=0$:

- parallel vectors: $\mathbf A\cdot\mathbf B=AB$, and in particular $\mathbf A\cdot\mathbf A=A^2$;
- perpendicular vectors: $\mathbf A\cdot\mathbf B=0$.

The dot product gives the **law of cosines** at once. Let $\mathbf C=\mathbf A-\mathbf B$, the third side of the triangle formed by $\mathbf A$ and $\mathbf B$:

@ just
$$\begin{aligned}
C^2=\mathbf C\cdot\mathbf C&=(\mathbf A-\mathbf B)\cdot(\mathbf A-\mathbf B) && \why{dot with itself}\\
&=A^2-2\,\mathbf A\cdot\mathbf B+B^2 && \why{distribute}\\
&=A^2+B^2-2AB\cos\theta && \why{Eq. 1.1}
\end{aligned}$$
@ end

**(iv) Cross product.** The cross product needs a direction perpendicular to the two vectors.

@ cue c-unit | A **unit vector** has magnitude 1. It only carries a direction. We mark it with a hat: $\hat{\mathbf n}$. Any vector divided by its own magnitude is a unit vector: $\hat{\mathbf A}=\mathbf A/A$.
@ check | $\mathbf A$ has magnitude 5. What is the magnitude of $\mathbf A/5$?

@ cue c-cross | The **cross product** (vector product) is $\mathbf A\times\mathbf B\equiv AB\sin\theta\,\hat{\mathbf n}$, where $\hat{\mathbf n}$ is the unit vector perpendicular to the plane of $\mathbf A$ and $\mathbf B$. It is a vector. Its magnitude $AB\sin\theta$ is the **area of the parallelogram** that $\mathbf A$ and $\mathbf B$ span.
@ check | $A=3$, $B=2$ and $\theta=30^\circ$. Find $|\mathbf A\times\mathbf B|$.

$$\mathbf A\times\mathbf B\equiv AB\sin\theta\,\hat{\mathbf n} \tag{1.4}$$

There are two directions perpendicular to a plane, "in" and "out". The right-hand rule chooses one.

@ cue c-rhr | The **right-hand rule**: point the fingers of your right hand along the first vector and curl them, through the smaller angle, toward the second vector. The thumb gives the direction of $\hat{\mathbf n}$.
@ check | $\mathbf A$ points east and $\mathbf B$ points north, both on a level table. Does $\mathbf A\times\mathbf B$ point up or down?

@ wide t-dotcross | Left: the angle $\theta$ is measured tail to tail, and $B\cos\theta$ is the projection of $\mathbf B$ on $\mathbf A$. Right: $|\mathbf A\times\mathbf B|=AB\sin\theta$ is the shaded area; here $\mathbf A\times\mathbf B$ points out of the page.

The cross product is distributive, $\mathbf A\times(\mathbf B+\mathbf C)=\mathbf A\times\mathbf B+\mathbf A\times\mathbf C$, but **not commutative**. Turning from $\mathbf B$ to $\mathbf A$ curls the fingers the other way, so

$$\mathbf B\times\mathbf A=-(\mathbf A\times\mathbf B). \tag{1.6}$$

Parallel vectors give $\sin0=0$, so their cross product is zero. In particular $\mathbf A\times\mathbf A=\mathbf 0$, the zero vector (magnitude 0).

@ example x-wrench | A spanner turns a bolt. The handle vector $\mathbf A$ (from the bolt to the hand) is 0.25 m long and points east. The hand pushes with a force $\mathbf B$ of 40 N due north, in the same level plane. The bolt moves along $\mathbf A\times\mathbf B$.
@ check | Find $\theta$ between $\mathbf A$ and $\mathbf B$.
@ check | Find $|\mathbf A\times\mathbf B|$ (in N m).
@ check | Does the bolt move up out of the block or down into it?
@ check | The hand now pushes due south instead. Which way does the bolt move?

### Component form

Choose Cartesian axes $x$, $y$, $z$ and let $\hat{\mathbf x}$, $\hat{\mathbf y}$, $\hat{\mathbf z}$ be the unit vectors along them. Any vector can be written as

$$\mathbf A=A_x\hat{\mathbf x}+A_y\hat{\mathbf y}+A_z\hat{\mathbf z}.$$

@ cue c-comp | The **components** $A_x$, $A_y$, $A_z$ are the projections of $\mathbf A$ along the three axes: $A_x=\mathbf A\cdot\hat{\mathbf x}$, $A_y=\mathbf A\cdot\hat{\mathbf y}$, $A_z=\mathbf A\cdot\hat{\mathbf z}$. Example: $\mathbf A=3\hat{\mathbf x}-2\hat{\mathbf y}+\hat{\mathbf z}$ has $A_y=-2$.
@ check | Give $A_z$ for $\mathbf A=4\hat{\mathbf x}+7\hat{\mathbf z}$.

@ cue c-rhaxes | A **right-handed coordinate system** has the $x$ axis out of the page, the $y$ axis to the right and the $z$ axis up (or any rotation of this). In it $\hat{\mathbf x}\times\hat{\mathbf y}=+\hat{\mathbf z}$. A left-handed system (z down) reverses the signs; we use right-handed systems only.
@ check | In a right-handed system, what is $\hat{\mathbf x}\times\hat{\mathbf y}$?

Now each operation becomes a rule for components.

**Rule (i): to add vectors, add like components.**

$$\mathbf A+\mathbf B=(A_x+B_x)\hat{\mathbf x}+(A_y+B_y)\hat{\mathbf y}+(A_z+B_z)\hat{\mathbf z} \tag{1.7}$$

**Rule (ii): to multiply by a scalar, multiply each component.**

$$a\mathbf A=(aA_x)\hat{\mathbf x}+(aA_y)\hat{\mathbf y}+(aA_z)\hat{\mathbf z} \tag{1.8}$$

**Rule (iii): to calculate the dot product, multiply like components and add.** The unit vectors are mutually perpendicular and of length 1, so by Eq. (1.1)

$$\hat{\mathbf x}\cdot\hat{\mathbf x}=\hat{\mathbf y}\cdot\hat{\mathbf y}=\hat{\mathbf z}\cdot\hat{\mathbf z}=1,\qquad \hat{\mathbf x}\cdot\hat{\mathbf y}=\hat{\mathbf x}\cdot\hat{\mathbf z}=\hat{\mathbf y}\cdot\hat{\mathbf z}=0. \tag{1.9}$$

Expand the product into nine terms. Six of them contain two different unit vectors and vanish:

$$\begin{aligned}
\mathbf A\cdot\mathbf B&=(A_x\hat{\mathbf x}+A_y\hat{\mathbf y}+A_z\hat{\mathbf z})\cdot(B_x\hat{\mathbf x}+B_y\hat{\mathbf y}+B_z\hat{\mathbf z})\\
&=A_xB_x(\hat{\mathbf x}\cdot\hat{\mathbf x})+A_xB_y(\hat{\mathbf x}\cdot\hat{\mathbf y})+\dots+A_zB_z(\hat{\mathbf z}\cdot\hat{\mathbf z})\\
&=A_xB_x+A_yB_y+A_zB_z.
\end{aligned} \tag{1.10}$$

With $\mathbf B=\mathbf A$ this gives the three-dimensional **Pythagorean theorem**:

$$A=\sqrt{\mathbf A\cdot\mathbf A}=\sqrt{A_x^2+A_y^2+A_z^2}. \tag{1.11}$$

**Rule (iv): to calculate the cross product, form a determinant.** By the right-hand rule in a right-handed system,

$$\begin{gathered}\hat{\mathbf x}\times\hat{\mathbf x}=\hat{\mathbf y}\times\hat{\mathbf y}=\hat{\mathbf z}\times\hat{\mathbf z}=\mathbf 0,\\ \hat{\mathbf x}\times\hat{\mathbf y}=-\hat{\mathbf y}\times\hat{\mathbf x}=\hat{\mathbf z},\qquad \hat{\mathbf y}\times\hat{\mathbf z}=-\hat{\mathbf z}\times\hat{\mathbf y}=\hat{\mathbf x},\\ \hat{\mathbf z}\times\hat{\mathbf x}=-\hat{\mathbf x}\times\hat{\mathbf z}=\hat{\mathbf y}.\end{gathered} \tag{1.12}$$

Expand $\mathbf A\times\mathbf B$ into nine terms. The three like terms vanish; collect the other six by the unit vector they give:

$$\begin{aligned}
\mathbf A\times\mathbf B&=A_xB_y(\hat{\mathbf x}\times\hat{\mathbf y})+A_xB_z(\hat{\mathbf x}\times\hat{\mathbf z})\\
&\quad+A_yB_x(\hat{\mathbf y}\times\hat{\mathbf x})+A_yB_z(\hat{\mathbf y}\times\hat{\mathbf z})\\
&\quad+A_zB_x(\hat{\mathbf z}\times\hat{\mathbf x})+A_zB_y(\hat{\mathbf z}\times\hat{\mathbf y})\\
&=(A_yB_z-A_zB_y)\hat{\mathbf x}+(A_zB_x-A_xB_z)\hat{\mathbf y}\\
&\quad+(A_xB_y-A_yB_x)\hat{\mathbf z}.
\end{aligned} \tag{1.13}$$

This is the expansion, along the first row, of a determinant whose first row is $\hat{\mathbf x},\hat{\mathbf y},\hat{\mathbf z}$, whose second row is $\mathbf A$ and whose third row is $\mathbf B$:

$$\mathbf A\times\mathbf B=\begin{vmatrix}\hat{\mathbf x}&\hat{\mathbf y}&\hat{\mathbf z}\\ A_x&A_y&A_z\\ B_x&B_y&B_z\end{vmatrix}. \tag{1.14}$$

@ just
$$\begin{aligned}
\begin{vmatrix}a&b\\ c&d\end{vmatrix}&=ad-bc && \why{2 by 2 rule}\\
\begin{vmatrix}\hat{\mathbf x}&\hat{\mathbf y}&\hat{\mathbf z}\\ A_x&A_y&A_z\\ B_x&B_y&B_z\end{vmatrix}&=\hat{\mathbf x}\begin{vmatrix}A_y&A_z\\ B_y&B_z\end{vmatrix}\\
&\quad-\hat{\mathbf y}\begin{vmatrix}A_x&A_z\\ B_x&B_z\end{vmatrix}\\
&\quad+\hat{\mathbf z}\begin{vmatrix}A_x&A_y\\ B_x&B_y\end{vmatrix} && \why{signs \(+,-,+\)}
\end{aligned}$$
@ end

@ point method | **Finding an angle.** Compare the two forms of the dot product: compute $\mathbf A\cdot\mathbf B$ from components (Eq. 1.10), compute $A$ and $B$ (Eq. 1.11), then $\cos\theta=\mathbf A\cdot\mathbf B/AB$. The cross product gives a second check: $\sin\theta=|\mathbf A\times\mathbf B|/AB$.

@ example t-abex | Two vectors from the origin: $\mathbf A=\hat{\mathbf x}+2\hat{\mathbf y}+2\hat{\mathbf z}$ and $\mathbf B=2\hat{\mathbf x}+2\hat{\mathbf y}+\hat{\mathbf z}$ (lengths in metres).
@ check | Find $\mathbf A\cdot\mathbf B$.
@ check | Find $A$ and $B$.
@ check | Find the angle $\theta$ between them.
@ check | Find $\mathbf A\times\mathbf B$ by the determinant.
@ check | Find the area of the parallelogram spanned by $\mathbf A$ and $\mathbf B$.
@ check | Find $(\mathbf A\times\mathbf B)\cdot\mathbf A$. What does the answer tell you?

@ point check | $\mathbf A\cdot\mathbf B$ is a number; $\mathbf A\times\mathbf B$ is a vector. Never write $|\mathbf A\times\mathbf B|=AB\cos\theta$, and never swap the order in a cross product without changing the sign.

### Check answers

1. (c) charge. Velocity, force and momentum have directions.
2. Yes. A vector has no location; only length and direction matter.
3. 6 m, due west.
4. $\mathbf A\cdot\mathbf B=4\times5\times\cos60^\circ=10$.
5. 1. Dividing by the magnitude leaves only the direction.
6. $|\mathbf A\times\mathbf B|=3\times2\times\sin30^\circ=3$.
7. Up. Fingers east, curl toward north (anticlockwise seen from above): thumb up.
8. $\theta=90^\circ$ (east to north).
9. $0.25\times40\times\sin90^\circ=10$ N m.
10. Up out of the block: east $\times$ north points up.
11. Down into the block: $\mathbf A\times(-\mathbf B)=-(\mathbf A\times\mathbf B)$.
12. $A_z=7$.
13. $\hat{\mathbf z}$.
14. $\mathbf A\cdot\mathbf B=1\cdot2+2\cdot2+2\cdot1=8$ m².
15. $A=\sqrt{1+4+4}=3$ m and $B=\sqrt{4+4+1}=3$ m.
16. $\cos\theta=8/9$, so $\theta=27.3^\circ$.
17. $\mathbf A\times\mathbf B=(2\cdot1-2\cdot2)\hat{\mathbf x}-(1\cdot1-2\cdot2)\hat{\mathbf y}+(1\cdot2-2\cdot2)\hat{\mathbf z}=-2\hat{\mathbf x}+3\hat{\mathbf y}-2\hat{\mathbf z}$.
18. $|\mathbf A\times\mathbf B|=\sqrt{4+9+4}=\sqrt{17}=4.12$ m². Check: $AB\sin\theta=9\times0.458=4.12$.
19. $-2+6-4=0$. $\mathbf A\times\mathbf B$ is perpendicular to $\mathbf A$, as Eq. (1.4) requires.

### Practice

1. Let $\mathbf A=2\hat{\mathbf x}-\hat{\mathbf y}-2\hat{\mathbf z}$ and $\mathbf B=-2\hat{\mathbf x}+3\hat{\mathbf y}-\hat{\mathbf z}$. (a) Find $\mathbf A\cdot\mathbf B$, $A$ and $B$, and the angle between the vectors. (b) Find $\mathbf A\times\mathbf B$ and the area of the parallelogram they span. (c) Check that $\mathbf A\times\mathbf B$ is perpendicular to $\mathbf B$.

## Triple products and the separation vector
@ Electrodynamics I: E2, EM3

### Triple products

The cross product of two vectors is itself a vector, so we can dot or cross it with a third vector. This gives a **triple product**.

@ cue c-stp | The **scalar triple product** $\mathbf A\cdot(\mathbf B\times\mathbf C)$ is a number. Its size $|\mathbf A\cdot(\mathbf B\times\mathbf C)|$ is the **volume of the parallelepiped** (the slanted box) with edges $\mathbf A$, $\mathbf B$ and $\mathbf C$.
@ check | Three edges of a rectangular box are $2\hat{\mathbf x}$, $3\hat{\mathbf y}$ and $4\hat{\mathbf z}$. Find the scalar triple product of the three edges.

**Why it is the volume.** $|\mathbf B\times\mathbf C|$ is the area of the base parallelogram (Reading 1), and $\mathbf B\times\mathbf C$ is perpendicular to the base. If $\theta$ is the angle between $\mathbf A$ and that perpendicular, the height of the box is $|A\cos\theta|$. So

$$\begin{aligned}|\mathbf A\cdot(\mathbf B\times\mathbf C)|&=|\mathbf B\times\mathbf C|\;|A\cos\theta|\\&=\text{(base area)}\times\text{(height)}=\text{volume}.\end{aligned}$$

@ wide t-ppiped | The base is spanned by $\mathbf B$ and $\mathbf C$; $\hat{\mathbf n}$ is along $\mathbf B\times\mathbf C$; the height is $A\cos\theta$.

All three orders that keep the "alphabetical" cycle describe the same box, so

$$\mathbf A\cdot(\mathbf B\times\mathbf C)=\mathbf B\cdot(\mathbf C\times\mathbf A)=\mathbf C\cdot(\mathbf A\times\mathbf B). \tag{1.15}$$

The non-cyclic orders, $\mathbf A\cdot(\mathbf C\times\mathbf B)=\mathbf B\cdot(\mathbf A\times\mathbf C)=\mathbf C\cdot(\mathbf B\times\mathbf A)$, have the opposite sign, by Eq. (1.6). In components the scalar triple product is a determinant:

$$\mathbf A\cdot(\mathbf B\times\mathbf C)=\begin{vmatrix}A_x&A_y&A_z\\ B_x&B_y&B_z\\ C_x&C_y&C_z\end{vmatrix}. \tag{1.16}$$

@ just
$$\begin{aligned}
\mathbf B\times\mathbf C&=\begin{vmatrix}\hat{\mathbf x}&\hat{\mathbf y}&\hat{\mathbf z}\\ B_x&B_y&B_z\\ C_x&C_y&C_z\end{vmatrix} && \why{Eq. 1.14}\\
\mathbf A\cdot(\mathbf B\times\mathbf C)&=A_x(\mathbf B\times\mathbf C)_x+\dots && \why{Eq. 1.10}
\end{aligned}$$

So the first row $\hat{\mathbf x},\hat{\mathbf y},\hat{\mathbf z}$ of the determinant becomes $A_x,A_y,A_z$.
@ end

Two more facts follow. The dot and the cross may be interchanged, $\mathbf A\cdot(\mathbf B\times\mathbf C)=(\mathbf A\times\mathbf B)\cdot\mathbf C$ (this is Eq. 1.15 again). And three vectors lie in one plane (they are **coplanar**) exactly when the box is flat, that is when $\mathbf A\cdot(\mathbf B\times\mathbf C)=0$.

@ point check | $(\mathbf A\cdot\mathbf B)\times\mathbf C$ means nothing: $\mathbf A\cdot\mathbf B$ is a scalar, and you cannot cross a scalar with a vector.

@ example x-box | A leaning box has the three edges $\mathbf A=2\hat{\mathbf x}+\hat{\mathbf y}$, $\mathbf B=\hat{\mathbf x}+3\hat{\mathbf y}$ and $\mathbf C=\hat{\mathbf x}+\hat{\mathbf y}+4\hat{\mathbf z}$ (in cm) from one corner.
@ check | Find $\mathbf B\times\mathbf C$.
@ check | Find $\mathbf A\cdot(\mathbf B\times\mathbf C)$.
@ check | What is the volume of the box?
@ check | Without calculating, give $\mathbf C\cdot(\mathbf B\times\mathbf A)$.

@ cue c-vtp | The **vector triple product** $\mathbf A\times(\mathbf B\times\mathbf C)$ is a vector. $\mathbf B\times\mathbf C$ is perpendicular to the plane of $\mathbf B$ and $\mathbf C$, and crossing it with $\mathbf A$ brings the result back into that plane.
@ check | Is $\mathbf A\times(\mathbf B\times\mathbf C)$ in the plane of $\mathbf B$ and $\mathbf C$, or perpendicular to it?

### The BAC–CAB rule

The vector triple product reduces to dot products by the **BAC–CAB rule**:

$$\mathbf A\times(\mathbf B\times\mathbf C)=\mathbf B(\mathbf A\cdot\mathbf C)-\mathbf C(\mathbf A\cdot\mathbf B). \tag{1.17}$$

Read the right side aloud: "B A C minus C A B". The result is a combination of $\mathbf B$ and $\mathbf C$, so it lies in their plane, as the cue says.

**Proof by components.** Write $\mathbf D=\mathbf B\times\mathbf C$. By Eq. (1.13),

$$\begin{gathered}D_x=B_yC_z-B_zC_y,\qquad D_y=B_zC_x-B_xC_z,\\ D_z=B_xC_y-B_yC_x.\end{gathered}$$

The $x$ component of $\mathbf A\times\mathbf D$ is, again by Eq. (1.13), $A_yD_z-A_zD_y$:

$$\begin{aligned}
&[\mathbf A\times(\mathbf B\times\mathbf C)]_x\\
&\quad=A_y(B_xC_y-B_yC_x)-A_z(B_zC_x-B_xC_z)\\
&\quad=B_x(A_yC_y+A_zC_z)-C_x(A_yB_y+A_zB_z)\\
&\quad=B_x(A_xC_x+A_yC_y+A_zC_z)\\
&\qquad\;-C_x(A_xB_x+A_yB_y+A_zB_z)\\
&\quad=B_x(\mathbf A\cdot\mathbf C)-C_x(\mathbf A\cdot\mathbf B).
\end{aligned}$$

In the third line we added $A_xB_xC_x$ to the first bracket and subtracted it in the second, which changes nothing. The $y$ and $z$ components follow in the same way (replace $x\to y\to z\to x$). The three components together give Eq. (1.17).

@ point check | **Cross products are not associative.** $(\mathbf A\times\mathbf B)\times\mathbf C=-\mathbf C\times(\mathbf A\times\mathbf B)=-\mathbf A(\mathbf B\cdot\mathbf C)+\mathbf B(\mathbf A\cdot\mathbf C)$, a different vector. Example: $\mathbf A=\mathbf B=\hat{\mathbf x}$, $\mathbf C=\hat{\mathbf y}$. Then $\mathbf A\times(\mathbf B\times\mathbf C)=\hat{\mathbf x}\times\hat{\mathbf z}=-\hat{\mathbf y}$, but $(\mathbf A\times\mathbf B)\times\mathbf C=\mathbf 0\times\hat{\mathbf y}=\mathbf 0$.

Repeated use of Eq. (1.17) reduces any longer product, so an expression never needs more than one cross product in a term. For example:

$$(\mathbf A\times\mathbf B)\cdot(\mathbf C\times\mathbf D)=(\mathbf A\cdot\mathbf C)(\mathbf B\cdot\mathbf D)-(\mathbf A\cdot\mathbf D)(\mathbf B\cdot\mathbf C). \tag{1.18}$$

@ just
$$\begin{aligned}
&(\mathbf A\times\mathbf B)\cdot(\mathbf C\times\mathbf D)\\
&\;=\mathbf A\cdot[\mathbf B\times(\mathbf C\times\mathbf D)] && \why{swap dot, cross}\\
&\;=\mathbf A\cdot[\mathbf C(\mathbf B\cdot\mathbf D)-\mathbf D(\mathbf B\cdot\mathbf C)] && \why{BAC--CAB}\\
&\;=(\mathbf A\cdot\mathbf C)(\mathbf B\cdot\mathbf D)-(\mathbf A\cdot\mathbf D)(\mathbf B\cdot\mathbf C)
\end{aligned}$$
@ end

### Position, displacement and separation vectors

A point in space is given by its Cartesian coordinates $(x,y,z)$.

@ cue c-pos | The **position vector** of a point is the vector from the origin O to the point: $\mathbf r\equiv x\hat{\mathbf x}+y\hat{\mathbf y}+z\hat{\mathbf z}$. Its magnitude $r=\sqrt{x^2+y^2+z^2}$ is the distance from the origin, and $\hat{\mathbf r}=\mathbf r/r$ is the unit vector pointing radially outward.
@ check | Find $r$ and $\hat{\mathbf r}$ for the point $(3,4,0)$ m.

$$\begin{gathered}\mathbf r\equiv x\hat{\mathbf x}+y\hat{\mathbf y}+z\hat{\mathbf z},\qquad r=\sqrt{x^2+y^2+z^2},\\ \hat{\mathbf r}=\frac{\mathbf r}{r}=\frac{x\hat{\mathbf x}+y\hat{\mathbf y}+z\hat{\mathbf z}}{\sqrt{x^2+y^2+z^2}}\end{gathered} \tag{1.19--1.21}$$

@ cue c-disp | The **infinitesimal displacement vector** from $(x,y,z)$ to $(x+dx,\,y+dy,\,z+dz)$ is $d\mathbf l=dx\,\hat{\mathbf x}+dy\,\hat{\mathbf y}+dz\,\hat{\mathbf z}$. (It is $d\mathbf r$, but a separate name is useful later.)
@ check | A bead moves from $(1,1,1)$ to $(1.001,\,1,\,0.998)$. Write $d\mathbf l$.

In electrodynamics a problem usually has two points.

@ cue c-source | The **source point** $\mathbf r'$ is where an electric charge (or current) sits.
@ check | A charge sits at $(0,0,2)$ m. Is $(0,0,2)$ the source point or the field point?

@ cue c-field | The **field point** $\mathbf r$ is where we calculate the electric or magnetic field.
@ check | We want the field at the point $(5,0,0)$ m. Which symbol, $\mathbf r$ or $\mathbf r'$, labels it?

@ cue c-sep | The **separation vector** goes from the source point to the field point: $\boldsymbol{\mathscr R}\equiv\mathbf r-\mathbf r'$. Its magnitude is $\mathscr R=|\mathbf r-\mathbf r'|$ and its unit vector is $\hat{\boldsymbol{\mathscr R}}=\boldsymbol{\mathscr R}/\mathscr R$.
@ check | Source at $\mathbf r'=2\hat{\mathbf x}$ m, field point at $\mathbf r=5\hat{\mathbf x}$ m. Find $\boldsymbol{\mathscr R}$.

@ wide t-sep | Fig. 1.14: the separation vector $\boldsymbol{\mathscr R}=\mathbf r-\mathbf r'$ runs from the source point to the field point, because $\mathbf r'+\boldsymbol{\mathscr R}=\mathbf r$.

In Cartesian coordinates, subtract like components (Rule (i) with $-\mathbf r'$):

$$\boldsymbol{\mathscr R}=(x-x')\hat{\mathbf x}+(y-y')\hat{\mathbf y}+(z-z')\hat{\mathbf z} \tag{1.26}$$

$$\begin{gathered}\mathscr R=\sqrt{(x-x')^2+(y-y')^2+(z-z')^2},\\ \hat{\boldsymbol{\mathscr R}}=\frac{(x-x')\hat{\mathbf x}+(y-y')\hat{\mathbf y}+(z-z')\hat{\mathbf z}}{\sqrt{(x-x')^2+(y-y')^2+(z-z')^2}}.\end{gathered} \tag{1.27--1.28}$$

@ example x-bulb | A small lamp (the source) is at $(1,0,2)$ m and a light meter (the field point) is at $(4,4,2)$ m.
@ check | Find $\boldsymbol{\mathscr R}$.
@ check | Find $\mathscr R$.
@ check | Find $\hat{\boldsymbol{\mathscr R}}$ and check that its magnitude is 1.
@ check | Is the separation vector the same as $\mathbf r'-\mathbf r$? (yes / no)

### Check answers

1. $\begin{vmatrix}2&0&0\\0&3&0\\0&0&4\end{vmatrix}=24$, the volume of the $2\times3\times4$ box.
2. $\mathbf B\times\mathbf C=(3\cdot4-0\cdot1)\hat{\mathbf x}-(1\cdot4-0\cdot1)\hat{\mathbf y}+(1\cdot1-3\cdot1)\hat{\mathbf z}=12\hat{\mathbf x}-4\hat{\mathbf y}-2\hat{\mathbf z}$.
3. $2\cdot12+1\cdot(-4)+0\cdot(-2)=20$.
4. 20 cm³.
5. $-20$: the order C, B, A is not cyclic, so the sign flips.
6. In the plane of $\mathbf B$ and $\mathbf C$.
7. $r=5$ m and $\hat{\mathbf r}=0.6\,\hat{\mathbf x}+0.8\,\hat{\mathbf y}$.
8. $d\mathbf l=0.001\,\hat{\mathbf x}+0\,\hat{\mathbf y}-0.002\,\hat{\mathbf z}$.
9. The source point (the charge is there).
10. $\mathbf r$, the field point.
11. $\boldsymbol{\mathscr R}=3\hat{\mathbf x}$ m.
12. $\boldsymbol{\mathscr R}=(4-1)\hat{\mathbf x}+(4-0)\hat{\mathbf y}+(2-2)\hat{\mathbf z}=3\hat{\mathbf x}+4\hat{\mathbf y}$ m.
13. $\mathscr R=\sqrt{9+16}=5$ m.
14. $\hat{\boldsymbol{\mathscr R}}=0.6\,\hat{\mathbf x}+0.8\,\hat{\mathbf y}$; $\sqrt{0.36+0.64}=1$.
15. No. $\mathbf r'-\mathbf r=-\boldsymbol{\mathscr R}$ points from the field point back to the source.

### Practice

1. Let $\mathbf A=\hat{\mathbf x}+\hat{\mathbf y}+\hat{\mathbf z}$, $\mathbf B=\hat{\mathbf x}+2\hat{\mathbf y}$ and $\mathbf C=-\hat{\mathbf x}+3\hat{\mathbf y}+2\hat{\mathbf z}$. Find $\mathbf A\times(\mathbf B\times\mathbf C)$ twice: first by working out $\mathbf B\times\mathbf C$ and crossing, then by the BAC–CAB rule. Show that the two answers agree.
2. A point charge is at the source point $(3,-1,4)$ m. Find the separation vector to the field point $(-1,3,2)$ m, its magnitude, and the unit vector from the source point to the field point.

## Central forces and constant angular momentum
@ Mechanics II: M1, M2, M3, M4

### A force that always points at one place

Whirl a ball on a string around a peg fixed on a smooth table. Wherever the ball is, the string pulls it straight toward the peg. Its pull may depend on how far the ball is from the peg, but on nothing else. The Sun pulls a planet in the same way: always toward the Sun, with a strength that depends only on the distance.

@ wide w-whirl | A ball on a string around a peg: the pull (blue) always points along the string to the peg.

@ cue c-central | A **central force** is a force directed toward or away from a fixed point (usually the origin) whose magnitude depends only on the distance $r$ to that point. It has the form $\mathbf F=f(r)\,\hat{\mathbf r}$. Here $f(r)$ is a function of $r$ only and $\hat{\mathbf r}$ is the radial unit vector. If $f(r)<0$ the force is attractive (toward the origin); if $f(r)>0$ it is repulsive.
@ check | Is $\mathbf F=-3x\,\hat{\mathbf x}$ (a force along $x$ only) a central force about the origin in three dimensions? (yes / no)

$$\mathbf F=f(r)\,\hat{\mathbf r}$$

**Examples of central forces.**

- Gravitation between two masses, with one body fixed at the origin: $\mathbf F=-\dfrac{Gm_1m_2}{r^2}\,\hat{\mathbf r}$ (attractive).
- The electrostatic (Coulomb) force between two charges: $\mathbf F=\dfrac{Q_1Q_2}{4\pi\varepsilon_0r^2}\,\hat{\mathbf r}$ (repulsive for like charges).
- The force of an ideal spring fixed at the origin (an isotropic oscillator): $\mathbf F=-kr\,\hat{\mathbf r}$.
- Imagined forces such as $\mathbf F=(k/r^5)\,\hat{\mathbf r}$. They may not exist in nature, but we can still study them. The force between two molecules is close to a central force with the **Lennard-Jones** potential energy $V(r)=-a/r^6+b/r^{12}$.

@ cue c-primary | The **primary** is the much more massive body of a pair, which we treat as fixed at the origin. Strictly both bodies orbit their centre of mass. But if one mass is far larger, the centre of mass lies inside it, so it hardly moves. Example: the Earth for the International Space Station.
@ check | For the Earth and the International Space Station, which body is the primary?

@ point prerequisite | **Background: the exact two-body problem.** Without the "fixed primary" approximation the same results hold with $m$ replaced by the reduced mass $\mu=m_1m_2/(m_1+m_2)$, and with $\mathbf r$ the position of one body relative to the other. For the Sun and the Earth $\mu$ differs from the Earth's mass by 3 parts in a million. Section 2 (the equation of motion) shows this.

### Potential energy of a central force

@ cue c-cons | A force is **conservative** when the work it does on a particle moving between two points is the same for every path. Then a potential energy $V$ exists with $\mathbf F=-\nabla V$.
@ check | A force does 6 J of work along a straight path from P to Q and 4 J along a curved path from P to Q. Is it conservative?

**Every central force is conservative.** In a small displacement $d\mathbf l$, only the part of $d\mathbf l$ along $\hat{\mathbf r}$ changes $r$, so $\hat{\mathbf r}\cdot d\mathbf l=dr$. The work in that step is

$$dW=\mathbf F\cdot d\mathbf l=f(r)\,\hat{\mathbf r}\cdot d\mathbf l=f(r)\,dr.$$

From $r_1$ to $r_2$ the work is $\int_{r_1}^{r_2}f(r)\,dr$. It depends only on the two end distances, not on the path. So the force is conservative.

@ cue c-pe | The **potential energy** of a central force is $V(r)=-\displaystyle\int_{r_0}^{r}f(r')\,dr'$, where $r_0$ is a reference distance at which $V=0$. It is minus the work the force does when the particle moves out from $r_0$ to $r$. The force follows back from $f(r)=-dV/dr$.
@ check | For a force with $V(r)=5/r^2$ (in SI units), find $f(r)$.

$$V(r)=-\int_{r_0}^{r}f(r')\,dr',\qquad f(r)=-\frac{dV}{dr} \tag{1}$$

**Gravitational potential energy.** Take a mass $m$ at distance $r$ from a fixed mass $M$. The force is $f(r)=-GMm/r^2$. Choose the reference point at infinity, $r_0=\infty$, so that $V(\infty)=0$:

$$\begin{aligned}
V(r)&=-\int_{\infty}^{r}\left(-\frac{GMm}{r'^2}\right)dr'=GMm\int_{\infty}^{r}\frac{dr'}{r'^2}\\
&=GMm\left[-\frac1{r'}\right]_{\infty}^{r}=GMm\left(-\frac1r+0\right)\\
&=-\frac{GMm}{r}.
\end{aligned} \tag{2}$$

**Check by differentiating.** $-\dfrac{dV}{dr}=-\dfrac{d}{dr}\left(-\dfrac{GMm}{r}\right)=-\dfrac{GMm}{r^2}=f(r)$. The sign is negative at every finite $r$: the masses are bound, and we must do work $GMm/r$ on $m$ to take it from $r$ to infinity.

@ wide w-sunforce | A planet in the Sun's field: the force (coral) points at the Sun, whatever the planet's position on its orbit.

@ point method | **Choosing $r_0$.** Choose the reference where the potential energy is simplest. For gravity and the Coulomb force, $r_0=\infty$ (the force vanishes there). For a spring, $r_0=0$ (the natural length), which gives $V=\tfrac12kr^2$.

### The angular momentum is constant

@ cue c-angmom | The **angular momentum** of a particle about the origin is $\mathbf l=\mathbf r\times\mathbf p$, where $\mathbf r$ is its position and $\mathbf p=m\mathbf v$ its linear momentum. Unit: kg m²/s. Example: a 2 kg ball moving at 3 m/s at right angles to a 0.5 m radius vector has $l=0.5\times2\times3=3$ kg m²/s.
@ check | A 1 kg ball at $\mathbf r=2\hat{\mathbf x}$ m moves with $\mathbf v=4\hat{\mathbf y}$ m/s. Find $\mathbf l$.

@ cue c-torque | The **torque** of a force about the origin is $\boldsymbol\tau=\mathbf r\times\mathbf F$. Torque is the rate of change of angular momentum: $d\mathbf l/dt=\boldsymbol\tau$.
@ check | A force acts along the line from the origin to the particle. What is its torque about the origin?

@ just
$$\begin{aligned}
\frac{d\mathbf l}{dt}&=\frac{d}{dt}(\mathbf r\times\mathbf p)=\dot{\mathbf r}\times\mathbf p+\mathbf r\times\dot{\mathbf p} && \why{product rule}\\
&=\mathbf v\times m\mathbf v+\mathbf r\times\mathbf F && \why{\(\dot{\mathbf r}=\mathbf v\), Newton II}\\
&=\mathbf 0+\mathbf r\times\mathbf F=\boldsymbol\tau && \why{\(\mathbf v\times\mathbf v=\mathbf 0\)}
\end{aligned}$$
@ end

For a central force, $\mathbf F=f(r)\hat{\mathbf r}$ and $\mathbf r=r\hat{\mathbf r}$, so

$$\frac{d\mathbf l}{dt}=\mathbf r\times f(r)\hat{\mathbf r}=r\hat{\mathbf r}\times f(r)\hat{\mathbf r}=rf(r)\,(\hat{\mathbf r}\times\hat{\mathbf r})=\mathbf 0. \tag{3}$$

A central force exerts no torque, so **the angular momentum is constant**: both its magnitude and its direction. This is the most important property of motion under any central force.

@ point prerequisite | **Background: a second proof with the Lagrangian (Mechanics I).** In plane polar coordinates the kinetic energy is $T=\tfrac12m(\dot r^2+r^2\dot\theta^2)$ and the potential energy is $V=-\int_{r_0}^rf(r)\,dr$. The Lagrangian $L=T-V$ does not contain $\theta$ ($\theta$ is ignorable), so $\partial L/\partial\dot\theta=mr^2\dot\theta=l$ is constant.

### The motion is in a plane

**First argument (force).** At any instant the particle lies in the plane through the origin that contains its position vector $\mathbf r$ and velocity $\mathbf v$. It can leave this plane only if its acceleration has a component perpendicular to the plane. For a central force the force, and so the acceleration, lies along $\mathbf r$, which is in the plane. So there is no perpendicular acceleration, and the particle stays in the plane.

**Second argument (angular momentum).** By the definition of the cross product, $\mathbf l=m\,\mathbf r\times\mathbf v$ is perpendicular to both $\mathbf r$ and $\mathbf v$. Dot it with $\mathbf r$:

$$\mathbf r\cdot\mathbf l=m\,\mathbf r\cdot(\mathbf r\times\mathbf v)=m\,\mathbf v\cdot(\mathbf r\times\mathbf r)=0. \tag{4}$$

(We used the cyclic rule, Eq. 1.15 of Electrodynamics.) So at every instant $\mathbf r$ is perpendicular to $\mathbf l$. But $\mathbf l$ is a constant vector, so $\mathbf r$ always lies in one fixed plane: the plane through the origin perpendicular to $\mathbf l$. The orbit is a **plane curve**.

@ wide t-lplane | Fig. 10.2: $\mathbf l$ is perpendicular to the plane of $\mathbf r$ and $\mathbf v$. Because $\mathbf l$ is constant, the plane is fixed.

Because the motion is in a plane, two coordinates are enough: $x$ and $y$, or the plane polar coordinates $r$ and $\theta$, with the origin at the primary and $\theta$ measured from a fixed line in space. Astronomers use the line toward the "First Point in Aries".

@ point method | **Writing an answer: features of central force motion.** (1) The angular momentum $\mathbf l$ is constant in magnitude and direction (no torque). (2) The motion is confined to a fixed plane perpendicular to $\mathbf l$. (3) The radius vector sweeps out equal areas in equal times (next reading). (4) The force is conservative, so the total energy $E=T+V(r)$ is constant. (5) Two polar coordinates $(r,\theta)$ describe the motion completely.

@ wide w-plane | The orbit (blue) lies in a fixed plane; the constant angular momentum (coral) stands perpendicular to it.

### Circular orbits and the angular momentum

To use Newton's second law in polar coordinates we need the acceleration in polar form.

@ point prerequisite | **Background: velocity and acceleration in polar coordinates (Mechanics I).** With $\mathbf r=r\hat{\mathbf r}$, the unit vectors turn as the particle moves: $d\hat{\mathbf r}/dt=\dot\theta\,\hat{\boldsymbol\theta}$ and $d\hat{\boldsymbol\theta}/dt=-\dot\theta\,\hat{\mathbf r}$. Differentiating twice gives $\mathbf v=\dot r\,\hat{\mathbf r}+r\dot\theta\,\hat{\boldsymbol\theta}$ and the result below.

$$\begin{aligned}
\mathbf v&=\frac{d}{dt}(r\hat{\mathbf r})=\dot r\,\hat{\mathbf r}+r\dot\theta\,\hat{\boldsymbol\theta}\\
\mathbf a&=\ddot r\,\hat{\mathbf r}+\dot r\dot\theta\,\hat{\boldsymbol\theta}+\dot r\dot\theta\,\hat{\boldsymbol\theta}+r\ddot\theta\,\hat{\boldsymbol\theta}-r\dot\theta^2\,\hat{\mathbf r}\\
&=(\ddot r-r\dot\theta^2)\,\hat{\mathbf r}+(r\ddot\theta+2\dot r\dot\theta)\,\hat{\boldsymbol\theta}.
\end{aligned} \tag{5}$$

The angular momentum in polar coordinates follows from $\mathbf v$: only the $\hat{\boldsymbol\theta}$ part of $\mathbf v$ is perpendicular to $\mathbf r$, and $\hat{\mathbf r}\times\hat{\boldsymbol\theta}$ is the unit normal $\hat{\mathbf z}$ of the plane, so

$$\mathbf l=m\,r\hat{\mathbf r}\times(\dot r\hat{\mathbf r}+r\dot\theta\hat{\boldsymbol\theta})=mr^2\dot\theta\,\hat{\mathbf z},\qquad l=mr^2\dot\theta. \tag{6}$$

@ cue c-circ | A **circular orbit** keeps a constant distance $r=r_0$ from the centre of force, so $\dot r=0$ and $\ddot r=0$.
@ check | In a circular orbit, what is the radial velocity $\dot r$?

**The method for any central force.** Newton's second law, $m\mathbf a=f(r)\hat{\mathbf r}$, with Eq. (5) and $\dot r=\ddot r=0$, gives two equations, one for each unit vector:

$$\hat{\mathbf r}:\quad -mr_0\dot\theta^2=f(r_0),\qquad\qquad \hat{\boldsymbol\theta}:\quad mr_0\ddot\theta=0. \tag{7}$$

The second equation gives $\ddot\theta=0$: the angular velocity $\dot\theta$ is constant. Multiply the first equation by $mr_0^3$ and use $l=mr_0^2\dot\theta$ from Eq. (6):

$$-m^2r_0^4\dot\theta^2=mr_0^3f(r_0)\quad\Longrightarrow\quad l^2=-mr_0^3\,f(r_0). \tag{8}$$

Since $r_0$ and $\dot\theta$ are both constant, $l=mr_0^2\dot\theta$ is constant, as Eq. (3) said it must be. For an attractive force $f(r_0)<0$, so $l^2>0$.

@ example t-circ | A satellite of mass 500 kg moves in a circular orbit of radius $r_0=7.0\times10^6$ m about the Earth, under the inverse-square force $f(r)=-GMm/r^2$ with $GM=3.99\times10^{14}$ m³/s².
@ check | Put $f(r_0)=-GMm/r_0^2$ into Eq. (8). Show that $l=m\sqrt{GMr_0}$.
@ check | Find $l$ for the satellite.
@ check | Find $\dot\theta$ from $l=mr_0^2\dot\theta$.
@ check | For a different force, $f(r)=-k/r^4$, Eq. (8) gives $l^2=$ ? Does this $l$ depend on the orbit radius?

### Check answers

1. No. Its direction is always along $\hat{\mathbf x}$, not along $\hat{\mathbf r}$ (at a point on the $y$ axis it is not radial), and its size depends on $x$, not only on $r$.
2. The Earth.
3. No: the work depends on the path.
4. $f=-dV/dr=-\dfrac{d}{dr}(5r^{-2})=10/r^3$ (repulsive).
5. $\mathbf l=m\,\mathbf r\times\mathbf v=1\times2\times4\,(\hat{\mathbf x}\times\hat{\mathbf y})=8\hat{\mathbf z}$ kg m²/s.
6. Zero: $\mathbf r\times\mathbf F=\mathbf 0$ for parallel vectors.
7. $\dot r=0$.
8. $l^2=-mr_0^3(-GMm/r_0^2)=GMm^2r_0$, so $l=m\sqrt{GMr_0}$.
9. $l=500\sqrt{3.99\times10^{14}\times7.0\times10^6}=2.64\times10^{13}$ kg m²/s.
10. $\dot\theta=l/mr_0^2=1.08\times10^{-3}$ rad/s.
11. $l^2=-mr_0^3(-k/r_0^4)=mk/r_0$. Yes, it depends on $r_0$.

### Practice

1. A charged particle moves near a fixed nucleus and feels $\mathbf F=-\dfrac{\alpha}{r^2}\hat{\mathbf r}$ with $\alpha>0$. (a) Is the force central? Attractive or repulsive? (b) Find its potential energy, taking $V(\infty)=0$. (c) Show from the torque that the particle moves in a fixed plane.
2. Use $V=-\int_{r_0}^rf\,dr$ to find the potential energy of the spring force $f(r)=-kr$. Choose $r_0$ suitably and say why.
3. For the Lennard-Jones potential energy $V(r)=-a/r^6+b/r^{12}$, find $f(r)$ from Eq. (1) and the distance at which the force changes from attractive to repulsive.
4. The Earth ($m=5.97\times10^{24}$ kg) moves in a nearly circular orbit of radius $1.50\times10^{11}$ m about the Sun ($GM=1.33\times10^{20}$ m³/s²). Use Eq. (8) to find its angular momentum.

## Kepler's laws and the law of equal areas
@ Mechanics II: M5, M6

### Kepler's three laws

Johannes Kepler (1571–1630) inherited the planetary observations of Tycho Brahe. He found that the orbits of the planets are not circles but ellipses. He summed up the data in three statements, now called **Kepler's laws of planetary motion**:

1. The orbit of a planet is an ellipse with the Sun at one focus.
2. The radius vector of a planet (the Sun–planet line) sweeps out equal areas in equal times.
3. The period of a planet squared is proportional to the cube of the semimajor axis of its elliptical orbit.

They are **empirical laws**: they were obtained from the data and had no theoretical basis. About 70 years later Newton showed that they follow from his law of gravitation and his laws of motion. This reading proves the second law. The third law is proved here for a circular orbit; the proofs for the ellipse come in section 4.

@ cue c-ellipse | An **ellipse** is the curve of points whose distances from two fixed points, the **foci** (singular: focus), add up to a constant. Draw it with a loop of string around two pins: the pencil keeps the string taut. A circle is an ellipse whose two foci coincide.
@ check | P is on an ellipse, 3 cm from one focus and 7 cm from the other. Q is on the same ellipse, 4 cm from the first focus. How far is Q from the second focus?

@ cue c-semimajor | The **semimajor axis** $a$ is half the longest diameter of the ellipse (the major axis). The semiminor axis $b$ is half the shortest. For a circle $a=b=$ the radius.
@ check | The longest diameter of an orbit is $3.0\times10^{11}$ m. What is $a$?

@ wide t-ellipse | An ellipse with the Sun at focus F: semimajor axis $a$, semiminor axis $b$; the distances from any point to the two foci add to $2a$.

@ cue c-period | The **period** $T$ is the time a planet takes to go once around its orbit. The Earth's period is 1 year.
@ check | A moon goes round its planet 4 times in 30 days. What is its period?

### The law of equal areas

@ cue c-areal | The **areal velocity** $dA/dt$ is the rate at which the radius vector sweeps out area. Kepler's second law says it is constant.
@ check | A radius vector sweeps $6\times10^{15}$ m² in 2 days. What area does it sweep in 5 days, if the areal velocity is constant?

**Proof.** In a short time $dt$ the planet moves from P to P′ and the radius vector turns through the small angle $d\theta$. The area swept is the thin triangle with two sides $r$ and the angle $d\theta$ between them:

@ just
$$\begin{aligned}
dA&=\tfrac12\,(\text{base})(\text{height}) && \why{triangle area}\\
&=\tfrac12\,r\,(r\,d\theta) && \why{height is the arc}\\
\frac{dA}{dt}&=\tfrac12\,r^2\,\frac{d\theta}{dt}=\tfrac12\,r^2\dot\theta && \why{divide by time}
\end{aligned}$$
@ end

@ wide t-sweep | In time $dt$ the radius vector turns through $d\theta$ and sweeps the thin triangle $dA=\tfrac12r^2d\theta$.

Now use the angular momentum in polar coordinates, $l=mr^2\dot\theta$ (Eq. 6 of the previous reading), so $r^2\dot\theta=l/m$:

$$\frac{dA}{dt}=\frac12r^2\dot\theta=\frac{l}{2m}. \tag{9}$$

For any central force $l$ is constant (Eq. 3 of the previous reading). So $dA/dt$ is constant: **the radius vector sweeps out equal areas in equal times.** (With the reduced mass, $dA/dt=l/2\mu$.)

@ wide t-areas | Equal areas in equal times: the two shaded areas are swept in the same time. Near the Sun the radius vector is short, so the planet must move faster to sweep the same area.

**Significance.** Kepler's second law is angular momentum conservation written in geometry. It holds for every central force, not only gravity, and it tells us how the speed changes around the orbit. The part of the velocity perpendicular to $\mathbf r$ is $v_\perp=r\dot\theta=l/(mr)$. So the planet moves fastest where it is nearest the Sun and slowest where it is farthest away. Read the other way, Newton used the law: equal areas mean $l$ is constant, so there is no torque, so the force on a planet points at the Sun.

@ point method | **At the nearest and farthest points** of an orbit the velocity is perpendicular to $\mathbf r$, so $l=mrv$ there, and $r_1v_1=r_2v_2$.

@ example t-earth | The Earth goes once round its nearly circular orbit, of radius $a=1.50\times10^{11}$ m, in $T=3.16\times10^7$ s.
@ check | What area does the radius vector sweep in one period?
@ check | Find the areal velocity $dA/dt$.
@ check | What area does it sweep in one quarter of a year?

### Kepler's third law

Kepler's third law says $T^2\propto a^3$. For two planets (or two moons of the same planet),

$$\frac{T_1^2}{T_2^2}=\frac{a_1^3}{a_2^3}\qquad\text{so}\qquad T_2=T_1\left(\frac{a_2}{a_1}\right)^{3/2}. \tag{10}$$

For a nearly circular orbit, $a$ is the mean orbital radius.

**Proof for a circular orbit.** Use the method of the previous reading. For a circular orbit of radius $r$ about a primary of mass $M$, the radial equation (7) with $f(r)=-GMm/r^2$ gives

$$mr\dot\theta^2=\frac{GMm}{r^2}\quad\Longrightarrow\quad \dot\theta^2=\frac{GM}{r^3}.$$

The angular velocity is constant, so one orbit ($2\pi$ rad) takes $T=2\pi/\dot\theta$:

$$T^2=\frac{4\pi^2}{\dot\theta^2}=\frac{4\pi^2}{GM}\,r^3. \tag{11}$$

$T^2$ is proportional to $r^3$, and the constant $4\pi^2/GM$ depends only on the primary. That is why the ratio form (10) works for all bodies that orbit the same primary.

@ example x-saturn | Two moons of Saturn: Rhea has mean orbital radius $5.27\times10^8$ m and period 4.52 days. Dione orbits at $3.77\times10^8$ m.
@ check | Is Dione's period longer or shorter than Rhea's?
@ check | Find the ratio $(a_{\rm Dione}/a_{\rm Rhea})^{3/2}$.
@ check | Find Dione's period in days.
@ check | Mars orbits the Sun at $a=1.524$ AU (the Earth's is 1 AU). Find its period in years.

### Check answers

1. The sum is $3+7=10$ cm, so Q is $10-4=6$ cm from the second focus.
2. $a=1.5\times10^{11}$ m.
3. $30/4=7.5$ days.
4. $6\times10^{15}\times5/2=1.5\times10^{16}$ m².
5. The whole ellipse, here a circle: $\pi a^2=7.07\times10^{22}$ m².
6. $7.07\times10^{22}/3.16\times10^7=2.24\times10^{15}$ m²/s.
7. One quarter of the area, $1.77\times10^{22}$ m², because equal areas take equal times.
8. Shorter: it is closer to Saturn.
9. $(3.77/5.27)^{3/2}=0.605$.
10. $4.52\times0.605=2.73$ days.
11. $1.524^{3/2}=1.88$ years.

### Practice

1. A comet is $8.0\times10^{10}$ m from the Sun at its nearest point, where its speed is 60 km/s. Its farthest point is $4.0\times10^{11}$ m from the Sun. Use Kepler's second law to find its speed at the farthest point.
2. Jupiter's mean distance from the Sun is 5.20 times the Earth's. Use Kepler's third law to find Jupiter's period in years.

## Frames of reference and the Galilean transformation
@ Modern Physics: P1, P2

### Comparing two observers

An observer in a car parked by a highway sees a large rock at rest. An observer in a car moving along the highway sees the rock rush past. A **theory of relativity** lets the two observers change one statement ("the rock is at rest") into the other ("the rock is moving"). More generally, it lets us write the laws of physics in different frames of reference. The mathematical rule that does this is called a **transformation**.

@ cue c-frame | A **frame of reference** is a set of coordinate axes with calibrated metre sticks and synchronized clocks, used by an observer to give every event its coordinates $x,y,z,t$.
@ check | How many numbers does a frame of reference give to one event?

@ cue c-event | An **event** is something that happens at a particular point in space and at a particular time, for example a collision between two particles.
@ check | Is "a lamp flashes at the origin at $t=2$ s" an event? (yes / no)

### Inertial and non-inertial frames

Drop a ball in a railway wagon that glides along a straight track at constant speed. To the passenger, the ball falls straight down at his feet, just as it would in a wagon at rest. In this frame Newton's laws work without any correction.

@ wide w-train | A wagon moving at constant velocity: the dropped ball falls straight down beside the passenger, as in a wagon at rest.

@ cue c-inertial | An **inertial frame** is a frame in which Newton's first law (the law of inertia) holds: an object at rest, or moving with constant velocity, stays so unless an external force acts on it. Any frame that moves with constant velocity relative to an inertial frame is also inertial. Example: a non-rotating rocket floating in interstellar space with its engines off.
@ check | Frame S is inertial. Frame S′ moves relative to S at a constant 30 m/s due east. Is S′ inertial?

@ cue c-noninertial | A **non-inertial frame** is an accelerating or rotating frame. In it a free object seems to accelerate with no force acting, so Newton's laws hold only if we add **fictitious (pseudo) forces**. Examples: an accelerating car, a rotating merry-go-round, a descending roller coaster.
@ check | You sit in a car that brakes hard, and you lurch forward though nothing pushes you. Is the car's frame inertial or non-inertial?

@ example x-merry | A ball rolls freely across a rotating merry-go-round. A person on the ground sees it move in a straight line. A child riding the merry-go-round sees its path curve to one side.
@ check | In whose frame does the ball obey Newton's first law?
@ check | What must the child add to Newton's laws to explain the curve?

An observer at rest on the Earth is not exactly in an inertial frame, because the Earth rotates about its axis and orbits the Sun. The accelerations of these motions are small, so we can usually treat the Earth's surface as an inertial frame. Their effects are still visible, for example in the circulation of air around centres of high or low pressure.

@ point method | **Writing an answer: inertial and non-inertial frames.** Compare the two kinds of frame under the four heads of the table below, and give an example of each.

| | Inertial | Non-inertial |
| --- | --- | --- |
| Frame moves | at rest or constant velocity | accelerating or rotating |
| First law | holds | fails without pseudo forces |
| Pseudo forces | none | $-m\mathbf A$; centrifugal, Coriolis |
| Examples | rocket, engines off; Earth (nearly) | braking car; merry-go-round |

### The Galilean transformation

Two observers O and O′ are each at rest in their own inertial frame. O′ moves relative to O with constant velocity $\mathbf u$ along the common $xx'$ direction (so O′ sees O moving with $-\mathbf u$). Both use calibrated metre sticks and synchronized clocks, so any difference between their coordinates of one event comes from their frames, not from their instruments.

Two assumptions are made:

- **absolute time**: time is the same for all observers, $t=t'$ (a postulate of classical physics);
- the origins coincide at $t=0$.

@ wide t-frames | Fig. 2.2: O′ moves along $x$ with speed $u$. After time $t$ its origin is at $x=ut$, so a point P at $x'$ in O′ is at $x=x'+ut$ in O.

**Derivation.** Take an object at P, at the coordinates $x',y',z'$ in O′. In time $t$ the origin of O′ has moved a distance $ut$ along $x$. So O sees the object at $x=x'+ut$. The motion is along $x$ only, so the $y$ and $z$ coordinates are the same in both frames. This gives the **Galilean coordinate transformation**:

$$x'=x-ut,\qquad y'=y,\qquad z'=z,\qquad t'=t. \tag{2.1}$$

@ cue c-galilean | The **Galilean transformation** (Eq. 2.1) gives the coordinates of an event in a frame O′ that moves with constant velocity $u$ along $x$, from its coordinates in O, assuming absolute time $t'=t$. The inverse is $x=x'+ut'$.
@ check | O′ moves at $u=10$ m/s. An event is at $x=50$ m, $t=3$ s in O. Find $x'$.

**Velocities.** Differentiate Eq. (2.1) with respect to $t'$ on the left and $t$ on the right (allowed because $t'=t$):

$$v'_x=v_x-u,\qquad v'_y=v_y,\qquad v'_z=v_z. \tag{2.2}$$

**Accelerations.** Differentiate again. The relative velocity $u$ is constant, so $du/dt=0$:

$$a'_x=a_x,\qquad a'_y=a_y,\qquad a'_z=a_z. \tag{2.3}$$

Both observers measure the same acceleration. Mass and force are also the same for both, so if $\mathbf F=m\mathbf a$ holds in O it holds in O′. **Newton's laws have the same form in all inertial frames.** This is the classical (Galilean) principle of relativity: no mechanics experiment can tell which inertial frame is "at rest".

@ example t-cars | Two cars travel in the same direction at constant speeds measured by a ground observer: car A at 80 km/h and car B at 50 km/h.
@ check | Take O on the ground and O′ in car B. What is $u$?
@ check | Find the velocity of car A relative to car B.
@ check | Find the velocity of car B relative to car A.

@ example t-wind | An aeroplane flies due east at 400 km/h relative to the air. A wind blows due north at 60 km/h relative to the ground. Let O′ move with the air (so $u=60$ km/h, and take the $x$ axis north and the $y$ axis east).
@ check | Give $v'_x$ and $v'_y$ of the plane.
@ check | Find $v_x$ and $v_y$ relative to the ground.
@ check | Find the plane's speed and direction relative to the ground.

@ point check | **Light.** By Eq. (2.2) a light beam moving at $c$ in O′ would move at $c+u$ in O. The next reading shows that experiment does not agree. The Galilean transformation works for everyday speeds but fails near the speed of light.

### Check answers

1. Four: $x,y,z,t$.
2. Yes: it has one place and one time.
3. Yes: constant velocity relative to an inertial frame.
4. Non-inertial: the car is decelerating.
5. The ground observer's frame (inertial).
6. Fictitious (pseudo) forces: the centrifugal and Coriolis forces of the rotating frame.
7. $x'=50-10\times3=20$ m.
8. $u=50$ km/h.
9. $v'_x=80-50=30$ km/h, in the direction of motion.
10. $-30$ km/h: car B moves backward relative to car A at 30 km/h.
11. $v'_x=0$ (north) and $v'_y=400$ km/h (east).
12. $v_x=v'_x+u=60$ km/h and $v_y=v'_y=400$ km/h.
13. $\sqrt{60^2+400^2}=404$ km/h, at $\tan^{-1}(60/400)=8.5^\circ$ north of east.

### Practice

1. A train moves at 25 m/s on a straight track. A passenger walks toward the front of the train at 1.5 m/s relative to the train. A second passenger walks toward the back at the same speed relative to the train. Find each passenger's velocity relative to the ground, and the velocity of the second passenger relative to the first.
2. Frame O′ moves relative to O along $x$ at $u=20$ m/s, with the origins together at $t=0$. At $t=5$ s an object is at $x=155$ m in O, moving with $v_x=15$ m/s and accelerating at $a_x=2$ m/s². Use the Galilean transformation to find $x'$, $v'_x$ and $a'_x$.

## The Michelson–Morley experiment
@ Modern Physics: P3, P4

### A race in a river

The Galilean transformation works for balls and cars. Does it also hold for a light beam? Before the experiment, look at a swimmer.

A swimmer swims at speed $c$ in still water. In a river the current flows at speed $u<c$. Let O be the bank and O′ the water, moving at $u$ along $x$. The swimmer always moves at $c$ relative to the water.

@ example x-swim | Race 1: the swimmer goes a distance $L$ upstream and back. Race 2: the swimmer goes a distance $L$ straight across the river and back.
@ check | Upstream, $v'_x=-c$. Use Eq. (2.2) to give the speed relative to the bank.
@ check | Give the speed relative to the bank downstream.
@ check | To go straight across, $v_x=0$. What must $v'_x$ be?

**Race 1, upstream and back.** By Eq. (2.2), $v_x=v'_x+u$. Upstream $v'_x=-c$, so $|v_x|=c-u$ and $t_{\rm up}=L/(c-u)$. Downstream $v'_x=+c$, so $v_x=c+u$ and $t_{\rm down}=L/(c+u)$. The total time is

$$\begin{aligned}t_1&=\frac{L}{c-u}+\frac{L}{c+u}=\frac{L(c+u)+L(c-u)}{c^2-u^2}\\&=\frac{2Lc}{c^2-u^2}=\frac{2L}{c}\,\frac{1}{1-u^2/c^2}.\end{aligned} \tag{2.4}$$

**Race 2, across and back.** To go straight across, the swimmer must head partly upstream, so that $v'_x=-u$ cancels the current and $v_x=0$. The speed relative to the water is still $c$, so $\sqrt{v'^2_x+v'^2_y}=c$ and

$$v'_y=\sqrt{c^2-u^2},\qquad t_2=\frac{2L}{\sqrt{c^2-u^2}}=\frac{2L}{c}\,\frac{1}{\sqrt{1-u^2/c^2}}. \tag{2.5}$$

@ wide t-swim | Fig. 2.5: (a) upstream the bank sees speed $c-u$, downstream $c+u$; (b) to go straight across, the swimmer heads upstream so that the velocity relative to the bank is $\sqrt{c^2-u^2}$ across.

The two times differ: $t_1>t_2$, because $1/(1-x)>1/\sqrt{1-x}$ for $0<x<1$. **A current makes the up-and-back trip take longer than the across-and-back trip.** Measuring the difference would give the speed of the current.

### The ether

Every wave known in the 19th century needed a medium: sound needs air, and seismic waves need rock. So physicists assumed that light also travels in a medium.

@ cue c-ether | The **ether** (luminiferous ether) was a supposed invisible, massless medium that filled all space and existed only to carry light waves. Light would travel at exactly $c$ only in the frame at rest in the ether, the preferred frame.
@ check | According to the ether theory, in how many frames does light travel at exactly $c$?

If the Earth moves through the ether with speed $u$, the Earth is like the bank and the ether is like the river: an "ether wind" blows past the laboratory. A light beam sent along the wind and back should take the time $t_1$ of Eq. (2.4), and one sent across and back should take $t_2$ of Eq. (2.5). The Michelson–Morley experiment (1887) looked for this difference.

### The apparatus

@ cue c-splitter | A **half-silvered mirror** (beam splitter) reflects half of a light beam and lets the other half pass. Set at $45^\circ$, it splits one beam into two beams at right angles.
@ check | A beam splitter at $45^\circ$ receives one beam. How many beams leave it, and at what angle to each other?

Michelson's **interferometer** splits a beam of monochromatic light (one wavelength $\lambda$) into two beams. The two beams travel different paths and are then recombined, and any phase difference between them shows up as fringes.

@ wide t-mm | Fig. 2.6: light from the source S is split at A by the half-silvered mirror. One beam is reflected by the mirror at B, the other by the mirror at C. The two beams recombine at A and go to the telescope T. The ether wind blows along AB.

@ cue c-fringes | **Interference fringes** are the bright and dark bands seen where two light beams recombine: bright where they arrive in phase (constructive interference), dark where they arrive half a cycle apart (destructive). When one path changes by half a wavelength, every bright band turns dark; a change of one whole wavelength moves the pattern by one fringe.
@ check | One path grows longer by $\lambda/2$. Does a bright band stay bright or turn dark?

@ wide w-mm | Michelson's apparatus: the interferometer sat on a 1.5 m square stone slab floating in a pool of mercury, to cut vibrations and allow smooth rotation. Mirrors sent each beam along each arm eight times, to lengthen the path.

### What the ether theory predicted

Let each arm have length $L$ and let the Earth move through the ether at $u$ along arm AB. By the race in the river:

$$t_{AB}=\frac{2L}{c}\,\frac{1}{1-u^2/c^2},\qquad t_{AC}=\frac{2L}{c}\,\frac{1}{\sqrt{1-u^2/c^2}}.$$

The speed $u$ (about 30 km/s for the Earth's orbit) is tiny compared with $c$, so use the binomial approximation.

@ just
$$\begin{aligned}
(1-x)^{n}&\approx1-nx\quad(x\ll1) && \why{binomial series}\\
\frac{1}{1-u^2/c^2}&\approx1+\frac{u^2}{c^2} && \why{\(n=-1\)}\\
\frac{1}{\sqrt{1-u^2/c^2}}&\approx1+\frac{u^2}{2c^2} && \why{\(n=-\tfrac12\)}
\end{aligned}$$
@ end

So the time difference and the path difference are

$$\begin{aligned}\Delta t&=t_{AB}-t_{AC}\approx\frac{2L}{c}\left(1+\frac{u^2}{c^2}-1-\frac{u^2}{2c^2}\right)\\&=\frac{L}{c}\,\frac{u^2}{c^2},\qquad c\,\Delta t\approx L\,\frac{u^2}{c^2}.\end{aligned} \tag{12}$$

**Why rotate by $90^\circ$.** The phase difference has two parts. The first comes from any difference in the lengths of the arms, which nobody can make exactly equal. The second comes from the ether wind, Eq. (12). Michelson and Morley rotated the whole apparatus by $90^\circ$. The arm lengths do not change, so the first part stays the same. But the up-and-back arm becomes the across arm, so the second part changes sign. The change in path difference on rotation is $2Lu^2/c^2$, and the fringes should move by

$$\Delta N=\frac{2L}{\lambda}\,\frac{u^2}{c^2}. \tag{13}$$

Each change from bright to dark is half a cycle, a time difference of half a period (about $10^{-15}$ s for visible light). Counting the fringes that pass gives $\Delta t$, and so $u$.

@ example t-transverse | Take an effective arm length $L=11$ m (eight passes), light of wavelength $\lambda=550$ nm, and the Earth's orbital speed $u=3.0\times10^4$ m/s.
@ check | Find $u^2/c^2$.
@ check | Find the expected fringe shift $\Delta N$ from Eq. (13).
@ check | The observed shift was below 0.01 fringe. Find the largest ether speed $u$ this allows.

### The result: nothing

@ cue c-null | A **null result** is an experiment that finds no effect where an effect was predicted. Michelson and Morley saw no change in the fringe pattern as they rotated the apparatus: a shift of less than 0.01 fringe, so a speed through the ether of at most 5 km/s.
@ check | Was the shift Michelson and Morley saw larger or smaller than the 0.4 fringe the ether theory predicted?

Perhaps the Earth's orbital motion just happened to cancel its motion through the ether at that moment? Then, six months later, the Earth would be moving the other way in its orbit and the cancellation could not happen. They repeated the experiment six months later and again found a null result. In no experiment could they detect the motion of the Earth through the ether.

### Significance of the negative result

1. **No ether wind.** The Earth's motion through the ether could not be detected. The ether, as a preferred frame in which light has a special speed, was not observed; it is unnecessary.
2. **The speed of light is the same in all directions** in the laboratory, whatever the Earth's motion: the up-and-back and across speeds are equal.
3. **Galilean velocity addition fails for light.** Light does not move at $c\pm u$ for a moving observer.
4. **It led to special relativity.** Einstein's postulates (section 2) explain the result directly: the laws of physics are the same in all inertial frames, so no frame is preferred; and the speed of light is the same, $c$, in all inertial frames, so there is no phase difference to see. Space and time had to be rethought.

@ point check | The experiment did not measure the speed of light. It compared the travel times of two beams, looking for a difference caused by the Earth's motion, and found none.

### Check answers

1. $c-u$ (moving upstream).
2. $c+u$.
3. $v'_x=-u$: head upstream with exactly the current's speed.
4. One: the ether's rest frame.
5. Two beams, at $90^\circ$ to each other.
6. It turns dark.
7. $u^2/c^2=(3.0\times10^4/3.0\times10^8)^2=1.0\times10^{-8}$.
8. $\Delta N=2\times11\times1.0\times10^{-8}/5.5\times10^{-7}=0.40$ fringe.
9. $u=c\sqrt{\Delta N\lambda/2L}=3.0\times10^8\sqrt{0.01\times5.5\times10^{-7}/22}=4.7\times10^3$ m/s, about 5 km/s.
10. Smaller: below 0.01 fringe, at most a fortieth of the prediction.

### Practice

1. An interferometer has arms of effective length 8.0 m and uses light of wavelength 600 nm. If the laboratory moved through an ether at $3.0\times10^4$ m/s, what fringe shift would a $90^\circ$ rotation give?
2. A boat moves at 5.0 m/s relative to the water in a river that flows at 3.0 m/s. Find the time for a round trip of 1.0 km upstream and back, and for 1.0 km straight across and back. Which is longer?
