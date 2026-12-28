# Week 3 repair — what the practice paper showed {tab=WEEK 3}

The Week 3 practice paper (100 questions, in `/review/gate-3/`, Practice tab) gave **66 right, 34 wrong, 0 blank**. Week 2 gave 77. The 34 wrong answers fall into six groups. Each section names what slipped, gives the rules, works one example, and ends with new questions, each with a hint and a twin.

| Section | Topic | Paper items wrong | What slipped |
| --- | --- | --- | --- |
| B1 | Sets, selections, joins | Q7, Q8, Q26, Q27, Q45, Q55 | $\cap$ or $\setminus$; $\vee$ read as "both"; join size with a key; division by an empty table |
| B2 | Attributes and foreign keys | Q6, Q37, Q38 | composite against multivalued; how far a cascade runs; which change is rejected |
| B3 | Slopes, corners, flat points | Q11, Q12, Q47, Q50, Q60, Q63, Q64, Q65, Q67, Q93 | $x^{2}\sin\tfrac1x$; $\lvert x\rvert$ inside a product; flat is not extreme; convex is not strictly convex |
| B4 | Halving, deepening, aliases | Q33, Q34, Q35, Q75, Q78, Q79 | halving with work $n$; the root is made again and again; one list, two names |
| B5 | Negation | Q80, Q81, Q96 | "not (if p then q)"; which quantifier flips |
| B6 | Matrices and counts | Q15, Q18, Q72, Q87, Q90, Q95 | $Q^{T}Q$ against $QQ^{T}$; more equations than unknowns; digits without repeats |

**How you guess.** You marked (A) 34 times and (D) only 14 times, and the keys were spread evenly. Of the 34 wrong answers, 15 were (A). In 12 of them the right letter was (D). So read option (D) **before** you mark (A).

## B1 · Sets, selections and joins {disc=Database Management & Warehousing | q=Paper Q7, Q8, Q26, Q27, Q45, Q55}

### What slipped and the rules

**What slipped.** The words "in both", "in one but not in the other" and "at least one" were matched with the wrong sign.

:::theorem Rule 1 · Draw two circles, then ask which part is empty
"No name in both" $\Leftrightarrow$ $X\cap Y=\phi$. "Every name of $X$ is in $Y$" $\Leftrightarrow$ $X\setminus Y=\phi$.
:::

:::theorem Rule 2 · OR in a selection is a union
$\sigma_{p\vee q}(r)=\sigma_p(r)\cup\sigma_q(r)$ and $\sigma_{p\wedge q}(r)=\sigma_p(r)\cap\sigma_q(r)$. A row that meets both conditions is kept once.
:::

:::theorem Rule 3 · The size of a natural join
All shared columns must agree **together**. If the shared column is a key of $s$ and a foreign key of $r$ without empty values, the join has exactly as many rows as $r$.
:::

:::theorem Rule 4 · An empty checklist
$r\div s$ keeps the candidates that have **every** value of $s$. If $s$ is empty, nothing is asked, and every candidate of $r$ stays.
:::

### Worked example

:::example Two circles and one checklist
$X=\{\text{Ali, Bina, Cyra}\}$ are the drivers, $Y=\{\text{Bina, Dev}\}$ are the guards.

| Expression | Result | It is empty when |
| --- | --- | --- |
| $X\cap Y$ | $\{\text{Bina}\}$ | nobody is both |
| $X\setminus Y$ | $\{\text{Ali, Cyra}\}$ | every driver is also a guard |
| $Y\setminus X$ | $\{\text{Dev}\}$ | every guard is also a driver |

**Division.** $r=\{(\text{Ali},x),(\text{Ali},y),(\text{Bina},x)\}$. With $s=\{x,y\}$ only Ali stays. With $s=\{x\}$ both stay. With $s=\phi$ both stay as well: the shorter the list, the more candidates pass.
:::

### New questions

:::pq MCQ|A|New · like Q8
Both relations have the attribute $name$. Which condition says that **no name appears in both** $Driver$ and $Guard$?

- (A) $\Pi_{name}(Driver)\cap \Pi_{name}(Guard)=\phi$
- (B) $\Pi_{name}(Driver)\cup \Pi_{name}(Guard)=\phi$
- (C) $\Pi_{name}(Guard)\setminus \Pi_{name}(Driver)=\phi$
- (D) $\Pi_{name}(Driver)\setminus \Pi_{name}(Guard)=\phi$
:::

