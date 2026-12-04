# Counting equally likely outcomes

## Previous-year question

The probability of a boy or a girl being born is 1/2. For a family having only three children, what is the probability of having two girls and one boy?

- (A) $3/8$
- (B) $1/8$
- (C) $1/4$
- (D) $1/2$

## Reading

### Outcomes, events, and equally likely cases

The **sample space** is the set of all possible outcomes. An **event** is a subset of that space. If the experiment records several trials in order, an outcome is a sequence. For two coin tosses, writing $H$ for heads and $T$ for tails, the sample space is $\{HH,HT,TH,TT\}$. The event “exactly one head” contains $HT$ and $TH$.

Probabilities of mutually exclusive outcomes add because only one outcome can occur. If the sample space has $N$ equally likely outcomes and $m$ belong to event $E$, each outcome has probability $1/N$, so $P(E)=m/N$. Check that the outcomes used in this calculation are equally likely. For example, the three possible head counts in two fair tosses have different probabilities because the middle count contains two sequences.

### Independent trials

Trials are **independent** if learning the results of some trials leaves the probabilities for the others unchanged. Under this model the probability of a specified sequence is the product of its individual probabilities. For two independent fair tosses, each branch in the diagram has probability $1/2$, so each full path has probability $1/4$.

![Two fair tosses branch into four equally likely outcomes](assets/two-tosses.png)

If a fair pair of outcomes is possible at each of $n$ independent trials, there are $2^n$ sequences and each has probability $2^{-n}$. Equal single-trial probabilities alone do not imply independence. For example, tossing one fair coin and copying its result gives two fair individual results but only the sequences $HH$ and $TT$.

### Choosing positions

The number of groups of size $r$ that can be selected from $n$ distinct objects is the **binomial coefficient** $\binom{n}{r}$, read “$n$ choose $r$.” Here $r$ is an integer from $0$ through $n$. The factorial $n!$ is the product of the positive integers through $n$, with $0!=1$. Choosing $r$ items in order gives $n(n-1)\cdots(n-r+1)$ possibilities. Each unordered group accounts for $r!$ orders, which gives

$$
\binom{n}{r}=\frac{n!}{r!(n-r)!}.
$$

**Worked example.** A committee of three is to be formed from 20 people. There are $\binom{20}{3}=20\cdot19\cdot18/(3\cdot2\cdot1)=1140$ committees.

For repeated trials with two possible results, choose the positions occupied by one result. The other positions then have fixed results. If each independent trial has success probability $p$ and failure probability $1-p$, there are $\binom{n}{r}$ sequences with exactly $r$ successes and each has probability $p^r(1-p)^{n-r}$. For example, in four independent fair coin tosses there are $\binom{4}{2}=6$ sequences with two heads, each of probability $1/16$.

## Practice

- How many outcomes are possible when a six-sided die is rolled four times and the results are recorded in order? For a fair die and independent rolls, give the probability of one specified sequence.
- Toss a fair coin three times. List the outcomes, then circle those with more heads than tails.
- From a group of eight women and six men, how many committees consist of three women and three men?
- An independent trial succeeds with probability $1/4$. Find the probability of exactly two successes in four trials.
