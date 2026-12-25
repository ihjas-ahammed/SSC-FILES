# One split for each training sample

## Previous-year question

Consider that you are training a classifier for a 10-class classification problem. Each input is represented as a 512-dimensional vector. There are 1000 samples, out of which first 100 will be used for testing.

Let Leave-One-Out-Cross-Validation (LOOCV) be used for selection of the classifier model before testing.

Which of the following options is the correct number of validation splits that will be generated?

- (A) 10
- (B) 512
- (C) 900
- (D) 1000

## Reading

### What each sample is for

A **sample** is ==one row of the data table: one input together with its label.== The input is a list of numbers, a vector. The number of entries in it is the *dimension*. The label is the answer that belongs to the input. In a classification problem the label is one of a few *classes*, and a *classifier* is a rule that takes an input and gives a class.

![Six bars in a stack; one whole bar glows amber.](assets/term-cues/sample.jpg)

> [see] Four samples of dimension 3, with two classes
> | Sample | Length | Width | Weight | Class |
> | --- | --- | --- | --- | --- |
> | 1 | 5 | 2 | 7 | cat |
> | 2 | 9 | 4 | 20 | dog |
> | 3 | 6 | 2 | 8 | cat |
> | 4 | 8 | 5 | 18 | dog |
> <->
> Samples: **4** (rows).
>
> Dimension: **3** (numbers in each input).
>
> Classes: **2**.
>
> These three counts have nothing to do with each other.

> [check 1]
> A data set has 200 samples. Each input is a vector of 30 numbers and has one of 4 labels. How many rows does its data table have?
> (a) 30  (b) 200  (c) 4  (d) 6000

> [twin 1]
> A data set has 150 samples. Each input is a vector of 8 numbers and has one of 3 labels. How many rows does its data table have?
> (a) 150  (b) 8  (c) 3  (d) 1200
> Answer: **(a)** One row for each sample: 150.

Some samples are put aside before any work starts. The **test set** is ==the group of samples that is used only once, at the very end, to judge the finished model.== It must not help to build or to choose the model. If it did, the final score would be too good to be true.

![A row of squares; the last two, in amber, stand behind a post.](assets/term-cues/test-set.jpg)

> [check 2]
> There are 500 samples, and the first 80 are kept for testing. How many samples may be used to build and to choose the model?
> (a) 500  (b) 80  (c) 580  (d) 420

> [twin 2]
> There are 900 samples, and the first 150 are kept for testing. How many samples may be used to build and to choose the model?
> (a) 150  (b) 900  (c) 750  (d) 1050
> Answer: **(c)** $900-150=750$.

The **training set** is ==the group of samples from which the model learns its own numbers.== *Training* means: choose the numbers inside the model (its *weights*) so that its answers on these samples are as right as possible. The samples themselves never change.

![A small robot looks at a board with a grid of squares.](assets/term-cues/training-set.jpg)

> [check 3]
> A model is $y=w_1x_1+w_2x_2$. Which numbers does training choose?
> (a) $x_1$ and $x_2$  (b) only $y$  (c) $w_1$ and $w_2$  (d) the test labels

> [twin 3]
> A model is $y=wx+b$. Which numbers does training choose?
> (a) $x$ and $y$  (b) $w$ and $b$  (c) only $x$  (d) the test labels
> Answer: **(b)** $w$ and $b$ are the numbers inside the model. $x$ and $y$ come from the samples.

A model can learn its training samples by heart. **Overfitting** means that ==the model is very good on its own training samples and much worse on new samples.== So the training error alone says little. The *error* is the part of the answers that is wrong.

![Five dots and one wild ribbon that bends through every one of them.](assets/term-cues/overfitting.jpg)

> [check 4]
> Which model overfits most?
> | Model | Error on training samples | Error on new samples |
> | --- | --- | --- |
> | A | 12% | 14% |
> | B | 1% | 30% |
> | C | 8% | 9% |
> | D | 25% | 27% |
> (a) A  (b) B  (c) C  (d) D

> [twin 4]
> Which model overfits most?
> | Model | Error on training samples | Error on new samples |
> | --- | --- | --- |
> | A | 20% | 22% |
> | B | 9% | 12% |
> | C | 15% | 16% |
> | D | 2% | 25% |
> (a) A  (b) B  (c) C  (d) D
> Answer: **(d)** The gap is $25-2=23$ points for D. The other gaps are 2, 3 and 1.

