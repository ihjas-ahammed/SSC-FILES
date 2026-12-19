# What is promised every time {tab=WEEK 3 · DAY 3 · FOUR READINGS}

## Every reference must land on a real row {disc=Database Management & Warehousing | q=GATE DA 2026 · Q.26}

:::exam GATE DA 2026 · Q.26 · paper p. 18

Consider two relations $r$ and $s$ defined on the relational schemas $R(A,B)$ and $S(E,C)$, respectively. $A$ is the primary key of $R$ and $E$ is a foreign key of $S$ referencing $A$ in $R$.

Which of the following operations will **NEVER** violate the foreign key constraint?

- (A) Inserting records into relation $r$
- (B) Deleting records from relation $s$
- (C) Deleting records from relation $r$
- (D) Inserting records into relation $s$

:::

### Tables, rows and the primary key

A **relation** is a table whose rows are all different. Each row is a **tuple**, and each column is an **attribute** with a name. A *record* is another name for a tuple.

The notation has two letters for one table, and they mean different things:

| notation | read as | what it names | example |
| --- | --- | --- | --- |
| $R(A,B)$ | relation schema $R$ | the list of column names | $Dept(dno, dname)$ |
| $r$ | relation $r$ on $R$ | the rows that are in the table now | the 3 rows of $Dept$ below |
| $t[A]$ | $t$ on $A$ | the value of row $t$ in column $A$ | $t[dno]=\text{D2}$ |

So $R$ (capital) is the *shape* of the table, and $r$ (small) is its *contents*. An insertion or a deletion changes $r$; it never changes $R$.

:::check
A relation $r$ is on the schema $R(P,Q,W)$. A user deletes two rows from $r$. What changes?
(a) the rows of $r$ only  (b) the columns of $R$ only  (c) both $r$ and $R$  (d) neither $r$ nor $R$
:::

:::ans Check
**(a)** A deletion changes the contents $r$; the schema $R$ (the column names) stays.
:::

A **primary key** is an attribute (or a set of attributes) that the designer chooses to tell the rows apart: ==no two rows of the relation have the same primary-key value.== A schema shows the primary key underlined, as in $Dept(\underline{dno}, dname)$. A value of the primary key therefore picks out **exactly one row**.

![A single gold key in front of one slate-blue filing drawer: one key value picks out exactly one drawer.](assets/term-cues/primary-key.jpg){cue}

:::check
In $Room(\underline{rno}, floor)$ the primary key is $rno$. How many rows of $Room$ can have $rno=\text{R7}$?
(a) none at all  (b) at most one  (c) exactly two  (d) any number
:::

:::ans Check
**(b)** Primary-key values are different in every row, so R7 occurs at most once.
:::

:::see One table and its primary key
| $\underline{dno}$ | $dname$ |
| --- | --- |
| D1 | Sales |
| D2 | Stores |
| D3 | Accounts |

<->

**Insert (D4, Audit).** D4 is new, so the rows still differ on $dno$: allowed.

**Insert (D2, Audit).** D2 is already used: two rows would share the key value D2, so the system rejects it. This breaks the *primary-key* rule, not any rule about other tables.
:::

:::check
$Bus(\underline{bno}, route)$ holds (B1, North) and (B2, South). Which insertion breaks the primary-key rule?
(a) (B3, North)  (b) (B1, East)  (c) (B4, South)  (d) (B5, West)
:::

:::ans Check
**(b)** B1 is already used; a second row with B1 breaks the primary-key rule.
:::

:::check
$Bus(\underline{bno}, route)$ holds (B1, North) and (B2, South). Can deleting the row (B2, South) break the primary-key rule?
(a) yes, B2 is lost  (b) no, rows only decrease  (c) yes, routes repeat  (d) only if B2 repeats
:::

:::ans Check
**(b)** Removing a row cannot make two remaining rows share a key value.
:::

### A foreign key points at a primary key

Tables refer to each other. In a company, each employee works in a department, so the $Emp$ table stores the department number of each employee:

$$Emp(\underline{eid},\ ename,\ dno)\qquad Dept(\underline{dno},\ dname)$$

A **schema diagram** draws each relation as a box with its attributes, the primary key above a line, and an arrow from a foreign-key column to the primary key it refers to:

![Schema diagram: the box Emp lists eid (primary key, above the line), ename and dno; the box Dept lists dno (primary key) and dname; an arrow goes from Emp.dno to Dept.dno.](assets/setup-fk-arrow.pdf)

The column $dno$ of $Emp$ holds values of the primary key of $Dept$. Such a column is a **foreign key**: ==a set of attributes in one relation whose values must appear as primary-key values in another relation.== Each foreign-key value is a *reference* to one row of the other table.

![A small card with a green arrow that leaves the card and points into a drawer that holds the same gold tag.](assets/term-cues/foreign-key.jpg){cue}

:::check
$Book(\underline{bid}, title, pid)$ and $Publisher(\underline{pid}, pname)$; $pid$ in $Book$ is a foreign key. What must every $pid$ value in $Book$ be?
(a) a $pid$ value in $Publisher$  (b) a $bid$ value in $Book$  (c) different in every $Book$ row  (d) a $pname$ value in $Publisher$
:::

:::ans Check
**(a)** A foreign-key value must be a primary-key value of the referenced relation.
:::

The two relations have names that say **which side** they are on:

- The **referencing relation** is the one that **holds the foreign key**. Its rows point. ($Emp$ in the example.)
- The **referenced relation** is the one whose **primary key is pointed at**. Its rows are the targets. ($Dept$ in the example.)

![Three small cards, each sending one green arrow to the right: the relation that points.](assets/term-cues/referencing-relation.jpg){cue}

![A tall cabinet of drawers receiving three green arrows from the left: the relation that is pointed at.](assets/term-cues/referenced-relation.jpg){cue}

!!Read the side from the foreign key.!! Find the relation that *contains* the foreign-key column: that one is the referencing relation. The usual mistake is to call the table with the primary key "the one that references".

:::check
$Order(\underline{oid}, cid, amount)$ and $Customer(\underline{cid}, city)$; $cid$ in $Order$ is a foreign key. Which relation is the referencing relation?
(a) $Order$, it holds $cid$  (b) $Customer$, it holds $cid$  (c) both, they share $cid$  (d) neither, $cid$ is a key
:::

:::ans Check
**(a)** The referencing relation holds the foreign key: $Order$.
:::

:::check
For the same $Order$ and $Customer$, which relation is the referenced relation?
(a) $Order$, it points out  (b) $Customer$, it is pointed at  (c) both, they share $cid$  (d) neither, nothing points
:::

:::ans Check
**(b)** The relation whose primary key is pointed at is $Customer$.
:::

**The rule.** Silberschatz states the rule like this: for every row $t_2$ of the referencing relation $r_2$ there must be a row $t_1$ of the referenced relation $r_1$ with $t_1[K]=t_2[\alpha]$, where $K$ is the primary key of $r_1$ and $\alpha$ is the foreign key. This requirement is the **referential-integrity constraint** (the *foreign-key constraint*): ==every reference lands on a row that exists.==

![Three green arrows from three cards, every arrow ending inside one of three drawers; no arrow points at empty space.](assets/term-cues/referential-integrity.jpg){cue}

The rule is easiest to test as a statement about two **sets of values**. Write $\Pi_{\alpha}(r_2)$ for the set of foreign-key values that appear in $r_2$, and $\Pi_{K}(r_1)$ for the set of primary-key values in $r_1$ (the sign $\Pi$, "pi", keeps one column and drops repeated values). The sign $\subseteq$ means "is a subset of": every member of the left set is also in the right set.

:::look The constraint as a subset test

:::wdm
$$\begin{aligned}&\text{each }t_2\in r_2\text{ has a }t_1\in r_1\text{ with }t_1[K]=t_2[\alpha] &&\text{the rule}\\ &\text{each value }t_2[\alpha]\text{ is some value }t_1[K] &&\text{read it on values}\\ &\text{each member of }\Pi_{\alpha}(r_2)\text{ is in }\Pi_{K}(r_1) &&\text{collect the values}\\ &\Pi_{\alpha}(r_2)\subseteq\Pi_{K}(r_1) &&\text{definition of }\subseteq\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&\text{each }t_2\in r_2\text{ has a }t_1\in r_1\text{ with }t_1[K]=t_2[\alpha]\\ &\qquad\class{rsn}{\scriptstyle \text{the rule}}\\ &\text{each value }t_2[\alpha]\text{ is some value }t_1[K]\\ &\qquad\class{rsn}{\scriptstyle \text{read it on values}}\\ &\text{each member of }\Pi_{\alpha}(r_2)\text{ is in }\Pi_{K}(r_1)\\ &\qquad\class{rsn}{\scriptstyle \text{collect the values}}\\ &\Pi_{\alpha}(r_2)\subseteq\Pi_{K}(r_1)\\ &\qquad\class{rsn}{\scriptstyle \text{definition of }\subseteq}\end{aligned}$$
:::

:::

A row of the referencing relation whose foreign-key value matches **no** row of the referenced relation is a **dangling tuple**: its arrow points at nothing. The constraint forbids it.

![A card whose green arrow ends in empty air beside a gap where a drawer is missing.](assets/term-cues/dangling-tuple.jpg){cue}

!!Only one direction is required.!! A row of the *referenced* relation that nobody points at is allowed: a new department with no employees yet is normal. Silberschatz gives the same case: a branch that has no accounts yet is fine, but an account at a branch that does not exist is not.

:::see Is the constraint true now?
**Emp** (referencing; $dno$ is the foreign key)

| $\underline{eid}$ | $ename$ | $dno$ |
| --- | --- | --- |
| E1 | Asha | D1 |
| E2 | Biju | D3 |
| E3 | Chen | D1 |

<->

**Dept** (referenced; $dno$ is the primary key)

| $\underline{dno}$ | $dname$ |
| --- | --- |
| D1 | Sales |
| D2 | Stores |
| D3 | Accounts |

<==>

Foreign-key values: $\{\text{D1},\text{D3}\}$. Primary-key values: $\{\text{D1},\text{D2},\text{D3}\}$. Since $\{\text{D1},\text{D3}\}\subseteq\{\text{D1},\text{D2},\text{D3}\}$, the constraint holds. D2 has no employee: that is allowed.
:::

Use these two tables for checks 8–10.

| $Emp$: $\underline{eid}$ | $ename$ | $dno$ |
| --- | --- | --- |
| E1 | Asha | D1 |
| E2 | Biju | D3 |
| E3 | Chen | D1 |

| $Dept$: $\underline{dno}$ | $dname$ |
| --- | --- |
| D1 | Sales |
| D2 | Stores |
| D3 | Accounts |

:::check
In these tables, which department number does no employee refer to?
(a) D1  (b) D2  (c) D3  (d) every one is used
:::

:::ans Check
**(b)** The employees use D1 and D3 only.
:::

:::check
In these tables, the row (E4, Devi, D9) is added to $Emp$. What is the row (E4, Devi, D9) then?
(a) a dangling tuple  (b) a primary-key clash  (c) an allowed new row  (d) a referenced row
:::

