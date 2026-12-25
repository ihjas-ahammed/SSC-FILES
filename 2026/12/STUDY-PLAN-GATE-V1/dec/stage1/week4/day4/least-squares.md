# One slope for all points

## Previous-year question

Given data $\{(-1,1),(2,-5),(3,5)\}$ of the form $(x,y)$, we fit a model $y=wx$ using linear least-squares regression. The optimal value of $w$ is ______ (Round off to three decimal places)

## Reading

### How far a line misses

A *model* is a rule that gives an answer for every input $x$. The model $y=wx$ is a **linear model** with one number inside: ==a straight line through the origin $(0,0)$ with the slope $w$.== The number $w$ is called the *weight*. To *fit* the model means: choose $w$ so that the line comes as close to the data points as possible.

![Two axes and one straight line through the point where they cross.](assets/term-cues/linear-model.jpg)

> [check 1]
> The model is $y=wx$ with $w=3$. What does it answer for $x=-2$?
> (a) 6  (b) −6  (c) 1  (d) −5

> [twin 1]
> The model is $y=wx$ with $w=-4$. What does it answer for $x=-3$?
> (a) −12  (b) −7  (c) 12  (d) 7
> Answer: **(c)** $(-4)\cdot(-3)=12$.

The **prediction** $\hat y=wx$ is ==the answer of the model for a data point's $x$.== It lies on the line, straight above or below the data point. Read $\hat y$ as "y hat". The $y$ in the data is the *real value*.

![From one point of the ground a dotted line goes up to a ball on the slanted line.](assets/term-cues/prediction.jpg)

> [check 2]
> The data point is $(4,7)$ and the model is $y=2x$. What is the prediction for this point?
> (a) 7  (b) 14  (c) 1  (d) 8

> [twin 2]
> The data point is $(5,12)$ and the model is $y=3x$. What is the prediction for this point?
> (a) 15  (b) 12  (c) 36  (d) 3
> Answer: **(a)** Only $x$ goes into the model: $3\cdot5=15$.

The **residual** is ==the real value minus the prediction: $r=y-wx$.== It is positive when the point is above the line and negative when it is below. The distance is measured straight up or down, not at a right angle to the line.

![A ball above a slanted line, and a short upright stick from the ball to the line.](assets/term-cues/residual.jpg)

> [check 3]
> What is the residual of the point $(2,5)$ for the model $y=2x$?
> (a) 1  (b) −1  (c) 3  (d) 9

> [twin 3]
> What is the residual of the point $(3,4)$ for the model $y=2x$?
> (a) 2  (b) 10  (c) 1  (d) −2
> Answer: **(d)** The prediction is 6, so $r=4-6=-2$. The point is below the line.

Residuals of +3 and −3 would cancel in a sum. So we square them. The **squared error** of a point is ==the square of its residual, $(y-wx)^2$.== It is never negative, and a miss that is twice as large counts four times as much.

![A short stick and a square whose side is as long as the stick.](assets/term-cues/squared-error.jpg)

> [check 4]
> What is the squared error of the point $(-1,4)$ for the model $y=-x$?
> (a) 3  (b) 25  (c) 9  (d) 16

> [twin 4]
> What is the squared error of the point $(-2,1)$ for the model $y=-2x$?
> (a) 25  (b) 9  (c) 3  (d) 1
> Answer: **(b)** The prediction is $(-2)(-2)=4$, the residual is $1-4=-3$, and $(-3)^2=9$.

The **sum of squared errors** $E(w)$ is ==the total of the squared errors of all data points.== One number now says how well one value of $w$ fits all the data. *Least squares* means: choose the $w$ with the smallest $E(w)$.

![Three squares of different size stand side by side on one band.](assets/term-cues/sum-of-squares.jpg)

![A line through the origin, three balls near it, and an upright stick from each ball to the line.](assets/teach-sticks.jpg)

> [see] The sum of squared errors for $w=1$
> | $x$ | $y$ | $wx$ | $r$ | $r^2$ |
> | --- | --- | --- | --- | --- |
> | 1 | 2 | 1 | 1 | 1 |
> | 2 | 0 | 2 | −2 | 4 |
> | 4 | 5 | 4 | 1 | 1 |
> <->
> $E(1)=1+4+1=$ **6**.
>
> With another $w$ the last three columns change, and so does the sum.

