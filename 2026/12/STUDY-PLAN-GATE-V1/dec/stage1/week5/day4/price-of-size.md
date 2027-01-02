# Large weights have a price

## Previous-year question

Consider that Linear Ridge Regression is being used to learn a prediction function $y_{pred}=w^Tx$, where $w,x\in\mathbb R^2$ and Mean Absolute Error (MAE) is used to measure the prediction error. A weight of 0.20 is associated with the regularizer.

At an intermediate step of the training process, assume that the parameter $w=[-3.00,\,4.00]^T$. In the next step, for the input $x=[1.00,\,2.00]^T$, the predicted value of $y$ is noted. Let the relation between $x=[x_1,\,x_2]^T$ and the true value of $y$ be $y_{true}=x_1+x_2$.

The value of the overall regularized loss function for this instance is ______ . (Rounded off to two decimal places)

## Reading

### How wrong is the prediction

A linear model holds one number for each input. The **weight vector** $w$ is ==the list of these numbers: $w_k$ says how strongly the input $x_k$ counts.==

![Two knobs on a board; one is turned further than the other.](assets/term-cues/weight-vector.jpg)

The **prediction** is ==$w^Tx=w_1x_1+w_2x_2$: input times weight, then add.== For $w=[2,\,1]^T$ and $x=[3,\,5]^T$ it is $6+5=11$.

![Two streams run into one cup.](assets/term-cues/prediction.jpg)

> [check 1]
> $w=[2,\,-1]^T$ and $x=[3,\,4]^T$. What is the prediction $w^Tx$?
> (a) 10  (b) 8  (c) 2  (d) −2

> [twin 1]
> $w=[-1,\,3]^T$ and $x=[2,\,1]^T$. What is the prediction $w^Tx$?
> (a) 1  (b) 5  (c) −1  (d) 7
> Answer: **(a)** $-2+3=1$.

The **absolute error** is ==the distance between the prediction and the true value: $|y_{pred}-y_{true}|$.== It is never negative.

![An arrow beside a target; the gap between them is marked.](assets/term-cues/absolute-error.jpg)

> [check 2]
> The prediction is 2 and the true value is 5. What is the absolute error?
> (a) −3  (b) 9  (c) 7  (d) 3

> [twin 2]
> The prediction is −1 and the true value is 3. What is the absolute error?
> (a) 2  (b) 4  (c) −4  (d) 16
> Answer: **(b)** $|-1-3|=4$.

The **mean absolute error** (MAE) is ==the mean of the absolute errors of all items.== For one single item it is just the absolute error of this item.

![Three bars of different height and one level line through them.](assets/term-cues/mean-absolute-error.jpg)

> [check 3]
> The predictions are 3, 5, 8 and the true values are 4, 1, 7. What is the MAE?
> (a) 6  (b) 2  (c) $\frac43$  (d) 3

> [twin 3]
> The predictions are 2, 6, 1, 5 and the true values are 7, 7, 0, 0. What is the MAE?
> (a) 12  (b) 1  (c) 4  (d) 3
> Answer: **(d)** The absolute errors are 5, 1, 1 and 5, and $\frac{12}{4}=3$.

The **squared error** is ==$(y_{pred}-y_{true})^2$: large errors count much more than small ones.== Read the question: it says which of the two errors is used.

![A small square and a large square beside each other.](assets/term-cues/squared-error.jpg)

> [check 4]
> One item has the error 10, another one has the error 2. How many times as large is the squared error of the first item?
> (a) 25  (b) 5  (c) 8  (d) 100

> [twin 4]
> One item has the error 6, another one has the error −3. How many times as large is the absolute error of the first item?
> (a) 4  (b) 3  (c) 2  (d) 9
> Answer: **(c)** $\frac{6}{3}=2$. The absolute error drops the sign.

### Add a price for the size of w

Several weight vectors can make the same prediction. The one with small numbers is calmer: a small change of the input changes the prediction only a little.

