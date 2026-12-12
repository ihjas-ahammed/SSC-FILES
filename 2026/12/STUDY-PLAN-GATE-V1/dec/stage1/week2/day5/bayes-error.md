# How often is this choice wrong?

## Previous-year question

The naive Bayes classifier is used to solve a two-class classification problem with class-labels $y_1,y_2$. Suppose the prior probabilities are $P(y_1)=\frac{1}{3}$ and $P(y_2)=\frac{2}{3}$. Assuming a discrete feature space with

$$\begin{aligned}P(x|y_1)&=\frac{3}{4}\quad\text{and}\\P(x|y_2)&=\frac{1}{4}\end{aligned}$$

for a specific feature vector $x$. The probability of misclassifying $x$ is $\underline{\hspace{22mm}}$

(Round off to two decimal places)

## Reading

### Start with the population

A **class** is a category, such as pear or orange. A feature is a recorded property such as colour. A list of feature values is a feature vector $x$. A classifier uses $x$ to predict a class. A discrete feature takes distinct, countable values. In a fruit sorter, colour may take the labels green, yellow or orange.

![Two kinds of fruit are separated by type.](assets/classes.png)

> [check 1] A sorter records colour and predicts pear or orange. Is colour the feature or the class?

The **prior probability** $P(A)$ is the chance of class $A$ before the observation. Imagine drawing one ball at random, with every ball equally likely. If 31 of 34 balls are green, the prior for green is $31/34$. With two exclusive classes that cover all cases, their probabilities sum to one.

![A jar contains many green balls and a small minority of orange balls.](assets/prior.png)

> [check 2] A jar contains only green and orange balls. The prior for green is $31/34$. What is the prior for orange?

A **likelihood** here is the chance of the observed feature within a specified class. Read $P(x\mid A)$ as “probability of observing $x$ given class $A$”. Only class $A$ counts in the denominator. Different classes can both make $x$ likely, so their likelihoods need not add to one.

![Two jars contain different proportions of orange balls. The observation is orange.](assets/jars.png)

> [check 3] The left jar $A$ contains 9 orange and 3 green balls. Draw uniformly from that jar. What is $P(\text{orange}\mid A)$?

The word *naive* refers to treating features as independent once the class is known. Under that assumption, multiply the within-class probabilities of the separate feature values. For example, independent positive rates of $0.5$ and $0.2$ within a class give $0.5\times0.2=0.1$ for two positives in that class. If the probability for the entire vector is supplied, ==use it once==.

### Use only matching cases

The **joint probability** $P(A,x)$ is the chance that both class $A$ and observation $x$ occur. Write it as a score $s_A$. If half of all items come from $A$ and a fifth of those are marked, then the marked part of $A$ occupies one fifth of one half of the population.

![Half the strip belongs to A. One of its five cells is marked.](assets/joint.png)

> [check 4] Half of a shipment comes from $A$. One fifth of $A$ items carry a mark. What fraction of the entire shipment is marked and from $A$?

The **evidence** $P(x)$ is the total probability of the observation. Add the joint scores for every possible source. With classes $A$ and $B$, each observed case belongs to exactly one source, so the two contributions cannot overlap.

![Twelve marked items from A and eight from B feed a common pool.](assets/evidence.png)

> [check 5] In 100 equally likely records, 12 from $A$ and 8 from $B$ have the mark. These are all the marked records. What is the probability of a mark?

The **posterior probability** $P(A\mid x)$ is the share of class $A$ among cases that match $x$. Narrow the population to the matching records. Divide each class score by their sum. This normalization makes the shares add to one. If the sum is zero, the model gives no conditional probability for that observation.

![A bar of 15 matching records splits into 6 from A and 9 from B.](assets/posterior.png)

> [check 6] Of 15 equally likely records with the observed feature, 6 belong to $A$ and 9 to $B$. What is $P(A\mid x)$?

> [look] Why Bayes reverses the condition
> Let $A,B$ be the only classes and $P(x)>0$. Both ways of counting $A$ together with $x$ give the same score.
> $$\begin{aligned}s_A&=P(A)P(x\mid A)&&\text{start within class A}\\&=P(x)P(A\mid x)&&\text{start within matching cases}\\s_B&=P(B)P(x\mid B)&&\text{count the other class}\\P(x)&=s_A+s_B&&\text{include both sources}\\P(A\mid x)&=\frac{s_A}{s_A+s_B}&&\text{divide by the total}\end{aligned}$$

