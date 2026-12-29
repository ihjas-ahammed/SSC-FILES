# Divide by the row or by the column

## Previous-year question

Consider that 20 stories of Author X and 10 stories of Author Y were kept together without mentioning the names of the authors. A classifier was then asked to predict the author (X or Y) of each of these stories. Let, out of X's stories, 6 were classified as that of Y. On the other hand, out of Y's stories, 2 were classified as that of X.

Considering X and Y as two classes, which of the following statements is/are true?

- (A) Accuracy of the classifier is 11/15.
- (B) Precision of Class X is higher than the Precision of Class Y.
- (C) Recall of Class X is higher than the Recall of Class Y.
- (D) Accuracy of the classifier is 14/15.

## Reading

### Put every answer into a table

A classifier gives each item a class. Each item also has a true class. So every item has two labels, and we count the pairs.

A **confusion matrix** is ==a table that counts the items by true class and by predicted class.== In this reading a row is a true class and a column is a predicted class. Some books turn the table, so always read the labels first.

![A tray with two rows and two columns of cups with balls.](assets/term-cues/confusion-matrix.jpg)

> [see] 60 pictures of cats and dogs
> | true ↓ said → | cat | dog | all |
> | --- | --- | --- | --- |
> | cat | 36 | 4 | 40 |
> | dog | 12 | 8 | 20 |
> | all | 48 | 12 | 60 |
> <->
> **Row cat:** there are 40 real cats, and 4 of them were called dog.
>
> **Column cat:** 48 pictures were called cat, and 12 of them are really dogs.

> [check 1]
> Look at the table of the 60 pictures. How many dogs were called cat?
> (a) 4  (b) 8  (c) 12  (d) 48

> [twin 1]
> Look at the table of the 60 pictures. How many cats were called dog?
> (a) 4  (b) 12  (c) 36  (d) 8
> Answer: **(a)** Row cat, column dog: 4.

A question often gives only the mistakes. The **correct cell** of a class is ==the count of its items that were predicted right: the class total minus its mistakes.== The correct cells stand on the main diagonal of the table.

![A small tray; the cups on the diagonal are coloured.](assets/term-cues/correct-cell.jpg)

> [check 2]
> 50 emails are spam. 9 of them were classified as normal. How many spam emails were classified right?
> (a) 9  (b) 41  (c) 50  (d) 59

> [twin 2]
> 35 emails are normal. 6 of them were classified as spam. How many normal emails were classified right?
> (a) 6  (b) 41  (c) 35  (d) 29
> Answer: **(d)** $35-6=29$.

**Accuracy** is ==the number of right predictions divided by the number of all items.== For the pictures it is $\frac{36+8}{60}\approx0.73$. The error rate is the rest, 1 minus the accuracy.

![A target; most of the arrows are inside the ring.](assets/term-cues/accuracy.jpg)

> [check 3]
> 41 of 50 items of class A and 23 of 30 items of class B are predicted right. What is the accuracy?
> (a) 0.8  (b) 0.82  (c) 0.77  (d) 0.2

> [twin 3]
> 45 of 60 items of class A and 25 of 40 items of class B are predicted right. What is the accuracy?
> (a) 0.75  (b) 0.3  (c) 0.7  (d) 0.63
> Answer: **(c)** $\frac{45+25}{100}=0.7$.

Accuracy alone can hide a bad classifier. The **majority baseline** is ==the accuracy you get when you always say the largest class.== A useful classifier must be better than this number.

![A stamp gives the same mark to every ball in a row.](assets/term-cues/majority-baseline.jpg)

> [check 4]
> 90 items are of class A and 10 of class B. A program always says A. What is its accuracy?
> (a) 0.5  (b) 0.1  (c) 1  (d) 0.9

> [twin 4]
> 120 items are of class A and 30 of class B. A program always says A. What is its accuracy?
> (a) 0.5  (b) 0.8  (c) 0.2  (d) 1
> Answer: **(b)** $120/150=0.8$, but it never finds an item of class B.

### Recall goes along the row, precision along the column

Now look at one class at a time. The same correct cell is divided by two different totals.

The **recall** of a class is ==its correct cell divided by its row total, all items that really are in this class.== It answers: how many of the real cats did we find? For cats it is $36/40=0.9$.

![A net over one row of balls; one ball is outside.](assets/term-cues/recall.jpg)

The **precision** of a class is ==its correct cell divided by its column total, all items that were predicted as this class.== It answers: when the program says cat, how often is it right? For cats it is $36/48=0.75$.

![A basket with a label; one ball in it has the wrong colour.](assets/term-cues/precision.jpg)

