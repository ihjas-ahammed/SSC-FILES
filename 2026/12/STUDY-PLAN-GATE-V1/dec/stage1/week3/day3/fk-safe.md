# Every reference must land on a real row

## Previous-year question

Consider two relations $r$ and $s$ defined on the relational schemas $R(A,B)$ and $S(E,C)$, respectively. $A$ is the primary key of $R$ and $E$ is a foreign key of $S$ referencing $A$ in $R$.

Which of the following operations will **NEVER** violate the foreign key constraint?

- (A) Inserting records into relation $r$
- (B) Deleting records from relation $s$
- (C) Deleting records from relation $r$
- (D) Inserting records into relation $s$

## Reading

### Tables, rows and the primary key

A **relation** is a table whose rows are all different. Each row is a **tuple**, and each column is an **attribute** with a name. A *record* is another name for a tuple.

The notation has two letters for one table, and they mean different things:

| notation | read as | what it names | example |
| --- | --- | --- | --- |
| $R(A,B)$ | relation schema $R$ | the list of column names | $Dept(dno, dname)$ |
| $r$ | relation $r$ on $R$ | the rows that are in the table now | the 3 rows of $Dept$ below |
| $t[A]$ | $t$ on $A$ | the value of row $t$ in column $A$ | $t[dno]=\text{D2}$ |

So $R$ (capital) is the *shape* of the table, and $r$ (small) is its *contents*. An insertion or a deletion changes $r$; it never changes $R$.

> [check 1]
> A relation $r$ is on the schema $R(P,Q,W)$. A user deletes two rows from $r$. What changes?
> (a) the rows of $r$ only  (b) the columns of $R$ only  (c) both $r$ and $R$  (d) neither $r$ nor $R$

A **primary key** is an attribute (or a set of attributes) that the designer chooses to tell the rows apart: ==no two rows of the relation have the same primary-key value.== A schema shows the primary key underlined, as in $Dept(\underline{dno}, dname)$. A value of the primary key therefore picks out **exactly one row**.

![A single gold key in front of one slate-blue filing drawer: one key value picks out exactly one drawer.](assets/term-cues/primary-key.jpg)

> [check 2]
> In $Room(\underline{rno}, floor)$ the primary key is $rno$. How many rows of $Room$ can have $rno=\text{R7}$?
> (a) none at all  (b) at most one  (c) exactly two  (d) any number

> [see] One table and its primary key
> | $\underline{dno}$ | $dname$ |
> | --- | --- |
> | D1 | Sales |
> | D2 | Stores |
> | D3 | Accounts |
> <->
> **Insert (D4, Audit).** D4 is new, so the rows still differ on $dno$: allowed.
>
> **Insert (D2, Audit).** D2 is already used: two rows would share the key value D2, so the system rejects it. This breaks the *primary-key* rule, not any rule about other tables.

> [check 3]
> $Bus(\underline{bno}, route)$ holds (B1, North) and (B2, South). Which insertion breaks the primary-key rule?
> (a) (B3, North)  (b) (B1, East)  (c) (B4, South)  (d) (B5, West)

> [check 4]
> $Bus(\underline{bno}, route)$ holds (B1, North) and (B2, South). Can deleting the row (B2, South) break the primary-key rule?
> (a) yes, B2 is lost  (b) no, rows only decrease  (c) yes, routes repeat  (d) only if B2 repeats

### A foreign key points at a primary key

Tables refer to each other. In a company, each employee works in a department, so the $Emp$ table stores the department number of each employee:

$$Emp(\underline{eid},\ ename,\ dno)\qquad Dept(\underline{dno},\ dname)$$

A **schema diagram** draws each relation as a box with its attributes, the primary key above a line, and an arrow from a foreign-key column to the primary key it refers to:

![Schema diagram: the box Emp lists eid (primary key, above the line), ename and dno; the box Dept lists dno (primary key) and dname; an arrow goes from Emp.dno to Dept.dno.](assets/setup-fk-arrow.png)

The column $dno$ of $Emp$ holds values of the primary key of $Dept$. Such a column is a **foreign key**: ==a set of attributes in one relation whose values must appear as primary-key values in another relation.== Each foreign-key value is a *reference* to one row of the other table.

![A small card with a green arrow that leaves the card and points into a drawer that holds the same gold tag.](assets/term-cues/foreign-key.jpg)