Often there are several *candidate models* (for example a small one, a medium one and a large one), and one must be chosen. The **validation set** is ==a group of samples that is not used for training and serves to compare the candidate models.== Choose the candidate with the lowest error on it. This choice is called *model selection*. The test set comes after it.

![Three robots in front of one small separate tray with three squares.](assets/term-cues/validation-set.jpg)

![Three robots with score columns; the lowest score wins the flag.](assets/teach-robots.jpg)

> [check 5]
> Which model do you select?
> | Model | Training error | Validation error |
> | --- | --- | --- |
> | A | 8% | 10% |
> | B | 1% | 18% |
> | C | 5% | 12% |
> | D | 14% | 15% |
> (a) A  (b) B  (c) C  (d) D

> [twin 5]
> Which model do you select?
> | Model | Training error | Validation error |
> | --- | --- | --- |
> | A | 3% | 21% |
> | B | 11% | 17% |
> | C | 9% | 13% |
> | D | 0% | 26% |
> (a) A  (b) B  (c) C  (d) D
> Answer: **(c)** The lowest validation error is 13%. The training errors do not decide.

### Every sample takes a turn

One fixed validation set wastes samples: they never train the model. If it is small, its error is also partly luck. The way out is to take turns.

A **fold** is ==one of the equal groups into which the training samples are cut.== With $N$ samples and $k$ folds, each fold holds $N/k$ samples.

![A long bar cut into five equal blocks; one is amber.](assets/term-cues/fold.jpg)

> [check 6]
> 120 samples are cut into 6 equal folds. How many samples are in one fold?
> (a) 6  (b) 114  (c) 20  (d) 100

> [twin 6]
> 150 samples are cut into 5 equal folds. How many samples are in one fold?
> (a) 30  (b) 5  (c) 145  (d) 120
> Answer: **(a)** $150/5=30$.

**k-fold cross-validation** works like this: ==each fold is the validation set once, while the other $k-1$ folds train the model.== One such division into a training part and a validation part is a *split*. There is one split for each fold, so there are $k$ splits, and the model is trained $k$ times from the start.

![Four bars of four blocks; the amber block moves one place in each bar.](assets/term-cues/cross-validation.jpg)

> [look] How many samples train the model in one split
> $$\begin{aligned}&\qa{N}=\qb{k}\cdot\qc{(N/k)} &&\text{all folds together}\\ &\text{validation: }\qc{N/k} &&\text{one fold}\\ &\text{training: }\qa{N}-\qc{N/k} &&\text{the other folds}\end{aligned}$$
> <->
> ![A grid of four splits: in each row a different quarter of the samples is the validation part.](assets/setup-folds.png)
> <#>
> [[a:12 samples]], [[b:4 folds]]: each fold has $12/4=$ [[c:3]] samples. Each split validates on [[c:3]] and trains on $12-3=9$.
>
> The two parts of a split always add up to all [[a:12]] samples.

> [check 7]
> 8-fold cross-validation runs on 160 samples. How many samples train the model in each split?
> (a) 20  (b) 160  (c) 8  (d) 140

> [twin 7]
> 10-fold cross-validation runs on 200 samples. How many samples train the model in each split?
> (a) 20  (b) 180  (c) 200  (d) 10
> Answer: **(b)** One fold has $200/10=20$ samples, so $200-20=180$ train the model.

> [check 8]
> In 5-fold cross-validation, in how many splits is one fixed sample used for training?
> (a) 4  (b) 5  (c) 1  (d) 0

> [twin 8]
> In 10-fold cross-validation, in how many splits is one fixed sample used for training?
> (a) 1  (b) 10  (c) 9  (d) 0
> Answer: **(c)** The sample validates once, with its own fold, and trains in the other 9 splits.

Each split gives one validation error. The **cross-validation error** of a candidate model is ==the mean of the errors of all splits.== The candidate with the smallest mean is selected.

![Four columns of different heights and one level bar at their mean height.](assets/term-cues/mean-error.jpg)

