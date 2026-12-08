# Lines that split two classes

## Previous-year question

Consider the following figures representing datasets consisting of two-dimensional features with two classes denoted by circles and squares.

![Four scatter plots, (i) to (iv), of circles and squares on grids from 0 to 3. Official figure from the paper.](assets/official-q53.png)

Which of the following is/are **TRUE**?

- (A) (i) is linearly separable.
- (B) (ii) is linearly separable.
- (C) (iii) is linearly separable.
- (D) (iv) is linearly separable.

## Reading

### Points, features and classes

Each data point in the question has two **features**. A feature is one measured value of a data object. The two features give the point its coordinates $x=(x_1,x_2)$ in the plane.

![Beads on two axis rods; dashed lines mark the two coordinates of one bead.](assets/term-cues/feature.jpg)

Each point also has a **class**. The class is a label that puts the point in a group, here a circle or a square.

![Spheres go into one tray and cubes into the other.](assets/term-cues/class.jpg)

A classifier uses the features to give a class to each point. A simple classifier draws one straight line and gives one class to each side. The next sections show how to describe a line and its two sides with a short calculation.

### A line and its normal vector

Write $a^{T}x=a_1x_1+a_2x_2$ for the dot product of $a=(a_1,a_2)$ and $x=(x_1,x_2)$. A **hyperplane** is a set of the form $\{x \mid a^{T}x=b\}$, with $a\neq 0$. It is the solution set of one linear equation. In the plane, a hyperplane is a straight line. In three dimensions, it is a flat plane.

![A flat glass sheet cuts the space into two parts.](assets/term-cues/hyperplane.jpg)

The vector $a$ is the **normal vector** of the hyperplane. It is orthogonal to the line. If $x_0$ and $x$ are both on the line, then $a^{T}x-a^{T}x_0=b-b=0$. Thus $a$ makes a right angle with every step $x-x_0$ along the line. The number $b$ sets the offset of the line from the origin.

![An arrow stands at a right angle to a line.](assets/term-cues/normal-vector.jpg)

==Example.== For the line $x_2=x_1$, write $-x_1+x_2=0$. Then $a=(-1,1)$ and $b=0$. The normal vector points up and to the left.

### Two sides of a line

A hyperplane divides the plane into two **halfspaces**. A closed halfspace is a set $\{x \mid a^{T}x\le b\}$. The other closed halfspace is $\{x \mid a^{T}x\ge b\}$. It extends in the direction of $a$.

![One side of the dividing rod is tinted.](assets/term-cues/halfspace.jpg)

==Side test.== To find the side of a point, calculate the score $a^{T}x-b$. A positive score puts the point on the side that $a$ points to. A negative score puts it on the other side. A zero score puts it on the line.

![A normal arrow points into the tinted side. Spheres sit on the tinted side and cubes on the other side.](assets/teach-halfspace.jpg)

For the line $-x_1+x_2=0$, the point $(1,3)$ has the score $-1+3=2>0$. The point $(3,1)$ has the score $-3+1=-2<0$. The two points are on opposite sides.

### Linearly separable data

A data set is **linearly separable** if one straight line can split its classes exactly. Every point of one class must be strictly on one side. Every point of the other class must be strictly on the other side. In symbols, there are $a\neq 0$ and $b$ with $a^{T}x<b$ for each circle and $a^{T}x>b$ for each square. The line is the decision boundary of the classifier.

![Spheres on one side of a rod and cubes on the other.](assets/term-cues/linearly-separable.jpg)

To show that a data set is separable, give one line and check the score of every point. To show that a data set is not separable, you must show that no line can work. Convex sets give a short test for this.

### Segments, convex sets and convex hulls

The points $\theta x_1+(1-\theta)x_2$ with $0\le\theta\le 1$ form the line segment between $x_1$ and $x_2$. The value $\theta=\tfrac12$ gives the midpoint. More generally, a **convex combination** of $x_1,\dots,x_k$ is a point $\theta_1x_1+\dots+\theta_kx_k$ with each $\theta_i\ge 0$ and $\theta_1+\dots+\theta_k=1$. It is a weighted average of the points.

![A bead slides on the rod between two end beads.](assets/term-cues/convex-combination.jpg)

A set $C$ is **convex** if the line segment between any two points of $C$ lies in $C$. A filled triangle and a halfspace are convex. A ring shape is not convex.

