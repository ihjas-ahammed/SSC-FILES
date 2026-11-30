# Day 1 · Linear algebra · GATE DA 2025 Q.22

## Previous-year question

Consider designing a linear classifier

$$
y=\operatorname{sign}(f(x;w,b)),\qquad f(x;w,b)=w^\top x+b
$$

on a dataset $D=\{(x_1,y_1),(x_2,y_2),\ldots,(x_N,y_N)\}$, $x_i\in\mathbb R^d$, $y_i\in\{+1,-1\}$, $i=1,2,\ldots,N$. Recall that the sign function outputs $+1$ if the argument is positive, and $-1$ if the argument is non-positive. The parameters $w$ and $b$ are updated as per the following training algorithm:

$$
w_{\mathrm{new}}=w_{\mathrm{old}}+y_nx_n,\qquad b_{\mathrm{new}}=b_{\mathrm{old}}+y_n
$$

whenever $\operatorname{sign}(f(x_n;w_{\mathrm{old}},b_{\mathrm{old}}))\ne y_n$. In other words, whenever the classifier wrongly predicts a sample $(x_n,y_n)$ from the dataset, $w_{\mathrm{old}}$ gets updated to $w_{\mathrm{new}}$, and likewise $b_{\mathrm{old}}$ gets updated to $b_{\mathrm{new}}$. Consider the case $(x_n,+1)$, $f(x_n;w_{\mathrm{old}},b_{\mathrm{old}})<0$. Then

- (A) $f(x_n;w_{\mathrm{new}},b_{\mathrm{new}})>f(x_n;w_{\mathrm{old}},b_{\mathrm{old}})$
- (B) $f(x_n;w_{\mathrm{new}},b_{\mathrm{new}})<f(x_n;w_{\mathrm{old}},b_{\mathrm{old}})$
- (C) $f(x_n;w_{\mathrm{new}},b_{\mathrm{new}})=f(x_n;w_{\mathrm{old}},b_{\mathrm{old}})$
- (D) $y_nf(x_n;w_{\mathrm{old}},b_{\mathrm{old}})>1$

## Reading

### Real vectors and their coordinates

A vector in $\mathbb R^d$ is an ordered list of $d$ real numbers, called its **components** or coordinates. Add vectors by adding corresponding components. Multiplying a vector by a real number multiplies each component by that number. In column notation, the transpose $w^\top$ writes the entries of the column $w$ as a row.

### Dot product and length

For real vectors $v,w\in\mathbb R^d$, the dot product is $v\cdot w=v^\top w=\sum_{i=1}^d v_iw_i$. It is symmetric and linear in each input. In particular,

$$
(u+cv)\cdot w=u\cdot w+c(v\cdot w).
$$

**Example.** For $v=(4,2)$ and $w=(-1,2)$, the dot product is $4(-1)+2(2)=0$. Products of corresponding coordinates can cancel. When the two inputs are the same vector, every term is a square:

$$
v^\top v=\lVert v\rVert^2=\sum_{i=1}^d v_i^2\ge 0.
$$

Equality holds exactly when $v=0$. For example, when $v=(1,2,3)$, $v^\top v=14$ and $\lVert v\rVert=\sqrt{14}$. A nonzero vector becomes a unit vector after division by its length. In particular, the axes' unit vectors have self-dot product $1$.

![Sums of squares give vector length in two and three dimensions](assets/strang-fig-1-6.png)

### How a linear classifier predicts a label

The goal in classification is to take an input vector and assign it to one of a set of discrete classes. In the two-class setting, $x_n$ holds the measured features of example $n$ and $y_n$ is its known class label, $+1$ or $-1$. A **score** is the number $w^\top x+b$. The **weight vector** $w$ sets the contribution of each coordinate and the **bias** $b$ adds the same offset for every input. The score is converted to a predicted label using the sign rule in the question. Here a zero score predicts $-1$.

A point for which $w^\top x+b=0$ is on the **decision boundary**, where the score changes sign across the boundary if $w\ne0$. For example, with $w=(2,-1)$ and $b=-3$, the score at $x=(2,0)$ is $1$, which predicts $+1$. A prediction unequal to the known label is a **misclassification**. The training rule changes the weights and bias after such a prediction. This kind of rule is a perceptron update.

### Sign and a bound for two different vectors

For nonzero $v,w$, the angle $\theta$ between them satisfies $v\cdot w=\lVert v\rVert\lVert w\rVert\cos\theta$. The dot product is positive for an acute angle (less than 90 degrees), zero for a right angle (90 degrees), and negative for an obtuse angle (between 90 and 180 degrees). Consequently $\lvert v\cdot w\rvert\le\lVert v\rVert\lVert w\rVert$ (Cauchy–Schwarz). The bound also holds when either vector is zero.

## Solve Q.22

Here $y_n=+1$. At the training input $x_n$ the score changes by

$$
\begin{aligned}
f(x_n;w_{\mathrm{new}},b_{\mathrm{new}})
-f(x_n;w_{\mathrm{old}},b_{\mathrm{old}})
&=(w_{\mathrm{new}}-w_{\mathrm{old}})^\top x_n+
(b_{\mathrm{new}}-b_{\mathrm{old}})\\
&=x_n^\top x_n+1=\lVert x_n\rVert^2+1\ge 1.
\end{aligned}
$$

The bias update supplies the $1$ even at $x_n=0$. The score strictly increases, so **(A)** is correct. Whether the updated score is positive depends on its starting value and the size of the increase.

## Practice

- For $u=(-0.6,0.8)$, $v=(3,4)$, $w=(8,6)$, compute $u\cdot v$, $u\cdot w$, $u\cdot(v+w)$ and $w\cdot v$.
- Find the lengths of those three vectors. Check Cauchy–Schwarz for $(u,v)$ and $(v,w)$.
- For unit vectors $v,w$, compute the dot products of (a) $v$ and $-v$, (b) $v+w$ and $v-w$, and (c) $v-2w$ and $v+2w$.
- Decide whether each claim holds, and justify your answer. If $u$ is perpendicular to both $v$ and $w$, it is perpendicular to $v+2w$. If $u,v$ are perpendicular unit vectors, $\lVert u-v\rVert=\sqrt2$.
- Interpret $v\cdot w<0$ in terms of the angle. With a fixed nonzero $v\in\mathbb R^3$, sketch the region containing the tips of all such $w$ when drawn from the origin.
- Use dot-product symmetry and distributivity to prove $\lVert v+w\rVert^2=v\cdot v+2v\cdot w+w\cdot w$.
- Expand $(v_1^2+v_2^2)(w_1^2+w_2^2)-(v_1w_1+v_2w_2)^2$. Show it equals $(v_1w_2-v_2w_1)^2$ and deduce the two-dimensional Cauchy–Schwarz inequality.
- If $\lVert v\rVert=5$ and $\lVert w\rVert=3$, find the smallest and largest possible values of $v\cdot w$.