:::ans Check
**(a)** D9 matches no $Dept$ row, so the new row dangles.
:::

:::check
In these tables, which change would leave a dangling tuple in $Emp$?
(a) removing the D2 row  (b) removing the D3 row  (c) adding row (D4, Audit)  (d) removing employee E2
:::

:::ans Check
**(b)** E2 refers to D3; removing D3 leaves E2 pointing at nothing.
:::

:::check
$Ticket(\underline{tno}, sno)$ has $sno$ values $\{\text{S1},\text{S2}\}$, and $Show(\underline{sno}, title)$ has $sno$ values $\{\text{S1},\text{S2},\text{S5}\}$. Does the foreign-key constraint hold?
(a) yes, $\{S1,S2\}\subseteq\{S1,S2,S5\}$  (b) no, S5 has no ticket at all  (c) no, the two sets differ in size  (d) yes, but only because S5 is new
:::

:::ans Check
**(a)** Every used value S1, S2 is a show number; S5 without tickets is allowed.
:::

:::check
Which statement is the foreign-key constraint of $Ticket$ (column $sno$) on $Show$?
(a) $\Pi_{sno}(Ticket)\subseteq\Pi_{sno}(Show)$  (b) $\Pi_{sno}(Show)\subseteq\Pi_{sno}(Ticket)$  (c) $\Pi_{sno}(Ticket)=\Pi_{sno}(Show)$  (d) $\Pi_{tno}(Ticket)\subseteq\Pi_{sno}(Show)$
:::

:::ans Check
**(a)** The values used by the referencing $Ticket$ must be among the keys of $Show$.
:::

### Which changes can break the rule

A database changes by **insertion** (a new row is added to one relation) and by **deletion** (a row is removed from one relation). Each change touches only one relation.

![A hand placing one new card into a row of cards; its arrow points to an existing drawer.](assets/term-cues/insertion.jpg){cue}

![A hand pulling one drawer out of a cabinet while two arrows from cards still aim at the empty slot.](assets/term-cues/deletion.jpg){cue}

:::check
A row is inserted into $Emp$. Which relation's contents change?
(a) only $Emp$  (b) only $Dept$  (c) both $Emp$ and $Dept$  (d) neither of the two
:::

:::ans Check
**(a)** An insertion changes only the relation it is made on.
:::

The constraint is the subset test $\Pi_{\alpha}(r_2)\subseteq\Pi_{K}(r_1)$: **left set** = the foreign-key values used by the referencing relation $r_2$, **right set** = the primary-key values of the referenced relation $r_1$. So we only ask: does the change make the left set bigger, or the right set smaller?

:::look Which set changes can break A ⊆ B

:::wdm
$$\begin{aligned}&A\subseteq B &&\text{given}\\ &A'\subseteq A\ \Rightarrow\ A'\subseteq B &&\text{left set shrinks: safe}\\ &B\subseteq B'\ \Rightarrow\ A\subseteq B' &&\text{right set grows: safe}\\ &A\cup\{x\},\ x\notin B &&\text{left set grows: can break}\\ &B-\{y\},\ y\in A &&\text{right set shrinks: can break}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&A\subseteq B\\ &\qquad\class{rsn}{\scriptstyle \text{given}}\\ &A'\subseteq A\ \Rightarrow\ A'\subseteq B\\ &\qquad\class{rsn}{\scriptstyle \text{left set shrinks: safe}}\\ &B\subseteq B'\ \Rightarrow\ A\subseteq B'\\ &\qquad\class{rsn}{\scriptstyle \text{right set grows: safe}}\\ &A\cup\{x\},\ x\notin B\\ &\qquad\class{rsn}{\scriptstyle \text{left set grows: can break}}\\ &B-\{y\},\ y\in A\\ &\qquad\class{rsn}{\scriptstyle \text{right set shrinks: can break}}\end{aligned}$$
:::

:::

Now match each change to a set:

- **Insert into the referencing relation** $r_2$: a new foreign-key value can join the left set. If that value is not a primary key of $r_1$, the new row dangles. ==Can break.== Silberschatz: the system must check that $t_2[\alpha]\in\Pi_K(r_1)$.
- **Delete from the referencing relation** $r_2$: the left set can only lose values. ==Never breaks.==
- **Insert into the referenced relation** $r_1$: the right set can only gain values. ==Never breaks the foreign-key rule.== (It can break the primary-key rule of $r_1$, which is a different constraint.)
- **Delete from the referenced relation** $r_1$: a primary-key value can leave the right set while rows of $r_2$ still use it. ==Can break.== Silberschatz: the system must find the rows $\sigma_{\alpha=t_1[K]}(r_2)$ that point at the deleted row; if there are any, it rejects the delete or deletes them too.

![Three address cards point at three houses and an extra house has no arrow; then a hand lifts the middle house away and the middle card's arrow points at empty ground.](assets/teach-remove-target.jpg)

The last case has a fix that a designer can switch on. With **on delete cascade**, the system does not reject the delete: it also deletes every row that pointed at the deleted row (and the rows that pointed at those, and so on). This is a **cascading delete**. It is the *repair* of a violation; the delete itself would have broken the constraint.

![A row of dominoes: one drawer is removed and the two cards that pointed to it tip over and fall with it.](assets/term-cues/cascade.jpg){cue}

:::card Four changes and the foreign-key rule ($r_2$ references $r_1$)
1. **Insert into $r_2$ (the one that points): can break.** Example: add (E4, Devi, D9) to $Emp$ when $Dept$ has no D9.
2. **Delete from $r_2$: never breaks.** Example: remove employee E2; fewer arrows cannot point at nothing.
3. **Insert into $r_1$ (the one pointed at): never breaks.** Example: add (D4, Audit) to $Dept$; a new target hurts no arrow.
4. **Delete from $r_1$: can break.** Example: remove D1 while E1 and E3 still point at it; reject it, or cascade the delete to E1 and E3.
:::

:::see Four changes on the same two tables
| change | set that moves | foreign-key rule |
| --- | --- | --- |
| insert (E5, Esha, D2) into $Emp$ | left set gains D2 (D2 exists) | holds |
| insert (E6, Farid, D8) into $Emp$ | left set gains D8 (no D8) | **broken** |
| delete (E2, Biju, D3) from $Emp$ | left set loses D3 | holds |
| insert (D7, Legal) into $Dept$ | right set gains D7 | holds |
| delete (D2, Stores) from $Dept$ | right set loses D2 (no one uses it) | holds this time |
| delete (D1, Sales) from $Dept$ | right set loses D1 (E1, E3 use it) | **broken** |
:::

!!"Never" and "this time" are different.!! Deleting D2 above was harmless only because no employee used D2 *in these rows*. A change type **never** breaks the rule only if it is harmless for *every* possible contents of the tables. One example where it breaks is enough to say "not never".

:::check
$Loan(\underline{lno}, bno)$ references $Branch(\underline{bno}, city)$ through $bno$. The rows of $Loan$ use B1 and B2. The row (B8, Kochi) is inserted into $Branch$, and B8 is new. Can a $Loan$ row dangle because of this?
(a) yes, if a loan uses B8  (b) no, targets only increase  (c) yes, every loan must move  (d) no, but $Branch$ is broken
:::

:::ans Check
**(b)** An insertion into the referenced relation only adds a primary-key value; the loans still point at B1 and B2, which are still there.
:::

:::check
For the same $Loan$ and $Branch$, which change must the system check against the other table?
(a) deleting a row from $Loan$  (b) inserting a row into $Branch$  (c) deleting a row from $Branch$  (d) reading rows of $Branch$
:::

:::ans Check
**(c)** A deleted branch may still be used by loans.
:::

:::check
For the same $Loan$ and $Branch$, a new row (B9, Kochi) is inserted into $Branch$ when B9 is already there. What does it break?
(a) the foreign-key rule  (b) the primary-key rule  (c) both of the rules  (d) neither of the rules
:::

:::ans Check
**(b)** Two rows with B9 break the primary key of $Branch$; no reference is lost.
:::

:::check
$Mark(\underline{sid}, \underline{cid}, grade)$ has the foreign key $cid$ referencing $Course(\underline{cid}, title)$. Course C4 has no marks yet. Can deleting the C4 row from $Course$ break the rule now?
(a) yes, C4 is a key  (b) no, nobody points at C4  (c) yes, deletes always break  (d) no, $Course$ never changes
:::

:::ans Check
**(b)** No $Mark$ row uses C4, so its deletion leaves no dangling row.
:::

:::check
For the same $Mark$ and $Course$, does "deleting from $Course$" **never** break the rule, for all possible contents?
(a) yes, it never breaks  (b) no, a used course breaks it  (c) yes, if C4 stays empty  (d) no, inserts break it too
:::

:::ans Check
**(b)** If any mark uses the deleted course, that mark dangles, so this change is not safe for all contents.
:::

:::check
With **on delete cascade** on $Mark.cid$, course C2 is deleted and three $Mark$ rows have $cid=\text{C2}$. What happens to those three rows?
(a) they stay and dangle  (b) they are deleted too  (c) the delete is rejected  (d) their $cid$ becomes C1
:::

:::ans Check
**(b)** Cascade deletes the rows that point at the deleted row.
:::

:::check
In one relation $Staff(\underline{sid}, boss)$, $boss$ is a foreign key referencing $sid$ of the same relation. Which change can break the rule?
(a) deleting a staff row  (b) reading the boss column  (c) sorting the staff rows  (d) renaming the relation
:::

:::ans Check
**(a)** Here one relation is both referencing and referenced; deleting a staff row that is someone's boss leaves a dangling $boss$ value.
:::

### Practice
:::card Four changes and the foreign-key rule ($r_2$ references $r_1$)
1. **Insert into $r_2$ (the one that points): can break.** Example: a new row with a foreign-key value that is not a key of $r_1$.
2. **Delete from $r_2$: never breaks.** Example: fewer arrows cannot point at nothing.
3. **Insert into $r_1$ (the one pointed at): never breaks.** Example: a new target hurts no arrow.
4. **Delete from $r_1$: can break.** Example: a row that is still pointed at; reject, or cascade.
:::

:::prob Practice 1
A bank has $branch(\underline{branch\text{-}name}, branch\text{-}city, assets)$ and $account(\underline{account\text{-}number}, branch\text{-}name, balance)$. In $account$, $branch\text{-}name$ is a foreign key referencing $branch$.

**a)** Name the referencing relation and the referenced relation.

**b)** Write the constraint as a subset of two projections.

**c)** For each change, say whether the system **must check the other relation**: insert into $account$; delete from $account$; insert into $branch$; delete from $branch$.
:::

:::prob Practice 2
$Course(\underline{cid}, title)$ holds (C1, Algebra), (C2, Biology), (C3, Chemistry). $Enrol(\underline{sid}, \underline{cid})$ holds (S1, C1), (S2, C1), (S2, C3). $Enrol.cid$ references $Course$.

**a)** Insert (S3, C2) into $Enrol$: allowed or rejected?

**b)** Insert (S3, C5) into $Enrol$: allowed or rejected?