#### Check answers · Start with the population

1. Feature. The sorter measures colour. It predicts the fruit type.
2. $3/34$. The two colours exhaust the jar, so subtract $31/34$ from 1.
3. $0.75$. Nine of the twelve balls in the specified jar are orange.

### Measure the error

The **Bayes decision** chooses the most probable class after seeing $x$ when every wrong label costs the same. The two scores have a common positive denominator. Dividing both by that number preserves their order. ==Compare the joint scores to choose the label.== A tie permits either label.

![A and B have scores of 0.18 and 0.12 on a common scale.](assets/decision.png)

> [check 7] A two-class model has joint scores $s_A=0.18$ and $s_B=0.12$ for one observation. With equal costs for errors, which label should it predict?

A **misclassification** occurs when the predicted class differs from the true class. Imagine sorting balls by colour. Each pile has a predicted colour. An orange ball in the pile labelled green is an error. For a fixed observation, every case in the unchosen class will be wrong.

![An orange ball sits among the green balls in the left group.](assets/mistake.png)

> [check 8] A sorter calls every ball in one pile green. The pile contains 9 green balls and 1 orange ball. How many predictions are wrong?

The **conditional error** is the probability of a wrong prediction among cases with this specific $x$. In a two-class problem, predicting $A$ makes $B$ the error event. Predicting $B$ makes $A$ the error event. The smaller posterior is the lowest attainable error for that observation.

![A matching population splits into 80 percent A and 20 percent B.](assets/error.png)

> [check 9] The posteriors for $A$ and $B$ are $0.80$ and $0.20$. The prediction is $A$. What is the probability of error for this observation?

> [look] Why the smaller score needs a denominator
> For scores $s_A,s_B$ with positive sum, let $e_A$ and $e_B$ be the error probabilities when predicting $A$ and $B$. Let $e_*$ be the smaller error.
> $$\begin{aligned}e_A&=\frac{s_B}{s_A+s_B}&&\text{wrong if B occurs}\\e_B&=\frac{s_A}{s_A+s_B}&&\text{wrong if A occurs}\\e_*&=\min(e_A,e_B)&&\text{choose the smaller error}\\&=\frac{\min(s_A,s_B)}{s_A+s_B}&&\text{use the common denominator}\end{aligned}$$
> !!The smaller score gives the joint probability of this observation and an error.!! To find the error for this observation, divide by the matching share. Round only the final result.

For overall error across several feature values, weight each conditional error by how often that feature value occurs. For instance, if two values occur with probabilities $0.7$ and $0.3$, multiply the first error by $0.7$ and the second by $0.3$, then add. This counts each way to be wrong once.

#### Check answers · Use only matching cases

4. $1/10$. Multiply the source share $1/2$ by the marked share $1/5$ within it.
5. $0.20$. The two groups give $12+8$ marked cases out of 100.
6. $0.40$. Divide 6 by the 15 cases that match.

## Practice

1. ==Trace a mark to its source.== Factory $A$ supplies $60\%$ of items and $B$ supplies $40\%$. A mark appears on $20\%$ of $A$ items and $50\%$ of $B$ items.  
   a) Find both joint scores for a mark.  
   b) Given a mark, find the posterior for $A$.
2. ==Check the base rate.== A fraction $0.005$ of chips are faulty. A test flags $95\%$ of faulty chips and clears $97\%$ of sound chips. A chip is either flagged or cleared.  
   a) Find the probability of a flag given that a chip is sound.  
   b) Given a flag, find the probability the chip is sound. Round to three decimal places.
3. ==Use two features.== Classes $A,B$ are equally likely. Within each class, two indicators are independent. Their positive rates are $0.8,0.5$ for $A$ and $0.3,0.4$ for $B$. Both indicators are positive.  
   a) Choose the class that minimizes the chance of error.  
   b) Find the conditional error to three decimal places.
4. ==Compare local and overall error.== A feature takes only values red and blue. The joint probabilities for classes $A,B$ are $(0.36,0.04)$ at red and $(0.24,0.36)$ at blue. Use the most probable class for each colour.  
   a) Find the conditional error at each colour.  
   b) Find the overall probability of a wrong decision.

#### Check answers · Measure the error

7. $A$. Its joint score is larger and both scores have the same normalizing factor.
8. $1$. The single orange ball has the wrong label.
9. $0.20$. The prediction is wrong exactly when the true class is $B$.