> [check 5]
> What is the sum of squared errors of the model $y=2x$?
> | $x$ | 1 | 2 | 3 |
> | --- | --- | --- | --- |
> | $y$ | 2 | 3 | 7 |
> (a) 0  (b) 4  (c) 1  (d) 2

> [twin 5]
> What is the sum of squared errors of the model $y=3x$?
> | $x$ | 1 | 2 | 3 |
> | --- | --- | --- | --- |
> | $y$ | 5 | 6 | 8 |
> (a) 5  (b) 3  (c) 1  (d) 9
> Answer: **(a)** The residuals are $2,\ 0,\ -1$, and $4+0+1=5$.

### The lowest point of the error

Expand $E(w)$ for all points. The result is a parabola in $w$ that opens upward, so it has exactly one lowest point, and there its slope is 0. The sign $\sum$ means: add over all data points.

> [look] The best slope
> The sum of squared errors of the model $y=wx$ is
> $$E(w)=\sum(y-wx)^2.$$
> Expanding each square and adding the terms gives
> $$E(w)=\sum y^2-2w\,\qb{\sum xy}+w^2\,\qa{\sum x^2}.$$
> This is a **parabola** (a U-shaped curve) in $w$. At its lowest point its slope $E'(w)$ is 0:
> $$E'(w)=-2\,\qb{\sum xy}+2w\,\qa{\sum x^2}=0.$$
> Solving for $w$, we obtain
> $$\qc{w}=\frac{\qb{\sum xy}}{\qa{\sum x^2}}.$$
> <->
> ![The parabola E(w) for the points (2, 1) and (4, 4), with its lowest point at w = 0.9.](assets/setup-parabola.png)
> <#>
> Points $(2,1)$ and $(4,4)$: [[b:Σxy = 2 + 16 = 18]] and [[a:Σx² = 4 + 16 = 20]]. So [[c:w = 18/20 = 0.9]].
>
> Many points become two sums. After that the problem is one division.

The **least-squares slope** is ==the $w$ with the smallest sum of squared errors: $w=\dfrac{\sum xy}{\sum x^2}$.== Keep the signs in $\sum xy$. The numbers in $\sum x^2$ are never negative.

![A ball rests at the lowest point of a wide bowl.](assets/term-cues/least-squares-slope.jpg)

> [see] A table with two extra columns
> | $x$ | $y$ | $xy$ | $x^2$ |
> | --- | --- | --- | --- |
> | −2 | 1 | −2 | 4 |
> | 1 | 4 | 4 | 1 |
> | 5 | 4 | 20 | 25 |
> | **Sum** | | **22** | **30** |
> <->
> $w=\dfrac{22}{30}=0.7333\dots$
>
> To three decimal places: **0.733**.

> [check 6]
> What is $\sum xy$ for the points $(1,4)$, $(2,1)$ and $(-1,3)$?
> (a) 3  (b) 9  (c) 16  (d) 8

> [twin 6]
> What is $\sum xy$ for the points $(2,3)$, $(-3,2)$ and $(1,5)$?
> (a) 17  (b) 0  (c) 5  (d) 10
> Answer: **(c)** $6-6+5=5$.

> [check 7]
> What is $\sum x^2$ for the points $(-2,7)$, $(1,0)$ and $(4,3)$?
> (a) 13  (b) 9  (c) 21  (d) 58

> [twin 7]
> What is $\sum x^2$ for the points $(-3,1)$, $(2,6)$ and $(-1,4)$?
> (a) 4  (b) 14  (c) 6  (d) 53
> Answer: **(b)** $9+4+1=14$. The minus signs vanish in the squares.

> [check 8]
> What is the least-squares slope of $y=wx$ for the points $(1,3)$ and $(2,4)$?
> (a) 2.5  (b) 2.2  (c) 2.0  (d) 3.5

> [twin 8]
> What is the least-squares slope of $y=wx$ for the points $(1,1)$ and $(3,5)$?
> (a) 2.0  (b) 1.5  (c) 1.3  (d) 1.6
> Answer: **(d)** $\dfrac{1+15}{1+9}=\dfrac{16}{10}=1.6$. The mean of the two slopes $y/x$ is 1.33, and that is not the answer.

**Do not average the slopes $y/x$.** Every point has its own slope $y/x$, but the best $w$ is not their plain mean. A point far from the origin counts more, because a small change of $w$ moves the line a lot there.