**c)** Delete (C2, Biology) from $Course$: allowed or rejected?

**d)** Delete (C1, Algebra) from $Course$ with no cascade: allowed or rejected? Name the rows that block it.
:::

:::prob Practice 3
$Staff(\underline{sid}, name, boss)$ holds (T1, Ravi, T1), (T2, Sara, T1), (T3, Tom, T2). The column $boss$ is a foreign key that references $sid$ in the **same** relation.

**a)** Which relation is the referencing one, and which is the referenced one?

**b)** Can inserting a row into $Staff$ break the rule? Give one row that would.

**c)** Can deleting a row from $Staff$ break the rule? Give one row whose deletion would, and one whose deletion would not.
:::

:::prob Practice 4
$Dept(\underline{dno})$ holds D1, D2. $Emp(\underline{eid}, dno)$ holds (E1, D1), (E2, D1), (E3, D2), with $Emp.dno$ referencing $Dept$ **on delete cascade**. $Leave(\underline{lid}, eid)$ holds (L1, E1), (L2, E3), (L3, E2), with $Leave.eid$ referencing $Emp$ **on delete cascade**.

**a)** D1 is deleted from $Dept$. Which $Emp$ rows are deleted?

**b)** Which $Leave$ rows are deleted as a result?

**c)** Which rows are left in the three relations?
:::


### GATE answer key
:::solution 2026 Q.26 · A, B
The constraint is $\Pi_E(s)\subseteq\Pi_A(r)$. Inserting into $r$ only adds primary-key values; deleting from $s$ only removes foreign-key values. Deleting from $r$ can remove a value that $s$ still uses, and inserting into $s$ can add a value that $r$ lacks.

Answer **(A), (B)**.
:::


## Keep only those who have every one {disc=Database Management & Warehousing | q=GATE DA 2025 · Q.62}

:::exam GATE DA 2025 · Q.62 · paper p. 32

Consider the following tables, **Loan** and **Borrower**, of a bank.

**Loan**

| loan_num | branch_name | amount |
| --- | --- | --- |
| L11 | Banjara Hills | 90000 |
| L14 | Kondapur | 50000 |
| L15 | SR Nagar | 40000 |
| L22 | SR Nagar | 25000 |
| L23 | Balanagar | 80000 |
| L25 | Kondapur | 70000 |
| L19 | SR Nagar | 65000 |

**Borrower**

| customer_name | loan_num |
| --- | --- |
| Anand | L11 |
| Karteek | L11 |
| Karteek | L14 |
| Ankita | L15 |
| Gopal | L19 |
| Karteek | L22 |
| Karteek | L23 |
| Sunil | L23 |
| Sunil | L25 |

Query:

$$\pi_{\textbf{branch\_name},\ \textbf{customer\_name}}(\textbf{Loan}\bowtie\textbf{Borrower})\ \div\ \pi_{\textbf{branch\_name}}(\textbf{Loan})$$

where $\bowtie$ denotes natural join.

The number of tuples returned by the above relational algebra query is \_\_\_\_\_\_\_\_ (Answer in integer)

:::

### Pairs from a join, then a projection

A **relation** is a table of distinct rows (**tuples**); its columns are **attributes**. Relational-algebra operations take relations in and give a relation out, so they can be chained. This reading uses four of them. The symbols are:

| symbol | read as | what it gives |
| --- | --- | --- |
| $r\bowtie s$ | natural join | rows of $r$ and $s$ glued where the common columns agree |
| $\pi_{A,B}(r)$ | project on $A,B$ | only columns $A$ and $B$ of $r$, repeated rows removed |
| $r\times s$ | Cartesian product | every row of $r$ glued to every row of $s$ |
| $r-s$ | set difference | rows of $r$ that are not rows of $s$ |
| $r\div s$ | divide by $s$ | the new operation of this reading |

The **natural join** $r\bowtie s$ glues a row of $r$ to a row of $s$ when the two rows have **equal values in every column the two schemas share**, and it keeps each shared column once. A row that finds no partner is not in the result.

![A terracotta card and a slate-blue card whose matching notches fit together into one long card.](assets/term-cues/natural-join.jpg){cue}

:::check
$Takes(sid, cid)$ and $Course(cid, dept)$ share one column. On which column does $Takes\bowtie Course$ match rows?
(a) $sid$ only  (b) $cid$ only  (c) $dept$ only  (d) all three
:::

:::ans Check
**(b)** The only shared column is $cid$.
:::

The **projection** $\pi_{A,B}(r)$ keeps only the listed columns. A relation is a *set* of rows, so if two rows become equal after the other columns are cut away, only one copy stays.

![A tall table with only two of its columns lifted out and kept; the other columns are left behind, faded.](assets/term-cues/projection.jpg){cue}

A **duplicate** is a second copy of a row that is already there. ==Projection removes duplicates.== When you count the rows of a projection, count each different row once.

![Two identical green tokens stacked on top of each other merge into one token.](assets/term-cues/duplicate.jpg){cue}

:::check
$r(name, city, age)$ holds (Ravi, Pune, 20), (Ravi, Pune, 31), (Mia, Goa, 20). How many rows has $\pi_{name, city}(r)$?
(a) 1  (b) 2  (c) 3  (d) 6
:::

:::ans Check
**(b)** (Ravi, Pune) twice becomes one row; (Mia, Goa) is the other.
:::

:::see Join, then project to pairs
**Takes**

| $sid$ | $cid$ |
| --- | --- |
| S1 | C1 |
| S1 | C2 |
| S2 | C3 |
| S2 | C1 |

<->

**Course**

| $cid$ | $dept$ |
| --- | --- |
| C1 | Maths |
| C2 | Physics |
| C3 | Maths |

<==>

$Takes\bowtie Course$ glues on $cid$: (S1, C1, Maths), (S1, C2, Physics), (S2, C3, Maths), (S2, C1, Maths).

$\pi_{sid,dept}$ of it: (S1, Maths), (S1, Physics), (S2, Maths). The pair (S2, Maths) came twice (from C3 and C1) and is kept **once**. So: 3 rows, one row per (student, department) pair.
:::

Use these two tables for checks 3–6.

| $Visit$: $pid$ | $wid$ |
| --- | --- |
| P1 | W1 |
| P1 | W3 |
| P2 | W1 |
| P3 | W2 |

| $Ward$: $wid$ | $floor$ |
| --- | --- |
| W1 | Ground |
| W2 | First |
| W3 | Ground |

:::check
In these tables, how many rows has $Visit\bowtie Ward$?
(a) 4  (b) 3  (c) 7  (d) 12
:::

:::ans Check
**(a)** Each of the 4 $Visit$ rows finds exactly one $Ward$ row with its $wid$.
:::

:::check
In these tables, which pair is a row of $\pi_{pid,floor}(Visit\bowtie Ward)$?
(a) (P2, First)  (b) (P3, First)  (c) (P1, First)  (d) (W1, Ground)
:::

:::ans Check
**(b)** P3 visits W2, which is on the First floor.
:::

:::check
In these tables, how many rows has $\pi_{pid,floor}(Visit\bowtie Ward)$?
(a) 2  (b) 4  (c) 3  (d) 5
:::

:::ans Check
**(c)** The join gives (P1, Ground) twice (from W1 and W3), (P2, Ground) and (P3, First); the repeated pair is kept once, so 3 rows.
:::

:::check
In these tables, how many rows has $\pi_{floor}(Ward)$?
(a) 1  (b) 2  (c) 3  (d) 4
:::

:::ans Check
**(b)** Ground and First; Ground twice is kept once.
:::

### Division answers a "for all" question

Some questions say **every** or **all**: "the students who take *every* Maths course", "the customers who have an account at *all* branches in Brooklyn". Such a **"for all" query** is answered with the **division** operation $\div$ (Silberschatz: division is "suited to queries that include the phrase *for all*").

![A small figure in front of four shelves, with one gold token on every one of the four shelves.](assets/term-cues/for-all-query.jpg){cue}

:::check
Which question is a "for all" question?
(a) students who take some Maths course  (b) students who take every Maths course  (c) students who take no Maths course  (d) students who take one Maths course
:::

:::ans Check
**(b)** "Every" asks for all members of a set.
:::

**Set-up.** Let $r$ be a relation on the schema $R$ and $s$ a relation on the schema $S$, where every attribute of $S$ is also in $R$ ($S\subseteq R$). Write $R-S$ for the attributes of $R$ that are **not** in $S$.

- The relation $s$ is the **divisor**: the list of required values, the full checklist.
- The result $r\div s$ is the **quotient**: a relation on the schema $R-S$.

![A row of four empty slots: the checklist of required values.](assets/term-cues/divisor.jpg){cue}

![One small figure on a pedestal: the result that is left after the test.](assets/term-cues/quotient.jpg){cue}

:::check
$r$ has the schema $(student, club)$ and $s$ has the schema $(club)$. What is the schema of $r\div s$?
(a) $(club)$  (b) $(student, club)$  (c) $(student)$  (d) $(club, student)$
:::

:::ans Check
**(c)** $R-S$ removes $club$ and leaves $student$.
:::

**Definition (Silberschatz).** A tuple $t$ is in $r\div s$ if and only if both conditions hold:

1. $t$ is in $\pi_{R-S}(r)$ (it occurs in $r$ at all);
2. for **every** tuple $t_s$ in $s$, there is a tuple $t_r$ in $r$ with $t_r[S]=t_s[S]$ and $t_r[R-S]=t$.

In words: ==$t$ appears in $r$ together with every row of $s$.== So **division** keeps the values of $R-S$ that are paired with the whole divisor.

![A tray of tokens poured through a stencil of four slots; only the one figure whose tokens fill every slot comes out.](assets/term-cues/division.jpg){cue}

![Four shelves with one figure who has placed a token on every shelf and another figure who has tokens on only two shelves.](assets/teach-every-shelf.jpg)

:::look The definition on a five-row r

:::wdm
$$\begin{aligned}&r=\{(\text{Ann},\text{Chess}),(\text{Ann},\text{Music}),(\text{Ben},\text{Chess}),(\text{Ann},\text{Art}),(\text{Ben},\text{Art})\} &&\text{given}\\ &s=\{\text{Chess},\text{Music}\} &&\text{divisor}\\ &\pi_{student}(r)=\{\text{Ann},\text{Ben}\} &&\text{condition 1}\\ &\text{Ann: Chess }\checkmark,\ \text{Music }\checkmark &&\text{condition 2 holds}\\ &\text{Ben: Chess }\checkmark,\ \text{Music missing} &&\text{condition 2 fails}\\ &r\div s=\{(\text{Ann})\} &&\text{one tuple}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&r=\{(\text{Ann},\text{Chess}),(\text{Ann},\text{Music}),(\text{Ben},\text{Chess}),(\text{Ann},\text{Art}),(\text{Ben},\text{Art})\}\\ &\qquad\class{rsn}{\scriptstyle \text{given}}\\ &s=\{\text{Chess},\text{Music}\}\\ &\qquad\class{rsn}{\scriptstyle \text{divisor}}\\ &\pi_{student}(r)=\{\text{Ann},\text{Ben}\}\\ &\qquad\class{rsn}{\scriptstyle \text{condition 1}}\\ &\text{Ann: Chess }\checkmark,\ \text{Music }\checkmark\\ &\qquad\class{rsn}{\scriptstyle \text{condition 2 holds}}\\ &\text{Ben: Chess }\checkmark,\ \text{Music missing}\\ &\qquad\class{rsn}{\scriptstyle \text{condition 2 fails}}\\ &r\div s=\{(\text{Ann})\}\\ &\qquad\class{rsn}{\scriptstyle \text{one tuple}}\end{aligned}$$
:::

