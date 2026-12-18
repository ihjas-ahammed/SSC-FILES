# Keep only those who have every one

## Previous-year question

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

## Reading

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

![A terracotta card and a slate-blue card whose matching notches fit together into one long card.](assets/term-cues/natural-join.jpg)

> [check 1]
> $Takes(sid, cid)$ and $Course(cid, dept)$ share one column. On which column does $Takes\bowtie Course$ match rows?
> (a) $sid$ only  (b) $cid$ only  (c) $dept$ only  (d) all three

The **projection** $\pi_{A,B}(r)$ keeps only the listed columns. A relation is a *set* of rows, so if two rows become equal after the other columns are cut away, only one copy stays.

![A tall table with only two of its columns lifted out and kept; the other columns are left behind, faded.](assets/term-cues/projection.jpg)

A **duplicate** is a second copy of a row that is already there. ==Projection removes duplicates.== When you count the rows of a projection, count each different row once.

![Two identical green tokens stacked on top of each other merge into one token.](assets/term-cues/duplicate.jpg)

> [check 2]
> $r(name, city, age)$ holds (Ravi, Pune, 20), (Ravi, Pune, 31), (Mia, Goa, 20). How many rows has $\pi_{name, city}(r)$?
> (a) 1  (b) 2  (c) 3  (d) 6

> [see] Join, then project to pairs
> **Takes**
>
> | $sid$ | $cid$ |
> | --- | --- |
> | S1 | C1 |
> | S1 | C2 |
> | S2 | C3 |
> | S2 | C1 |
> <->
> **Course**
>
> | $cid$ | $dept$ |
> | --- | --- |
> | C1 | Maths |
> | C2 | Physics |
> | C3 | Maths |
> <==>
> $Takes\bowtie Course$ glues on $cid$: (S1, C1, Maths), (S1, C2, Physics), (S2, C3, Maths), (S2, C1, Maths).
>
> $\pi_{sid,dept}$ of it: (S1, Maths), (S1, Physics), (S2, Maths). The pair (S2, Maths) came twice (from C3 and C1) and is kept **once**. So: 3 rows, one row per (student, department) pair.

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

> [check 3]
> In these tables, how many rows has $Visit\bowtie Ward$?
> (a) 4  (b) 3  (c) 7  (d) 12

> [check 4]
> In these tables, which pair is a row of $\pi_{pid,floor}(Visit\bowtie Ward)$?
> (a) (P2, First)  (b) (P3, First)  (c) (P1, First)  (d) (W1, Ground)

> [check 5]
> In these tables, how many rows has $\pi_{pid,floor}(Visit\bowtie Ward)$?
> (a) 2  (b) 4  (c) 3  (d) 5

> [check 6]
> In these tables, how many rows has $\pi_{floor}(Ward)$?
> (a) 1  (b) 2  (c) 3  (d) 4

### Division answers a "for all" question

Some questions say **every** or **all**: "the students who take *every* Maths course", "the customers who have an account at *all* branches in Brooklyn". Such a **"for all" query** is answered with the **division** operation $\div$ (Silberschatz: division is "suited to queries that include the phrase *for all*").

![A small figure in front of four shelves, with one gold token on every one of the four shelves.](assets/term-cues/for-all-query.jpg)

> [check 7]
> Which question is a "for all" question?
> (a) students who take some Maths course  (b) students who take every Maths course  (c) students who take no Maths course  (d) students who take one Maths course

**Set-up.** Let $r$ be a relation on the schema $R$ and $s$ a relation on the schema $S$, where every attribute of $S$ is also in $R$ ($S\subseteq R$). Write $R-S$ for the attributes of $R$ that are **not** in $S$.

- The relation $s$ is the **divisor**: the list of required values, the full checklist.
- The result $r\div s$ is the **quotient**: a relation on the schema $R-S$.

![A row of four empty slots: the checklist of required values.](assets/term-cues/divisor.jpg)

![One small figure on a pedestal: the result that is left after the test.](assets/term-cues/quotient.jpg)

> [check 8]
> $r$ has the schema $(student, club)$ and $s$ has the schema $(club)$. What is the schema of $r\div s$?
> (a) $(club)$  (b) $(student, club)$  (c) $(student)$  (d) $(club, student)$

**Definition (Silberschatz).** A tuple $t$ is in $r\div s$ if and only if both conditions hold:

1. $t$ is in $\pi_{R-S}(r)$ (it occurs in $r$ at all);
2. for **every** tuple $t_s$ in $s$, there is a tuple $t_r$ in $r$ with $t_r[S]=t_s[S]$ and $t_r[R-S]=t$.

In words: ==$t$ appears in $r$ together with every row of $s$.== So **division** keeps the values of $R-S$ that are paired with the whole divisor.

![A tray of tokens poured through a stencil of four slots; only the one figure whose tokens fill every slot comes out.](assets/term-cues/division.jpg)

![Four shelves with one figure who has placed a token on every shelf and another figure who has tokens on only two shelves.](assets/teach-every-shelf.jpg)

> [look] The definition on a five-row r
> $$\begin{aligned}&r=\{(\text{Ann},\text{Chess}),(\text{Ann},\text{Music}),(\text{Ben},\text{Chess}),(\text{Ann},\text{Art}),(\text{Ben},\text{Art})\} &&\text{given}\\ &s=\{\text{Chess},\text{Music}\} &&\text{divisor}\\ &\pi_{student}(r)=\{\text{Ann},\text{Ben}\} &&\text{condition 1}\\ &\text{Ann: Chess }\checkmark,\ \text{Music }\checkmark &&\text{condition 2 holds}\\ &\text{Ben: Chess }\checkmark,\ \text{Music missing} &&\text{condition 2 fails}\\ &r\div s=\{(\text{Ann})\} &&\text{one tuple}\end{aligned}$$

Two facts follow from the definition, and both are tested often:

- **Extra values do not hurt.** Ann is also in the Art club, and Art is not in $s$. That does not stop Ann: the test only asks that every value of $s$ is present.
- **Duplicates do not count twice.** If Ann's (Ann, Chess) pair came from two different rows before a projection, it is still one pair.

> [card] Divide r by s with a checklist
> 1. **Write the checklist.** List the values in the divisor $s$. Example: $s=\{\text{Chess},\text{Music}\}$.
> 2. **List the candidates.** List the different values of $R-S$ in $r$. Example: Ann, Ben.
> 3. **Tick each candidate's values.** For each candidate, mark which checklist values it is paired with in $r$. Example: Ann ✓✓, Ben ✓✗.
> 4. **Keep full rows of ticks.** The quotient holds the candidates with a tick for every checklist value; count them for the number of tuples. Example: $\{\text{Ann}\}$, 1 tuple.

![A checklist board: the first column has a tick in all four boxes, the second column has two ticks and two empty boxes.](assets/teach-checklist.jpg)

> [see] A full checklist grid
> $r=\pi_{sid,dept}(Takes\bowtie Course)$ for some students, and $s=\pi_{dept}(Course)=\{\text{Maths},\text{Physics},\text{Chemistry}\}$.
>
> | candidate | Maths | Physics | Chemistry | in $r\div s$? |
> | --- | --- | --- | --- | --- |
> | S1 | ✓ | ✓ | ✓ | yes |
> | S2 | ✓ | ✗ | ✓ | no |
> | S3 | ✓ | ✓ | ✓ | yes |
> | S4 | ✗ | ✓ | ✗ | no |
>
> Two candidates have a full row of ticks, so $r\div s$ has **2** tuples: (S1) and (S3).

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

> [check 9]
> In these relations, what are the candidates for $Plays\div Need$?
> (a) Chess, Carrom, Tennis  (b) Arun and Bina only  (c) Arun, Bina, Chitra  (d) Chess and Tennis only

> [check 10]
> In these relations, does Arun pass the test for $Plays\div Need$?
> (a) yes, Chess and Tennis  (b) no, he also plays Carrom  (c) no, he plays three games  (d) yes, he plays the most

> [check 11]
> In these relations, how many tuples has $Plays\div Need$?
> (a) 0  (b) 1  (c) 2  (d) 3

> [check 12]
> In these relations, the row (Carrom) is added to $Need$. How many tuples has $Plays\div Need$ now?
> (a) 0  (b) 1  (c) 2  (d) 3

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

> [check 13]
> In these tables, what is the checklist $\pi_{town}(Acct)$?
> (a) Aluva and Kakkanad only  (b) A1, A2, A3, A4  (c) Mini and Nikhil only  (d) Aluva, Kakkanad, Edappally

> [check 14]
> In these tables, which towns does Nikhil reach in $\pi_{town,cust}(Acct\bowtie Holder)$?
> (a) Aluva and Kakkanad  (b) Aluva and Edappally  (c) Kakkanad and Edappally  (d) all three towns