:::ans Solution
**Name the empty part.** “In both” is the part where the circles overlap, so the intersection is empty: (A). (D) says something else: every name of $Driver$ is also in $Guard$. (C) turns the difference round, and (B) is true only when both are empty. Answer **(A)**.
:::

:::hint
Draw two circles. Which part of the picture must be empty?
:::

:::pq NAT|4|New · like Q26
**r**

| $A$ | $B$ | $C$ |
| --- | --- | --- |
| 1 | 5 | x |
| 2 | 9 | y |
| 3 | 7 | x |
| 4 | 2 | y |
| 5 | 9 | x |
| 6 | 1 | z |

The number of tuples in $\sigma_{B>6\,\vee\,C=x}(r)$ is ______ .
:::

:::ans Solution
**First condition.** Rows 2, 3, 5. **Second condition.** Rows 1, 3, 5. **Union, not intersection.** $\sigma_{p\vee q}(r)=\sigma_p(r)\cup\sigma_q(r)$: rows 1, 2, 3, 5. **Count.** **4**. The intersection would belong to $\wedge$ and has 2.
:::

:::hint
$\vee$ keeps a row when at least one of the two conditions holds. A row that meets both is kept once.
:::

:::pq MCQ|C|New · like Q27
$r(A,B)$ has 60 rows and $s(B,C)$ has 8 rows. $B$ is the primary key of $s$, and $r.B$ is a foreign key to $s$ without empty values. How many rows has $r\bowtie s$?

- (A) Exactly 68
- (B) Exactly 8
- (C) Exactly 60
- (D) At most 480, but the exact number is open
:::

:::ans Solution
**At most one partner.** $B$ is a key of $s$. **At least one partner.** The foreign key says that the value exists in $s$. **So** every row of $r$ gives exactly one joined row: 60. Rows of $s$ without a partner add nothing. Answer **(C)**.
:::

:::hint
Take one row of $r$. How many partners can it find, and how many must it find?
:::

:::pq NAT|3|New · like Q55
**r**

| $A$ | $B$ | $C$ |
| --- | --- | --- |
| 1 | a | 5 |
| 1 | b | 6 |
| 2 | a | 7 |

**s**

| $A$ | $B$ | $D$ |
| --- | --- | --- |
| 1 | a | p |
| 1 | a | q |
| 2 | b | r |
| 2 | a | s |

The number of tuples in $r\bowtie s$ is ______ .
:::

:::ans Solution
**Shared columns.** $A$ **and** $B$. **Go through $r$.** (1, a) finds 2, (1, b) finds 0, (2, a) finds 1. **Add.** **3**. Comparing only $A$ would give 6.
:::

:::hint
Which columns do the two tables share? All of them must agree at once.
:::

:::pq NAT|3|New · like Q45
**r**

| $name$ | $skill$ |
| --- | --- |
| Ann | x |
| Ann | y |
| Bob | x |
| Cid | y |
| Bob | y |

$s(skill)$ has **no** rows. The number of tuples in $r\div s$ is ______ .
:::

:::ans Solution
**The question of division.** Which names of $r$ stand with every skill in $s$? **Nothing to miss.** $s$ is empty, so no name can fail. **Answer.** All names of $r$: Ann, Bob, Cid. That is **3**. It is the same reason why a rule “for every partner” holds for a row without a partner.
:::

:::hint
Division asks: which names have **every** skill of $s$? Which name can fail when $s$ has no skill?
:::

## B2 · Attributes and foreign keys {disc=Database Management & Warehousing | q=Paper Q6, Q37, Q38}

### What slipped and the rules

**What slipped.** The four kinds of attributes were mixed up, and a cascade was stopped after one step.

:::theorem Rule 1 · Four kinds of attributes
**Simple**: one value that is not split. **Composite**: one value with parts (address = street, city, PIN). **Multivalued**: several values at the same time (phone numbers). **Derived**: computed from another one (age from the date of birth).
:::

:::theorem Rule 2 · A cascade runs to the end
With `ON DELETE CASCADE` a deleted row takes every row that points to it, and then the rows that point to **those**. Follow the arrows level by level.
:::