:::

Two facts follow from the definition, and both are tested often:

- **Extra values do not hurt.** Ann is also in the Art club, and Art is not in $s$. That does not stop Ann: the test only asks that every value of $s$ is present.
- **Duplicates do not count twice.** If Ann's (Ann, Chess) pair came from two different rows before a projection, it is still one pair.

:::card Divide r by s with a checklist
1. **Write the checklist.** List the values in the divisor $s$. Example: $s=\{\text{Chess},\text{Music}\}$.
2. **List the candidates.** List the different values of $R-S$ in $r$. Example: Ann, Ben.
3. **Tick each candidate's values.** For each candidate, mark which checklist values it is paired with in $r$. Example: Ann ✓✓, Ben ✓✗.
4. **Keep full rows of ticks.** The quotient holds the candidates with a tick for every checklist value; count them for the number of tuples. Example: $\{\text{Ann}\}$, 1 tuple.
:::

![A checklist board: the first column has a tick in all four boxes, the second column has two ticks and two empty boxes.](assets/teach-checklist.jpg)

:::see A full checklist grid
$r=\pi_{sid,dept}(Takes\bowtie Course)$ for some students, and $s=\pi_{dept}(Course)=\{\text{Maths},\text{Physics},\text{Chemistry}\}$.

| candidate | Maths | Physics | Chemistry | in $r\div s$? |
| --- | --- | --- | --- | --- |
| S1 | ✓ | ✓ | ✓ | yes |
| S2 | ✓ | ✗ | ✓ | no |
| S3 | ✓ | ✓ | ✓ | yes |
| S4 | ✗ | ✓ | ✗ | no |

Two candidates have a full row of ticks, so $r\div s$ has **2** tuples: (S1) and (S3).
:::

Use these two relations for checks 9–12.

| $Plays$: $player$ | $game$ |
| --- | --- |
| Arun | Chess |
| Arun | Carrom |
| Bina | Chess |
| Arun | Tennis |
| Bina | Tennis |
| Chitra | Carrom |

| $Need$: $game$ |
| --- |
| Chess |
| Tennis |

:::check
In these relations, what are the candidates for $Plays\div Need$?
(a) Chess, Carrom, Tennis  (b) Arun and Bina only  (c) Arun, Bina, Chitra  (d) Chess and Tennis only
:::

:::ans Check
**(c)** The candidates are the players: Arun, Bina, Chitra.
:::

:::check
In these relations, does Arun pass the test for $Plays\div Need$?
(a) yes, Chess and Tennis  (b) no, he also plays Carrom  (c) no, he plays three games  (d) yes, he plays the most
:::

:::ans Check
**(a)** Arun plays Chess and Tennis; extra games do not matter.
:::

:::check
In these relations, how many tuples has $Plays\div Need$?
(a) 0  (b) 1  (c) 2  (d) 3
:::

:::ans Check
**(c)** Arun and Bina have both; Chitra has neither.
:::

:::check
In these relations, the row (Carrom) is added to $Need$. How many tuples has $Plays\div Need$ now?
(a) 0  (b) 1  (c) 2  (d) 3
:::

:::ans Check
**(b)** Only Arun has Chess, Tennis and Carrom.
:::

**Build $r$ and $s$ from other tables.** In a real query, $r$ and $s$ are themselves expressions. Then work in this order: ==compute the divisor $s$ first== (it is the checklist), then the pairs $r$, then the ticks. Two traps:

- !!The divisor comes from its own table.!! If $s=\pi_{dept}(Course)$, the checklist is every department in $Course$, including a department that no student takes. Then nobody can tick it, and the quotient is empty.
- !!Project before you divide.!! In $\pi_{sid,dept}(\dots)\div\pi_{dept}(\dots)$ the left side has only the columns $sid$, $dept$. Columns such as a course number are gone, so each (student, department) pair is one row however many courses gave it.

Use these two tables for checks 13–16.

| $Acct$: $ano$ | $town$ |
| --- | --- |
| A1 | Aluva |
| A2 | Kakkanad |
| A3 | Aluva |
| A4 | Edappally |

| $Holder$: $cust$ | $ano$ |
| --- | --- |
| Mini | A1 |
| Mini | A2 |
| Nikhil | A3 |
| Mini | A4 |
| Nikhil | A2 |

:::check
In these tables, what is the checklist $\pi_{town}(Acct)$?
(a) Aluva and Kakkanad only  (b) A1, A2, A3, A4  (c) Mini and Nikhil only  (d) Aluva, Kakkanad, Edappally
:::

:::ans Check
**(d)** The towns of all accounts, Aluva once.
:::

:::check
In these tables, which towns does Nikhil reach in $\pi_{town,cust}(Acct\bowtie Holder)$?
(a) Aluva and Kakkanad  (b) Aluva and Edappally  (c) Kakkanad and Edappally  (d) all three towns
:::

:::ans Check
**(a)** A3 is in Aluva and A2 in Kakkanad.
:::

:::check
In these tables, how many tuples has $\pi_{town,cust}(Acct\bowtie Holder)\div\pi_{town}(Acct)$?
(a) 0  (b) 1  (c) 2  (d) 3
:::

:::ans Check
**(b)** Mini reaches all three towns (A1, A2, A4); Nikhil misses Edappally.
:::

:::check
In these tables, the row (A5, Vyttila) is added to $Acct$ and nobody holds A5. How many tuples has the same quotient now?
(a) 1  (b) 2  (c) 0  (d) 3
:::

:::ans Check
**(c)** Vyttila joins the checklist, and nobody reaches it.
:::

### Division from the basic operations

Division is not a basic operation: Silberschatz writes it with projection, Cartesian product and set difference. Seeing why helps to trust the checklist.

The **Cartesian product** $r\times s$ glues **every** row of $r$ to **every** row of $s$. If $r$ has $m$ rows and $s$ has $n$ rows, $r\times s$ has $mn$ rows.

![Three green tokens on the left and three orange tokens on top, with every one of the nine meeting points marked.](assets/term-cues/cartesian-product.jpg){cue}

:::check
$c$ holds 3 candidates and $s$ holds 4 checklist values. How many rows has $c\times s$?
(a) 7  (b) 12  (c) 3  (d) 4
:::

:::ans Check
**(b)** $3\times4=12$ pairs.
:::

The **set difference** $r-s$ keeps the rows of $r$ that are **not** in $s$ (both on the same schema).

![A large orange circle with a smaller circle bitten out of it, leaving a crescent.](assets/term-cues/set-difference.jpg){cue}

:::check
$p=\{(1),(2),(3),(4)\}$ and $q=\{(2),(4),(6)\}$. What is $p-q$?
(a) $\{(2),(4)\}$  (b) $\{(6)\}$  (c) $\{(1),(3),(6)\}$  (d) $\{(1),(3)\}$
:::

:::ans Check
**(d)** 1 and 3 are in $p$ but not in $q$.
:::

**The formula.** With $c=\pi_{R-S}(r)$ (the candidates):

$$r\div s=c-\pi_{R-S}\bigl((c\times s)-r\bigr).\qquad(1)$$

Read it from the inside:

:::look Formula (1) one operation at a time

:::wdm
$$\begin{aligned}&c=\pi_{R-S}(r) &&\text{all candidates}\\ &c\times s &&\text{every pair that should exist}\\ &(c\times s)-r &&\text{pairs that are missing}\\ &\pi_{R-S}\bigl((c\times s)-r\bigr) &&\text{candidates with a gap}\\ &c-\pi_{R-S}\bigl((c\times s)-r\bigr) &&\text{candidates with no gap}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&c=\pi_{R-S}(r)\\ &\qquad\class{rsn}{\scriptstyle \text{all candidates}}\\ &c\times s\\ &\qquad\class{rsn}{\scriptstyle \text{every pair that should exist}}\\ &(c\times s)-r\\ &\qquad\class{rsn}{\scriptstyle \text{pairs that are missing}}\\ &\pi_{R-S}\bigl((c\times s)-r\bigr)\\ &\qquad\class{rsn}{\scriptstyle \text{candidates with a gap}}\\ &c-\pi_{R-S}\bigl((c\times s)-r\bigr)\\ &\qquad\class{rsn}{\scriptstyle \text{candidates with no gap}}\end{aligned}$$
:::

:::

So the formula is the checklist again: $c\times s$ is the full grid of ticks that *should* be there, subtracting $r$ leaves the empty boxes, and a candidate with an empty box is removed.

:::see Formula (1) on the clubs of the Just look box
$c=\{\text{Ann},\text{Ben}\}$, $s=\{\text{Chess},\text{Music}\}$.

<->

$c\times s$: (Ann, Chess), (Ann, Music), (Ben, Chess), (Ben, Music).

$(c\times s)-r$: (Ben, Music) only.

<->

Candidates with a gap: $\{\text{Ben}\}$. Result: $\{\text{Ann},\text{Ben}\}-\{\text{Ben}\}=\{\text{Ann}\}$, as before.
:::

Use this pair of relations for checks 19–22: $r(emp, skill)$ holds (Uma, SQL), (Uma, Python), (Vik, SQL), (Wes, Python), (Wes, SQL), (Wes, Excel), and $s(skill)$ holds SQL and Python.

:::check
For this $r$ and $s$, how many rows has $c\times s$, where $c=\pi_{emp}(r)$?
(a) 3  (b) 5  (c) 6  (d) 9
:::

:::ans Check
**(c)** 3 employees times 2 skills.
:::

:::check
For this $r$ and $s$, which row is in $(c\times s)-r$?
(a) (Uma, SQL)  (b) (Vik, Python)  (c) (Wes, Excel)  (d) (Wes, SQL)
:::

:::ans Check
**(b)** Vik has SQL but not Python, so (Vik, Python) is missing.
:::

:::check
For this $r$ and $s$, what is $r\div s$?
(a) $\{(\text{Uma}),(\text{Wes})\}$  (b) $\{(\text{Wes})\}$  (c) $\{(\text{Uma}),(\text{Vik})\}$  (d) $\{(\text{Vik})\}$
:::

:::ans Check
**(a)** Uma and Wes have both SQL and Python; Vik misses Python.
:::

:::check
For this $r$ and $s$, Wes also has Excel, which is not in $s$. What does that do to Wes?
(a) it removes him at once  (b) it makes him count twice  (c) nothing, he still passes  (d) it adds Excel to $s$
:::

:::ans Check
**(c)** Only the values of $s$ are tested; Excel is ignored.
:::

