# Nearest neighbours and majority votes

## Previous-year question

Given the two-dimensional dataset consisting of 5 data points from two classes (circles and squares) and assume that the Euclidean distance is used to measure the distance between two points. The minimum odd value of $k$ in $k$-nearest neighbor algorithm for which the diamond ($\diamond$) shaped data point is assigned the label square is ______.

![Redrawn exam figure with circles at (1,1) and (1,2), squares at (2,3), (3,3) and (3,2), and a query diamond at (2,1)](assets/gate-2024-q63-redrawn.jpg)

## Reading

### Coordinates and straight-line distance

A point $(a,b)$ has horizontal coordinate $a$ and vertical coordinate $b$. A **label** identifies the class of a point. Known labelled points form the **training set**. The **query** is the point whose label we want to predict. For $x=(x_1,x_2)$ and $q=(q_1,q_2)$, the Euclidean distance is the straight-line length

$$
d(x,q)=\sqrt{(x_1-q_1)^2+(x_2-q_2)^2}.
$$

The coordinate differences are the horizontal and vertical sides of a right triangle. The formula adds their squared lengths and takes the square root. In more dimensions, add one squared difference for each coordinate. Because the square root is increasing on nonnegative numbers, ranking by squared distance gives the same order, including ties.

**Worked example.** Let $x=(1,2)$ and $q=(3,5)$. The two coordinate differences have magnitudes $2$ and $3$, so the distance is $\sqrt{2^2+3^2}=\sqrt{13}\approx3.61$.

### How a neighbour vote works

To classify a new point, identify the $k$ nearest points from the training set and assign the label with the largest number of representatives in that set. Start by calculating one distance per training point. Put the distances in increasing order, taking care to keep each label with its point. Select the first $k$ points and tally their labels.

For $k=1$, the nearest point supplies the label. With two classes and odd $k$, once the $k$ points have been selected, one class must have more than half the votes. A **distance tie** can still occur when equally distant points straddle the selection cutoff. In that case a tie-breaking rule must specify the selected points.

### Changing the number of neighbours

The circles around the query in the diagram represent two distance cutoffs. Each larger radius keeps the nearer points and can admit additional ones.

![A query diamond with two distance rings and labelled neighbours](assets/neighbour-rings.jpg)

**Worked example.** Suppose five neighbours in ascending distance have labels square, circle, circle, square, square. For the first three, circle leads by two votes to one. For all five, square leads by three votes to two. To find the smallest $k$ meeting a voting condition, test the eligible values in increasing order. For each increase, add only the votes of the newly included points.

## Practice

- For the points $(22,1,42,10)$ and $(20,0,36,8)$, compute the squared Euclidean distance and the Euclidean distance.
- Rank $(1.5,1.7)$, $(2,1.9)$, $(1.6,1.8)$, $(1.2,1.5)$ and $(1.5,1.0)$ by Euclidean distance from $(1.4,1.6)$. Report any ties.
- The query is $(0,0)$. The circles are at $(0,1)$ and $(0,4)$, and the squares are at $(2,0)$, $(0,3)$ and $(5,0)$. Find the predicted class for $k=1,3,5$.
- A query is equally distant from two training points with different labels, and both are closer than all other points. Explain why $k=1$ needs a distance tie-break even though $k$ is odd.
