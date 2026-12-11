# Reason back from the ball to the box

## Previous-year question

There are three boxes containing white balls and black balls.

$$\begin{aligned}&\text{Box-1 contains 2 black and 1 white balls.}\\ &\text{Box-2 contains 1 black and 2 white balls.}\\ &\text{Box-3 contains 3 black and 3 white balls.}\end{aligned}$$

In a random experiment, one of these boxes is selected, where the probability of choosing Box-1 is $\frac12$, Box-2 is $\frac16$, and Box-3 is $\frac13$. A ball is drawn at random from the selected box. Given that the ball drawn is white, the probability that it is drawn from Box-2 is \_\_\_\_\_\_\_\_\_\_\_\_(Round off to two decimal places)

## Reading

### Probability as a fraction of many trials

An experiment is a process whose outcome is decided by chance. The **sample space** is the set of all possible outcomes of the experiment.

![A tray that holds one token for every possible result of a draw.](assets/term-cues/sample-space.jpg)

> [check 1]
> One coin is tossed two times. What is the sample space?
> (a) $\{H,T\}$  (b) $\{HH,TT\}$  (c) $\{HH,HT,TH,TT\}$  (d) $\{2\}$

An **event** is a set of outcomes, that is, a part of the sample space. We say that an event occurs if the outcome is in it.

![Some tokens in a tray are inside a loop of string.](assets/term-cues/event.jpg)

> [check 2]
> One die is rolled. Which set is the event "the number is more than 4"?
> (a) $\{4,5,6\}$  (b) $\{5,6\}$  (c) $\{1,2,3,4\}$  (d) $\{6\}$

Repeat an experiment many times. The **probability** of an event is the fraction of the trials in which the event occurs, in the limit of very many trials. A probability is a number from 0 to 1. If some events cannot occur together and one of them must occur, their probabilities add to 1.

![A tall jar of many marbles beside a bar that is filled to the share of red marbles in the jar.](assets/term-cues/probability.jpg)

> [check 3]
> A die is rolled 6000 times and shows a six 1000 times. Which number is the best estimate of the probability of a six?
> (a) $\tfrac16$  (b) $\tfrac1{1000}$  (c) 6  (d) 1000

A **random variable** is a quantity whose value is decided by the experiment. For example, the colour of a box that we pick at random is a random variable with the values red and blue.

![A spinner whose pointer stops on one of several coloured sectors.](assets/term-cues/random-variable.jpg)

> [check 4]
> We pick one card at random from three cards with the numbers 2, 5 and 9, and call its number $Y$. Which set holds all the values of the random variable $Y$?
> (a) $\{2,5,9\}$  (b) $\{16\}$  (c) $\{\tfrac13\}$  (d) $\{0,1\}$

### Conditional probability: keep only the cases you know

An email filter looks at 100 emails. Each email is spam or not spam, and each email contains the word "win" or does not.

| | contains "win" | no "win" | total |
| --- | --- | --- | --- |
| spam | 18 | 12 | 30 |
| not spam | 6 | 64 | 70 |
| total | 24 | 76 | 100 |

![A spotlight falls on one column of envelopes; inside the lit column most envelopes are red.](assets/teach-spotlight.jpg)

Suppose we know that an email contains "win". Only the 24 emails in the "win" column are now possible, and 18 of them are spam. So the chance of spam is $\frac{18}{24}=0.75$, much higher than $\frac{30}{100}=0.3$ for an email that we know nothing about.

The **joint probability** $P(A\cap B)$ is the probability that $A$ and $B$ both occur. Here $P(\text{spam}\cap\text{win})=\frac{18}{100}=0.18$.

![Two overlapping spotlights on a stage; only the lens where both lights meet is bright.](assets/term-cues/joint-probability.jpg)

> [check 5]
> Use the email table. What is $P(\text{not spam}\cap\text{no win})$?
> (a) 0.64  (b) 0.70  (c) 0.76  (d) 0.06

Let $A$ and $B$ be two events with $P(B)\neq0$. The **conditional probability** of $A$ given $B$ is

$$P(A\mid B)=\frac{P(A\cap B)}{P(B)}.$$