![One cup of a tray; an arrow runs along its row and another one down its column.](assets/teach-row-column.jpg)

> [look] One cell, two totals
> Call the correct cell of a class $\qa{c}$, the other items of its row $m$ and the other items of its column $w$. The row holds all items that really are in the class, so
> $$\text{recall}=\frac{\qa{c}}{\qb{c+m}}.$$
> The column holds all items that were said to be in the class, so
> $$\text{precision}=\frac{\qa{c}}{\qc{c+w}}.$$
> Both have the same top. So the precision is the larger one exactly when $w<m$.
> <->
> ![A table of spam and normal emails; the first row and the first column are framed.](assets/setup-row-column.png)
> <#>
> Spam: [[a:21]] found, 7 missed, 3 normal emails marked. Recall [[a:21]] / [[b:28]] = 0.75, precision [[a:21]] / [[c:24]] = 0.875.
>
> **Recall** divides by what is **true**, **precision** divides by what was **said**.

> [check 5]
> Rows are true classes. What is the recall of A?
>
> | | A | B |
> | --- | --- | --- |
> | A | 24 | 6 |
> | B | 8 | 12 |
>
> (a) 0.75  (b) 0.8  (c) 0.72  (d) 0.6

> [twin 5]
> Rows are true classes. What is the recall of B?
>
> | | A | B |
> | --- | --- | --- |
> | A | 24 | 6 |
> | B | 8 | 12 |
>
> (a) 0.67  (b) 0.8  (c) 0.72  (d) 0.6
> Answer: **(d)** Row B: $12/(8+12)=0.6$.

> [check 6]
> Rows are true classes. What is the precision of A?
>
> | | A | B |
> | --- | --- | --- |
> | A | 24 | 6 |
> | B | 8 | 12 |
>
> (a) 0.8  (b) 0.6  (c) 0.75  (d) 0.72

> [twin 6]
> Rows are true classes. What is the precision of B, to two decimals?
>
> | | A | B |
> | --- | --- | --- |
> | A | 24 | 6 |
> | B | 8 | 12 |
>
> (a) 0.67  (b) 0.60  (c) 0.33  (d) 0.72
> Answer: **(a)** Column B: $12/(6+12)\approx0.67$.

> [check 7]
> By which number do you divide for the precision of class B?
> (a) All items that really are B  (b) All items  (c) All right predictions  (d) All items that were predicted as B

> [twin 7]
> By which number do you divide for the recall of class B?
> (a) All items that were predicted as B  (b) All items that really are B  (c) All right predictions  (d) All items
> Answer: **(b)** Recall asks how many of the real B items were found.

> [check 8 msq]
> Rows are true classes. Which statements are true?
>
> | | P | N |
> | --- | --- | --- |
> | P | 18 | 2 |
> | N | 12 | 28 |
>
> (a) The recall of P is 0.9.  (b) The precision of P is 0.9.  (c) For N, the precision is higher than the recall.  (d) The accuracy is 0.9.

> [twin 8]
> Rows are true classes. Which statements are true?
>
> | | P | N |
> | --- | --- | --- |
> | P | 21 | 9 |
> | N | 3 | 27 |
>
> (a) The recall of P is 0.875.  (b) The precision of P is 0.875.  (c) The recall of N is 0.9.  (d) The precision of N is 0.9.
> Answer: **(b), (c)** $21/24=0.875$ and $27/30=0.9$. The recall of P is $21/30=0.7$, the precision of N is $27/36=0.75$.

#### Check answers · Put every answer into a table

1. **(c)** Row dog, column cat: 12.
2. **(b)** $50-9=41$.
3. **(a)** $\frac{41+23}{80}=0.8$.
4. **(d)** $90/100=0.9$, but it never finds an item of class B.

### One number for a class, one number for all classes

A classifier often gives a score and says "B" when the score is above a limit. The **decision threshold** is ==this limit: a higher one gives fewer items the label B.== Then the items that still get B are usually the clear ones, so the precision of B usually rises. The recall of B cannot rise, because no new B item is found.

![A bar across a row of posts; only the tall ones reach it.](assets/term-cues/decision-threshold.jpg)

> [graph] threshold The limit, precision and recall

> [check 9]
> A program now says B only when it is very sure. Which number usually rises?
> (a) The precision of B  (b) The recall of B  (c) The number of real B items  (d) The number of items called B

> [twin 9]
> A program now says B more easily: all old B predictions stay, and new ones are added. Which number cannot fall?
> (a) The precision of B  (b) The accuracy  (c) The recall of B  (d) The precision of A
> Answer: **(c)** The B items that were found stay found, and the row total does not change.

