# Indicators and covariance

## Previous-year question

Two fair coins are tossed independently. $X$ is a random variable that takes a value of $1$ if both tosses are heads and $0$ otherwise. $Y$ is a random variable that takes a value of $1$ if at least one of the tosses is heads and $0$ otherwise.

The value of the covariance of $X$ and $Y$ is ______ (rounded off to **three** decimal places).

## Reading

### Turn an event into a number

![Visual example of random variable](assets/term-cues/random-variable.png) A **random variable** assigns a numerical value to each outcome of an experiment.

![An even die face switches the indicator on and an odd die face switches it off](assets/term-cues/indicator.png) An **indicator** $I_A$ for an event $A$ equals $1$ when $A$ occurs and $0$ otherwise.

For example, for a fair six-sided die, the indicator of an even result is one on $\{2,4,6\}$.

![One empty stack and three stacks of four blocks average to a stack of three](assets/term-cues/expectation.png) The **expectation** $\mathbb E[Z]$ of a discrete random variable $Z$ is the average of its possible values, weighted by their probabilities. Writing $p(z)=P(Z=z)$ gives

$$
\mathbb E[Z]=\sum_z z\,p(z).
$$

The symbol $\sum_z$ means add one contribution for each possible value $z$. For an indicator, the contribution from value zero vanishes, so $\mathbb E[I_A]=P(A)$. The product $I_AI_B$ equals one exactly when both events occur, so its expectation is $P(A\cap B)$.

### Carry both indicators on the same row

**Worked example.** Roll a fair six-sided die. Let $A$ be “result is even” and $B$ be “result is at least four”. The table gives the indicator values and their product for each outcome.

| Roll | $I_A$ | $I_B$ | $I_AI_B$ |
| ---: | :---: | :---: | :---: |
| 1 | 0 | 0 | 0 |
| 2 | 1 | 0 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | 1 | 1 | 1 |
| 5 | 0 | 1 | 0 |
| 6 | 1 | 1 | 1 |

Each row has probability $1/6$. Thus $\mathbb E[I_A]=1/2$, $\mathbb E[I_B]=1/2$, and $\mathbb E[I_AI_B]=1/3$.

### Subtract the product of the means

For variables $X,Y$, covariance averages the product of their deviations from their means. A deviation is a value minus its mean. Expanding that product and using linearity of the weighted average gives

$$
\operatorname{Cov}(X,Y)=\mathbb E[XY]-\mathbb E[X]\mathbb E[Y].
$$

For the die example, this is $1/3-1/4=1/12$. Independent variables have $\mathbb E[XY]=\mathbb E[X]\mathbb E[Y]$, so their covariance is zero. Indicators computed from the same experiment can be dependent. For example, whenever $A$ is contained in $B$, written $A\subseteq B$, every occurrence of $A$ already counts as an occurrence of $B$.

![A smaller event nested inside a larger event](assets/nested-events.jpg)

In the diagram, every outcome in the filled region also belongs to the larger outlined region. Their intersection is the smaller event.

## Practice

- On one fair die, let $X$ indicate “odd” and $Y$ indicate “even”. Compute $\mathbb E[X]$, $\mathbb E[Y]$, $\mathbb E[XY]$, and $\operatorname{Cov}(X,Y)$.
- For an event $A$ with $P(A)=p$, compute $\operatorname{Cov}(I_A,I_A)$. Use the possible values of $I_A^2$.
- Let $X$ indicate heads on the first of two independent fair tosses, and let $Y$ indicate heads on the second. Compute their covariance from the four outcomes.
- Suppose $A\subseteq B$, with $P(A)=0.2$ and $P(B)=0.6$. Compute the covariance of their indicators.
