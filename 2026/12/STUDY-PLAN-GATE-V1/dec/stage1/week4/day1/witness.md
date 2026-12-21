# Keep a row when a witness exists

## Previous-year question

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

## Reading

### Describe the rows you want

A *relation* is a table: each row is a *tuple*, and each column is an *attribute*. The relational algebra ($\sigma$, $\Pi$, $\bowtie$) gives the **steps** that build an answer. The **tuple relational calculus** works the other way: ==it describes the rows we want by a condition, and it gives no steps.== Silberschatz calls it a *nonprocedural* language. A query has the form

$$\{t\mid P(t)\}$$

read "the set of all tuples $t$ such that $P(t)$ is true". The braces $\{\ \}$ mean "the set of", and the bar $\mid$ means "such that".

![An open ledger book with a lens resting on one ruled row; some rows carry a small green tick and the others do not.](assets/term-cues/tuple-relational-calculus.jpg)

> [check 1]
> In the query $\{t\mid P(t)\}$, what does the bar $\mid$ mean?
> (a) divided by  (b) such that  (c) or else  (d) size of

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

![An empty picture frame on a stand slides along a row of small paintings and stops over one of them.](assets/term-cues/tuple-variable.jpg)

> [check 2]
> The set $\{x\mid x\in\{1,2,3,4,5\}\wedge x>3\}$ tries each number of $\{1,2,3,4,5\}$ as $x$. How many numbers does it hold?
> (a) 5  (b) 3  (c) 4  (d) 2

The **attribute value** $t[A]$ is ==the value of tuple $t$ in column $A$.== For the row (L2, Agra, 1500) of $Loan(lno, branch, amount)$, $t[branch]=\text{Agra}$ and $t[amount]=1500$.

![One long card with three compartments; tweezers lift the coin out of the middle compartment only.](assets/term-cues/attribute-value.jpg)

> [check 3]
> $t$ is the row (B7, Goa, 52) of $Bus(bno, city, seats)$. What is $t[seats]$?
> (a) B7  (b) Goa  (c) 52  (d) 3

The **membership** atom $t\in r$ is ==true when $t$ is one of the rows of relation $r$.== It also fixes the columns of $t$: if a query says $t\in Loan$, every answer row has the columns $(lno, branch, amount)$ of $Loan$.

![A card is dropped into a wooden box that already holds a neat stack of similar cards.](assets/term-cues/membership.jpg)

> [check 4]
> A query is $\{t\mid t\in Bus\wedge t[seats]>40\}$, with $Bus(bno, city, seats)$. Which columns does each answer row have?
> (a) only $seats$  (b) $bno$, $city$, $seats$  (c) only $bno$  (d) $bno$ and $seats$

A **formula** is ==the condition $P(t)$: atoms joined by $\wedge$, $\vee$, $\neg$.== Silberschatz lists three kinds of atom: $s\in r$; $s[x]\,\theta\,u[y]$, which compares two attribute values; and $s[x]\,\theta\,c$, which compares a value with a constant $c$. Here $\theta$ (theta) is one of the comparisons $<,\ \le,\ =,\ \ne,\ >,\ \ge$.

![A brass gate with a needle: one card tips the needle onto a green mark, another card would tip it onto a red mark.](assets/term-cues/formula.jpg)

> [see] One relation, one condition
> **Loan**
>
> | $lno$ | $branch$ | $amount$ |
> | --- | --- | --- |
> | L1 | Pune | 900 |
> | L2 | Agra | 1500 |
> | L3 | Pune | 2000 |
> <->
> $\{t\mid t\in Loan\wedge t[amount]>1200\}$
>
> | $lno$ | $branch$ | $amount$ |
> | --- | --- | --- |
> | L2 | Agra | 1500 |
> | L3 | Pune | 2000 |
>
> Each row of $Loan$ is tried as $t$. L1 fails: $900>1200$ is false.

> [check 5]
> **Bus** has the rows (B1, Goa, 40), (B2, Pune, 52), (B3, Goa, 60) on $(bno, city, seats)$. How many rows does $\{t\mid t\in Bus\wedge t[seats]>40\}$ return?
> (a) 1  (b) 3  (c) 0  (d) 2

> [check 6]
> The same **Bus** rows: (B1, Goa, 40), (B2, Pune, 52), (B3, Goa, 60). How many rows does $\{t\mid t\in Bus\wedge t[city]=\text{Goa}\wedge t[seats]\ge40\}$ return?
> (a) 2  (b) 1  (c) 3  (d) 0

