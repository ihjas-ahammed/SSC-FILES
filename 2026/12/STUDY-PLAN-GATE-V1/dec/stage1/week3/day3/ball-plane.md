# A plane through the centre cuts the widest disk

## Previous-year question

Consider a set

$$S_1=\{x=(x_1,x_2,x_3)^{T}\in\mathbb{R}^{3}\mid x^{T}x\le16\}.$$

Let $S_2$ be another set which is a subspace of $\mathbb{R}^{3}$ with dimension two.

Which of the following gives the area of $S_1\cap S_2$?

- (A) $16\pi$
- (B) $4\pi$
- (C) $4\pi^{2}$
- (D) $16\pi^{2}$

## Reading

### Length, and the ball it bounds

A point of space is a **vector** $x=(x_1,x_2,x_3)^{T}$ in $\mathbb{R}^{3}$: three real numbers. The small $T$ (*transpose*) only says that the list is written as a column. The vector $0=(0,0,0)^{T}$ is the **origin**.

The product $x^{T}y$ is the **dot product**: multiply matching entries and add, $x^{T}y=x_1y_1+x_2y_2+x_3y_3$. With $y=x$ it gives a sum of squares:

$$x^{T}x=x_1^{2}+x_2^{2}+x_3^{2}.$$

![An arrow laid on a copy of itself, with a square tile built on the arrow as its side.](assets/term-cues/dot-product.jpg)

> [check 1]
> What is $x^{T}x$ for $x=(1,2,2)^{T}$?
> (a) 5  (b) 9  (c) 3  (d) 25

The **length** (the *norm*) of $x$ is $\|x\|=\sqrt{x^{T}x}$. It is the distance from the origin to the point $x$, by Pythagoras in three directions.

![An arrow from the origin of a grid to a point, with a measuring tape laid along it.](assets/term-cues/norm.jpg)

> [look] Why √(xᵀx) is the distance from 0
> $$\begin{aligned}&\text{floor point }(x_1,x_2,0):\ d_1^{2}=x_1^{2}+x_2^{2} &&\text{Pythagoras on the floor}\\ &\text{rise straight up by }x_3 &&\text{a right angle again}\\ &\|x\|^{2}=d_1^{2}+x_3^{2} &&\text{Pythagoras upright}\\ &\|x\|^{2}=x_1^{2}+x_2^{2}+x_3^{2}=x^{T}x &&\text{substitute }d_1^{2}\end{aligned}$$

![A box with corner (x1, x2, x3): the floor diagonal d1 and the upright edge x3 form a right triangle with the space diagonal ‖x‖.](assets/look-box-diagonal.png)

> [check 2]
> What is the length of $x=(2,3,6)^{T}$?
> (a) 11  (b) 7  (c) 49  (d) 36

**Set-builder notation.** $\{x\in\mathbb{R}^{3}\mid \text{condition}\}$ means "all vectors $x$ of $\mathbb{R}^{3}$ for which the condition is true". The bar $\mid$ is read "such that".

A **ball** of radius $r$ about the origin is the set of all points whose distance from the origin is at most $r$ (Boyd: "all points within a distance $r$ of the center"):

$$B(0,r)=\{x\in\mathbb{R}^{3}\mid \|x\|\le r\}=\{x\in\mathbb{R}^{3}\mid x^{T}x\le r^{2}\}.$$

![A solid sphere with a dot at its exact centre and a stick from the centre to the surface: the radius.](assets/term-cues/ball.jpg)

!!The number on the right is $r^{2}$, not $r$.!! $x^{T}x\le 9$ is a ball of radius $\sqrt9=3$. The sign $\le$ makes the ball **solid**: it holds the inside points too. With $=$ instead, the set is only the outer skin (a *sphere*).

> [check 3]
> What is the radius of $\{x\in\mathbb{R}^{3}\mid x^{T}x\le25\}$?
> (a) 25  (b) 12.5  (c) 5  (d) 625

> [check 4]
> Is the point $(1,1,1)^{T}$ in $\{x\in\mathbb{R}^{3}\mid x^{T}x\le 4\}$?
> (a) yes, $3\le4$  (b) no, $3\le2$ fails  (c) yes, $1\le4$  (d) no, it is outside

> [check 5]
> Which set is a solid ball of radius 6?
> (a) $x^{T}x\le6$  (b) $x^{T}x\le36$  (c) $x^{T}x=36$  (d) $x^{T}x\ge36$

### Subspaces: lines and planes through the origin

