# Accept a small lean to stop the wobble

## Previous-year question

Which of the following statements is true for Ridge Regression?

- (A) The regularizer in the objective function of Ridge Regression is used to guard against scenarios where the model works well for the test data, but poorly for the training data.
- (B) The regularizer of Ridge Regression uses $L_1$ norm.
- (C) Ridge Regression aims to reduce the number of parameters that have negative values.
- (D) The regularizer of Ridge Regression may increase the bias of the model, but it helps in reducing the variance in predictions.

## Reading

### Learn here, work there

The **training set** is ==the list of examples from which the model learns its numbers.== These numbers are called parameters or weights.

![A box with five balls and an arrow to a wheel.](assets/term-cues/training-set.jpg)

The **test set** is ==a list of examples that the model has not seen in the training.== The error on it shows how good the model is on new data.

![An open box, and apart from it a closed box with a ribbon.](assets/term-cues/test-set.jpg)

> [check 1]
> 800 of 1000 labelled mails train a filter, and 200 are set aside. Which mails show how good it is on new mails?
> (a) The 800 mails  (b) The 200 mails  (c) All 1000 mails  (d) None of the mails

> [twin 1]
> A model is trained a second time, now with the test items as well. What is lost?
> (a) The fit to the training items  (b) The labels of the training items  (c) The honest error on new items  (d) The weights of the first training
> Answer: **(c)** No unseen items are left, so nothing shows how the model does on new data.

**Overfitting** means: ==the model is very good on the training set, but bad on the test set.== It has learned the chance details of its examples.

![A wild curve that goes through every dot.](assets/term-cues/overfitting.jpg)

**Underfitting** means: ==the model is bad on both sets, because it is too simple.==

![Dots on an arch and one straight line that misses them.](assets/term-cues/underfitting.jpg)

> [check 2]
> The table shows the errors of four models. Which one overfits most?
>
> | set | K | L | M | N |
> | --- | --- | --- | --- | --- |
> | training | 8 | 5 | 3 | 0.2 |
> | test | 9 | 5.5 | 3.4 | 12 |
>
> (a) K  (b) L  (c) M  (d) N

> [twin 2]
> The table shows the errors of four models. Which one underfits most?
>
> | set | K | L | M | N |
> | --- | --- | --- | --- | --- |
> | training | 7 | 1 | 2 | 0.5 |
> | test | 7.5 | 8 | 2.5 | 0.9 |
>
> (a) K  (b) L  (c) M  (d) N
> Answer: **(a)** K is bad even on the training set. L is good there and bad on the test set, so it overfits.

> [check 3]
> A curve goes exactly through all 10 training points. What is its training error?
> (a) 0  (b) 1  (c) 10  (d) Not known

> [twin 3]
> A straight line is fitted to points on a strongly bent arc. Then many more points of this arc are added. What happens to the training error?
> (a) It goes to 0  (b) It becomes negative  (c) It halves each time  (d) It stays large
> Answer: **(d)** A straight line cannot follow the arc, and more points do not change this.

> [check 4]
> Which change makes overfitting more likely?
> (a) More training items  (b) Fewer weights  (c) Fewer training items  (d) More test items

> [twin 4]
> Which change makes overfitting less likely?
> (a) Fewer training items  (b) More training items  (c) More weights  (d) Fewer test items
> Answer: **(b)** Chance details matter less when there are many examples.

### Lean and wobble

Think of many training sets from the same source. Each one gives a slightly different model, so for the same input $x$ you get many predictions. Two things can be wrong with them.

The **bias** is ==the mean of these predictions minus the true value: how far the model is off on average.== It is the lean.

![A target; five dots close together, away from the centre.](assets/term-cues/bias.jpg)

> [check 5]
> The true value is 10. Three training sets give the predictions 11, 13 and 12. What is the bias?
> (a) 2  (b) 12  (c) 0  (d) 3

> [twin 5]
> The true value is 20. Three training sets give the predictions 18, 21 and 15. What is the bias?
> (a) 2  (b) 18  (c) −2  (d) −6
> Answer: **(c)** The mean is 18, and $18-20=-2$.

The **variance** of the predictions is ==the mean squared distance from their own mean: how much they change from one training set to the next.== It is the wobble. The true value plays no part in it.

![A target; five dots spread round the centre.](assets/term-cues/variance.jpg)

![Two targets: dots close together but off the centre, and dots spread round the centre.](assets/teach-targets.jpg)

> [check 6]
> Two training sets give the predictions 3 and 9. What is the variance?
> (a) 3  (b) 6  (c) 18  (d) 9

