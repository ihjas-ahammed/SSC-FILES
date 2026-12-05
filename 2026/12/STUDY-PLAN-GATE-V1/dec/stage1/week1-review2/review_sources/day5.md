# 5.1 Events that can occur together

> **Discipline:** Probability & Statistics · **Source:** GATE DA 2024 Q.12

## Exam Question & Solution

Three fair coins are tossed independently. $T$ is the event that two or more tosses result in heads, and $S$ is the event that two or more tosses result in tails. What is $P(T \cap S)$?

- (A) $0$
- (B) $0.5$
- (C) $0.25$
- (D) $1$

**Worked solution.** Think of 3 coin slots waiting to be filled with `H` or `T`. Event $T$ demands at least $2$ `H`s, and event $S$ demands at least $2$ `T`s. To satisfy *both* at the same time ($T \cap S$), you would need at least $2 + 2 = 4$ coins—impossible with only $3$ coins! Because no 3-coin outcome can sit inside both $T$ and $S$, their intersection is empty ($T \cap S = \varnothing$), so $P(T \cap S) =$ **0 (Option A)**.

## Similar GATE-Style Question

Four fair coins are tossed independently. Let $A$ be the event of at least three heads and $B$ be the event of at least two tails. What is $P(A \cap B)$?

- (A) $0$
- (B) $1/16$
- (C) $3/8$
- (D) $1/4$

**Answer check:** (A) $0$ ($3$ heads + $2$ tails requires $\ge 5$ tosses).

## Concept Review

For sample-space events:

Two events $A, B \subseteq \Omega$ are **disjoint events** (mutually exclusive) if $A \cap B = \varnothing$—they share no outcome, so $P(A \cap B) = 0$ and $P(A \cup B) = P(A) + P(B)$.

*Disjointness vs. Independence:* Disjoint events with $P(A)>0, P(B)>0$ are *never* independent because $P(A\cap B)=0 \ne P(A)P(B)$.

*Big-picture overlap:* Adding a 4th coin toss changes count-based intersections—out of $2^4 = 16$ equally likely outcomes, "at least 2 heads" and "at least 2 tails" overlap precisely on the 6 central outcomes with exactly 2 heads and 2 tails:

{{TEACHING_COINS}}

**Worked example 1 (One die intersection).** Let $A = \text{even} = \{2,4,6\}$ and $B = \text{greater than } 3 = \{4,5,6\}$. Both restrictions hold on $\{4,6\}$, so $P(A\cap B) = 2/6 = 1/3$.

![Die Venn diagram overlapping at {4,6}](review_sources/diagrams/ex_5_1_1.svg)

**Worked example 2 (4 coin tosses — overlap non-empty!).** As illustrated above, in 4 tosses "$\ge 2$ heads" (11 outcomes) and "$\ge 2$ tails" (11 outcomes) intersect in $\binom{4}{2}=6$ outcomes (`HHTT, HTHT, HTTH, THHT, THTH, TTHH`), giving probability $6/16 = 3/8$.

![4 coin tosses central C(4,2)=6 intersection bar](review_sources/diagrams/ex_5_1_2.svg)

**Worked example 3 (5 coin tosses).** In 5 tosses, "$\ge 2$ heads" and "$\ge 2$ tails" allow either 2 heads ($\binom{5}{2}=10$) or 3 heads ($\binom{5}{3}=10$), giving $20/32 = 5/8$.

![5 coin tosses overlap covering 20/32 = 5/8](review_sources/diagrams/ex_5_1_3.svg)

**Worked example 4 (Independence vs. disjointness on a die).** Let $E=\{2,4,6\}$ and $C=\{3,4,5,6\}$. Here $P(E\cap C) = P(\{4,6\}) = 1/3 = (1/2)(2/3) = P(E)P(C)$, so $E$ and $C$ are *independent* (not disjoint).

![Independent overlapping events E and C on one die](review_sources/diagrams/ex_5_1_4.svg)

## Practice Review

### Q1
**Prompt.** Roll a fair six-sided die. List $\Omega$, $A=\{\text{even}\}$, $B=\{>3\}$, and find $A\cap B$, $A\cup B$, and $A^c$.

**Solution.** A standard die has faces $\Omega=\{1,2,3,4,5,6\}$. The even faces are $A=\{2,4,6\}$, and faces strictly greater than $3$ are $B=\{4,5,6\}$.