> [check 5]
> $Book(\underline{bid}, title, pid)$ and $Publisher(\underline{pid}, pname)$; $pid$ in $Book$ is a foreign key. What must every $pid$ value in $Book$ be?
> (a) a $pid$ value in $Publisher$  (b) a $bid$ value in $Book$  (c) different in every $Book$ row  (d) a $pname$ value in $Publisher$

The two relations have names that say **which side** they are on:

- The **referencing relation** is the one that **holds the foreign key**. Its rows point. ($Emp$ in the example.)
- The **referenced relation** is the one whose **primary key is pointed at**. Its rows are the targets. ($Dept$ in the example.)

![Three small cards, each sending one green arrow to the right: the relation that points.](assets/term-cues/referencing-relation.jpg)

![A tall cabinet of drawers receiving three green arrows from the left: the relation that is pointed at.](assets/term-cues/referenced-relation.jpg)

!!Read the side from the foreign key.!! Find the relation that *contains* the foreign-key column: that one is the referencing relation. The usual mistake is to call the table with the primary key "the one that references".

> [check 6]
> $Order(\underline{oid}, cid, amount)$ and $Customer(\underline{cid}, city)$; $cid$ in $Order$ is a foreign key. Which relation is the referencing relation?
> (a) $Order$, it holds $cid$  (b) $Customer$, it holds $cid$  (c) both, they share $cid$  (d) neither, $cid$ is a key

> [check 7]
> For the same $Order$ and $Customer$, which relation is the referenced relation?
> (a) $Order$, it points out  (b) $Customer$, it is pointed at  (c) both, they share $cid$  (d) neither, nothing points

**The rule.** Silberschatz states the rule like this: for every row $t_2$ of the referencing relation $r_2$ there must be a row $t_1$ of the referenced relation $r_1$ with $t_1[K]=t_2[\alpha]$, where $K$ is the primary key of $r_1$ and $\alpha$ is the foreign key. This requirement is the **referential-integrity constraint** (the *foreign-key constraint*): ==every reference lands on a row that exists.==

![Three green arrows from three cards, every arrow ending inside one of three drawers; no arrow points at empty space.](assets/term-cues/referential-integrity.jpg)

The rule is easiest to test as a statement about two **sets of values**. Write $\Pi_{\alpha}(r_2)$ for the set of foreign-key values that appear in $r_2$, and $\Pi_{K}(r_1)$ for the set of primary-key values in $r_1$ (the sign $\Pi$, "pi", keeps one column and drops repeated values). The sign $\subseteq$ means "is a subset of": every member of the left set is also in the right set.

> [look] The constraint as a subset test
> $$\begin{aligned}&\text{each }t_2\in r_2\text{ has a }t_1\in r_1\text{ with }t_1[K]=t_2[\alpha] &&\text{the rule}\\ &\text{each value }t_2[\alpha]\text{ is some value }t_1[K] &&\text{read it on values}\\ &\text{each member of }\Pi_{\alpha}(r_2)\text{ is in }\Pi_{K}(r_1) &&\text{collect the values}\\ &\Pi_{\alpha}(r_2)\subseteq\Pi_{K}(r_1) &&\text{definition of }\subseteq\end{aligned}$$

A row of the referencing relation whose foreign-key value matches **no** row of the referenced relation is a **dangling tuple**: its arrow points at nothing. The constraint forbids it.

![A card whose green arrow ends in empty air beside a gap where a drawer is missing.](assets/term-cues/dangling-tuple.jpg)

!!Only one direction is required.!! A row of the *referenced* relation that nobody points at is allowed: a new department with no employees yet is normal. Silberschatz gives the same case: a branch that has no accounts yet is fine, but an account at a branch that does not exist is not.

> [see] Is the constraint true now?
> **Emp** (referencing; $dno$ is the foreign key)
>
> | $\underline{eid}$ | $ename$ | $dno$ |
> | --- | --- | --- |
> | E1 | Asha | D1 |
> | E2 | Biju | D3 |
> | E3 | Chen | D1 |
> <->
> **Dept** (referenced; $dno$ is the primary key)
>
> | $\underline{dno}$ | $dname$ |
> | --- | --- |
> | D1 | Sales |
> | D2 | Stores |
> | D3 | Accounts |
> <==>
> Foreign-key values: $\{\text{D1},\text{D3}\}$. Primary-key values: $\{\text{D1},\text{D2},\text{D3}\}$. Since $\{\text{D1},\text{D3}\}\subseteq\{\text{D1},\text{D2},\text{D3}\}$, the constraint holds. D2 has no employee: that is allowed.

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

