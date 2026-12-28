# Spaced practice — come back to it {tab=SPACED}

A topic stays only if you **recall it again after a gap**, and each return should come a little later than the one before. Mix the topics in one sitting: a mixed set trains you to pick the method, which a block of one topic does not. Every item here has a hint and a twin and is graded by the topic's Evaluate button.

## C1 · The return schedule {disc=Plan | q=Monday 28 December 2026 is day 0}

### When to come back

| Date | Gap | What to do | Time |
| --- | --- | --- | --- |
| Tue 29 Dec | +1 day | Set S1 (Week 4 recall), untimed. Mark each miss. | 30 min |
| Thu 31 Dec | +3 days | Week 3 retest: the 34 wrong items of the Week 3 paper (list in C4), at 1.5 min each, in `/review/gate-3/`. Section B3 first. | 50 min |
| Mon 4 Jan | +7 days | Set S2 (keep-alive), timed. Redo the S1 items you marked. Then Sets 1–2 of the Week 4 practice paper. | 60 min |
| Mon 11 Jan | +14 days | Sets S1 and S2 again, mixed, timed. Sets 3–6 of the Week 4 practice paper. | 90 min |
| Mon 25 Jan | +28 days | One flagged problem of each Week 4 reading (Part A) and one question of each B section. | 60 min |

If the calculus items (B3) or the Gram matrix (3.4) still score under 60% on 4 January, redo that section's worked example and its new questions before the 11 January sitting.

:::theorem How to use a set
1. Cover the solutions. 2. Set a confidence dot for every item **before** you evaluate: green for sure, yellow for a guess with a reason, red for a blind guess. 3. A green dot on a wrong answer is the most useful result: write one line about it in the note. 4. At the next date, start with those. 5. Read all four options before you choose. In the Week 3 paper 15 of the 34 wrong answers were (A), and the right answer that was missed most often stood at (D).
:::

## C2 · Set S1: Week 4 recall {disc=Mixed | q=16 items, one per Week 4 reading, shuffled}

### Set S1

:::pq NAT|1.6|S1.1 · 4.4
The model $y=wx$ is fitted by least squares to the points $(1,2)$ and $(2,3)$. The best slope is $w=$ ______ (answer to one decimal place).
:::

:::ans Solution
**Two sums.** $\sum xy=8$ and $\sum x^2=5$. **Divide.** $w=\mathbf{1.6}$.
:::

:::hint
Two sums: $\sum xy$ and $\sum x^2$.
:::

:::pq MCQ|C|S1.2 · 1.2
What is certain after **one** pass of bubble sort from left to right on any list?

- (A) The first two keys are in order among themselves, and nothing else is certain
- (B) The smallest key stands at the front
- (C) The largest key stands at the end
- (D) Nothing is certain
:::

:::ans Solution
**Bubble sort** pushes the larger of two neighbours to the right, so the largest key rides to the end. **Selection sort** looks for the smallest key and swaps it to the front. **Insertion sort** is the one that orders the first two keys. Answer **(C)**.
:::

:::hint
Follow the largest key, and follow the smallest key.
:::

:::pq NAT|72|S1.3 · 3.1
5-fold cross-validation is run on 90 training samples. Each split trains the model on ______ samples.
:::

:::ans Solution
**One part** has $90/5=18$ samples. **The others train:** $90-18=\mathbf{72}$.
:::

:::hint
One part judges, the others train.
:::

:::pq NAT|5|S1.4 · 2.4
Let $A=\begin{bmatrix}2&0&0\\0&5&0\\0&0&3\end{bmatrix}$. The largest value of $x^TAx$ over all unit vectors $x\in\mathbb{R}^3$ is ______ .
:::

:::ans Solution
**A weighted mean.** The weights $x_1^2,x_2^2,x_3^2$ add up to 1, so $x^TAx$ is a weighted mean of 2, 5 and 3. **Largest.** Put all the weight on $\mathbf{5}$: the largest eigenvalue.
:::

