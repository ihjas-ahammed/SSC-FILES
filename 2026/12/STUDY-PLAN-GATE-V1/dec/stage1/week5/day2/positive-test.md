# A positive test is not yet the disease

## Previous-year question

A clinic specializes in testing for a disease D. The result of the test can be either positive or negative.

A study revealed that if a person suffers from the disease D, the test result in that clinic comes out positive 80% of the time, and negative 20% of the time. If a person is not suffering from the disease D, the test comes out positive 10% of the time and negative 90% of the time. It is also known that among the general population, the disease D occurs in 30% of the individuals.

If a person tests positive for D in that clinic, the probability that he/she actually suffers from the disease D is ______ . (Rounded off to two decimal places)

## Reading

### Two groups, two kinds of mistake

A medical test looks at people from two groups: people who have the disease (we call them *sick*) and people who do not (*healthy*). The sizes of the two groups are usually very different.

The **base rate** of a disease is ==the share of all people who have it, before any test is done.== It is the probability $P(\text{sick})$ of a person about whom we know nothing else.

![A crowd of small figures; a few of them are coloured.](assets/term-cues/base-rate.jpg)

> [check 1]
> 40 of 1000 people have a disease. What is the base rate?
> (a) 0.4  (b) 0.04  (c) 0.96  (d) 0.25

> [twin 1]
> 60 of 500 people have a disease. What is the base rate?
> (a) 0.6  (b) 0.88  (c) 0.12  (d) 0.06
> Answer: **(c)** $60/500=0.12$.

No test is perfect. In each group it has its own share of right results. The **sensitivity** of a test is ==the share of the sick people who get a positive result.== In symbols it is $P(+\mid\text{sick})$. The bar means "among": among the sick people.

![A net that holds four of five coloured balls.](assets/term-cues/sensitivity.jpg)

> [check 2]
> 60 sick people take a test. 54 of them get a positive result. What is the sensitivity?
> (a) 0.54  (b) 0.1  (c) 0.6  (d) 0.9

> [twin 2]
> 80 sick people take a test. 68 of them get a positive result. What is the sensitivity?
> (a) 0.85  (b) 0.68  (c) 0.15  (d) 0.8
> Answer: **(a)** $68/80=0.85$.

The **specificity** of a test is ==the share of the healthy people who get a negative result.== In symbols it is $P(-\mid\text{healthy})$. The other healthy people get a wrong alarm. The **false positive rate** is ==the share of the healthy people who get a positive result==: 1 minus the specificity.

![A gate lets the plain balls pass.](assets/term-cues/specificity.jpg)

![A bell rings beside a plain ball.](assets/term-cues/false-positive-rate.jpg)

> [check 3]
> A test has the specificity 0.93. What is its false positive rate?
> (a) 0.07  (b) 0.93  (c) 0.7  (d) It depends on the base rate

> [twin 3]
> 400 healthy people take a test, and 380 get a negative result. What is the false positive rate?
> (a) 0.95  (b) 0.05  (c) 0.2  (d) 0.38
> Answer: **(b)** 20 of 400 healthy people get a positive result: $20/400=0.05$.

> [check 4]
> What does $P(+\mid\text{sick})$ tell you?
> (a) Among the positive people, the share who are sick  (b) Among all people, the share who are sick and positive  (c) Among the sick people, the share who are positive  (d) Among the healthy people, the share who are positive

> [twin 4]
> What does $P(\text{sick}\mid +)$ tell you?
> (a) Among the sick people, the share who are positive  (b) Among the healthy people, the share who are positive  (c) Among all people, the share who are sick and positive  (d) Among the positive people, the share who are sick
> Answer: **(d)** The group after the bar is the group you divide by: the positive people.

### Count 1000 people

A person with a positive result asks: "Am I sick?" This is $P(\text{sick}\mid +)$, and the test does not state it. Three numbers are known: the base rate, the sensitivity and the false positive rate. The safest way is to count.

A **count table** ==splits a round number of people, say 1000, first by the disease and then by the result.== After that, every probability is one count divided by another.

![A tray of balls is split into two trays, and each of them into two cups.](assets/term-cues/count-table.jpg)

> [see] Base rate 0.2, sensitivity 0.9, false positive rate 0.15
> | | + | − | all |
> | --- | --- | --- | --- |
> | sick | 180 | 20 | 200 |
> | healthy | 120 | 680 | 800 |
> | all | 300 | 700 | 1000 |
> <->
> **Rows first:** 200 sick and 800 healthy people.
>
> **Then the results:** $0.9\cdot200=180$ and $0.15\cdot800=120$.
>
> **Among the 300 positive people** 180 are sick: $180/300=0.6$.