> [twin 6]
> Three training sets give the predictions 5, 5 and 5. What is the variance?
> (a) 5  (b) 0  (c) 1  (d) 25
> Answer: **(b)** Nothing changes from one training set to the next.

**Noise** is ==the random part of the measured values that no model can predict.== Its variance is added to the error of every model.

![A rising line; dots a little above and below it.](assets/term-cues/noise.jpg)

> [look] The squared error has two parts
> Let $\hat y$ be the prediction, $\qc{m}$ the mean of all predictions, and $t$ the true value. Go from $\hat y$ to $t$ by way of $\qc{m}$:
> $$\hat y-t=\qb{(\hat y-\qc{m})}+\qa{(\qc{m}-t)}.$$
> Square both sides and take the mean over all training sets. The mean of $\hat y-\qc{m}$ is 0, so the mixed term is gone:
> $$E\bigl[(\hat y-t)^2\bigr]=\qb{E\bigl[(\hat y-\qc{m})^2\bigr]}+\qa{(\qc{m}-t)^2}.$$
> The first part is the [[b:variance]], the second part is the [[a:squared bias]].
> <->
> ![A line with the true value, the mean of the predictions and four predictions; the way from the true value to the mean is the bias, the spread round the mean is the variance.](assets/setup-split.png)
> <#>
> True value 10, predictions 11 and 13: the mean is [[c:12]]. The squared errors are 1 and 9, with the mean 5. The parts are [[b:1]] and $(12-10)^2=$ [[a:4]].
>
> A model can be bad in **two ways**, and the two are **added**.

> [check 7]
> The bias is 3 and the variance is 4. There is no noise. What is the mean squared error?
> (a) 7  (b) 13  (c) 25  (d) 5

> [twin 7]
> The bias is −2, the variance is 5, and the noise has the variance 1. What is the mean squared error on new measured values?
> (a) 10  (b) 4  (c) 8  (d) 6
> Answer: **(a)** $(-2)^2+5+1=10$.

> [check 8 msq]
> The true value is 8. Three training sets give 7, 7, 7 with model K, and 4, 12, 8 with model L. Which statements are true?
> (a) K has the bias 0  (b) K has the smaller variance  (c) L has the smaller squared error  (d) L has the bias 0

> [twin 8]
> The true value is 5. Three training sets give 5, 5, 8 with model K, and 3, 3, 3 with model L. Which statements are true?
> (a) L has the variance 0  (b) K has the bias −1  (c) K has the smaller squared error  (d) L has the bias 2
> Answer: **(a), (c)** K has the mean 6, so the bias 1, the variance 2 and the squared error 3. L has the bias −2 and the squared error 4.

#### Check answers · Learn here, work there

1. **(b)** The model has not seen these 200 mails in the training.
2. **(d)** N is almost perfect on the training set and very bad on the test set.
3. **(a)** Every distance is 0. This says nothing about new points.
4. **(c)** With few examples the chance details of each one count more.

### What the price buys

**Ridge regression** ==makes "squared errors plus $\lambda\,(w_1^2+w_2^2+\dots)$" as small as possible.== The second part is the regularizer: a price for large weights. The number $\lambda\ge0$ says how high the price is, and $\lambda=0$ means no price.

![A long arrow, and a short one that a spring pulls down.](assets/term-cues/ridge-penalty.jpg)

With one weight, and the model $\hat y=wx$, the best weight is $w=\frac{\sum xy}{\sum x^2+\lambda}$. A larger $\lambda$ makes it smaller.

> [see] Turn λ up
> | | $\lambda=0$ | medium | very large |
> | --- | --- | --- | --- |
> | weights | free | smaller | almost 0 |
> | lean | 0 or small | a little | large |
> | wobble | large | much less | almost 0 |
> <->
> **No price:** the weights follow every chance detail of the training set.
>
> **Very high price:** all training sets give almost the same model, but it is far off.
>
> **Between them** the sum of the two parts is smallest.

> [graph] price Squared bias and variance

The **L1 norm** is ==$|w_1|+|w_2|+\dots$: the sum of the absolute values.== A price on the L1 norm belongs to another method, the lasso. It often makes some weights exactly 0. The price on the squares only makes them small.

![Two bars, and two flat marks where bars are gone.](assets/term-cues/l1-norm.jpg)

> [check 9]
> $w=[3,\,-4]$. What is the sum of the absolute values?
> (a) −1  (b) 5  (c) 7  (d) 25