### Practice
:::card Divide r by s with a checklist
1. **Write the checklist.** The values of $s$. Example: $\{\text{Chess},\text{Music}\}$.
2. **List the candidates.** The different values of $R-S$ in $r$. Example: Ann, Ben.
3. **Tick each candidate's values.** Mark the checklist values it is paired with. Example: Ann ✓✓, Ben ✓✗.
4. **Keep full rows of ticks.** Count them for the number of tuples. Example: 1 tuple.
:::

:::prob Practice 1
A bank has $branch(branch\text{-}name, branch\text{-}city)$ with rows (Brighton, Brooklyn), (Downtown, Brooklyn), (Perryridge, Horseneck), and the pairs $\pi_{customer\text{-}name,\,branch\text{-}name}(depositor\bowtie account)$: (Hayes, Perryridge), (Johnson, Downtown), (Johnson, Brighton), (Jones, Brighton), (Lindsay, Redwood).

**a)** Compute $r_1=\pi_{branch\text{-}name}(\sigma_{branch\text{-}city=\text{“Brooklyn”}}(branch))$.

**b)** Find the customers who have an account at **all** branches in Brooklyn, with a checklist grid.

**c)** How many tuples does the quotient have?
:::

:::prob Practice 2
$Supplies(sno, pno)$ holds (S1, P1), (S1, P2), (S1, P3), (S2, P1), (S2, P3), (S3, P2). $Part(pno, colour)$ holds (P1, red), (P2, blue), (P3, red).

**a)** Compute the divisor $\pi_{pno}(\sigma_{colour=\text{“red”}}(Part))$.

**b)** Find $Supplies\div\pi_{pno}(\sigma_{colour=\text{“red”}}(Part))$.

**c)** Find $Supplies\div\pi_{pno}(Part)$ and say in words what it means.
:::

:::prob Practice 3
$r(emp, skill)$ holds (Ira, C), (Ira, Java), (Jo, C), (Kay, Java), (Kay, C), (Kay, Go), and $s(skill)$ holds C and Java.

**a)** Compute $c=\pi_{emp}(r)$ and $c\times s$.

**b)** Compute $(c\times s)-r$.

**c)** Use formula (1) to find $r\div s$, and check it with a checklist grid.
:::

:::prob Practice 4
$Exam(student, paper)$ holds (Asha, P1), (Asha, P2), (Binu, P1), (Binu, P2), (Binu, P3), (Charu, P2), (Charu, P3). $Paper(paper, term)$ holds (P1, odd), (P2, even), (P3, odd).

**a)** How many tuples has $Exam\div\pi_{paper}(Paper)$?

**b)** How many tuples has $Exam\div\pi_{paper}(\sigma_{term=\text{“odd”}}(Paper))$?

**c)** A row (P4, even) is added to $Paper$, and no one has taken P4. Give the new answers to a) and b).
:::


### GATE answer key
:::solution 2025 Q.62 · 1
The pairs are Banjara Hills: Anand, Karteek; Kondapur: Karteek, Sunil; SR Nagar: Ankita, Karteek, Gopal; Balanagar: Karteek, Sunil. The divisor holds four branches. Only Karteek is paired with all four, so the quotient has 1 tuple.

Answer **1**.
:::


## Which combinations stay smooth at c {disc=Calculus & Optimization | q=GATE DA 2025 · Q.24}

:::exam GATE DA 2025 · Q.24 · paper p. 15

Consider two functions $f:\mathbb{R}\to\mathbb{R}$ and $g:\mathbb{R}\to(1,\infty)$. Both functions are differentiable at a point $c$. Which of the following functions is/are **ALWAYS** differentiable at $c$? The symbol $\cdot$ denotes product and the symbol $\circ$ denotes composition of functions.

- (A) $f\pm g$
- (B) $f\cdot g$
- (C) $\dfrac{f}{g}$
- (D) $f\circ g+g\circ f$

:::

### What the question promises about f and g

A **function** $f$ gives exactly one output $f(x)$ for each input $x$ of its domain. The arrow notation tells where inputs come from and where outputs go:

$$f:\ \underbrace{\mathbb{R}}_{\text{inputs}}\ \to\ \underbrace{\mathbb{R}}_{\text{outputs lie here}}$$

The set after the arrow is the **codomain**: ==every output of the function lies in it.== $\mathbb{R}$ is the set of real numbers. The interval $(1,\infty)$ is the set of all numbers **greater than 1** (round brackets: 1 itself is left out, and $\infty$ only means "no upper end").

![A machine that drops its gold output balls only into a tray raised high above a floor line.](assets/term-cues/codomain.jpg){cue}

So $h:\mathbb{R}\to(1,\infty)$ promises $h(x)>1$ for **every** input $x$. In particular $h(x)$ is never 0.

:::check
$k:\mathbb{R}\to(2,\infty)$. Which value can $k(5)$ take?
(a) 2  (b) 2.01  (c) 0  (d) −3
:::

:::ans Check
**(b)** Every output is greater than 2; only 2.01 is.
:::

:::check
$m:\mathbb{R}\to(0,\infty)$. Which statement is always true?
(a) $m(x)\ne0$ for every $x$  (b) $m(x)>1$ for every $x$  (c) $m(0)=0$ at the origin  (d) $m(x)<0$ for some $x$
:::

:::ans Check
**(a)** All outputs are positive, so none is 0.
:::

**Differentiable at a point.** The **derivative** of $f$ at $c$ is the slope of the tangent line there:

$$f'(c)=\lim_{h\to0}\frac{f(c+h)-f(c)}{h}.\qquad(1)$$

If this limit exists, $f$ is **differentiable at $c$**. Two facts from Day 2 come back: ==differentiable at $c$ implies continuous at $c$==, and a corner (two different one-sided slopes) is not differentiable.

