# From frequencies to an average

## Previous-year question

The number of patients per shift ($X$) consulting Dr. Gita in her past 100 shifts is shown in the figure. If the amount she earns is ₹ $1000(X-0.2)$, what is the average amount (in ₹) she has earned per shift in the past 100 shifts?

Note: The figure shown is representative.

![Number of shifts at each patient count. The counts for 5, 6, 7 and 8 patients are 20, 40, 30 and 10 respectively.](assets/gate-2025-q10-chart.jpg)

- (A) 6,100
- (B) 6,300
- (C) 6,000
- (D) 6,500

## Reading

### Read a frequency chart

![Visual example of observation](assets/term-cues/observation.png) An **observation** is one recorded value.

![Visual example of frequency](assets/term-cues/frequency.png) Its **frequency** is the number of times that value occurs in the data.

In a vertical frequency chart for distinct values, the horizontal axis gives the values and the vertical axis gives their counts. Read each bar height against the labelled scale. If there are $f$ observations at a value $v$, that value contributes $fv$ to the total of the observations.

### Weight each value by how often it occurs

![Stacks of two, four, and six blocks redistributed into three stacks of four](assets/term-cues/arithmetic-mean.png) The **arithmetic mean** is the total of the observations divided by their number. If the distinct values are $v_1,\ldots,v_k$ and their frequencies are $f_1,\ldots,f_k$, the total observation count is $n=\sum_i f_i$. The mean is

$$
\bar x=\frac{\sum_i f_i v_i}{n}.
$$

![Visual example of relative frequency](assets/term-cues/relative-frequency.png) Here $i$ runs over the distinct values. The fraction $f_i/n$ is the **relative frequency** of $v_i$. It is the weight given to that value. These fractions sum to 1.

**Worked example.** The ages of 54 orchestra members had these frequencies.

| Age in years | 15 | 16 | 17 | 18 | 19 | 20 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Frequency | 2 | 5 | 11 | 9 | 14 | 13 |

Multiplying each age by its frequency gives a total of $985$ years. Dividing by $54$ gives an average of about $18.24$ years.

### Average after a change of scale

![Two number lines show one mapping to five and three mapping to nine](assets/term-cues/affine-transformation.png) An **affine transformation** sends every value $x$ to $ax+b$ using the same fixed multiplier $a$ and offset $b$. Let $y_i=ax_i+b$ for each observation. Distributing the sum across terms shows that

$$
\bar y=a\bar x+b.
$$

The common offset is added $n$ times in the total, then divided by $n$. In an earnings problem, apply the pay rule either to each value before weighting or once to the overall mean. Both methods give the same mean when the pay rule is affine.

**Worked example.** A machine runs for 2 hours on one day, 3 hours on two days, and 5 hours on one day. Its mean running time is $(2+2\cdot3+5)/4=3.25$ hours. If daily cost is $12x+8$ units for $x$ hours, the mean daily cost is $12(3.25)+8=47$ units.

## Practice

- Travel times of 10, 15, and 20 minutes occur on 2, 5, and 3 days. Find the number of days, total travel time, and mean.
- Convert that mean to seconds. Check by converting each distinct observation to seconds before weighting.
- Daily output is 30 units on two days, 40 on five days, and 50 on three days. Revenue equals $6x-20$ monetary units for $x$ units produced. Find the mean daily revenue.
- For the machine example, suppose daily cost is $x^2$ units. Compare the average daily cost with the square of the average running time.