> [twin 9]
> $w=[-2,\,1,\,2]$. What is the sum of the squares?
> (a) 1  (b) 5  (c) 3  (d) 9
> Answer: **(d)** $4+1+4=9$.

> [check 10]
> $\sum xy=12$, $\sum x^2=4$ and $\lambda=2$. What is the best weight?
> (a) 3  (b) 2  (c) 6  (d) 1

> [twin 10]
> $\sum xy=30$, $\sum x^2=5$ and $\lambda=10$. What is the best weight?
> (a) 6  (b) 3  (c) 2  (d) 15
> Answer: **(c)** $\frac{30}{5+10}=2$.

> [check 11]
> You turn $\lambda$ up from 0. What happens to the squared error on the training set?
> (a) It always falls  (b) It becomes zero  (c) It changes its sign  (d) It never falls

> [twin 11]
> $\lambda$ becomes extremely large. What happens to the weights?
> (a) They all grow  (b) They come close to 0  (c) They change their signs  (d) They stay the same
> Answer: **(b)** The price is then the only thing that counts, and it is lowest at 0.

The **validation set** is ==a third part of the data that is used only to choose $\lambda$.== Train with several values of $\lambda$ and keep the one with the smallest error there. The training error cannot be used: it would always choose no price.

![A bar in three pieces; the short middle one is coloured.](assets/term-cues/validation-set.jpg)

> [check 12]
> The table shows the errors for four values of λ. Which λ do you take?
>
> | λ | 0 | 1 | 10 | 100 |
> | --- | --- | --- | --- | --- |
> | training | 1.0 | 1.6 | 3.1 | 7.5 |
> | validation | 6.1 | 4.2 | 4.9 | 8.0 |
>
> (a) 1  (b) 0  (c) 10  (d) 100

> [twin 12]
> The table shows the errors for four values of λ. Which λ do you take?
>
> | λ | 0.1 | 1 | 10 | 100 |
> | --- | --- | --- | --- | --- |
> | training | 0.8 | 1.5 | 2.9 | 3.6 |
> | validation | 5.0 | 4.4 | 3.7 | 3.9 |
>
> (a) 0.1  (b) 1  (c) 100  (d) 10
> Answer: **(d)** The smallest validation error is 3.7.

> [check 13]
> A training gives the weights $[0.5,\,0,\,0,\,2]$. On which size was the price most likely?
> (a) Sum of the squares  (b) Number of examples  (c) Sum of absolute values  (d) Mean of the errors

> [twin 13]
> The price is $\lambda\,(w_1^2+w_2^2)$. How does it pull at $w=[6,\,-6]$?
> (a) Both towards 0, equally strongly  (b) Only the 6 towards 0  (c) Only the −6 towards 0  (d) Neither of the two weights
> Answer: **(a)** The square does not see the sign: 6 and −6 cost the same.

#### Check answers · Lean and wobble

5. **(a)** The mean is 12, and $12-10=2$.
6. **(d)** The mean is 6, and both distances are 3, so the mean squared distance is 9.
7. **(b)** $3^2+4=13$.
8. **(b), (d)** K always gives 7, so its variance is 0 and its bias is −1. L has the mean 8, so its bias is 0. Its squared error $\frac{16+16+0}3$ is larger than 1.

## Practice

1. [NAT] The true value for an input is 12. Four training sets give the predictions 9, 11, 10 and 14. There is no noise. The squared bias plus the variance is ______ .
   Answer: 4.5
   Hint: The bias needs the mean of the predictions, the variance the distances from this mean.
   Solution: **Mean.** $\frac{9+11+10+14}4=11$. **Bias.** $11-12=-1$. **Variance.** The distances from 11 are $-2$, 0, $-1$ and 3: $\frac{4+0+1+9}4=3.5$. **Sum.**
   $$(-1)^2+3.5=\mathbf{4.5}.$$
   The mean of the squared errors 9, 1, 4 and 4 is the same number.
1b. [NAT] The true value for an input is 6. Four training sets give the predictions 8, 5, 8 and 7. There is no noise. The squared bias plus the variance is ______ .
   Answer: 2.5
   Solution: **Mean.** 7. **Bias.** 1. **Variance.** $\frac{1+4+1+0}4=1.5$. **Sum.** $1+1.5=\mathbf{2.5}$.