The **regularizer** is ==a second part of the loss that depends only on $w$, not on the data: large weights make it large.==

![A bag of stones is hung on a balance beside the goods.](assets/term-cues/regularizer.jpg)

Ridge regression uses the **squared length** ==$\lVert w\rVert^2=w_1^2+w_2^2$: the sum of the squared weights, without a root.==

![A rod with a square tile on it that has the rod as its side.](assets/term-cues/squared-length.jpg)

> [check 5]
> What is $\lVert w\rVert^2$ for $w=[2,\,-3]^T$?
> (a) 5  (b) 13  (c) −5  (d) 1

> [twin 5]
> What is $\lVert w\rVert^2$ for $w=[-1,\,4]^T$?
> (a) 9  (b) 15  (c) 17  (d) 3
> Answer: **(c)** $1+16=17$.

The **penalty weight** $\lambda$ is ==the number in front of $\lVert w\rVert^2$: it says how expensive large weights are.== It is chosen before the training and is not negative.

![A slider on a rail.](assets/term-cues/penalty-weight.jpg)

> [check 6]
> $\lambda=0.5$ and $w=[2,\,4]^T$. What is the penalty $\lambda\lVert w\rVert^2$?
> (a) 10  (b) 3  (c) 20  (d) 18

> [twin 6]
> $\lambda=0.3$ and $w=[1,\,3]^T$. What is the penalty $\lambda\lVert w\rVert^2$?
> (a) 1.2  (b) 10  (c) 4.8  (d) 3
> Answer: **(d)** $0.3\cdot(1+9)=3$.

The **regularized loss** is ==the prediction error plus the penalty: $\text{error}+\lambda\lVert w\rVert^2$.== The training makes this sum small, not the error alone.

![Two blocks of different colour form one tower.](assets/term-cues/regularized-loss.jpg)

> [see] Same prediction, different price
> | $w$ | $w^Tx$ | $\lVert w\rVert^2$ |
> | --- | --- | --- |
> | $[6,\,0]$ | 6 | 36 |
> | $[5,\,1]$ | 6 | 26 |
> | $[3,\,3]$ | 6 | 18 |
> <->
> **Input:** $x=[1,\,1]^T$.
>
> **All three** predict 6, so their error is the same.
>
> **The price differs.** With $\lambda=0.1$ it is 3.6, 2.6 and 1.8. The loss prefers $[3,\,3]$.

![Two towers with the same lower block; the upper block of one is smaller.](assets/teach-two-towers.jpg)

> [look] One loss, two parts
> Take $w=[-2,\,2]^T$, $x=[1,\,4]^T$, $y_{true}=13$ and $\lambda=\qd{0.7}$. The prediction is
> $$y_{pred}=-2\cdot1+2\cdot4=\qa{6}.$$
> The absolute error is its distance to the true value:
> $$|\qa{6}-13|=\qb{7}.$$
> The squared length needs only the weights:
> $$\lVert w\rVert^2=(-2)^2+2^2=\qc{8}.$$
> The loss is the error plus the price:
> $$\qb{7}+\qd{0.7}\cdot\qc{8}=12.6.$$
> <->
> ![The weight vector as an arrow in the plane; circles around 0 show equal squared length.](assets/setup-weights.png)
> <#>
> Half the weights, $w=[-1,\,1]^T$: prediction 3, error 10, squared length 2, loss $10+1.4=11.4$. The error is larger, and the loss is still smaller.
>
> Work out the **two parts** alone, and **add** them at the end.

> [check 7]
> $w=[1,\,-2]^T$, $x=[4,\,1]^T$, $y_{true}=5$ and $\lambda=0.2$. What is the loss with the absolute error?
> (a) 3  (b) 3.6  (c) 4  (d) 8

> [twin 7]
> $w=[2,\,1]^T$, $x=[1,\,1]^T$, $y_{true}=1$ and $\lambda=0.6$. What is the loss with the absolute error?
> (a) 5  (b) 2  (c) 7  (d) 3.8
> Answer: **(a)** Prediction 3, error 2, penalty $0.6\cdot5=3$.

