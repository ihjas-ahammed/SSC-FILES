# How many spreads above the mean?

## Previous-year question

Let the minimum, maximum, mean and standard deviation values for the attribute income of data scientists be ₹46000, ₹170000, ₹96000, and ₹21000, respectively. The z-score normalized income value of ₹106000 is closest to which **ONE** of the following options?

- (A) 0.217
- (B) 0.476
- (C) 0.623
- (D) 2.304

## Reading

### The centre and the spread of an attribute

A data set describes many objects, for example many customers. Each object has values for a list of properties. A **numeric attribute** is a property whose values are numbers that we can add and compare, such as *income*, *age* or *height*. We write the $n$ observed values of an attribute $A$ as $v_1,v_2,\dots,v_n$.

![A row of five wooden rods of different lengths standing side by side on one shelf, each rod one person's value of the same property.](assets/term-cues/numeric-attribute.jpg)

> [check 1]
> Which property is a numeric attribute of a customer?
> (a) city  (b) monthly spend in rupees  (c) favourite colour  (d) customer name

The **mean** of the values is their sum divided by their count. It is the balance point of the values.

$$\bar A=\frac{v_1+v_2+\dots+v_n}{n}=\frac{1}{n}\sum_{i=1}^{n}v_i. \tag{1}$$

The bar over $A$ means "the mean of $A$". For the values 2, 4, 4, 4, 5, 5, 7, 9 the sum is 40 and the count is 8, so $\bar A=40/8=5$.

![A see-saw plank carries weights at different places, and it balances on a single pivot placed under the middle of the weights.](assets/term-cues/mean.jpg)

> [check 2]
> The values are 3, 7, 8, 10, 12. What is their mean?
> (a) 7  (b) 8  (c) 9  (d) 40

The **minimum** and the **maximum** are the smallest and the largest values. The **range** is $\max-\min$. For 2, 4, 4, 4, 5, 5, 7, 9 the minimum is 2, the maximum is 9 and the range is 7.

![A row of rods of different lengths with the shortest rod and the tallest rod lifted out at the two ends of the row.](assets/term-cues/range.jpg)

> [check 3]
> The values are 15, 4, 22, 9. What is the range?
> (a) 4  (b) 13  (c) 18  (d) 22

The **deviation** of a value $v_i$ is $v_i-\bar A$: how far the value is from the mean. Always subtract in this order, value minus mean. !!A value above the mean has a positive deviation; a value below the mean has a negative deviation.!! For the mean 5, the value 9 has the deviation $9-5=+4$ and the value 2 has the deviation $2-5=-3$.

![A horizontal line with a centre post; one arrow reaches right from the post to a ball, and one shorter arrow reaches left from the post to another ball.](assets/term-cues/deviation.jpg)

> [check 4]
> The mean of an attribute is 50. What is the deviation of the value 38?
> (a) 12  (b) $-12$  (c) 88  (d) 0.76

The deviations of a data set always add up to zero, because the mean is the balance point. So we cannot use their plain sum to measure spread. We square each deviation first, so that every term is positive.

The **variance** of the values is the mean of the squared deviations:

$$\sigma^{2}=\frac{1}{n}\sum_{i=1}^{n}(v_i-\bar A)^{2}. \tag{2}$$

The **standard deviation** $\sigma_A$ (Greek letter sigma) is the square root of the variance. It has the same units as the values: if *income* is in rupees, $\sigma_A$ is in rupees too. A small $\sigma_A$ means the values stay close to the mean; a large $\sigma_A$ means they spread out.

> [look] Standard deviation of 2, 4, 4, 4, 5, 5, 7, 9
> $$\begin{aligned}\bar A&=40/8=5 &&\text{equation (1)}\\ v_i-\bar A&=-3,-1,-1,-1,0,0,2,4 &&\text{value minus mean}\\ (v_i-\bar A)^{2}&=9,1,1,1,0,0,4,16 &&\text{square each one}\\ \sigma^{2}&=32/8=4 &&\text{mean of the squares}\\ \sigma_A&=\sqrt4=2 &&\text{square root}\end{aligned}$$

![Two rows of balls around a centre post: in the first row the balls sit close to the post, in the second row the same number of balls spread far out to both sides.](assets/term-cues/standard-deviation.jpg)

> [check 5]
> The values are 1, 3, 5, 7. Their mean is 4. What is their standard deviation?
> (a) 2  (b) $\sqrt5$  (c) 5  (d) 16

> [check 6]
> The values of *weight* are in kilograms. In which unit is the standard deviation of *weight*?
> (a) kilograms  (b) square kilograms  (c) it has no unit  (d) percent

An **outlier** is a value that is very far from most of the other values. One outlier can move the minimum or the maximum a long way.

![A tight group of small balls on a line, and one ball far away at the right end of the line.](assets/term-cues/outlier.jpg)

> [check 7]
> The ages in a class are 19, 20, 20, 21, 22 and 64. Which value is an outlier?
> (a) 19  (b) 21  (c) 22  (d) 64

### Why we normalize, and the min-max method

The unit of measurement can change the result of an analysis. Height in centimetres has numbers about 100 times larger than height in metres. A method that adds or compares distances then gives height a much larger effect, or "weight", than an attribute with small numbers.

![A see-saw with a huge crate on one end and a small pebble on the other is pushed down on the crate side; beside it the same see-saw balances after both loads are reduced to two equal-size blocks.](assets/teach-outweigh.jpg)

**Normalization** changes the values of an attribute so that they fall in a small, common range such as $[0,1]$ or $[-1,1]$. Then every attribute has about the same effect, whatever its unit. Normalization helps methods that use distances, such as nearest-neighbour classification and clustering. The words *normalize* and *standardize* mean the same thing here.

![Three ropes of very different lengths are each folded and cut to fit into the same small box, so all three now fit side by side.](assets/term-cues/normalization.jpg)

> [check 8]
> Why do we normalize *income* (in rupees) and *number of children* before we compute distances between customers?
> (a) to make the incomes larger  (b) so that income does not outweigh the other attribute only because its numbers are large  (c) to remove outliers  (d) to sort the customers

**Min-max normalization** sends the minimum of $A$ to the new minimum, the maximum of $A$ to the new maximum, and every other value to the same relative place in between.

![A long ruler is laid against a short ruler; the left ends meet, the right ends meet, and a mark half-way along the long ruler lines up with the half-way mark of the short ruler.](assets/term-cues/min-max-normalization.jpg)

> [check 9]
> The scores of a test go from 20 to 70. With min-max normalization to $[0,1]$, what is the new value of the score 45?
> (a) 0.25  (b) 0.5  (c) 0.64  (d) 0.9

As a formula:

$$v'_i=\frac{v_i-\min_A}{\max_A-\min_A}\,(\text{new}\max_A-\text{new}\min_A)+\text{new}\min_A. \tag{3}$$

Here $v'_i$ (read "v-i prime") is the new value. For the new range $[0,1]$ the formula is shorter. It gives the fraction of the way from the minimum to the maximum:

$$v'_i=\frac{v_i-\min_A}{\max_A-\min_A}.$$

> [see] Min-max to [0, 1] for 2, 4, 5, 9
> | value $v$ | $v-\min$ | $\div(\max-\min)$ | new value $v'$ |
> | --- | --- | --- | --- |
> | 2 | 0 | $0/7$ | 0 |
> | 4 | 2 | $2/7$ | 0.286 |
> | 5 | 3 | $3/7$ | 0.429 |
> | 9 | 7 | $7/7$ | 1 |
>
> The minimum 2 goes to 0, the maximum 9 goes to 1, and 5 is $3/7$ of the way from 2 to 9.


> [check 10]
> With min-max normalization to $[0,1]$ for the same scores (minimum 20, maximum 70), a new student scores 80. What is the new value?
> (a) 1  (b) 1.2  (c) 0.8  (d) 0

!!Min-max normalization depends on the minimum and the maximum.!! A future value outside the old range gives a new value outside $[0,1]$ (an "out-of-bounds" result), and one outlier squeezes all the other values together. The next method avoids both problems.

**Normalization by decimal scaling** moves the decimal point. It divides each value by $10^{j}$, where $j$ is the smallest whole number such that every new value has absolute value less than 1.

![A long number strip slides to the left past a fixed dot, so that the whole strip now sits just right of the dot.](assets/term-cues/decimal-scaling.jpg)

> [check 11]
> The values of an attribute go from $-480$ to $735$. What is $j$ for decimal scaling, and what is the new value of 735?
> (a) $j=2$, 7.35  (b) $j=3$, 0.735  (c) $j=4$, 0.0735  (d) $j=3$, 0.480

As a formula:

$$v'_i=\frac{v_i}{10^{j}}. \tag{4}$$



#### Check answers · The centre and the spread of an attribute

1. **(b)** Spend is a number that we can add and compare. A city or a colour is a name.
2. **(b)** $(3+7+8+10+12)/5=40/5=8$.
3. **(c)** $22-4=18$.
4. **(b)** Value minus mean: $38-50=-12$. The value is below the mean.
5. **(b)** Deviations $-3,-1,1,3$; squares $9,1,1,9$; variance $20/4=5$; $\sigma=\sqrt5$.
6. **(a)** $\sigma$ is the square root of a mean of squared kilograms, so it is in kilograms.
7. **(d)** 64 is far from the group 19–22.

### z-score normalization

**z-score normalization** (also called *zero-mean normalization*) measures a value in standard deviations from the mean:

$$v'_i=\frac{v_i-\bar A}{\sigma_A}. \tag{5}$$

Here $\bar A$ is the mean and $\sigma_A$ is the standard deviation of the attribute $A$. The new value is called the **z-score** of $v_i$. The method uses only the mean and the standard deviation. It does not use the minimum or the maximum, so we can use it when the real minimum and maximum are not known, or when outliers would spoil min-max normalization.

![A tape measure starts at a post in the middle; equal stretches of tape to the right and to the left are each one same length, and a ball sits one and a half stretches to the right.](assets/term-cues/z-score.jpg)

> [check 12]
> A value of an attribute has the z-score 2. What does this tell us?
> (a) the value is 2 more than the mean  (b) the value is 2 standard deviations above the mean  (c) the value is twice the mean  (d) the value is 2% above the mean

==The z-score is made in two steps: shift, then scale.==

> [look] Two steps make a z-score
> $$\begin{aligned}\text{step 1: shift}\quad&d=v-\bar A &&\text{distance from the mean}\\ \text{step 2: scale}\quad&z=d/\sigma_A &&\text{count it in }\sigma\text{'s}\\ \text{so}\quad&z=(v-\bar A)/\sigma_A &&\text{equation (5)}\end{aligned}$$

![A number line in rupees is moved so that the mean sits at 0, then stretched so that one standard deviation is one unit long.](assets/look-shift-scale.png)

> [see] Exam marks: mean 60, standard deviation 8
> | mark $v$ | shift: $v-60$ | scale: $\div 8$ | z-score |
> | --- | --- | --- | --- |
> | 72 | 12 | $12/8$ | 1.5 |
> | 60 | 0 | $0/8$ | 0 |
> | 48 | $-12$ | $-12/8$ | $-1.5$ |
>
> The mark 72 is one and a half standard deviations above the mean. The mean itself has the z-score 0. The mark 48 is just as far below the mean, so its z-score is negative.

So the z-score answers one question: ==how many standard deviations is the value above (+) or below (−) the mean?== Read the sign from the order "value minus mean".

![The marks of a class on a number line, with tick marks at the mean and at one standard deviation on each side.](assets/setup-marks-line.png)

The picture shows a test with the mean 50 and the standard deviation 10.

> [check 13]
> For this test (mean 50, standard deviation 10), what is the z-score of the mark 65?
> (a) 0.65  (b) 1.5  (c) 15  (d) $-1.5$

> [check 14]
> For this test (mean 50, standard deviation 10), which mark has the z-score $-2$?
> (a) 30  (b) 48  (c) 70  (d) 52

> [check 15]
> For this test (mean 50, standard deviation 10), a student has the z-score 0. What was the mark?
> (a) 0  (b) 10  (c) 50  (d) 60

When a question gives more numbers than the formula needs, pick only the ones the formula uses. ==Equation (5) needs three numbers: the value, the mean and the standard deviation.==

> [check 16]
> For the attribute *rent*: minimum ₹4000, maximum ₹52000, mean ₹18000, standard deviation ₹6000. Which numbers do we need for the z-score of ₹27000?
> (a) minimum and maximum  (b) mean and standard deviation  (c) minimum and mean  (d) all four

> [check 17]
> For the same *rent* data (mean ₹18000, standard deviation ₹6000), what is the z-score of ₹27000?
> (a) 0.5  (b) 1.5  (c) 4.5  (d) 0.19

![Two measuring tapes with different scales lie side by side, both starting at the same centre post; a ball stands at the same stretch-count on both tapes.](assets/teach-common-ruler.jpg)

The z-score has no unit: we divide rupees by rupees. So a change of unit does not change it. If every value is multiplied by 100 (rupees to paise), the deviation and $\sigma_A$ both grow 100 times, and the ratio stays the same.

> [look] z-scores of a whole attribute have mean 0 and standard deviation 1
> $$\begin{aligned}\text{mean of }z&=\tfrac{1}{\sigma_A}\,\text{mean of }(v_i-\bar A) &&\text{divide by a constant}\\ &=\tfrac{1}{\sigma_A}\cdot0=0 &&\text{deviations add to 0}\\ \text{variance of }z&=\tfrac{1}{n}\textstyle\sum z_i^{2}=\tfrac{1}{\sigma_A^{2}}\cdot\tfrac{1}{n}\sum(v_i-\bar A)^{2} &&\text{mean of }z\text{ is }0\\ &=\sigma_A^{2}/\sigma_A^{2}=1 &&\text{equation (2)}\end{aligned}$$

> [check 18]
> We change the heights of a class from metres to centimetres and compute the z-scores again. What happens to each z-score?
> (a) it is 100 times larger  (b) it stays the same  (c) it is 100 times smaller  (d) it becomes 0

> [check 19]
> We compute the z-score of every value of an attribute. What is the mean of these z-scores?
> (a) 0  (b) 1  (c) $\bar A$  (d) $\sigma_A$

> [card] The three normalization methods
> 1. **Min-max:** $v'=\dfrac{v-\min}{\max-\min}(\text{new}\max-\text{new}\min)+\text{new}\min$. Uses the minimum and the maximum. Gives the new range exactly; a new value outside the old range goes out of bounds.
> 2. **z-score:** $v'=\dfrac{v-\bar A}{\sigma_A}$. Uses the mean and the standard deviation. Counts standard deviations above (+) or below (−) the mean; no unit.
> 3. **Decimal scaling:** $v'=v/10^{j}$, with the smallest $j$ that makes every $|v'|<1$. Uses the largest absolute value.

#### Check answers · Why we normalize, and the min-max method

8. **(b)** Normalization gives the attributes about the same effect, whatever the size of their numbers.
9. **(b)** $(45-20)/(70-20)=25/50=0.5$.
10. **(b)** $(80-20)/50=1.2$: out of bounds, because 80 is above the old maximum.
11. **(b)** The largest absolute value is 735, so $j=3$ gives $735/1000=0.735<1$; $j=2$ gives 7.35, which is too large.

## Practice

1. The values of an attribute are **200, 300, 400, 600, 1000**.
   a) Normalize each value by min-max normalization to $[0,1]$.
   b) The mean is 500 and the standard deviation is $\sqrt{80000}\approx282.8$. Find the z-score of each value.
   c) Normalize each value by decimal scaling.