- *Intersection $A\cap B$* (in *both* lists): $\{4, 6\}$.
- *Union $A\cup B$* (in *at least one* list, without double-counting $4,6$): $\{2, 4, 5, 6\}$.
- *Complement $A^c$* (in $\Omega$ outside $A$): $\{1, 3, 5\}$.

**Try independently:**
- **1.1** For a six-sided die, find the intersection of "odd" and "at least $4$". || $\{5\}$.

### Q2
**Prompt.** In $3$ independent fair coin tosses, find the probability that the first two tosses are heads and the last toss is tails ($HHT$).

**Solution.** Each coin toss is an independent $50$–$50$ choice, so there are $2\times 2\times 2 = 8$ equally likely sequences. Only one single sequence ($HHT$) puts $H$ in slot 1, $H$ in slot 2, and $T$ in slot 3! Multiplying single-toss probabilities (or dividing $1$ by $8$) gives $\frac12 \cdot \frac12 \cdot \frac12 = \frac18$.

**Try independently:**
- **2.1** In $4$ independent fair coin tosses, find $P(THTH)$. || $1/16$.
- **2.2** In $4$ independent fair coin tosses, find the probability that the first toss is $H$ and the last toss is $T$. || $\frac12 \cdot 1 \cdot 1 \cdot \frac12 = \frac14$.
- **2.3** A biased coin has $P(H) = 0.7$ on each independent toss. Find $P(HHT)$. || $(0.7)^2(0.3) = 0.147$.
- **2.4** List all outcomes of $3$ fair coin tosses that begin with $H$ and end with $T$. || $HHT, HTT$.

### Q3
**Prompt.** In $4$ independent fair coin tosses, let $A$ be "at least $2$ heads" and $B$ be "at least $2$ tails". Describe $A\cap B$ and find $P(A\cap B)$.

**Solution.** You have $4$ coins total. Event $A$ needs $\ge 2$ Heads, and event $B$ needs $\ge 2$ Tails. Because $2 + 2$ already uses up all $4$ coins, the *only* way both can be true is to have *exactly 2 Heads and 2 Tails* (just like the gold center box in our Four-Toss diagram!). Choose which $2$ of the $4$ tosses are Heads in $\binom{4}{2} = 6$ ways out of $2^4 = 16$ equally likely outcomes, giving $6/16 = 3/8$.

**Try independently:**
- **3.1** In $5$ independent fair coin tosses, find $P(\text{at least } 2 \text{ heads and at least } 2 \text{ tails})$. || $(\binom{5}{2}+\binom{5}{3})/32 = 20/32 = 5/8$.
- **3.2** In $4$ independent fair coin tosses, find $P(\text{at least } 3 \text{ heads and at least } 2 \text{ tails})$. || $0$.
- **3.3** In $6$ independent fair coin tosses, find $P(\text{at least } 3 \text{ heads and at least } 3 \text{ tails})$. || $\binom{6}{3}/64 = 20/64 = 5/16$.
- **3.4** A biased coin has $P(H) = 1/3$. In $4$ independent tosses, find $P(\text{exactly } 2 \text{ heads and } 2 \text{ tails})$. || $6(1/3)^2(2/3)^2 = 8/27$.

### Q4
**Prompt.** On one fair die, compare ("even", "odd") and ("even", "at least $3$"). Identify which pair is disjoint and which pair is independent.

**Solution.** Keep these two ideas clearly separate:

