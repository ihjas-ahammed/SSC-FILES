# Join, filter, then join again

## Previous-year question

Consider the given relations $X$, $Y$ and $Z$. The relation $X$ has three columns $P$, $Q$ and $R$. The relation $Y$ has three columns $P$, $Q$ and $S$. The relation $Z$ has two columns $P$ and $T$.

**X**

| $P$ | $Q$ | $R$ |
| --- | --- | --- |
| P1 | Q1 | R1 |
| P2 | Q2 | R2 |
| P3 | Q3 | R2 |

**Y**

| $P$ | $Q$ | $S$ |
| --- | --- | --- |
| P1 | Q1 | 2 |
| P1 | Q2 | 5 |
| P2 | Q1 | 6 |
| P3 | Q3 | 1 |

**Z**

| $P$ | $T$ |
| --- | --- |
| P1 | T1 |
| P3 | T2 |
| P4 | T3 |
| P4 | NULL |

Consider the relational algebra expression

$$\prod\nolimits_{PRS}\Big[\big(\sigma_{(Q=Q3\,\vee\,R=R2)}[X\bowtie Y]\big)\bowtie\big(\sigma_{(S>1)}[Y\bowtie Z]\big)\Big]$$

where $\bowtie$ denotes natural join operation.

Which of the following options is the correct output for the given expression?

- (A) Two rows (P1, R1, 2) and (P1, R1, 5)
- (B) Three rows (P1, R1, 2), (P1, R1, 5) and (P2, R2, 6)
- (C) One row (P1, R1, 2)
- (D) Zero rows

## Reading

### Pick the rows, keep the columns

A **relation** is a table. Each row is a **tuple**, and each column is an **attribute**. The **schema** of a relation is its name and the list of its attribute names, for example $Cust(cid, name, city)$. The **relational algebra** is a set of operations: each one takes one or two relations and gives a **new relation** as its result.

The **selection** $\sigma$ (the Greek letter sigma) keeps the rows that satisfy a condition and drops the others: ==$\sigma_{\text{condition}}(r)$ keeps every column of $r$ but only the rows for which the condition is true.== The condition is written as a subscript after $\sigma$, and the relation follows in brackets.

![A sieve held level: some cards fall through and are kept, the others stay on top and are thrown away.](assets/term-cues/selection.jpg)

> [check 1]
> $r$ has 6 rows and 4 columns. $\sigma_{city=\text{Pune}}(r)$ keeps 2 rows. How many columns does the result have?
> (a) 4  (b) 2  (c) 1  (d) 6

The condition is a **predicate**: ==a test that each row makes true or false on its own values.== It compares an attribute with a value or with another attribute by $=,\ \ne,\ <,\ \le,\ >,\ \ge$. Examples: $city=\text{Pune}$, $amount>1200$, $customer=banker$.

![A row of cards passes a gate that lights a green lamp for some cards and a red lamp for others.](assets/term-cues/predicate.jpg)

> [check 2]
> Row $t$ has $amount=1200$. Which predicate is **true** for $t$?
> (a) $amount>1200$  (b) $amount\ge1200$  (c) $amount<1200$  (d) $amount\ne1200$

Two predicates can be joined into one. The **and** connective $\wedge$: ==$p\wedge q$ is true only when both $p$ and $q$ are true.==

![Two switches wired one after the other to a bulb: the bulb shines only when both switches are on.](assets/term-cues/and.jpg)

> [check 3]
> Row $t$ has $city=\text{Pune}$ and $amount=300$. Is $city=\text{Pune}\wedge amount>500$ true for $t$?
> (a) false, one part fails  (b) true, one part holds  (c) true, both parts hold  (d) unknown, mixed parts

The **or** connective $\vee$: ==$p\vee q$ is true when at least one of $p$, $q$ is true==, and also when both are. It is false only when both parts are false.

![Two switches wired side by side: the bulb shines when either switch is on.](assets/term-cues/or.jpg)

> [check 4 msq]
> Row $t$ has $city=\text{Agra}$ and $amount=900$. Which predicates are true for $t$?
> (a) $city=\text{Pune}\vee amount>500$  (b) $city=\text{Pune}\wedge amount>500$  (c) $city=\text{Agra}\vee amount>5000$  (d) $city=\text{Agra}\wedge amount<500$