> [check 8]
> In these tables, which department number does no employee refer to?
> (a) D1  (b) D2  (c) D3  (d) every one is used

> [check 9]
> In these tables, the row (E4, Devi, D9) is added to $Emp$. What is the row (E4, Devi, D9) then?
> (a) a dangling tuple  (b) a primary-key clash  (c) an allowed new row  (d) a referenced row

> [check 10]
> In these tables, which change would leave a dangling tuple in $Emp$?
> (a) removing the D2 row  (b) removing the D3 row  (c) adding row (D4, Audit)  (d) removing employee E2

> [check 11]
> $Ticket(\underline{tno}, sno)$ has $sno$ values $\{\text{S1},\text{S2}\}$, and $Show(\underline{sno}, title)$ has $sno$ values $\{\text{S1},\text{S2},\text{S5}\}$. Does the foreign-key constraint hold?
> (a) yes, $\{S1,S2\}\subseteq\{S1,S2,S5\}$  (b) no, S5 has no ticket at all  (c) no, the two sets differ in size  (d) yes, but only because S5 is new

> [check 12]
> Which statement is the foreign-key constraint of $Ticket$ (column $sno$) on $Show$?
> (a) $\Pi_{sno}(Ticket)\subseteq\Pi_{sno}(Show)$  (b) $\Pi_{sno}(Show)\subseteq\Pi_{sno}(Ticket)$  (c) $\Pi_{sno}(Ticket)=\Pi_{sno}(Show)$  (d) $\Pi_{tno}(Ticket)\subseteq\Pi_{sno}(Show)$

#### Check answers · Tables, rows and the primary key

1. **(a)** A deletion changes the contents $r$; the schema $R$ (the column names) stays.
2. **(b)** Primary-key values are different in every row, so R7 occurs at most once.
3. **(b)** B1 is already used; a second row with B1 breaks the primary-key rule.
4. **(b)** Removing a row cannot make two remaining rows share a key value.

### Which changes can break the rule

A database changes by **insertion** (a new row is added to one relation) and by **deletion** (a row is removed from one relation). Each change touches only one relation.

![A hand placing one new card into a row of cards; its arrow points to an existing drawer.](assets/term-cues/insertion.jpg)

![A hand pulling one drawer out of a cabinet while two arrows from cards still aim at the empty slot.](assets/term-cues/deletion.jpg)

> [check 13]
> A row is inserted into $Emp$. Which relation's contents change?
> (a) only $Emp$  (b) only $Dept$  (c) both $Emp$ and $Dept$  (d) neither of the two

The constraint is the subset test $\Pi_{\alpha}(r_2)\subseteq\Pi_{K}(r_1)$: **left set** = the foreign-key values used by the referencing relation $r_2$, **right set** = the primary-key values of the referenced relation $r_1$. So we only ask: does the change make the left set bigger, or the right set smaller?

> [look] Which set changes can break A ⊆ B
> $$\begin{aligned}&A\subseteq B &&\text{given}\\ &A'\subseteq A\ \Rightarrow\ A'\subseteq B &&\text{left set shrinks: safe}\\ &B\subseteq B'\ \Rightarrow\ A\subseteq B' &&\text{right set grows: safe}\\ &A\cup\{x\},\ x\notin B &&\text{left set grows: can break}\\ &B-\{y\},\ y\in A &&\text{right set shrinks: can break}\end{aligned}$$

Now match each change to a set:

- **Insert into the referencing relation** $r_2$: a new foreign-key value can join the left set. If that value is not a primary key of $r_1$, the new row dangles. ==Can break.== Silberschatz: the system must check that $t_2[\alpha]\in\Pi_K(r_1)$.
- **Delete from the referencing relation** $r_2$: the left set can only lose values. ==Never breaks.==
- **Insert into the referenced relation** $r_1$: the right set can only gain values. ==Never breaks the foreign-key rule.== (It can break the primary-key rule of $r_1$, which is a different constraint.)
- **Delete from the referenced relation** $r_1$: a primary-key value can leave the right set while rows of $r_2$ still use it. ==Can break.== Silberschatz: the system must find the rows $\sigma_{\alpha=t_1[K]}(r_2)$ that point at the deleted row; if there are any, it rejects the delete or deletes them too.