### One witness is enough

To ask about a **second** relation, the calculus uses "there exists". Silberschatz: "$\exists\,t\in r\,(Q(t))$ means there exists a tuple $t$ in relation $r$ such that predicate $Q(t)$ is true." The **existential quantifier** $\exists s\in r\,(Q(s))$ is ==true when at least one row $s$ of $r$ makes $Q(s)$ true, and false when no row does.==

![A row of closed drawers; exactly one drawer is pulled open and holds a small gold key.](assets/term-cues/existential-quantifier.jpg)

A row that makes $Q$ true is a **witness**: ==one row that proves the "there exists" true.== One witness is enough. A second witness changes nothing.

![A card on the left and a matching card on the right joined by a gold thread; a hand holds up the right card as proof.](assets/term-cues/witness.jpg)

> [look] "There exists" is a long "or"
> $$\begin{aligned}&r=\{s_1,s_2,s_3\} &&\text{three rows}\\ &\exists s\in r\,(Q(s)) &&\text{the claim}\\ &Q(s_1)\vee Q(s_2)\vee Q(s_3) &&\text{test each row}\\ &\text{true if one part is true} &&\text{one witness is enough}\end{aligned}$$

> [check 7]
> **Emp** has the rows (E1, 30), (E2, 55), (E3, 41) on $(eid, salary)$. Is $\exists s\in Emp\,(s[salary]>50)$ true?
> (a) false, two rows fail  (b) true, E2 is a witness  (c) true, E3 is a witness  (d) false, rows must all pass

> [check 8]
> **Emp** has the rows (E1, 30), (E2, 55), (E3, 41) on $(eid, salary)$. Is $\exists s\in Emp\,(s[salary]>60)$ true?
> (a) true, E2 is the closest  (b) true, one row is enough  (c) false, no row is a witness  (d) false, only E1 fails it

The inside of an $\exists$ can compare the witness with $t$. Then each candidate $t$ needs **its own** witness.

> [see] Keep a book when a copy of it is on shelf S1
> **Book**
>
> | $isbn$ | $title$ |
> | --- | --- |
> | 11 | Optics |
> | 12 | Logic |
> | 13 | Sets |
>
> **Copy**
>
> | $isbn$ | $shelf$ |
> | --- | --- |
> | 11 | S1 |
> | 11 | S1 |
> | 12 | S2 |
> <->
> $\{t\mid t\in Book\wedge\exists c\in Copy\,(c[isbn]=t[isbn]\wedge c[shelf]=\text{S1})\}$
>
> | $isbn$ | $title$ |
> | --- | --- |
> | 11 | Optics |
>
> Optics has two witnesses and is written **once**. Logic has a copy, but on S2: no witness. Sets has no copy at all.

![A lamplighter walks along a row of cards; above one card a matching card hovers, joined by a gold thread, and that card glows green; the next card has no partner and stays plain.](assets/teach-lantern.jpg)

**Which variable gives the rows?** A **free variable** is ==a tuple variable that no $\exists$ or $\forall$ introduces; the answer rows are its values.== A **bound variable** is ==introduced by $\exists s\in r$ or $\forall s\in r$; it lives only inside its brackets and never appears in the answer.== In the query above, $t$ is free and $c$ is bound: the answer rows are **Book** rows, never **Copy** rows. The usual mistake is to list the witness rows instead of the rows of $t$.

![An empty picture frame stands alone on an easel, attached to nothing.](assets/term-cues/free-variable.jpg)

![A small frame is tied by a short gold chain to a wooden box and can only move around that box.](assets/term-cues/bound-variable.jpg)

> [check 9]
> In $\{t\mid t\in Course\wedge\exists e\in Enrol\,(e[cid]=t[cid])\}$, the rows of which relation are returned?
> (a) $Enrol$ rows  (b) $Course$ rows  (c) pairs of both  (d) $cid$ values only

> [check 10 msq]
> **Course** has rows (C1, DBMS), (C2, Optics), (C3, Logic) on $(cid, name)$. **Enrol** has rows (S1, C1), (S2, C1), (S3, C3) on $(sid, cid)$. Which rows does $\{t\mid t\in Course\wedge\exists e\in Enrol\,(e[cid]=t[cid])\}$ return?
> (a) (S1, C1)  (b) (C1, DBMS)  (c) (C2, Optics)  (d) (C3, Logic)