A **subspace** of $\mathbb{R}^{3}$ is a set $V$ of vectors with two requirements (Strang): if $v$ and $w$ are in $V$ and $c$ is any number, then

1. $v+w$ is in $V$, and
2. $cv$ is in $V$.

Taking $c=0$ in requirement 2 gives $0v=0$: ==every subspace contains the zero vector.==

![A flat sheet and a straight rod, both passing through one marked dot at the centre of a cube frame.](assets/term-cues/subspace.jpg)

> [check 6]
> The plane $x_3=1$ (all points with third entry 1). Is it a subspace of $\mathbb{R}^{3}$?
> (a) yes, it is flat  (b) no, it misses 0  (c) yes, it is infinite  (d) no, it is curved

> [see] Plane through 0 against a plane that misses 0
> **$P_0=\{x\mid x_3=0\}$** (the floor)
>
> $(1,2,0)+(3,1,0)=(4,3,0)$: third entry still 0, in $P_0$.
>
> $5\cdot(1,2,0)=(5,10,0)$: in $P_0$. Holds $0$. **Subspace.**
> <->
> **$P_1=\{x\mid x_3=1\}$** (one step above the floor)
>
> $(1,2,1)+(3,1,1)=(4,3,2)$: third entry 2, **not** in $P_1$.
>
> $0\cdot(1,2,1)=(0,0,0)$: not in $P_1$. **Not a subspace.**

The subspaces of $\mathbb{R}^{3}$ are of four kinds only:

| kind | what it looks like | dimension |
| --- | --- | --- |
| $\{0\}$ | the origin alone | 0 |
| a line | a straight line **through the origin** | 1 |
| a plane | a flat plane **through the origin** | 2 |
| $\mathbb{R}^{3}$ | all of space | 3 |

The **dimension** of a subspace is the number of vectors in every basis of it (a *basis*: independent vectors whose combinations fill the subspace). In $\mathbb{R}^{3}$, ==a subspace with dimension two is a plane through the origin.==

![Three objects side by side: a dot, a rod and a flat square sheet: zero, one and two directions.](assets/term-cues/dimension.jpg)

![A large flat sheet passing through the exact centre of a wire cube.](assets/term-cues/plane-through-origin.jpg)

> [check 7]
> A subspace $W$ of $\mathbb{R}^{3}$ has dimension 1. What is $W$?
> (a) a point away from 0  (b) a line through 0  (c) a plane through 0  (d) a line missing 0

> [check 8]
> Which set is a subspace of $\mathbb{R}^{3}$ with dimension two?
> (a) $\{x\mid x_1+x_2+x_3=0\}$  (b) $\{x\mid x_1+x_2+x_3=2\}$  (c) $\{x\mid x^{T}x\le1\}$  (d) $\{x\mid x_1=x_2=x_3\}$

**An orthonormal basis of a plane.** Every plane through $0$ has two vectors $u$, $v$ that are **orthonormal**: each has length 1 and they are at right angles ($u^{T}u=v^{T}v=1$, $u^{T}v=0$; Day 1). Every point of the plane is $x=c_1u+c_2v$ for one pair of numbers $(c_1,c_2)$: these are the point's coordinates **inside the plane**.

> [look] Length inside the plane
> $$\begin{aligned}x^{T}x&=(c_1u+c_2v)^{T}(c_1u+c_2v) &&x=c_1u+c_2v\\ &=c_1^{2}u^{T}u+2c_1c_2u^{T}v+c_2^{2}v^{T}v &&\text{expand}\\ &=c_1^{2}\cdot1+2c_1c_2\cdot0+c_2^{2}\cdot1 &&\text{orthonormal}\\ &=c_1^{2}+c_2^{2} &&\text{like Pythagoras in 2-D}\end{aligned}$$

So inside a plane through the origin, lengths are measured exactly as on flat paper with axes along $u$ and $v$.

> [check 9]
> $u$, $v$ are orthonormal and $x=3u+4v$. What is $\|x\|$?
> (a) 7  (b) 25  (c) 5  (d) 12

> [check 10]
> In check 9, why is the term $2c_1c_2\,u^{T}v$ zero?
> (a) $u^{T}v=0$, a right angle  (b) $u^{T}u=1$, unit length  (c) $c_1=c_2$, equal parts  (d) $x$ is the origin

#### Check answers · Length, and the ball it bounds

1. **(b)** $1+4+4=9$.
2. **(b)** $4+9+36=49$ and $\sqrt{49}=7$.
3. **(c)** $r^{2}=25$, so $r=5$.
4. **(a)** $x^{T}x=1+1+1=3\le4$.
5. **(b)** $r^{2}=36$ with $\le$ for the solid ball.