> [check 9]
> A courier has no basic fee, so the price is modelled as $y=wx$ for $x$ kilometres. Two trips cost 5 euros for 2 km and 9 euros for 4 km. What is the least-squares price for one kilometre?
> (a) 2.25  (b) 2.33  (c) 2.50  (d) 2.30

> [twin 9]
> A courier has no basic fee, so the price is modelled as $y=wx$ for $x$ kilometres. Two trips cost 4 euros for 1 km and 7 euros for 3 km. What is the least-squares price for one kilometre?
> (a) 2.50  (b) 2.75  (c) 3.17  (d) 2.33
> Answer: **(a)** $\dfrac{1\cdot4+3\cdot7}{1+9}=\dfrac{25}{10}=2.50$.

#### Check answers · How far a line misses

1. **(b)** $3\cdot(-2)=-6$.
2. **(d)** Only $x$ goes into the model: $2\cdot4=8$.
3. **(a)** The prediction is 4, so $r=5-4=1$. The point is above the line.
4. **(c)** The prediction is $(-1)(-1)=1$, the residual is $4-1=3$, and $3^2=9$.
5. **(d)** The residuals are $0,\ -1,\ 1$, and $0+1+1=2$.

### What pulls on the slope

At the best slope the points pull on the line from both sides, and the pulls are in balance. The **normal equation** says: ==at the best slope the residuals, each one multiplied by its $x$, add to 0: $\sum xr=0$.==

![A level beam: two balls near the support balance one ball that is twice as far away.](assets/term-cues/normal-equation.jpg)

![A strip that turns about a pin; the middle one of three positions passes between three balls.](assets/teach-turn.jpg)

> [look] Why the pulls add to zero
> At the best slope we have
> $$\qb{\sum xy}-w\,\qa{\sum x^2}=0.$$
> Both sums run over the same points, so we can write them as one sum and take out the factor $x$:
> $$\sum x\,(y-wx)=0.$$
> The bracket is the residual $\qc{r}=y-wx$. Therefore
> $$\sum x\,\qc{r}=0.$$
> <->
> ![The points (1, 3) and (2, 1), the line y = x, and the residuals 2 and -1.](assets/setup-residuals.png)
> <#>
> Points $(1,3)$ and $(2,1)$ give $w=1$. The residuals are [[c:2]] and [[c:−1]]. The pulls are $1\cdot2+2\cdot(-1)=0$.
>
> The plain sum of the residuals is 1, not 0. Without a constant in the model only $\sum xr=0$ is certain.

> [graph] loss The error E(w) while the line turns

> [check 10]
> The model $y=wx$ is fitted by least squares to two points. The point with $x=2$ has the residual 0.5. What is the residual of the point with $x=-1$?
> (a) 1.0  (b) −1.0  (c) −0.5  (d) 0.5

> [twin 10]
> The model $y=wx$ is fitted by least squares to two points. The point with $x=1$ has the residual −0.6. What is the residual of the point with $x=3$?
> (a) 0.6  (b) 0.2  (c) −0.2  (d) 1.8
> Answer: **(b)** $1\cdot(-0.6)+3r=0$, so $r=0.2$.

**What changes $w$, and what does not.** Look only at the two sums. A point with $x=0$ adds 0 to both, so it does not change $w$ at all. A point that lies on the best line does not change $w$ either: its residual is 0.

> [check 11 msq]
> The model $y=wx$ is fitted to $(1,2)$ and $(2,5)$. Which changes leave the least-squares $w$ as it is?
> (a) Multiply both $y$ values by 2.  (b) Add the point $(0,5)$.  (c) Add the point $(1,0)$.  (d) Add a point that lies on the fitted line.

> [twin 11]
> The model $y=wx$ is fitted to $(1,3)$ and $(3,5)$. Which changes leave the least-squares $w$ as it is?
> (a) Add the point $(0,-4)$.  (b) Multiply both $x$ values by 2.  (c) Multiply all $x$ and all $y$ values by 2.  (d) Add the point $(3,0)$.
> Answer: **(a), (c)** A point with $x=0$ adds nothing. With all numbers doubled, both sums grow by the factor 4. In (b) $w$ becomes half as large, and in (d) only $\sum x^2$ grows.

**The same method for an even simpler model.** The model $y=c$ gives the same answer for every $x$. The least-squares $c$ is the **mean** of the data: ==the sum of all values divided by their number.== Set the slope of $\sum(y-c)^2$ to 0, and you get $\sum y=nc$.

![Three bars of the heights one, two and three, and a level strip at the height two.](assets/term-cues/mean.jpg)