> [see] One table, two selections
> **Loan**
>
> | $lno$ | $branch$ | $amount$ |
> | --- | --- | --- |
> | L1 | Pune | 300 |
> | L2 | Agra | 900 |
> | L3 | Pune | 1500 |
> | L4 | Agra | 200 |
> <->
> $\sigma_{branch=\text{Pune}\,\wedge\,amount>500}(Loan)$
>
> | $lno$ | $branch$ | $amount$ |
> | --- | --- | --- |
> | L3 | Pune | 1500 |
> <->
> $\sigma_{branch=\text{Pune}\,\vee\,amount>500}(Loan)$
>
> | $lno$ | $branch$ | $amount$ |
> | --- | --- | --- |
> | L1 | Pune | 300 |
> | L2 | Agra | 900 |
> | L3 | Pune | 1500 |

The **projection** $\Pi$ (capital pi) keeps the listed columns: ==$\Pi_{A,B}(r)$ keeps only the columns $A$ and $B$ of $r$, and then removes duplicate rows==, because a relation is a set and holds each row once. Some books write the list without commas: $\Pi_{AB}$ means $\Pi_{A,B}$, and $\Pi_{PRS}$ means $\Pi_{P,R,S}$.

![A wide card goes through a stencil that lets only two of its stripes through; two equal narrow cards merge into one.](assets/term-cues/projection.jpg)

> [check 5]
> **Loan** has the rows (L1, Pune, 300), (L2, Agra, 900), (L3, Pune, 1500), (L4, Agra, 200), with columns $lno$, $branch$, $amount$. How many rows does $\Pi_{branch}(Loan)$ have?
> (a) 2  (b) 4  (c) 1  (d) 3

A cell can hold **NULL**: ==a mark for a value that is unknown or does not exist.== A comparison with NULL, such as $NULL>1$ or $NULL=\text{T3}$, is neither true nor false: its result is *unknown*. The selection keeps a row only when its predicate is **true**, so ==a row is never kept because of a comparison with NULL.==

![A tray of card slots: one slot is empty, outlined with a dashed line, between filled slots.](assets/term-cues/null.jpg)

> [check 6]
> **Bus** has rows (B1, 40) and (B2, NULL) with columns $bus$, $seats$. Which rows does $\sigma_{seats>10}(Bus)$ keep?
> (a) B1 only  (b) both rows  (c) B2 only  (d) no row

> [check 7]
> For the same **Bus** rows (B1, 40) and (B2, NULL), which rows does $\sigma_{seats>10\,\vee\,bus=\text{B2}}(Bus)$ keep?
> (a) B1 only  (b) both rows  (c) B2 only  (d) no row

### A natural join matches on every shared column

The **Cartesian product** $r\times s$ pairs every row of $r$ with every row of $s$: if $r$ has 3 rows and $s$ has 4 rows, $r\times s$ has $3\times4=12$ rows. Most pairs are not useful. The natural join keeps only the pairs that agree.

The **common attributes** of $r(R)$ and $s(S)$ are the attribute names that appear in both schemas. Silberschatz writes them as $R\cap S$. ==Look at the names in the two schemas, not at the values.==

![Two rows of labelled jars side by side; only the jar shapes that appear in both rows are lit.](assets/term-cues/common-attributes.jpg)

> [check 8]
> $Emp(eid, dno, city)$ and $Dept(dno, city, head)$. What are the common attributes?
> (a) $dno$ only  (b) $dno$ and $city$  (c) $city$ only  (d) all five names

The **natural join** $r\bowtie s$ combines the rows of $r$ and $s$ that **agree on every common attribute**, and writes each such pair once as a single row on all the attributes of both schemas ($R\cup S$). Silberschatz: it "forms a Cartesian product of its two arguments, performs a selection forcing equality on those attributes that appear in both relation schemas, and finally removes duplicate attributes."

![Two stacks of cards; a bridge joins a card from each stack only where their coloured tags match.](assets/term-cues/natural-join.jpg)

$$r\bowtie s=\Pi_{R\cup S}\bigl(\sigma_{r.A_1=s.A_1\,\wedge\,\dots\,\wedge\,r.A_n=s.A_n}(r\times s)\bigr),\qquad R\cap S=\{A_1,\dots,A_n\} \tag{1}$$