![Three address cards point at three houses and an extra house has no arrow; then a hand lifts the middle house away and the middle card's arrow points at empty ground.](assets/teach-remove-target.jpg)

The last case has a fix that a designer can switch on. With **on delete cascade**, the system does not reject the delete: it also deletes every row that pointed at the deleted row (and the rows that pointed at those, and so on). This is a **cascading delete**. It is the *repair* of a violation; the delete itself would have broken the constraint.

![A row of dominoes: one drawer is removed and the two cards that pointed to it tip over and fall with it.](assets/term-cues/cascade.jpg)

> [card] Four changes and the foreign-key rule ($r_2$ references $r_1$)
> 1. **Insert into $r_2$ (the one that points): can break.** Example: add (E4, Devi, D9) to $Emp$ when $Dept$ has no D9.
> 2. **Delete from $r_2$: never breaks.** Example: remove employee E2; fewer arrows cannot point at nothing.
> 3. **Insert into $r_1$ (the one pointed at): never breaks.** Example: add (D4, Audit) to $Dept$; a new target hurts no arrow.
> 4. **Delete from $r_1$: can break.** Example: remove D1 while E1 and E3 still point at it; reject it, or cascade the delete to E1 and E3.

> [see] Four changes on the same two tables
> | change | set that moves | foreign-key rule |
> | --- | --- | --- |
> | insert (E5, Esha, D2) into $Emp$ | left set gains D2 (D2 exists) | holds |
> | insert (E6, Farid, D8) into $Emp$ | left set gains D8 (no D8) | **broken** |
> | delete (E2, Biju, D3) from $Emp$ | left set loses D3 | holds |
> | insert (D7, Legal) into $Dept$ | right set gains D7 | holds |
> | delete (D2, Stores) from $Dept$ | right set loses D2 (no one uses it) | holds this time |
> | delete (D1, Sales) from $Dept$ | right set loses D1 (E1, E3 use it) | **broken** |

!!"Never" and "this time" are different.!! Deleting D2 above was harmless only because no employee used D2 *in these rows*. A change type **never** breaks the rule only if it is harmless for *every* possible contents of the tables. One example where it breaks is enough to say "not never".

> [check 14]
> $Loan(\underline{lno}, bno)$ references $Branch(\underline{bno}, city)$ through $bno$. The rows of $Loan$ use B1 and B2. The row (B8, Kochi) is inserted into $Branch$, and B8 is new. Can a $Loan$ row dangle because of this?
> (a) yes, if a loan uses B8  (b) no, targets only increase  (c) yes, every loan must move  (d) no, but $Branch$ is broken

> [check 15]
> For the same $Loan$ and $Branch$, which change must the system check against the other table?
> (a) deleting a row from $Loan$  (b) inserting a row into $Branch$  (c) deleting a row from $Branch$  (d) reading rows of $Branch$

> [check 16]
> For the same $Loan$ and $Branch$, a new row (B9, Kochi) is inserted into $Branch$ when B9 is already there. What does it break?
> (a) the foreign-key rule  (b) the primary-key rule  (c) both of the rules  (d) neither of the rules

> [check 17]
> $Mark(\underline{sid}, \underline{cid}, grade)$ has the foreign key $cid$ referencing $Course(\underline{cid}, title)$. Course C4 has no marks yet. Can deleting the C4 row from $Course$ break the rule now?
> (a) yes, C4 is a key  (b) no, nobody points at C4  (c) yes, deletes always break  (d) no, $Course$ never changes

> [check 18]
> For the same $Mark$ and $Course$, does "deleting from $Course$" **never** break the rule, for all possible contents?
> (a) yes, it never breaks  (b) no, a used course breaks it  (c) yes, if C4 stays empty  (d) no, inserts break it too

> [check 19]
> With **on delete cascade** on $Mark.cid$, course C2 is deleted and three $Mark$ rows have $cid=\text{C2}$. What happens to those three rows?
> (a) they stay and dangle  (b) they are deleted too  (c) the delete is rejected  (d) their $cid$ becomes C1

> [check 20]
> In one relation $Staff(\underline{sid}, boss)$, $boss$ is a foreign key referencing $sid$ of the same relation. Which change can break the rule?
> (a) deleting a staff row  (b) reading the boss column  (c) sorting the staff rows  (d) renaming the relation

#### Check answers · A foreign key points at a primary key

5. **(a)** A foreign-key value must be a primary-key value of the referenced relation.
6. **(a)** The referencing relation holds the foreign key: $Order$.
7. **(b)** The relation whose primary key is pointed at is $Customer$.
8. **(b)** The employees use D1 and D3 only.
9. **(a)** D9 matches no $Dept$ row, so the new row dangles.
10. **(b)** E2 refers to D3; removing D3 leaves E2 pointing at nothing.
11. **(a)** Every used value S1, S2 is a show number; S5 without tickets is allowed.
12. **(a)** The values used by the referencing $Ticket$ must be among the keys of $Show$.

## Practice

> [card] Four changes and the foreign-key rule ($r_2$ references $r_1$)
> 1. **Insert into $r_2$ (the one that points): can break.** Example: a new row with a foreign-key value that is not a key of $r_1$.
> 2. **Delete from $r_2$: never breaks.** Example: fewer arrows cannot point at nothing.
> 3. **Insert into $r_1$ (the one pointed at): never breaks.** Example: a new target hurts no arrow.
> 4. **Delete from $r_1$: can break.** Example: a row that is still pointed at; reject, or cascade.

1. A bank has $branch(\underline{branch\text{-}name}, branch\text{-}city, assets)$ and $account(\underline{account\text{-}number}, branch\text{-}name, balance)$. In $account$, $branch\text{-}name$ is a foreign key referencing $branch$.
   a) Name the referencing relation and the referenced relation.
   b) Write the constraint as a subset of two projections.
   c) For each change, say whether the system **must check the other relation**: insert into $account$; delete from $account$; insert into $branch$; delete from $branch$.