:::hint
$x^TAx=2x_1^2+5x_2^2+3x_3^2$ with $x_1^2+x_2^2+x_3^2=1$.
:::

:::pq MCQ|A|S1.5 · 1.1
$S$ is **empty** and $R$ has 5 tuples. What does $\{t\mid t\in R\wedge\forall s\in S\,(s[A]=t[A])\}$ return?

- (A) Every tuple of $R$
- (B) No tuple
- (C) The query is not allowed
- (D) Only the tuples of $R$ that contain NULL
:::

:::ans Solution
**For all:** a tuple fails only through a counterexample in $S$, and an empty $S$ has none, so every tuple stays. **There is:** a tuple needs a witness in $S$, and an empty $S$ has none, so no tuple stays. Here the sign is $\forall$. Answer **(A)**.
:::

:::hint
“For all” needs no counterexample. “There is” needs a witness.
:::

:::pq NAT|21|S1.6 · 4.2
The number of **non-negative** integer solutions of $x_1+x_2+x_3=5$ is ______ .
:::

:::ans Solution
**Places.** 5 stars and 2 bars stand in 7 places. **Choose the bars.** $\binom{7}{2}=\mathbf{21}$.
:::

:::hint
Stars and bars: 5 stars and 2 bars.
:::

:::pq NAT|0.75|S1.7 · 3.3
Let $f(x)=\dfrac{1}{1+e^{-x}}$. The value of $f(0)+f'(0)$ is ______ .
:::

:::ans Solution
**Height.** $f(0)=\tfrac12$. **Slope.** $f'(0)=\tfrac12\cdot\tfrac12=\tfrac14$. **Together.** $0.5+0.25=\mathbf{0.75}$.
:::

:::hint
$f(0)=\tfrac1{1+1}$, and $f'=f(1-f)$.
:::

:::pq NAT|0|S1.8 · 2.1
The absolute **maximum** value of $f(x)=x^2-4x$ on $[0,3]$ is ______ .
:::

:::ans Solution
**Candidates.** $f(0)=0$, $f(2)=-4$, $f(3)=-3$. **Largest.** $\mathbf{0}$. The flat point $x=2$ is the minimum, so the maximum is at an end.
:::

:::hint
The parabola opens upwards. Can its flat point be the maximum?
:::

:::pq NAT|7|S1.9 · 4.1
The largest number of three-way comparisons that binary search makes in a sorted array of 100 keys is ______ .
:::

:::ans Solution
**Chain.** $100\to50\to25\to12\to6\to3\to1$. **Length.** $\mathbf{7}$, one comparison for each number.
:::

:::hint
Halve and round down until 1 is left. Count the numbers in the chain.
:::

:::pq MCQ|D|S1.10 · 1.3
$f'(x)=(x-2)^{2}(x-5)$. Where does $f$ have a local extreme value?

- (A) Only at $x=2$
- (B) At $x=2$ and at $x=5$
- (C) Only at $x=5$, a local maximum
- (D) Only at $x=5$, a local minimum
:::

:::ans Solution
**The square** $(x-2)^{2}$ never changes its sign: nothing at $2$. **The single factor** $(x-5)$ goes from $-$ to $+$ at $5$: a local minimum. Answer **(D)**.
:::

:::hint
Which factor changes its sign, and which does not?
:::

:::pq NAT|1|S1.11 · 3.4
$X$ is a $6\times4$ matrix of rank 3. The number of zero eigenvalues of $X^TX$, counted with multiplicity, is ______ .
:::

:::ans Solution
**Size.** $X^TX$ is $4\times4$. **Rank.** The same as that of $X$: 3. **Zero eigenvalues.** $4-3=\mathbf{1}$, because $X^TX$ is symmetric.
:::

:::hint
Which size has $X^TX$, and which rank?
:::

:::pq NAT|6|S1.12 · 2.2
The number of swaps of neighbours that insertion sort makes on $[4, 3, 2, 1]$ is ______ .
:::

:::ans Solution
**Swaps = inversions.** All $\tfrac{4\cdot3}2$ pairs are in the wrong order. **Count.** $\mathbf{6}$.
:::