> [check 8 msq]
> $\lambda=0.1$ and $w=[3,\,-4]^T$. Which statements about the penalty $\lambda\lVert w\rVert^2$ are true?
> (a) It is 2.5.  (b) $w=[-3,\,4]^T$ has the same penalty.  (c) It depends on the input $x$.  (d) Doubling $w$ makes it 4 times as large.

> [twin 8]
> All weights are 0, and $\lambda=0.5$. Which statements are true?
> (a) The penalty is 0.  (b) The loss is always 0.  (c) Every prediction is 0.  (d) A larger $\lambda$ gives a larger loss here.
> Answer: **(a), (c)** The error is still there: it is $|0-y_{true}|$. The penalty is 0 for every $\lambda$.

#### Check answers · How wrong is the prediction

1. **(c)** $6-4=2$.
2. **(d)** $|2-5|=3$.
3. **(b)** The absolute errors are 1, 4 and 1, and $\frac63=2$.
4. **(a)** $\frac{100}{4}=25$.

### What λ does to the weights

Without a penalty the training looks only at the error. With a penalty it looks for a compromise.

**Shrinking** means: ==the larger $\lambda$ is, the closer the best weights come to 0.== They do not become exactly 0 in ridge regression, unless they were 0 before.

![Three arrows from one point, each shorter than the one before.](assets/term-cues/shrinking.jpg)

For one single weight and the squared error, the **ridge formula** gives the best weight: ==$w=\frac{\sum x_iy_i}{\sum x_i^2+\lambda}$.== With $\lambda=0$ it is the ordinary least-squares weight.

![A fraction shown as one block on top and two blocks below.](assets/term-cues/ridge-formula.jpg)

> [look] Why λ stands below the line
> The loss of one weight $w$ is the sum of the squared errors plus the price:
> $$L(w)=\sum_i(y_i-wx_i)^2+\qc{\lambda}w^2.$$
> Take the derivative, item by item:
> $$L'(w)=-2\sum_ix_i(y_i-wx_i)+2\qc{\lambda}w.$$
> At the best weight the derivative is 0. Divide by 2 and bring every part with $w$ to one side:
> $$w\Big(\qb{\sum_ix_i^2}+\qc{\lambda}\Big)=\qa{\sum_ix_iy_i}.$$
> Divide by the bracket:
> $$w=\frac{\qa{\sum_ix_iy_i}}{\qb{\sum_ix_i^2}+\qc{\lambda}}.$$
> The second derivative is $2\left(\sum_ix_i^2+\lambda\right)>0$, so the loss is smallest there, not largest.
> <->
> [graph] ridge Error, price and their sum for one weight
> <#>
> The graph shows one item with $x=1$ and $y=3$. For $\lambda=1$ the best weight is $\frac{3}{1+1}=1.5$.
>
> A larger $\lambda$ makes only the **bottom** larger, so the weight becomes **smaller**, but never 0.

> [check 9]
> $\sum x_iy_i=12$, $\sum x_i^2=4$ and $\lambda=2$. What is the best weight?
> (a) 3  (b) 6  (c) 1.5  (d) 2

> [twin 9]
> $\sum x_iy_i=36$, $\sum x_i^2=10$ and $\lambda=2$. What is the best weight?
> (a) 3.6  (b) 3  (c) 18  (d) 4.5
> Answer: **(b)** $\frac{36}{10+2}=3$.

> [check 10]
> $\lambda$ becomes larger and larger. What happens to the best weight of the ridge formula?
> (a) It grows without bound.  (b) It goes to 0.  (c) It does not change.  (d) It goes to 1.

> [twin 10]
> $\lambda$ is set to 0. What is the best weight now?
> (a) 0  (b) There is none.  (c) The ordinary least-squares weight  (d) 1
> Answer: **(c)** The penalty is gone, and only the error is left.

