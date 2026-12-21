# Test each candidate on its own {tab=WEEK 4 · DAY 1 · FOUR READINGS}

## Keep a row when a witness exists {disc=Database Management & Warehousing | q=GATE DA 2026 · Q.59}

:::exam GATE DA 2026 · Q.59 · NAT · paper p. 38

Let there be two relations $X$ and $Y$ as shown. $X$ has three columns $P$, $Q$ and $R$. $Y$ has two columns $P$ and $S$.

**X**

| $P$ | $Q$ | $R$ |
| --- | --- | --- |
| P1 | Q1 | R1 |
| P2 | Q2 | R2 |
| P3 | Q3 | R2 |

**Y**

| $P$ | $S$ |
| --- | --- |
| P1 | 10 |
| P1 | 15 |
| P2 | 20 |
| P3 | 1 |

Consider that the following tuple relational calculus expression is evaluated.

$$\{t\mid t\in X\wedge\exists z\in X\,(t[P]=z[P])\ \wedge\ \exists m\in Y\,(m[P]=t[P]\wedge m[S]>1)\}$$

The number of tuples that will be returned is ______ . (Answer in **integer**)

:::

### Describe the rows you want

A *relation* is a table: each row is a *tuple*, and each column is an *attribute*. The relational algebra ($\sigma$, $\Pi$, $\bowtie$) gives the **steps** that build an answer. The **tuple relational calculus** works the other way: ==it describes the rows we want by a condition, and it gives no steps.== Silberschatz calls it a *nonprocedural* language. A query has the form

$$\{t\mid P(t)\}$$

read "the set of all tuples $t$ such that $P(t)$ is true". The braces $\{\ \}$ mean "the set of", and the bar $\mid$ means "such that".

![An open ledger book with a lens resting on one ruled row; some rows carry a small green tick and the others do not.](assets/term-cues/tuple-relational-calculus.jpg){cue}

:::check
In the query $\{t\mid P(t)\}$, what does the bar $\mid$ mean?
(a) divided by  (b) such that  (c) or else  (d) size of
:::

:::ans Check
**(b)** $\{t\mid P(t)\}$ is "the set of tuples $t$ such that $P(t)$".
:::

These symbols appear in the queries of this reading. Each one is taught again where it is first used.

| Symbol | Read it as | Example |
| --- | --- | --- |
| $t\in r$ | $t$ is a row of $r$ | $t\in Loan$ |
| $t[A]$ | the value of $t$ in column $A$ | $t[amount]$ |
| $\wedge$ | and: both parts true | $p\wedge q$ |
| $\vee$ | or: at least one part true | $p\vee q$ |
| $\neg$ | not | $\neg(t\in r)$ |
| $\exists s\in r\,(\dots)$ | there is a row $s$ of $r$ with $\dots$ | $\exists s\in Copy\,(\dots)$ |
| $\forall s\in r\,(\dots)$ | every row $s$ of $r$ has $\dots$ | $\forall s\in Exam\,(\dots)$ |

The letter $t$ is a **tuple variable**: ==a name that stands for one tuple at a time==, as $x$ stands for one number at a time in $\{x\mid x>3\}$. The query tries each possible tuple as $t$ and keeps the tuples that make $P(t)$ true.

![An empty picture frame on a stand slides along a row of small paintings and stops over one of them.](assets/term-cues/tuple-variable.jpg){cue}

:::check
The set $\{x\mid x\in\{1,2,3,4,5\}\wedge x>3\}$ tries each number of $\{1,2,3,4,5\}$ as $x$. How many numbers does it hold?
(a) 5  (b) 3  (c) 4  (d) 2
:::

:::ans Check
**(d)** Only 4 and 5 are greater than 3.
:::

The **attribute value** $t[A]$ is ==the value of tuple $t$ in column $A$.== For the row (L2, Agra, 1500) of $Loan(lno, branch, amount)$, $t[branch]=\text{Agra}$ and $t[amount]=1500$.

![One long card with three compartments; tweezers lift the coin out of the middle compartment only.](assets/term-cues/attribute-value.jpg){cue}

:::check
$t$ is the row (B7, Goa, 52) of $Bus(bno, city, seats)$. What is $t[seats]$?
(a) B7  (b) Goa  (c) 52  (d) 3
:::

:::ans Check
**(c)** $seats$ is the third column, and its value in this row is 52.
:::

The **membership** atom $t\in r$ is ==true when $t$ is one of the rows of relation $r$.== It also fixes the columns of $t$: if a query says $t\in Loan$, every answer row has the columns $(lno, branch, amount)$ of $Loan$.

![A card is dropped into a wooden box that already holds a neat stack of similar cards.](assets/term-cues/membership.jpg){cue}

:::check
A query is $\{t\mid t\in Bus\wedge t[seats]>40\}$, with $Bus(bno, city, seats)$. Which columns does each answer row have?
(a) only $seats$  (b) $bno$, $city$, $seats$  (c) only $bno$  (d) $bno$ and $seats$
:::

:::ans Check
**(b)** $t\in Bus$ makes every answer row a whole row of $Bus$.
:::

A **formula** is ==the condition $P(t)$: atoms joined by $\wedge$, $\vee$, $\neg$.== Silberschatz lists three kinds of atom: $s\in r$; $s[x]\,\theta\,u[y]$, which compares two attribute values; and $s[x]\,\theta\,c$, which compares a value with a constant $c$. Here $\theta$ (theta) is one of the comparisons $<,\ \le,\ =,\ \ne,\ >,\ \ge$.

![A brass gate with a needle: one card tips the needle onto a green mark, another card would tip it onto a red mark.](assets/term-cues/formula.jpg){cue}

:::see One relation, one condition
**Loan**

| $lno$ | $branch$ | $amount$ |
| --- | --- | --- |
| L1 | Pune | 900 |
| L2 | Agra | 1500 |
| L3 | Pune | 2000 |

<->

$\{t\mid t\in Loan\wedge t[amount]>1200\}$

| $lno$ | $branch$ | $amount$ |
| --- | --- | --- |
| L2 | Agra | 1500 |
| L3 | Pune | 2000 |

Each row of $Loan$ is tried as $t$. L1 fails: $900>1200$ is false.
:::

:::check
**Bus** has the rows (B1, Goa, 40), (B2, Pune, 52), (B3, Goa, 60) on $(bno, city, seats)$. How many rows does $\{t\mid t\in Bus\wedge t[seats]>40\}$ return?
(a) 1  (b) 3  (c) 0  (d) 2
:::

:::ans Check
**(d)** B2 (52) and B3 (60) pass; B1 fails because $40>40$ is false.
:::

:::check
The same **Bus** rows: (B1, Goa, 40), (B2, Pune, 52), (B3, Goa, 60). How many rows does $\{t\mid t\in Bus\wedge t[city]=\text{Goa}\wedge t[seats]\ge40\}$ return?
(a) 2  (b) 1  (c) 3  (d) 0
:::

:::ans Check
**(a)** B1 (Goa, 40) and B3 (Goa, 60) pass; $\ge$ includes 40. B2 is in Pune.
:::

### One witness is enough

To ask about a **second** relation, the calculus uses "there exists". Silberschatz: "$\exists\,t\in r\,(Q(t))$ means there exists a tuple $t$ in relation $r$ such that predicate $Q(t)$ is true." The **existential quantifier** $\exists s\in r\,(Q(s))$ is ==true when at least one row $s$ of $r$ makes $Q(s)$ true, and false when no row does.==

![A row of closed drawers; exactly one drawer is pulled open and holds a small gold key.](assets/term-cues/existential-quantifier.jpg){cue}

A row that makes $Q$ true is a **witness**: ==one row that proves the "there exists" true.== One witness is enough. A second witness changes nothing.

![A card on the left and a matching card on the right joined by a gold thread; a hand holds up the right card as proof.](assets/term-cues/witness.jpg){cue}

:::look "There exists" is a long "or"

:::wdm
$$\begin{aligned}&r=\{s_1,s_2,s_3\} &&\text{three rows}\\ &\exists s\in r\,(Q(s)) &&\text{the claim}\\ &Q(s_1)\vee Q(s_2)\vee Q(s_3) &&\text{test each row}\\ &\text{true if one part is true} &&\text{one witness is enough}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&r=\{s_1,s_2,s_3\}\\ &\qquad\class{rsn}{\scriptstyle \text{three rows}}\\ &\exists s\in r\,(Q(s))\\ &\qquad\class{rsn}{\scriptstyle \text{the claim}}\\ &Q(s_1)\vee Q(s_2)\vee Q(s_3)\\ &\qquad\class{rsn}{\scriptstyle \text{test each row}}\\ &\text{true if one part is true}\\ &\qquad\class{rsn}{\scriptstyle \text{one witness is enough}}\end{aligned}$$
:::

:::

:::check
**Emp** has the rows (E1, 30), (E2, 55), (E3, 41) on $(eid, salary)$. Is $\exists s\in Emp\,(s[salary]>50)$ true?
(a) false, two rows fail  (b) true, E2 is a witness  (c) true, E3 is a witness  (d) false, rows must all pass
:::

:::ans Check
**(b)** $55>50$, so E2 is a witness. One witness is enough.
:::

:::check
**Emp** has the rows (E1, 30), (E2, 55), (E3, 41) on $(eid, salary)$. Is $\exists s\in Emp\,(s[salary]>60)$ true?
(a) true, E2 is the closest  (b) true, one row is enough  (c) false, no row is a witness  (d) false, only E1 fails it
:::

:::ans Check
**(c)** 30, 55 and 41 are all at most 60, so no row is a witness.
:::

The inside of an $\exists$ can compare the witness with $t$. Then each candidate $t$ needs **its own** witness.

:::see Keep a book when a copy of it is on shelf S1
**Book**

| $isbn$ | $title$ |
| --- | --- |
| 11 | Optics |
| 12 | Logic |
| 13 | Sets |

**Copy**

| $isbn$ | $shelf$ |
| --- | --- |
| 11 | S1 |
| 11 | S1 |
| 12 | S2 |

<->

$\{t\mid t\in Book\wedge\exists c\in Copy\,(c[isbn]=t[isbn]\wedge c[shelf]=\text{S1})\}$

| $isbn$ | $title$ |
| --- | --- |
| 11 | Optics |

Optics has two witnesses and is written **once**. Logic has a copy, but on S2: no witness. Sets has no copy at all.
:::

![A lamplighter walks along a row of cards; above one card a matching card hovers, joined by a gold thread, and that card glows green; the next card has no partner and stays plain.](assets/teach-lantern.jpg)

**Which variable gives the rows?** A **free variable** is ==a tuple variable that no $\exists$ or $\forall$ introduces; the answer rows are its values.== A **bound variable** is ==introduced by $\exists s\in r$ or $\forall s\in r$; it lives only inside its brackets and never appears in the answer.== In the query above, $t$ is free and $c$ is bound: the answer rows are **Book** rows, never **Copy** rows. The usual mistake is to list the witness rows instead of the rows of $t$.

![An empty picture frame stands alone on an easel, attached to nothing.](assets/term-cues/free-variable.jpg){cue}

![A small frame is tied by a short gold chain to a wooden box and can only move around that box.](assets/term-cues/bound-variable.jpg){cue}

:::check
In $\{t\mid t\in Course\wedge\exists e\in Enrol\,(e[cid]=t[cid])\}$, the rows of which relation are returned?
(a) $Enrol$ rows  (b) $Course$ rows  (c) pairs of both  (d) $cid$ values only
:::

:::ans Check
**(b)** $t$ is the free variable and $t\in Course$; $e$ is bound and never printed.
:::