When we know that $B$ occurred, **the set of possible outcomes becomes $B$** instead of the whole sample space. We read $P(A\mid B)$ as "the probability of $A$ given $B$".

![A big crowd of tokens with a spotlight on one group; inside the lit group some tokens are red.](assets/term-cues/conditional-probability.jpg)

> [check 6]
> Use the email table. What is $P(\text{win}\mid\text{spam})$?
> (a) 0.18  (b) 0.6  (c) 0.75  (d) 0.3

> [check 7]
> Use the email table. What is $P(\text{spam}\mid\text{no win})$?
> (a) $\tfrac{12}{76}$  (b) $\tfrac{12}{30}$  (c) $\tfrac{12}{100}$  (d) $\tfrac{64}{76}$

!!The order matters.!! $P(\text{win}\mid\text{spam})=0.6$ but $P(\text{spam}\mid\text{win})=0.75$. In general $P(A\mid B)\neq P(B\mid A)$.

### The product rule

Multiply both sides of the definition by $P(B)$. This gives the **product rule** (the multiplication law):

$$P(A\cap B)=P(A\mid B)\,P(B).$$

It finds the probability of an intersection when $P(A\mid B)$ and $P(B)$ are easy to find. For example, if it is cloudy with probability 0.2, and it rains with probability 0.3 on a cloudy day, then it is cloudy and raining with probability $0.3\times0.2=0.06$.

![A long bar cut to a share, and then that piece cut again to a share of itself.](assets/term-cues/product-rule.jpg)

> [check 8]
> $P(B)=0.5$ and $P(A\mid B)=0.4$. What is $P(A\cap B)$?
> (a) 0.9  (b) 0.2  (c) 0.8  (d) 0.1

A **probability tree** draws a two-stage experiment. The first branches show the first stage with its probabilities. From the end of each first branch, new branches show the second stage with its conditional probabilities. ==Multiply along a path== to get the joint probability of that path.

![A tree that splits into two branches, and each branch splits again; one path from the root to a leaf is highlighted.](assets/term-cues/probability-tree.jpg)

> [check 9]
> A first branch has probability 0.3. From its end, a second branch has probability 0.5. What is the probability of this path?
> (a) 0.8  (b) 0.15  (c) 0.2  (d) 0.5

![A probability tree: machine M1 with probability 0.6 and machine M2 with probability 0.4, then defective with probabilities 0.05 and 0.10.](assets/setup-tree.png)

A factory has two machines. Machine M1 makes 60% of the parts and machine M2 makes 40%. A part from M1 is defective with probability 0.05, and a part from M2 with probability 0.10. The tree shows these numbers.

> [check 10]
> What is $P(\text{M1}\cap\text{defective})$?
> (a) 0.05  (b) 0.03  (c) 0.6  (d) 0.65

> [check 11]
> What is $P(\text{M2}\cap\text{defective})$?
> (a) 0.04  (b) 0.10  (c) 0.4  (d) 0.14

> [check 12]
> A part is defective only through M1 or through M2. What is $P(\text{defective})$?
> (a) 0.15  (b) 0.07  (c) 0.075  (d) 0.03

### The law of total probability

Events $B_1,\dots,B_n$ form a **partition** if they are disjoint (no two occur together) and their union is the whole sample space. So exactly one of them occurs in each trial.

![A round cake cut into three slices of different sizes that together make the whole cake.](assets/term-cues/partition.jpg)

> [check 13]
> We roll one die. Which events form a partition?
> (a) "even" and "more than 3"  (b) "1 or 2", "3 or 4", "5 or 6"  (c) "even" and "6"  (d) "1" and "2"

**Law of total probability.** If $B_1,\dots,B_n$ form a partition with $P(B_i)>0$ for all $i$, then for any event $A$

$$P(A)=\sum_{i=1}^{n}P(A\mid B_i)\,P(B_i).$$

In words, ==sum the conditional probabilities of $A$ given $B_i$, weighted by $P(B_i)$==.

![Water from three taps of different sizes fills one tank; each tap is a share of the total.](assets/term-cues/total-probability.jpg)