**A row is always its own witness.** When $t\in r$, the clause $\exists z\in r\,(t[A]=z[A])$ always holds, because $t$ itself is a row of $r$ with the same value in $A$.

> [look] Why $\exists z\in r\,(t[A]=z[A])$ removes nothing
> $$\begin{aligned}&t\in r &&\text{given}\\ &\text{choose } z=t &&\text{z is a row of } r\\ &t[A]=z[A] &&\text{same row, same value}\\ &\exists z\in r\,(t[A]=z[A]) &&t\text{ is its own witness}\end{aligned}$$
> The clause is true for every candidate, so it keeps every row of $r$. It matters only when the inside asks for something more, such as $t[A]=z[A]\wedge t[B]\ne z[B]$ (a **different** row with the same $A$).

![A card stands in front of an oval mirror; its reflection is joined to it by a gold thread.](assets/teach-mirror.jpg)

> [check 11]
> **Part** has rows (K1, red), (K2, blue), (K3, red) on $(pid, colour)$. How many rows does $\{t\mid t\in Part\wedge\exists z\in Part\,(t[colour]=z[colour])\}$ return?
> (a) 1  (b) 2  (c) 0  (d) 3

> [check 12]
> **Part** has rows (K1, red), (K2, blue), (K3, red) on $(pid, colour)$. How many rows does $\{t\mid t\in Part\wedge\exists z\in Part\,(t[colour]=z[colour]\wedge t[pid]\ne z[pid])\}$ return?
> (a) 2  (b) 3  (c) 1  (d) 0

**A strict comparison leaves out the boundary.** In $m[S]>5$, a witness with $m[S]=5$ fails, because $5>5$ is false. Read $>$ and $\ge$ with care.

> [check 13]
> **Pay** has rows (E1, 5), (E2, 5), (E3, 9) on $(eid, bonus)$. **Emp** has rows (E1), (E2), (E4) on $(eid)$. How many rows does $\{t\mid t\in Emp\wedge\exists m\in Pay\,(m[eid]=t[eid]\wedge m[bonus]>5)\}$ return?
> (a) 0  (b) 1  (c) 2  (d) 3

#### Check answers · Describe the rows you want

1. **(b)** $\{t\mid P(t)\}$ is "the set of tuples $t$ such that $P(t)$".
2. **(d)** Only 4 and 5 are greater than 3.
3. **(c)** $seats$ is the third column, and its value in this row is 52.
4. **(b)** $t\in Bus$ makes every answer row a whole row of $Bus$.
5. **(d)** B2 (52) and B3 (60) pass; B1 fails because $40>40$ is false.
6. **(a)** B1 (Goa, 40) and B3 (Goa, 60) pass; $\ge$ includes 40. B2 is in Pune.

### Every, none, and how many rows

The **universal quantifier** $\forall s\in r\,(Q(s))$ is ==true when every row $s$ of $r$ makes $Q(s)$ true.== One row that fails makes it false. If $r$ has no rows, there is no row that fails, so $\forall$ is true.

![A row of five equal small bottles, each with a green seal on its cork; none is missing.](assets/term-cues/universal-quantifier.jpg)

The **negation** $\neg$ ==turns true into false and false into true.== So $\neg\exists s\in r\,(Q(s))$ says "**no** row of $r$ is a witness".

![A lit lamp on the left and the same lamp dark on the right, with a curved arrow between them.](assets/term-cues/negation.jpg)

> [look] "For every row" is "no row fails" (Silberschatz, rule 2)
> $$\begin{aligned}&\forall s\in r\,(Q(s)) &&\text{every row passes}\\ &\text{no row } s \text{ has } \neg Q(s) &&\text{no row fails}\\ &\neg\exists s\in r\,(\neg Q(s)) &&\text{written with }\exists\end{aligned}$$

> [see] Students with no mark below 40
> **Student**
>
> | $sid$ | $name$ |
> | --- | --- |
> | S1 | Ira |
> | S2 | Jay |
> | S3 | Kim |
>
> **Mark**
>
> | $sid$ | $score$ |
> | --- | --- |
> | S1 | 72 |
> | S1 | 35 |
> | S2 | 64 |
> <->
> $\{t\mid t\in Student\wedge\neg\exists m\in Mark\,(m[sid]=t[sid]\wedge m[score]<40)\}$
>
> | $sid$ | $name$ |
> | --- | --- |
> | S2 | Jay |
> | S3 | Kim |
>
> Ira has a witness (35), so $\neg\exists$ is false. Kim has no mark at all: no witness, so she is kept.