> [check 12]
> The model $y=c$ is fitted by least squares to the values 2, 3 and 7. What is $c$?
> (a) 3  (b) 12  (c) 4  (d) 7

> [twin 12]
> The model $y=c$ is fitted by least squares to the values 1, 6 and 8. What is $c$?
> (a) 6  (b) 15  (c) 4  (d) 5
> Answer: **(d)** The mean is $(1+6+8)/3=5$.

**With a constant.** In the model $y=wx+b$ the **intercept** $b$ is ==the height of the line at $x=0$.== Then the line need not pass through the origin, and the formula uses the distances from the means $\bar x$ and $\bar y$:
$$w=\frac{\sum(x-\bar x)(y-\bar y)}{\sum(x-\bar x)^2},\qquad b=\bar y-w\bar x.$$
Read the question carefully: $y=wx$ and $y=wx+b$ give different slopes for the same data.

![A line that crosses the upright axis above the origin; the piece between is marked.](assets/term-cues/intercept.jpg)

> [check 13]
> The points are $(0,1)$, $(1,3)$ and $(2,5)$. What are the least-squares slopes of $y=wx$ and of $y=wx+b$, in this order?
> (a) 2.0 and 2.6  (b) 2.6 and 2.0  (c) 2.0 and 2.0  (d) 2.6 and 2.6

> [twin 13]
> The points are $(0,2)$, $(1,3)$ and $(2,4)$. What are the least-squares slopes of $y=wx$ and of $y=wx+b$, in this order?
> (a) 1.0 and 2.2  (b) 1.0 and 1.0  (c) 2.2 and 1.0  (d) 2.2 and 2.2
> Answer: **(c)** Through the origin: $(0+3+8)/(0+1+4)=2.2$. With a constant: the points lie exactly on $y=x+2$, so the slope is 1.

```python
# the least-squares slope through the origin: change the points and run it again
points = [(1, 2), (2, 0), (4, 5)]
sxy = sum(x * y for x, y in points)
sxx = sum(x * x for x, y in points)
w = sxy / sxx
print("w =", round(w, 3))
print("sum of x*r =", round(sum(x * (y - w * x) for x, y in points), 9))
for v in [w - 0.1, w, w + 0.1]:           # the error is larger on both sides
    print(round(v, 3), round(sum((y - v * x) ** 2 for x, y in points), 4))
```

#### Check answers · The lowest point of the error

6. **(a)** $4+2-3=3$.
7. **(c)** $4+1+16=21$. The minus sign vanishes in the square.
8. **(b)** $\dfrac{3+8}{1+4}=\dfrac{11}{5}=2.2$. The mean of the two slopes $y/x$ is 2.5, and that is not the answer.
9. **(d)** $\dfrac{2\cdot5+4\cdot9}{4+16}=\dfrac{46}{20}=2.30$.

## Practice

1. [NAT] The model $y=wx$ is fitted by least squares to the data in the table. The optimal value of $w$ is ______ (answer to one decimal place).
   | $x$ | −2 | −1 | 1 | 2 |
   | --- | --- | --- | --- | --- |
   | $y$ | −3 | 1 | 2 | 4 |
   Answer: 1.5
   Hint: Make two extra columns, $xy$ and $x^2$, and add each column.
   Solution: **The two sums.** $\sum xy=6-1+2+8=15$ and $\sum x^2=4+1+1+4=10$. **Divide.** $w=15/10=\mathbf{1.5}$.
1b. [NAT] The model $y=wx$ is fitted by least squares to the data in the table. The optimal value of $w$ is ______ (answer to one decimal place).
   | $x$ | −1 | 0 | 2 |
   | --- | --- | --- | --- |
   | $y$ | 1 | 6 | 4 |
   Answer: 1.4
   Solution: **The two sums.** $\sum xy=-1+0+8=7$ and $\sum x^2=1+0+4=5$. The point with $x=0$ adds nothing. **Divide.** $w=7/5=\mathbf{1.4}$.
2. [NAT] The model $y=wx$ is fitted by least squares to the points $(1,1)$ and $(2,3)$. The **smallest value** of the sum of squared errors is ______ (answer to one decimal place).
   Answer: 0.2
   Hint: Find the best slope first. The question asks for something else after that.
   Solution: **Best slope.** $w=(1+6)/(1+4)=1.4$. **Residuals.** $1-1.4=-0.4$ and $3-2.8=0.2$. **Squares.** $0.16+0.04=\mathbf{0.2}$. The question asks for the error, not for $w$.
