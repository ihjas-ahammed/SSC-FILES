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

{{q set_test select_or join_with_key two_shared divide_by_empty}}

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

{{q attribute_kinds cascade_count rejected_changes}}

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

{{q wild_sine bounded_waves corners hump convex_facts cosine_limit}}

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

{{q halving_work deepening_count deepening_facts list_alias}}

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

{{q negate_if negate_nested equivalents}}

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

{{q tall_orthonormal project_on_basis how_many_solutions two_dice_alike digits_distinct fair_entropy}}
