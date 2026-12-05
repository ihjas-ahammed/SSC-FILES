# Recognising geometric series

## Previous-year question

The sum of the following infinite series is

$$
2+\frac12+\frac13+\frac14+\frac18+\frac19+\frac1{16}+\frac1{27}+\cdots
$$

- (A) $11/3$
- (B) $7/2$
- (C) $13/4$
- (D) $9/2$

## Reading

### Terms, common ratios, and partial sums

A **sequence** lists terms in order. A **series** adds the terms of a sequence. The **partial sum** $S_N$ adds the first $N$ terms, where $N$ is a positive integer. A series **converges** to $S$ if the partial sums approach a finite value $S$ as $N$ grows without bound. We write this as $\lim_{N\to\infty}S_N=S$.

A **geometric series** has first term $a$ and a common ratio $r$. Each term is the previous one multiplied by $r$. Its first $N$ terms add to $S_N=a+ar+\cdots+ar^{N-1}$. In summation notation the same sum is $\sum_{j=0}^{N-1}ar^j$, where $j$ counts the powers of $r$, starting with $r^0=1$.

Multiplying $S_N$ by $r$ shifts every power up by one. Subtracting the shifted sum cancels all the interior terms. For $r\ne1$ this gives

$$
(1-r)S_N=a-ar^N,\qquad S_N=\frac{a(1-r^N)}{1-r}.
$$

![Successive strips of lengths 1, one half, one quarter and one eighth](assets/geometric-strips.png)

The strips have lengths $1,\tfrac12,\tfrac14,\tfrac18$ in order. The first four add to $\tfrac{15}{8}$. Each successive strip adds a smaller length.

### From a partial sum to a limit

If $|r|<1$, where $|r|$ is the magnitude of $r$, then $r^N\to0$ as $N$ grows. Thus a geometric series with ratio in this range has sum

$$
\sum_{j=0}^{\infty}ar^j=\frac{a}{1-r}.
$$

For a nonzero first term, $|r|\ge1$ gives terms that fail to approach zero. A convergent series must have terms approaching zero because each term is the difference of two consecutive partial sums.

**Worked example.** The series $5-\tfrac54+\tfrac5{16}-\tfrac5{64}+\cdots$ has $a=5$ and $r=-\tfrac14$. Its sum is $5/(1+\tfrac14)=4$.

### Separating convergent streams

Sometimes successive displayed terms come from several sequences. Mark the terms belonging to each pattern and find the first term and ratio of each stream. Track any standalone leading term separately. Keep track of which terms appear and how often.

For two convergent series merged in a way that preserves each stream's internal order, any partial total of the merge is the sum of the two partial totals at the corresponding term counts. As both counts grow, the sum law for limits gives the sum of the two stream totals.

**Worked example.** The repeating decimal $5.232323\ldots$ equals $5+\tfrac{23}{100}+\tfrac{23}{100^2}+\cdots$. Keep the initial $5$ separate. The remaining sum is $(23/100)/(1-1/100)=23/99$, so the full number is $518/99$.

## Practice

- Find the sum of $1+\tfrac13+\tfrac19+\tfrac1{27}+\cdots$. Then find the sum starting instead at $\tfrac19$.
- Find the first four partial sums of $4-2+1-\tfrac12+\cdots$ and the limit of the partial sums.
- Express $0.171717\ldots$ as a ratio of two integers.
- A series starts with $3$. The positive terms that follow merge two streams, $\tfrac15,\tfrac1{25},\tfrac1{125},\ldots$ and $\tfrac12,\tfrac14,\tfrac18,\ldots$. Find the sum and explain the role of the leading $3$.
