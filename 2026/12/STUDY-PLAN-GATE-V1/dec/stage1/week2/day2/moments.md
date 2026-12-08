# Finding a and b from three averages

## Previous-year question

Let $X=aZ+b$, where $Z$ is a standard normal random variable, and $a$, $b$ are two unknown constants. It is given that

$$E[X]=1,\qquad E[(X-E[X])Z]=-2,\qquad E[(X-E[X])^2]=4,$$

where $E[X]$ denotes the expectation of random variable $X$. The values of $a$, $b$ are:

- (A) $a=-2,\ b=1$
- (B) $a=2,\ b=-1$
- (C) $a=-2,\ b=-1$
- (D) $a=1,\ b=1$

## Reading

### Random variables and weighted averages

A **random variable** is a quantity whose value depends on the outcome of a random experiment. Its distribution $p(x)$ tells how likely each value is. A discrete variable has separate values with probabilities. A continuous variable has a density, and areas under the density give probabilities.

![A die points to a value on a number line.](assets/term-cues/random-variable.jpg)

The **expectation** of a function $f(x)$ is its average value, weighted by the probabilities:

$$\begin{gathered}E[f]=\sum_x p(x)\,f(x)\quad\text{(discrete)},\\ E[f]=\int p(x)\,f(x)\,dx\quad\text{(continuous)}.\end{gathered}$$

The mean of $X$ is $E[X]$, the expectation with $f(x)=x$.

![A beam balances on its pivot under weights of different sizes.](assets/term-cues/expectation.jpg)

==Example.== Let $Z$ take the values $-1$ and $+1$, each with probability $\tfrac12$. Then $E[Z]=\tfrac12(-1)+\tfrac12(1)=0$. Also $E[Z^2]=\tfrac12(1)+\tfrac12(1)=1$.

Expectation is linear. For constants $a$ and $b$, ==$E[aX+b]=a\,E[X]+b$==. The reason: the sum or the integral splits into $a\sum p(x)\,x+b\sum p(x)$, and $\sum p(x)=1$.

### Spread and joint movement

The **variance** of $X$ measures the spread of $X$ about its mean:

![Beads spread out on both sides of a centre marker.](assets/term-cues/variance.jpg)

$$\operatorname{var}[X]=E\big[(X-E[X])^2\big]=E[X^2]-E[X]^2 .$$

The **standard deviation** is $\sigma=\sqrt{\operatorname{var}[X]}$. It has the same units as $X$.

![A bracket marks one standard deviation from the centre of a hill.](assets/term-cues/standard-deviation.jpg)

The **covariance** of two random variables $X$ and $Y$ shows how they vary together:

$$\begin{aligned}\operatorname{cov}[X,Y]&=E\big[(X-E[X])(Y-E[Y])\big]\\&=E[XY]-E[X]E[Y].\end{aligned}$$

A positive covariance means that large $X$ values come with large $Y$ values. A negative covariance means that large $X$ values come with small $Y$ values.

![Beads rise together from lower left to upper right.](assets/term-cues/covariance.jpg)

==Read the exam expression.== If $E[Z]=0$, then $E[(X-E[X])Z]=\operatorname{cov}[X,Z]$. The reason: $\operatorname{cov}[X,Z]=E[(X-E[X])Z]-E[Z]\,E[X-E[X]]$, and the second term is zero. Also $E[(X-E[X])^2]=\operatorname{var}[X]$.

### The standard normal variable

The **Gaussian distribution**, or normal distribution, has the density

$$\mathcal{N}(x\mid\mu,\sigma^2)=\frac{1}{(2\pi\sigma^2)^{1/2}}\exp\!\left(-\frac{(x-\mu)^2}{2\sigma^2}\right).$$

Its mean is $\mu$ and its variance is $\sigma^2$. The curve is a symmetric bell with its peak at $\mu$.

![A smooth symmetric bell-shaped hill.](assets/term-cues/gaussian.jpg)