> [check 5]
> 1000 people, base rate 0.1, sensitivity 0.7. How many people are sick **and** positive?
> (a) 700  (b) 70  (c) 100  (d) 170

> [twin 5]
> 1000 people, base rate 0.25, sensitivity 0.6. How many people are sick **and** positive?
> (a) 600  (b) 850  (c) 150  (d) 250
> Answer: **(c)** 250 people are sick, and $0.6\cdot250=150$ of them are positive.

> [check 6]
> 1000 people, base rate 0.1, false positive rate 0.2. How many people are healthy **and** positive?
> (a) 200  (b) 100  (c) 20  (d) 180

> [twin 6]
> 1000 people, base rate 0.25, false positive rate 0.08. How many people are healthy **and** positive?
> (a) 60  (b) 80  (c) 20  (d) 750
> Answer: **(a)** 750 people are healthy, and $0.08\cdot750=60$ of them are positive.

The **total positive share** $P(+)$ is ==the share of all people who get a positive result, from both groups together.== You need it because you divide by all positive people, not only by the sick ones.

![Two streams of balls run into one bowl.](assets/term-cues/total-positive-share.jpg)

The **positive predictive value** is ==the share of the positive people who are really sick==, $P(\text{sick}\mid +)$. This is what the patient wants to know.

![Six of ten balls in a bowl are coloured.](assets/term-cues/positive-predictive-value.jpg)

![Two streams, one from a small group and one from a large group, meet in one bowl.](assets/teach-streams.jpg)

> [check 7]
> 70 people are sick and positive, 180 people are healthy and positive. What is $P(\text{sick}\mid +)$?
> (a) 0.28  (b) 0.7  (c) 0.39  (d) 0.07

> [twin 7]
> 150 people are sick and positive, 60 people are healthy and positive. What is $P(\text{sick}\mid +)$, to two decimals?
> (a) 0.60  (b) 0.71  (c) 0.15  (d) 0.40
> Answer: **(b)** $150/(150+60)=150/210\approx0.71$.

> [check 8 msq]
> Which statements about this table are true?
>
> | | + | − | all |
> | --- | --- | --- | --- |
> | sick | 70 | 30 | 100 |
> | healthy | 180 | 720 | 900 |
>
> (a) $P(+)=0.25$  (b) $P(\text{sick}\mid +)=0.7$  (c) The specificity is 0.8.  (d) $P(\text{sick}\mid -)=0.04$

> [twin 8]
> Which statements about this table are true?
>
> | | + | − | all |
> | --- | --- | --- | --- |
> | sick | 150 | 100 | 250 |
> | healthy | 60 | 690 | 750 |
>
> (a) $P(+)=0.21$  (b) $P(\text{sick}\mid +)=0.21$  (c) The sensitivity is 0.71.  (d) The specificity is 0.92.
> Answer: **(a), (d)** $210/1000=0.21$ and $690/750=0.92$. The sensitivity is $150/250=0.6$, and $P(\text{sick}\mid +)=150/210\approx0.71$.

#### Check answers · Two groups, two kinds of mistake

1. **(b)** $40/1000=0.04$.
2. **(d)** $54/60=0.9$.
3. **(a)** $1-0.93=0.07$. Both shares are taken among the healthy people only.
4. **(c)** The group after the bar is the group you divide by: the sick people.

### The base rate decides

The table is the same calculation as **Bayes' formula**: ==the wanted path divided by the sum of all paths that end in a positive result.== With shares instead of counts you do not need the 1000 people.

![Two paths lead to one flag; one of them is coloured.](assets/term-cues/bayes-formula.jpg)

> [look] From three known numbers to the answer
> Let the base rate be $\qa{p}$, the sensitivity $\qb{s}$ and the false positive rate $\qc{f}$. A positive result is reached on two paths: the person is sick and positive, or healthy and positive.
> $$P(+)=\qa{p}\,\qb{s}+(1-\qa{p})\,\qc{f}.$$
> The question asks for the sick among the positive people, so we divide the first path by both paths:
> $$P(\text{sick}\mid+)=\frac{\qa{p}\,\qb{s}}{\qa{p}\,\qb{s}+(1-\qa{p})\,\qc{f}}.$$
> <->
> ![A tree with two branches, sick and healthy; each splits into positive and negative.](assets/setup-tree.png)
> <#>
> Base rate [[a:0.04]], sensitivity [[b:0.75]], false positive rate [[c:0.125]]. Of 1000 people, [[b:30]] sick and [[c:120]] healthy people are positive, so [[b:30]] of [[d:150]] positive people are sick: 0.2.
>
> **Multiply** along each path, **add** the paths that end in +, then **divide**.

Now keep the test and make the disease rare. The healthy group becomes very large, so even a small false positive rate gives many wrong alarms.