2b. [NAT] The model $y=wx$ is fitted by least squares to the points $(1,2)$ and $(3,4)$. The **smallest value** of the sum of squared errors is ______ (answer to one decimal place).
   Answer: 0.4
   Solution: **Best slope.** $w=(2+12)/(1+9)=1.4$. **Residuals.** $2-1.4=0.6$ and $4-4.2=-0.2$. **Squares.** $0.36+0.04=\mathbf{0.4}$.
3. [MSQ] The model $y=wx$ is fitted by least squares to the points $(1,3)$, $(2,1)$ and $(3,2)$, and $r_1,r_2,r_3$ are the residuals. Which of the following statements is/are correct?
   (A) $r_1+2r_2+3r_3=0$
   (B) $r_1+r_2+r_3=0$
   (C) The point $(0,10)$, added to the data, would not change $w$
   (D) If all $x$ values are doubled, $w$ is doubled
   Answer: A, C
   Hint: Which sum is zero at the best slope? Then see what a change does to $\sum xy$ and to $\sum x^2$.
   Solution: **The two sums.** $\sum xy=3+2+6=11$ and $\sum x^2=14$, so $w=11/14$. **(A)** This is $\sum xr=0$: true. **(B)** $\sum r=6-6\cdot\tfrac{11}{14}$, and that is not 0: false. **(C)** $x=0$ adds 0 to both sums: true. **(D)** $\sum xy$ grows by the factor 2 and $\sum x^2$ by the factor 4, so $w$ is halved: false. Answer **(A), (C)**.
3b. [MSQ] The model $y=wx$ is fitted by least squares to the points $(1,2)$, $(2,2)$ and $(4,3)$, and $r_1,r_2,r_3$ are the residuals. Which of the following statements is/are correct?
   (A) $r_1+r_2+r_3=0$
   (B) $r_1+2r_2+4r_3=0$
   (C) If all $y$ values are doubled, $w$ is halved
   (D) If all $x$ values are doubled, $w$ is halved
   Answer: B, D
   Solution: **The two sums.** $\sum xy=2+4+12=18$ and $\sum x^2=21$, so $w=6/7$. **(A)** $\sum r=7-7\cdot\tfrac67=1$: false. **(B)** This is $\sum xr=0$: true. **(C)** Only $\sum xy$ doubles, so $w$ is doubled: false. **(D)** $\sum xy$ grows by the factor 2 and $\sum x^2$ by the factor 4: true. Answer **(B), (D)**.
4. [MCQ] The model $y=wx$ is fitted by least squares to $n$ points, not all with $x=0$, and the best slope is $w$. Then every $y$ is replaced by $y+2x$, and the model is fitted again. What is the new best slope?
   (A) $w$
   (B) $2w$
   (C) $w+2n$
   (D) $w+2$
   Answer: D
   Hint: Put the new $y$ into $\sum xy$ and split the sum into two.
   Solution: **New sum.** $\sum x(y+2x)=\sum xy+2\sum x^2$. $\sum x^2$ stays. **Divide by $\sum x^2$.** The new slope is $w+2$. **In the picture:** every point moves up by $2x$, exactly as a line with a slope that is larger by 2. Answer **(D)**.
4b. [MCQ] The model $y=wx$ is fitted by least squares to $n$ points, not all with $x=0$, and the best slope is $w$. Then every $y$ is replaced by $y-3x$, and the model is fitted again. What is the new best slope?
   (A) $w-3$
   (B) $-3w$
   (C) $w-3n$
   (D) $w$
   Answer: A
   Solution: **New sum.** $\sum x(y-3x)=\sum xy-3\sum x^2$. **Divide by $\sum x^2$.** The new slope is $w-3$. Answer **(A)**.

#### Check answers · What pulls on the slope

10. **(a)** $2\cdot0.5+(-1)\cdot r=0$, so $r=1$.
11. **(b), (d)** A point with $x=0$ adds nothing to the two sums, and a point on the fitted line has the residual 0. In (a) $w$ is doubled, and in (c) only $\sum x^2$ grows.
12. **(c)** The mean is $(2+3+7)/3=4$.
13. **(b)** Through the origin: $(0+3+10)/(0+1+4)=2.6$. With a constant: the points lie exactly on $y=2x+1$, so the slope is 2.