:::check msq
**Course** has rows (C1, DBMS), (C2, Optics), (C3, Logic) on $(cid, name)$. **Enrol** has rows (S1, C1), (S2, C1), (S3, C3) on $(sid, cid)$. Which rows does $\{t\mid t\in Course\wedge\exists e\in Enrol\,(e[cid]=t[cid])\}$ return?
(a) (S1, C1)  (b) (C1, DBMS)  (c) (C2, Optics)  (d) (C3, Logic)
:::

:::ans Check
**(b), (d)** C1 has witnesses S1 and S2, C3 has witness S3, C2 has none. (a) is an $Enrol$ row, and $Enrol$ rows are never printed.
:::

**A row is always its own witness.** When $t\in r$, the clause $\exists z\in r\,(t[A]=z[A])$ always holds, because $t$ itself is a row of $r$ with the same value in $A$.

:::look Why $\exists z\in r\,(t[A]=z[A])$ removes nothing

:::wdm
$$\begin{aligned}&t\in r &&\text{given}\\ &\text{choose } z=t &&\text{z is a row of } r\\ &t[A]=z[A] &&\text{same row, same value}\\ &\exists z\in r\,(t[A]=z[A]) &&t\text{ is its own witness}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&t\in r\\ &\qquad\class{rsn}{\scriptstyle \text{given}}\\ &\text{choose } z=t\\ &\qquad\class{rsn}{\scriptstyle \text{z is a row of } r}\\ &t[A]=z[A]\\ &\qquad\class{rsn}{\scriptstyle \text{same row, same value}}\\ &\exists z\in r\,(t[A]=z[A])\\ &\qquad\class{rsn}{\scriptstyle t\text{ is its own witness}}\end{aligned}$$
:::

The clause is true for every candidate, so it keeps every row of $r$. It matters only when the inside asks for something more, such as $t[A]=z[A]\wedge t[B]\ne z[B]$ (a **different** row with the same $A$).
:::

![A card stands in front of an oval mirror; its reflection is joined to it by a gold thread.](assets/teach-mirror.jpg)

:::check
**Part** has rows (K1, red), (K2, blue), (K3, red) on $(pid, colour)$. How many rows does $\{t\mid t\in Part\wedge\exists z\in Part\,(t[colour]=z[colour])\}$ return?
(a) 1  (b) 2  (c) 0  (d) 3
:::

:::ans Check
**(d)** Each row is its own witness, so all 3 rows pass.
:::

:::check
**Part** has rows (K1, red), (K2, blue), (K3, red) on $(pid, colour)$. How many rows does $\{t\mid t\in Part\wedge\exists z\in Part\,(t[colour]=z[colour]\wedge t[pid]\ne z[pid])\}$ return?
(a) 2  (b) 3  (c) 1  (d) 0
:::

:::ans Check
**(a)** K1 and K3 share red with a **different** row; K2 is the only blue row, and it cannot use itself because $t[pid]\ne z[pid]$.
:::

**A strict comparison leaves out the boundary.** In $m[S]>5$, a witness with $m[S]=5$ fails, because $5>5$ is false. Read $>$ and $\ge$ with care.

:::check
**Pay** has rows (E1, 5), (E2, 5), (E3, 9) on $(eid, bonus)$. **Emp** has rows (E1), (E2), (E4) on $(eid)$. How many rows does $\{t\mid t\in Emp\wedge\exists m\in Pay\,(m[eid]=t[eid]\wedge m[bonus]>5)\}$ return?
(a) 0  (b) 1  (c) 2  (d) 3
:::

:::ans Check
**(a)** E1 has bonus 5, and $5>5$ is false. E2 also has only 5. E4 has no $Pay$ row. E3 is not in $Emp$. No row passes.
:::

### Every, none, and how many rows

The **universal quantifier** $\forall s\in r\,(Q(s))$ is ==true when every row $s$ of $r$ makes $Q(s)$ true.== One row that fails makes it false. If $r$ has no rows, there is no row that fails, so $\forall$ is true.

![A row of five equal small bottles, each with a green seal on its cork; none is missing.](assets/term-cues/universal-quantifier.jpg){cue}

The **negation** $\neg$ ==turns true into false and false into true.== So $\neg\exists s\in r\,(Q(s))$ says "**no** row of $r$ is a witness".

![A lit lamp on the left and the same lamp dark on the right, with a curved arrow between them.](assets/term-cues/negation.jpg){cue}

:::look "For every row" is "no row fails" (Silberschatz, rule 2)

:::wdm
$$\begin{aligned}&\forall s\in r\,(Q(s)) &&\text{every row passes}\\ &\text{no row } s \text{ has } \neg Q(s) &&\text{no row fails}\\ &\neg\exists s\in r\,(\neg Q(s)) &&\text{written with }\exists\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&\forall s\in r\,(Q(s))\\ &\qquad\class{rsn}{\scriptstyle \text{every row passes}}\\ &\text{no row } s \text{ has } \neg Q(s)\\ &\qquad\class{rsn}{\scriptstyle \text{no row fails}}\\ &\neg\exists s\in r\,(\neg Q(s))\\ &\qquad\class{rsn}{\scriptstyle \text{written with }\exists}\end{aligned}$$
:::

:::

:::see Students with no mark below 40
**Student**

| $sid$ | $name$ |
| --- | --- |
| S1 | Ira |
| S2 | Jay |
| S3 | Kim |

**Mark**

| $sid$ | $score$ |
| --- | --- |
| S1 | 72 |
| S1 | 35 |
| S2 | 64 |

<->

$\{t\mid t\in Student\wedge\neg\exists m\in Mark\,(m[sid]=t[sid]\wedge m[score]<40)\}$

| $sid$ | $name$ |
| --- | --- |
| S2 | Jay |
| S3 | Kim |

Ira has a witness (35), so $\neg\exists$ is false. Kim has no mark at all: no witness, so she is kept.
:::

:::check
**Mark** has rows (S1, 72), (S1, 35), (S2, 64) on $(sid, score)$. For $t$ with $t[sid]=\text{S3}$, which value does $\exists m\in Mark\,(m[sid]=t[sid])$ take?
(a) true, S3 is in Student  (b) unknown, S3 has no row  (c) true, every row is checked  (d) false, S3 has no witness
:::

:::ans Check
**(d)** No row of $Mark$ has $sid=\text{S3}$, so there is no witness: $\exists$ is false.
:::

:::check msq
**Team** has rows (T1, 4), (T1, 9), (T2, 7) on $(tid, goals)$. Which statements are true?
(a) $\forall s\in Team\,(s[goals]>3)$ is true  (b) $\exists s\in Team\,(s[goals]>8)$ is true  (c) $\forall s\in Team\,(s[goals]>5)$ is true  (d) $\neg\exists s\in Team\,(s[goals]=7)$ is true
:::

:::ans Check
**(a), (b)** (a): 4, 9 and 7 are all above 3. (b): 9 is a witness. (c) fails at 4. (d) is false because (T2, 7) is a witness for $goals=7$.
:::

**How many rows are returned?** The answer is a **set** of values of the free variable. When the formula says $t\in r$, each candidate is a row of $r$, and each row that passes is counted **once**, however many witnesses it has. So the count is at most the number of rows of $r$.

:::check
**Shop** has 5 rows. A query is $\{t\mid t\in Shop\wedge\exists o\in Order\,(o[sid]=t[sid])\}$, and $Order$ has 40 rows. What is the largest possible number of rows returned?
(a) 40  (b) 45  (c) 5  (d) 200
:::

:::ans Check
**(c)** Each answer row is a $Shop$ row, counted once.
:::

:::card Read a tuple-calculus query
1. **Find the free variable and its relation.** The answer rows are its values. Example: in $\{t\mid t\in Book\wedge\dots\}$ the answer rows are $Book$ rows.
2. **Try each candidate row on its own.** Test every clause for that one row. Example: L1 of $Loan$ fails $t[amount]>1200$.
3. **For $\exists s\in r$, look for one witness.** One is enough; a second adds nothing. Example: Optics has two copies on S1 and is kept once.
4. **$\exists z\in r\,(t[A]=z[A])$ with $t\in r$ is always true.** $t$ is its own witness. Example: every $Part$ row passes $t[colour]=z[colour]$.
5. **Read $>$ and $\ge$ exactly.** A boundary value passes $\ge$ but fails $>$. Example: a bonus of 5 fails $bonus>5$.
6. **$\forall$: no row may fail. $\neg\exists$: no row may be a witness.** Example: Kim, with no marks, passes "no mark below 40".
7. **Count each kept row once.** Example: at most as many rows as the relation of $t$.
:::

### Practice
:::card Read a tuple-calculus query
1. **Find the free variable and its relation.** Example: in $\{t\mid t\in Book\wedge\dots\}$ the answer rows are $Book$ rows.
2. **Try each candidate row on its own.** Example: L1 of $Loan$ fails $t[amount]>1200$.
3. **For $\exists s\in r$, look for one witness.** Example: Optics has two copies on S1 and is kept once.
4. **$\exists z\in r\,(t[A]=z[A])$ with $t\in r$ is always true.** Example: every $Part$ row passes $t[colour]=z[colour]$.
5. **Read $>$ and $\ge$ exactly.** Example: a bonus of 5 fails $bonus>5$.
6. **$\forall$: no row may fail. $\neg\exists$: no row may be a witness.** Example: Kim, with no marks, passes "no mark below 40".
7. **Count each kept row once.** Example: at most as many rows as the relation of $t$.
:::

:::pq NAT|2|Practice 1
Consider the relations $borrower(cname, lno)$ and $loan(lno, branch)$.

**borrower**

| $cname$ | $lno$ |
| --- | --- |
| Adams | L16 |
| Hayes | L15 |
| Jones | L17 |
| Smith | L23 |
| Adams | L15 |

**loan**

| $lno$ | $branch$ |
| --- | --- |
| L15 | Perryridge |
| L16 | Perryridge |
| L17 | Downtown |
| L23 | Redwood |

The query $\{t\mid\exists s\in borrower\,(t[cname]=s[cname]\wedge\exists u\in loan\,(u[lno]=s[lno]\wedge u[branch]=\text{“Perryridge”}))\}$ returns tuples on the single attribute $cname$. The number of tuples returned is ______ .

:::

:::ans Solution
**Free variable.** $t$ is free and has only the attribute $cname$; $s$ and $u$ are bound. **Witnesses.** A name is kept when some $borrower$ row $s$ with that name has a loan $u$ at Perryridge. Adams: (Adams, L16) and L16 is at Perryridge, so yes. Hayes: (Hayes, L15), L15 at Perryridge, yes. Jones: L17 is Downtown, no. Smith: L23 is Redwood, no. **Count once.** Adams has two witnesses (L16 and L15) but is one tuple. The answer is $\{(\text{Adams}),(\text{Hayes})\}$: **2** tuples (Silberschatz §3.6.1, Figure 3.37).
:::

:::pq MCQ|C|Practice 2
Consider $Emp(eid, name)$ and $Works(eid, pno, hours)$. Which expression returns the $Emp$ tuples of the employees who work **more than 10 hours on at least one** project?

- (A) $\{t\mid t\in Works\wedge\exists e\in Emp\,(e[eid]=t[eid]\wedge t[hours]>10)\}$
- (B) $\{t\mid t\in Emp\wedge\forall w\in Works\,(w[eid]=t[eid]\wedge w[hours]>10)\}$
- (C) $\{t\mid t\in Emp\wedge\exists w\in Works\,(w[eid]=t[eid]\wedge w[hours]>10)\}$
- (D) $\{t\mid t\in Emp\wedge\exists w\in Works\,(w[eid]=t[eid]\vee w[hours]>10)\}$
:::