> [check 14]
> $B_1$ and $B_2$ form a partition with $P(B_1)=P(B_2)=0.5$. Also $P(A\mid B_1)=0.2$ and $P(A\mid B_2)=0.6$. What is $P(A)$?
> (a) 0.8  (b) 0.4  (c) 0.12  (d) 0.6

A **weighted average** of numbers $x_1,\dots,x_n$ is $w_1x_1+\dots+w_nx_n$, with weights $w_i$ that are not negative and add to 1. The weights $P(B_i)$ of a partition add to 1, so $P(A)$ is a weighted average of the numbers $P(A\mid B_i)$. It always lies between the smallest and the largest of them.

![A see-saw with a small weight on one side and a big weight on the other; the balance point sits nearer the big weight.](assets/term-cues/weighted-average.jpg)

> [check 15]
> Which list can be the weights of a weighted average?
> (a) 0.5, 0.6  (b) 0.2, 0.3, 0.5  (c) $-0.1$, 1.1  (d) 1, 1

> [look] Why the law holds
> ![Three slices B1, B2, B3 of a rectangle; an oval A crosses all three, so A is cut into three pieces.](assets/look-partition.png)
> $$\begin{aligned}A&=(A\cap B_1)\cup(A\cap B_2)\cup(A\cap B_3) &&\text{the slices cut }A\\ P(A)&=\textstyle\sum_i P(A\cap B_i) &&\text{the pieces are disjoint}\\ &=\textstyle\sum_i P(A\mid B_i)P(B_i) &&\text{product rule}\end{aligned}$$

Two boxes hold fruit. The red box holds 2 apples and 6 oranges. The blue box holds 3 apples and 1 orange. We pick the red box 40% of the time and the blue box 60% of the time. Then we take one piece of fruit, and every piece in that box is equally likely.

![A red box with 2 apples and 6 oranges, and a blue box with 3 apples and 1 orange.](assets/setup-fruit.png)

> [check 16]
> What is $P(\text{apple}\mid\text{red box})$?
> (a) $\tfrac14$  (b) $\tfrac34$  (c) $\tfrac25$  (d) $\tfrac28\cdot\tfrac4{10}$

> [check 17]
> What is $P(\text{apple})$, the overall chance of an apple?
> (a) $\tfrac12$  (b) $\tfrac{11}{20}$  (c) $\tfrac58$  (d) $\tfrac{9}{20}$

> [check 18]
> What is $P(\text{orange})$?
> (a) $\tfrac{9}{20}$  (b) $\tfrac{11}{20}$  (c) $\tfrac{7}{12}$  (d) $\tfrac12$

### Bayes' theorem: turn the condition around

The product rule works in both orders, because $A\cap B$ and $B\cap A$ are the same event. That gives **Bayes' theorem**:

$$P(B\mid A)=\frac{P(A\mid B)\,P(B)}{P(A)}.$$

![A ball rolls out of a pipe, and arrows trace it back up to the box it came from.](assets/term-cues/bayes-theorem.jpg)

> [check 19]
> $P(A\mid B)=0.5$, $P(B)=0.2$ and $P(A)=0.25$. What is $P(B\mid A)$?
> (a) 0.1  (b) 0.4  (c) 0.5  (d) 0.625

> [look] Bayes' theorem from the product rule
> $$\begin{aligned}P(A\cap B)&=P(B\mid A)\,P(A) &&\text{product rule}\\ P(A\cap B)&=P(A\mid B)\,P(B) &&\text{other order}\\ P(B\mid A)&=\frac{P(A\mid B)\,P(B)}{P(A)} &&\text{divide by }P(A)\end{aligned}$$

Bayes' theorem solves an "inverse" problem: we see an effect $A$ and ask for the probability of a cause $B$. Each part has a name.

The **prior** $P(B)$ is the probability of the cause **before we observe** anything.

![A weather vane before the wind blows, with a small bar that shows an early guess.](assets/term-cues/prior.jpg)

> [check 20]
> A doctor knows that 1% of the patients in a clinic have a disease, before any test is done. What is the prior probability of the disease?
> (a) 0.99  (b) 0.01  (c) 1  (d) unknown

The **likelihood** $P(A\mid B)$ is the probability of the observation **if the cause is $B$**.