:::hint
Count the pairs that stand in the wrong order.
:::

:::pq MCQ|B|S1.13 · 4.3
When may alpha-beta pruning stop reading the children of a **MAX** node?

- (A) As soon as one leaf was read
- (B) As soon as its value is $\ge\beta$
- (C) Never, only the root prunes
- (D) As soon as its value is $\le\alpha$
:::

:::ans Solution
**A MAX node** can only grow. Once it reaches $\beta$, the MIN node above will not choose it. **A MIN node** can only shrink. Once it falls to $\alpha$, the MAX node above will not choose it. Answer **(B)**.
:::

:::hint
What can the value of a MAX node still do when more children come?
:::

:::pq NAT|5|S1.14 · 1.4
The trace of $I_{6}-\tfrac1{6}\mathbf{1}\mathbf{1}^T$ is ______ .
:::

:::ans Solution
**Diagonal.** Each entry is $1-\tfrac1{6}$. **Add.** $6\left(1-\tfrac1{6}\right)=\mathbf{5}$.
:::

:::hint
What stands in each place of the diagonal?
:::

:::pq MCQ|D|S1.15 · 3.2
How does SQL read the condition `p AND q OR r`?

- (A) It is an error without brackets
- (B) `p AND (q OR r)`
- (C) From left to right, whatever the words are
- (D) `(p AND q) OR r`
:::

:::ans Solution
**AND binds before OR,** as multiplication comes before addition. **So** `p AND q OR r` means `(p AND q) OR r`. For the other meaning you must write the brackets. Answer **(D)**.
:::

:::hint
Which of the two words binds more strongly?
:::

:::pq NAT|7|S1.16 · 2.3
The number of **non-empty** subsets of $\{1,2,\dots,5\}$ with an **odd** product is ______ .
:::

:::ans Solution
**Only odd numbers:** 3 of them. **Choices.** $2^{3}=8$, without the empty set $\mathbf{7}$.
:::

:::hint
Which numbers may be used? And is the empty set counted?
:::

## C3 · Set S2: keep-alive {disc=Mixed | q=8 items from Weeks 1 to 3}

### Set S2

:::pq NAT|4|S2.1 · Projection
The projection of $b=(2,6)$ onto the line through $a=(1,1)$ is $p=(p_1,p_2)$. Then $p_1=$ ______ .
:::

:::ans Solution
**Dot products.** $a^Tb=8$, $a^Ta=2$. **Number in front.** $4$. **Times $a$.** $p=(4,4)$, so $p_1=\mathbf{4}$.
:::

:::hint
$p=\dfrac{a^Tb}{a^Ta}\,a$. Which vector stands in the denominator?
:::

:::pq NAT|0.16(0.155to0.165)|S2.2 · Bayes
A disease affects 2% of the people. A test is positive for 90% of the sick and for 10% of the healthy. A person tests positive. The probability that the person is sick is ______ (a number between 0 and 1, rounded off to two decimal places).
:::

:::ans Solution
**10 000 people.** Sick and positive: 180. Healthy and positive: 980. **Divide.** $\tfrac{180}{180+980}\approx\mathbf{0.16}$. The answer is a part of 1, not a percentage.
:::

:::hint
Take 10 000 people. How many of them are sick and positive, and how many are healthy and positive?
:::

:::pq MCQ|B|S2.3 · Normal forms
$R(order,item,price,qty)$ has the only key $\{order,item\}$, and $item\to price$ also holds. Which normal form does $R$ fail first?

- (A) 3NF, but it is in 2NF
- (B) 2NF, because of a partial dependency
- (C) BCNF, but it is in 3NF
- (D) None: it is in BCNF
:::

:::ans Solution
**Part of the key.** $item$ alone decides $price$, and $price$ is in no key. **So** a non-key attribute depends on a part of the key: $R$ is not in 2NF, and so it cannot be in 3NF or BCNF either. Answer **(B)**.
:::

:::hint
Does $price$ depend on the whole key or on a part of it?
:::