> [check 14]
> **Mark** has rows (S1, 72), (S1, 35), (S2, 64) on $(sid, score)$. For $t$ with $t[sid]=\text{S3}$, which value does $\exists m\in Mark\,(m[sid]=t[sid])$ take?
> (a) true, S3 is in Student  (b) unknown, S3 has no row  (c) true, every row is checked  (d) false, S3 has no witness

> [check 15 msq]
> **Team** has rows (T1, 4), (T1, 9), (T2, 7) on $(tid, goals)$. Which statements are true?
> (a) $\forall s\in Team\,(s[goals]>3)$ is true  (b) $\exists s\in Team\,(s[goals]>8)$ is true  (c) $\forall s\in Team\,(s[goals]>5)$ is true  (d) $\neg\exists s\in Team\,(s[goals]=7)$ is true

**How many rows are returned?** The answer is a **set** of values of the free variable. When the formula says $t\in r$, each candidate is a row of $r$, and each row that passes is counted **once**, however many witnesses it has. So the count is at most the number of rows of $r$.

> [check 16]
> **Shop** has 5 rows. A query is $\{t\mid t\in Shop\wedge\exists o\in Order\,(o[sid]=t[sid])\}$, and $Order$ has 40 rows. What is the largest possible number of rows returned?
> (a) 40  (b) 45  (c) 5  (d) 200

> [card] Read a tuple-calculus query
> 1. **Find the free variable and its relation.** The answer rows are its values. Example: in $\{t\mid t\in Book\wedge\dots\}$ the answer rows are $Book$ rows.
> 2. **Try each candidate row on its own.** Test every clause for that one row. Example: L1 of $Loan$ fails $t[amount]>1200$.
> 3. **For $\exists s\in r$, look for one witness.** One is enough; a second adds nothing. Example: Optics has two copies on S1 and is kept once.
> 4. **$\exists z\in r\,(t[A]=z[A])$ with $t\in r$ is always true.** $t$ is its own witness. Example: every $Part$ row passes $t[colour]=z[colour]$.
> 5. **Read $>$ and $\ge$ exactly.** A boundary value passes $\ge$ but fails $>$. Example: a bonus of 5 fails $bonus>5$.
> 6. **$\forall$: no row may fail. $\neg\exists$: no row may be a witness.** Example: Kim, with no marks, passes "no mark below 40".
> 7. **Count each kept row once.** Example: at most as many rows as the relation of $t$.

#### Check answers · One witness is enough

7. **(b)** $55>50$, so E2 is a witness. One witness is enough.
8. **(c)** 30, 55 and 41 are all at most 60, so no row is a witness.
9. **(b)** $t$ is the free variable and $t\in Course$; $e$ is bound and never printed.
10. **(b), (d)** C1 has witnesses S1 and S2, C3 has witness S3, C2 has none. (a) is an $Enrol$ row, and $Enrol$ rows are never printed.
11. **(d)** Each row is its own witness, so all 3 rows pass.
12. **(a)** K1 and K3 share red with a **different** row; K2 is the only blue row, and it cannot use itself because $t[pid]\ne z[pid]$.
13. **(a)** E1 has bonus 5, and $5>5$ is false. E2 also has only 5. E4 has no $Pay$ row. E3 is not in $Emp$. No row passes.

## Practice

> [card] Read a tuple-calculus query
> 1. **Find the free variable and its relation.** Example: in $\{t\mid t\in Book\wedge\dots\}$ the answer rows are $Book$ rows.
> 2. **Try each candidate row on its own.** Example: L1 of $Loan$ fails $t[amount]>1200$.
> 3. **For $\exists s\in r$, look for one witness.** Example: Optics has two copies on S1 and is kept once.
> 4. **$\exists z\in r\,(t[A]=z[A])$ with $t\in r$ is always true.** Example: every $Part$ row passes $t[colour]=z[colour]$.
> 5. **Read $>$ and $\ge$ exactly.** Example: a bonus of 5 fails $bonus>5$.
> 6. **$\forall$: no row may fail. $\neg\exists$: no row may be a witness.** Example: Kim, with no marks, passes "no mark below 40".
> 7. **Count each kept row once.** Example: at most as many rows as the relation of $t$.