> [graph] ppv The same test, another base rate

> [check 9]
> The test stays the same, and the base rate falls. What happens to $P(\text{sick}\mid +)$?
> (a) It rises.  (b) It stays the same.  (c) It falls.  (d) It becomes the sensitivity.

> [twin 9]
> The test stays the same, and the base rate rises. What happens to $P(\text{sick}\mid +)$?
> (a) It stays the same.  (b) It falls.  (c) It becomes 0.  (d) It rises.
> Answer: **(d)** There are more sick and fewer healthy people, so more of the positive people are sick.

> [check 10]
> Base rate 0.01, sensitivity 0.9, false positive rate 0.09. What is $P(\text{sick}\mid +)$, to two decimals?
> (a) 0.90  (b) 0.91  (c) 0.01  (d) 0.09

> [twin 10]
> Base rate 0.02, sensitivity 0.95, false positive rate 0.05. What is $P(\text{sick}\mid +)$, to two decimals?
> (a) 0.28  (b) 0.95  (c) 0.02  (d) 0.72
> Answer: **(a)** $\frac{0.019}{0.019+0.049}=\frac{0.019}{0.068}\approx0.28$.

> [check 11]
> The base rate is 0.2. A bad test is positive for 30% of the sick and for 30% of the healthy people. What is $P(\text{sick}\mid +)$?
> (a) 0.2  (b) 0.3  (c) 0.06  (d) 0.5

> [twin 11]
> The base rate is 0.4. A bad test is positive for 60% of the sick and for 60% of the healthy people. What is $P(\text{sick}\mid +)$?
> (a) 0.6  (b) 0.4  (c) 0.24  (d) 0.5
> Answer: **(b)** $\frac{0.24}{0.24+0.36}=0.4$. The test treats both groups alike, so it tells you nothing.

> [check 12]
> Base rate 0.1, sensitivity 0.6, false positive rate 0. What is $P(\text{sick}\mid +)$?
> (a) 0.6  (b) 1  (c) 0.1  (d) 0.06

> [twin 12]
> Base rate 0.5, sensitivity 0.6, false positive rate 0. What is $P(\text{sick}\mid -)$, to two decimals?
> (a) 0.40  (b) 0  (c) 0.29  (d) 0.50
> Answer: **(c)** Of 1000 people, 200 sick and 500 healthy people are negative: $200/700\approx0.29$.

A second test starts where the first one ended. The **updated base rate** is ==the probability after the first result, used as the base rate for the next test.== This is right when the two results are independent inside each group.

![A ball rolls from one step down to the next and starts again there.](assets/term-cues/updated-base-rate.jpg)

> [check 13]
> After one positive result the probability is 0.6. A second, independent test has the sensitivity 0.9 and the false positive rate 0.15. It is positive too. What is the probability now?
> (a) 0.6  (b) 0.81  (c) 0.9  (d) 0.36

> [twin 13]
> After one positive result the probability is 0.28. A second, independent test has the sensitivity 0.7 and the false positive rate 0.2. It is positive too. What is the probability now, to two decimals?
> (a) 0.49  (b) 0.28  (c) 0.70  (d) 0.58
> Answer: **(d)** $\frac{0.28\cdot0.7}{0.28\cdot0.7+0.72\cdot0.2}=\frac{0.196}{0.340}\approx0.58$.

#### Check answers · Count 1000 people

5. **(b)** 100 people are sick, and $0.7\cdot100=70$ of them are positive.
6. **(d)** 900 people are healthy, and $0.2\cdot900=180$ of them are positive.
7. **(a)** $70/(70+180)=70/250=0.28$.
8. **(a), (c), (d)** $250/1000=0.25$, $720/900=0.8$ and $30/750=0.04$. The 0.7 is the sensitivity; $P(\text{sick}\mid +)=0.28$.

## Practice

1. [NAT] Line A makes 60% of all parts of a factory, and 3% of its parts are defective. Line B makes 40%, and 8% of its parts are defective. One part is taken at random and is defective. The probability that line B made it is ______ . (Rounded off to two decimal places)
   Answer: 0.64
   Hint: Follow each line to a defective part: its share of the parts times its share of defects. Then ask which share of all these paths belongs to line B.
   Solution: **Paths to "defective".** Line A: $0.6\cdot0.03=0.018$. Line B: $0.4\cdot0.08=0.032$. **All defective parts.** $0.018+0.032=0.050$. **Divide.** $0.032/0.050=\mathbf{0.64}$.
1b. [NAT] Line A makes 70% of all parts of a factory, and 2% of its parts are defective. Line B makes 30%, and 7% of its parts are defective. One part is taken at random and is defective. The probability that line B made it is ______ . (Rounded off to two decimal places)
   Answer: 0.60
   Solution: **Paths to "defective".** Line A: $0.7\cdot0.02=0.014$. Line B: $0.3\cdot0.07=0.021$. **All defective parts.** $0.035$. **Divide.** $0.021/0.035=\mathbf{0.60}$.