### Cut the ball with the plane

The **intersection** $A\cap B$ of two sets is the set of points that are in **both** $A$ and $B$.

![A circle and a square overlap; only the shared region is coloured.](assets/term-cues/intersection.jpg)

> [check 11]
> $A=\{1,2,3,4\}$ and $B=\{3,4,5\}$. What is $A\cap B$?
> (a) $\{3,4\}$  (b) $\{1,2,5\}$  (c) $\{1,2,3,4,5\}$  (d) $\{5\}$

A **disk** of radius $\rho$ is a flat, filled circle: all points of a plane within distance $\rho$ of a centre point. Its **area** is

$$\text{area}=\pi\rho^{2}. \tag{1}$$

![A flat round disc, filled solid to its rim.](assets/term-cues/disk.jpg)

![A round disc cut into thin wedges that are laid out in a near rectangle beside it.](assets/term-cues/disk-area.jpg)

> [look] Where πρ² comes from
> $$\begin{aligned}&\text{cut the disk into many thin wedges} &&\text{equal slices}\\ &\text{lay them point up, point down, side by side} &&\text{zig-zag row}\\ &\text{width}\approx\tfrac12(2\pi\rho)=\pi\rho &&\text{half the rim}\\ &\text{height}=\rho &&\text{one wedge side}\\ &\text{area}=\pi\rho\cdot\rho=\pi\rho^{2} &&\text{rectangle}\end{aligned}$$

!!Do not mix up area and length.!! The rim of the disk (the *circumference*) has length $2\pi\rho$; the disk has area $\pi\rho^{2}$. A disk of radius 3 has area $9\pi$, not $6\pi$, and no $\pi^{2}$ appears.

> [check 12]
> What is the area of a disk of radius 5?
> (a) $10\pi$  (b) $25\pi$  (c) $25\pi^{2}$  (d) $5\pi$

**A plane through the centre.** Let $P$ be a plane through the origin with orthonormal $u$, $v$. A point $x=c_1u+c_2v$ of $P$ is also in the ball $x^{T}x\le r^{2}$ exactly when

$$c_1^{2}+c_2^{2}\le r^{2}. \tag{2}$$

That is the disk of radius $r$ in the $(c_1,c_2)$ coordinates of the plane. So ==the cut of a ball by a plane through its centre is a disk with the full radius $r$==, the widest cut there is (a *great disk*).

![A sphere sliced by a flat sheet through its centre: the cut face is a disc as wide as the sphere.](assets/teach-centre-slice.jpg)

**A plane that misses the centre.** If the plane is at distance $d$ from the centre ($0<d<r$), the cut is a smaller disk. A point on its rim, the centre of the ball and the centre of the small disk form a right triangle:

$$\rho^{2}+d^{2}=r^{2}\quad\Rightarrow\quad\rho=\sqrt{r^{2}-d^{2}}. \tag{3}$$

![The same sphere sliced by a sheet near its top: the cut face is a small disc.](assets/teach-off-centre.jpg)

![Side view of a ball of radius r cut by a horizontal plane at height d: the right triangle with legs d and ρ and hypotenuse r.](assets/look-slice-triangle.png)

> [check 13]
> A ball of radius 10 is cut by a plane at distance 6 from its centre. What is the radius of the cut?
> (a) 4  (b) 8  (c) 16  (d) 6

> [check 14]
> A ball of radius 10 is cut by a plane through its centre. What is the radius of the cut?
> (a) 5  (b) 8  (c) 10  (d) 20

> [check 15]
> Why does every two-dimensional subspace cut a ball about $0$ in a disk of the full radius?
> (a) it always contains 0  (b) it is always horizontal  (c) it has two vectors  (d) it is always bounded

> [card] Cut a ball by a subspace
> 1. **Read the radius from $x^{T}x\le r^{2}$.** Take the square root. Example: $x^{T}x\le 36$ gives $r=6$.
> 2. **Name the subspace by its dimension.** 0: the point $0$; 1: a line through $0$; 2: a plane through $0$. Example: dimension two is a plane through $0$.
> 3. **A subspace goes through the centre $0$.** So the cut keeps the full radius $r$. Example: a line gives a segment of length $2r=12$.
> 4. **Use the right measure.** A plane cut is a disk, area $\pi r^{2}$; a cut at distance $d$ has $\rho=\sqrt{r^{2}-d^{2}}$. Example: $r=6$ gives $36\pi$; at $d=4$ it gives $\rho^{2}=20$ and $20\pi$.