![A box with mostly white balls lets a white ball roll out easily.](assets/term-cues/likelihood.jpg)

> [check 21]
> A test is positive for 90% of the people who have a disease. Which probability is the likelihood of a positive test under the disease?
> (a) $P(\text{disease}\mid+)=0.9$  (b) $P(+\mid\text{disease})=0.9$  (c) $P(+)=0.9$  (d) $P(\text{disease})=0.9$

The **posterior** $P(B\mid A)$ is the probability of the cause **after we observe** $A$.

![The same weather vane after the wind blows, with the bar moved to a new level.](assets/term-cues/posterior.jpg)

> [check 22]
> Before a test, the chance of disease is 0.01. After a positive test it is 0.15. Which number is the posterior?
> (a) 0.01  (b) 0.15  (c) 0.99  (d) 0.85

The denominator $P(A)$ is the **normalization**: by the law of total probability it is the sum of $P(A\mid B_i)P(B_i)$ over all causes. It makes the posteriors of all the causes add to 1.

![Three stacked blocks of different heights are scaled together so that they fill one box exactly.](assets/term-cues/normalization.jpg)

> [check 23]
> Three causes have products $P(A\mid B_i)P(B_i)$ equal to 0.02, 0.03 and 0.05. What is the normalization $P(A)$?
> (a) 0.05  (b) 0.10  (c) 1  (d) 0.03

![A ball comes out of a pipe; arrows of different widths lead back to three boxes.](assets/teach-trace-back.jpg)

### A test that is often positive by mistake

1% of the people in a town have a disease. A test is positive for 90% of the people with the disease. It is also positive for 5% of the people without the disease.

![1000 people: 10 have the disease and 9 of them test positive; 990 do not, and about 50 of them test positive.](assets/setup-test.png)

> [check 24]
> What is $P(+\mid\text{disease})\,P(\text{disease})$?
> (a) 0.009  (b) 0.9  (c) 0.01  (d) 0.05

> [check 25]
> What is $P(+)$? Use the law of total probability.
> (a) 0.0585  (b) 0.95  (c) 0.0095  (d) 0.05

> [check 26]
> A person tests positive. About how likely is the disease?
> (a) 0.90  (b) 0.15  (c) 0.01  (d) 0.50

==What changes when the prior changes.== In a clinic, 10% of the patients have the disease, and the same test is used (positive for 90% of the sick and for 5% of the healthy).

> [check 27]
> A clinic patient tests positive. About how likely is the disease?
> (a) 0.15  (b) 0.67  (c) 0.90  (d) 0.10

### A Bayes table for several causes

==Make a Bayes table.== Write one row for each cause. Fill in the prior and the likelihood. Multiply them. Add the products to get the normalization. Divide each product by that sum to get the posterior.

Three suppliers make light bulbs for a shop: supplier S1 makes 50% of them, S2 makes 30% and S3 makes 20%. Of their bulbs, 1%, 2% and 4% are faulty. A customer returns a faulty bulb.

| Cause | Prior | Likelihood of faulty | Product | Posterior |
| --- | --- | --- | --- | --- |
| S1 | 0.5 | 0.01 | ? | ? |
| S2 | 0.3 | 0.02 | ? | ? |
| S3 | 0.2 | 0.04 | ? | ? |

> [check 28]
> What is the product in the S3 row?
> (a) 0.008  (b) 0.04  (c) 0.2  (d) 0.24

> [check 29]
> The products are 0.005, 0.006 and 0.008. What is $P(\text{faulty})$?
> (a) 0.07  (b) 0.019  (c) 0.008  (d) 1

> [check 30]
> Which supplier most likely made the returned bulb, and with what posterior?
> (a) S1, 0.5  (b) S2, 0.32  (c) S3, 0.42  (d) S3, 0.04

## Check answers