> [check 9]
> What is the cross-validation error?
> | Split | 1 | 2 | 3 | 4 |
> | --- | --- | --- | --- | --- |
> | Error | 0.10 | 0.20 | 0.30 | 0.20 |
> (a) 0.80  (b) 0.20  (c) 0.30  (d) 0.10

> [twin 9]
> What is the cross-validation error?
> | Split | 1 | 2 | 3 | 4 |
> | --- | --- | --- | --- | --- |
> | Error | 0.20 | 0.40 | 0.30 | 0.10 |
> (a) 1.00  (b) 0.40  (c) 0.30  (d) 0.25
> Answer: **(d)** The sum is $1.00$, and $1.00/4=0.25$.

#### Check answers · What each sample is for

1. **(b)** One row for each sample: 200. The dimension 30 gives the columns.
2. **(d)** $500-80=420$.
3. **(c)** $w_1$ and $w_2$ are the numbers inside the model. $x_1,x_2$ and $y$ come from the samples.
4. **(b)** The gap is $30-1=29$ points for B. The other gaps are 2, 1 and 2.
5. **(a)** The lowest validation error is 10%. B has the lowest training error, but that does not decide.

### Leave one out

Now make the folds as small as possible: one sample each. **Leave-one-out cross-validation** (LOOCV) is ==k-fold cross-validation with one sample in each fold.== So the number of folds is the number of samples, $k=N$.

![A ring of eight discs; one amber disc is moved out of the ring.](assets/term-cues/leave-one-out.jpg)

> [look] Count the splits of LOOCV
> $$\begin{aligned}&\qc{1}\text{ sample validates in each split} &&\text{the meaning of LOOCV}\\ &\text{each of the }\qa{N}\text{ samples validates once} &&\text{everyone takes a turn}\\ &\text{splits}=\qa{N}/\qc{1}=\qa{N} &&\text{one split for each sample}\\ &\text{training part}=\qa{N}-\qc{1} &&\text{all the others}\end{aligned}$$
> <->
> ![Nine rows of nine squares; in each row a different square is the one left out. A tenth square stands behind a wall.](assets/setup-loo.png)
> <#>
> 10 samples in the picture. [[d:1 test sample]] waits behind the wall, so [[a:9]] take part. LOOCV makes [[a:9]] splits. Each split validates on [[c:1]] sample and trains on 8.
>
> The test sample never takes a turn, so it is not counted.

> [check 10]
> LOOCV runs on 50 training samples. How many splits are there?
> (a) 1  (b) 49  (c) 25  (d) 50

> [twin 10]
> LOOCV runs on 75 training samples. How many splits are there?
> (a) 75  (b) 74  (c) 1  (d) 150
> Answer: **(a)** One split for each of the 75 samples.

> [check 11]
> LOOCV runs on 80 training samples. How many samples train the model in each split?
> (a) 1  (b) 80  (c) 79  (d) 40

> [twin 11]
> LOOCV runs on 64 training samples. How many samples train the model in each split?
> (a) 64  (b) 63  (c) 1  (d) 32
> Answer: **(b)** One sample validates, and the other 63 train the model.

**What the number of splits depends on.** It depends only on how many samples take part. The number of classes changes the labels, and the dimension changes the length of each input. Neither changes the number of rows. The test samples are taken out **first**.

> [check 12 msq]
> A data set has 300 samples with inputs of 40 numbers and 6 classes. 60 samples are kept for testing. LOOCV runs on the rest. Which statements are true?
> (a) There are 240 splits.  (b) There are 300 splits.  (c) Each split trains on 239 samples.  (d) With 12 classes there would be 480 splits.

> [twin 12]
> A data set has 400 samples with inputs of 25 numbers and 5 classes. 100 samples are kept for testing. LOOCV runs on the rest. Which statements are true?
> (a) There are 400 splits.  (b) Each split validates on 1 sample.  (c) Each split trains on 300 samples.  (d) There are 300 splits.
> Answer: **(b), (d)** $400-100=300$ samples take part, so there are 300 splits. Each trains on 299.

**With several candidate models**, every candidate goes through all splits. So the number of training runs is (number of candidates) × (number of splits). The number of splits stays the same.

> [check 13]
> LOOCV on 30 samples compares 4 candidate models. How many training runs are needed?
> (a) 30  (b) 120  (c) 34  (d) 116