:::ans Solution
**Free variable.** The answer rows must be $Emp$ tuples, so the query needs $t\in Emp$; (A) returns $Works$ rows. **At least one.** "On at least one project" is one witness: $\exists w\in Works$, with both conditions on the **same** witness, joined by $\wedge$. (B) asks that **every** $Works$ row belongs to $t$ and has more than 10 hours, which is almost never true. (D) uses $\vee$, so any $w$ with more than 10 hours, of any employee, is a witness for every employee. Answer **(C)**.
:::

:::pq MSQ|B,D|Practice 3
Consider $R(A, B)$ and $S(A, C)$.

**R**

| $A$ | $B$ |
| --- | --- |
| 1 | x |
| 2 | y |
| 3 | z |

**S**

| $A$ | $C$ |
| --- | --- |
| 1 | 4 |
| 1 | 9 |
| 3 | 2 |

Let $Q_1=\{t\mid t\in R\wedge\neg\exists s\in S\,(s[A]=t[A])\}$ and $Q_2=\{t\mid t\in R\wedge\exists s\in S\,(s[A]=t[A])\wedge\forall s\in S\,(s[A]=t[A]\Rightarrow s[C]>3)\}$, where $p\Rightarrow q$ means "if $p$ then $q$". Which of the following statements is/are correct?

- (A) $Q_1$ returns the two rows (1, x) and (3, z)
- (B) $Q_1$ returns exactly the one row (2, y)
- (C) $Q_2$ returns exactly the two rows (1, x), (3, z)
- (D) $Q_2$ returns exactly the one row (1, x)
:::

:::ans Solution
**$Q_1$: no witness.** Rows with $A=1$ and $A=3$ have witnesses in $S$; $A=2$ has none. So $Q_1=\{(2,y)\}$: (B) is true and (A) is false. **$Q_2$: at least one $S$ row, and every $S$ row with the same $A$ has $C>3$.** $A=1$: the rows (1, 4) and (1, 9) both have $C>3$, kept. $A=2$: no $S$ row, so the $\exists$ part fails. $A=3$: (3, 2) has $C=2$, which fails. So $Q_2=\{(1,x)\}$: (D) is true and (C) is false. Answer **(B), (D)**.
:::

:::pq NAT|2|Practice 4
Consider $R(A, B)$ and $S(A, C)$.

**R**

| $A$ | $B$ |
| --- | --- |
| a1 | 5 |
| a1 | 7 |
| a2 | 5 |
| a3 | 8 |
| a3 | 8 |

**S**

| $A$ | $C$ |
| --- | --- |
| a1 | 3 |
| a2 | 1 |
| a3 | 4 |
| a3 | 6 |

A relation holds each row once, so the repeated row (a3, 8) of $R$ is the same row. The number of tuples returned by $\{t\mid t\in R\wedge\exists u\in R\,(u[A]=t[A]\wedge u[B]\ne t[B])\wedge\exists v\in S\,(v[A]=t[A]\wedge v[C]\ge3)\}$ is ______ .

:::

:::ans Solution
**Distinct rows of $R$.** As a set, $R=\{(a1,5),(a1,7),(a2,5),(a3,8)\}$. **First $\exists$: another row with the same $A$ and a different $B$.** (a1, 5) has (a1, 7), and (a1, 7) has (a1, 5): both pass. (a2, 5) is alone in a2. (a3, 8) has only itself, and $8\ne8$ is false. **Second $\exists$: an $S$ row with the same $A$ and $C\ge3$.** a1 has (a1, 3), and $3\ge3$ is true. So (a1, 5) and (a1, 7) are kept: **2** tuples. Note that the self-witness rule does not apply, because $u[B]\ne t[B]$ asks for a different row.
:::


### GATE answer key
:::solution 2026 Q.59 · 2
$t$ ranges over $X$. The first clause $\exists z\in X\,(t[P]=z[P])$ holds for every row, since $z=t$ is a witness. The second clause needs a row of $Y$ with the same $P$ and $S>1$. P1 has (P1, 10) and (P1, 15), and P2 has (P2, 20), so both pass. P3 has only (P3, 1), and $1>1$ is false. The rows (P1, Q1, R1) and (P2, Q2, R2) are returned: **2** tuples.

Answer **2**.
:::


## What each pass settles {disc=Programming, Data Structures & Algorithms | q=GATE DA 2024 · Q.45}

:::exam GATE DA 2024 · Q.45 · MCQ · paper p. 28

Consider the following sorting algorithms:

- (i) Bubble sort
- (ii) Insertion sort
- (iii) Selection sort

Which **ONE** among the following choices of sorting algorithms sorts the numbers in the array [4, 3, 2, 1, 5] in increasing order after **exactly two** passes over the array?

- (A) (i) only
- (B) (iii) only
- (C) (i) and (iii) only
- (D) (ii) and (iii) only

:::

### Sorting, swaps and passes

**Sorting** is the problem of ==putting a list of numbers (the *keys*) into **nondecreasing order**: each key is at most the key after it.== Cormen states it as: the input is a sequence $\langle a_1,a_2,\dots,a_n\rangle$, and the output is a reordering $\langle a_1',a_2',\dots,a_n'\rangle$ with $a_1'\le a_2'\le\dots\le a_n'$. "Nondecreasing" allows equal keys side by side, as in 2, 5, 5, 9. "Increasing order" in an exam means the same.

![A shuffled row of rods of mixed heights on the left; the same rods stand in order from shortest to tallest on the right.](assets/term-cues/sorting.jpg){cue}

:::check
Which list is in nondecreasing order?
(a) [9, 5, 5, 2]  (b) [2, 5, 9, 5]  (c) [2, 5, 5, 9]  (d) [5, 2, 5, 9]
:::

:::ans Check
**(c)** Each key is at most the next: $2\le5\le5\le9$.
:::

In Python the keys sit in a list `A`, at the positions (indices) `0, 1, …, n-1`, where `n = len(A)`. All three algorithms of this reading sort **in place**: ==they rearrange the keys inside `A` itself and keep at most a fixed few keys outside it.==

![One wooden tray with fixed slots; two rods are lifted and exchanged within the same tray, and no second tray is used.](assets/term-cues/in-place.jpg){cue}

A **swap** ==exchanges the keys at two positions.== In Python, `A[i], A[j] = A[j], A[i]` does it in one line: both values on the right are read first, then both positions are written.

![Two blocks on a shelf exchange places; two curved arrows cross over each other.](assets/term-cues/swap.jpg){cue}

:::check
`A = [7, 3, 9]`. What is `A` after `A[0], A[2] = A[2], A[0]`?
(a) [3, 7, 9]  (b) [9, 3, 7]  (c) [7, 9, 3]  (d) [9, 7, 3]
:::

:::ans Check
**(b)** `A[0]` becomes 9 and `A[2]` becomes 7.
:::

A **pass** is ==one run of the outer loop of a sorting algorithm: one sweep over the part of the list that is not yet settled.== The three algorithms below each have an outer loop and an inner loop. When an exam says "after exactly two passes", it means: stop after the outer loop has run twice, and look at the list.

![A small brass lamp travels once along a row of blocks from the left end to the right end, leaving a dotted trail.](assets/term-cues/pass.jpg){cue}

:::check
An outer loop is written `for i in range(n - 1):`. With `n = 6`, how many passes does it make?
(a) 5  (b) 4  (c) 6  (d) 7
:::

:::ans Check
**(a)** `range(5)` gives `i = 0, 1, 2, 3, 4`: five passes.
:::

Each algorithm keeps a promise that is true at the start of every pass. Cormen calls it a **loop invariant**: ==a statement about the list that is true before the first pass and stays true after each pass.== When the loop ends, the invariant tells us why the list is sorted. Two words describe what the invariants promise.

![A row of slots where a rope barrier fences off the left part; the blocks inside the fence are in order, the blocks outside are mixed.](assets/term-cues/loop-invariant.jpg){cue}

A **sorted prefix** is ==a first part `A[0..k]` of the list whose keys are in nondecreasing order among themselves.== The keys after it can still be in any order.

![A shelf: the left part holds blocks in increasing height, the right part holds blocks in mixed order, with a thin gold line between them.](assets/term-cues/sorted-prefix.jpg){cue}

A key is in its **final position** ==when it already sits where it will be in the sorted list, and no later pass moves it.==

![A block rests in its slot under a small closed padlock.](assets/term-cues/final-position.jpg){cue}

:::check
The sorted form of [2, 1, 3] is [1, 2, 3]. In [2, 1, 3], which key is already in its final position?
(a) 2  (b) 1  (c) no key  (d) 3
:::

:::ans Check
**(d)** 3 is at the last position in both lists; 2 and 1 must exchange.
:::

### Bubble sort carries the largest to the end

**Bubble sort** ==compares each pair of neighbours from left to right and swaps the pair when the left key is larger.== In one pass the largest key of the unsettled part is carried, swap by swap, to the end of that part, like a bubble that rises.

![A row of blocks in a trough; the tallest block has been carried step by step to the far right end, with faint outlines of its earlier places.](assets/term-cues/bubble-sort.jpg){cue}

```python
def bubble_sort(A):
    n = len(A)
    for i in range(n - 1):            # pass i + 1
        for j in range(n - 1 - i):    # neighbours A[j], A[j + 1]
            if A[j] > A[j + 1]:
                A[j], A[j + 1] = A[j + 1], A[j]
```

:::see One pass of bubble sort on [5, 1, 4, 2, 8]
| Compare | Swap? | List after |
| --- | --- | --- |
| 5, 1 | yes | [1, 5, 4, 2, 8] |
| 5, 4 | yes | [1, 4, 5, 2, 8] |
| 5, 2 | yes | [1, 4, 2, 5, 8] |
| 5, 8 | no | [1, 4, 2, 5, 8] |

<->

5 is carried right until it meets the larger 8; then 8 is carried to the end. After pass 1 the largest key, **8, is in its final position**. The front, [1, 4, 2], is not sorted yet.
:::

![A long trough holding stones of mixed sizes; the largest stone is rolled to the far right end over its neighbours one by one.](assets/teach-trough.jpg)

**Why the largest key reaches the end.** Once the pass meets the largest key, every comparison after that has the largest key on the left, so every one of them swaps it one place right. The second pass does the same for the second largest key, and so on. **After $k$ passes, the last $k$ positions hold the $k$ largest keys in their final positions.**

:::check
What is the list after **one** pass of `bubble_sort` on [3, 1, 4, 2]?
(a) [1, 2, 3, 4]  (b) [3, 1, 2, 4]  (c) [1, 3, 4, 2]  (d) [1, 3, 2, 4]
:::

:::ans Check
**(d)** 3, 1 swap; 3, 4 stay; 4, 2 swap: [1, 3, 2, 4].
:::

:::check
`bubble_sort` has done 2 passes on a list of 6 keys. Which positions surely hold their final keys?
(a) the first two  (b) the last two  (c) the middle two  (d) no position yet
:::

:::ans Check
**(b)** Each pass settles one more key at the end.
:::

**How many comparisons?** Pass $i+1$ compares the neighbours $A[j],A[j+1]$ for $j=0,\dots,n-2-i$: that is $n-1-i$ comparisons, one fewer each pass, because the settled end is not compared again.

:::look All the comparisons of `bubble_sort` on $n$ keys

:::wdm
$$\begin{aligned}&\text{pass }1,2,\dots,n-1 &&\text{outer loop}\\ &(n-1)+(n-2)+\dots+1 &&n-1-i\text{ per pass}\\ &=\tfrac{(n-1)n}{2} &&\text{sum } 1+\dots+m=\tfrac{m(m+1)}{2}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&\text{pass }1,2,\dots,n-1\\ &\qquad\class{rsn}{\scriptstyle \text{outer loop}}\\ &(n-1)+(n-2)+\dots+1\\ &\qquad\class{rsn}{\scriptstyle n-1-i\text{ per pass}}\\ &=\tfrac{(n-1)n}{2}\\ &\qquad\class{rsn}{\scriptstyle \text{sum } 1+\dots+m=\tfrac{m(m+1)}{2}}\end{aligned}$$
:::