1. **(c)** List every result of the two tosses: $HH$, $HT$, $TH$, $TT$.
2. **(b)** 5 and 6 are the only outcomes more than 4.
3. **(a)** $\tfrac{1000}{6000}=\tfrac16$, the fraction of the trials.
4. **(a)** $Y$ can take the number of any of the three cards.
5. **(a)** $\tfrac{64}{100}$.
6. **(b)** Keep the 30 spam emails: 18 contain "win", so $\tfrac{18}{30}=0.6$.
7. **(a)** Keep the 76 "no win" emails: 12 are spam.
8. **(b)** $0.4\times0.5=0.2$.
9. **(b)** Multiply along the path: $0.3\times0.5=0.15$.
10. **(b)** $0.6\times0.05=0.03$.
11. **(a)** $0.4\times0.10=0.04$.
12. **(b)** $0.03+0.04=0.07$.

    ![The machine tree with each path product: 0.03 and 0.04 for the defective leaves, added to 0.07.](assets/worked-tree.png)

13. **(b)** The three events never occur together, and one of them always occurs.
14. **(b)** $0.2\times0.5+0.6\times0.5=0.4$.
15. **(b)** The weights are not negative and add to 1.
16. **(a)** The red box has 2 apples among 8 pieces: $\tfrac28=\tfrac14$.
17. **(b)** $\tfrac14\cdot\tfrac4{10}+\tfrac34\cdot\tfrac6{10}=\tfrac{1}{10}+\tfrac{9}{20}=\tfrac{11}{20}$.
18. **(a)** $1-\tfrac{11}{20}=\tfrac9{20}$.
19. **(b)** $\tfrac{0.5\times0.2}{0.25}=0.4$.
20. **(b)** It is the probability before the test.
21. **(b)** The likelihood is the chance of the observation given the cause.
22. **(b)** The posterior comes after the observation.
23. **(b)** $0.02+0.03+0.05=0.10$.
24. **(a)** $0.9\times0.01=0.009$.
25. **(a)** $0.009+0.05\times0.99=0.009+0.0495=0.0585$.
26. **(b)** $\tfrac{0.009}{0.0585}\approx0.154$. Most positive tests come from the many healthy people.

    ![The test tree out of 1000 people: 9 sick positives and 49.5 healthy positives; 9 of 58.5 positives are sick, about 0.154.](assets/worked-test.png)

27. **(b)** $\tfrac{0.9\times0.1}{0.9\times0.1+0.05\times0.9}=\tfrac{0.09}{0.135}\approx0.67$. A higher prior gives a higher posterior.
28. **(a)** $0.2\times0.04=0.008$.
29. **(b)** $0.005+0.006+0.008=0.019$.
30. **(c)** $\tfrac{0.008}{0.019}\approx0.42$. S3 makes the fewest bulbs, but its high fault rate makes it the most likely cause.

    ![The filled Bayes table: products 0.005, 0.006, 0.008; sum 0.019; posteriors 0.26, 0.32, 0.42.](assets/worked-bayes-table.png)

## Practice

1. Three boxes are coloured red ($r$), blue ($b$) and green ($g$). Box $r$ contains 3 apples, 4 oranges and 3 limes. Box $b$ contains 1 apple, 1 orange and 0 limes. Box $g$ contains 3 apples, 3 oranges and 4 limes. A box is chosen at random with probabilities $p(r)=0.2$, $p(b)=0.2$, $p(g)=0.6$, and a piece of fruit is removed from the box (with equal probability of selecting any of the items in the box). What is the probability of selecting an apple? If the selected fruit is an orange, what is the probability that it came from the green box?
2. Urn A has three red balls and two white balls, and urn B has two red balls and five white balls. A fair coin is tossed. If it lands heads up, a ball is drawn from urn A; otherwise, a ball is drawn from urn B. (a) What is the probability that a red ball is drawn? (b) If a red ball is drawn, what is the probability that the coin landed heads up?
3. A box has three coins. One has two heads, one has two tails, and the other is a fair coin with one head and one tail. A coin is chosen at random, is flipped, and comes up heads. (a) What is the probability that the coin chosen is the two-headed coin? (b) What is the probability that it comes up heads if it is thrown another time?
4. Chips for an integrated circuit are tested. The probability that a chip is detected as faulty if it is defective is 0.95, and the probability that a chip is declared sound if it is in fact sound is 0.97. If 0.5% of the chips are faulty, what is the probability that a chip that is declared faulty is sound?