2. The attribute *age* in a data set has the minimum 13, the maximum 70, the mean 29.96 and the standard deviation 12.94 years. Transform the age **35**:
   a) by min-max normalization to $[0.0,1.0]$;
   b) by z-score normalization;
   c) by decimal scaling.
   d) Which method would you prefer for these ages? Give one reason.
3. Asha is **172 cm** tall and weighs **70 kg**. In her class the height has the mean 160 cm and the standard deviation 6 cm. The weight has the mean 55 kg and the standard deviation 10 kg.
   a) Find the z-score of her height and of her weight.
   b) Is she more unusual in height or in weight? Use the z-scores.
   c) We write all heights in metres and do the work again. Does the z-score of her height change? Say why.
4. For an attribute with the mean **80** and the standard deviation **12**:
   a) Which value has the z-score $-1.5$?
   b) Which value has the z-score 0?
   c) We compute the z-scores of all the values. What are the mean and the standard deviation of these z-scores?

#### Check answers · z-score normalization

12. **(b)** A z-score counts standard deviations from the mean; the sign + means above.
13. **(b)** $(65-50)/10=1.5$.
14. **(a)** $50+(-2)(10)=30$.
15. **(c)** A z-score of 0 means a deviation of 0: the value is the mean.
16. **(b)** Equation (5) uses only the mean and the standard deviation (with the value itself).
17. **(b)** $(27000-18000)/6000=9000/6000=1.5$.
18. **(b)** The deviation and $\sigma$ both grow 100 times; their ratio does not change.
19. **(a)** The deviations add to 0, so the z-scores add to 0.