2. $Course(\underline{cid}, title)$ holds (C1, Algebra), (C2, Biology), (C3, Chemistry). $Enrol(\underline{sid}, \underline{cid})$ holds (S1, C1), (S2, C1), (S2, C3). $Enrol.cid$ references $Course$.
   a) Insert (S3, C2) into $Enrol$: allowed or rejected?
   b) Insert (S3, C5) into $Enrol$: allowed or rejected?
   c) Delete (C2, Biology) from $Course$: allowed or rejected?
   d) Delete (C1, Algebra) from $Course$ with no cascade: allowed or rejected? Name the rows that block it.
3. $Staff(\underline{sid}, name, boss)$ holds (T1, Ravi, T1), (T2, Sara, T1), (T3, Tom, T2). The column $boss$ is a foreign key that references $sid$ in the **same** relation.
   a) Which relation is the referencing one, and which is the referenced one?
   b) Can inserting a row into $Staff$ break the rule? Give one row that would.
   c) Can deleting a row from $Staff$ break the rule? Give one row whose deletion would, and one whose deletion would not.
4. $Dept(\underline{dno})$ holds D1, D2. $Emp(\underline{eid}, dno)$ holds (E1, D1), (E2, D1), (E3, D2), with $Emp.dno$ referencing $Dept$ **on delete cascade**. $Leave(\underline{lid}, eid)$ holds (L1, E1), (L2, E3), (L3, E2), with $Leave.eid$ referencing $Emp$ **on delete cascade**.
   a) D1 is deleted from $Dept$. Which $Emp$ rows are deleted?
   b) Which $Leave$ rows are deleted as a result?
   c) Which rows are left in the three relations?

#### Check answers · Which changes can break the rule

13. **(a)** An insertion changes only the relation it is made on.
14. **(b)** An insertion into the referenced relation only adds a primary-key value; the loans still point at B1 and B2, which are still there.
15. **(c)** A deleted branch may still be used by loans.
16. **(b)** Two rows with B9 break the primary key of $Branch$; no reference is lost.
17. **(b)** No $Mark$ row uses C4, so its deletion leaves no dangling row.
18. **(b)** If any mark uses the deleted course, that mark dangles, so this change is not safe for all contents.
19. **(b)** Cascade deletes the rows that point at the deleted row.
20. **(a)** Here one relation is both referencing and referenced; deleting a staff row that is someone's boss leaves a dangling $boss$ value.
