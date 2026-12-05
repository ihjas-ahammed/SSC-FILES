# Squared distance to class means

## Previous-year question

Consider a two-class problem in $\mathbb R^d$ with class labels *red* and *green*. Let $\mu_{red}$ and $\mu_{green}$ be the means of the two classes. Given test sample $x\in\mathbb R^d$, a classifier calculates the squared Euclidean distance (denoted by $\lVert\cdot\rVert^2$) between $x$ and the means of the two classes and assigns the class label that the sample $x$ is closest to. That is, the classifier computes

$$
f(x)=\lVert\mu_{red}-x\rVert^2-\lVert\mu_{green}-x\rVert^2
$$

and assigns the label *red* to $x$ if $f(x)<0$, and *green* otherwise. Which of the following statements is/are correct?

- (A) The sample $x=0$ is assigned the label *green* if $\lVert\mu_{red}\rVert<\lVert\mu_{green}\rVert$
- (B) $f$ is a linear function of $x$
- (C) $f(x)=w^\top x+b$, where $w$ and $b$ are functions of $\mu_{red}$ and $\mu_{green}$
- (D) $f$ is a quadratic polynomial in $x$

## Reading

### Coordinates, class means, and distance

A **vector** in $\mathbb R^d$ is a list of $d$ real coordinates. Subtract two vectors coordinate by coordinate. The zero vector has zero in every coordinate. A **class** is a group of observations with the same label. The **class mean** is the vector formed by averaging each coordinate across the observations in that class. A **classifier** assigns a class label to an input. A nearest-mean classifier uses each class mean as that class's representative and compares distances to those representatives.

The dot product of $u$ and $v$ is $u\cdot v=\sum_{i=1}^d u_iv_i$, where $u_i$ and $v_i$ are corresponding coordinates. For column vectors it can also be written as $u^\top v$, with the transpose $u^\top$ turning the column into a row. Since $u\cdot u$ sums squares, the **Euclidean norm** of $u$ is $\lVert u\rVert=\sqrt{u\cdot u}$. The Euclidean distance between $u$ and $v$ is $\lVert u-v\rVert$.

**Worked example.** For $u=(1,2,3)$, $u\cdot u=1+4+9=14$, so its length is $\sqrt{14}$. Distances are nonnegative, so their order is preserved by squaring them.

### Expanding a squared norm

The dot product is symmetric and distributes over addition. Applying these rules to the dot product of $u-v$ with itself gives

$$
\lVert u-v\rVert^2=\lVert u\rVert^2-2u^\top v+\lVert v\rVert^2.
$$

**Worked example.** Take two reference points $p=(1,1)$ and $q=(3,1)$ and a moving point $z=(s,t)$. Compute the squared distance to each as $(s-1)^2+(t-1)^2$ and $(s-3)^2+(t-1)^2$. Their difference is $4s-8$. The terms containing $t$ cancel, as do the two $s^2$ terms. It is zero on the vertical line $s=2$. On either side of the line the sign of the difference identifies which reference point is closer. The dotted line in the diagram separates those two regions.

![Two reference points and their equal-distance boundary](assets/equal-distance.png)

### Affine scores and the decision boundary

A score of the form $w^\top x+b$ is **affine**. Its coefficients are the entries of $w$, and $b$ is the **intercept**, the score at $x=0$. In strict linear algebra terminology, a linear map must take zero to zero. In classification, “linear” commonly describes a score of this form because its zero set is a flat **decision boundary**, where the two classes tie. A line in two dimensions or a plane in three dimensions is an example of this boundary. If the class means coincide, their distances agree for every point and the specified tie rule supplies the label everywhere.

## Practice

- For $u=(3,4)$ and $v=(8,6)$, compute their dot product and the squared length of $u-v$.
- Use dot-product symmetry and distributivity to derive the formula for $\lVert v+w\rVert^2$.
- Suppose the class representatives are $p=(2,0)$ and $q=(0,4)$. Find where the squared distances are equal. Decide which representative is closer to the origin.
- For two distinct representatives with equal norms, show that the equal-distance boundary passes through the origin.