:::theorem Rule 3 · What can be rejected
Let $r$ hold a foreign key to $s$, without cascade. Only four changes need a look: **insert** or **update** in $r$ (the new value must exist in $s$), **delete** or **key update** in $s$ (nobody may still point to it). Deleting from $r$ and inserting into $s$ are always fine.
:::

### Worked example

:::example A chain of bosses · `boss` references `id`, `ON DELETE CASCADE`
| id | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| boss | – | 1 | 1 | 2 | 4 | 3 |

Delete the row 2. **Level 1:** 2 itself. **Level 2:** 4 points to 2. **Level 3:** 5 points to 4. Three rows go, and 1, 3 and 6 stay.
:::

### New questions

:::pq MCQ|B|New · like Q6
An employee has the attributes age (computed from the date of birth), phone numbers (any number of them) and home address (street, city, PIN). Which description is right?

- (A) age: derived; home address: multivalued; phone numbers: composite
- (B) age: derived; phone numbers: multivalued; home address: composite
- (C) home address: derived; phone numbers: multivalued; age: composite
- (D) phone numbers: derived; age: multivalued; home address: composite
:::

:::ans Solution
**Computed** from the date of birth: age is **derived**. **Several values** for one employee: phone numbers is **multivalued**. **Parts** with their own names: home address is **composite**. Composite means parts of one value, multivalued means several values. Answer **(B)**.
:::

:::hint
Three questions: can it be computed? Can there be several values? Does it have parts?
:::

:::pq NAT|4|New · like Q37
**staff**

| $id$ | $mgr$ |
| --- | --- |
| 1 | NULL |
| 2 | 1 |
| 3 | 1 |
| 4 | 2 |
| 5 | 4 |
| 6 | 3 |
| 7 | NULL |

$mgr$ is a foreign key that references the primary key $id$ of the same table, with **ON DELETE CASCADE**. The row with $id=2$ is deleted. The number of rows that are left is ______ .
:::

:::ans Solution
**Follow the chain.** Deleted are 2, 4, 5. **Stop** when nobody points to a deleted row any more. **Left.** $7-3=\mathbf{4}$ rows. Cascade goes from the referenced row to the rows that point to it, never upwards.
:::

:::hint
Delete the row, then every row that points to it, then every row that points to those.
:::

:::pq MSQ|B,D|New · like Q38
$Orders.cid$ is a foreign key to the primary key $cid$ of $Customer$. There is **no** ON DELETE clause and no ON UPDATE clause. Rows of $Orders$ with $cid=3$ exist. Which of the following changes is/are **rejected**?

- (A) Deleting all rows with $cid=3$ from $Orders$
- (B) Inserting a row into $Orders$ with a value of $cid$ that is not in $Customer$
- (C) Inserting a row into $Customer$ with a new value of $cid$
- (D) Deleting the row $cid=3$ from $Customer$
:::

:::ans Solution
**The rule.** Every $cid$ in $Orders$ must exist in $Customer$. **It breaks** when the right side loses a value that is in use, (D), or when the left side gets a value that does not exist, (B). **It cannot break** when the left side shrinks, (A), or the right side grows, (C). Answer **(B), (D)**.
:::

:::hint
The rule is $\Pi_{cid}(Orders)\subseteq\Pi_{cid}(Customer)$. Which changes can break it?
:::

## B3 · Slopes, corners and flat points {disc=Calculus & Optimization | q=Paper Q11, Q12, Q47, Q50, Q60, Q63, Q64, Q65, Q67, Q93}

### What slipped and the rules

**What slipped.** Ten of the 34 wrong answers. This is the largest group, so do it first.

:::theorem Rule 1 · A wild factor that is bounded
$\sin\tfrac1x$ stays between $-1$ and 1. At 0 use the definition: $\dfrac{f(h)-f(0)}{h}$. One power of $h$ must be left over to press it to 0. So $x^{2}\sin\tfrac1x$ (with $f(0)=0$) has the slope 0 at 0, and $x\sin\tfrac1x$ has none.
:::