With $n=5$: $4+3+2+1=10$. The count does not depend on the keys; only the number of swaps does.
:::

:::check
With $n=6$ keys, how many comparisons does pass 3 of `bubble_sort` make?
(a) 3  (b) 5  (c) 4  (d) 6
:::

:::ans Check
**(a)** $n-1-i$ with $i=2$: $6-1-2=3$.
:::

:::check msq
One pass of `bubble_sort` is run on [4, 1, 3, 2]. Which statements are true afterwards?
(a) 4 is at the last position  (b) the list is now sorted  (c) 1 is at the first position  (d) exactly three swaps were made
:::

:::ans Check
**(a), (c), (d)** [4, 1, 3, 2] → [1, 4, 3, 2] → [1, 3, 4, 2] → [1, 3, 2, 4]: three swaps, and 3, 2 are still out of order, so (b) is false.
:::

Cormen's version (Problem 2-2) runs its inner loop from the right end to the left and carries the **smallest** key to the **front** in each pass. It is the mirror image of the version above: after $k$ passes the first $k$ positions are final. Read the code an exam gives to see which end it settles.

### Insertion sort grows a sorted prefix

**Insertion sort** ==takes the next key and moves it left, past every larger key, into its place in the sorted prefix.== Cormen compares it with sorting a hand of playing cards: take one card at a time from the table and insert it into the right place among the cards already in the hand. Goodrich's Python code:

![A hand holds a fan of ordered playing cards and slides one new card into the gap where it belongs.](assets/term-cues/insertion-sort.jpg){cue}

```python
def insertion_sort(A):
    for k in range(1, len(A)):        # pass k
        cur = A[k]                    # the key to insert
        j = k
        while j > 0 and A[j - 1] > cur:
            A[j] = A[j - 1]           # shift a larger key right
            j -= 1
        A[j] = cur
```

![Two hands: the left holds a neat fan of ordered cards, the right slides one more card into its place inside the fan.](assets/teach-cards.jpg)

:::see Insertion sort on [5, 2, 4, 6, 1, 3] (Cormen, Figure 2.2)
| Pass | Key inserted | List after the pass |
| --- | --- | --- |
| 1 | 2 | [2, 5, 4, 6, 1, 3] |
| 2 | 4 | [2, 4, 5, 6, 1, 3] |
| 3 | 6 | [2, 4, 5, 6, 1, 3] |
| 4 | 1 | [1, 2, 4, 5, 6, 3] |
| 5 | 3 | [1, 2, 3, 4, 5, 6] |

<->

After pass $k$ the first $k+1$ keys are sorted **among themselves**. They are not final: in pass 4 the key 1 pushes 2, 4, 5 and 6 one place right.
:::

**The invariant (Cormen).** At the start of pass $k$, `A[0..k-1]` holds the keys that were first in positions `0..k-1`, now in sorted order. So after $k$ passes the sorted prefix has $k+1$ keys, and the keys to its right are **untouched**. A small key that is still to the right will later move every key of the prefix that is larger than it.

:::check
What is the list after **one** pass of `insertion_sort` on [8, 3, 5, 1]?
(a) [3, 5, 8, 1]  (b) [3, 8, 5, 1]  (c) [1, 3, 5, 8]  (d) [8, 3, 1, 5]
:::

:::ans Check
**(b)** Pass 1 inserts 3 before 8: [3, 8, 5, 1].
:::

:::check
After **two** passes, `insertion_sort` turns [8, 3, 5, 1] into [3, 5, 8, 1]. Is 8 in its final position?
(a) yes, it is the largest  (b) yes, the prefix is sorted  (c) no, 1 still moves it  (d) no, 8 moves to the front
:::

:::ans Check
**(c)** The key 1 will push 3, 5 and 8 one place right; 8 ends at the last position.
:::

:::check
In pass 3, `insertion_sort` inserts the key 1 into [3, 5, 8, 1]. How many keys does it shift right?
(a) 1  (b) 2  (c) 0  (d) 3
:::

:::ans Check
**(d)** 8, 5 and 3 are all larger than 1, so all three shift right.
:::

:::check msq
`insertion_sort` has done $k$ passes on a list of $n>k+1$ keys. Which statements are always true?
(a) `A[0..k]` is sorted among itself  (b) `A[0..k-1]` holds the $k$ smallest keys  (c) the keys after `A[k]` are untouched  (d) the last $k$ keys are in final place
:::

:::ans Check
**(a), (c)** The prefix is sorted among itself, and the keys after it are not touched yet. (b) fails for [8, 3, 5, 1]: after one pass `A[0]` is 3, not the smallest key 1. (d) is the bubble-sort promise.
:::

### Selection sort fixes one position per pass

**Selection sort** (Cormen, Exercise 2.2-2) ==finds the smallest key of the unsettled part and swaps it into the first unsettled position.== Pass 1 puts the smallest key at `A[0]`, pass 2 puts the second smallest at `A[1]`, and so on.

![Tongs pick the smallest pebble out of a mixed heap and place it in the first empty slot at the left of a row of slots.](assets/term-cues/selection-sort.jpg){cue}

```python
def selection_sort(A):
    n = len(A)
    for i in range(n - 1):            # pass i + 1
        m = i                         # index of the smallest so far
        for j in range(i + 1, n):
            if A[j] < A[m]:
                m = j
        A[i], A[m] = A[m], A[i]       # one swap per pass
```

![Tongs lift the smallest pebble from a heap into the leftmost empty slot; two slots on the left already hold small pebbles.](assets/teach-tongs.jpg)

:::see Selection sort on [64, 25, 12, 22, 11]
| Pass | Smallest of the rest | List after the pass |
| --- | --- | --- |
| 1 | 11 | [11, 25, 12, 22, 64] |
| 2 | 12 | [11, 12, 25, 22, 64] |
| 3 | 22 | [11, 12, 22, 25, 64] |
| 4 | 25 | [11, 12, 22, 25, 64] |

<->

**After $k$ passes the first $k$ positions hold the $k$ smallest keys in their final positions.** The rest is in any order. Pass 4 swaps 25 with itself.
:::

It needs only $n-1$ passes: when the first $n-1$ keys are the $n-1$ smallest, in order, the one key left is the largest, and it is already at the end.

:::check
What is the list after **one** pass of `selection_sort` on [6, 2, 9, 1]?
(a) [2, 6, 9, 1]  (b) [1, 6, 9, 2]  (c) [1, 2, 9, 6]  (d) [6, 2, 1, 9]
:::

:::ans Check
**(b)** The smallest key, 1, is swapped with `A[0]` = 6: [1, 2, 9, 6].
:::

:::check
How many swaps does one pass of `selection_sort` make?
(a) exactly one  (b) one per larger key  (c) none at all  (d) one per comparison
:::

:::ans Check
**(a)** The inner loop only finds the index; the swap is done once, after it.
:::

:::check
For every list of at least 2 keys, which algorithm surely puts the **smallest** key at `A[0]` in its **first** pass?
(a) `bubble_sort`  (b) `insertion_sort`  (c) all three of them  (d) `selection_sort`
:::

:::ans Check
**(d)** Selection sort swaps the smallest into `A[0]`. Bubble sort carries the largest to the end; insertion sort only orders the first two keys.
:::

**Is the list sorted after exactly $k$ passes?** Run the $k$ passes by hand and look. The invariants tell you where to look first: bubble sort has settled only the **end**, selection sort only the **front**, and insertion sort has sorted only the **first $k+1$** keys and left the rest untouched.

:::check
`selection_sort` has done 2 passes on [3, 1, 2, 5, 4] and gives [1, 2, 3, 5, 4]. What is still out of order?
(a) 3 and 1  (b) 2 and 3  (c) 5 and 4  (d) nothing at all
:::

:::ans Check
**(c)** The first two positions are final (1, 2); 3 is in place by chance; 5 and 4 still need a swap.
:::

:::card What one pass does, and what $k$ passes settle
1. **A pass is one run of the outer loop.** Stop after the $k$-th run and look. Example: `for i in range(n - 1)` makes $n-1$ passes.
2. **Bubble sort: neighbours, left to right.** After $k$ passes the last $k$ keys are the largest, in final place. Example: one pass on [5, 1, 4, 2, 8] gives [1, 4, 2, 5, 8].
3. **Insertion sort: insert the next key into the prefix.** After $k$ passes `A[0..k]` is sorted among itself; the rest is untouched. Example: two passes on [8, 3, 5, 1] give [3, 5, 8, 1].
4. **Selection sort: swap the smallest of the rest to the front.** After $k$ passes the first $k$ keys are the smallest, in final place. Example: one pass on [6, 2, 9, 1] gives [1, 2, 9, 6].
5. **Comparisons of bubble sort: $(n-1)+(n-2)+\dots+1$.** Example: $n=5$ gives 10.
:::

### Practice
:::card What one pass does, and what $k$ passes settle
1. **A pass is one run of the outer loop.** Example: `for i in range(n - 1)` makes $n-1$ passes.
2. **Bubble sort: neighbours, left to right.** Example: one pass on [5, 1, 4, 2, 8] gives [1, 4, 2, 5, 8].
3. **Insertion sort: insert the next key into the prefix.** Example: two passes on [8, 3, 5, 1] give [3, 5, 8, 1].
4. **Selection sort: swap the smallest of the rest to the front.** Example: one pass on [6, 2, 9, 1] gives [1, 2, 9, 6].
5. **Comparisons of bubble sort: $(n-1)+(n-2)+\dots+1$.** Example: $n=5$ gives 10.
:::

:::pq MCQ|B|Practice 1
`insertion_sort` (as in the reading) is run on the list [31, 41, 59, 26, 41, 58]. What is the list after exactly **three** passes of its outer loop?

- (A) [26, 31, 41, 41, 59, 58]
- (B) [26, 31, 41, 59, 41, 58]
- (C) [31, 41, 26, 59, 41, 58]
- (D) [26, 31, 41, 41, 58, 59]
:::

:::ans Solution
**Invariant.** After $k$ passes the first $k+1$ keys are sorted among themselves and the rest is untouched. **Pass 1** inserts 41 after 31: no change. **Pass 2** inserts 59: no change. **Pass 3** inserts 26: it is smaller than 59, 41 and 31, so they shift right, and 26 goes to the front: [26, 31, 41, 59, 41, 58]. The keys 41 and 58 at the end are not touched yet. Answer **(B)** (Cormen, Exercise 2.1-1 data). (A) is the list after pass 4, and (D) is the sorted list.
:::

:::pq NAT|28|Practice 2
The function `bubble_sort` of the reading (with no early stop) is run on a list of 8 numbers. The total number of comparisons `A[j] > A[j + 1]` that it makes is ______ .

:::

:::ans Solution
**Comparisons per pass.** Pass $i+1$ makes $n-1-i$ comparisons, for $i=0,\dots,n-2$. **Sum.** With $n=8$: $7+6+5+4+3+2+1=\tfrac{7\cdot8}{2}=\mathbf{28}$. The count does not depend on the order of the keys, because this version always runs every pass in full.
:::

:::pq MSQ|A,B,D|Practice 3
Each of `bubble_sort`, `insertion_sort` and `selection_sort` (as in the reading) is run on its own copy of the list [2, 6, 3, 1, 5] and stopped after exactly **two** passes of its outer loop. Which of the following statements is/are correct?

- (A) Bubble sort gives [2, 1, 3, 5, 6]
- (B) Insertion sort gives [2, 3, 6, 1, 5]
- (C) Selection sort gives [1, 2, 3, 5, 6]
- (D) None of the three lists is sorted
:::