1. [NAT] Consider the relations $borrower(cname, lno)$ and $loan(lno, branch)$.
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
   Answer: 2
   Solution: **Free variable.** $t$ is free and has only the attribute $cname$; $s$ and $u$ are bound. **Witnesses.** A name is kept when some $borrower$ row $s$ with that name has a loan $u$ at Perryridge. Adams: (Adams, L16) and L16 is at Perryridge, so yes. Hayes: (Hayes, L15), L15 at Perryridge, yes. Jones: L17 is Downtown, no. Smith: L23 is Redwood, no. **Count once.** Adams has two witnesses (L16 and L15) but is one tuple. The answer is $\{(\text{Adams}),(\text{Hayes})\}$: **2** tuples (Silberschatz §3.6.1, Figure 3.37).
2. [MCQ] Consider $Emp(eid, name)$ and $Works(eid, pno, hours)$. Which expression returns the $Emp$ tuples of the employees who work **more than 10 hours on at least one** project?
   (A) $\{t\mid t\in Works\wedge\exists e\in Emp\,(e[eid]=t[eid]\wedge t[hours]>10)\}$
   (B) $\{t\mid t\in Emp\wedge\forall w\in Works\,(w[eid]=t[eid]\wedge w[hours]>10)\}$
   (C) $\{t\mid t\in Emp\wedge\exists w\in Works\,(w[eid]=t[eid]\wedge w[hours]>10)\}$
   (D) $\{t\mid t\in Emp\wedge\exists w\in Works\,(w[eid]=t[eid]\vee w[hours]>10)\}$
   Answer: C
   Solution: **Free variable.** The answer rows must be $Emp$ tuples, so the query needs $t\in Emp$; (A) returns $Works$ rows. **At least one.** "On at least one project" is one witness: $\exists w\in Works$, with both conditions on the **same** witness, joined by $\wedge$. (B) asks that **every** $Works$ row belongs to $t$ and has more than 10 hours, which is almost never true. (D) uses $\vee$, so any $w$ with more than 10 hours, of any employee, is a witness for every employee. Answer **(C)**.
3. [MSQ] Consider $R(A, B)$ and $S(A, C)$.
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
   (A) $Q_1$ returns the two rows (1, x) and (3, z)
   (B) $Q_1$ returns exactly the one row (2, y)
   (C) $Q_2$ returns exactly the two rows (1, x), (3, z)
   (D) $Q_2$ returns exactly the one row (1, x)
   Answer: B, D
   Solution: **$Q_1$: no witness.** Rows with $A=1$ and $A=3$ have witnesses in $S$; $A=2$ has none. So $Q_1=\{(2,y)\}$: (B) is true and (A) is false. **$Q_2$: at least one $S$ row, and every $S$ row with the same $A$ has $C>3$.** $A=1$: the rows (1, 4) and (1, 9) both have $C>3$, kept. $A=2$: no $S$ row, so the $\exists$ part fails. $A=3$: (3, 2) has $C=2$, which fails. So $Q_2=\{(1,x)\}$: (D) is true and (C) is false. Answer **(B), (D)**.
4. [NAT] Consider $R(A, B)$ and $S(A, C)$.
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
   Answer: 2
   Solution: **Distinct rows of $R$.** As a set, $R=\{(a1,5),(a1,7),(a2,5),(a3,8)\}$. **First $\exists$: another row with the same $A$ and a different $B$.** (a1, 5) has (a1, 7), and (a1, 7) has (a1, 5): both pass. (a2, 5) is alone in a2. (a3, 8) has only itself, and $8\ne8$ is false. **Second $\exists$: an $S$ row with the same $A$ and $C\ge3$.** a1 has (a1, 3), and $3\ge3$ is true. So (a1, 5) and (a1, 7) are kept: **2** tuples. Note that the self-witness rule does not apply, because $u[B]\ne t[B]$ asks for a different row.

#### Check answers · Every, none, and how many rows

14. **(d)** No row of $Mark$ has $sid=\text{S3}$, so there is no witness: $\exists$ is false.
15. **(a), (b)** (a): 4, 9 and 7 are all above 3. (b): 9 is a witness. (c) fails at 4. (d) is false because (T2, 7) is a witness for $goals=7$.
16. **(c)** Each answer row is a $Shop$ row, counted once.