2. [NAT] A prediction $\hat y$ has the mean 6, and this is also the true value. Its variance is 12. Instead of $\hat y$ you use the shrunk prediction $s\hat y$ with a fixed number $s$. The mean squared error is smallest for $s=$ ______ .
   Answer: 0.75
   Hint: Write the bias and the variance of $s\hat y$ as functions of $s$. Then look for the lowest point of their sum.
   Solution: **Bias.** The mean is $6s$, so the bias is $6s-6$. **Variance.** A factor $s$ counts squared: $12s^2$. **Lowest point.** Set the slope of $36(1-s)^2+12s^2$ to 0:
   $$-72(1-s)+24s=0,\qquad s=\tfrac{72}{96}=\mathbf{0.75}.$$
   ![The squared bias falls to 0 at s = 1, the variance grows; their sum is lowest at 0.75.](assets/sol-shrink.png)
   **Compare.** The error is 9 there, and without shrinking it is 12.
2b. [NAT] A prediction $\hat y$ has the mean 4, and this is also the true value. Its variance is 16. You use $s\hat y$ with a fixed number $s$. The mean squared error is smallest for $s=$ ______ .
   Answer: 0.5
   Solution: **Parts.** $16(1-s)^2+16s^2$. **Lowest point.** $-32(1-s)+32s=0$, so $s=\mathbf{0.5}$.
3. [MCQ] For one input the true value is 10. The table shows, for four values of λ, the mean and the variance of the prediction. Which λ gives the smallest mean squared error?

   | λ | 0 | 1 | 5 | 20 |
   | --- | --- | --- | --- | --- |
   | mean | 10 | 9.5 | 8 | 4 |
   | variance | 9 | 4 | 1 | 0.1 |

   (A) 0
   (B) 5
   (C) 1
   (D) 20
   Answer: C
   Hint: Neither the best mean nor the smallest variance decides alone. Work out one number for each column.
   Solution: **One number for each λ.** Square the distance of the mean from 10 and add the variance:
   $$0+9=9,\qquad0.25+4=4.25,\qquad4+1=5,\qquad36+0.1=36.1.$$
   **Compare.** The smallest one belongs to $\lambda=1$. Answer **(C)**.
3b. [MCQ] For one input the true value is 6. The table shows, for four values of λ, the mean and the variance of the prediction. Which λ gives the smallest mean squared error?

   | λ | 0 | 2 | 10 | 50 |
   | --- | --- | --- | --- | --- |
   | mean | 6 | 5 | 4 | 1 |
   | variance | 8 | 4.5 | 0.5 | 0.1 |

   (A) 10
   (B) 2
   (C) 0
   (D) 50
   Answer: A
   Solution: **One number for each λ.** 8, $1+4.5=5.5$, $4+0.5=4.5$ and $25+0.1=25.1$. **Compare.** The smallest one is 4.5. Answer **(A)**.
4. [MSQ] A model with one weight has the loss $J(w)=(4-2w)^2+\lambda w^2$. Which statements are correct?
   (A) For $\lambda=0$ the best weight is 2
   (B) For $\lambda=4$ the best weight is 0.5
   (C) For $\lambda=4$ the best weight leaves $(4-2w)^2=4$
   (D) For some $\lambda>0$ the best weight is 0
   Answer: A, C
   Hint: Set the slope of $J$ to 0 and solve for $w$. The result is a fraction with λ in it.
   Solution: **Best weight.** The slope is $-4(4-2w)+2\lambda w$. It is 0 for
   $$w=\frac8{4+\lambda}.$$
   **(A)** $\frac84=2$: right. **(B)** $\frac88=1$: wrong. **(C)** With $w=1$ it is $(4-2)^2=4$: right. **(D)** The fraction gets small, but it is never 0: wrong. Answer **(A), (C)**.
4b. [MSQ] A model with one weight has the loss $J(w)=(6-3w)^2+\lambda w^2$. Which statements are correct?
   (A) For $\lambda=9$ the best weight is 1
   (B) For $\lambda=0$ the best weight is 3
   (C) For $\lambda=9$ the best weight leaves $(6-3w)^2=9$
   (D) A larger λ gives a best weight closer to 0
   Answer: A, C, D
   Solution: **Best weight.** $w=\frac{18}{9+\lambda}$. **(A)** $\frac{18}{18}=1$: right. **(B)** $\frac{18}9=2$: wrong. **(C)** $(6-3)^2=9$: right. **(D)** The bottom of the fraction grows: right. Answer **(A), (C), (D)**.

#### Check answers · What the price buys

9. **(c)** $3+4=7$. The sign does not count.
10. **(b)** $\frac{12}{4+2}=2$.
11. **(d)** Without a price the training already finds the smallest training error. The price can only move the weights away from there.
12. **(a)** The smallest validation error is 4.2. The smallest training error would choose no price.
13. **(c)** Exact zeros are typical for a price on the absolute values.
