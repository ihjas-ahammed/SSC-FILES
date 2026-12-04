# Day 1 · Machine learning · GATE DA 2024 Q.58

## Previous-year question

Consider two events $T$ and $S$. Let $\bar T$ denote the complement of the event $T$. The probability associated with different events are given as follows:

$$
P(\bar T)=0.6,\qquad P(S\mid T)=0.3,\qquad P(S\mid \bar T)=0.6
$$

Then, $P(T\mid S)$ is ______ (rounded off to two decimal places).

## Reading

### Outcomes, events, and conditioning

The **sample space** $\Omega$ is the set of all possible outcomes of an experiment. An **event** is a set of outcomes. The intersection $A\cap B$ is the event that both $A$ and $B$ occur. The union $A\cup B$ is the event that either occurs or both occur. The **complement** of $A$, written $A^c$ or $\bar A$, is the event that $A$ does not occur. Thus $P(A^c)=1-P(A)$.

Two events are **disjoint** if they have no outcome in common, so $A\cap B=\varnothing$. A **partition** is a collection of disjoint events whose union is the entire sample space. An event and its complement form a two-part partition.

Let $A$ and $B$ be two events with $P(B)>0$. The **conditional probability** of $A$ given $B$ is

$$
P(A\mid B)=\frac{P(A\cap B)}{P(B)}.
$$

The bar is read “given.” This divides the probability that both events occur by the probability of the event being given. **Joint probability** refers to both events occurring. A **discrete random variable** assigns a number to each outcome and takes separate values that can be listed, such as $0,1,2,\ldots$. A **marginal probability** concerns one variable regardless of the other.

### The sum and product rules

For discrete variables $X$ and $Y$, write $p(x,y)=P(X=x,Y=y)$. The **sum rule** gets a marginal probability by summing over all values of the other variable. The **product rule** obtains a joint probability by multiplying a conditional probability by its conditioning event's probability:

$$
p(x)=\sum_y p(x,y),\qquad p(x,y)=p(x\mid y)p(y)=p(y\mid x)p(x).
$$

In the grid below, $n_{ij}$ counts observations in cell $(i,j)$, $c_i=\sum_j n_{ij}$ counts column $i$, and $r_j=\sum_i n_{ij}$ counts row $j$. If $N$ is the total count, $c_i/N=\sum_j n_{ij}/N$ illustrates the sum rule and $(n_{ij}/r_j)(r_j/N)=n_{ij}/N$ illustrates the product rule for a nonempty row.

![Joint counts in cells and marginal counts by row and column](assets/bishop-fig-1-10.png)

### Law of total probability

Let $B_1,B_2,\ldots,B_n$ be such that $\bigcup_{i=1}^n B_i=\Omega$ and $B_i\cap B_j=\varnothing$ for $i\ne j$, with $P(B_i)>0$ for all $i$. Then, for any event $A$,

$$
P(A)=\sum_{i=1}^nP(A\mid B_i)P(B_i).
$$

**Proof.** Before going through a formal proof, it is helpful to state the result in words. The $B_i$ are mutually disjoint events whose union is $\Omega$. To find the probability of an event $A$, we sum the conditional probabilities of $A$ given $B_i$, weighted by $P(B_i)$. Now, for the proof, we first observe that

$$
\begin{aligned}
P(A)&=P(A\cap\Omega)\\
&=P\left(A\cap\left(\bigcup_{i=1}^n B_i\right)\right)\\
&=P\left(\bigcup_{i=1}^n(A\cap B_i)\right).
\end{aligned}
$$

Since the events $A\cap B_i$ are disjoint,

$$
P\left(\bigcup_{i=1}^n(A\cap B_i)\right)
=\sum_{i=1}^n P(A\cap B_i)
=\sum_{i=1}^nP(A\mid B_i)P(B_i).
$$

**Example.** An urn contains three red balls and one blue ball. Draw twice without replacement. Keep the first ball out of the urn for the second draw. Write $R_i$ for red on draw $i$. What is the probability that a red ball is selected on the second draw?

The answer may or may not be intuitively obvious—that depends on your intuition. On the one hand, you could argue that it is “clear from symmetry” that $P(R_2)=P(R_1)=\frac34$. On the other hand, you could say that it is obvious that a red ball is likely to be selected on the first draw, leaving fewer red balls for the second draw, so that $P(R_2)<P(R_1)$. The answer can be derived easily by using the law of total probability:

$$
\begin{aligned}
P(R_2)&=P(R_2\mid R_1)P(R_1)+P(R_2\mid B_1)P(B_1)\\
&=\frac23\times\frac34+1\times\frac14=\frac34,
\end{aligned}
$$

where $B_1$ denotes the event that a blue ball is drawn on the first trial.

### Bayes' theorem

For observed evidence $X=x$ with $p(x)>0$, switch which variable is conditioned on by writing