A **standard normal** variable $Z$ has $\mu=0$ and $\sigma^2=1$. Thus $E[Z]=0$ and $\operatorname{var}[Z]=1$. From $\operatorname{var}[Z]=E[Z^2]-E[Z]^2$, also $E[Z^2]=1$.

![A bell centred on zero, with equal marks to its left and right.](assets/term-cues/standard-normal.jpg)

![A bell-shaped hill over a ruler, with a centre post at 0 and two posts at −1 and +1.](assets/teach-bell.jpg)

The posts at $-1$ and $+1$ lie one standard deviation from the centre of $Z$. The bell bends down between them and bends up outside them. The next section shows that $X=aZ+b$ moves the centre to $b$ and the posts to $b-|a|$ and $b+|a|$.

### Push the rules through $X=aZ+b$

The map $Z\mapsto aZ+b$ is an **affine transformation**. It multiplies by the constant $a$ and then adds the constant $b$. It stretches the values by $|a|$, reverses their order if $a<0$, and shifts them by $b$.

![Points on one ruler map to points spread wider and shifted on a second ruler.](assets/term-cues/affine-transformation.jpg)

Let $X=aZ+b$. Use linearity for each step.

1. **Mean.** $E[X]=a\,E[Z]+b$.
2. **Deviation.** $X-E[X]=aZ+b-aE[Z]-b=a\,(Z-E[Z])$.
3. **Variance.** $\operatorname{var}[X]=E\big[a^2(Z-E[Z])^2\big]=a^2\operatorname{var}[Z]$.
4. **Covariance.** $\operatorname{cov}[X,Z]=E\big[a(Z-E[Z])(Z-E[Z])\big]=a\operatorname{var}[Z]$.

For a standard normal $Z$, these give ==$E[X]=b$, $\operatorname{var}[X]=a^2$ and $\operatorname{cov}[X,Z]=a$==.

### Worked example: what the sign of a changes

![Left: points on a rising line. Right: points on a falling line of the same steepness.](assets/teach-sign.jpg)

Use the two-value $Z$ from the first example, with $E[Z]=0$ and $\operatorname{var}[Z]=1$. Compare $X=3Z+2$ with $X=-3Z+2$.

| $Z$ | Probability | $3Z+2$ | $-3Z+2$ |
| --- | --- | --- | --- |
| $-1$ | $1/2$ | $-1$ | $5$ |
| $+1$ | $1/2$ | $5$ | $-1$ |

Both variables have the mean $2$. Both have the deviations $\pm3$, so both have the variance $9$. The covariances are different. For $X=3Z+2$, $E[(X-2)Z]=\tfrac12(-3)(-1)+\tfrac12(3)(1)=3$. For $X=-3Z+2$, the same calculation gives $-3$.

==The variance fixes only $|a|$. The covariance fixes the sign of $a$.==

==Method.== Read $b$ from the mean, since $E[Z]=0$. Read $a$ from the covariance, since $\operatorname{var}[Z]=1$. Then use the variance as a check: $a^2$ must equal the given variance.

!!Check.!! The variance alone gives two values of $a$. Do not stop at $a^2$.

## Practice

1. $Z$ is a standard normal variable and $X=4Z-3$. Find $E[X]$, $\operatorname{var}[X]$ and $\operatorname{cov}[X,Z]$.
2. $X=aZ+b$, where $Z$ is a standard normal variable. It is given that $E[X]=5$, $E[(X-E[X])^2]=9$ and $E[(X-E[X])Z]=3$. Find $a$ and $b$.
3. $Z$ takes the values $-2$, $0$ and $2$ with the probabilities $\tfrac14$, $\tfrac12$ and $\tfrac14$. Find $E[Z]$ and $\operatorname{var}[Z]$. For $X=-Z+1$, find $E[X]$, $\operatorname{var}[X]$ and $\operatorname{cov}[X,Z]$.
4. $X=aZ+b$, where $Z$ is a standard normal variable, $E[X]=0$ and $\operatorname{var}[X]=16$. List both pairs $(a,b)$ that fit these two facts. Which pair also gives $E[(X-E[X])Z]=-4$?