> [check 11]
> $\sum x_iy_i=20$ and $\sum x_i^2=5$. Which $\lambda$ halves the best weight that belongs to $\lambda=0$?
> (a) 5  (b) 2  (c) 10  (d) 0.5

> [twin 11]
> $\sum x_iy_i=24$ and $\sum x_i^2=6$. Which $\lambda$ makes the best weight equal to 1?
> (a) 4  (b) 24  (c) 6  (d) 18
> Answer: **(d)** $\frac{24}{6+\lambda}=1$ gives $\lambda=18$.

> [check 12]
> $w=[3,\,0]^T$ has the error 1, and $w=[1,\,1]^T$ has the error 2. Which one has the smaller loss for $\lambda=0.5$?
> (a) $[3,\,0]^T$  (b) Both are equal  (c) $[1,\,1]^T$  (d) It depends on the input

> [twin 12]
> $w=[3,\,0]^T$ has the error 1, and $w=[1,\,1]^T$ has the error 2. Which one has the smaller loss for $\lambda=0.1$?
> (a) $[3,\,0]^T$  (b) Both are equal  (c) $[1,\,1]^T$  (d) It depends on the input
> Answer: **(a)** $1+0.9=1.9$ and $2+0.2=2.2$. With a small $\lambda$ the error decides.

The **pull** of the penalty is ==its gradient $2\lambda w$: a training step goes against it, so every weight is pulled towards 0.== A large weight is pulled more strongly.

![A ball on a stretched spring that is fixed in the middle.](assets/term-cues/pull.jpg)

> [check 13]
> $\lambda=0.5$ and $w=[2,\,-6]^T$. What is the gradient of the penalty $\lambda\lVert w\rVert^2$?
> (a) $[1,\,-3]^T$  (b) $[4,\,36]^T$  (c) $[2,\,6]^T$  (d) $[2,\,-6]^T$

> [twin 13]
> $\lambda=0.25$ and $w=[4,\,-2]^T$. What is the gradient of the penalty $\lambda\lVert w\rVert^2$?
> (a) $[1,\,-0.5]^T$  (b) $[2,\,-1]^T$  (c) $[4,\,-2]^T$  (d) $[2,\,1]^T$
> Answer: **(b)** $2\cdot0.25\cdot w=0.5\,w$.

#### Check answers · Add a price for the size of w

5. **(b)** $4+9=13$.
6. **(a)** $0.5\cdot(4+16)=10$.
7. **(c)** Prediction 2, error 3, penalty $0.2\cdot5=1$.
8. **(a), (b), (d)** $0.1\cdot25=2.5$. The signs drop out, and the input is not in the penalty.

## Practice

1. [NAT] $y_{pred}=w^Tx$ with $w=[1,\,-2]^T$ and $x=[2,\,3]^T$. The true value is $y_{true}=x_1+x_2$, the error is the absolute error, and the regularizer $\lVert w\rVert^2$ has the weight 0.1. The regularized loss is ______ .
   Answer: 9.5
   Hint: Work out the error and the price alone. The true value comes from the input, not from the weights.
   Solution: **Prediction.** $2-6=-4$. **Error.** $|-4-5|=9$. **Penalty.** $0.1\cdot5=0.5$. **Sum.** $9+0.5=\mathbf{9.5}$.
1b. [NAT] $y_{pred}=w^Tx$ with $w=[2,\,-5]^T$ and $x=[1,\,1]^T$. The true value is $y_{true}=2x_1-x_2$, the error is the absolute error, and the regularizer $\lVert w\rVert^2$ has the weight 0.3. The regularized loss is ______ .
   Answer: 12.7
   Solution: **Prediction.** $2-5=-3$. **Error.** $|-3-1|=4$. **Penalty.** $0.3\cdot29=8.7$. **Sum.** $4+8.7=\mathbf{12.7}$.