![Two stacks of three cards; two coral bridges join the cards with equal tags, and the third card has no partner.](assets/teach-match-tags.jpg)

> [look] What a join keeps, from equation (1)
> $$\begin{aligned}&r\times s &&\text{every pair of rows}\\ &\sigma_{r.A_1=s.A_1\wedge\dots}(r\times s) &&\text{pairs equal on all shared names}\\ &\Pi_{R\cup S}(\dots) &&\text{each shared column written once}\end{aligned}$$
> A row of $r$ with no partner in $s$ appears in **no** pair, so it is not in the result. A row with two partners appears twice, once with each.

> [check 9]
> $Order(oid, cid)$ has 3 rows, and $Cust(cid, city)$ has 5 rows. What is the largest possible number of rows of $Order\bowtie Cust$ if $cid$ is the primary key of $Cust$?
> (a) 3  (b) 5  (c) 15  (d) 8

> [see] A join on one shared column
> **Order**
>
> | $oid$ | $cid$ |
> | --- | --- |
> | O1 | C1 |
> | O2 | C2 |
> | O3 | C9 |
>
> **Cust**
>
> | $cid$ | $city$ |
> | --- | --- |
> | C1 | Pune |
> | C2 | Agra |
> | C3 | Goa |
> <->
> $Order\bowtie Cust$ (shared: $cid$)
>
> | $oid$ | $cid$ | $city$ |
> | --- | --- | --- |
> | O1 | C1 | Pune |
> | O2 | C2 | Agra |
>
> O3 has no customer C9, and C3 has no order: neither appears.

When the schemas share **two** attributes, a pair must agree on **both**. One equal value is not enough.

> [see] A join on two shared columns
> **Stock**
>
> | $shop$ | $item$ | $qty$ |
> | --- | --- | --- |
> | S1 | pen | 4 |
> | S1 | ink | 2 |
> | S2 | pen | 7 |
>
> **Price**
>
> | $shop$ | $item$ | $cost$ |
> | --- | --- | --- |
> | S1 | pen | 10 |
> | S2 | ink | 30 |
> <->
> $Stock\bowtie Price$ (shared: $shop$ and $item$)
>
> | $shop$ | $item$ | $qty$ | $cost$ |
> | --- | --- | --- | --- |
> | S1 | pen | 4 | 10 |
>
> (S2, pen) and (S2, ink) agree on $shop$ only, so they do not pair.

> [check 10]
> **Stock** has rows (S1, pen, 4), (S1, ink, 2), (S2, pen, 7) on $(shop, item, qty)$, and **Price** has rows (S1, ink, 12), (S2, ink, 30) on $(shop, item, cost)$. How many rows does $Stock\bowtie Price$ have?
> (a) 1  (b) 2  (c) 3  (d) 0

If no pair agrees, the result is the **empty relation**: ==a relation with its schema but no rows.== It is a correct result, "zero rows", and not an error.

![An empty tray with its column dividers in place but no cards in it.](assets/term-cues/empty-relation.jpg)

> [check 11]
> $A(k, v)$ has rows (1, x), (2, y). $B(k, w)$ has rows (3, p), (4, q). What is $A\bowtie B$?
> (a) zero rows  (b) four rows  (c) two rows  (d) an error

> [check 12]
> $E$ is an empty relation on $(k, w)$, and $F(k, z)$ has 10 rows. How many rows does $F\bowtie E$ have?
> (a) 0  (b) 10  (c) 1  (d) 20

> [check 13]
> In a natural join, a row of $r$ has $k=\text{NULL}$, and a row of $s$ also has $k=\text{NULL}$ ($k$ is shared). Do the two rows pair?
> (a) no, NULL = NULL is unknown  (b) yes, both values are NULL  (c) yes, NULL matches every value  (d) only when $k$ is a key

If the schemas share **no** attribute, there is no condition to test, and $r\bowtie s=r\times s$.

#### Check answers · Pick the rows, keep the columns

1. **(a)** Selection drops rows, never columns: all 4 columns stay.
2. **(b)** $1200\ge1200$ is true; $1200>1200$ is false.
3. **(a)** $amount>500$ is false, and $\wedge$ needs both parts true.
4. **(a), (c)** In (a) $amount>500$ holds; in (c) $city=\text{Agra}$ holds. (b) and (d) each have a false part joined by $\wedge$.
5. **(a)** The four values Pune, Agra, Pune, Agra give two distinct rows: Pune and Agra.
6. **(a)** $40>10$ is true. $NULL>10$ is unknown, so B2 is not kept.
7. **(b)** B1: $40>10$ is true. B2: $NULL>10$ is unknown, but $bus=\text{B2}$ is true, and (unknown $\vee$ true) is true.