:::theorem Rule 2 · A corner times zero
$\lvert x\rvert$ has the slopes $-1$ and 1 at 0. If $f$ is differentiable at 0, the product $f(x)\lvert x\rvert$ has the one-sided slopes $-f(0)$ and $f(0)$. It is differentiable at 0 exactly when $f(0)=0$.
:::

:::theorem Rule 3 · Flat is not extreme
$f'(c)=0$ gives a candidate only. Look at the signs of $f'$ on both sides. $x^{4}-4x^{3}$ has $f'=4x^{2}(x-3)$: flat at 0, a minimum only at 3.
:::

:::theorem Rule 4 · Convex, strictly convex, and no minimum at all
$f''>0$ everywhere makes $f$ strictly convex: **at most one** minimum point. It may have **none**, like $e^{x}$. $\lvert x\rvert$ is convex but not strictly: each half is a straight line.
:::

:::theorem Rule 5 · The cosine near 0
$\lim\limits_{x\to0}\dfrac{1-\cos x}{x^{2}}=\dfrac12$, so $\lim\limits_{x\to0}\dfrac{1-\cos ax}{x^{2}}=\dfrac{a^{2}}2$.
:::

### Worked example

:::example One table for five functions
| $f(x)$ | $f'(x)=0$ at | Signs of $f'$ | Result |
| --- | --- | --- | --- |
| $x^{4}-4x^{3}$ | $0$, $3$ | $-,-,+$ | minimum at 3 only |
| $xe^{-x}$ | $1$ | $+,-$ | global maximum $\tfrac1e$ at 1 |
| $e^{x}+e^{-2x}$ | $\tfrac{\ln2}{3}$ | $-,+$ | one global minimum |
| $e^{x}$ | nowhere | $+$ | $f''>0$, but no minimum |
| $x\lvert x\rvert$ | $0$ | $+,+$ | differentiable at 0, no extreme |
:::

![Three curves near 0: x⁴ − 4x³ passes flat, x|x| passes flat, |x| has a corner](diagrams/fig-flat-corner.pdf){w=0.9}

### New questions

:::pq MCQ|D|New · like Q11
Let $f(x)=x^{2}\sin\frac1x$ for $x\ne0$ and $f(0)=0$. What is true at $x=0$?

- (A) $f$ is continuous but not differentiable
- (B) $f$ is not continuous
- (C) $f$ is differentiable and $f'(0)=1$
- (D) $f$ is differentiable and $f'(0)=0$
:::

:::ans Solution
**Definition.** $\tfrac{f(h)-0}{h}=h\sin\tfrac1h$. **Squeeze.** Its size is at most $|h|$, so it goes to 0. **So** $f'(0)=0$. The formula $2x\sin\tfrac1x-\cos\tfrac1x$ has no limit at 0, but it holds only for $x\ne0$. Answer **(D)**.
:::

:::hint
Use the definition: look at $\dfrac{f(h)-f(0)}{h}$, and not at the formula for $f'(x)$.
:::

:::pq NAT|1.5|New · like Q12
$\displaystyle\lim_{x\to\infty}\frac{6x+\sin x}{4x-\cos x}=$ ______ (answer to one decimal place).
:::

:::ans Solution
**Divide by $x$.** $\dfrac{6+\frac{\sin x}{x}}{4-\frac{\cos x}{x}}$. **The waves die out.** A bounded number divided by $x$ goes to 0. **Limit.** $\tfrac{6}{4}=\mathbf{1.5}$. L'Hôpital's rule does not help here: the quotient of the derivatives keeps swinging and has no limit.
:::

:::hint
$\sin x$ and $\cos x$ stay between $-1$ and $1$. Divide the top and the bottom by $x$.
:::

:::pq MSQ|B,D|New · like Q47
Which of the following functions is/are differentiable at $x=0$?

- (A) $|x|+x$
- (B) $x\,|x|$
- (C) $|\sin x|$
- (D) $|x|^{2}$
:::

:::ans Solution
**Slope from the right and from the left.** (B) is $x^2$ and $-x^2$: slopes 0 and 0. (A) is $2x$ and $0$: slopes 2 and 0. (D) is $x^2$ on both sides: 0 and 0. (C) is close to $x$ and $-x$: slopes 1 and $-1$. **Equal slopes** mean differentiable. The sign $|\cdot|$ alone does not decide it. Answer **(B), (D)**.
:::