> [twin 13]
> LOOCV on 20 samples compares 5 candidate models. How many training runs are needed?
> (a) 20  (b) 25  (c) 95  (d) 100
> Answer: **(d)** Each of the 5 candidates is trained 20 times: $5\cdot20=100$.

**Two simple classifiers to try by hand.** The *majority classifier* always answers with the class that is most frequent among its training samples. The *nearest-neighbour classifier* answers with the class of the training sample that lies closest to the input. In LOOCV the sample that is left out is **not** its own neighbour.

> [see] LOOCV of both classifiers on four samples on a line
> | $x$ | 1 | 2 | 4 | 9 |
> | --- | --- | --- | --- | --- |
> | Class | A | A | A | B |
> <->
> **Majority.** Leave out $x=1$: the rest is A, A, B, so the answer is A: right. The same for 2 and 4. Leave out $x=9$: the rest is A, A, A, so the answer is A: wrong. **1 error in 4 splits.**
>
> **Nearest neighbour.** Leave out 1: the nearest is 2 (A), right. Leave out 2: the nearest is 1 (A), right. Leave out 4: the nearest is 2 (A), right. Leave out 9: the nearest is 4 (A), wrong. **1 error in 4 splits.**

> [check 14]
> The training labels are A five times and B two times. In how many of the 7 splits of LOOCV does the majority classifier make an error?
> (a) 5  (b) 7  (c) 2  (d) 0

> [twin 14]
> The training labels are A three times and B six times. In how many of the 9 splits of LOOCV does the majority classifier make an error?
> (a) 6  (b) 0  (c) 9  (d) 3
> Answer: **(d)** The rest always has more B than A, so the answer is always B. It is wrong for the 3 samples of class A.

```python
# LOOCV of the majority classifier: change the labels and run it again
labels = ["A", "A", "A", "A", "A", "B", "B"]
errors = 0
for i in range(len(labels)):            # one split for each sample
    rest = labels[:i] + labels[i + 1:]  # train on all the others
    answer = max(set(rest), key=rest.count)
    if answer != labels[i]:
        errors += 1
print("splits:", len(labels), " errors:", errors)
```

#### Check answers · Every sample takes a turn

6. **(c)** $120/6=20$.
7. **(d)** One fold has $160/8=20$ samples, so $160-20=140$ train the model.
8. **(a)** The sample validates once, with its own fold, and trains in the other 4 splits.
9. **(b)** The sum is $0.80$, and $0.80/4=0.20$.

## Practice

1. [NAT] A data set has 1200 samples, and each input has 20 numbers. 20 percent of the samples are kept for testing. The number of neighbours $k$ of a classifier is chosen from $\{1,3,5,7,9\}$ by LOOCV on the remaining samples. The total number of training runs is ______ .
   Answer: 4800
   Solution: **Take out the test samples.** 20 percent of 1200 is 240, so $1200-240=960$ samples take part. **Splits.** LOOCV makes one split for each of them: 960. **Candidates.** There are 5 values of $k$, and each goes through all splits: $5\cdot960=\mathbf{4800}$. The 20 numbers of an input play no part.
1b. [NAT] A data set has 800 samples, and each input has 50 numbers. 25 percent of the samples are kept for testing. The number of neighbours $k$ of a classifier is chosen from $\{1,3,5,7\}$ by LOOCV on the remaining samples. The total number of training runs is ______ .
   Answer: 2400
   Solution: **Take out the test samples.** 25 percent of 800 is 200, so 600 samples take part. **Splits.** 600. **Candidates.** 4 values of $k$: $4\cdot600=\mathbf{2400}$.