![A smooth curve with a straight ruler touching it at exactly one point, along the curve's direction there.](assets/term-cues/differentiable.jpg){cue}

!!"Differentiable at $c$" is a promise about the point $c$ only.!! It says nothing about other points. The function $u(x)=|x-3|$ is differentiable at $1$ (near 1 it is the line $3-x$, slope $-1$) but not at $3$ (a corner).

:::check
$u(x)=|x-3|$. At which point is $u$ **not** differentiable?
(a) $x=0$  (b) $x=1$  (c) $x=3$  (d) $x=-3$
:::

:::ans Check
**(c)** $|x-3|$ has a corner at $x=3$.
:::

:::check
$p$ is differentiable at $x=2$. What do we know about $p$ at $x=5$?
(a) it is differentiable there  (b) it is continuous there  (c) it is zero there  (d) nothing at all
:::

:::ans Check
**(d)** Differentiability at 2 is a fact about the point 2 only.
:::

**Four ways to combine two functions.** For functions $f$ and $g$, at each $x$:

| new function | its value at $x$ | name |
| --- | --- | --- |
| $f\pm g$ | $f(x)\pm g(x)$ | sum, difference |
| $f\cdot g$ | $f(x)\,g(x)$ | product |
| $\dfrac fg$ | $\dfrac{f(x)}{g(x)}$, only where $g(x)\ne0$ | quotient |
| $f\circ g$ | $f\bigl(g(x)\bigr)$ | composite |

The **composite function** $f\circ g$ ("$f$ composed with $g$") uses the output of $g$ as the input of $f$: ==first find $g(x)$, then find $f(g(x))$.== The order matters: $g\circ f$ means $g(f(x))$, and the two are usually different.

![Two machines in a line: a ball goes into the first, comes out changed, and goes straight into the second.](assets/term-cues/composite-function.jpg){cue}

:::check
$f(x)=2x$ and $g(x)=x+1$. What is $(f\circ g)(3)$?
(a) 7  (b) 8  (c) 6  (d) 4
:::

:::ans Check
**(b)** $g(3)=4$, then $f(4)=8$.
:::

:::check
For the same $f(x)=2x$ and $g(x)=x+1$, what is $(g\circ f)(3)$?
(a) 7  (b) 8  (c) 6  (d) 4
:::

:::ans Check
**(a)** $f(3)=6$, then $g(6)=7$.
:::

:::check
In $(f\circ g)(c)$, at which input is $f$ used?
(a) at $c$  (b) at $g(c)$  (c) at $f(c)$  (d) at $0$
:::

:::ans Check
**(b)** $f$ receives the output of $g$, so it is used at $g(c)$.
:::

### Sums, products and quotients keep the promise

Thomas proves one rule for each combination. Each rule says: if the parts are differentiable at $c$, the combination is differentiable at $c$, and it gives the derivative.

The **Sum Rule**: if $u$ and $v$ are differentiable at $c$, then $u+v$ is differentiable at $c$ and $(u+v)'(c)=u'(c)+v'(c)$. With $v$ replaced by $-v$ the same holds for the difference $u-v$.

![Two smooth curves stacked on each other add up to one taller smooth curve.](assets/term-cues/sum-rule.jpg){cue}

:::look The Sum Rule from equation (1)

:::wdm
$$\begin{aligned}&\frac{(u+v)(c+h)-(u+v)(c)}{h} &&\text{difference quotient}\\ &=\frac{u(c+h)-u(c)}{h}+\frac{v(c+h)-v(c)}{h} &&\text{regroup the four terms}\\ &\to u'(c)+v'(c)\ \text{ as }h\to0 &&\text{each part has a limit}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&\frac{(u+v)(c+h)-(u+v)(c)}{h}\\ &\qquad\class{rsn}{\scriptstyle \text{difference quotient}}\\ &=\frac{u(c+h)-u(c)}{h}+\frac{v(c+h)-v(c)}{h}\\ &\qquad\class{rsn}{\scriptstyle \text{regroup the four terms}}\\ &\to u'(c)+v'(c)\ \text{ as }h\to0\\ &\qquad\class{rsn}{\scriptstyle \text{each part has a limit}}\end{aligned}$$
:::

:::

:::check
$u'(1)=4$ and $v'(1)=-1$. What is $(u-v)'(1)$?
(a) 3  (b) 5  (c) −5  (d) −4
:::

:::ans Check
**(b)** $(u-v)'(1)=4-(-1)=5$.
:::

The **Product Rule**: if $u$ and $v$ are differentiable at $c$, then $uv$ is differentiable at $c$ and

$$(uv)'(c)=u(c)\,v'(c)+v(c)\,u'(c).\qquad(2)$$

![A rectangle whose width and height both grow a little; the added strips along the top and the right edge are coloured.](assets/term-cues/product-rule.jpg){cue}

:::look Why the Product Rule holds

:::wdm
$$\begin{aligned}&\frac{u(c+h)v(c+h)-u(c)v(c)}{h} &&\text{difference quotient}\\ &=u(c+h)\frac{v(c+h)-v(c)}{h}+v(c)\frac{u(c+h)-u(c)}{h} &&\text{add and subtract }u(c+h)v(c)\\ &\to u(c)\,v'(c)+v(c)\,u'(c) &&u\text{ continuous at }c\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&\frac{u(c+h)v(c+h)-u(c)v(c)}{h}\\ &\qquad\class{rsn}{\scriptstyle \text{difference quotient}}\\ &=u(c+h)\frac{v(c+h)-v(c)}{h}+v(c)\frac{u(c+h)-u(c)}{h}\\ &\qquad\class{rsn}{\scriptstyle \text{add and subtract }u(c+h)v(c)}\\ &\to u(c)\,v'(c)+v(c)\,u'(c)\\ &\qquad\class{rsn}{\scriptstyle u\text{ continuous at }c}\end{aligned}$$
:::

The last step needs $u(c+h)\to u(c)$. It holds because differentiable at $c$ implies continuous at $c$.
:::

:::check
$u(0)=5$, $u'(0)=-3$, $v(0)=-1$, $v'(0)=2$. What is $(uv)'(0)$?
(a) 13  (b) 7  (c) −6  (d) −13
:::

:::ans Check
**(a)** $u(0)v'(0)+v(0)u'(0)=5\cdot2+(-1)(-3)=10+3=13$.
:::

The **Quotient Rule**: if $u$ and $v$ are differentiable at $c$ **and $v(c)\ne0$**, then $\dfrac uv$ is differentiable at $c$ and

$$\Bigl(\frac uv\Bigr)'(c)=\frac{v(c)\,u'(c)-u(c)\,v'(c)}{v(c)^{2}}.\qquad(3)$$

![A pillar that stands on a raised platform, lifted above a floor line, so the pillar never touches the floor.](assets/term-cues/quotient-rule.jpg){cue}

!!The extra condition is the bottom.!! If $v(c)=0$, the quotient is not even defined at $c$. A codomain such as $(1,\infty)$ makes this condition automatic: the bottom is always above 1.

![A slender pillar holds up a slab; it stands on a tall platform that lifts it well above the floor line.](assets/teach-raised-floor.jpg)

:::check
$u$ and $v$ are differentiable at $c$. In which case is $\dfrac uv$ **sure** to be differentiable at $c$?
(a) when $v(c)=0$  (b) when $u(c)=0$  (c) when $v(c)=5$  (d) when $u'(c)=0$
:::

:::ans Check
**(c)** The Quotient Rule needs only $v(c)\ne0$.
:::

:::check
$u(0)=5$, $u'(0)=-3$, $v(0)=-1$, $v'(0)=2$. What is $\bigl(\tfrac uv\bigr)'(0)$?
(a) 7  (b) −7  (c) 13  (d) −13
:::

:::ans Check
**(b)** $\dfrac{v(0)u'(0)-u(0)v'(0)}{v(0)^{2}}=\dfrac{(-1)(-3)-5\cdot2}{1}=3-10=-7$.
:::

:::card Combinations that are differentiable at c (u and v differentiable at c)
1. **Sum and difference: always.** $(u\pm v)'=u'\pm v'$. Example: $u'(1)=4,\ v'(1)=-1$ give $(u-v)'(1)=5$.
2. **Constant multiple: always.** $(ku)'=k\,u'$. Example: $(3x^{2})'=6x$.
3. **Product: always.** $(uv)'=uv'+vu'$. Example: $u(0)=5,\,u'(0)=-3,\,v(0)=-1,\,v'(0)=2$ give $(uv)'(0)=13$.
4. **Quotient: when $v(c)\ne0$.** $(u/v)'=(vu'-uv')/v^{2}$. Example: the same numbers give $(u/v)'(0)=-7$.
:::

### Composition needs f at the right point

For a composite, Thomas gives the **Chain Rule**: ==if $g$ is differentiable at $c$ and $f$ is differentiable at the point $g(c)$, then $f\circ g$ is differentiable at $c$==, and

$$(f\circ g)'(c)=f'\bigl(g(c)\bigr)\cdot g'(c).\qquad(4)$$

![A chain of three gears turning together: the first drives the middle, which drives the last.](assets/term-cues/chain-rule.jpg){cue}

!!Read the point at which $f$ must be smooth.!! The Chain Rule needs $f$ at $g(c)$, **not** at $c$. If we only know that $f$ is differentiable at $c$, and $g(c)\ne c$, the Chain Rule says nothing.

![Two machines on a bench joined by a chute: the output of the first machine is the input of the second.](assets/teach-machines.jpg)

:::check
$q(x)=x^{2}$ and $w(x)=3x+1$. What is $(q\circ w)'(1)$, by equation (4)?
(a) 6  (b) 12  (c) 24  (d) 8
:::

:::ans Check
**(c)** $w(1)=4$, $q'(4)=8$, $w'(1)=3$, so $8\cdot3=24$.
:::

:::check
To use the Chain Rule for $f\circ g$ at $c=2$ with $g(2)=7$, where must $f$ be differentiable?
(a) at 2  (b) at 7  (c) at 9  (d) at 5
:::

:::ans Check
**(b)** $f$ must be differentiable at $g(2)=7$.
:::

**When the condition fails.** A rule that has a condition does not say the opposite when the condition fails: it is silent. To show that a statement "is not *always* true", one example where it is false is enough. Such an example is a **counterexample**.

![A row of white swans with one black swan in the middle: one exception is enough.](assets/term-cues/counterexample.jpg){cue}

A statement about functions is **always** true when it holds for *every* choice of functions that meet the given conditions. "Always" in a question means: if you can build one pair of functions that meets the conditions and breaks the statement, the answer is "not always".

![A closed padlock beside a shield with a green tick: a promise that holds every time.](assets/term-cues/always.jpg){cue}

:::see f differentiable at c, g differentiable at c, yet f∘g is not
Take $c=1$, $u(x)=|x-3|$ and $v(x)=x+2$.

- $v$ is differentiable at 1 (a line, slope 1), and $v(1)=3$.
- $u$ is differentiable at 1 (slope $-1$ there), but **not at 3**.
- $(u\circ v)(x)=|x+2-3|=|x-1|$, which has a corner at $x=1$.

So $u\circ v$ is not differentiable at $c=1$. The Chain Rule did not apply, because $u$ is not differentiable at $v(1)=3$.
:::

![Graph of u∘v(x) = |x − 1|: two straight edges meet in a corner at (1, 0), slope −1 on the left and +1 on the right.](assets/setup-corner.pdf)

:::check
In the box above, which value decides whether $u\circ v$ is differentiable at 1?
(a) $u$ at $1$  (b) $u$ at $v(1)=3$  (c) $v$ at $3$  (d) $u\circ v$ at $0$
:::

:::ans Check
**(b)** The Chain Rule needs $u$ smooth at $v(1)=3$, and $u$ has its corner there.
:::

:::check
$u(x)=|x|$, $v(x)=x-2$ and $c=2$. Is $u$ differentiable at $c$, and is $u\circ v$ differentiable at $c$?
(a) yes and yes  (b) yes and no  (c) no and yes  (d) no and no
:::

:::ans Check
**(b)** $|x|$ is smooth at 2, but $u\circ v=|x-2|$ has its corner at 2.
:::

**A smooth part cannot hide a corner.** Suppose $S=P+Q$ where $P$ is differentiable at $c$ but $Q$ is not. Then $S$ is not differentiable at $c$:

:::look Smooth plus corner is a corner

:::wdm
$$\begin{aligned}&S=P+Q,\ P\text{ differentiable at }c &&\text{given}\\ &\text{suppose }S\text{ differentiable at }c &&\text{assume the opposite}\\ &Q=S-P &&\text{rearrange}\\ &Q\text{ differentiable at }c &&\text{difference rule}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&S=P+Q,\ P\text{ differentiable at }c\\ &\qquad\class{rsn}{\scriptstyle \text{given}}\\ &\text{suppose }S\text{ differentiable at }c\\ &\qquad\class{rsn}{\scriptstyle \text{assume the opposite}}\\ &Q=S-P\\ &\qquad\class{rsn}{\scriptstyle \text{rearrange}}\\ &Q\text{ differentiable at }c\\ &\qquad\class{rsn}{\scriptstyle \text{difference rule}}\end{aligned}$$
:::

This contradicts "$Q$ is not differentiable at $c$". So $S$ is not differentiable at $c$.
:::

!!But two corners can cancel.!! $|x|+(-|x|)=0$ is differentiable everywhere. So when **both** parts may fail, nothing is sure; you must test the sum itself.

:::check
$P(x)=x^{2}$ and $Q(x)=|x|$. Is $P+Q$ differentiable at 0?
(a) yes, $P$ is smooth  (b) no, smooth plus corner  (c) yes, corners cancel  (d) no, $P$ has a corner
:::

:::ans Check
**(b)** $x^{2}$ is smooth and $|x|$ has a corner at 0, so the sum has a corner.
:::

:::check
$A(x)=|x|$ and $B(x)=2x-|x|$. Is $A+B$ differentiable at 0?
(a) yes, the sum is $2x$  (b) no, $A$ has a corner  (c) no, $B$ has a corner  (d) no, two corners add
:::

:::ans Check
**(a)** $|x|+2x-|x|=2x$, a line. Here both parts have corners, and they cancel.
:::

:::check
"If $u$ and $v$ are differentiable at $c$, then $u\circ v$ is differentiable at $c$." Which reply is correct?
(a) always true, by the Chain Rule  (b) not always, see $|x-3|$ and $x+2$  (c) always true, if $v(c)>1$  (d) never true, compositions fail
:::

:::ans Check
**(b)** $u$ must be differentiable at $v(c)$, which is not given; the box gives a pair that fails.
:::

:::card Is the combination ALWAYS differentiable at c?
1. **Sum, difference, product: yes.** The rules need only $u$, $v$ differentiable at $c$. Example: $x^{2}+|x-3|$ at $c=1$.
2. **Quotient: yes when the bottom is not 0 at $c$.** A codomain above 0 makes this sure. Example: $u/v$ with $v:\mathbb{R}\to(1,\infty)$.
3. **Composite $f\circ g$: only if $f$ is smooth at $g(c)$.** Knowing $f$ at $c$ is not enough. Example: $|x-3|\circ(x+2)$ at $c=1$ has a corner.
4. **To say "not always", give one counterexample.** Check that it meets every condition of the question. Example: $u$, $v$ above are both differentiable at 1.
:::

### Practice
:::card Is the combination ALWAYS differentiable at c?
1. **Sum, difference, product: yes.** Example: $x^{2}+|x-3|$ at $c=1$.
2. **Quotient: yes when the bottom is not 0 at $c$.** Example: $u/v$ with $v:\mathbb{R}\to(1,\infty)$.
3. **Composite $f\circ g$: only if $f$ is smooth at $g(c)$.** Example: $|x-3|\circ(x+2)$ at $c=1$.
4. **To say "not always", give one counterexample.** Example: check every condition of the question.
:::

:::prob Practice 1
Suppose $u$ and $v$ are differentiable at $x=1$, with $u(1)=2$, $u'(1)=0$, $v(1)=5$, $v'(1)=-1$. Find the derivative at $x=1$ of:

**a)** $uv$

**b)** $\dfrac uv$

**c)** $\dfrac vu$

**d)** $7v-2u$
:::

:::prob Practice 2
The table gives values of $f$, $g$ and their derivatives:

| $x$ | $f(x)$ | $g(x)$ | $f'(x)$ | $g'(x)$ |
| --- | --- | --- | --- | --- |
| 2 | 8 | 2 | 1/3 | −3 |
| 3 | 3 | −4 | 2π | 5 |