:::hint
Write each function without $|\cdot|$ for $x>0$ and for $x<0$. Compare the two slopes at 0.
:::

:::pq MCQ|B|New · like Q60
Let $f(x)=x\,e^{-x/3}$ for $x\in\mathbb{R}$. Which ONE of the following is correct?

- (A) $f$ has a global maximum at $x=3$ and a global minimum at $x=0$
- (B) $f$ has a global maximum at $x=3$ and no global minimum
- (C) $f$ has a global maximum at $x=1$ and no global minimum
- (D) $f$ has no global maximum, since $x$ grows without end
:::

:::ans Solution
**Derivative.** $f'(x)=\left(1-\tfrac x3\right)e^{-x/3}$, and the exponential part is always positive. **Sign.** $+$ for $x<3$ and $-$ for $x>3$. **One sign change** on the whole line: the maximum at $3$ is global. **Minimum.** For $x\to-\infty$ the function falls without end, so there is none. Answer **(B)**.
:::

:::hint
Find the sign of $f'$ on both sides of its only root. What does $f$ do for $x\to-\infty$?
:::

:::pq MSQ|B,C|New · like Q64, Q65, Q67
Which of the following statements is/are correct?

- (A) $f(x)=|x|$ is strictly convex
- (B) $f(x)=e^{x}$ has $f''>0$ everywhere, but no stationary point
- (C) $f(x)=e^{x}+e^{-2x}$ has exactly one stationary point, a global minimum
- (D) If $f''>0$ everywhere, then $f$ has a minimum
:::

:::ans Solution
**$e^x$.** $f''=e^x>0$ and $f'=e^x$ is never 0: (B) is true, and it shows that (D) is false. **$e^x+e^{-2x}$.** $f'=e^x-2e^{-2x}$ is 0 only for $e^{3x}=2$, and it goes from $-$ to $+$: (C) is true. **$|x|$** is convex, but it has straight pieces, and strictly convex means no straight piece: (A) is false. Answer **(B), (C)**.
:::

:::hint
Test each statement with a curve you know: $e^{x}$, $|x|$, $x^{4}$.
:::

:::pq NAT|8|New · like Q93
$\displaystyle\lim_{x\to0}\frac{1-\cos 4x}{x^{2}}=$ ______ .
:::

:::ans Solution
**Known limit.** $\tfrac{1-\cos t}{t^2}\to\tfrac12$. **Put $t=4x$.** $\tfrac{1-\cos 4x}{x^2}=16\cdot\tfrac{1-\cos t}{t^2}$, because $t^2=16x^2$. **Limit.** $16\cdot\tfrac12=\mathbf{8}$. The factor comes in **squared**.
:::

:::hint
$\dfrac{1-\cos t}{t^{2}}\to\dfrac12$ for $t\to0$. Which $t$ stands here, and what must the bottom be?
:::

## B4 · Halving, iterative deepening, aliases {disc=Programming & Artificial Intelligence | q=Paper Q33, Q34, Q35, Q75, Q78, Q79}

### What slipped and the rules

**What slipped.** Binary search was counted with $\lceil\log_2 n\rceil$, halving with work $n$ was called $\Theta(n\log n)$, and the levels near the root were counted only once in iterative deepening.

:::theorem Rule 1 · One call on half: look at the work outside
$T(n)=T(\tfrac n2)+c$ is $\Theta(\log n)$. $T(n)=T(\tfrac n2)+n$ is $\Theta(n)$, because $n+\tfrac n2+\tfrac n4+\dots<2n$. $\Theta(n\log n)$ needs **two** calls on half.
:::

:::theorem Rule 2 · Iterative deepening makes the top again and again
With goal depth $d$ the limits are $0,1,\dots,d$. The root is made $d+1$ times, level 1 $d$ times, the last level once. Memory stays $O(bd)$, like depth-first search.
:::

:::theorem Rule 3 · A star copies the name, not the list
`[[0]*2]*3` holds the **same** inner list three times. A change through one name shows in all three. `[[0]*2 for _ in range(3)]` makes three lists.
:::

### Worked example

:::example The two sums side by side · $n=16$
**Work 1 for each halving:** $1+1+1+1+1=5$, which is $\lfloor\log_2 16\rfloor+1$.