2. [NAT] Six training samples lie on a line. The nearest-neighbour classifier (one neighbour, distance $\lvert x-x'\rvert$) is judged by LOOCV. The number of samples that it classifies wrongly is ______ .
   | $x$ | 1 | 2 | 5 | 6 | 9 | 11 |
   | --- | --- | --- | --- | --- | --- | --- |
   | Class | P | P | Q | P | Q | Q |
   Answer: 2
   Solution: **Leave each sample out and find its nearest neighbour.** 1 → 2 (P), right. 2 → 1 (P), right. 5 → 6 (P), but its class is Q: wrong. 6 → 5 (Q), but its class is P: wrong. 9 → 11 (distance 2; 6 is at distance 3), class Q: right. 11 → 9 (Q), right. **Count.** The number of errors is $\mathbf{2}$.
2b. [NAT] Six training samples lie on a line. The nearest-neighbour classifier (one neighbour, distance $\lvert x-x'\rvert$) is judged by LOOCV. The number of samples that it classifies wrongly is ______ .
   | $x$ | 1 | 3 | 4 | 8 | 10 | 13 |
   | --- | --- | --- | --- | --- | --- | --- |
   | Class | P | Q | Q | P | P | P |
   Answer: 1
   Solution: **Leave each sample out and find its nearest neighbour.** 1 → 3 (Q), but its class is P: wrong. 3 → 4 (Q), right. 4 → 3 (Q), right. 8 → 10 (P), right. 10 → 8 (P), right. 13 → 10 (P), right. **Count.** The number of errors is $\mathbf{1}$.
3. [MSQ] 10-fold cross-validation and LOOCV are both run on the same 200 training samples with one candidate model. Each input has 64 numbers. Which of the following statements is/are correct?
   (A) LOOCV trains the model 20 times as often as 10-fold cross-validation
   (B) In 10-fold cross-validation each split trains on 180 samples
   (C) In LOOCV each split trains on 200 samples
   (D) With inputs of 128 numbers, LOOCV would make 400 splits
   Answer: A, B
   Solution: **LOOCV.** 200 splits, each trains on 199 samples. **10-fold.** 10 splits, each fold has 20 samples, so each split trains on 180. **Compare.** $200/10=20$: (A) is true, and (B) is true. (C) is false: the sample that validates does not train. (D) is false: the dimension does not change the number of samples. Answer **(A), (B)**.
3b. [MSQ] 5-fold cross-validation and LOOCV are both run on the same 100 training samples with one candidate model. There are 3 classes. Which of the following statements is/are correct?
   (A) In 5-fold cross-validation each split validates on 5 samples
   (B) In LOOCV each split trains on 99 samples
   (C) LOOCV makes 300 splits
   (D) In both methods every sample validates exactly once
   Answer: B, D
   Solution: **5-fold.** Each fold has $100/5=20$ samples: (A) is false. **LOOCV.** 100 splits, each trains on 99 samples: (B) is true, and (C) is false, because the classes do not count. **Turns.** Each sample is in exactly one fold, and each fold validates once: (D) is true. Answer **(B), (D)**.
4. [MCQ] A training set has 10 samples, 5 of class P and 5 of class Q. The majority classifier always answers with the class that is most frequent in its training part. What is its accuracy (the part of right answers) in LOOCV?
   (A) 0.5
   (B) 1
   (C) 0
   (D) 0.9
   Answer: C
   Solution: **Leave out a sample of class P.** The rest has 4 of P and 5 of Q, so the answer is Q: wrong. **Leave out a sample of class Q.** The rest has 5 of P and 4 of Q, so the answer is P: wrong. Every split is wrong, so the accuracy is 0. Answer **(C)**.
4b. [MCQ] A training set has 12 samples, 7 of class P and 5 of class Q. The majority classifier always answers with the class that is most frequent in its training part. What is its accuracy (the part of right answers) in LOOCV?
   (A) $\tfrac{5}{12}$
   (B) $\tfrac{7}{12}$
   (C) $\tfrac{1}{2}$
   (D) 0
   Answer: B
   Solution: **Leave out a sample of class P.** The rest has 6 of P and 5 of Q, so the answer is P: right. **Leave out a sample of class Q.** The rest has 7 of P and 4 of Q, so the answer is P: wrong. 7 of the 12 splits are right. Answer **(B)**.

#### Check answers · Leave one out

10. **(d)** One split for each of the 50 samples.
11. **(c)** One sample validates, and the other 79 train the model.
12. **(a), (c)** $300-60=240$ samples take part, so there are 240 splits, and each trains on 239. The classes and the 40 numbers change nothing.
13. **(b)** Each of the 4 candidates is trained 30 times: $4\cdot30=120$.
14. **(c)** The rest always has more A than B, so the answer is always A. It is wrong for the 2 samples of class B.