> [check 16]
> $T=\{x\in\mathbb{R}^{3}\mid x^{T}x\le9\}$ and $L$ is a line through the origin. What is the length of $T\cap L$?
> (a) 3  (b) 6  (c) 9  (d) 18

> [check 17]
> $T=\{x\in\mathbb{R}^{3}\mid x^{T}x\le9\}$ and $Q$ is the plane $x_3=2$, which is not a subspace. What is the area of $T\cap Q$?
> (a) $9\pi$  (b) $5\pi$  (c) $7\pi$  (d) $4\pi$

> [check 18]
> $T=\{x\in\mathbb{R}^{3}\mid x^{T}x\le9\}$ and $W=\{0\}$, the subspace of dimension 0. What is $T\cap W$?
> (a) a disk  (b) the point $0$  (c) a segment  (d) empty

#### Check answers · Subspaces: lines and planes through the origin

6. **(b)** $(0,0,0)$ has third entry 0, so it is not in the plane; a subspace must hold $0$.
7. **(b)** Dimension 1 means one basis vector: the line of its multiples, through $0$.
8. **(a)** It holds $0$ and is closed under sums and multiples; it is one equation in $\mathbb{R}^{3}$, so a plane. (b) misses $0$, (c) is a ball, (d) is a line.
9. **(c)** $\sqrt{9+16}=5$.
10. **(a)** Orthogonal vectors have dot product 0.

## Practice

> [card] Cut a ball by a subspace
> 1. **Read the radius from $x^{T}x\le r^{2}$.** Example: $x^{T}x\le 36$ gives $r=6$.
> 2. **Name the subspace by its dimension.** Example: dimension two is a plane through $0$.
> 3. **A subspace goes through the centre $0$.** Example: a line gives a segment of length $2r$.
> 4. **Use the right measure.** Example: a plane cut has area $\pi r^{2}$; at distance $d$, $\rho=\sqrt{r^{2}-d^{2}}$.

1. Which of these subsets of $\mathbb{R}^{3}$ are subspaces? For each one that is not, name a requirement it breaks.
   a) The plane of vectors $(b_1,b_2,b_3)$ with $b_1=b_2$.
   b) The plane of vectors with $b_1=1$.
   c) The vectors with $b_1b_2b_3=0$.
   d) All vectors that satisfy $b_1+b_2+b_3=0$.
2. A Euclidean ball is $B(x_c,r)=\{x\mid (x-x_c)^{T}(x-x_c)\le r^{2}\}$.
   a) Give the centre and the radius of $\{x\in\mathbb{R}^{3}\mid (x_1-1)^{2}+x_2^{2}+(x_3+2)^{2}\le 49\}$.
   b) Is the point $(3,3,0)^{T}$ in this ball? Show the number you compare with 49.
   c) Is this ball centred at the origin? What does that change for a plane through the origin?
3. Let $K=\{x\in\mathbb{R}^{3}\mid x^{T}x\le 100\}$.
   a) Find the area of $K\cap\{x\mid x_3=0\}$.
   b) Find the area of $K\cap\{x\mid x_3=8\}$.
   c) Find the area of $K\cap\{x\mid x_1-x_2=0\}$, and say why it equals a).
4. Let $K=\{x\in\mathbb{R}^{3}\mid x^{T}x\le 100\}$ and let $V$ be a subspace of $\mathbb{R}^{3}$.
   a) If $\dim V=1$, what is $K\cap V$, and what is its length?
   b) If $\dim V=0$, what is $K\cap V$?
   c) If $\dim V=3$, what is $K\cap V$, and what is its volume? (The volume of a ball of radius $r$ is $\tfrac43\pi r^{3}$.)

#### Check answers · Cut the ball with the plane

11. **(a)** 3 and 4 are in both sets.
12. **(b)** $\pi\cdot5^{2}=25\pi$.
13. **(b)** $\sqrt{100-36}=\sqrt{64}=8$.
14. **(c)** Through the centre the cut keeps the full radius.
15. **(a)** A subspace holds $0$, the centre, so $d=0$ in equation (3).
16. **(b)** The radius is 3, and the line passes through the centre: from $-3$ to $3$ along it, length 6.
17. **(b)** $r=3$, $d=2$: $\rho^{2}=9-4=5$, area $5\pi$.
18. **(b)** The only point of $W$ is $0$, and it is in the ball.