**Work $n$ for each halving:** $16+8+4+2+1=31<2\cdot16$.

**Iterative deepening**, branching 2, goal depth 2: limit 0 makes 1 node, limit 1 makes $1+2=3$, limit 2 makes $1+2+4=7$. Together 11, and only 7 of them are different.
:::

### New questions

:::pq MCQ|D|New · like Q34
$T(1)=1$ and $T(n)=T(n/2)+n$ for $n=2,4,8,\dots$ What is $T(n)$?

- (A) $\Theta(\lg n)$
- (B) $\Theta(n^2)$
- (C) $\Theta(n\lg n)$
- (D) $\Theta(n)$
:::

:::ans Solution
**Unroll.** $n+\tfrac n2+\tfrac n4+\dots+2+1$. **Add.** This sum stays below $2n$. **So** $T(n)=\Theta(n)$. There are $\lg n$ steps, but they do not all cost $n$: the first one costs more than all the rest together. Answer **(D)**.
:::

:::hint
Write the work of each step under the other: first step, second step, third step.
:::

:::pq NAT|18|New · like Q78
Every node of a tree has 3 children, and the only goal is the **last** node (rightmost) of depth 2. Iterative deepening runs with the limits $0,1,2$ and tests a node when it is removed. The total number of removals up to and including the goal is ______ .
:::

:::ans Solution
**Rounds.** Down to the limit $\ell$ the tree has 1, 4, 13 nodes for $\ell=0,1,2$. **The goal is last,** so the last round removes all its nodes too. **Add.** $1+4+13=\mathbf{18}$.
:::

:::hint
Each round starts again at the root. How many nodes has the tree down to depth 0, 1, 2, …?
:::

:::pq MSQ|A,C,D|New · like Q79
The branching factor is $b\ge2$ and the shallowest goal has the depth $d$. Which of the following statements about **iterative deepening** is/are correct?

- (A) Its time is of the same order as that of breadth-first search
- (B) It keeps the nodes of the earlier rounds and does not visit them again
- (C) Its space need grows like $b\cdot d$, not like $b^{d}$
- (D) With equal step costs it finds a goal of smallest depth
:::

:::ans Solution
**Rounds** go down one level at a time, so the first goal is a shallowest one: (D). **Space** is that of one path with its siblings: (C). **Nothing is kept** between rounds: (B) is false. **Time.** The last level dominates, so the order is $b^d$ as for breadth-first search: (A). Answer **(A), (C), (D)**.
:::

:::hint
It is depth-first search with a limit, started again and again. What does it keep between the rounds?
:::

:::pq MCQ|A|New · like Q75
What is printed?
```python
a = [[0] * 2] * 3
a[1][0] = 5
a[2] = [7, 7]
print(a)
```

- (A) `[[5, 0], [5, 0], [7, 7]]`
- (B) `[[5, 0], [5, 0], [5, 0]]`
- (C) `[[0, 0], [5, 0], [7, 7]]`
- (D) `[[7, 7], [7, 7], [7, 7]]`
:::

:::ans Solution
**One inner list.** `* 3` copies the reference, so all three places hold the **same** list. **Change it.** `a[1][0] = 5` is seen in every place. **Rebind.** `a[2] = [7, 7]` puts a new list into one place only. Answer **(A)**.
:::

:::hint
How many different inner lists does the first line make?
:::

## B5 · Negate a sentence {disc=General Aptitude & Logic | q=Paper Q80, Q81, Q96}

### What slipped and the rules

**What slipped.** The negation of "if p then q" was taken as another "if".

:::theorem Rule 1 · Not (if p then q)
$\neg(p\Rightarrow q)\equiv p\wedge\neg q$. The promise is broken only when $p$ happened and $q$ did not. It is **not** $\neg p\Rightarrow\neg q$ and not $p\Rightarrow\neg q$.
:::

:::theorem Rule 2 · Quantifiers flip from the outside to the inside
$\neg\forall x\,\exists y\,P\equiv\exists x\,\forall y\,\neg P$. Every quantifier changes its kind, their order stays, and only $P$ itself is negated.
:::

### Worked example