### Work from the inside out

The result of every operation is a relation, so it can be the input of the next operation. This is **composition**: ==an expression such as $\Pi_{name}(\sigma_{city=\text{Pune}}(Cust))$ is worked out from the innermost brackets outward, exactly like $(2+3)\times4$ in arithmetic.==

![Three machines in a line: a stack of cards goes into the first, and each machine's output tray feeds the next machine.](assets/term-cues/composition.jpg)

> [check 14]
> In $\Pi_{name}(\sigma_{city=\text{Pune}}(Cust\bowtie Order))$, which operation is done first?
> (a) the join $Cust\bowtie Order$  (b) the selection on $city$  (c) the projection on $name$  (d) any order, same steps

An expression can be drawn as a tree. The relations are the leaves at the bottom, and each operation sits above the result it uses. Work from the leaves up.

![An expression tree: Cust and Order at the bottom, a join above them, a selection above the join and a projection at the top.](assets/setup-tree.png)

**Write the schema of every intermediate result.** A later join uses the common attributes of the two schemas **it receives**, and these can be different from the schemas of the base tables. A join result carries every attribute of both inputs.

> [look] Which names a second join shares
> $$\begin{aligned}&Emp(eid,dno),\ Dept(dno,city),\ Visit(eid,city) &&\text{three schemas}\\ &Emp\bowtie Dept:\ (eid,dno,city) &&\text{union of the names}\\ &(eid,dno,city)\cap(eid,city)=\{eid,city\} &&\text{shared with }Visit\end{aligned}$$
> So $(Emp\bowtie Dept)\bowtie Visit$ keeps a visit only when the employee **and** the city both match: the employee visited the city of their own department. $city$ came from $Dept$, $eid$ from $Emp$, but the second join tests both.

> [check 15]
> $L(a, b, c)$ and $M(b, c, d)$ are intermediate results. On which attributes does $L\bowtie M$ match?
> (a) $b$ and $c$  (b) $b$ only  (c) $a$ and $d$  (d) $c$ only

> [check 16]
> $G=\sigma_{w>3}(A\bowtie B)$, with $A(k, v)$ and $B(k, w)$. What is the schema of $G$?
> (a) $(k, v, w)$  (b) $(k, w)$  (c) $(v, w)$  (d) $(k, k, v, w)$

**Filter before the next join.** A selection inside a bracket removes rows **before** the outer operation sees them. A row that is filtered out cannot come back later, even if it would have matched.

> [see] A filter empties the outer join
> **Emp** $(eid, dno)$: (E1, D1), (E2, D2). **Dept** $(dno, city)$: (D1, Pune), (D2, Agra). **Visit** $(eid, city)$: (E1, Agra), (E2, Agra).
> <->
> $Emp\bowtie Dept$: (E1, D1, Pune), (E2, D2, Agra).
>
> $\sigma_{dno=\text{D1}}(Emp\bowtie Dept)$: (E1, D1, Pune).
> <->
> $\sigma_{dno=\text{D1}}(Emp\bowtie Dept)\bowtie Visit$ matches on $eid$ **and** $city$: (E1, Pune) against (E1, Agra) and (E2, Agra). No pair agrees on both: **zero rows**.
>
> Without the filter, (E2, D2, Agra) would pair with (E2, Agra).

> [check 17 msq]
> **Emp** $(eid, dno)$: (E1, D1), (E2, D2). **Dept** $(dno, city)$: (D1, Goa), (D2, Agra). **Visit** $(eid, city)$: (E1, Goa), (E2, Pune). Which rows are in $(Emp\bowtie Dept)\bowtie Visit$?
> (a) (E1, D1, Goa)  (b) (E2, D2, Agra)  (c) (E2, D2, Pune)  (d) (E1, D1, Agra)

> [check 18]
> $H$ is an intermediate result with zero rows. What is $\Pi_{a}(H\bowtie K)$ for any relation $K$?
> (a) zero rows  (b) the rows of $K$  (c) one empty row  (d) an error

**Project last.** $\Pi$ at the outside only chooses the columns to print from the final rows. It cannot add rows, so if the join before it is empty, the answer is empty.

> [card] Evaluate a nested expression
> 1. **Start at the innermost brackets.** Work each bracket fully before the operation outside it. Example: in $\Pi_{n}(\sigma_{c}(A\bowtie B))$ do $A\bowtie B$ first.
> 2. **Write the schema of each result.** A join result has every name of both inputs. Example: $(eid,dno)\bowtie(dno,city)$ gives $(eid,dno,city)$.
> 3. **Select row by row.** Keep a row only when its predicate is true; $\vee$ needs one true part, $\wedge$ needs both, NULL never makes a comparison true. Example: $\sigma_{amount>500}$ drops (L1, Pune, 300).
> 4. **Join on every shared name.** Use the two schemas the join receives; a pair must agree on all shared names. Example: $(eid,dno,city)\bowtie(eid,city)$ tests $eid$ and $city$.
> 5. **Empty stays empty.** A join with an empty relation is empty, and so is its projection. Example: $\Pi_a(\varnothing\bowtie K)$ has zero rows.
> 6. **Project last.** Keep the listed columns and remove duplicate rows. Example: $\Pi_{branch}$ of Pune, Agra, Pune gives two rows.

#### Check answers · A natural join matches on every shared column

8. **(b)** Both schemas contain $dno$ and $city$.
9. **(a)** Each order has at most one customer with its $cid$, so each order gives at most one row: at most 3.
10. **(a)** Only (S1, ink) appears in both: one row (S1, ink, 2, 12).
11. **(a)** $A$ and $B$ share $k$, but no value of $k$ is in both, so no pair agrees.
12. **(a)** No row of $E$ can be a partner, so no pair exists.
13. **(a)** The join uses $r.k=s.k$, and a comparison with NULL is unknown, not true.

## Practice

> [card] Evaluate a nested expression
> 1. **Start at the innermost brackets.** Example: in $\Pi_{n}(\sigma_{c}(A\bowtie B))$ do $A\bowtie B$ first.
> 2. **Write the schema of each result.** Example: $(eid,dno)\bowtie(dno,city)$ gives $(eid,dno,city)$.
> 3. **Select row by row.** Example: $\sigma_{amount>500}$ drops (L1, Pune, 300).
> 4. **Join on every shared name.** Example: $(eid,dno,city)\bowtie(eid,city)$ tests $eid$ and $city$.
> 5. **Empty stays empty.** Example: $\Pi_a(\varnothing\bowtie K)$ has zero rows.
> 6. **Project last.** Example: $\Pi_{branch}$ of Pune, Agra, Pune gives two rows.

1. [MCQ] Consider the relations $employee(person, city)$, $works(person, company)$ and $company(company, city)$ with these rows.
   **employee**
   | $person$ | $city$ |
   | --- | --- |
   | Ann | Pune |
   | Ben | Agra |
   | Cal | Pune |
   **works**
   | $person$ | $company$ |
   | --- | --- |
   | Ann | Alpha |
   | Ben | Alpha |
   | Cal | Beta |
   **company**
   | $company$ | $city$ |
   | --- | --- |
   | Alpha | Pune |
   | Beta | Agra |
   What is the output of $\Pi_{person}(employee\bowtie works\bowtie company)$, where $\bowtie$ is the natural join?
   (A) Ann only
   (B) Ann and Ben
   (C) Ann, Ben and Cal
   (D) Zero rows
   Answer: A
   Solution: **Natural join on every shared name.** $employee\bowtie works$ shares $person$: (Ann, Pune, Alpha), (Ben, Agra, Alpha), (Cal, Pune, Beta) on $(person, city, company)$. This schema shares **$company$ and $city$** with $company(company, city)$. Ann: (Alpha, Pune) is a row of $company$, kept. Ben: (Alpha, Agra) is not. Cal: (Beta, Pune) is not. The query finds the people who live in the city of their company: **Ann only**.
2. [MSQ] Consider $R(A, B, C)$ and $S(B, C, D)$.
   **R**
   | $A$ | $B$ | $C$ |
   | --- | --- | --- |
   | 1 | x | 5 |
   | 2 | y | 6 |
   | 3 | x | 7 |
   **S**
   | $B$ | $C$ | $D$ |
   | --- | --- | --- |
   | x | 5 | p |
   | x | 7 | NULL |
   | y | 5 | r |
   Which of the following rows are in $\sigma_{(A>1\,\vee\,D=p)}(R\bowtie S)$?
   (A) (1, x, 5, p)
   (B) (3, x, 7, NULL)
   (C) (2, y, 5, r)
   (D) (2, y, 6, r)
   Answer: A, B
   Solution: **Join on $B$ and $C$.** (1, x, 5) pairs with (x, 5, p); (2, y, 6) has no row (y, 6) in $S$; (3, x, 7) pairs with (x, 7, NULL). So $R\bowtie S$ = {(1, x, 5, p), (3, x, 7, NULL)}. **Select:** (1, x, 5, p): $A>1$ is false, $D=p$ is true, so the row is kept. (3, x, 7, NULL): $A>1$ is true, so the row is kept although $D=p$ is unknown. (C) and (D) are not join rows at all: (y, 5) and (y, 6) do not both match. Answer **(A), (B)**.
3. [NAT] Consider $M(k, a)$, $N(k, b)$ and $T(k, c)$.
   **M**
   | $k$ | $a$ |
   | --- | --- |
   | 1 | u |
   | 2 | v |
   | 3 | u |
   **N**
   | $k$ | $b$ |
   | --- | --- |
   | 1 | 4 |
   | 2 | 9 |
   | 3 | 2 |
   | 3 | 8 |
   **T**
   | $k$ | $c$ |
   | --- | --- |
   | 1 | g |
   | 3 | h |
   | 3 | NULL |
   How many rows does $\Pi_{a,b}\big[\sigma_{(b>3)}(M\bowtie N)\bowtie T\big]$ have?
   Answer: 2
   Solution: **Inside first.** $M\bowtie N$ on $k$: (1, u, 4), (2, v, 9), (3, u, 2), (3, u, 8). **Select $b>3$:** (1, u, 4), (2, v, 9), (3, u, 8). **Join with $T$ on $k$:** $k=1$ pairs with (1, g): (1, u, 4, g). $k=2$ has no row in $T$. $k=3$ pairs with (3, h) and (3, NULL): (3, u, 8, h) and (3, u, 8, NULL); the NULL is in $c$, not in the shared column, so the row still pairs. **Project on $a, b$:** (u, 4), (u, 8), (u, 8). Removing the duplicate leaves **2** rows.
4. [MCQ] Consider $A(p, q, r)$, $B(p, s)$ and $C(q, s)$.
   **A**
   | $p$ | $q$ | $r$ |
   | --- | --- | --- |
   | 1 | 5 | m |
   | 2 | 6 | n |
   **B**
   | $p$ | $s$ |
   | --- | --- |
   | 1 | 7 |
   | 2 | 8 |
   **C**
   | $q$ | $s$ |
   | --- | --- |
   | 5 | 8 |
   | 6 | 7 |
   What is the output of $\Pi_{r}\big[(A\bowtie B)\bowtie C\big]$?
   (A) Zero rows
   (B) One row (m)
   (C) One row (n)
   (D) Two rows (m) and (n)
   Answer: A
   Solution: **Schema of the inner result.** $A\bowtie B$ joins on $p$: (1, 5, m, 7), (2, 6, n, 8) on $(p, q, r, s)$. **Shared names with $C(q, s)$: both $q$ and $s$.** Row 1 has $(q, s)=(5, 7)$; $C$ has (5, 8) and (6, 7), no (5, 7). Row 2 has (6, 8); not in $C$ either. Each row agrees with a row of $C$ on one name only, which is not enough. The join is empty, so the projection is empty: **zero rows**. Students who join on $q$ alone get (D).

#### Check answers · Work from the inside out

14. **(a)** The join is in the innermost brackets.
15. **(a)** The names in both schemas are $b$ and $c$.
16. **(a)** $A\bowtie B$ has $(k, v, w)$, and selection keeps all columns.
17. **(a)** $Emp\bowtie Dept$ = (E1, D1, Goa), (E2, D2, Agra). The join with $Visit$ tests $eid$ and $city$: (E1, Goa) is in $Visit$; (E2, Agra) is not. Only (a).
18. **(a)** A join with an empty relation is empty, and a projection of an empty relation is empty.