> [check 15]
> In these tables, how many tuples has $\pi_{town,cust}(Acct\bowtie Holder)\div\pi_{town}(Acct)$?
> (a) 0  (b) 1  (c) 2  (d) 3

> [check 16]
> In these tables, the row (A5, Vyttila) is added to $Acct$ and nobody holds A5. How many tuples has the same quotient now?
> (a) 1  (b) 2  (c) 0  (d) 3

#### Check answers · Pairs from a join, then a projection

1. **(b)** The only shared column is $cid$.
2. **(b)** (Ravi, Pune) twice becomes one row; (Mia, Goa) is the other.
3. **(a)** Each of the 4 $Visit$ rows finds exactly one $Ward$ row with its $wid$.
4. **(b)** P3 visits W2, which is on the First floor.
5. **(c)** The join gives (P1, Ground) twice (from W1 and W3), (P2, Ground) and (P3, First); the repeated pair is kept once, so 3 rows.
6. **(b)** Ground and First; Ground twice is kept once.

### Division from the basic operations

Division is not a basic operation: Silberschatz writes it with projection, Cartesian product and set difference. Seeing why helps to trust the checklist.

The **Cartesian product** $r\times s$ glues **every** row of $r$ to **every** row of $s$. If $r$ has $m$ rows and $s$ has $n$ rows, $r\times s$ has $mn$ rows.

![Three green tokens on the left and three orange tokens on top, with every one of the nine meeting points marked.](assets/term-cues/cartesian-product.jpg)

> [check 17]
> $c$ holds 3 candidates and $s$ holds 4 checklist values. How many rows has $c\times s$?
> (a) 7  (b) 12  (c) 3  (d) 4

The **set difference** $r-s$ keeps the rows of $r$ that are **not** in $s$ (both on the same schema).

![A large orange circle with a smaller circle bitten out of it, leaving a crescent.](assets/term-cues/set-difference.jpg)

> [check 18]
> $p=\{(1),(2),(3),(4)\}$ and $q=\{(2),(4),(6)\}$. What is $p-q$?
> (a) $\{(2),(4)\}$  (b) $\{(6)\}$  (c) $\{(1),(3),(6)\}$  (d) $\{(1),(3)\}$

**The formula.** With $c=\pi_{R-S}(r)$ (the candidates):

$$r\div s=c-\pi_{R-S}\bigl((c\times s)-r\bigr). \tag{1}$$

Read it from the inside:

> [look] Formula (1) one operation at a time
> $$\begin{aligned}&c=\pi_{R-S}(r) &&\text{all candidates}\\ &c\times s &&\text{every pair that should exist}\\ &(c\times s)-r &&\text{pairs that are missing}\\ &\pi_{R-S}\bigl((c\times s)-r\bigr) &&\text{candidates with a gap}\\ &c-\pi_{R-S}\bigl((c\times s)-r\bigr) &&\text{candidates with no gap}\end{aligned}$$

So the formula is the checklist again: $c\times s$ is the full grid of ticks that *should* be there, subtracting $r$ leaves the empty boxes, and a candidate with an empty box is removed.

> [see] Formula (1) on the clubs of the Just look box
> $c=\{\text{Ann},\text{Ben}\}$, $s=\{\text{Chess},\text{Music}\}$.
> <->
> $c\times s$: (Ann, Chess), (Ann, Music), (Ben, Chess), (Ben, Music).
>
> $(c\times s)-r$: (Ben, Music) only.
> <->
> Candidates with a gap: $\{\text{Ben}\}$. Result: $\{\text{Ann},\text{Ben}\}-\{\text{Ben}\}=\{\text{Ann}\}$, as before.

Use this pair of relations for checks 19–22: $r(emp, skill)$ holds (Uma, SQL), (Uma, Python), (Vik, SQL), (Wes, Python), (Wes, SQL), (Wes, Excel), and $s(skill)$ holds SQL and Python.

> [check 19]
> For this $r$ and $s$, how many rows has $c\times s$, where $c=\pi_{emp}(r)$?
> (a) 3  (b) 5  (c) 6  (d) 9

> [check 20]
> For this $r$ and $s$, which row is in $(c\times s)-r$?
> (a) (Uma, SQL)  (b) (Vik, Python)  (c) (Wes, Excel)  (d) (Wes, SQL)