2. [NAT] A disease has the base rate 0.25. A test has the sensitivity 0.84 and the specificity 0.88. A person gets a negative result. The probability that this person has the disease is ______ . (Rounded off to two decimal places)
   Answer: 0.06
   Hint: The group you divide by is named by the result. Count the sick and the healthy people who get a negative result among 1000.
   Solution: **1000 people.** 250 are sick, and $0.16\cdot250=40$ of them are negative. 750 are healthy, and $0.88\cdot750=660$ of them are negative. **Divide by all negative people.** $40/700\approx\mathbf{0.06}$.
   ![A tree for 1000 people: the sick and the healthy, and in each group the negative results.](assets/sol-negative.png)
2b. [NAT] A disease has the base rate 0.2. A test has the sensitivity 0.85 and the specificity 0.9. A person gets a negative result. The probability that this person has the disease is ______ . (Rounded off to two decimal places)
   Answer: 0.04
   Solution: **1000 people.** 200 are sick, and $0.15\cdot200=30$ of them are negative. 800 are healthy, and $0.9\cdot800=720$ of them are negative. **Divide by all negative people.** $30/750=\mathbf{0.04}$.
3. [MSQ] 2000 people take a test. The base rate is 0.05, the sensitivity 0.96 and the specificity 0.92. The counts agree exactly with these shares. Which of the following statements is/are correct?
   (A) Among the positive people, more are healthy than sick
   (B) $P(\text{sick}\mid +)=0.96$
   (C) $P(+)=0.124$
   (D) $P(\text{sick}\mid -)<0.01$
   Answer: A, C, D
   Hint: Fill the count table first: the sick and the healthy people, then the two results in each row. Judge each statement from the table only.
   Solution: **Counts.** 100 sick: 96 positive, 4 negative. 1900 healthy: 152 positive, 1748 negative. **(A)** $152>96$: true. **(B)** $96/248\approx0.39$: false; 0.96 is the sensitivity. **(C)** $248/2000=0.124$: true. **(D)** $4/1752\approx0.002$: true. Answer **(A), (C), (D)**.
3b. [MSQ] 1000 people take a test. The base rate is 0.5, the sensitivity 0.7 and the specificity 0.9. The counts agree exactly with these shares. Which of the following statements is/are correct?
   (A) $P(+)=0.4$
   (B) $P(\text{sick}\mid +)=0.875$
   (C) $P(\text{sick}\mid -)=0.3$
   (D) $P(\text{healthy}\mid +)=0.1$
   Answer: A, B
   Solution: **Counts.** 500 sick: 350 positive, 150 negative. 500 healthy: 50 positive, 450 negative. **(A)** $400/1000=0.4$: true. **(B)** $350/400=0.875$: true. **(C)** $150/600=0.25$: false. **(D)** $50/400=0.125$: false; 0.1 is the false positive rate. Answer **(A), (B)**.
4. [MCQ] A test has the sensitivity 0.9 and the false positive rate 0.1. For which base rate is $P(\text{sick}\mid +)$ exactly $\frac12$?
   (A) 0.5
   (B) 0.1
   (C) 0.9
   (D) 0.01
   Answer: B
   Hint: A share of one half means that two counts are equal. Write both paths to a positive result with the base rate $p$.
   Solution: **One half** means that both paths to a positive result are equal: $0.9\,p=0.1\,(1-p)$. So $p=0.1$. Answer **(B)**.
4b. [MCQ] A test has the sensitivity 0.8 and the false positive rate 0.2. For which base rate is $P(\text{sick}\mid +)$ exactly $\frac12$?
   (A) 0.8
   (B) 0.5
   (C) 0.04
   (D) 0.2
   Answer: D
   Solution: **One half** means that both paths to a positive result are equal: $0.8\,p=0.2\,(1-p)$. So $p=0.2$. Answer **(D)**.

#### Check answers · The base rate decides

9. **(c)** There are fewer sick and more healthy people, so more of the positive results are wrong alarms.
10. **(d)** $\frac{0.009}{0.009+0.0891}=\frac{0.009}{0.0981}\approx0.09$. Nine of ten positive people are healthy.
11. **(a)** $\frac{0.06}{0.06+0.24}=0.2$. The test treats both groups alike, so it tells you nothing.
12. **(b)** No healthy person is positive, so every positive person is sick.
13. **(c)** $\frac{0.6\cdot0.9}{0.6\cdot0.9+0.4\cdot0.15}=\frac{0.54}{0.60}=0.9$.
