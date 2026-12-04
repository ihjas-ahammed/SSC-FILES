# Day 1 · Data mining · GATE DA 2024 Q.34

## Previous-year question

The sample average of $50$ data points is $40$. The updated sample average after including a new data point taking the value of $142$ is ______.

## Reading

For $n>0$ observations $x_1,\ldots,x_n$, the arithmetic mean is

$$
\bar x_n=\frac{1}{n}\sum_{i=1}^n x_i.
$$

Each observation contributes equally, including repeated values. Multiplying $\bar x_n$ by $n$ recovers the total. Thus the count and mean are sufficient to compute the new mean when an observation arrives.

**Example.** The salaries in thousands of dollars are $30,36,47,50,52,52,56,60,63,70,70,110$. Their sum is $696$, so the mean is $696/12=58$ thousand dollars. The mean of the first $11$ salaries is $586/11\approx 53.27$. Adding the final salary of $110$ thousand dollars moves the mean upward to $58$ thousand dollars.

### Mean, median, and the shape of the data

The **median** is the middle value in an ordered data set. If the number of observations is even, the usual numerical convention is to average the two middle values. The **mode** is the value that occurs most frequently. For the three values $2,2,8$, the median and mode are both $2$, while the mean is $4$.

A symmetric distribution has matching shapes on either side of its center. A skewed distribution stretches farther to one side. The stretch toward the smaller or larger values is its **tail**. Extreme values affect the mean through the total. In a fixed sample of size $n$, replacing one observation $x$ by $z$ shifts the mean by $(z-x)/n$. Appending an observation changes both the total and the count. The right-hand tail in the middle panel below illustrates how high values can pull the mean above the median.

![Comparison of the location of the mean, median and mode for symmetric and skewed distributions](assets/han-fig-2-1.png)

### Computing the sample mean

To begin, suppose that we have a data set consisting of the $n$ numerical values $x_1,x_2,\ldots,x_n$. The sample mean is the arithmetic average of these values.

**Definition.** The sample mean, designated by $\bar x$, is defined by

$$
\bar x=\sum_{i=1}^n x_i/n.
$$

The computation of the sample mean can often be simplified by noting that if for constants $a$ and $b$

$$
y_i=ax_i+b,\qquad i=1,\ldots,n,
$$

then the sample mean of the data set $y_1,\ldots,y_n$ is

$$
\bar y=\sum_{i=1}^n (ax_i+b)/n
=\sum_{i=1}^n ax_i/n+\sum_{i=1}^n b/n=a\bar x+b.
$$

**Example.** The winning scores in the U.S. Masters golf tournament in the years from 2004 to 2013 were as follows:

$$
280,\ 278,\ 272,\ 276,\ 281,\ 279,\ 276,\ 281,\ 289,\ 280
$$

Find the sample mean of these scores.

**Solution.** Rather than directly adding these values, it is easier to first subtract 280 from each one to obtain the new values $y_i=x_i-280$:

$$
0,\ -2,\ -8,\ -4,\ 1,\ -1,\ -4,\ 1,\ 9,\ 0
$$

Because the arithmetic average of the transformed data set is $\bar y=-8/10$ it follows that $\bar x=\bar y+280=279.2$.

### Mean from a frequency table

Sometimes we want to determine the sample mean of a data set that is presented in a frequency table listing the $k$ distinct values $v_1,\ldots,v_k$ having corresponding frequencies $f_1,\ldots,f_k$. Since such a data set consists of $n=\sum_{i=1}^k f_i$ observations, with the value $v_i$ appearing $f_i$ times, for each $i=1,\ldots,k$, it follows that the sample mean of these $n$ data values is

$$
\bar x=\sum_{i=1}^k v_i f_i/n.
$$

By writing the preceding as

$$
\bar x=\frac{f_1}{n}v_1+\frac{f_2}{n}v_2+\cdots+\frac{f_k}{n}v_k
$$

we see that the sample mean is a weighted average of the distinct values, where the weight given to the value $v_i$ is equal to the proportion of the $n$ data values that are equal to $v_i$, $i=1,\ldots,k$.

**Example.** The following is a frequency table giving the ages of members of a symphony orchestra for young adults.

| Age | Frequency |
| ---: | ---: |
| 15 | 2 |
| 16 | 5 |
| 17 | 11 |
| 18 | 9 |
| 19 | 14 |
| 20 | 13 |