![A straight rod joins two points of a solid hexagonal tile and stays on the tile.](assets/term-cues/convex-set.jpg)

The **convex hull** of a set $C$, written $\operatorname{conv} C$, is the set of all convex combinations of points of $C$. It is the smallest convex set that contains $C$. For a few points in the plane, stretch a rubber band around all of them. The band and the region inside it show the convex hull.

![A rubber band encloses all the pins.](assets/term-cues/convex-hull.jpg)

### Why a shared point blocks every line

==A halfspace is convex.== Suppose $a^{T}x_1<b$ and $a^{T}x_2<b$. Take $0\le\theta\le1$. Then

$$\begin{aligned}a^{T}\big(\theta x_1+(1-\theta)x_2\big)&=\theta\,a^{T}x_1+(1-\theta)\,a^{T}x_2\\&<\theta b+(1-\theta)b=b.\end{aligned}$$

![Two rods join opposite corners of a square and cross at its centre.](assets/teach-crossing.jpg)

Thus every convex combination of circles is on the circle side of a separating line. Every convex combination of squares is on the square side. ==If the convex hull of the circles and the convex hull of the squares share a point, no line separates the classes.== The shared point would need $a^{T}x<b$ and $a^{T}x>b$ at the same time.

The converse is also true. Suppose two convex sets do not intersect. Then the separating hyperplane theorem gives $a\neq0$ and $b$ with $a^{T}x\le b$ on one set and $a^{T}x\ge b$ on the other. Such a **separating hyperplane** exists for the convex hulls of two finite classes when the hulls do not meet. For finite point sets the inequalities can be made strict. One construction takes the closest pair of points $c$ and $d$ in the two hulls. The line through the midpoint of $c$ and $d$, at a right angle to $d-c$, separates the hulls.

![A straight glass wall stands between two separate groups.](assets/term-cues/separating-hyperplane.jpg)

### Worked example: three small data sets

![Three grids. Left: a dashed line x2 = x1 separates circles from squares. Middle: the circle diagonal and the square diagonal cross at (1, 1). Right: a circle at (1, 1) sits at the midpoint of two squares.](assets/worked-sets.png)

**Set 1.** Circles at $(0,2)$, $(1,3)$, $(0,3)$. Squares at $(2,0)$, $(3,1)$, $(2,1)$. Try $a=(-1,1)$ and $b=0$. The circle scores are $2$, $2$, $3$. The square scores are $-2$, $-2$, $-1$. ==All circles are positive and all squares are negative, so the set is separable.==

**Set 2.** Circles at $(0,0)$ and $(2,2)$. Squares at $(0,2)$ and $(2,0)$. The midpoint of the circles is $\tfrac12(0,0)+\tfrac12(2,2)=(1,1)$. The midpoint of the squares is $\tfrac12(0,2)+\tfrac12(2,0)=(1,1)$. ==The two hulls share $(1,1)$, so the set is not separable.==

**Set 3.** A circle at $(1,1)$. Squares at $(0,1)$, $(2,1)$, $(1,0)$, $(1,2)$. The circle is $\tfrac12(0,1)+\tfrac12(2,1)$. ==The circle lies in the convex hull of the squares, so the set is not separable.==

!!Check.!! A line that misses most points does not prove separability. Check the score of every point. For a "not separable" answer, write the shared point as a convex combination of each class.

## Practice

1. Take the line $2x_1-x_2=1$. Calculate the score $2x_1-x_2-1$ for $(1,0)$, $(0,0)$, $(2,3)$ and $(0,2)$. Which of these points lie in the halfspace $2x_1-x_2\le 1$?
2. Circles are at $(0,0)$, $(1,0)$ and $(0,1)$. Squares are at $(3,3)$, $(4,3)$ and $(3,4)$. Give a line that separates the classes. Check the score of all six points.
3. Circles are at $(0,0)$, $(4,0)$ and $(2,3)$. One square is at $(2,1)$. Write $(2,1)$ as a convex combination of the three circles. Is the data set linearly separable?
4. Circles are at $(0,1)$ and $(2,1)$. Squares are at $(1,0)$ and $(1,3)$. Find the point where the circle segment and the square segment cross. Write that point as a convex combination of each pair. Is the data set linearly separable?