2. [NAT] The points $(x,y)$ are $(1,3)$, $(2,4)$ and $(3,8)$, and $\lambda=6$. The weight $w$ that makes $\sum(y_i-wx_i)^2+\lambda w^2$ smallest is ______ .
   Answer: 1.75
   Hint: Use the ridge formula. Make a column for $xy$ and one for $x^2$.
   Solution: **Top.** $3+8+24=35$. **Bottom.** $1+4+9+6=20$. **Divide.** $\frac{35}{20}=\mathbf{1.75}$.
2b. [NAT] The points $(x,y)$ are $(1,2)$, $(2,6)$ and $(4,5)$, and $\lambda=4$. The weight $w$ that makes $\sum(y_i-wx_i)^2+\lambda w^2$ smallest is ______ .
   Answer: 1.36
   Solution: **Top.** $2+12+20=34$. **Bottom.** $1+4+16+4=25$. **Divide.** $\frac{34}{25}=\mathbf{1.36}$.
3. [MSQ] The loss is $L(w)=(6-2w)^2+\lambda w^2$ with one weight $w$ and $\lambda\ge0$. Which of the following statements is/are correct?
   (A) For $\lambda=0$ the best weight is 3
   (B) For $\lambda=2$ the best weight is 2
   (C) For $\lambda=4$ the best weight is 0
   (D) The best weight is positive for every $\lambda\ge0$
   Answer: A, B, D
   Hint: Write the best weight as a quotient that holds $\lambda$. Then put in each value.
   Solution: **Ridge formula** with $x=2$, $y=6$: $w=\frac{12}{4+\lambda}$. **(A)** 3: true. **(B)** 2: true. **(C)** 1.5: false. **(D)** The quotient is never 0 or negative: true. Answer **(A), (B), (D)**.
3b. [MSQ] The loss is $L(w)=(8-4w)^2+\lambda w^2$ with one weight $w$ and $\lambda\ge0$. Which of the following statements is/are correct?
   (A) For $\lambda=16$ the best weight is 1
   (B) For $\lambda=0$ the best weight is 4
   (C) The best weight is at most 2 for every $\lambda\ge0$
   (D) For $\lambda=32$ the best weight is 0.5
   Answer: A, C
   Solution: **Ridge formula** with $x=4$, $y=8$: $w=\frac{32}{16+\lambda}$. **(A)** 1: true. **(B)** 2: false. **(C)** $\lambda=0$ gives the largest value, 2: true. **(D)** $\frac{32}{48}=\frac23$: false. Answer **(A), (C)**.
4. [MCQ] For $x=[1,\,1]^T$ and $y_{true}=4$, all four weight vectors have the error 0. Which one has the smallest regularized loss for $\lambda=0.1$?
   (A) $[4,\,0]^T$
   (B) $[3,\,1]^T$
   (C) $[2,\,2]^T$
   (D) $[5,\,-1]^T$
   Answer: C
   Hint: The errors are equal. Compare the squared lengths.
   Solution: **Only the penalty differs.** $\lVert w\rVert^2$ is 16, 10, 8 and 26. The smallest is 8. Answer **(C)**.
   ![The four weight vectors lie on one line; the circle around 0 touches the line at (2, 2).](assets/sol-line.png)
4b. [MCQ] For $x=[2,\,1]^T$ and $y_{true}=5$, all four weight vectors have the error 0. Which one has the smallest regularized loss for $\lambda=0.1$?
   (A) $[2,\,1]^T$
   (B) $[1,\,3]^T$
   (C) $[0,\,5]^T$
   (D) $[3,\,-1]^T$
   Answer: A
   Solution: **Only the penalty differs.** $\lVert w\rVert^2$ is 5, 10, 25 and 10. The smallest is 5. Answer **(A)**.

#### Check answers · What λ does to the weights

9. **(d)** $\frac{12}{4+2}=2$.
10. **(b)** The bottom grows and the top stays.
11. **(a)** The bottom must double: from 5 to 10.
12. **(c)** $1+4.5=5.5$ and $2+1=3$. With a large $\lambda$ the price decides.
13. **(d)** $2\cdot0.5\cdot w=w$.