**a)** Find the derivative of $f(g(x))$ at $x=2$.

**b)** Find the derivative of $g(f(x))$ at $x=3$.

**c)** Find the derivative of $f(x)\,g(x)$ at $x=3$.
:::

:::prob Practice 3
$p:\mathbb{R}\to\mathbb{R}$ and $q:\mathbb{R}\to\mathbb{R}$ are differentiable at $c=0$, and $q(0)=0$. Say **always** or **not always** for each, with a reason or a counterexample.

**a)** $p-3q$ is differentiable at 0.

**b)** $\dfrac pq$ is differentiable at 0.

**c)** $p\cdot q$ is differentiable at 0.
:::

:::prob Practice 4
Let $a(x)=|x-4|$ and $b(x)=x^{2}+3$, and let $c=1$.

**a)** Show that $a$ and $b$ are both differentiable at $c=1$, and find $b(1)$.

**b)** Write $(a\circ b)(x)$ and $(b\circ a)(x)$ as formulas valid near $x=1$.

**c)** Is $a\circ b$ differentiable at 1? Is $b\circ a$? Is $a\circ b+b\circ a$? Give a reason for each.
:::


### GATE answer key
:::solution 2025 Q.24 · A, B, C
Sum and Difference Rules give (A); the Product Rule gives (B); the Quotient Rule with $g(c)>1\ne0$ gives (C). For (D), take $c=0$, $f(x)=|x-2|$ and $g(x)=x^2+x+2$ (values $\ge1.75>1$): $f$ is differentiable at 0, but $f\circ g=|x^2+x|$ has a corner at 0 while $g\circ f$ is a polynomial near 0, so the sum is not differentiable at 0.

Answer **(A), (B), (C)**.
:::


## A plane through the centre cuts the widest disk {disc=Linear Algebra | q=GATE DA 2026 · Q.22}

:::exam GATE DA 2026 · Q.22 · paper p. 14

Consider a set

$$S_1=\{x=(x_1,x_2,x_3)^{T}\in\mathbb{R}^{3}\mid x^{T}x\le16\}.$$

Let $S_2$ be another set which is a subspace of $\mathbb{R}^{3}$ with dimension two.

Which of the following gives the area of $S_1\cap S_2$?

- (A) $16\pi$
- (B) $4\pi$
- (C) $4\pi^{2}$
- (D) $16\pi^{2}$

:::

### Length, and the ball it bounds

A point of space is a **vector** $x=(x_1,x_2,x_3)^{T}$ in $\mathbb{R}^{3}$: three real numbers. The small $T$ (*transpose*) only says that the list is written as a column. The vector $0=(0,0,0)^{T}$ is the **origin**.

The product $x^{T}y$ is the **dot product**: multiply matching entries and add, $x^{T}y=x_1y_1+x_2y_2+x_3y_3$. With $y=x$ it gives a sum of squares:

$$x^{T}x=x_1^{2}+x_2^{2}+x_3^{2}.$$

![An arrow laid on a copy of itself, with a square tile built on the arrow as its side.](assets/term-cues/dot-product.jpg){cue}

:::check
What is $x^{T}x$ for $x=(1,2,2)^{T}$?
(a) 5  (b) 9  (c) 3  (d) 25
:::

:::ans Check
**(b)** $1+4+4=9$.
:::

The **length** (the *norm*) of $x$ is $\|x\|=\sqrt{x^{T}x}$. It is the distance from the origin to the point $x$, by Pythagoras in three directions.

![An arrow from the origin of a grid to a point, with a measuring tape laid along it.](assets/term-cues/norm.jpg){cue}

:::look Why √(xᵀx) is the distance from 0

:::wdm
$$\begin{aligned}&\text{floor point }(x_1,x_2,0):\ d_1^{2}=x_1^{2}+x_2^{2} &&\text{Pythagoras on the floor}\\ &\text{rise straight up by }x_3 &&\text{a right angle again}\\ &\|x\|^{2}=d_1^{2}+x_3^{2} &&\text{Pythagoras upright}\\ &\|x\|^{2}=x_1^{2}+x_2^{2}+x_3^{2}=x^{T}x &&\text{substitute }d_1^{2}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&\text{floor point }(x_1,x_2,0):\ d_1^{2}=x_1^{2}+x_2^{2}\\ &\qquad\class{rsn}{\scriptstyle \text{Pythagoras on the floor}}\\ &\text{rise straight up by }x_3\\ &\qquad\class{rsn}{\scriptstyle \text{a right angle again}}\\ &\|x\|^{2}=d_1^{2}+x_3^{2}\\ &\qquad\class{rsn}{\scriptstyle \text{Pythagoras upright}}\\ &\|x\|^{2}=x_1^{2}+x_2^{2}+x_3^{2}=x^{T}x\\ &\qquad\class{rsn}{\scriptstyle \text{substitute }d_1^{2}}\end{aligned}$$
:::

:::

![A box with corner (x1, x2, x3): the floor diagonal d1 and the upright edge x3 form a right triangle with the space diagonal ‖x‖.](assets/look-box-diagonal.pdf)

:::check
What is the length of $x=(2,3,6)^{T}$?
(a) 11  (b) 7  (c) 49  (d) 36
:::

:::ans Check
**(b)** $4+9+36=49$ and $\sqrt{49}=7$.
:::

**Set-builder notation.** $\{x\in\mathbb{R}^{3}\mid \text{condition}\}$ means "all vectors $x$ of $\mathbb{R}^{3}$ for which the condition is true". The bar $\mid$ is read "such that".

A **ball** of radius $r$ about the origin is the set of all points whose distance from the origin is at most $r$ (Boyd: "all points within a distance $r$ of the center"):

$$B(0,r)=\{x\in\mathbb{R}^{3}\mid \|x\|\le r\}=\{x\in\mathbb{R}^{3}\mid x^{T}x\le r^{2}\}.$$

![A solid sphere with a dot at its exact centre and a stick from the centre to the surface: the radius.](assets/term-cues/ball.jpg){cue}

!!The number on the right is $r^{2}$, not $r$.!! $x^{T}x\le 9$ is a ball of radius $\sqrt9=3$. The sign $\le$ makes the ball **solid**: it holds the inside points too. With $=$ instead, the set is only the outer skin (a *sphere*).

:::check
What is the radius of $\{x\in\mathbb{R}^{3}\mid x^{T}x\le25\}$?
(a) 25  (b) 12.5  (c) 5  (d) 625
:::

:::ans Check
**(c)** $r^{2}=25$, so $r=5$.
:::

:::check
Is the point $(1,1,1)^{T}$ in $\{x\in\mathbb{R}^{3}\mid x^{T}x\le 4\}$?
(a) yes, $3\le4$  (b) no, $3\le2$ fails  (c) yes, $1\le4$  (d) no, it is outside
:::

:::ans Check
**(a)** $x^{T}x=1+1+1=3\le4$.
:::

:::check
Which set is a solid ball of radius 6?
(a) $x^{T}x\le6$  (b) $x^{T}x\le36$  (c) $x^{T}x=36$  (d) $x^{T}x\ge36$
:::

:::ans Check
**(b)** $r^{2}=36$ with $\le$ for the solid ball.
:::

### Subspaces: lines and planes through the origin

A **subspace** of $\mathbb{R}^{3}$ is a set $V$ of vectors with two requirements (Strang): if $v$ and $w$ are in $V$ and $c$ is any number, then

1. $v+w$ is in $V$, and
2. $cv$ is in $V$.

Taking $c=0$ in requirement 2 gives $0v=0$: ==every subspace contains the zero vector.==

![A flat sheet and a straight rod, both passing through one marked dot at the centre of a cube frame.](assets/term-cues/subspace.jpg){cue}

:::check
The plane $x_3=1$ (all points with third entry 1). Is it a subspace of $\mathbb{R}^{3}$?
(a) yes, it is flat  (b) no, it misses 0  (c) yes, it is infinite  (d) no, it is curved
:::

:::ans Check
**(b)** $(0,0,0)$ has third entry 0, so it is not in the plane; a subspace must hold $0$.
:::

:::see Plane through 0 against a plane that misses 0
**$P_0=\{x\mid x_3=0\}$** (the floor)

$(1,2,0)+(3,1,0)=(4,3,0)$: third entry still 0, in $P_0$.

$5\cdot(1,2,0)=(5,10,0)$: in $P_0$. Holds $0$. **Subspace.**

<->

**$P_1=\{x\mid x_3=1\}$** (one step above the floor)

$(1,2,1)+(3,1,1)=(4,3,2)$: third entry 2, **not** in $P_1$.

$0\cdot(1,2,1)=(0,0,0)$: not in $P_1$. **Not a subspace.**
:::

The subspaces of $\mathbb{R}^{3}$ are of four kinds only:

| kind | what it looks like | dimension |
| --- | --- | --- |
| $\{0\}$ | the origin alone | 0 |
| a line | a straight line **through the origin** | 1 |
| a plane | a flat plane **through the origin** | 2 |
| $\mathbb{R}^{3}$ | all of space | 3 |

The **dimension** of a subspace is the number of vectors in every basis of it (a *basis*: independent vectors whose combinations fill the subspace). In $\mathbb{R}^{3}$, ==a subspace with dimension two is a plane through the origin.==

![Three objects side by side: a dot, a rod and a flat square sheet: zero, one and two directions.](assets/term-cues/dimension.jpg){cue}

![A large flat sheet passing through the exact centre of a wire cube.](assets/term-cues/plane-through-origin.jpg){cue}

:::check
A subspace $W$ of $\mathbb{R}^{3}$ has dimension 1. What is $W$?
(a) a point away from 0  (b) a line through 0  (c) a plane through 0  (d) a line missing 0
:::

:::ans Check
**(b)** Dimension 1 means one basis vector: the line of its multiples, through $0$.
:::

:::check
Which set is a subspace of $\mathbb{R}^{3}$ with dimension two?
(a) $\{x\mid x_1+x_2+x_3=0\}$  (b) $\{x\mid x_1+x_2+x_3=2\}$  (c) $\{x\mid x^{T}x\le1\}$  (d) $\{x\mid x_1=x_2=x_3\}$
:::

:::ans Check
**(a)** It holds $0$ and is closed under sums and multiples; it is one equation in $\mathbb{R}^{3}$, so a plane. (b) misses $0$, (c) is a ball, (d) is a line.
:::

**An orthonormal basis of a plane.** Every plane through $0$ has two vectors $u$, $v$ that are **orthonormal**: each has length 1 and they are at right angles ($u^{T}u=v^{T}v=1$, $u^{T}v=0$; Day 1). Every point of the plane is $x=c_1u+c_2v$ for one pair of numbers $(c_1,c_2)$: these are the point's coordinates **inside the plane**.

:::look Length inside the plane