:::pq MCQ|C|S2.4 · A* search
An A* frontier holds $X$ ($g=3$, $h=6$), $Y$ ($g=6$, $h=2$) and $Z$ ($g=1$, $h=10$). Which node is removed first?

- (A) The node with the smallest $h$, whatever $g$ is
- (B) $X$
- (C) $Y$
- (D) $Z$
:::

:::ans Solution
**Sums.** $f(X)=9$, $f(Y)=8$, $f(Z)=11$. **Smallest first.** $Y$. Only greedy search looks at $h$ alone. Answer **(C)**.
:::

:::hint
A* orders by $f=g+h$.
:::

:::pq NAT|1.75|S2.5 · Entropy
A variable takes its values with the probabilities $\tfrac12,\tfrac14,\tfrac18,\tfrac18$. Its entropy in bits is ______ .
:::

:::ans Solution
**Bits for each value.** $1,\ 2,\ 3,\ 3$. **Weighted sum.** $\tfrac12\cdot1+\tfrac14\cdot2+\tfrac18\cdot3+\tfrac18\cdot3=\mathbf{1.75}$.
:::

:::hint
$H=\sum p\lg\tfrac1p$: each value costs $\lg\tfrac1p$ bits.
:::

:::pq NAT|-2|S2.6 · Smooth join
$f(x)=x^{3}$ for $x\le1$ and $f(x)=ax+b$ for $x>1$. If $f$ is differentiable at $x=1$, then $b=$ ______ .
:::

:::ans Solution
**Equal slopes.** $a=3\cdot1^{2}=3$. **Equal values.** $3\cdot1+b=1$. **So** $b=\mathbf{-2}$.
:::

:::hint
Two conditions at $x=1$: equal slopes and equal values.
:::

:::pq NAT|0.31(0.305to0.315)|S2.7 · At least one
A fair die with 6 sides is thrown 2 times. The probability of at least one 1 is ______ (rounded off to two decimal places).
:::

:::ans Solution
**No 1.** $\left(\tfrac{5}{6}\right)^{2}=\tfrac{25}{36}$. **Subtract.** $1-\tfrac{25}{36}=\tfrac{11}{36}\approx\mathbf{0.31}$.
:::

:::hint
The opposite is “no 1 at all”.
:::

:::pq MCQ|A|S2.8 · Correlation
$X$ is a random variable with a positive variance and $Y=-3X+5$. What is the correlation of $X$ and $Y$?

- (A) $-1$
- (B) $1$
- (C) $-3$
- (D) It depends on the variance of $X$
:::

:::ans Solution
**Covariance.** $-3\,\mathrm{Var}(X)$. **Standard deviations.** $\sigma_Y=3\,\sigma_X$. **Divide.** Only the sign of the slope is left: $-1$. The number +5 moves $Y$ and changes nothing. Answer **(A)**.
:::

:::hint
Correlation has no unit. What is left of the slope $-3$?
:::

## C4 · Week 3 retest list {disc=Plan | q=Thursday 31 December, in /review/gate-3/}

### Items to redo

| Set | Items to redo | Repair section |
| --- | --- | --- |
| 1 (Day 1) | Q6, Q7, Q8, Q11, Q12, Q15, Q18 | B2, B1, B3, B6 |
| 2 (Day 2) | Q26, Q27, Q33, Q34, Q35 | B1, B4 |
| 3 (Day 3) | Q37, Q38, Q45, Q47, Q50 | B2, B1, B3 |
| 4 (Day 4) | Q55, Q60, Q63, Q64, Q65, Q67, Q72 | B1, B3, B6 |
| 5 (Week 2 repair) | Q75, Q78, Q79, Q80, Q81, Q87, Q90 | B4, B5, B6 |
| 6 (Spaced) | Q93, Q95, Q96 | B3, B6, B5 |

Do the repair section first, then the items, at 1.5 minutes each. These twins of the Week 3 review were still wrong after the retry: 2.2, 2.3, 3.3, 4.2, 4.4 and one in each of the five B sections. Open them in `/review/gate-3/` in the same sitting.