The **F1 score** is ==one number made of precision $P$ and recall $R$: $F_1=\frac{2PR}{P+R}$.== It is never above their mean, so it lies nearer to the smaller of the two.

![Two weights hang on one beam.](assets/term-cues/f1-score.jpg)

> [check 10]
> A class has the precision 0.6 and the recall 0.9. What is its F1 score?
> (a) 0.75  (b) 0.54  (c) 0.72  (d) 0.6

> [twin 10]
> A class has the precision 0.5 and the recall 0.8. What is its F1 score, to two decimals?
> (a) 0.65  (b) 0.62  (c) 0.40  (d) 0.50
> Answer: **(b)** $\frac{2\cdot0.5\cdot0.8}{1.3}=\frac{0.8}{1.3}\approx0.62$.

The **macro average** is ==the plain mean of a number over the classes: every class counts the same, large or small.==

![Three bowls of different size, each with one flag of the same size.](assets/term-cues/macro-average.jpg)

> [check 11]
> The recall of cats is 0.9 and the recall of dogs is 0.4. What is the macro average of the recall?
> (a) 0.9  (b) 0.36  (c) 0.73  (d) 0.65

> [twin 11]
> The recall of class A is 0.6 and the recall of class B is 0.9. What is the macro average of the recall?
> (a) 0.75  (b) 0.54  (c) 0.72  (d) 0.9
> Answer: **(a)** $(0.6+0.9)/2=0.75$. The sizes of the classes play no part.

> [check 12]
> There are 30 real A and 20 real B items. 25 items were predicted as A, and the precision of A is 0.8. What is the accuracy?
> (a) 0.8  (b) 0.7  (c) 0.67  (d) 0.75

> [twin 12]
> There are 40 real A and 20 real B items. 36 items were predicted as A, and the precision of A is 0.75. What is the accuracy, to two decimals?
> (a) 0.75  (b) 0.68  (c) 0.60  (d) 0.63
> Answer: **(d)** $0.75\cdot36=27$ A items are right, and 9 B items were called A. So $20-9=11$ B items are right: $38/60\approx0.63$.

With three classes nothing changes: recall uses the row, precision the column.

> [check 13]
> Rows are true classes. What is the precision of Y?
>
> | | X | Y | Z |
> | --- | --- | --- | --- |
> | X | 8 | 1 | 1 |
> | Y | 2 | 6 | 2 |
> | Z | 0 | 5 | 5 |
>
> (a) 0.5  (b) 0.6  (c) 0.63  (d) 0.4

> [twin 13]
> Rows are true classes. What is the precision of Z, to two decimals?
>
> | | X | Y | Z |
> | --- | --- | --- | --- |
> | X | 8 | 1 | 1 |
> | Y | 2 | 6 | 2 |
> | Z | 0 | 5 | 5 |
>
> (a) 0.50  (b) 0.60  (c) 0.63  (d) 0.80
> Answer: **(c)** Column Z: $5/(1+2+5)=5/8\approx0.63$.

#### Check answers · Recall goes along the row, precision along the column

5. **(b)** Row A: $24/(24+6)=0.8$.
6. **(c)** Column A: $24/(24+8)=0.75$.
7. **(d)** Precision asks how often the program is right when it says B.
8. **(a), (c)** The recall of P is $18/20=0.9$. For N the precision is $28/30\approx0.93$ and the recall $28/40=0.7$. The precision of P is $18/30=0.6$, the accuracy $46/60\approx0.77$.

## Practice

1. [MSQ] 40 items of class A and 20 items of class B are classified. 4 items of A were predicted as B, and 10 items of B were predicted as A. Which of the following statements is/are correct?
   (A) The accuracy is $\frac{23}{30}$
   (B) The precision of B is higher than the precision of A
   (C) The recall of A is higher than the recall of B
   (D) The error rate is $\frac{7}{30}$
   Answer: A, C, D
   Hint: Write the table first, with the correct cell of each class. Recall divides along a row and precision down a column.
   Solution: **Correct cells.** A: $40-4=36$. B: $20-10=10$. **(A)** $46/60=23/30$: true. **(B)** A: $36/46\approx0.78$; B: $10/14\approx0.71$: false. **(C)** $36/40=0.9$ and $10/20=0.5$: true. **(D)** $14/60=7/30$: true. Answer **(A), (C), (D)**.