:::ans Solution
**Bubble sort.** Pass 1: (2, 6) stay; (6, 3) swap; (6, 1) swap; (6, 5) swap: [2, 3, 1, 5, 6]. Pass 2: (2, 3) stay; (3, 1) swap; (3, 5) stay: [2, 1, 3, 5, 6]. (A) holds. **Insertion sort.** Pass 1 inserts 6: no change. Pass 2 inserts 3 between 2 and 6: [2, 3, 6, 1, 5]. (B) holds. **Selection sort.** Pass 1 swaps the smallest, 1, into `A[0]`: [1, 6, 3, 2, 5]. Pass 2 swaps the smallest of the rest, 2, into `A[1]`: [1, 2, 3, 6, 5]. So (C) is false, and 6, 5 is still out of order. **None is sorted:** (D) holds. Answer **(A), (B), (D)**.
:::

:::pq MCQ|D|Practice 4
Consider the sorting algorithms (i) bubble sort, (ii) insertion sort and (iii) selection sort, as in the reading. Which one among the following choices sorts the list [5, 1, 2, 3, 4] in increasing order after **exactly one** pass?

- (A) (ii) only
- (B) (i) and (iii) only
- (C) (iii) only
- (D) (i) only
:::

:::ans Solution
**Bubble sort** carries the largest key to the end in one pass: 5 is swapped past 1, 2, 3 and 4, giving [1, 2, 3, 4, 5], sorted. **Insertion sort** pass 1 inserts 1 before 5: [1, 5, 2, 3, 4], not sorted. **Selection sort** pass 1 swaps the smallest key, 1, with `A[0]` = 5: [1, 5, 2, 3, 4], not sorted. Only (i). Answer **(D)**.
:::


### GATE answer key
:::solution 2024 Q.45 · B
Two passes on [4, 3, 2, 1, 5]: **Bubble sort** (left to right): [3, 2, 1, 4, 5], then [2, 1, 3, 4, 5]. Not sorted. Cormen's right-to-left version gives [1, 4, 3, 2, 5], then [1, 2, 4, 3, 5], also not sorted. **Insertion sort**: [3, 4, 2, 1, 5], then [2, 3, 4, 1, 5]. Not sorted. **Selection sort**: [1, 3, 2, 4, 5], then [1, 2, 3, 4, 5]. Sorted. Only (iii).

Answer **(B)**.
:::


## Test every flat point on its own {disc=Calculus & Optimization | q=GATE DA 2024 · Q.50}

:::exam GATE DA 2024 · Q.50 · MSQ · paper p. 32

Consider the function $f:\mathbb{R}\to\mathbb{R}$ where $\mathbb{R}$ is the set of all real numbers.

$$f(x)=\frac{x^4}{4}-\frac{2x^3}{3}-\frac{3x^2}{2}+1$$

Which of the following statements is/are TRUE?

- (A) $x=0$ is a local maximum of $f$
- (B) $x=3$ is a local minimum of $f$
- (C) $x=-1$ is a local maximum of $f$
- (D) $x=0$ is a local minimum of $f$

:::

### Peaks, valleys and flat points

Thomas (§4.1) defines the two kinds of local extreme value. A function $f$ has a **local maximum** at an interior point $c$ ==when $f(c)\ge f(x)$ for every $x$ in some open interval around $c$.== The value $f(c)$ is the highest **nearby**; a taller hill further away does not matter.

![A rolling hill line with a small red flag on one rounded top that is lower than a taller hill behind it.](assets/term-cues/local-maximum.jpg){cue}

$f$ has a **local minimum** at $c$ ==when $f(c)\le f(x)$ for every $x$ in some open interval around $c$.== A deeper valley somewhere else does not matter.

![A rolling valley line with a gold ball resting in one dip, while a deeper dip lies further away.](assets/term-cues/local-minimum.jpg){cue}

:::check
A local maximum of $f$ at $c$ needs $f(c)\ge f(x)$ for which $x$?
(a) for every real $x$  (b) for every $x$ near $c$  (c) for every $x>c$  (d) for one $x$ near $c$
:::

:::ans Check
**(b)** "Local" compares $f(c)$ only with the values at points near $c$.
:::

At a smooth peak or valley the tangent line is level. Thomas, Theorem 2 (first derivative theorem): ==if $f$ has a local maximum or minimum at an interior point $c$ and $f'(c)$ exists, then $f'(c)=0$.== A **critical point** is ==an interior point where $f'(c)=0$ or $f'(c)$ does not exist.== For a polynomial $f'$ always exists, so the critical points are the roots of $f'$.

![A curved hill line with a short level ruler touching it at the very top of a hump.](assets/term-cues/critical-point.jpg){cue}

**The theorem works one way only.** A local extreme value at $c$ makes $f'(c)=0$, but $f'(c)=0$ does **not** make $c$ a local extreme value. Thomas's example: $f(x)=x^3$ has $f'(0)=0$, yet $f$ rises on both sides of 0. So every critical point must be **tested**, each one on its own.

:::check
$f(x)=x^3$ has $f'(0)=0$. Is $x=0$ a local extreme value of $f$?
(a) yes, a local minimum  (b) yes, a local maximum  (c) yes, $f'(0)=0$ is enough  (d) no, $f$ rises through 0
:::

:::ans Check
**(d)** $x^3<0$ for $x<0$ and $x^3>0$ for $x>0$, so $f(0)=0$ is neither highest nor lowest nearby.
:::

To find $f'$ of a polynomial, use the **power rule**: ==$\dfrac{d}{dx}x^n=n\,x^{n-1}$==, one term at a time, and a constant term gives 0.

![A tall stack of coins becomes a shorter stack; one coin taken off the top is placed in front of it as a multiplier.](assets/term-cues/power-rule.jpg){cue}

:::look The power rule on fractions of powers

:::wdm
$$\begin{aligned}&\tfrac{d}{dx}\tfrac{x^5}{5}=\tfrac{5x^4}{5} &&n=5\\ &=x^4 &&\text{the 5s cancel}\\ &\tfrac{d}{dx}\tfrac{5x^2}{2}=\tfrac{5\cdot2x}{2} &&n=2\\ &=5x &&\text{the 2s cancel}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&\tfrac{d}{dx}\tfrac{x^5}{5}=\tfrac{5x^4}{5}\\ &\qquad\class{rsn}{\scriptstyle n=5}\\ &=x^4\\ &\qquad\class{rsn}{\scriptstyle \text{the 5s cancel}}\\ &\tfrac{d}{dx}\tfrac{5x^2}{2}=\tfrac{5\cdot2x}{2}\\ &\qquad\class{rsn}{\scriptstyle n=2}\\ &=5x\\ &\qquad\class{rsn}{\scriptstyle \text{the 2s cancel}}\end{aligned}$$
:::

A term $\dfrac{a\,x^n}{n}$ always gives $a\,x^{n-1}$. This is why exam functions are often written with such fractions.
:::

:::check
What is $\dfrac{d}{dx}\Big(\dfrac{x^4}{4}\Big)$?
(a) $x^3$  (b) $x^4$  (c) $4x^3$  (d) $\tfrac{x^3}{4}$
:::

:::ans Check
**(a)** $\tfrac{4x^3}{4}=x^3$.
:::

:::check
$g(x)=\dfrac{x^3}{3}-\dfrac{5x^2}{2}+6x+2$. What is $g'(x)$?
(a) $x^2-5x+8$  (b) $x^3-5x^2+6x$  (c) $x^2-5x+6$  (d) $3x^2-5x+6$
:::

:::ans Check
**(c)** $\tfrac{3x^2}{3}-\tfrac{5\cdot2x}{2}+6=x^2-5x+6$; the constant 2 gives 0.
:::

A **root** of a polynomial is ==a number that makes it zero.== To find all roots of $f'$, take out a common factor $x$ first, then factor what is left. For $x^2+bx+c$, look for two numbers with sum $b$ and product $c$: $x^2-5x+6=(x-2)(x-3)$, because $-2-3=-5$ and $(-2)(-3)=6$.

![A smooth curve crossing a water line, with gold pins stuck exactly where the curve meets the water.](assets/term-cues/polynomial-root.jpg){cue}

:::check msq
Which numbers are roots of $x(x-2)(x+5)$?
(a) $0$  (b) $2$  (c) $5$  (d) $-5$
:::

:::ans Check
**(a), (b), (d)** A product is zero when one factor is zero: $x=0$, $x=2$ or $x=-5$.
:::

:::check
What are the critical points of $h(x)=\dfrac{x^3}{3}-x^2-3x$, where $h'(x)=x^2-2x-3$?
(a) $x=3$ and $x=-1$  (b) $x=-3$ and $x=1$  (c) $x=3$ only  (d) $x=0$, $3$, $-1$
:::

:::ans Check
**(a)** $x^2-2x-3=(x-3)(x+1)$: sum $-2$ and product $-3$ from $-3$ and $+1$.
:::

### Read the sign of f′ on each side

Between two neighbouring roots, a polynomial $f'$ keeps **one sign**: to change sign it would have to pass through 0, and there is no root in between. So one test value in each interval gives the sign on the whole interval. A **sign chart** is ==a number line marked at the roots of $f'$, with the sign of $f'$ written on each interval between them.== Where $f'>0$, $f$ increases; where $f'<0$, $f$ decreases.

![A long ruler with arrows above it pointing down, up, down, up in turn between three gold pins.](assets/term-cues/sign-chart.jpg){cue}

:::see A sign chart for f′(x) = (x − 1)(x − 4)
| Interval | Test $x$ | $x-1$ | $x-4$ | $f'$ | $f$ |
| --- | --- | --- | --- | --- | --- |
| $x<1$ | 0 | − | − | + | rises |
| $1<x<4$ | 2 | + | − | − | falls |
| $x>4$ | 5 | + | + | + | rises |

<->

$f$ rises up to $x=1$ and falls after it: a **local maximum at 1**. $f$ falls up to $x=4$ and rises after it: a **local minimum at 4**. The sign of a product is $+$ when it has an even number of $-$ factors.
:::

:::check
$f'(x)=(x-1)(x-4)$. What is the sign of $f'$ at $x=3$?
(a) positive  (b) zero  (c) negative  (d) undefined
:::

:::ans Check
**(c)** $(3-1)(3-4)=2\cdot(-1)=-2<0$.
:::

The **first derivative test** (Thomas §4.3) reads the chart at each critical point $c$: ==if $f'$ changes from $-$ to $+$ at $c$, $f$ has a local minimum at $c$; from $+$ to $-$, a local maximum; if $f'$ has the same sign on both sides, there is no local extreme value at $c$.==