Find the sample mean of the ages of the 54 members of the symphony.

**Solution.**

$$
\bar x=(15\cdot2+16\cdot5+17\cdot11+18\cdot9+19\cdot14+20\cdot13)/54\approx18.24.
$$

### Why the running mean carries an ML subscript

A **Gaussian**, or normal distribution, is a bell-shaped probability model. A parameter is a number that determines some aspect of the model. Its parameter $\mu$ specifies the center and its variance $\sigma^2$ measures how spread out values are around that center. After the data have been observed, the **likelihood function** compares parameter choices by how well they account for those fixed observations. Maximum likelihood chooses the parameter values that maximize this function. For observations drawn from the same Gaussian independently, so that one observation does not affect the distribution of the others, its maximum-likelihood estimate of the mean is the arithmetic sample mean. That explains the subscript $\mathrm{ML}$ below. The running-average calculation itself only requires the arithmetic mean.

### Sequential estimation

Sequential methods allow data points to be processed one at a time and then discarded and are important for on-line applications, and also where large data sets are involved so that batch processing of all data points at once is infeasible.

Consider the maximum likelihood estimator of the mean $\boldsymbol{\mu}_{\mathrm{ML}}$, which we will denote by $\boldsymbol{\mu}_{\mathrm{ML}}^{(N)}$ when it is based on $N$ observations. If we dissect out the contribution from the final data point $\mathbf{x}_N$, we obtain

$$
\begin{aligned}
\boldsymbol{\mu}_{\mathrm{ML}}^{(N)}
&=\frac{1}{N}\sum_{n=1}^N\mathbf{x}_n\\
&=\frac{1}{N}\mathbf{x}_N+\frac{1}{N}\sum_{n=1}^{N-1}\mathbf{x}_n\\
&=\frac{1}{N}\mathbf{x}_N+\frac{N-1}{N}\boldsymbol{\mu}_{\mathrm{ML}}^{(N-1)}\\
&=\boldsymbol{\mu}_{\mathrm{ML}}^{(N-1)}
+\frac{1}{N}\left(\mathbf{x}_N-\boldsymbol{\mu}_{\mathrm{ML}}^{(N-1)}\right).
\end{aligned}
$$

This result has a nice interpretation, as follows. After observing $N-1$ data points we have estimated $\boldsymbol{\mu}$ by $\boldsymbol{\mu}_{\mathrm{ML}}^{(N-1)}$. We now observe data point $\mathbf{x}_N$, and we obtain our revised estimate $\boldsymbol{\mu}_{\mathrm{ML}}^{(N)}$ by moving the old estimate a small amount, proportional to $1/N$, in the direction of the ‘error signal’ $(\mathbf{x}_N-\boldsymbol{\mu}_{\mathrm{ML}}^{(N-1)})$. Note that, as $N$ increases, so the contribution from successive data points gets smaller.

The sequential update gives the same answer as computing the mean in one batch because the two formulae are equivalent. In a sequential calculation, the superscript $(N)$ denotes the number of observations used, rather than an exponent. A **deviation** is the difference between an observation and a reference value. A squared deviation is that difference squared.

## Solve Q.34

The original total is $50(40)=2000$. The updated total is $2000+142=2142$, and the new count is $51$. The updated sample average is

$$
\frac{2142}{51}=\boxed{42}.
$$

The sequential update gives the same result directly, $40+(142-40)/51=42$.

## Practice

- Find the mean of the ages $13,15,16,16,19,20,20,21,22,22,25,25,25,25,30,33,33,35,35,35,35,36,40,45,46,52,70$.
- The first $99$ observations in a data set average $120$, and the last $99$ average $100$. Find the mean of all $198$ observations.
- Given average pay for workers in each of the $50$ U.S. states, explain how to compute the national mean and what additional data are needed.
- Start with the first observation and update the mean sequentially for $3,4,7,2,9,6$. Check the final result directly and derive the update formula.
- Give the condition on a new observation under which adding it increases the sample mean.
- Apply the same one-point update to the average squared deviation $q_N=N^{-1}\sum_{i=1}^N(x_i-\mu)^2$ about a known, fixed mean $\mu$. Express $q_N$ in terms of $q_{N-1}$, $x_N$ and $\mu$.