1b. [MSQ] 25 items of class A and 50 items of class B are classified. 10 items of A were predicted as B, and 5 items of B were predicted as A. Which of the following statements is/are correct?
   (A) The accuracy is $\frac34$
   (B) The precision of B is higher than the precision of A
   (C) The recall of A is higher than the recall of B
   (D) More items were predicted as B than as A
   Answer: B, D
   Solution: **Correct cells.** A: $25-10=15$. B: $50-5=45$. **(A)** $60/75=4/5$: false. **(B)** B: $45/55\approx0.82$; A: $15/20=0.75$: true. **(C)** $15/25=0.6$ and $45/50=0.9$: false. **(D)** 55 and 20: true. Answer **(B), (D)**.
2. [NAT] A program marks 30 emails as spam, and 24 of them really are spam. It misses 26 other spam emails. The F1 score of the class spam is ______ . (Rounded off to two decimal places)
   Answer: 0.60
   Hint: You need the precision and the recall. Which total counts the emails that were marked, and which counts the spam emails that exist?
   Solution: **Precision.** $24/30=0.8$. **Recall.** $24/(24+26)=0.48$. **F1.** $\frac{2\cdot0.8\cdot0.48}{1.28}=\frac{0.768}{1.28}=\mathbf{0.60}$.
2b. [NAT] A program marks 40 emails as spam, and 30 of them really are spam. It misses 20 other spam emails. The F1 score of the class spam is ______ . (Rounded off to two decimal places)
   Answer: 0.67
   Solution: **Precision.** $30/40=0.75$. **Recall.** $30/(30+20)=0.6$. **F1.** $\frac{2\cdot0.75\cdot0.6}{1.35}=\frac{0.9}{1.35}\approx\mathbf{0.67}$.
3. [NAT] 50 of 200 emails are spam. For the class spam, the recall is 0.9 and the precision is 0.75. The accuracy of the classifier is ______ . (Rounded off to two decimal places)
   Answer: 0.90
   Hint: Fill the row of spam from the recall. Then use the precision to find how many emails were called spam.
   Solution: **Row spam.** $0.9\cdot50=45$ are found, 5 are missed. **Column spam.** $45/0.75=60$ emails were called spam, so 15 normal emails are among them. **Mistakes.** $5+15=20$. **Accuracy.** $180/200=\mathbf{0.90}$.
   ![The table of the 200 emails, with the two mistakes framed.](assets/sol-spam.png)
3b. [NAT] 60 of 300 emails are spam. For the class spam, the recall is 0.8 and the precision is 0.6. The accuracy of the classifier is ______ . (Rounded off to two decimal places)
   Answer: 0.85
   Solution: **Row spam.** $0.8\cdot60=48$ are found, 12 are missed. **Column spam.** $48/0.6=80$ emails were called spam, so 32 normal emails are among them. **Mistakes.** $12+32=44$. **Accuracy.** $256/300\approx\mathbf{0.85}$.
4. [MCQ] 5% of the items are positive. A program always says "negative". Which statement is correct?
   (A) The accuracy is 0.95 and the recall of the positive class is 0
   (B) The accuracy is 0.05 and the recall of the positive class is 0
   (C) The accuracy is 0.95 and the recall of the positive class is 1
   (D) The accuracy is 0.5 and the recall of the positive class is 0
   Answer: A
   Hint: Look at what a program that never says "positive" does with the positive items, and at what share of all items it still gets right.
   Solution: **Accuracy.** All negative items are right: 0.95. **Recall of positive.** No positive item is found: 0. Answer **(A)**.
4b. [MCQ] 8% of the items are positive. A program always says "positive". Which statement about the positive class is correct?
   (A) The recall is 0.08 and the precision is 1
   (B) The recall is 1 and the precision is 0.92
   (C) The recall is 1 and the precision is 0.08
   (D) The recall is 0 and the precision is 0.08
   Answer: C
   Solution: **Recall.** Every positive item is found: 1. **Precision.** All items are called positive, and 8% of them are: 0.08. Answer **(C)**.

#### Check answers · One number for a class, one number for all classes

9. **(a)** Fewer items are called B, and they are usually the clear ones. The recall cannot rise.
10. **(c)** $\frac{2\cdot0.6\cdot0.9}{1.5}=\frac{1.08}{1.5}=0.72$.
11. **(d)** $(0.9+0.4)/2=0.65$. The accuracy of the 60 pictures is 0.73, because there are more cats.
12. **(b)** $0.8\cdot25=20$ A items are right, and 5 B items were called A. So $20-5=15$ B items are right: $35/50=0.7$.
13. **(a)** Column Y: $6/(1+6+5)=6/12=0.5$. The 0.6 is the recall.