![A walker's path: an arrow slopes down into a dip and an arrow slopes up out of it, with a ball at the bottom.](assets/term-cues/first-derivative-test.jpg){cue}

![A road over rolling hills drawn as one line: a red ball on one hilltop and a gold ball in each of the two dips beside it.](assets/teach-hills.jpg)

:::check
At a critical point $c$, $f'$ changes from $-$ on the left to $+$ on the right. What does $f$ have at $c$?
(a) a local maximum  (b) no extreme value  (c) a flat inflection  (d) a local minimum
:::

:::ans Check
**(d)** $f$ falls into $c$ and rises after it.
:::

**Why it works.** Just left of a minimum, $f$ comes down ($f'<0$); just right of it, $f$ goes up ($f'>0$). So $f(c)$ is below the values on both sides. The test uses only the **signs** of $f'$, so it works even when the second derivative tells us nothing.

:::look Why x⁴ has a minimum at 0 (the test needs no f″)

:::wdm
$$\begin{aligned}&f(x)=x^4,\quad f'(x)=4x^3 &&\text{power rule}\\ &x<0:\ 4x^3<0 &&\text{falls}\\ &x>0:\ 4x^3>0 &&\text{rises}\\ &-\ \text{to}\ + &&\text{local minimum at 0}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&f(x)=x^4,\quad f'(x)=4x^3\\ &\qquad\class{rsn}{\scriptstyle \text{power rule}}\\ &x<0:\ 4x^3<0\\ &\qquad\class{rsn}{\scriptstyle \text{falls}}\\ &x>0:\ 4x^3>0\\ &\qquad\class{rsn}{\scriptstyle \text{rises}}\\ &-\ \text{to}\ +\\ &\qquad\class{rsn}{\scriptstyle \text{local minimum at 0}}\end{aligned}$$
:::

Directly: $x^4\ge0=f(0)$ for every $x$, so 0 is even the absolute minimum. $f''(0)=12\cdot0^2=0$ only means that the second derivative test cannot decide here; it does not mean "no minimum".
:::

:::graph signs|The sign of f′ along four curves
graph
:::

:::check
$f(x)=x^3$, so $f'(x)=3x^2$. Which sign pattern does $f'$ have around $x=0$?
(a) $-$ then $+$  (b) $+$ then $+$  (c) $+$ then $-$  (d) $-$ then $-$
:::

:::ans Check
**(b)** $3x^2>0$ on both sides of 0, so $f$ rises through 0: no extreme value.
:::

:::check msq
$f'(x)=(x+2)(x-1)^2$. Which statements are true?
(a) $x=-2$ is a local minimum  (b) $x=1$ is a local minimum  (c) $x=1$ is not a local extreme  (d) $x=-2$ is a local maximum
:::

:::ans Check
**(a), (c)** $x<-2$: $(-)(+)=-$; $-2<x<1$: $(+)(+)=+$; $x>1$: $+$. So $-2$ is a minimum ($-\to+$), and at 1 the sign stays $+$.
:::

:::check
$f'(x)=x(x-2)(x+3)$. On which interval does $f$ decrease?
(a) $(-3,0)$  (b) $(2,\infty)$  (c) $(0,2)$  (d) $(0,\infty)$
:::

:::ans Check
**(c)** At $x=1$: $1\cdot(-1)\cdot4<0$. On $(-3,0)$ it is $+$ and on $(2,\infty)$ it is $+$; $(0,\infty)$ contains $(2,\infty)$, where $f$ rises.
:::

**A repeated root does not change the sign.** A factor $(x-c)^2$ is $\ge0$ on both sides of $c$, so it cannot flip the sign of $f'$. A factor that appears once, $(x-c)$, does flip it. Check each critical point; never assume that maxima and minima simply take turns.

### The second derivative is a shortcut

The second derivative $f''$ tells which way the graph bends. The graph is **concave up** on an interval ==where $f''>0$: it bends like a cup, and its tangent lines lie below it.== It is **concave down** ==where $f''<0$: it bends like a cap.==

![A smooth bowl curve opening upward, holding water like a cup.](assets/term-cues/concave-up.jpg){cue}

![A smooth dome curve opening downward, with water running off both sides.](assets/term-cues/concave-down.jpg){cue}

The **second derivative test** (Thomas §4.4): suppose $f'(c)=0$. ==If $f''(c)>0$, $f$ has a local minimum at $c$. If $f''(c)<0$, a local maximum. If $f''(c)=0$, the test fails: use the first derivative test.==

![A cup shape holding a ball at its bottom beside an upside-down cup with a ball balanced on top.](assets/term-cues/second-derivative-test.jpg){cue}

:::look When the shortcut fails

:::wdm
$$\begin{aligned}&x^4: &&f''(0)=0,\ \text{local min}\\ &-x^4: &&f''(0)=0,\ \text{local max}\\ &x^3: &&f''(0)=0,\ \text{no extreme}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&x^4:\\ &\qquad\class{rsn}{\scriptstyle f''(0)=0,\ \text{local min}}\\ &-x^4:\\ &\qquad\class{rsn}{\scriptstyle f''(0)=0,\ \text{local max}}\\ &x^3:\\ &\qquad\class{rsn}{\scriptstyle f''(0)=0,\ \text{no extreme}}\end{aligned}$$
:::

Three functions with $f'(0)=f''(0)=0$ and three different answers. So $f''(c)=0$ tells nothing; the signs of $f'$ around $c$ decide.
:::

:::check
$f'(c)=0$ and $f''(c)=5$. What does $f$ have at $c$?
(a) a local maximum  (b) a local minimum  (c) no conclusion yet  (d) a point where $f''$ changes sign
:::

:::ans Check
**(b)** $f''(c)>0$ with $f'(c)=0$: the graph is a cup at $c$.
:::

:::check
$f(x)=x^3$. On which set is the graph concave up?
(a) $x>0$  (b) $x<0$  (c) all real $x$  (d) no $x$ at all
:::

:::ans Check
**(a)** $f''(x)=6x>0$ exactly when $x>0$.
:::

:::check
$g(x)=-x^4$ has $g'(0)=0$ and $g''(0)=0$. What is $x=0$ for $g$?
(a) a local minimum, $g''(0)=0$  (b) not an extreme, test fails  (c) a local maximum: $g'$ goes $+$ to $-$  (d) unknown without $g'''$
:::

:::ans Check
**(c)** $g'(x)=-4x^3$ is $+$ for $x<0$ and $-$ for $x>0$.
:::

A local minimum need not be the lowest value of all. The **absolute minimum** of $f$ on a set is ==its smallest value on the whole set.== For a polynomial on all of $\mathbb{R}$ it is the smallest local minimum value, if the polynomial has one (an $x^4$ term with a positive coefficient makes sure it has). Compare the values $f(c)$, not the points $c$.

![A landscape line with several dips: a gold ball in the deepest dip and a small red ball in a shallower one.](assets/term-cues/absolute-minimum.jpg){cue}

:::check
$f(x)=x^4-2x^2$ has critical points $-1$, $0$, $1$. What is the absolute minimum value of $f$?
(a) $0$  (b) $1$  (c) $-2$  (d) $-1$
:::

:::ans Check
**(d)** $f(\pm1)=1-2=-1$ and $f(0)=0$; the smaller value is $-1$. The leading $x^4$ makes $f$ large far away.
:::

:::check
$f'(x)=x^2(x-3)$. Which point is a local extreme value of $f$?
(a) only $x=0$  (b) only $x=3$  (c) both 0 and 3  (d) neither point
:::

:::ans Check
**(b)** $x^2\ge0$, so the sign of $f'$ is the sign of $x-3$: $-$ on both sides of 0, and $-\to+$ at 3.
:::

:::card Classify every critical point
1. **Differentiate term by term.** $\tfrac{d}{dx}x^n=nx^{n-1}$. Example: $\tfrac{x^4}{4}-\tfrac{5x^2}{2}$ gives $x^3-5x$.
2. **Factor $f'$ completely and list its roots.** Take out $x$ first. Example: $x^3-5x+\dots$; $x^2-5x+6=(x-2)(x-3)$.
3. **Make a sign chart.** One test value per interval; an even number of $-$ factors gives $+$. Example: $(x-1)(x-4)$ is $-$ at $x=2$.
4. **Read each root on its own.** $-\to+$: local min; $+\to-$: local max; no change: neither. Example: $(x-1)^2$ never changes sign at 1.
5. **Or use $f''(c)$ as a shortcut.** $f''(c)>0$: min; $f''(c)<0$: max; $f''(c)=0$: go back to step 4. Example: $x^4$ has $f''(0)=0$ but a minimum at 0.
6. **For the absolute minimum, compare the values $f(c)$.** Example: $x^4-2x^2$ has $f(\pm1)=-1<f(0)=0$.
:::

### Practice
:::card Classify every critical point
1. **Differentiate term by term.** Example: $\tfrac{x^4}{4}-\tfrac{5x^2}{2}$ gives $x^3-5x$.
2. **Factor $f'$ completely and list its roots.** Example: $x^2-5x+6=(x-2)(x-3)$.
3. **Make a sign chart.** Example: $(x-1)(x-4)$ is $-$ at $x=2$.
4. **Read each root on its own.** Example: $(x-1)^2$ never changes sign at 1.
5. **Or use $f''(c)$ as a shortcut.** Example: $x^4$ has $f''(0)=0$ but a minimum at 0.
6. **For the absolute minimum, compare the values $f(c)$.** Example: $x^4-2x^2$ has $f(\pm1)=-1<f(0)=0$.
:::

:::pq MSQ|A,C,D|Practice 1
Consider the function $f:\mathbb{R}\to\mathbb{R}$, $f(x)=\dfrac{x^4}{4}-\dfrac{x^3}{3}-x^2+5$. Which of the following statements is/are TRUE?

- (A) $x=0$ is a local maximum of $f$
- (B) $x=2$ is a local maximum of $f$
- (C) $x=-1$ is a local minimum of $f$
- (D) $f$ has exactly two local minima
:::

:::ans Solution
**Differentiate.** $f'(x)=x^3-x^2-2x=x(x^2-x-2)=x(x-2)(x+1)$. **Roots:** $-1$, $0$, $2$. **Sign chart.** $x<-1$ (test $-2$): $(-)(-)(-)=-$. $-1<x<0$ (test $-\tfrac12$): $(-)(-)(+)=+$. $0<x<2$ (test 1): $(+)(-)(+)=-$. $x>2$: $+$. **Read each root.** $-1$: $-\to+$, local min. $0$: $+\to-$, local max. $2$: $-\to+$, local min. So (A) and (C) are true, (B) is false, and there are exactly two local minima, $-1$ and $2$: (D) is true. Answer **(A), (C), (D)**.
:::

:::pq NAT|1|Practice 2
Let $f(x)=x^4-4x^3+10$ for $x\in\mathbb{R}$. The number of points at which $f$ has a local extreme value (local maximum or local minimum) is ______ .

:::

:::ans Solution
**Differentiate.** $f'(x)=4x^3-12x^2=4x^2(x-3)$. **Roots:** $0$ (a double root) and $3$. **Sign chart.** $x<0$: $4x^2>0$, $x-3<0$, so $-$. $0<x<3$: still $-$. $x>3$: $+$. **Read.** At 0 the sign stays $-$: no extreme value, although $f'(0)=0$ (and $f''(0)=0$). At 3: $-\to+$, a local minimum. **1** point.
:::

:::pq MCQ|B|Practice 3
Let $g(x)=x^5-5x^4+7$. Which ONE of the following is correct?

- (A) $g$ has a local minimum at $x=0$ and a local maximum at $x=4$
- (B) $g$ has a local maximum at $x=0$ and a local minimum at $x=4$
- (C) $g$ has local minima at both $x=0$ and $x=4$
- (D) $g$ has no local extreme value at $x=0$, since $g''(0)=0$
:::

:::ans Solution
**Differentiate.** $g'(x)=5x^4-20x^3=5x^3(x-4)$. **Sign chart.** $x<0$: $5x^3<0$ and $x-4<0$, so $+$. $0<x<4$: $5x^3>0$, $x-4<0$, so $-$. $x>4$: $+$. **Read.** At 0: $+\to-$, a local maximum. At 4: $-\to+$, a local minimum. **Trap.** $g''(x)=20x^3-60x^2$ gives $g''(0)=0$, but that only means the second derivative test fails; the odd power $x^3$ still changes sign. Answer **(B)**.
:::

:::pq NAT|0,4|Practice 4
Let $f(x)=\dfrac{x^4}{4}-\dfrac{5x^3}{3}+2x^2+1$ for $x\in\mathbb{R}$. Write all the points at which $f$ has a **local minimum**. (Answer format: the values of $x$ in increasing order, separated by commas, for example 1,2)

:::

:::ans Solution
**Differentiate.** $f'(x)=x^3-5x^2+4x=x(x^2-5x+4)=x(x-1)(x-4)$. **Roots:** $0$, $1$, $4$. **Sign chart.** $x<0$ (test $-1$): $(-)(-)(-)=-$. $0<x<1$ (test $\tfrac12$): $(+)(-)(-)=+$. $1<x<4$ (test 2): $(+)(+)(-)=-$. $x>4$: $+$. **Read each root.** $0$: $-\to+$, a local minimum. $1$: $+\to-$, a local maximum. $4$: $-\to+$, a local minimum. **Answer: 0,4.** Check with $f''(x)=3x^2-10x+4$: $f''(0)=4>0$ and $f''(4)=12>0$, both minima; $f''(1)=-3<0$, a maximum.
:::


### GATE answer key
:::solution 2024 Q.50 · A, B
$f'(x)=x^3-2x^2-3x=x(x-3)(x+1)$, and $f'$ has the signs $-,+,-,+$ on $(-\infty,-1)$, $(-1,0)$, $(0,3)$, $(3,\infty)$. So $-1$ is a local minimum, $0$ a local maximum and $3$ a local minimum. The second derivative test agrees: $f''(x)=3x^2-4x-3$ gives $f''(0)=-3$, $f''(3)=12$ and $f''(-1)=4$. (C) and (D) are false.

Answer **(A), (B)**.
:::


## Subtract the mean, twice changes nothing {disc=Linear Algebra | q=GATE DA 2026 · Q.52}

:::exam GATE DA 2026 · Q.52 · MSQ · paper p. 35

Let $M=\left(I_n-\dfrac{1}{n}\mathbf{1}\mathbf{1}^T\right)$ be a matrix, where $\mathbf{1}=(1,1,1,\dots,1)^T\in\mathbb{R}^n$ and $I_n$ is the identity matrix of order $n$.

Which of the following options is/are correct?

- (A) $M^T=M$
- (B) $M^2=I_n$
- (C) $Trace(M)=n$
- (D) $M$ is a projection matrix

:::

### The all-ones matrix takes the mean

The **ones vector** $\mathbf{1}\in\mathbb{R}^n$ is ==the column of $n$ ones, $(1,1,\dots,1)^T$.== Its use: $\mathbf{1}^Tx=x_1+x_2+\dots+x_n$ is the **sum** of the entries of $x$, and $\mathbf{1}^T\mathbf{1}=n$.

![A vertical column of identical small brass weights stacked in a slim rack.](assets/term-cues/ones-vector.jpg){cue}

:::check
$x=(2,5,8)^T$. What is $\mathbf{1}^Tx$?
(a) 3  (b) 15  (c) 40  (d) 5
:::

:::ans Check
**(b)** $2+5+8=15$.
:::

The **outer product** $uv^T$ of two columns $u,v\in\mathbb{R}^n$ is ==the $n\times n$ matrix whose entry $(i,j)$ is $u_iv_j$.== It is a column times a row, so its rank is 1 (when $u,v\ne0$). For $u=v=\mathbf{1}$ every entry is $1\cdot1=1$: $\mathbf{1}\mathbf{1}^T$ is the all-ones matrix, often written $J$.

![A square grid made by crossing a row of threads with a column of threads, every crossing tied with an identical knot.](assets/term-cues/outer-product.jpg){cue}

:::look The all-ones matrix for n = 3
$$\mathbf{1}\mathbf{1}^T=\begin{bmatrix}1\\1\\1\end{bmatrix}\begin{bmatrix}1&1&1\end{bmatrix}=\begin{bmatrix}1&1&1\\1&1&1\\1&1&1\end{bmatrix}$$
Each row of $\mathbf{1}\mathbf{1}^T x$ is $\mathbf{1}^Tx$, the sum of the entries of $x$.
:::

:::check
For $u=(1,2)^T$ and $v=(3,1)^T$, what is the entry $(2,1)$ of $uv^T$?
(a) 3  (b) 2  (c) 1  (d) 6
:::

:::ans Check
**(d)** $u_2v_1=2\cdot3=6$.
:::

The **mean** of $x$ is ==$\bar{x}=\dfrac{1}{n}\mathbf{1}^Tx$, the sum divided by $n$.== So $\dfrac{1}{n}\mathbf{1}\mathbf{1}^Tx=\mathbf{1}\big(\tfrac1n\mathbf{1}^Tx\big)=\bar{x}\,\mathbf{1}$: the matrix $\tfrac1n\mathbf{1}\mathbf{1}^T$ turns every vector into the vector whose every entry is its mean.

![Blocks of different heights with a single gold thread stretched level across them at their middle height.](assets/term-cues/mean.jpg){cue}

:::check
$x=(2,4,9)^T$. What is $\tfrac13\mathbf{1}\mathbf{1}^Tx$?
(a) $(2,4,9)^T$  (b) $(15,15,15)^T$  (c) $(5,5,5)^T$  (d) $(\tfrac23,\tfrac43,3)^T$
:::

:::ans Check
**(c)** The mean is $15/3=5$, so each entry is 5.
:::

**Centering** a vector means ==subtracting its mean from every entry==: $x-\bar{x}\,\mathbf{1}$. As a matrix product,

$$x-\bar{x}\,\mathbf{1}=x-\tfrac1n\mathbf{1}\mathbf{1}^Tx=\Big(I_n-\tfrac1n\mathbf{1}\mathbf{1}^T\Big)x=Mx\qquad(1)$$

So $M$ is the **centering matrix**. The entries of a centered vector always add to 0: $\mathbf{1}^T(x-\bar{x}\mathbf{1})=n\bar{x}-\bar{x}\,n=0$.

![The same blocks standing on a level line through their middle: parts above the line green, parts below red.](assets/term-cues/centering.jpg){cue}

![Three bars of heights 2, 4, 9 with a dashed line at the mean 5; beside them the centered bars −3, −1, 4 above and below zero.](assets/setup-centering.pdf)

:::check
$x=(2,4,9)^T$, $n=3$. What is $Mx$?
(a) $(-3,-1,4)^T$  (b) $(3,1,-4)^T$  (c) $(0,2,7)^T$  (d) $(-1,1,6)^T$
:::

:::ans Check
**(a)** Subtract the mean 5 from each entry.
:::

:::check
What is $M\mathbf{1}$, for the centering matrix $M$ of order $n$?
(a) $\mathbf{1}$  (b) $n\,\mathbf{1}$  (c) $\tfrac1n\mathbf{1}$  (d) the zero vector
:::

:::ans Check
**(d)** The mean of $\mathbf{1}$ is 1, and $\mathbf{1}-1\cdot\mathbf{1}=0$.
:::

:::check msq
$M$ is the centering matrix of order 3. Which statements are true?
(a) every diagonal entry of $M$ is $\tfrac23$  (b) every off-diagonal entry of $M$ is $-\tfrac13$  (c) $M$ has an inverse  (d) the entries of $Mx$ add to 0
:::

:::ans Check
**(a), (b), (d)** $M=I-\tfrac13J$: diagonal $1-\tfrac13$, off-diagonal $-\tfrac13$. (c) fails: $M\mathbf{1}=0$ with $\mathbf{1}\ne0$, so $M$ is singular.
:::

### Symmetric, and the same after two steps

The **transpose** $A^T$ is ==$A$ with rows and columns exchanged: $(A^T)_{ij}=A_{ji}$.== Strang's rules (§2.7): $(A+B)^T=A^T+B^T$, $(cA)^T=cA^T$, $(AB)^T=B^TA^T$. For an outer product, $(uv^T)^T=vu^T$.

![A square tile pattern flipped over its diagonal like turning a page; the top row becomes the left column.](assets/term-cues/transpose.jpg){cue}

A **symmetric matrix** is ==one with $A^T=A$: it looks the same reflected in its main diagonal.==

![A square tile pattern that looks the same on both sides of its diagonal line.](assets/term-cues/symmetric-matrix.jpg){cue}

The **identity matrix** $I_n$ has ==1 on the main diagonal and 0 elsewhere==, so $I_nx=x$ and $I_nA=AI_n=A$. It is symmetric.

![A square grid of empty cells with gold tiles only along the main diagonal.](assets/term-cues/identity-matrix.jpg){cue}

:::check
$A=\begin{bmatrix}1&2\\0&3\end{bmatrix}$. What is $A^T$?
(a) $\begin{bmatrix}1&0\\2&3\end{bmatrix}$  (b) $\begin{bmatrix}3&2\\0&1\end{bmatrix}$  (c) $\begin{bmatrix}1&2\\0&3\end{bmatrix}$  (d) $\begin{bmatrix}0&1\\3&2\end{bmatrix}$
:::

:::ans Check
**(a)** Row 1 of $A$, $(1,2)$, becomes column 1.
:::

:::check
$u,v\in\mathbb{R}^n$ are nonzero. When is $uv^T$ surely symmetric?
(a) always  (b) never  (c) when $u^Tv=0$  (d) when $v=u$
:::

:::ans Check
**(d)** $(uu^T)^T=uu^T$. For $u=(1,0)^T$, $v=(0,1)^T$, $uv^T$ is not symmetric.
:::

A matrix is **idempotent** when ==$P^2=P$: doing it twice is the same as doing it once.== Centering twice changes nothing: once the mean is 0, subtracting it again subtracts 0.

![A rubber stamp presses a mark on paper; stamping the same spot again leaves the mark unchanged.](assets/term-cues/idempotent.jpg){cue}

:::look Two steps of M are one step (with 1ᵀ1 = n)

:::wdm
$$\begin{aligned}&(\mathbf{1}\mathbf{1}^T)(\mathbf{1}\mathbf{1}^T)=\mathbf{1}(\mathbf{1}^T\mathbf{1})\mathbf{1}^T &&\text{regroup}\\ &=n\,\mathbf{1}\mathbf{1}^T &&\mathbf{1}^T\mathbf{1}=n\\ &M^2=I-\tfrac2n\mathbf{1}\mathbf{1}^T+\tfrac1{n^2}\,n\,\mathbf{1}\mathbf{1}^T &&(I-A)^2=I-2A+A^2\\ &=I-\tfrac1n\mathbf{1}\mathbf{1}^T=M &&\tfrac2n-\tfrac1n=\tfrac1n\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&(\mathbf{1}\mathbf{1}^T)(\mathbf{1}\mathbf{1}^T)=\mathbf{1}(\mathbf{1}^T\mathbf{1})\mathbf{1}^T\\ &\qquad\class{rsn}{\scriptstyle \text{regroup}}\\ &=n\,\mathbf{1}\mathbf{1}^T\\ &\qquad\class{rsn}{\scriptstyle \mathbf{1}^T\mathbf{1}=n}\\ &M^2=I-\tfrac2n\mathbf{1}\mathbf{1}^T+\tfrac1{n^2}\,n\,\mathbf{1}\mathbf{1}^T\\ &\qquad\class{rsn}{\scriptstyle (I-A)^2=I-2A+A^2}\\ &=I-\tfrac1n\mathbf{1}\mathbf{1}^T=M\\ &\qquad\class{rsn}{\scriptstyle \tfrac2n-\tfrac1n=\tfrac1n}\end{aligned}$$
:::

In words: $\tfrac1n\mathbf{1}\mathbf{1}^T$ is idempotent, and $I-P$ is idempotent whenever $P$ is.
:::

:::check
$J=\mathbf{1}\mathbf{1}^T$ of order 4. What is $J^2$?
(a) $J$  (b) $16J$  (c) $4J$  (d) $I_4$
:::

:::ans Check
**(c)** $J^2=nJ$ with $n=4$: each entry is $1+1+1+1$.
:::

:::check msq
Which of these $2\times2$ matrices are idempotent?
(a) $I_2$  (b) $\begin{bmatrix}0&1\\1&0\end{bmatrix}$  (c) $\begin{bmatrix}1&0\\0&0\end{bmatrix}$  (d) the zero matrix
:::

:::ans Check
**(a), (c), (d)** (b) swaps the coordinates; its square is $I_2$, not itself.
:::

:::check
$P^2=P$. Which matrix is then also idempotent?
(a) $2P$  (b) $I-P$  (c) $P+I$  (d) $-P$
:::

:::ans Check
**(b)** $(I-P)^2=I-2P+P^2=I-P$. For (a): $(2P)^2=4P\ne2P$ unless $P=0$.
:::

An **involution** is ==a matrix with $A^2=I$: doing it twice brings every vector back.== A swap of two coordinates is one. An idempotent matrix is an involution only if it is $I$ itself: from $P^2=P$ and $P^2=I$ we get $P=I$.

![A light switch flicked twice returns to where it started; two curved arrows make a loop.](assets/term-cues/involution.jpg){cue}

:::check
$M$ is the centering matrix of order $n\ge2$. Is $M^2=I_n$?
(a) yes, $M$ is symmetric  (b) yes, $M^2=M$ and so $I$  (c) no, $M\mathbf{1}=0$ but $I\mathbf{1}=\mathbf{1}$  (d) only when $n=2$
:::

:::ans Check
**(c)** $M^2=M$, and $M\ne I$ because $M\mathbf{1}=0$.
:::

### Projection, and the trace counts its dimension

Strang (§4.2): a **projection matrix** $P$ ==sends each vector $b$ to its closest point $p=Pb$ in a subspace; it satisfies $P^2=P$ and $P^T=P$.== The first property says that projecting a second time changes nothing; the second makes the error $b-Pb$ perpendicular to the subspace. Any matrix with both properties is a projection matrix.

![A lamp shines straight down on a small wire cube above a shelf; the flat shadow lies on the shelf, and a flat card on the shelf casts no new shadow.](assets/term-cues/projection-matrix.jpg){cue}

:::look Projection onto the line through a (Strang §4.2)

:::wdm
$$\begin{aligned}&p=\frac{a^Tb}{a^Ta}\,a &&\text{closest point on the line}\\ &P=\frac{aa^T}{a^Ta} &&p=Pb\\ &a=\mathbf{1}:\ P=\tfrac1n\mathbf{1}\mathbf{1}^T &&a^Ta=n\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&p=\frac{a^Tb}{a^Ta}\,a\\ &\qquad\class{rsn}{\scriptstyle \text{closest point on the line}}\\ &P=\frac{aa^T}{a^Ta}\\ &\qquad\class{rsn}{\scriptstyle p=Pb}\\ &a=\mathbf{1}:\ P=\tfrac1n\mathbf{1}\mathbf{1}^T\\ &\qquad\class{rsn}{\scriptstyle a^Ta=n}\end{aligned}$$
:::

So $\tfrac1n\mathbf{1}\mathbf{1}^T$ projects onto the line of constant vectors, and $M=I-\tfrac1n\mathbf{1}\mathbf{1}^T$ projects onto the perpendicular subspace $\{x:\mathbf{1}^Tx=0\}$ of vectors with mean 0. Strang: "If $P$ projects onto one subspace, $I-P$ projects onto the perpendicular subspace."
:::

![A lamp shines straight down on a wire cube hung above a shelf; its flat square shadow lies on the shelf beside a paper square of the same shape.](assets/teach-lamp.jpg)

:::check
Which pair of properties makes $P$ a projection matrix?
(a) $P^2=I$ and $P^T=P$  (b) $P^2=P$ and $P^T=-P$  (c) $P^2=P$ and $P^T=P$  (d) $P$ invertible, $P^T=P$
:::

:::ans Check
**(c)** Strang: $P^2=P$ and $P^T=P$.
:::

The **trace** of a square matrix is ==the sum of its diagonal entries.== It adds: $\mathrm{tr}(A-B)=\mathrm{tr}A-\mathrm{tr}B$ and $\mathrm{tr}(cA)=c\,\mathrm{tr}A$. Strang (§6.1): the trace equals the sum of the eigenvalues. A projection has eigenvalues 1 (on its subspace) and 0 (on the perpendicular one), so **the trace of a projection is the dimension of the subspace it projects onto**.

![A square grid of tiles with only the diagonal tiles lifted and stacked into a short column beside it.](assets/term-cues/trace.jpg){cue}

:::look The trace of M

:::wdm
$$\begin{aligned}&\mathrm{tr}(I_n)=n &&n\text{ ones}\\ &\mathrm{tr}\big(\tfrac1n\mathbf{1}\mathbf{1}^T\big)=n\cdot\tfrac1n=1 &&\text{a line}\\ &\mathrm{tr}(M)=n-1 &&\text{mean-zero vectors}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&\mathrm{tr}(I_n)=n\\ &\qquad\class{rsn}{\scriptstyle n\text{ ones}}\\ &\mathrm{tr}\big(\tfrac1n\mathbf{1}\mathbf{1}^T\big)=n\cdot\tfrac1n=1\\ &\qquad\class{rsn}{\scriptstyle \text{a line}}\\ &\mathrm{tr}(M)=n-1\\ &\qquad\class{rsn}{\scriptstyle \text{mean-zero vectors}}\end{aligned}$$
:::

:::

:::check
What is the trace of the centering matrix of order 5?
(a) 5  (b) 1  (c) 0  (d) 4
:::

:::ans Check
**(d)** $\mathrm{tr}\,M=n-1=4$.
:::

:::check
$P$ is a $6\times6$ projection matrix onto a 2-dimensional subspace. What is $\mathrm{tr}(P)$?
(a) 2  (b) 6  (c) 4  (d) 1
:::

:::ans Check
**(a)** The trace of a projection is the dimension of its subspace.
:::

:::check
$P$ is a projection matrix of order $n$ and $P\ne I_n$. Which is true?
(a) $P$ is invertible  (b) $P$ has no inverse  (c) $P^2=I_n$  (d) $\mathrm{tr}(P)=n$
:::

:::ans Check
**(b)** $P\ne I$ projects onto a smaller subspace, so some $v\ne0$ has $Pv=0$.
:::

:::card Test each property of a matrix on its own
1. **Write $\mathbf{1}\mathbf{1}^T$ as the all-ones matrix $J$, and use $\mathbf{1}^T\mathbf{1}=n$.** Example: $J^2=nJ$.
2. **Symmetric: transpose each term.** $(I-cJ)^T=I-cJ^T=I-cJ$. Example: $(uv^T)^T=vu^T$.
3. **Idempotent: expand $P^2$ and compare with $P$.** $(I-A)^2=I-2A+A^2$. Example: $M^2=M$.
4. **$A^2=I$ is a different claim.** It fails as soon as $Av=0$ for some $v\ne0$. Example: $M\mathbf{1}=0$.
5. **Projection matrix: $P^2=P$ and $P^T=P$.** $I-P$ is one when $P$ is. Example: $\tfrac1nJ$ projects onto the line of $\mathbf{1}$.
6. **Trace: add the diagonal; for a projection it is the dimension.** Example: $\mathrm{tr}\,M=n-1$.
:::

### Practice
:::card Test each property of a matrix on its own
1. **Write $\mathbf{1}\mathbf{1}^T$ as the all-ones matrix $J$, and use $\mathbf{1}^T\mathbf{1}=n$.** Example: $J^2=nJ$.
2. **Symmetric: transpose each term.** Example: $(uv^T)^T=vu^T$.
3. **Idempotent: expand $P^2$ and compare with $P$.** Example: $M^2=M$.
4. **$A^2=I$ is a different claim.** Example: $M\mathbf{1}=0$.
5. **Projection matrix: $P^2=P$ and $P^T=P$.** Example: $\tfrac1nJ$ projects onto the line of $\mathbf{1}$.
6. **Trace: add the diagonal; for a projection it is the dimension.** Example: $\mathrm{tr}\,M=n-1$.
:::

:::pq MSQ|A,B,D|Practice 1
Let $a=(1,2,2)^T$ and $P=\dfrac{aa^T}{a^Ta}$. Which of the following statements is/are correct?

- (A) $P^2=P$
- (B) $\mathrm{Trace}(P)=1$
- (C) $Pa=9a$
- (D) $P$ is symmetric
:::

:::ans Solution
**$a^Ta=1+4+4=9$**, so $P=\tfrac19aa^T$. **(A)** $P^2=\tfrac1{81}a(a^Ta)a^T=\tfrac9{81}aa^T=P$. True. **(B)** The diagonal of $aa^T$ is $a_1^2,a_2^2,a_3^2=1,4,4$, so $\mathrm{tr}P=\tfrac{9}{9}=1$: a projection onto a line. True. **(C)** $Pa=\tfrac19a(a^Ta)=a$, not $9a$. False. **(D)** $(aa^T)^T=aa^T$. True. Answer **(A), (B), (D)**.
:::

:::pq NAT|18|Practice 2
Let $n=5$, $M=I_5-\tfrac15\mathbf{1}\mathbf{1}^T$ and $x=(3,1,4,1,6)^T$. The value of $x^TMx$ is ______ .

:::

:::ans Solution
**Use $M^T=M$ and $M^2=M$:** $x^TMx=x^TM^TMx=(Mx)^T(Mx)=\lVert Mx\rVert^2$. **Center.** The mean is $15/5=3$, so $Mx=(0,-2,1,-2,3)^T$. **Square and add.** $0+4+1+4+9=\mathbf{18}$. This is the sum of squared deviations from the mean, $(n-1)$ times the sample variance.
:::

:::pq MCQ|B|Practice 3
Let $u\in\mathbb{R}^n$ with $u^Tu=1$, and $H=I_n-2uu^T$. Which ONE of the following is correct?

- (A) $H^2=H$
- (B) $H^2=I_n$
- (C) $\mathrm{Trace}(H)=n$
- (D) $H^T\ne H$
:::

:::ans Solution
**Expand.** $H^2=I-4uu^T+4u(u^Tu)u^T=I-4uu^T+4uu^T=I$. So (B) is true and $H$ is an involution (a reflection), not a projection: $H^2=I\ne H$, so (A) is false. **Trace.** $\mathrm{tr}H=n-2\,\mathrm{tr}(uu^T)=n-2u^Tu=n-2$, so (C) is false. **Transpose.** $H^T=I-2(uu^T)^T=H$, so (D) is false. Answer **(B)**. Compare $M=I-\tfrac1n\mathbf{1}\mathbf{1}^T$: the factor $\tfrac1n=\tfrac{1}{\mathbf{1}^T\mathbf{1}}$ makes it a projection; the factor 2 would make it a reflection.
:::

:::pq NAT|15|Practice 4
Let $n=6$ and $M=I_6-\tfrac16\mathbf{1}\mathbf{1}^T$. The value of $\mathrm{Trace}(M)+\mathrm{Trace}(M^2)+\mathrm{Trace}(M^3)$ is ______ .

:::

:::ans Solution
**Idempotent.** $M^2=M$, so $M^3=M^2M=MM=M$. **Trace.** $\mathrm{tr}\,M=6-6\cdot\tfrac16=5$. **Add.** $5+5+5=\mathbf{15}$. If $M^2=I$ were true, the sum would be $5+6+5=16$: that is the trap.
:::


### GATE answer key
:::solution 2026 Q.52 · A, D
$M^T=I-\tfrac1n(\mathbf{1}\mathbf{1}^T)^T=M$. $M^2=I-\tfrac2n\mathbf{1}\mathbf{1}^T+\tfrac1{n^2}\mathbf{1}(\mathbf{1}^T\mathbf{1})\mathbf{1}^T=M$. So $M$ is a symmetric idempotent matrix, a projection onto the vectors with mean 0. (B) fails because $M\mathbf{1}=0$. (C) fails because $\mathrm{tr}\,M=n-1$.

Answer **(A), (D)**.
:::