:::wdm
$$\begin{aligned}x^{T}x&=(c_1u+c_2v)^{T}(c_1u+c_2v) &&x=c_1u+c_2v\\ &=c_1^{2}u^{T}u+2c_1c_2u^{T}v+c_2^{2}v^{T}v &&\text{expand}\\ &=c_1^{2}\cdot1+2c_1c_2\cdot0+c_2^{2}\cdot1 &&\text{orthonormal}\\ &=c_1^{2}+c_2^{2} &&\text{like Pythagoras in 2-D}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}x^{T}x&=(c_1u+c_2v)^{T}(c_1u+c_2v)\\ &\qquad\class{rsn}{\scriptstyle x=c_1u+c_2v}\\ &=c_1^{2}u^{T}u+2c_1c_2u^{T}v+c_2^{2}v^{T}v\\ &\qquad\class{rsn}{\scriptstyle \text{expand}}\\ &=c_1^{2}\cdot1+2c_1c_2\cdot0+c_2^{2}\cdot1\\ &\qquad\class{rsn}{\scriptstyle \text{orthonormal}}\\ &=c_1^{2}+c_2^{2}\\ &\qquad\class{rsn}{\scriptstyle \text{like Pythagoras in 2-D}}\end{aligned}$$
:::

:::

So inside a plane through the origin, lengths are measured exactly as on flat paper with axes along $u$ and $v$.

:::check
$u$, $v$ are orthonormal and $x=3u+4v$. What is $\|x\|$?
(a) 7  (b) 25  (c) 5  (d) 12
:::

:::ans Check
**(c)** $\sqrt{9+16}=5$.
:::

:::check
In check 9, why is the term $2c_1c_2\,u^{T}v$ zero?
(a) $u^{T}v=0$, a right angle  (b) $u^{T}u=1$, unit length  (c) $c_1=c_2$, equal parts  (d) $x$ is the origin
:::

:::ans Check
**(a)** Orthogonal vectors have dot product 0.
:::

### Cut the ball with the plane

The **intersection** $A\cap B$ of two sets is the set of points that are in **both** $A$ and $B$.

![A circle and a square overlap; only the shared region is coloured.](assets/term-cues/intersection.jpg){cue}

:::check
$A=\{1,2,3,4\}$ and $B=\{3,4,5\}$. What is $A\cap B$?
(a) $\{3,4\}$  (b) $\{1,2,5\}$  (c) $\{1,2,3,4,5\}$  (d) $\{5\}$
:::

:::ans Check
**(a)** 3 and 4 are in both sets.
:::

A **disk** of radius $\rho$ is a flat, filled circle: all points of a plane within distance $\rho$ of a centre point. Its **area** is

$$\text{area}=\pi\rho^{2}.\qquad(1)$$

![A flat round disc, filled solid to its rim.](assets/term-cues/disk.jpg){cue}

![A round disc cut into thin wedges that are laid out in a near rectangle beside it.](assets/term-cues/disk-area.jpg){cue}

:::look Where πρ² comes from

:::wdm
$$\begin{aligned}&\text{cut the disk into many thin wedges} &&\text{equal slices}\\ &\text{lay them point up, point down, side by side} &&\text{zig-zag row}\\ &\text{width}\approx\tfrac12(2\pi\rho)=\pi\rho &&\text{half the rim}\\ &\text{height}=\rho &&\text{one wedge side}\\ &\text{area}=\pi\rho\cdot\rho=\pi\rho^{2} &&\text{rectangle}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&\text{cut the disk into many thin wedges}\\ &\qquad\class{rsn}{\scriptstyle \text{equal slices}}\\ &\text{lay them point up, point down, side by side}\\ &\qquad\class{rsn}{\scriptstyle \text{zig-zag row}}\\ &\text{width}\approx\tfrac12(2\pi\rho)=\pi\rho\\ &\qquad\class{rsn}{\scriptstyle \text{half the rim}}\\ &\text{height}=\rho\\ &\qquad\class{rsn}{\scriptstyle \text{one wedge side}}\\ &\text{area}=\pi\rho\cdot\rho=\pi\rho^{2}\\ &\qquad\class{rsn}{\scriptstyle \text{rectangle}}\end{aligned}$$
:::

:::

!!Do not mix up area and length.!! The rim of the disk (the *circumference*) has length $2\pi\rho$; the disk has area $\pi\rho^{2}$. A disk of radius 3 has area $9\pi$, not $6\pi$, and no $\pi^{2}$ appears.

:::check
What is the area of a disk of radius 5?
(a) $10\pi$  (b) $25\pi$  (c) $25\pi^{2}$  (d) $5\pi$
:::

:::ans Check
**(b)** $\pi\cdot5^{2}=25\pi$.
:::

**A plane through the centre.** Let $P$ be a plane through the origin with orthonormal $u$, $v$. A point $x=c_1u+c_2v$ of $P$ is also in the ball $x^{T}x\le r^{2}$ exactly when

$$c_1^{2}+c_2^{2}\le r^{2}.\qquad(2)$$

That is the disk of radius $r$ in the $(c_1,c_2)$ coordinates of the plane. So ==the cut of a ball by a plane through its centre is a disk with the full radius $r$==, the widest cut there is (a *great disk*).

![A sphere sliced by a flat sheet through its centre: the cut face is a disc as wide as the sphere.](assets/teach-centre-slice.jpg)

**A plane that misses the centre.** If the plane is at distance $d$ from the centre ($0<d<r$), the cut is a smaller disk. A point on its rim, the centre of the ball and the centre of the small disk form a right triangle:

$$\rho^{2}+d^{2}=r^{2}\quad\Rightarrow\quad\rho=\sqrt{r^{2}-d^{2}}.\qquad(3)$$

![The same sphere sliced by a sheet near its top: the cut face is a small disc.](assets/teach-off-centre.jpg)

![Side view of a ball of radius r cut by a horizontal plane at height d: the right triangle with legs d and ρ and hypotenuse r.](assets/look-slice-triangle.pdf)

:::check
A ball of radius 10 is cut by a plane at distance 6 from its centre. What is the radius of the cut?
(a) 4  (b) 8  (c) 16  (d) 6
:::

:::ans Check
**(b)** $\sqrt{100-36}=\sqrt{64}=8$.
:::

:::check
A ball of radius 10 is cut by a plane through its centre. What is the radius of the cut?
(a) 5  (b) 8  (c) 10  (d) 20
:::

:::ans Check
**(c)** Through the centre the cut keeps the full radius.
:::

:::check
Why does every two-dimensional subspace cut a ball about $0$ in a disk of the full radius?
(a) it always contains 0  (b) it is always horizontal  (c) it has two vectors  (d) it is always bounded
:::

:::ans Check
**(a)** A subspace holds $0$, the centre, so $d=0$ in equation (3).
:::

:::card Cut a ball by a subspace
1. **Read the radius from $x^{T}x\le r^{2}$.** Take the square root. Example: $x^{T}x\le 36$ gives $r=6$.
2. **Name the subspace by its dimension.** 0: the point $0$; 1: a line through $0$; 2: a plane through $0$. Example: dimension two is a plane through $0$.
3. **A subspace goes through the centre $0$.** So the cut keeps the full radius $r$. Example: a line gives a segment of length $2r=12$.
4. **Use the right measure.** A plane cut is a disk, area $\pi r^{2}$; a cut at distance $d$ has $\rho=\sqrt{r^{2}-d^{2}}$. Example: $r=6$ gives $36\pi$; at $d=4$ it gives $\rho^{2}=20$ and $20\pi$.
:::

:::check
$T=\{x\in\mathbb{R}^{3}\mid x^{T}x\le9\}$ and $L$ is a line through the origin. What is the length of $T\cap L$?
(a) 3  (b) 6  (c) 9  (d) 18
:::

:::ans Check
**(b)** The radius is 3, and the line passes through the centre: from $-3$ to $3$ along it, length 6.
:::

:::check
$T=\{x\in\mathbb{R}^{3}\mid x^{T}x\le9\}$ and $Q$ is the plane $x_3=2$, which is not a subspace. What is the area of $T\cap Q$?
(a) $9\pi$  (b) $5\pi$  (c) $7\pi$  (d) $4\pi$
:::

:::ans Check
**(b)** $r=3$, $d=2$: $\rho^{2}=9-4=5$, area $5\pi$.
:::

:::check
$T=\{x\in\mathbb{R}^{3}\mid x^{T}x\le9\}$ and $W=\{0\}$, the subspace of dimension 0. What is $T\cap W$?
(a) a disk  (b) the point $0$  (c) a segment  (d) empty
:::

:::ans Check
**(b)** The only point of $W$ is $0$, and it is in the ball.
:::

### Practice
:::card Cut a ball by a subspace
1. **Read the radius from $x^{T}x\le r^{2}$.** Example: $x^{T}x\le 36$ gives $r=6$.
2. **Name the subspace by its dimension.** Example: dimension two is a plane through $0$.
3. **A subspace goes through the centre $0$.** Example: a line gives a segment of length $2r$.
4. **Use the right measure.** Example: a plane cut has area $\pi r^{2}$; at distance $d$, $\rho=\sqrt{r^{2}-d^{2}}$.
:::

:::prob Practice 1
Which of these subsets of $\mathbb{R}^{3}$ are subspaces? For each one that is not, name a requirement it breaks.

**a)** The plane of vectors $(b_1,b_2,b_3)$ with $b_1=b_2$.

**b)** The plane of vectors with $b_1=1$.

**c)** The vectors with $b_1b_2b_3=0$.

**d)** All vectors that satisfy $b_1+b_2+b_3=0$.
:::

:::prob Practice 2
A Euclidean ball is $B(x_c,r)=\{x\mid (x-x_c)^{T}(x-x_c)\le r^{2}\}$.

**a)** Give the centre and the radius of $\{x\in\mathbb{R}^{3}\mid (x_1-1)^{2}+x_2^{2}+(x_3+2)^{2}\le 49\}$.

**b)** Is the point $(3,3,0)^{T}$ in this ball? Show the number you compare with 49.

**c)** Is this ball centred at the origin? What does that change for a plane through the origin?
:::

:::prob Practice 3
Let $K=\{x\in\mathbb{R}^{3}\mid x^{T}x\le 100\}$.

**a)** Find the area of $K\cap\{x\mid x_3=0\}$.

**b)** Find the area of $K\cap\{x\mid x_3=8\}$.

**c)** Find the area of $K\cap\{x\mid x_1-x_2=0\}$, and say why it equals a).
:::

:::prob Practice 4
Let $K=\{x\in\mathbb{R}^{3}\mid x^{T}x\le 100\}$ and let $V$ be a subspace of $\mathbb{R}^{3}$.

**a)** If $\dim V=1$, what is $K\cap V$, and what is its length?

**b)** If $\dim V=0$, what is $K\cap V$?

**c)** If $\dim V=3$, what is $K\cap V$, and what is its volume? (The volume of a ball of radius $r$ is $\tfrac43\pi r^{3}$.)
:::


### GATE answer key
:::solution 2026 Q.22 · A
$S_2$ is a plane through the origin; with an orthonormal basis $u,v$ of $S_2$, $x=c_1u+c_2v$ and $x^Tx=c_1^2+c_2^2\le16$: a disk of radius 4, area $16\pi$.

Answer **(A)**.
:::