:::example "If it rains, the match is cancelled"
| Rain | Cancelled | Promise kept? |
| --- | --- | --- |
| yes | yes | yes |
| yes | no | **broken** |
| no | yes | yes |
| no | no | yes |

Only one line breaks it: rain **and** no cancellation. "Every student has solved some problem" is broken by **one** student who has solved **no** problem.
:::

### New questions

:::pq MCQ|C|New · like Q80
What is the logical **negation** of “If the alarm rings, then the door is locked”?

- (A) If the alarm does not ring, then the door is not locked.
- (B) The alarm does not ring, and the door is locked.
- (C) The alarm rings, and the door is not locked.
- (D) If the alarm rings, then the door is not locked.
:::

:::ans Solution
**When is it false?** Only when the first part is true and the second is false. **So** $\neg(p\to q)\equiv p\wedge\neg q$. The negation is an **and**, not another “if”. (D) and (A) are again “if” sentences; (D) can even be true together with the original, when the first part is false. Answer **(C)**.
:::

:::hint
When is a promise “if … then …” broken? There is only one such case.
:::

:::pq MCQ|A|New · like Q81
What is the logical **negation** of “Every team has a member who speaks Tamil.”?

- (A) Some team has no member who speaks Tamil.
- (B) Some team has a member who does not speak Tamil.
- (C) Every team has a member who does not speak Tamil.
- (D) No team has a member who speaks Tamil.
:::

:::ans Solution
**Symbols.** $\forall t\,\exists m\,S(t,m)$. **Negate step by step.** $\exists t\,\forall m\,\neg S(t,m)$: there is a team in which nobody speaks Tamil. (D) says it of every team, which is too much. In (C) and (B) a second member may still speak Tamil. Answer **(A)**.
:::

:::hint
Go from left to right: “every” becomes “some”, “some” becomes “every”, and the last statement is negated.
:::

:::pq MSQ|B,C,D|New · like Q96
Which of the following formulas is/are logically equivalent to $p\to q$?

- (A) $q\to p$
- (B) $\neg q\to\neg p$
- (C) $\neg p\vee q$
- (D) $\neg(p\wedge\neg q)$
:::

:::ans Solution
**The one false row** of $p\to q$ is $p$ true, $q$ false. **Test the options there and elsewhere.** (B) is the contrapositive, (C) is the form with “or”, and (D) says that the false row does not occur: all three agree. (A) is the converse; it is false in another row. Answer **(B), (C), (D)**.
:::

:::hint
$p\to q$ is false in exactly one row of the truth table. Compare the rows.
:::

## B6 · Tall matrices and careful counts {disc=Linear Algebra | q=Paper Q15, Q18, Q72, Q87, Q90, Q95}

### What slipped and the rules

**What slipped.** $QQ^{T}=I$ was taken as true for a tall matrix, and counts forgot the first digit or the repeats.

:::theorem Rule 1 · Orthonormal columns
If the $k$ columns of $Q$ are orthonormal, $Q^{T}Q=I_k$ always. $QQ^{T}$ is the projection onto the columns. It is $I$ only when $Q$ is square.
:::

:::theorem Rule 2 · More equations than unknowns
$A$ is $m\times n$ with rank $n<m$: $Ax=b$ has **no** solution or exactly **one**. Never infinitely many, because the columns are independent.
:::

:::theorem Rule 3 · Fill the hardest place first
Numbers with different digits: the last digit decides even or odd, and the first digit must not be 0. If 0 can stand at the end, split into two cases.
:::

:::theorem Rule 4 · "At least two alike"
$P=1-P(\text{all different})$, with $6\cdot5\cdot4\cdots$ on top and $6^{k}$ at the bottom for $k$ dice.
:::

### Worked example

:::example Even three-digit numbers with different digits
**Last digit 0:** the first digit has 9 choices, the middle one 8: 72. **Last digit 2, 4, 6 or 8:** 4 choices; the first digit is not 0 and not the last: 8; the middle one: 8. $4\cdot8\cdot8=256$. **Together** $72+256=328$.

**A tall $Q$.** $Q=\begin{bmatrix}1&0\\0&1\\0&0\end{bmatrix}$: $Q^{T}Q=I_2$. $QQ^{T}(a,b,c)^{T}=(a,b,0)^{T}$: the third entry is lost, so $QQ^{T}\ne I_3$.
:::