> [check 21]
> For this $r$ and $s$, what is $r\div s$?
> (a) $\{(\text{Uma}),(\text{Wes})\}$  (b) $\{(\text{Wes})\}$  (c) $\{(\text{Uma}),(\text{Vik})\}$  (d) $\{(\text{Vik})\}$

> [check 22]
> For this $r$ and $s$, Wes also has Excel, which is not in $s$. What does that do to Wes?
> (a) it removes him at once  (b) it makes him count twice  (c) nothing, he still passes  (d) it adds Excel to $s$

#### Check answers · Division answers a "for all" question

7. **(b)** "Every" asks for all members of a set.
8. **(c)** $R-S$ removes $club$ and leaves $student$.
9. **(c)** The candidates are the players: Arun, Bina, Chitra.
10. **(a)** Arun plays Chess and Tennis; extra games do not matter.
11. **(c)** Arun and Bina have both; Chitra has neither.
12. **(b)** Only Arun has Chess, Tennis and Carrom.
13. **(d)** The towns of all accounts, Aluva once.
14. **(a)** A3 is in Aluva and A2 in Kakkanad.
15. **(b)** Mini reaches all three towns (A1, A2, A4); Nikhil misses Edappally.
16. **(c)** Vyttila joins the checklist, and nobody reaches it.

## Practice

> [card] Divide r by s with a checklist
> 1. **Write the checklist.** The values of $s$. Example: $\{\text{Chess},\text{Music}\}$.
> 2. **List the candidates.** The different values of $R-S$ in $r$. Example: Ann, Ben.
> 3. **Tick each candidate's values.** Mark the checklist values it is paired with. Example: Ann ✓✓, Ben ✓✗.
> 4. **Keep full rows of ticks.** Count them for the number of tuples. Example: 1 tuple.

1. A bank has $branch(branch\text{-}name, branch\text{-}city)$ with rows (Brighton, Brooklyn), (Downtown, Brooklyn), (Perryridge, Horseneck), and the pairs $\pi_{customer\text{-}name,\,branch\text{-}name}(depositor\bowtie account)$: (Hayes, Perryridge), (Johnson, Downtown), (Johnson, Brighton), (Jones, Brighton), (Lindsay, Redwood).
   a) Compute $r_1=\pi_{branch\text{-}name}(\sigma_{branch\text{-}city=\text{“Brooklyn”}}(branch))$.
   b) Find the customers who have an account at **all** branches in Brooklyn, with a checklist grid.
   c) How many tuples does the quotient have?
2. $Supplies(sno, pno)$ holds (S1, P1), (S1, P2), (S1, P3), (S2, P1), (S2, P3), (S3, P2). $Part(pno, colour)$ holds (P1, red), (P2, blue), (P3, red).
   a) Compute the divisor $\pi_{pno}(\sigma_{colour=\text{“red”}}(Part))$.
   b) Find $Supplies\div\pi_{pno}(\sigma_{colour=\text{“red”}}(Part))$.
   c) Find $Supplies\div\pi_{pno}(Part)$ and say in words what it means.
3. $r(emp, skill)$ holds (Ira, C), (Ira, Java), (Jo, C), (Kay, Java), (Kay, C), (Kay, Go), and $s(skill)$ holds C and Java.
   a) Compute $c=\pi_{emp}(r)$ and $c\times s$.
   b) Compute $(c\times s)-r$.
   c) Use formula (1) to find $r\div s$, and check it with a checklist grid.
4. $Exam(student, paper)$ holds (Asha, P1), (Asha, P2), (Binu, P1), (Binu, P2), (Binu, P3), (Charu, P2), (Charu, P3). $Paper(paper, term)$ holds (P1, odd), (P2, even), (P3, odd).
   a) How many tuples has $Exam\div\pi_{paper}(Paper)$?
   b) How many tuples has $Exam\div\pi_{paper}(\sigma_{term=\text{“odd”}}(Paper))$?
   c) A row (P4, even) is added to $Paper$, and no one has taken P4. Give the new answers to a) and b).

#### Check answers · Division from the basic operations

17. **(b)** $3\times4=12$ pairs.
18. **(d)** 1 and 3 are in $p$ but not in $q$.
19. **(c)** 3 employees times 2 skills.
20. **(b)** Vik has SQL but not Python, so (Vik, Python) is missing.
21. **(a)** Uma and Wes have both SQL and Python; Vik misses Python.
22. **(c)** Only the values of $s$ are tested; Excel is ignored.