$$
p(y\mid x)=\frac{p(x\mid y)p(y)}{\sum_{y'}p(x\mid y')p(y')}.
$$

The **prior** $p(y)$ gives the probability of the hypothesis before observing $x$. The **likelihood** $p(x\mid y)$ gives the probability of the evidence under that hypothesis. Their product is the joint probability. Dividing by the total evidence probability $p(x)$ gives the **posterior** $p(y\mid x)$ and ensures the posteriors sum to $1$.

**Fruit-box example.** Choose the red box with probability $0.4$ and the blue box with probability $0.6$. The red box contains two apples and six oranges. The blue box contains three apples and one orange. Draw a uniformly random fruit from the chosen box, so each piece in that box is equally likely to be drawn.

![Fruit contents of the red and blue boxes](assets/bishop-fig-1-9.png)

Let $R$ be the event that the red box was selected and $O$ the event that an orange was drawn. The two routes to an orange have probabilities $0.4(6/8)=0.30$ and $0.6(1/4)=0.15$. Thus $P(O)=0.45$ and $P(R\mid O)=0.30/0.45=2/3$. Learning the fruit was an orange raises the probability of red from $0.4$ to $2/3$.

### Bayes’ rule for a partition

Let $A$ and $B_1,\ldots,B_n$ be events where the $B_i$ are disjoint, $\bigcup_{i=1}^n B_i=\Omega$, and $P(B_i)>0$ for all $i$. Then

$$
P(B_j\mid A)=\frac{P(A\mid B_j)P(B_j)}{\sum_{i=1}^n P(A\mid B_i)P(B_i)}.
$$

**Example.** Suppose that occupations are grouped into upper ($U$), middle ($M$), and lower ($L$) levels. $U_1$ will denote the event that a father’s occupation is upper-level; $U_2$ will denote the event that a son’s occupation is upper-level, etc. (The subscripts index generations.) Glass and Hall (1954) compiled the following statistics on occupational mobility in England and Wales:

| | $U_2$ | $M_2$ | $L_2$ |
| --- | ---: | ---: | ---: |
| $U_1$ | .45 | .48 | .07 |
| $M_1$ | .05 | .70 | .25 |
| $L_1$ | .01 | .50 | .49 |

Suppose that of the father’s generation, 10% are in $U$, 40% in $M$, and 50% in $L$. What is the probability that a son in the next generation is in $U$?

Applying the law of total probability, we have

$$
\begin{aligned}
P(U_2)&=P(U_2\mid U_1)P(U_1)+P(U_2\mid M_1)P(M_1)+P(U_2\mid L_1)P(L_1)\\
&=.45\times.10+.05\times.40+.01\times.50=.07.
\end{aligned}
$$

Continuing with this example, suppose we ask a different question: If a son has occupational status $U_2$, what is the probability that his father had occupational status $U_1$?

We wish to find $P(U_1\mid U_2)$. By definition,

$$
\begin{aligned}
P(U_1\mid U_2)
&=\frac{P(U_1\cap U_2)}{P(U_2)}\\
&=\frac{P(U_2\mid U_1)P(U_1)}{P(U_2\mid U_1)P(U_1)+P(U_2\mid M_1)P(M_1)+P(U_2\mid L_1)P(L_1)}.
\end{aligned}
$$

Here we used the multiplication law to reexpress the numerator and the law of total probability to restate the denominator. The value of the numerator is $P(U_2\mid U_1)P(U_1)=.45\times.10=.045$, and we calculated the denominator above to be $.07$, so we find that $P(U_1\mid U_2)=.64$. In other words, 64% of the sons who are in upper-level occupations have fathers who were in upper-level occupations.

## Solve Q.58

Since $P(\bar T)=0.6$, the complementary probability is $P(T)=0.4$. The joint probabilities of $S$ with $T$ and with $\bar T$ are $0.3(0.4)=0.12$ and $0.6(0.6)=0.36$, respectively. These are disjoint routes to $S$, so $P(S)=0.48$. Therefore

$$
P(T\mid S)=\frac{P(S\cap T)}{P(S)}=\frac{0.12}{0.48}=\boxed{0.25}.
$$

## Practice

The red, blue and green boxes are chosen with probabilities $0.2,0.2,0.6$. Draw one fruit uniformly from the chosen box. Find the probability of drawing an apple, then the probability that an observed orange came from the green box.

| Box | Apples | Oranges | Limes |
| --- | ---: | ---: | ---: |
| Red | 3 | 4 | 3 |
| Blue | 1 | 1 | 0 |
| Green | 3 | 3 | 4 |

- A box contains a two-headed coin, a two-tailed coin and a fair coin. Choose one uniformly and flip it. Given heads, find the probability that the coin is two-headed and the probability that a second flip of the same coin gives heads. Then find the probability that the coin is two-headed given two heads in a row.
- Three equally productive shifts have defect rates of $1\%$, $2\%$ and $5\%$. Find the overall defect rate and the probability that a randomly selected defective item came from the third shift.
- A chip is defective with probability $0.005$. The test flags a defective chip with probability $0.95$ and declares a sound chip sound with probability $0.97$. Given that a chip was flagged, find the probability that it is sound.
- Suppose $P(A\mid E)\ge P(B\mid E)$ and $P(A\mid E^c)\ge P(B\mid E^c)$. Use the law of total probability to show $P(A)\ge P(B)$.