- *"Even" $\{2,4,6\}$ and "Odd" $\{1,3,5\}$:* They share *zero* numbers ($A \cap B = \varnothing$), so they are *disjoint*! (Are they independent? No! Knowing a roll is even immediately kills odd's chance from $1/2$ down to $0$.)
- *"Even" $\{2,4,6\}$ and "At least 3" $\{3,4,5,6\}$:* Their overlap is $\{4, 6\}$ ($2$ out of $6$, probability $1/3$). Notice $P(\text{Even})\times P(\ge 3) = \frac12 \times \frac46 = \frac13 = P(\text{Overlap})$—learning the roll is $\ge 3$ leaves the chance of even unchanged at $\frac24 = \frac12$, so they are *independent*!

**Try independently:**
- **4.1** On a fair die, check whether "even" and "greater than $4$" are independent. || Yes: $P(\{6\}) = 1/6 = (1/2)(1/3)$.

---

# 5.2 Indicators and covariance

> **Discipline:** Machine Learning · **Source:** GATE DA 2024 Q.65

## Exam Question & Solution

Two fair coins are tossed independently. $X = 1$ if both tosses are heads and $0$ otherwise. $Y = 1$ if at least one toss is heads and $0$ otherwise. Find $\operatorname{Cov}(X, Y)$ (rounded off to three decimal places).

**Worked solution.** List the 4 equally likely outcomes $\{HH, HT, TH, TT\}$ (probability $1/4$ each) and watch the two indicator switches $X$ and $Y$:

- $X$ turns ON ($1$) only on $\{HH\}$, so $\mathbb E[X] = P(HH) = 1/4$.
- $Y$ turns ON ($1$) on $\{HH, HT, TH\}$, so $\mathbb E[Y] = 3/4$.
- The product $XY$ turns ON ($1$) only when *both* switches are ON—which happens only on $\{HH\}$! So $\mathbb E[XY] = P(HH) = 1/4$.

Plug into $\operatorname{Cov}(X,Y) = \mathbb E[XY] - \mathbb E[X]\mathbb E[Y]$:

$$\operatorname{Cov}(X,Y) = \frac14 - \left(\frac14\right)\left(\frac34\right) = \frac{4}{16} - \frac{3}{16} = \frac{1}{16} = \mathbf{0.0625}$$

(rounds to **0.063**; official range **0.062–0.063**).

## Similar GATE-Style Question

A fair six-sided die is rolled once. Let $X = 1$ if the outcome is $\le 2$ and $0$ otherwise, and $Y = 1$ if the outcome is even and $0$ otherwise. Compute $\operatorname{Cov}(X, Y)$ (rounded off to three decimal places).

**Answer check:** $0.000$ ($P(X=1)=1/3$, $P(Y=1)=1/2$, $P(X=Y=1)=P(\{2\})=1/6 \implies \operatorname{Cov}=1/6 - 1/6 = 0$).

## Concept Review

For event random variables, an **indicator** $I_A$ equals $1$ when event $A$ occurs and $0$ otherwise, so $\mathbb E[I_A] = P(A)$ and $I_A I_B = I_{A\cap B}$.

The **covariance** $\operatorname{Cov}(X,Y) = \mathbb E[XY] - \mathbb E[X]\mathbb E[Y]$ measures linear co-variation: for indicators, $\operatorname{Cov}(I_A, I_B) = P(A\cap B) - P(A)P(B)$, which is the excess overlap above independence. For nested events it equals $P(A)[1-P(B)]\ge 0$. For disjoint events it equals $-P(A)P(B)\le 0$. Under independence it is zero.

**Worked example 1 (One indicator).** A spinner has four equal sectors numbered 1 to 4. Let $X$ indicate sector 4. Averaging its values across the four sectors gives $\mathbb E[X]=(0+0+0+1)/4=1/4$. The height of the ON value is one, but its probability is only a quarter.

![One indicator on four equally likely outcomes](review_sources/diagrams/ex_5_2_1.svg)

**Worked example 2 (Indicators that coincide).** On the same four-sector uniform spinner, let $X$ and $Y$ both indicate an even result. Both switches are on in two sectors, so $\mathbb E[XY]=1/2$. Each mean is $1/2$, giving covariance $1/2-1/4=1/4$.

![Indicators that coincide on four equally likely outcomes](review_sources/diagrams/ex_5_2_2.svg)

**Worked example 3 (Disjoint events).** On a uniform four-sector spinner, $X$ marks sector 1 and $Y$ marks sectors 2 and 3. No column has two ones, so $\mathbb E[XY]=0$. The means are $1/4$ and $1/2$. Their covariance is $0-(1/4)(1/2)=-1/8$.

![Disjoint events on four equally likely outcomes](review_sources/diagrams/ex_5_2_3.svg)

**Worked example 4 (Independence with overlap).** For two independent fair tosses, $X$ marks a head on the first toss and $Y$ a head on the second. The switches overlap on HH, one of four outcomes. The observed overlap $1/4$ equals the product $(1/2)(1/2)$, so the covariance is zero even though simultaneous heads occur.

![Independence with overlap on four equally likely outcomes](review_sources/diagrams/ex_5_2_4.svg)

## Practice Review

### Q1
**Prompt.** On one fair die roll, let $X$ indicate "odd" and $Y$ indicate "even". Compute $\mathbb E[X]$, $\mathbb E[Y]$, $\mathbb E[XY]$, and $\operatorname{Cov}(X,Y)$.

**Solution.** An indicator's expected value is just the probability its switch turns ON: $\mathbb E[X] = P(\{1,3,5\}) = \frac12$ and $\mathbb E[Y] = P(\{2,4,6\}) = \frac12$. Can a number ever be odd *and* even at the same time? Never! So at least one of $X, Y$ is always $0$, meaning $XY = 0$ on every roll and $\mathbb E[XY] = 0$. Subtracting gives $\operatorname{Cov}(X,Y) = 0 - (\frac12)(\frac12) = -\frac14$ (negative because when one turns ON, the other turns OFF!).

**Try independently:**
- **1.1** On one fair die roll, let $X$ indicate $\{1\}$ and $Y$ indicate $\{6\}$. Find $\operatorname{Cov}(X,Y)$. || $0 - (1/6)(1/6) = -1/36$.

### Q2
**Prompt.** For any event $A$ with $P(A)=p$, compute $\operatorname{Cov}(I_A, I_A) = \operatorname{Var}(I_A)$ using $I_A^2 = I_A$.

**Solution.** An indicator $I_A$ can only ever equal $0$ or $1$. Squaring $0$ gives $0$, and squaring $1$ gives $1$—so $I_A^2 = I_A$ always! That means $\mathbb E[I_A^2] = \mathbb E[I_A] = p$. Plugging $X=Y=I_A$ into covariance gives:

$$\operatorname{Cov}(I_A, I_A) = \mathbb E[I_A^2] - (\mathbb E[I_A])^2 = p - p^2 = p(1 - p),$$

the variance of a Bernoulli$(p)$ random variable!

**Try independently:**
- **2.1** Find the variance of an indicator $I_A$ when $P(A) = 0.2$. || $0.2(0.8) = 0.16$.
- **2.2** For which $p \in [0,1]$ is $\operatorname{Var}(I_A) = p(1-p)$ maximized? || $p = 1/2$ (maximum variance $1/4$).
- **2.3** Find $\operatorname{Var}(I_\Omega)$ for a certain event $\Omega$ ($P(\Omega)=1$). || $1(0) = 0$.
- **2.4** If $P(A) = 1/4$, compute $\operatorname{Cov}(I_A, I_{A^c})$. || $0 - (1/4)(3/4) = -3/16$.

### Q3
**Prompt.** Two fair coins are tossed independently. Let $X$ indicate Heads on toss 1 and $Y$ indicate Heads on toss 2. Compute $\operatorname{Cov}(X,Y)$ directly from the four outcomes.

**Solution.** Check all 4 equally likely outcomes $(HH, HT, TH, TT)$:

- $X$ is $(1, 1, 0, 0)$ $\implies \mathbb E[X] = \frac24 = \frac12$.
- $Y$ is $(1, 0, 1, 0)$ $\implies \mathbb E[Y] = \frac24 = \frac12$.
- Multiply $X$ and $Y$ outcome by outcome: $(1\cdot 1, 1\cdot 0, 0\cdot 1, 0\cdot 0) = (1, 0, 0, 0)$, so $\mathbb E[XY] = \frac14$.

Therefore $\operatorname{Cov}(X,Y) = \frac14 - \frac12\cdot\frac12 = 0$, matching independence!

**Try independently:**
- **3.1** If independent indicators $X, Y$ have $\mathbb E[X]=0.2$ and $\mathbb E[Y]=0.7$, find $\mathbb E[XY]$. || $0.14$.
- **3.2** A fair coin is tossed once. Find $\operatorname{Cov}(I_H, I_T)$. || $0 - \frac12\cdot\frac12 = -\frac14$.
- **3.3** In two independent fair tosses, $A = \text{first is H}$ and $B = \text{both are H}$. Find $\operatorname{Cov}(I_A, I_B)$. || $\frac14 - \frac12\cdot\frac14 = \frac18$.
- **3.4** Two events satisfy $P(A)=1/2$, $P(B)=1/2$, and $P(A\cap B)=3/8$. Find $\operatorname{Cov}(I_A, I_B)$. || $3/8 - 1/4 = 1/8$.

### Q4
**Prompt.** Suppose $A \subseteq B$ with $P(A) = 0.2$ and $P(B) = 0.6$. Compute $\operatorname{Cov}(I_A, I_B)$.

**Solution.** Picture $A$ sitting completely inside $B$ like a small circle inside a big circle. Whenever $A$ happens, $B$ automatically happens too! So $A \cap B$ is just $A$ itself, meaning $\mathbb E[I_A I_B] = P(A\cap B) = P(A) = 0.2$. Subtracting the product of means gives $\operatorname{Cov}(I_A, I_B) = 0.2 - (0.2)(0.6) = 0.2 - 0.12 = 0.08$.

![Nested Venn circles A inside B giving P(A intersect B) = P(A) = 0.2](review_sources/diagrams/sol_5_2_nested.svg)

**Try independently:**
- **4.1** If $A \subseteq B$ with $P(A)=1/4$ and $P(B)=3/4$, compute $\operatorname{Cov}(I_A, I_B)$. || $1/4 - (1/4)(3/4) = 1/16$.

---

# 5.3 From frequencies to a weighted average

> **Discipline:** Database Management & Warehousing · **Source:** GATE DA 2025 Q.10

## Exam Question & Solution

The number of patients per shift ($X$) consulting Dr. Gita in her past $100$ shifts is shown below. If she earns ₹$1000(X - 0.2)$ per shift, what is her average earnings (in ₹) per shift?

{{Q10_CHART}}

- (A) 6,100
- (B) 6,300
- (C) 6,000
- (D) 6,500

**Worked solution.** First read each bar's height to count total patients across all $20 + 40 + 30 + 10 = 100$ shifts:

$$5(20) + 6(40) + 7(30) + 8(10) = 100 + 240 + 210 + 80 = 630\text{ patients}.$$

Dividing by $100$ shifts gives an average of $\bar X = 6.3$ patients per shift. Because her pay $1000(X - 0.2)$ is an affine rule (just multiply and shift), we can plug $\bar X = 6.3$ straight in: $1000(6.3 - 0.2) = 1000(6.1) =$ **₹6,100 (Option A)**.

![Affine shift shortcut from weighted mean Xbar=6.3 to Rs. 6,100](review_sources/diagrams/sol_5_3_weights.svg)

## Similar GATE-Style Question

A clinic records deliveries per day ($X$) over $50$ days: $X=2$ on $10$ days, $X=3$ on $25$ days, and $X=4$ on $15$ days. If daily bonus is ₹$500(X + 0.4)$, find the average bonus per day (in ₹).

- (A) 1,550
- (B) 1,750
- (C) 1,650
- (D) 1,800

**Answer check:** (B) 1,750 ($\bar X = \frac{20+75+60}{50} = 3.1$; $500(3.1+0.4) = 1750$).

## Concept Review

When summarizing grouped data, a **weighted mean** multiplies each distinct value $v_i$ by its frequency $f_i$ before dividing by $n = \sum_i f_i$: $\bar x = \frac{\sum_i f_i v_i}{n}$. Under any linear/affine rescaling $y_i = ax_i + b$, $\bar y = a\bar x + b$, whereas nonlinear rules like $y_i = x_i^2$ do *not* commute with averaging for varying data ($\overline{x^2} - \bar x^2$ is the variance).

## Practice Review

### Q1
**Prompt.** Travel times of $10$, $15$, and $20$ minutes occur on $2$, $5$, and $3$ days respectively. Find the total number of days, total travel time, and mean travel time per day.

**Solution.** Add up the day counts first: $2 + 5 + 3 = 10$ days total. Multiply each duration by how many days it happened to get total minutes: $2(10) + 5(15) + 3(20) = 20 + 75 + 60 = 155$ minutes. Dividing $155$ minutes across $10$ days gives $15.5$ minutes per day.

**Try independently:**
- **1.1** Durations of $4$ minutes and $10$ minutes occur $2$ times and $1$ time respectively. Find the mean duration. || $(8+10)/3 = 6$ minutes.

### Q2
**Prompt.** Daily travel times are $10$ minutes on $2$ days, $15$ minutes on $5$ days, and $20$ minutes on $3$ days. Convert these times to seconds and verify that the average time in seconds equals $60$ times the mean in minutes.

**Solution.** Converting minutes to seconds just multiplies every number by $60$: $600\text{ s}$ ($2$ days), $900\text{ s}$ ($5$ days), and $1200\text{ s}$ ($3$ days). Total seconds $= 2(600) + 5(900) + 3(1200) = 1200 + 4500 + 3600 = 9300\text{ s}$, divided by $10$ days $= 930\text{ s}$. The mean in minutes is $[2(10)+5(15)+3(20)]/10=15.5$, giving $60 \times 15.5 = 930\text{ s}$—scaling every data point by $60$ scales the mean by $60$!

**Try independently:**
- **2.1** Trips last $1$ hour on $1$ day and $2$ hours on $3$ days. Find the mean trip duration in minutes. || $60 \times (7/4) = 105$ minutes.

### Q3
**Prompt.** Daily output is $30$ units on $2$ days, $40$ units on $5$ days, and $50$ units on $3$ days. If daily revenue is $6x - 20$ monetary units for $x$ units produced, find the mean daily revenue.

**Solution.** First find the average daily output across all $2+5+3=10$ days: $\bar x = \frac{2(30) + 5(40) + 3(50)}{10} = \frac{60 + 200 + 150}{10} = \frac{410}{10} = 41$ units. Because $6x - 20$ is an affine rule, plug $\bar x = 41$ straight in: $6(41) - 20 = 246 - 20 = 226$ monetary units.

**Try independently:**
- **3.1** Output is $2$ units on $1$ day and $5$ units on $2$ days, with revenue $3x + 2$. Find the mean daily revenue. || $\bar x = 4 \implies 3(4)+2 = 14$.

### Q4
**Prompt.** A machine runs for $2$ hours on $1$ day, $3$ hours on $2$ days, and $5$ hours on $1$ day. If daily maintenance cost is $x^2$ units for $x$ hours, compute the average daily cost and compare it with the square of the average running time.

**Solution.** Careful—$x^2$ is curved (nonlinear), so you *must* square *before* averaging!

1. Individual daily costs: $2^2=4$, $3^2=9$, $3^2=9$, and $5^2=25$. Their average is $\frac{4+9+9+25}{4} = \frac{47}{4} = 11.75$.
2. Meanwhile the average running time is $\bar x = \frac{2+3+3+5}{4} = 3.25$ hours, whose square is $3.25^2 = 10.5625$.

Notice $11.75 > 10.5625$! The extra gap ($1.1875$) is always the variance $\operatorname{Var}(X)$.

**Try independently:**
- **4.1** A device runs $1$ hour on $2$ days and $3$ hours on $2$ days. Find both the average squared time $\overline{x^2}$ and the squared average time $(\bar x)^2$. || $\overline{x^2} = (1+9)/2 = 5$, while $(\bar x)^2 = 2^2 = 4$.

---

# 5.4 Quantifiers, implications, and exception rules

> **Discipline:** General Aptitude · **Source:** GATE DA 2024 Q.54

## Exam Question & Solution

Let $\text{game}(\text{ball},\text{rugby})$ be true iff the ball is used in rugby, and $\text{shape}(\text{ball},\text{round})$ be true iff the ball is round. Consider:

- $s_1:\ \forall \text{ball}\ \neg\text{game}(\text{ball},\text{rugby}) \implies \text{shape}(\text{ball},\text{round})$
- $s_2:\ \forall \text{ball}\ \neg\text{shape}(\text{ball},\text{round}) \implies \text{game}(\text{ball},\text{rugby})$
- $s_3:\ \forall \text{ball}\ \text{game}(\text{ball},\text{rugby}) \implies \neg\text{shape}(\text{ball},\text{round})$
- $s_4:\ \forall \text{ball}\ \text{shape}(\text{ball},\text{round}) \implies \neg\text{game}(\text{ball},\text{rugby})$

Which choice(s) represent *"All balls are round except balls used in rugby"*?

- (A) $s_1 \land s_3$
- (B) $s_1 \land s_2$
- (C) $s_2 \land s_3$
- (D) $s_3 \land s_4$

**Worked solution.** Think of sorting every ball into two baskets:

1. *Basket 1 (Non-rugby balls):* *"All non-rugby balls are round."* That is sentence $s_1$ (`not rugby => round`). Flip and negate both sides to get its identical twin (*contrapositive*): *"If a ball is not round, it must be a rugby ball"*—that is sentence $s_2$! So $s_1$ and $s_2$ say the *exact same thing*.
2. *Basket 2 (Rugby balls):* Under the strict exception reading, *"Rugby balls are NOT round."* That is sentence $s_3$ (`rugby => not round`). Its identical twin (contrapositive) is *"If a ball is round, it is not a rugby ball"*—sentence $s_4$! So $s_3$ and $s_4$ say the *exact same thing*.

To cover *both* baskets, you must pick one rule from $\{s_1, s_2\}$ AND one rule from $\{s_3, s_4\}$. That gives both **(A) $s_1 \land s_3$** and **(C) $s_2 \land s_3$** (whereas B repeats Basket 1 twice and D repeats Basket 2 twice).

## Similar GATE-Style Question

Let $\text{lab}(d)$ mean device $d$ is in the lab, and $\text{on}(d)$ mean device $d$ is online. Select every sentence pair that captures *"All devices are online except lab devices"* (meaning non-lab devices are online, and lab devices are offline)?

- $t_1:\ \forall d\ (\neg\text{lab}(d) \implies \text{on}(d))$
- $t_2:\ \forall d\ (\text{on}(d) \implies \neg\text{lab}(d))$
- $t_3:\ \forall d\ (\text{lab}(d) \implies \neg\text{on}(d))$

- (A) $t_1 \land t_2$
- (B) $t_1 \land t_3$
- (C) $t_2 \land t_3$
- (D) $t_1$ alone

**Answer check:** (A) and (B). Rule $t_1$ covers non-lab devices. Rule $t_2$ is the contrapositive of $t_3$, so either one supplies the lab-device rule. Choice C states only the lab rule twice, and D covers only non-lab devices.

## Concept Review

For quantified logic:

**Universal quantifier** ($\forall x\,P(x)$) means *every* $x$ in the domain satisfies $P(x)$—one single counterexample refutes it. Existential ($\exists x\,P(x)$) means *at least one* $x$ satisfies $P(x)$—one witness proves it, while negating it yields $\forall x\,\neg P(x)$ (ruling out *all* candidates).

For any implication $P \implies Q$, its **contrapositive** $\neg Q \implies \neg P$ is *always logically equivalent* to $P \implies Q$. By contrast, its converse $Q \implies P$ reverses the arrow and is *not* equivalent in general!

*Splitting rule vs. exception:* An "All $A$ except $E$" rule divides the domain into two disjoint groups: outside the exception ($\neg E \implies \text{Rule}$) and inside the exception ($E \implies \neg\text{Rule}$). Watch carefully so you don't accidentally pick a formula and its own contrapositive (leaving the other group unspecified!).

**Worked example 1 (Quantifiers & negation).** Over all people, *"Every comedian is funny"* is $\forall x\,(C(x) \implies F(x))$. Its negation is $\exists x\,(C(x) \land \neg F(x))$: *"There is at least one comedian who is not funny."*

![Universal comedians-in-funny Venn vs negation counterexample](review_sources/diagrams/ex_5_4_1.svg)

**Worked example 2 (Existential with restricted domain).** Over all objects, *"Some library book is overdue"* must use $\land$, NOT $\implies$: $\exists x\,(L(x) \land O(x))$! Using $\implies$ would become true if any *non-library* object existed!

![Intersection Venn showing existential restricted domain uses AND](review_sources/diagrams/ex_5_4_2.svg)

**Worked example 3 (Contrapositive vs. converse in action).** Rule: *"If someone enters ($E$), they hold a pass ($P$)"* ($E \implies P$). Contrapositive: *"If someone has no pass ($\neg P$), they did not enter ($\neg E$)"*—always true. Converse: *"If someone holds a pass ($P$), they entered ($E$)"*—false if a pass-holder waits outside!

![Doorway comparison of equivalent contrapositive vs false converse](review_sources/diagrams/ex_5_4_3.svg)

**Worked example 4 (Two-group exception pairing).** *"All museum galleries except Annex rooms are open."* Non-annex rule: $\forall x\,(\neg \text{Annex}(x) \implies \text{Open}(x))$; Annex rule: $\forall x\,(\text{Annex}(x) \implies \neg\text{Open}(x))$. Both are needed to determine every room's status.

![Museum exception floorplan splitting non-Annex open and Annex closed rules](review_sources/diagrams/ex_5_4_4.svg)

## Practice Review

### Q1
**Prompt.** Over the domain of all people, formalize *"Every comedian is funny"* using predicates $C(x)$ and $F(x)$, state its contrapositive, and describe a counterexample.

**Solution.** Pick any person $x$ in the room: *"If $x$ is a comedian, then $x$ is funny"* translates to $\forall x\,(C(x) \implies F(x))$. To build its *contrapositive*, flip the arrow and negate both sides: $\forall x\,(\neg F(x) \implies \neg C(x))$ (*"Anyone who is not funny cannot be a comedian"*). A single comedian who isn't funny breaks the rule and serves as a counterexample.

**Try independently:**
- **1.1** Formalize *"Every pilot is licensed"* and write its contrapositive. || $\forall x\,(P(x)\implies L(x))$; contrapositive $\forall x\,(\neg L(x)\implies \neg P(x))$.
- **1.2** Give a real-world counterexample to *"All birds can fly."* || A penguin (a bird that cannot fly).
- **1.3** Does *"All poets read"* imply *"All readers are poets"*? Explain. || No; someone who reads without writing poetry satisfies the first and falsifies the second.
- **1.4** Negate *"Every laboratory is open."* || *"At least one laboratory is closed."*

### Q2
**Prompt.** Translate *"Some library books are digital"* into predicate logic (first over the domain of library books, then over all objects), and negate it.

**Solution.** Watch what domain you are talking over:

- *Domain = library books only:* Every $x$ is already a library book, so just say *"at least one is digital"*: $\exists x\,D(x)$. Negating flips $\exists$ to $\forall$ and negates $D$: $\forall x\,\neg D(x)$ (*"No library book is digital"*).
- *Domain = all objects in the world:* You must say $x$ is *both* a library book *and* digital using $\land$: $\exists x\,(L(x) \land D(x))$. Its negation says every library book is non-digital: $\forall x\,(L(x) \implies \neg D(x))$.

**Try independently:**
- **2.1** Negate *"Some ticket is expired."* || *"Every ticket is valid / No ticket is expired."*
- **2.2** Over all people, formalize *"Some doctor sings"* using $D(x)$ and $S(x)$. || $\exists x\,(D(x)\land S(x))$.
- **2.3** Negate *"No parcel is damaged."* || *"At least one parcel is damaged."*
- **2.4** Does finding one printed (non-digital) book refute *"Some books are digital"*? || No; to refute $\exists x\,D(x)$ you must rule out *every* book.

### Q3
**Prompt.** Write separate predicate formulas for *"Every exhibit outside the annex is open"* and *"Every annex exhibit is closed"*, and state whether either formula alone determines both groups.

**Solution.** Notice there are two separate groups of exhibits: outside-annex ($\neg\text{Annex}(x) \implies \text{Open}(x)$) and inside-annex ($\text{Annex}(x) \implies \neg\text{Open}(x)$), both quantified by $\forall x$. By itself, the first rule stays completely silent on annex rooms (making it vacuously true no matter whether annex rooms are open or closed!), and the second stays silent on non-annex rooms. You need *both* rules together to know every exhibit's status.

**Try independently:**
- **3.1** Write the two formulas for *"All nonmembers pay, and all members enter free."* || $\forall x\,(\neg M(x)\implies P(x))$ and $\forall x\,(M(x)\implies \neg P(x))$.
- **3.2** If all outdoor lamps are on, does that rule determine whether indoor lamps are on or off? || No.
- **3.3** Given *"All restricted rooms are locked,"* what can be deduced about an *unlocked* room? || It is not restricted (contrapositive).
- **3.4** Give two scenarios showing *"All non-staff must sign in"* leaves staff sign-in unspecified. || A staff member who signs in and one who does not both satisfy the rule.

### Q4
**Prompt.** For the rule *"If someone enters ($E$), they hold a pass ($P$)"*, write its converse and give a situation where the original rule holds while the converse fails.

**Solution.** Reversing the arrow turns $E \implies P$ into its converse $\forall x\,(P(x) \implies E(x))$ (*"Anyone holding a pass enters"*). Imagine a friend holding a valid ticket who decides to wait outside on the bench ($P = T$, $E = F$). Does she break the doorway rule *"entrants must have a pass"*? No—she didn't even enter! Yet she falsifies the converse *"everyone with a pass goes inside."*

**Try independently:**
- **4.1** Write the converse of *"If a shape is a square, it is a rectangle"* and give a counterexample. || *"If a shape is a rectangle, it is a square"*; counterexample: a $2\times 3$ rectangle.
- **4.2** State the contrapositive of *"Every accepted file is signed."* || *"If a file is not signed, it is not accepted."*
- **4.3** Between $Q \implies P$ and $\neg Q \implies \neg P$, which is logically equivalent to $P \implies Q$? || $\neg Q \implies \neg P$.
- **4.4** *"A student submits only if registered."* If a student is registered, does that guarantee submission? || No; *"submits $\implies$ registered"* allows a registered student to submit nothing.