### New questions

:::pq MCQ|C|New · like Q15
$Q$ is a $5\times2$ matrix with orthonormal columns. Which ONE of the following is correct?

- (A) $Q^TQ=I_2$ and $QQ^T=I_5$
- (B) $QQ^T=I_5$, and $Q^TQ$ is a projection matrix of rank 2
- (C) $Q^TQ=I_2$, and $QQ^T$ is a projection matrix of rank 2
- (D) $Q^{-1}=Q^T$
:::

:::ans Solution
**Dot products of the columns.** $Q^TQ=I_2$. **The other order** is $5\times5$ with rank 2, so it cannot be $I_5$. **What is it?** $(QQ^T)^2=Q(Q^TQ)Q^T=QQ^T$: the projection onto the space of the columns. $Q$ is not square, so it has no inverse. Answer **(C)**.
:::

:::hint
Write the sizes. The entries of $Q^TQ$ are the dot products of the columns.
:::

:::pq NAT|1.56(1.555to1.565)|New · like Q18
$q_1=(0.6,0.8,0)^T$ and $q_2=(0,0,1)^T$ are orthonormal, and $b=(3,1,5)^T$. The entry number 1 of the projection of $b$ onto the plane of $q_1$ and $q_2$ is ______ (rounded off to two decimal places).
:::

:::ans Solution
**Two dot products.** $q_1^Tb=2.6$ and $q_2^Tb=5$. **Add the parts.** $p=2.6\,q_1+5\,q_2=(1.56,2.08,5)^T$. **Entry 1:** $\mathbf{1.56}$. Each basis vector works alone, because the two are perpendicular and have the length 1.
:::

:::hint
$p=(q_1^Tb)q_1+(q_2^Tb)q_2$. With an orthonormal basis no system has to be solved.
:::

:::pq MCQ|B|New · like Q87
$A$ is a $6\times4$ matrix of rank 4. How many solutions can $Ax=b$ have, for the different $b\in\mathbb{R}^{6}$?

- (A) None or infinitely many, depending on $b$
- (B) None or exactly one, depending on $b$
- (C) Infinitely many for every $b$
- (D) Exactly one for every $b$
:::

:::ans Solution
**Columns.** The rank is 4, the number of columns: the columns are independent, so a solution is unique if there is one. **Rows.** The rank is less than 6, so some $b$ cannot be reached and has no solution. **Together:** none or one. Answer **(B)**.
:::

:::hint
Rank = number of columns: at most one solution. Rank = number of rows: at least one solution.
:::

:::pq NAT|0.44(0.435to0.445)|New · like Q72
Three fair dice are thrown. The probability that **at least two** of them show the same number is ______ (rounded off to two decimal places).
:::

:::ans Solution
**All different.** $\tfrac66\cdot\tfrac56\cdot\tfrac46=\tfrac{5}{9}$. **Subtract from 1.** $1-\tfrac{5}{9}=\tfrac{4}{9}\approx\mathbf{0.44}$. Counting the cases with exactly two, exactly three and so on would take much longer.
:::

:::hint
“At least two alike” is the opposite of “all different”.
:::

:::pq NAT|328|New · like Q90
The number of three-digit **even** numbers with three different digits is ______ .
:::

:::ans Solution
**Last digit 0.** Then $9\cdot8=72$ choices for the first two. **Last digit 2, 4, 6 or 8.** 4 choices; the first digit is not 0 and not the last digit: 8 choices; the middle digit: 8 choices. $4\cdot8\cdot8=256$. **Add.** $72+256=\mathbf{328}$. The two cases are needed because 0 may stand last but not first.
:::

:::hint
Fill the places with the hardest rule first: the last digit, then the first digit.
:::

:::pq NAT|4|New · like Q95
A fair die has 16 equally likely sides. The entropy of one throw, in bits, is ______ .
:::

:::ans Solution
**Equal chances.** $H=-\sum p\lg p=-16\cdot\tfrac1{16}\lg\tfrac1{16}=\lg16$. **Power of two.** $16=2^{4}$. **Answer.** **4** bits: 4 yes-no questions, each of which halves what is left.
:::

:::hint
All sides are equally likely. How many yes-no questions find the side?
:::
