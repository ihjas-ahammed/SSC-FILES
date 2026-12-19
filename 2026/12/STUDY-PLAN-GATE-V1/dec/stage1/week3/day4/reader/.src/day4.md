# What cannot happen {tab=WEEK 3 · DAY 4 · FOUR READINGS}

## Join, filter, then join again {disc=Database Management & Warehousing | q=GATE DA 2026 · Q.42}

:::exam GATE DA 2026 · Q.42 · MCQ · paper p. 27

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

:::

### Pick the rows, keep the columns

A **relation** is a table. Each row is a **tuple**, and each column is an **attribute**. The **schema** of a relation is its name and the list of its attribute names, for example $Cust(cid, name, city)$. The **relational algebra** is a set of operations: each one takes one or two relations and gives a **new relation** as its result.

The **selection** $\sigma$ (the Greek letter sigma) keeps the rows that satisfy a condition and drops the others: ==$\sigma_{\text{condition}}(r)$ keeps every column of $r$ but only the rows for which the condition is true.== The condition is written as a subscript after $\sigma$, and the relation follows in brackets.

![A sieve held level: some cards fall through and are kept, the others stay on top and are thrown away.](assets/term-cues/selection.jpg){cue}

:::check
$r$ has 6 rows and 4 columns. $\sigma_{city=\text{Pune}}(r)$ keeps 2 rows. How many columns does the result have?
(a) 4  (b) 2  (c) 1  (d) 6
:::

:::ans Check
**(a)** Selection drops rows, never columns: all 4 columns stay.
:::

The condition is a **predicate**: ==a test that each row makes true or false on its own values.== It compares an attribute with a value or with another attribute by $=,\ \ne,\ <,\ \le,\ >,\ \ge$. Examples: $city=\text{Pune}$, $amount>1200$, $customer=banker$.

![A row of cards passes a gate that lights a green lamp for some cards and a red lamp for others.](assets/term-cues/predicate.jpg){cue}

:::check
Row $t$ has $amount=1200$. Which predicate is **true** for $t$?
(a) $amount>1200$  (b) $amount\ge1200$  (c) $amount<1200$  (d) $amount\ne1200$
:::

:::ans Check
**(b)** $1200\ge1200$ is true; $1200>1200$ is false.
:::

Two predicates can be joined into one. The **and** connective $\wedge$: ==$p\wedge q$ is true only when both $p$ and $q$ are true.==

![Two switches wired one after the other to a bulb: the bulb shines only when both switches are on.](assets/term-cues/and.jpg){cue}

:::check
Row $t$ has $city=\text{Pune}$ and $amount=300$. Is $city=\text{Pune}\wedge amount>500$ true for $t$?
(a) false, one part fails  (b) true, one part holds  (c) true, both parts hold  (d) unknown, mixed parts
:::

:::ans Check
**(a)** $amount>500$ is false, and $\wedge$ needs both parts true.
:::

The **or** connective $\vee$: ==$p\vee q$ is true when at least one of $p$, $q$ is true==, and also when both are. It is false only when both parts are false.

![Two switches wired side by side: the bulb shines when either switch is on.](assets/term-cues/or.jpg){cue}

:::check msq
Row $t$ has $city=\text{Agra}$ and $amount=900$. Which predicates are true for $t$?
(a) $city=\text{Pune}\vee amount>500$  (b) $city=\text{Pune}\wedge amount>500$  (c) $city=\text{Agra}\vee amount>5000$  (d) $city=\text{Agra}\wedge amount<500$
:::

:::ans Check
**(a), (c)** In (a) $amount>500$ holds; in (c) $city=\text{Agra}$ holds. (b) and (d) each have a false part joined by $\wedge$.
:::

:::see One table, two selections
**Loan**

| $lno$ | $branch$ | $amount$ |
| --- | --- | --- |
| L1 | Pune | 300 |
| L2 | Agra | 900 |
| L3 | Pune | 1500 |
| L4 | Agra | 200 |

<->

$\sigma_{branch=\text{Pune}\,\wedge\,amount>500}(Loan)$

| $lno$ | $branch$ | $amount$ |
| --- | --- | --- |
| L3 | Pune | 1500 |

<->

$\sigma_{branch=\text{Pune}\,\vee\,amount>500}(Loan)$

| $lno$ | $branch$ | $amount$ |
| --- | --- | --- |
| L1 | Pune | 300 |
| L2 | Agra | 900 |
| L3 | Pune | 1500 |
:::

The **projection** $\Pi$ (capital pi) keeps the listed columns: ==$\Pi_{A,B}(r)$ keeps only the columns $A$ and $B$ of $r$, and then removes duplicate rows==, because a relation is a set and holds each row once. Some books write the list without commas: $\Pi_{AB}$ means $\Pi_{A,B}$, and $\Pi_{PRS}$ means $\Pi_{P,R,S}$.

![A wide card goes through a stencil that lets only two of its stripes through; two equal narrow cards merge into one.](assets/term-cues/projection.jpg){cue}

:::check
**Loan** has the rows (L1, Pune, 300), (L2, Agra, 900), (L3, Pune, 1500), (L4, Agra, 200), with columns $lno$, $branch$, $amount$. How many rows does $\Pi_{branch}(Loan)$ have?
(a) 2  (b) 4  (c) 1  (d) 3
:::

:::ans Check
**(a)** The four values Pune, Agra, Pune, Agra give two distinct rows: Pune and Agra.
:::

A cell can hold **NULL**: ==a mark for a value that is unknown or does not exist.== A comparison with NULL, such as $NULL>1$ or $NULL=\text{T3}$, is neither true nor false: its result is *unknown*. The selection keeps a row only when its predicate is **true**, so ==a row is never kept because of a comparison with NULL.==

![A tray of card slots: one slot is empty, outlined with a dashed line, between filled slots.](assets/term-cues/null.jpg){cue}

:::check
**Bus** has rows (B1, 40) and (B2, NULL) with columns $bus$, $seats$. Which rows does $\sigma_{seats>10}(Bus)$ keep?
(a) B1 only  (b) both rows  (c) B2 only  (d) no row
:::

:::ans Check
**(a)** $40>10$ is true. $NULL>10$ is unknown, so B2 is not kept.
:::

:::check
For the same **Bus** rows (B1, 40) and (B2, NULL), which rows does $\sigma_{seats>10\,\vee\,bus=\text{B2}}(Bus)$ keep?
(a) B1 only  (b) both rows  (c) B2 only  (d) no row
:::

:::ans Check
**(b)** B1: $40>10$ is true. B2: $NULL>10$ is unknown, but $bus=\text{B2}$ is true, and (unknown $\vee$ true) is true.
:::

### A natural join matches on every shared column

The **Cartesian product** $r\times s$ pairs every row of $r$ with every row of $s$: if $r$ has 3 rows and $s$ has 4 rows, $r\times s$ has $3\times4=12$ rows. Most pairs are not useful. The natural join keeps only the pairs that agree.

The **common attributes** of $r(R)$ and $s(S)$ are the attribute names that appear in both schemas. Silberschatz writes them as $R\cap S$. ==Look at the names in the two schemas, not at the values.==

![Two rows of labelled jars side by side; only the jar shapes that appear in both rows are lit.](assets/term-cues/common-attributes.jpg){cue}

:::check
$Emp(eid, dno, city)$ and $Dept(dno, city, head)$. What are the common attributes?
(a) $dno$ only  (b) $dno$ and $city$  (c) $city$ only  (d) all five names
:::

:::ans Check
**(b)** Both schemas contain $dno$ and $city$.
:::

The **natural join** $r\bowtie s$ combines the rows of $r$ and $s$ that **agree on every common attribute**, and writes each such pair once as a single row on all the attributes of both schemas ($R\cup S$). Silberschatz: it "forms a Cartesian product of its two arguments, performs a selection forcing equality on those attributes that appear in both relation schemas, and finally removes duplicate attributes."

![Two stacks of cards; a bridge joins a card from each stack only where their coloured tags match.](assets/term-cues/natural-join.jpg){cue}

$$r\bowtie s=\Pi_{R\cup S}\bigl(\sigma_{r.A_1=s.A_1\,\wedge\,\dots\,\wedge\,r.A_n=s.A_n}(r\times s)\bigr),\qquad R\cap S=\{A_1,\dots,A_n\}\qquad(1)$$

![Two stacks of three cards; two coral bridges join the cards with equal tags, and the third card has no partner.](assets/teach-match-tags.jpg)

:::look What a join keeps, from equation (1)

:::wdm
$$\begin{aligned}&r\times s &&\text{every pair of rows}\\ &\sigma_{r.A_1=s.A_1\wedge\dots}(r\times s) &&\text{pairs equal on all shared names}\\ &\Pi_{R\cup S}(\dots) &&\text{each shared column written once}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&r\times s\\ &\qquad\class{rsn}{\scriptstyle \text{every pair of rows}}\\ &\sigma_{r.A_1=s.A_1\wedge\dots}(r\times s)\\ &\qquad\class{rsn}{\scriptstyle \text{pairs equal on all shared names}}\\ &\Pi_{R\cup S}(\dots)\\ &\qquad\class{rsn}{\scriptstyle \text{each shared column written once}}\end{aligned}$$
:::

A row of $r$ with no partner in $s$ appears in **no** pair, so it is not in the result. A row with two partners appears twice, once with each.
:::

:::check
$Order(oid, cid)$ has 3 rows, and $Cust(cid, city)$ has 5 rows. What is the largest possible number of rows of $Order\bowtie Cust$ if $cid$ is the primary key of $Cust$?
(a) 3  (b) 5  (c) 15  (d) 8
:::

:::ans Check
**(a)** Each order has at most one customer with its $cid$, so each order gives at most one row: at most 3.
:::

:::see A join on one shared column
**Order**

| $oid$ | $cid$ |
| --- | --- |
| O1 | C1 |
| O2 | C2 |
| O3 | C9 |

**Cust**

| $cid$ | $city$ |
| --- | --- |
| C1 | Pune |
| C2 | Agra |
| C3 | Goa |

<->

$Order\bowtie Cust$ (shared: $cid$)

| $oid$ | $cid$ | $city$ |
| --- | --- | --- |
| O1 | C1 | Pune |
| O2 | C2 | Agra |

O3 has no customer C9, and C3 has no order: neither appears.
:::

When the schemas share **two** attributes, a pair must agree on **both**. One equal value is not enough.

:::see A join on two shared columns
**Stock**

| $shop$ | $item$ | $qty$ |
| --- | --- | --- |
| S1 | pen | 4 |
| S1 | ink | 2 |
| S2 | pen | 7 |

**Price**

| $shop$ | $item$ | $cost$ |
| --- | --- | --- |
| S1 | pen | 10 |
| S2 | ink | 30 |

<->

$Stock\bowtie Price$ (shared: $shop$ and $item$)

| $shop$ | $item$ | $qty$ | $cost$ |
| --- | --- | --- | --- |
| S1 | pen | 4 | 10 |

(S2, pen) and (S2, ink) agree on $shop$ only, so they do not pair.
:::

:::check
**Stock** has rows (S1, pen, 4), (S1, ink, 2), (S2, pen, 7) on $(shop, item, qty)$, and **Price** has rows (S1, ink, 12), (S2, ink, 30) on $(shop, item, cost)$. How many rows does $Stock\bowtie Price$ have?
(a) 1  (b) 2  (c) 3  (d) 0
:::

:::ans Check
**(a)** Only (S1, ink) appears in both: one row (S1, ink, 2, 12).
:::

If no pair agrees, the result is the **empty relation**: ==a relation with its schema but no rows.== It is a correct result, "zero rows", and not an error.

![An empty tray with its column dividers in place but no cards in it.](assets/term-cues/empty-relation.jpg){cue}

:::check
$A(k, v)$ has rows (1, x), (2, y). $B(k, w)$ has rows (3, p), (4, q). What is $A\bowtie B$?
(a) zero rows  (b) four rows  (c) two rows  (d) an error
:::

:::ans Check
**(a)** $A$ and $B$ share $k$, but no value of $k$ is in both, so no pair agrees.
:::

:::check
$E$ is an empty relation on $(k, w)$, and $F(k, z)$ has 10 rows. How many rows does $F\bowtie E$ have?
(a) 0  (b) 10  (c) 1  (d) 20
:::

:::ans Check
**(a)** No row of $E$ can be a partner, so no pair exists.
:::

:::check
In a natural join, a row of $r$ has $k=\text{NULL}$, and a row of $s$ also has $k=\text{NULL}$ ($k$ is shared). Do the two rows pair?
(a) no, NULL = NULL is unknown  (b) yes, both values are NULL  (c) yes, NULL matches every value  (d) only when $k$ is a key
:::

:::ans Check
**(a)** The join uses $r.k=s.k$, and a comparison with NULL is unknown, not true.
:::

If the schemas share **no** attribute, there is no condition to test, and $r\bowtie s=r\times s$.

### Work from the inside out

The result of every operation is a relation, so it can be the input of the next operation. This is **composition**: ==an expression such as $\Pi_{name}(\sigma_{city=\text{Pune}}(Cust))$ is worked out from the innermost brackets outward, exactly like $(2+3)\times4$ in arithmetic.==

![Three machines in a line: a stack of cards goes into the first, and each machine's output tray feeds the next machine.](assets/term-cues/composition.jpg){cue}

:::check
In $\Pi_{name}(\sigma_{city=\text{Pune}}(Cust\bowtie Order))$, which operation is done first?
(a) the join $Cust\bowtie Order$  (b) the selection on $city$  (c) the projection on $name$  (d) any order, same steps
:::

:::ans Check
**(a)** The join is in the innermost brackets.
:::

An expression can be drawn as a tree. The relations are the leaves at the bottom, and each operation sits above the result it uses. Work from the leaves up.

![An expression tree: Cust and Order at the bottom, a join above them, a selection above the join and a projection at the top.](assets/setup-tree.pdf)

**Write the schema of every intermediate result.** A later join uses the common attributes of the two schemas **it receives**, and these can be different from the schemas of the base tables. A join result carries every attribute of both inputs.

:::look Which names a second join shares

:::wdm
$$\begin{aligned}&Emp(eid,dno),\ Dept(dno,city),\ Visit(eid,city) &&\text{three schemas}\\ &Emp\bowtie Dept:\ (eid,dno,city) &&\text{union of the names}\\ &(eid,dno,city)\cap(eid,city)=\{eid,city\} &&\text{shared with }Visit\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&Emp(eid,dno),\ Dept(dno,city),\ Visit(eid,city)\\ &\qquad\class{rsn}{\scriptstyle \text{three schemas}}\\ &Emp\bowtie Dept:\ (eid,dno,city)\\ &\qquad\class{rsn}{\scriptstyle \text{union of the names}}\\ &(eid,dno,city)\cap(eid,city)=\{eid,city\}\\ &\qquad\class{rsn}{\scriptstyle \text{shared with }Visit}\end{aligned}$$
:::

So $(Emp\bowtie Dept)\bowtie Visit$ keeps a visit only when the employee **and** the city both match: the employee visited the city of their own department. $city$ came from $Dept$, $eid$ from $Emp$, but the second join tests both.
:::

:::check
$L(a, b, c)$ and $M(b, c, d)$ are intermediate results. On which attributes does $L\bowtie M$ match?
(a) $b$ and $c$  (b) $b$ only  (c) $a$ and $d$  (d) $c$ only
:::

:::ans Check
**(a)** The names in both schemas are $b$ and $c$.
:::

:::check
$G=\sigma_{w>3}(A\bowtie B)$, with $A(k, v)$ and $B(k, w)$. What is the schema of $G$?
(a) $(k, v, w)$  (b) $(k, w)$  (c) $(v, w)$  (d) $(k, k, v, w)$
:::

:::ans Check
**(a)** $A\bowtie B$ has $(k, v, w)$, and selection keeps all columns.
:::

**Filter before the next join.** A selection inside a bracket removes rows **before** the outer operation sees them. A row that is filtered out cannot come back later, even if it would have matched.

:::see A filter empties the outer join
**Emp** $(eid, dno)$: (E1, D1), (E2, D2). **Dept** $(dno, city)$: (D1, Pune), (D2, Agra). **Visit** $(eid, city)$: (E1, Agra), (E2, Agra).

<->

$Emp\bowtie Dept$: (E1, D1, Pune), (E2, D2, Agra).

$\sigma_{dno=\text{D1}}(Emp\bowtie Dept)$: (E1, D1, Pune).

<->

$\sigma_{dno=\text{D1}}(Emp\bowtie Dept)\bowtie Visit$ matches on $eid$ **and** $city$: (E1, Pune) against (E1, Agra) and (E2, Agra). No pair agrees on both: **zero rows**.

Without the filter, (E2, D2, Agra) would pair with (E2, Agra).
:::

:::check msq
**Emp** $(eid, dno)$: (E1, D1), (E2, D2). **Dept** $(dno, city)$: (D1, Goa), (D2, Agra). **Visit** $(eid, city)$: (E1, Goa), (E2, Pune). Which rows are in $(Emp\bowtie Dept)\bowtie Visit$?
(a) (E1, D1, Goa)  (b) (E2, D2, Agra)  (c) (E2, D2, Pune)  (d) (E1, D1, Agra)
:::

:::ans Check
**(a)** $Emp\bowtie Dept$ = (E1, D1, Goa), (E2, D2, Agra). The join with $Visit$ tests $eid$ and $city$: (E1, Goa) is in $Visit$; (E2, Agra) is not. Only (a).
:::

:::check
$H$ is an intermediate result with zero rows. What is $\Pi_{a}(H\bowtie K)$ for any relation $K$?
(a) zero rows  (b) the rows of $K$  (c) one empty row  (d) an error
:::

:::ans Check
**(a)** A join with an empty relation is empty, and a projection of an empty relation is empty.
:::

**Project last.** $\Pi$ at the outside only chooses the columns to print from the final rows. It cannot add rows, so if the join before it is empty, the answer is empty.

:::card Evaluate a nested expression
1. **Start at the innermost brackets.** Work each bracket fully before the operation outside it. Example: in $\Pi_{n}(\sigma_{c}(A\bowtie B))$ do $A\bowtie B$ first.
2. **Write the schema of each result.** A join result has every name of both inputs. Example: $(eid,dno)\bowtie(dno,city)$ gives $(eid,dno,city)$.
3. **Select row by row.** Keep a row only when its predicate is true; $\vee$ needs one true part, $\wedge$ needs both, NULL never makes a comparison true. Example: $\sigma_{amount>500}$ drops (L1, Pune, 300).
4. **Join on every shared name.** Use the two schemas the join receives; a pair must agree on all shared names. Example: $(eid,dno,city)\bowtie(eid,city)$ tests $eid$ and $city$.
5. **Empty stays empty.** A join with an empty relation is empty, and so is its projection. Example: $\Pi_a(\varnothing\bowtie K)$ has zero rows.
6. **Project last.** Keep the listed columns and remove duplicate rows. Example: $\Pi_{branch}$ of Pune, Agra, Pune gives two rows.
:::

### Practice
:::card Evaluate a nested expression
1. **Start at the innermost brackets.** Example: in $\Pi_{n}(\sigma_{c}(A\bowtie B))$ do $A\bowtie B$ first.
2. **Write the schema of each result.** Example: $(eid,dno)\bowtie(dno,city)$ gives $(eid,dno,city)$.
3. **Select row by row.** Example: $\sigma_{amount>500}$ drops (L1, Pune, 300).
4. **Join on every shared name.** Example: $(eid,dno,city)\bowtie(eid,city)$ tests $eid$ and $city$.
5. **Empty stays empty.** Example: $\Pi_a(\varnothing\bowtie K)$ has zero rows.
6. **Project last.** Example: $\Pi_{branch}$ of Pune, Agra, Pune gives two rows.
:::

:::pq MCQ|A|Practice 1
Consider the relations $employee(person, city)$, $works(person, company)$ and $company(company, city)$ with these rows.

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

- (A) Ann only
- (B) Ann and Ben
- (C) Ann, Ben and Cal
- (D) Zero rows
:::

:::ans Solution
**Natural join on every shared name.** $employee\bowtie works$ shares $person$: (Ann, Pune, Alpha), (Ben, Agra, Alpha), (Cal, Pune, Beta) on $(person, city, company)$. This schema shares **$company$ and $city$** with $company(company, city)$. Ann: (Alpha, Pune) is a row of $company$, kept. Ben: (Alpha, Agra) is not. Cal: (Beta, Pune) is not. The query finds the people who live in the city of their company: **Ann only**.
:::

:::pq MSQ|A,B|Practice 2
Consider $R(A, B, C)$ and $S(B, C, D)$.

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

- (A) (1, x, 5, p)
- (B) (3, x, 7, NULL)
- (C) (2, y, 5, r)
- (D) (2, y, 6, r)
:::

:::ans Solution
**Join on $B$ and $C$.** (1, x, 5) pairs with (x, 5, p); (2, y, 6) has no row (y, 6) in $S$; (3, x, 7) pairs with (x, 7, NULL). So $R\bowtie S$ = {(1, x, 5, p), (3, x, 7, NULL)}. **Select:** (1, x, 5, p): $A>1$ is false, $D=p$ is true, so the row is kept. (3, x, 7, NULL): $A>1$ is true, so the row is kept although $D=p$ is unknown. (C) and (D) are not join rows at all: (y, 5) and (y, 6) do not both match. Answer **(A), (B)**.
:::

:::pq NAT|2|Practice 3
Consider $M(k, a)$, $N(k, b)$ and $T(k, c)$.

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

:::

:::ans Solution
**Inside first.** $M\bowtie N$ on $k$: (1, u, 4), (2, v, 9), (3, u, 2), (3, u, 8). **Select $b>3$:** (1, u, 4), (2, v, 9), (3, u, 8). **Join with $T$ on $k$:** $k=1$ pairs with (1, g): (1, u, 4, g). $k=2$ has no row in $T$. $k=3$ pairs with (3, h) and (3, NULL): (3, u, 8, h) and (3, u, 8, NULL); the NULL is in $c$, not in the shared column, so the row still pairs. **Project on $a, b$:** (u, 4), (u, 8), (u, 8). Removing the duplicate leaves **2** rows.
:::

:::pq MCQ|A|Practice 4
Consider $A(p, q, r)$, $B(p, s)$ and $C(q, s)$.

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

- (A) Zero rows
- (B) One row (m)
- (C) One row (n)
- (D) Two rows (m) and (n)
:::

:::ans Solution
**Schema of the inner result.** $A\bowtie B$ joins on $p$: (1, 5, m, 7), (2, 6, n, 8) on $(p, q, r, s)$. **Shared names with $C(q, s)$: both $q$ and $s$.** Row 1 has $(q, s)=(5, 7)$; $C$ has (5, 8) and (6, 7), no (5, 7). Row 2 has (6, 8); not in $C$ either. Each row agrees with a row of $C$ on one name only, which is not enough. The join is empty, so the projection is empty: **zero rows**. Students who join on $q$ alone get (D).
:::


### GATE answer key
:::solution 2026 Q.42 · D
$\sigma_{Q=Q3\vee R=R2}(X\bowtie Y)$ = {(P3, Q3, R2, 1)} on $(P,Q,R,S)$; $\sigma_{S>1}(Y\bowtie Z)$ = {(P1, Q1, 2, T1), (P1, Q2, 5, T1)} on $(P,Q,S,T)$. The outer natural join matches on $P$, $Q$ and $S$; P3 never equals P1, so no pair agrees and the result, and its projection, has zero rows. Options (A)–(C) come from joining without the selection or on fewer columns.

Answer **(D)**.
:::


## A flat point at the bottom of a cup {disc=Calculus & Optimization | q=GATE DA 2024 · Q.15}

:::exam GATE DA 2024 · Q.15 · MCQ · paper p. 11

For any twice differentiable function $f:\mathbb{R}\to\mathbb{R}$, if at some $x^*\in\mathbb{R}$, $f'(x^*)=0$ and $f''(x^*)>0$, then the function $f$ necessarily has a ______ at $x=x^*$.

Note: $\mathbb{R}$ denotes the set of real numbers.

- (A) local minimum
- (B) global minimum
- (C) local maximum
- (D) global maximum

:::

### Lowest nearby, lowest everywhere

$f:\mathbb{R}\to\mathbb{R}$ means that $f$ takes every real number $x$ as an input and gives a real number $f(x)$. An **open interval** $(a,b)$ is the set of all $x$ with $a<x<b$: the ends are left out. "An open interval containing $c$" means a short stretch of the axis around $c$, with some room on both sides of $c$.

Thomas gives two kinds of lowest point. A function $f$ has a **local minimum** at $c$ if ==$f(x)\ge f(c)$ for all $x$ in some open interval containing $c$==: no nearby point is lower. The value $f(c)$ is a *local minimum value*.

![A ball resting in a small dip of a wavy road: the road rises a little on both sides of the ball.](assets/term-cues/local-minimum.jpg){cue}

:::check
$f(1)=3$, and $f(x)\ge3$ for all $x$ in $(0.5,\,1.5)$, but $f(10)=-7$. What does $f$ have at $x=1$?
(a) a local minimum  (b) a global minimum  (c) a local maximum  (d) no extreme value
:::

:::ans Check
**(a)** No point near 1 is lower than 3; $f(10)=-7$ is lower, so it is not global.
:::

A **local maximum** at $c$ is the opposite: ==$f(x)\le f(c)$ for all $x$ in some open interval containing $c$==: no nearby point is higher.

![A ball balanced on a small hump of a wavy road: the road falls a little on both sides of the ball.](assets/term-cues/local-maximum.jpg){cue}

:::check
On $(1,3)$, $g(x)\le g(2)=5$. What does $g$ have at $x=2$?
(a) a local maximum  (b) a local minimum  (c) a global minimum  (d) no extreme value
:::

:::ans Check
**(a)** No point of $(1,3)$ is higher than $g(2)$.
:::

$f$ has an **absolute minimum** (a **global minimum**) at $c$ if ==$f(x)\ge f(c)$ for **every** $x$ in the domain==, not only near $c$. The absolute maximum is defined in the same way with $\le$.

![A long wavy road with several dips; one ball rests in the deepest dip of the whole road.](assets/term-cues/absolute-minimum.jpg){cue}

**Global gives local, local does not give global.** The lowest point of the whole domain is also the lowest point of its neighbourhood, so every absolute minimum is a local minimum. The reverse fails: a dip can be the lowest point of its neighbourhood while another part of the graph goes lower.

At an end of a closed interval $[a,b]$ there is room on one side only, so Thomas uses a half-open interval there: $f$ has a local minimum at the end $a$ if $f(x)\ge f(a)$ for all $x$ in some $[a,a+\delta)$.

![A curve on the closed interval from a to b: local maxima at c and d, local minima at a, e and b; the absolute minimum is at a and the absolute maximum at d.](assets/setup-extrema.pdf)

:::check
In the figure, which point is a local minimum but **not** the absolute minimum?
(a) $x=e$  (b) $x=a$  (c) $x=d$  (d) $x=c$
:::

:::ans Check
**(a)** $e$ is a dip, but the absolute minimum is lower elsewhere.
:::

:::check msq
$f:\mathbb{R}\to\mathbb{R}$ has an absolute minimum at $c$. Which statements are always true?
(a) $f$ has a local minimum at $c$  (b) $f(x)\ge f(c)$ for every real $x$  (c) $f$ has no other local minimum  (d) $f$ has a local maximum at $c$
:::

:::ans Check
**(a), (b)** (b) is the definition; the lowest point overall is lowest nearby, so (a). Another dip of the same height can exist, so (c) fails, and (d) fails for $x^{2}$.
:::

### Where the tangent is flat

The **derivative** $f'(c)$ is the slope of the tangent line at $c$:

$$f'(c)=\lim_{x\to c}\frac{f(x)-f(c)}{x-c}.\qquad(1)$$

The fraction is the slope of the **secant**, the straight line through $(c,f(c))$ and $(x,f(x))$. Thomas proves that ==at a local maximum or minimum of an interior point $c$, where $f'(c)$ exists, $f'(c)=0$== (Theorem 2, the First Derivative Theorem for Local Extreme Values).

:::look Why the slope is 0 at a local maximum

:::wdm
$$\begin{aligned}&f(x)-f(c)\le0\ \text{ near }c &&\text{local maximum at }c\\ &x>c:\ \frac{f(x)-f(c)}{x-c}\le0 &&\text{top}\le0,\ \text{bottom}>0\\ &x<c:\ \frac{f(x)-f(c)}{x-c}\ge0 &&\text{top}\le0,\ \text{bottom}<0\\ &0\le f'(c)\le0,\ \text{so } f'(c)=0 &&\text{both one-sided limits}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&f(x)-f(c)\le0\ \text{ near }c\\ &\qquad\class{rsn}{\scriptstyle \text{local maximum at }c}\\ &x>c:\ \frac{f(x)-f(c)}{x-c}\le0\\ &\qquad\class{rsn}{\scriptstyle \text{top}\le0,\ \text{bottom}>0}\\ &x<c:\ \frac{f(x)-f(c)}{x-c}\ge0\\ &\qquad\class{rsn}{\scriptstyle \text{top}\le0,\ \text{bottom}<0}\\ &0\le f'(c)\le0,\ \text{so } f'(c)=0\\ &\qquad\class{rsn}{\scriptstyle \text{both one-sided limits}}\end{aligned}$$
:::

For a local minimum the inequalities turn round, and again $f'(c)=0$.
:::

An interior point where $f'$ is zero or does not exist is a **critical point**. ==A local extreme value of $f$ can occur only at a critical point or at an end of the domain.== On $\mathbb{R}$ there are no ends.

![A curve with three short flat ruler pieces lying on it: on a dip, on a hump, and on a flat step where the curve keeps rising.](assets/term-cues/critical-point.jpg){cue}

!!A critical point is only a place to look.!! $y=x^{3}$ has $y'=3x^{2}=0$ at $x=0$, but $x^{3}<0$ to the left of 0 and $x^{3}>0$ to the right: no maximum and no minimum there.

:::check
What are the critical points of $f(x)=x^{2}-6x$?
(a) $x=3$ only  (b) $x=0$ and $x=6$  (c) $x=-3$ only  (d) $x=0$ only
:::

:::ans Check
**(a)** $f'(x)=2x-6=0$ at $x=3$.
:::

:::check
$f'(c)=0$ at an interior point $c$. What do we know for sure?
(a) the tangent at $c$ is flat  (b) $f$ has a minimum at $c$  (c) $f$ has a maximum at $c$  (d) $f(c)=0$ at that point
:::

:::ans Check
**(a)** $f'(c)=0$ says the tangent has slope 0; $x^{3}$ at 0 shows no extreme value need follow.
:::

**The First Derivative Test** reads the sign of $f'$ on the two sides of a critical point $c$. When $f'<0$ the function falls; when $f'>0$ it rises (Thomas, Corollary 3 of the Mean Value Theorem).

![Slopes on the two sides of a critical point: falling slopes on the left, rising slopes on the right, a flat tangent at the bottom.](assets/look-sign-change.pdf)

**Sign change** of $f'$ at $c$, from left to right: ==$-$ to $+$ gives a local minimum, $+$ to $-$ gives a local maximum, and no change gives no extreme value.==

![A path that goes downhill, touches the bottom and goes uphill, with a down arrow on the left half and an up arrow on the right half.](assets/term-cues/sign-change.jpg){cue}

:::check
$f'(x)=(x-2)(x+1)$. What is the sign of $f'$ just left of 2 and just right of 2?
(a) $-$ then $+$  (b) $+$ then $-$  (c) $+$ then $+$  (d) $-$ then $-$
:::

:::ans Check
**(a)** At $x=1.9$: $(-)(+)<0$; at $x=2.1$: $(+)(+)>0$.
:::

:::check
For the same $f'(x)=(x-2)(x+1)$, what does $f$ have at $x=-1$?
(a) a local maximum  (b) a local minimum  (c) no extreme value  (d) a corner point
:::

:::ans Check
**(a)** At $x=-1.1$: $(-)(-)>0$; at $x=-0.9$: $(-)(+)<0$. $+$ to $-$ is a local maximum.
:::

### The second derivative reads the bend

The **second derivative** $f''$ is the derivative of $f'$: ==it measures how fast the slope itself changes.== Example: $f(x)=x^{3}-3x$ gives $f'(x)=3x^{2}-3$ and $f''(x)=6x$. "Twice differentiable" means that $f'$ and $f''$ both exist.

![A ramp drawn as a row of short tilted planks, each plank a little steeper than the one before it.](assets/term-cues/second-derivative.jpg){cue}

:::check
$f(x)=x^{4}-2x^{2}$. What is $f''(x)$?
(a) $12x^{2}-4$  (b) $4x^{3}-4x$  (c) $12x^{2}-4x$  (d) $4x^{2}-4$
:::

:::ans Check
**(a)** $f'(x)=4x^{3}-4x$, then $f''(x)=12x^{2}-4$.
:::

The graph of $f$ is **concave up** on an interval where ==$f'$ is increasing==: the curve bends upward like a cup and lies above its tangent lines. By the Second Derivative Test for Concavity, $f''>0$ on an interval makes the graph concave up there. Thomas: "A function whose graph is concave up is also often called convex."

![A cup-shaped curve with a few tangent lines; each tangent touches the cup and stays below it.](assets/term-cues/concave-up.jpg){cue}

The graph is **concave down** where ==$f'$ is decreasing==: it bends like a hill and lies below its tangents. $f''<0$ on an interval makes it concave down.

![A hill-shaped curve with a few tangent lines; each tangent touches the hill and stays above it.](assets/term-cues/concave-down.jpg){cue}

:::check
For $f(x)=x^{3}-3x$ (so $f''(x)=6x$), where is the graph concave up?
(a) for $x>0$  (b) for $x<0$  (c) for all $x$  (d) for no $x$
:::

:::ans Check
**(a)** $6x>0$ exactly when $x>0$.
:::

**The Second Derivative Test for Local Extrema** (Thomas, Theorem 5). Suppose $f''$ is continuous on an open interval that contains $c$.

1. If $f'(c)=0$ and $f''(c)>0$, then $f$ has a local minimum at $c$.
2. If $f'(c)=0$ and $f''(c)<0$, then $f$ has a local maximum at $c$.
3. If $f'(c)=0$ and $f''(c)=0$, the test fails: $f$ may have a local maximum, a local minimum, or neither.

![A ball at rest at the bottom of a teal cup, a flat bar touching the cup under it.](assets/teach-cup.jpg)

:::look Why $f'(c)=0$ and $f''(c)>0$ give a local minimum

:::wdm
$$\begin{aligned}&f''(c)>0 &&\text{given}\\ &f''(x)>0\ \text{on an interval } I\ni c &&f''\text{ continuous}\\ &f'\ \text{increasing on } I &&\text{Corollary 3 for }f'\\ &f'<0 \text{ left of } c,\ f'>0 \text{ right of } c &&f'(c)=0\\ &\text{local minimum at } c &&\text{First Derivative Test}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&f''(c)>0\\ &\qquad\class{rsn}{\scriptstyle \text{given}}\\ &f''(x)>0\ \text{on an interval } I\ni c\\ &\qquad\class{rsn}{\scriptstyle f''\text{ continuous}}\\ &f'\ \text{increasing on } I\\ &\qquad\class{rsn}{\scriptstyle \text{Corollary 3 for }f'}\\ &f'<0 \text{ left of } c,\ f'>0 \text{ right of } c\\ &\qquad\class{rsn}{\scriptstyle f'(c)=0}\\ &\text{local minimum at } c\\ &\qquad\class{rsn}{\scriptstyle \text{First Derivative Test}}\end{aligned}$$
:::

Every line uses only the interval $I$ near $c$. Nothing in it speaks about points far from $c$.
:::

![A ball balanced at the top of a navy hill, a flat bar touching the hill under it.](assets/teach-hill.jpg)

:::check
$f'(4)=0$ and $f''(4)=-3$. What does $f$ have at $x=4$?
(a) a local maximum  (b) a local minimum  (c) no extreme value  (d) a global minimum
:::

:::ans Check
**(a)** $f'(4)=0$ and $f''(4)<0$: local maximum.
:::

When $f''(c)=0$, the **test fails**: ==it gives no answer, and a different method (the First Derivative Test) must decide.== Thomas shows three functions with $f'(0)=f''(0)=0$: $x^{4}$ has a local minimum at 0, $-x^{4}$ a local maximum, and $x^{3}$ neither.

![Three small curves side by side: a flat-bottomed cup, a flat-topped hill, and a curve that flattens and keeps rising.](assets/term-cues/test-fails.jpg){cue}

:::check
$h'(0)=0$ and $h''(0)=0$. What does $h$ have at $0$?
(a) cannot tell from these two  (b) a local minimum  (c) a local maximum  (d) no extreme value
:::

:::ans Check
**(a)** With $f''=0$ the test fails; $x^{4}$, $-x^{4}$ and $x^{3}$ give all three cases.
:::

**Local, not global.** The test looks only near $c$, so it never promises the lowest value of the whole function. Take $f(x)=x^{3}-3x$. At $x=1$: $f'(1)=0$ and $f''(1)=6>0$, so there is a local minimum, with value $f(1)=-2$. But $f(-3)=-27+9=-18$, which is lower. As $x\to-\infty$, $f(x)\to-\infty$: $f$ has **no** global minimum at all.

:::graph cubic|Move along y = x³ − 3x
graph
:::

:::check
$f(x)=x^{3}-3x$. What does $f$ have at $x=-1$?
(a) a local maximum  (b) a local minimum  (c) a global maximum  (d) no extreme value
:::

:::ans Check
**(a)** $f'(-1)=0$ and $f''(-1)=-6<0$; $f\to+\infty$ as $x\to\infty$, so not global.
:::

:::check msq
$q:\mathbb{R}\to\mathbb{R}$ is twice differentiable, $q'(5)=0$ and $q''(5)=2$. Which statements are **always** true?
(a) $q$ has a local minimum at 5  (b) $q$ has a global minimum at 5  (c) $q(x)\ge q(5)$ for $x$ near 5  (d) $q(x)\ge q(5)$ for every $x$
:::

:::ans Check
**(a), (c)** (c) is what "local minimum" means. Nothing is known far from 5, so (b) and (d) are not sure.
:::

:::check
$p(x)=x^{4}-4x^{3}$ has $p'(x)=4x^{2}(x-3)$ and $p''(x)=12x^{2}-24x$. What does the Second Derivative Test say at $x=0$?
(a) it fails, $p''(0)=0$  (b) a local minimum  (c) a local maximum  (d) a global minimum
:::

:::ans Check
**(a)** $p''(0)=0$.
:::

:::check
For the same $p'(x)=4x^{2}(x-3)$, what does the First Derivative Test say at $x=0$?
(a) no extreme value  (b) a local minimum  (c) a local maximum  (d) the test fails
:::

:::ans Check
**(a)** $4x^{2}\ge0$ and $x-3<0$ near 0, so $p'<0$ on both sides: no sign change.
:::

:::card Classify a point where f′ = 0
1. **Find the critical points.** Solve $f'(x)=0$ (and note where $f'$ does not exist). Example: $f'=3x^{2}-3$ gives $x=\pm1$.
2. **Second Derivative Test.** $f''(c)>0$: local minimum; $f''(c)<0$: local maximum. Example: $f''(1)=6>0$, local minimum at 1.
3. **If $f''(c)=0$, use the signs of $f'$.** $-$ to $+$: minimum; $+$ to $-$: maximum; no change: neither. Example: $x^{3}$ at 0, no change, neither.
4. **Local is not global.** Compare with far values and with the ends of the graph. Example: $x^{3}-3x$ has a local minimum $-2$ at 1 but $f(-3)=-18$.
:::

### Practice
:::card Classify a point where f′ = 0
1. **Find the critical points.** Example: $f'=3x^{2}-3$ gives $x=\pm1$.
2. **Second Derivative Test.** Example: $f''(1)=6>0$, local minimum at 1.
3. **If $f''(c)=0$, use the signs of $f'$.** Example: $x^{3}$ at 0, no change, neither.
4. **Local is not global.** Example: $x^{3}-3x$ has a local minimum $-2$ at 1 but $f(-3)=-18$.
:::

:::pq MSQ|A,C,D|Practice 1
Let $f(x)=4x^{3}-x^{4}$, $x\in\mathbb{R}$. Which of the following statements is/are correct?

- (A) $f$ has a local maximum at $x=3$
- (B) $f$ has a local minimum at $x=0$
- (C) The Second Derivative Test fails at $x=0$
- (D) $f$ has a global maximum at $x=3$
:::

:::ans Solution
**Critical points.** $f'(x)=12x^{2}-4x^{3}=4x^{2}(3-x)=0$ at $x=0$ and $x=3$. **Second derivative.** $f''(x)=24x-12x^{2}$: $f''(3)=72-108=-36<0$, a local maximum at 3, so (A). $f''(0)=0$: the test fails, so (C). **Signs of $f'$ at 0.** $4x^{2}\ge0$ and $3-x>0$ near 0, so $f'>0$ on both sides: no extreme value at 0, and (B) is false. **Global.** $f'>0$ for all $x<3$ ($x\ne0$) and $f'<0$ for $x>3$: $f$ rises up to 3 and falls after it, so $f(3)=27$ is the largest value, and (D) holds. Answer **(A), (C), (D)**.
:::

:::pq NAT|-2|Practice 2
Let $f(x)=x^{4}-2x^{2}$, $x\in\mathbb{R}$. The sum of all the **local minimum values** of $f$ is ______.

:::

:::ans Solution
**Critical points.** $f'(x)=4x^{3}-4x=4x(x-1)(x+1)=0$ at $x=-1,\,0,\,1$. **Second Derivative Test.** $f''(x)=12x^{2}-4$: $f''(\pm1)=8>0$, local minima at $\pm1$; $f''(0)=-4<0$, a local maximum at 0. **Values.** $f(1)=1-2=-1$ and $f(-1)=-1$. The sum of the local minimum values is $-1+(-1)=\mathbf{-2}$.
:::

:::pq MCQ|D|Practice 3
$g:\mathbb{R}\to\mathbb{R}$ is twice differentiable, with $g'(2)=0$ and $g''(2)=0$. Which of the following is **necessarily** true?

- (A) $g$ has a local minimum at $x=2$
- (B) $g$ has a local maximum at $x=2$
- (C) $g$ has neither extreme at $x=2$
- (D) None of the other three is certain
:::

:::ans Solution
**The test fails when $g''(2)=0$.** Shift Thomas's three examples to 2: $(x-2)^{4}$ has a local minimum at 2, $-(x-2)^{4}$ a local maximum, and $(x-2)^{3}$ neither. All three have $g'(2)=g''(2)=0$. Each of (A), (B), (C) is false for one of them, so **(D)**.
:::

:::pq MCQ|A|Practice 4
Let $f(x)=x^{3}-12x+1$, $x\in\mathbb{R}$. At $x=2$, the function $f$ has

- (A) a local minimum, not a global one
- (B) a global minimum on all of $\mathbb{R}$
- (C) a local maximum, not a global one
- (D) no local or global extreme value
:::

:::ans Solution
**Second Derivative Test.** $f'(x)=3x^{2}-12=0$ at $x=\pm2$, and $f''(x)=6x$, so $f''(2)=12>0$: a local minimum at 2, with $f(2)=8-24+1=-15$. **Not global.** $f(-5)=-125+60+1=-64<-15$, and $f(x)\to-\infty$ as $x\to-\infty$, so there is no global minimum. Answer **(A)**.
:::


### GATE answer key
:::solution 2024 Q.15 · A
Second Derivative Test (Thomas, Theorem 5). Even without continuity of $f''$: $f''(x^*)=\lim_{x\to x^*}\dfrac{f'(x)-f'(x^*)}{x-x^*}=\lim_{x\to x^*}\dfrac{f'(x)}{x-x^*}>0$, so near $x^*$ the slope $f'(x)$ has the sign of $x-x^*$: negative on the left, positive on the right. By the First Derivative Test $f$ has a local minimum at $x^*$. Global is not promised: $x^{3}-3x$ at $x=1$.

Answer **(A)**.
:::


## A curve that only bends upward {disc=Calculus & Optimization | q=GATE DA 2025 · Q.51}

:::exam GATE DA 2025 · Q.51 · MSQ · paper p. 27

Let $f:\mathbb{R}\to\mathbb{R}$ be a twice-differentiable function and suppose its second derivative satisfies $f''(x)>0$ for all $x\in\mathbb{R}$. Which of the following statements is/are **ALWAYS** correct?

- (A) $f$ has a local minima
- (B) There does not exist $x$ and $y$, $x\ne y$, such that $f'(x)=f'(y)=0$
- (C) $f$ has at most one global minimum
- (D) $f$ has at most one local minimum

:::

### A slope that only grows

A function $g$ is **strictly increasing** on an interval if ==a larger input always gives a larger output: $x_1<x_2$ implies $g(x_1)<g(x_2)$.== Its graph rises all the way from left to right, with no flat part and no drop.

![A staircase where every step is higher than the one before it, climbing from left to right.](assets/term-cues/strictly-increasing.jpg){cue}

:::check
$g$ is strictly increasing, and $g(2)=5$. Which value can $g(3)$ take?
(a) 6  (b) 5  (c) 4  (d) −1
:::

:::ans Check
**(a)** $3>2$ forces $g(3)>5$; only 6 is.
:::

How do we know that a function increases without checking every pair of points? Thomas uses the **Mean Value Theorem**: if $g$ is continuous on $[a,b]$ and differentiable on $(a,b)$, then ==some point $c$ between $a$ and $b$ has a tangent parallel to the chord: $g(b)-g(a)=g'(c)(b-a)$.==

![A curved arch with a straight chord between its two ends, and a tangent line touching the arch at one point, parallel to the chord.](assets/term-cues/mean-value.jpg){cue}

:::look Positive slope everywhere gives a rising graph (Thomas, Corollary 3)

:::wdm
$$\begin{aligned}&x_1<x_2,\ g'>0\ \text{everywhere} &&\text{given}\\ &g(x_2)-g(x_1)=g'(c)\,(x_2-x_1) &&\text{Mean Value Theorem}\\ &g'(c)>0,\quad x_2-x_1>0 &&\text{both factors positive}\\ &g(x_2)>g(x_1) &&\text{so } g \text{ is strictly increasing}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&x_1<x_2,\ g'>0\ \text{everywhere}\\ &\qquad\class{rsn}{\scriptstyle \text{given}}\\ &g(x_2)-g(x_1)=g'(c)\,(x_2-x_1)\\ &\qquad\class{rsn}{\scriptstyle \text{Mean Value Theorem}}\\ &g'(c)>0,\quad x_2-x_1>0\\ &\qquad\class{rsn}{\scriptstyle \text{both factors positive}}\\ &g(x_2)>g(x_1)\\ &\qquad\class{rsn}{\scriptstyle \text{so } g \text{ is strictly increasing}}\end{aligned}$$
:::

:::

:::check
$g'(x)=x^{2}+1$ for every $x$. Which statement is true?
(a) $g$ is strictly increasing  (b) $g$ is strictly decreasing  (c) $g$ has a local maximum  (d) $g$ is constant somewhere
:::

:::ans Check
**(a)** $g'=x^{2}+1>0$ everywhere.
:::

**Use the same corollary on $f'$.** The derivative of $f'$ is $f''$. So ==$f''>0$ everywhere makes $f'$ strictly increasing everywhere==: the slope of the tangent grows as we move to the right.

![A row of tangent sticks along a bowl, each stick tilted a little more steeply upward than the stick to its left.](assets/term-cues/growing-slope.jpg){cue}

:::check
$f''(x)>0$ for every $x$, and $f'(0)=0$. What is the sign of $f'(2)$?
(a) positive  (b) negative  (c) zero  (d) unknown sign
:::

:::ans Check
**(a)** $f'$ is strictly increasing, so $f'(2)>f'(0)=0$.
:::

A strictly increasing function **takes each value at most once**. If it took the value $v$ at two inputs $x_1<x_2$, then $g(x_1)<g(x_2)$ would give $v<v$, which is impossible. ==At most once means once or not at all.==

![A rising line crosses a level water line at exactly one point; a second rising line stays above the water and never crosses it.](assets/term-cues/at-most-once.jpg){cue}

:::check
$g$ is strictly increasing on $\mathbb{R}$. How many solutions can $g(x)=0$ have?
(a) zero or one  (b) exactly one  (c) exactly two  (d) any number
:::

:::ans Check
**(a)** At most once: once, or never (e.g. $g(x)=e^{x}$ never reaches 0).
:::

:::check msq
$f''(x)>0$ for every real $x$. Which statements are always true?
(a) $f'$ is strictly increasing  (b) $f'(x)=0$ for at most one $x$  (c) $f'(x)=0$ for exactly one $x$  (d) $f'(x)>0$ for every $x$
:::

:::ans Check
**(a), (b)** (c) and (d) fail for $e^{x}$ and $x^{2}$ respectively: $e^{x}$ has no zero of $f'$, and $x^{2}$ has $f'(-1)<0$.
:::

### Chords above, tangents below

Boyd defines convexity with chords. A **chord** is the straight segment between two points $(x,f(x))$ and $(y,f(y))$ of the graph. $f$ is **convex** if ==every chord lies on or above the graph between its two ends:==

$$f(\theta x+(1-\theta)y)\le\theta f(x)+(1-\theta)f(y)\quad\text{for all }x,y\text{ and }0\le\theta\le1.\qquad(1)$$

Here $\theta x+(1-\theta)y$ is a point between $x$ and $y$, and the right side is the height of the chord above that point.

![A bowl curve with a straight stick laid across it from one rim point to another; the stick stays above the curve.](assets/term-cues/convex.jpg){cue}

:::check
$f(x)=x^{2}$, $x=0$, $y=2$, $\theta=\tfrac12$. What are the left and right sides of (1)?
(a) 1 and 2  (b) 2 and 1  (c) 1 and 1  (d) 4 and 2
:::

:::ans Check
**(a)** Left: $f(1)=1$. Right: $\tfrac12\cdot0+\tfrac12\cdot4=2$.
:::

$f$ is **strictly convex** if ==the inequality (1) is strict ($<$) whenever $x\ne y$ and $0<\theta<1$==: the chord is strictly above the graph between its ends and touches it only at the ends. A straight line is convex but not strictly convex: its chords lie on the graph.

![A bowl with a stick across it touching only at its two ends, next to a straight ramp with a stick lying flat along it.](assets/term-cues/strictly-convex.jpg){cue}

Boyd's second-order condition: ==if $f''(x)>0$ for all $x$ (on an interval), then $f$ is strictly convex.== The converse is not true: $f(x)=x^{4}$ is strictly convex, but $f''(0)=0$.

:::check
Which function on $\mathbb{R}$ is convex but **not** strictly convex?
(a) $3x+1$  (b) $x^{2}$  (c) $e^{x}$  (d) $x^{4}$
:::

:::ans Check
**(a)** The chords of a line lie on the line itself.
:::

**Tangents stay below.** For a differentiable function, Boyd's first-order condition says that $f$ is convex exactly when

$$f(y)\ge f(x)+f'(x)(y-x)\quad\text{for all }x,y,\qquad(2)$$

and strictly convex exactly when the inequality is strict for $y\ne x$. The right side of (2) is the **tangent line** at $x$, evaluated at $y$. So ==the tangent line at any point lies below the whole graph, not only near the point.== Boyd: "from local information about a convex function ... we can derive global information."

![A bowl curve with one straight tangent line touching it at a single point; the whole bowl stays above the line.](assets/term-cues/tangent-below.jpg){cue}

![A convex curve with a chord above it between two points and a tangent line below it, touching at one point.](assets/setup-chord-tangent.pdf)

:::check
$f$ is strictly convex and differentiable, $f(1)=2$ and $f'(1)=3$. Which value can $f(2)$ take?
(a) 6  (b) 5  (c) 4  (d) 2
:::

:::ans Check
**(a)** By (2), $f(2)>2+3\cdot1=5$; only 6 is above 5.
:::

A **stationary point** is a point $x^*$ where ==$f'(x^*)=0$: the tangent there is horizontal.==

![A bowl with a flat horizontal ruler touching it at its lowest point.](assets/term-cues/stationary-point.jpg){cue}

:::look A stationary point of a strictly convex function is the lowest point

:::wdm
$$\begin{aligned}&f(y)>f(x^*)+f'(x^*)(y-x^*)\ \ (y\ne x^*) &&\text{strict form of (2)}\\ &f'(x^*)=0 &&\text{stationary point}\\ &f(y)>f(x^*)\ \text{ for every } y\ne x^* &&\text{the tangent is flat}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&f(y)>f(x^*)+f'(x^*)(y-x^*)\ \ (y\ne x^*)\\ &\qquad\class{rsn}{\scriptstyle \text{strict form of (2)}}\\ &f'(x^*)=0\\ &\qquad\class{rsn}{\scriptstyle \text{stationary point}}\\ &f(y)>f(x^*)\ \text{ for every } y\ne x^*\\ &\qquad\class{rsn}{\scriptstyle \text{the tangent is flat}}\end{aligned}$$
:::

So $x^*$ is the **only** point where $f$ takes its smallest value: a global minimum, and the only one.
:::

![Two balls roll from the two rims of one bowl to the same single lowest point.](assets/teach-one-bottom.jpg)

:::check
$f$ is strictly convex and $f'(4)=0$. Which statement is true?
(a) $f(x)>f(4)$ for every $x\ne4$  (b) $f(x)<f(4)$ for every $x\ne4$  (c) $f$ has a maximum at 4  (d) $f(4)=0$ at that point
:::

:::ans Check
**(a)** The flat tangent at 4 lies strictly below the graph elsewhere.
:::

### What f″ > 0 does not promise

**There may be no lowest point at all.** $f(x)=e^{x}$ has $f''(x)=e^{x}>0$ for every $x$. But $f'(x)=e^{x}>0$ is never 0, so $f$ has no stationary point, and by Thomas's Theorem 2 (a local extreme value at an interior point needs $f'=0$) it has **no local minimum**. The values get closer and closer to 0 as $x\to-\infty$ but never reach it: ==a function can bend upward everywhere and still have **no minimum**.==

![A curve that rises steeply on the right and flattens towards a floor line on the left; a ball rolls away to the left and never stops.](assets/term-cues/no-minimum.jpg){cue}

![A teal curve that flattens out to the left above a mustard floor line; a coral ball rolls off to the left.](assets/teach-no-bottom.jpg)

:::check
$f(x)=e^{-x}$. Which statement is true?
(a) $f''>0$, and $f$ has no minimum  (b) $f''>0$, and $f$ has a minimum  (c) $f''<0$, and $f$ has no minimum  (d) $f''<0$, and $f$ has a minimum
:::

:::ans Check
**(a)** $f''=e^{-x}>0$, and $f'=-e^{-x}<0$ is never 0.
:::

:::graph convex|Tangents of functions with f″ > 0
graph
:::

A **global minimizer** is a point $x^*$ with $f(x^*)\le f(x)$ for all $x$; the number $f(x^*)$ is the **global minimum value**. ==The value is always unique, but there can be many minimizers== (for example $f(x)=0$ for all $x$: every point is a minimizer). "At most one global minimum" therefore means at most one minimizing point. For a strictly convex function, two minimizers $x_1\ne x_2$ with the same value $m$ would give a chord at height $m$ strictly above the graph, so the graph would dip below $m$ between them: impossible.

![Two flat dips of equal depth on a wavy road, each holding one ball, next to a single bowl holding one ball.](assets/term-cues/global-minimizer.jpg){cue}

:::check
$h(x)=(x^{2}-1)^{2}$ has $h(-1)=h(1)=0$ and $h(x)\ge0$. How many global minimizers does $h$ have?
(a) two  (b) one  (c) none  (d) four
:::

:::ans Check
**(a)** $x=-1$ and $x=1$ both give the smallest value 0.
:::

:::check
Why is $h(x)=(x^{2}-1)^{2}$ from check 11 **not** a counterexample to "at most one global minimizer when $f''>0$ everywhere"?
(a) $h''(0)<0$, so $h''>0$ fails  (b) $h$ has no minimizer  (c) $h$ is a polynomial  (d) $h$ has a corner
:::

:::ans Check
**(a)** $h''(x)=12x^{2}-4$, so $h''(0)=-4<0$: the condition fails.
:::

**Local minima.** For a differentiable $f$ on $\mathbb{R}$, every local minimum is at a point where $f'=0$ (Theorem 2). With $f''>0$, $f'=0$ happens at most once. So $f$ has **at most one local minimum**, and if it has one, that point is also the global minimizer.

:::check msq
$f:\mathbb{R}\to\mathbb{R}$ has $f''(x)>0$ for all $x$, and $f'(a)=0$. Which statements are always true?
(a) $f$ has a local minimum at $a$  (b) $f(a)\le f(x)$ for every $x$  (c) $f'(b)=0$ for some $b\ne a$  (d) $f$ has a local maximum at $a$
:::

:::ans Check
**(a), (b)** $f'(a)=0$ and $f''(a)>0$ give a local minimum, which is the unique global minimizer; no second zero of $f'$ exists.
:::

:::check
$f''>0$ on $\mathbb{R}$, $f'(-1)=-2$ and $f'(3)=5$. Where is the global minimizer?
(a) between $-1$ and $3$  (b) left of $-1$  (c) right of $3$  (d) there is none
:::

:::ans Check
**(a)** $f'$ is continuous and goes from $-2$ to $5$, so it is 0 at one point between; that point is the minimizer.
:::

:::check
Boyd's warning: $f(x)=1/x^{2}$ on the domain $x\ne0$ has $f''(x)=6/x^{4}>0$ there. Why does the reasoning above not apply to it?
(a) its domain is not one interval  (b) $f''$ is not positive  (c) it is not differentiable  (d) it has two global minima
:::

:::ans Check
**(a)** The domain has a gap at 0; Corollary 3 and Boyd's condition need an interval.
:::

:::card What f″ > 0 on all of ℝ gives, and what it does not
1. **$f'$ is strictly increasing.** Corollary 3 applied to $f'$. Example: $f=x^{2}$, $f'=2x$ rises.
2. **$f'=0$ at most once.** A strictly increasing function takes 0 at most once. Example: $2x=0$ only at $x=0$.
3. **A stationary point is the unique global minimizer.** The tangent there is flat and lies below the graph. Example: $x^{2}$ at 0.
4. **So at most one local and one global minimum.** Any local minimum needs $f'=0$. Example: $x^{2}+e^{x}$ has exactly one.
5. **But a minimum need not exist.** $f'$ may never reach 0. Example: $e^{x}$ has $f'>0$ always and no minimum.
:::

### Practice
:::card What f″ > 0 on all of ℝ gives, and what it does not
1. **$f'$ is strictly increasing.** Example: $f=x^{2}$, $f'=2x$ rises.
2. **$f'=0$ at most once.** Example: $2x=0$ only at $x=0$.
3. **A stationary point is the unique global minimizer.** Example: $x^{2}$ at 0.
4. **So at most one local and one global minimum.** Example: $x^{2}+e^{x}$ has exactly one.
5. **But a minimum need not exist.** Example: $e^{x}$ has $f'>0$ always and no minimum.
:::

:::pq MSQ|A,B|Practice 1
Let $f(x)=e^{x}+x^{2}$, $x\in\mathbb{R}$. Which of the following statements is/are correct?

- (A) $f$ has exactly one local minimum
- (B) The minimizer of $f$ lies in $(-1,0)$
- (C) $f$ has a local maximum somewhere
- (D) $f'(x)=0$ has two real solutions
:::

:::ans Solution
**Second derivative.** $f''(x)=e^{x}+2>0$ for every $x$, so $f'(x)=e^{x}+2x$ is strictly increasing and has at most one zero. **A zero exists.** $f'(-1)=e^{-1}-2\approx-1.63<0$ and $f'(0)=1>0$; $f'$ is continuous, so it is 0 at one point $x^*$ in $(-1,0)$. **Classify.** $f'(x^*)=0$ and $f''(x^*)>0$: a local minimum, which is also the unique global minimizer. (A) and (B) hold. A local maximum would need another zero of $f'$, so (C) and (D) are false. Answer **(A), (B)**.
:::

:::pq MCQ|B|Practice 2
Which of the following functions $f:\mathbb{R}\to\mathbb{R}$ satisfies $f''(x)>0$ for all $x\in\mathbb{R}$ but has **no** global minimum?

- (A) $f(x)=x^{2}+1$
- (B) $f(x)=e^{-x}$
- (C) $f(x)=x^{4}+1$
- (D) $f(x)=e^{x}+e^{-x}$
:::

:::ans Solution
**Check $f''>0$ everywhere.** (A) $f''=2$; (B) $f''=e^{-x}$; (D) $f''=e^{x}+e^{-x}$: all positive. (C) $f''=12x^{2}$ is 0 at $x=0$, so (C) fails the condition. **Check for a minimum.** (A) has its minimum at 0, (D) at 0 (there $f'=e^{x}-e^{-x}=0$). (B) has $f'=-e^{-x}<0$ everywhere, so it decreases forever and approaches 0 without reaching it: no minimum. Answer **(B)**.
:::

:::pq MSQ|A,C|Practice 3
Let $f(x)=\dfrac{1}{x^{2}}$ on the domain $D=\{x\in\mathbb{R}:x\ne0\}$. Which of the following statements is/are correct?

- (A) $f''(x)>0$ for every $x\in D$
- (B) $f$ is a convex function on $D$
- (C) $f$ has no global minimum on $D$
- (D) $f'(x)=0$ for exactly one $x\in D$
:::

:::ans Solution
**Derivatives.** $f'(x)=-2x^{-3}$ and $f''(x)=6x^{-4}>0$ on $D$: (A) holds. **Convex?** Boyd requires the domain to be convex (one interval); $D$ has a gap at 0. The chord from $(-1,1)$ to $(1,1)$ passes over $x=0$, which is not in $D$, and points near 0 have $f$ huge, far above the chord: (B) is false (Boyd, Remark 3.1). **Minimum.** $f(x)>0$ and $f(x)\to0$ as $|x|\to\infty$, but 0 is never reached: (C) holds. $f'=-2/x^{3}$ is never 0: (D) is false. Answer **(A), (C)**.
:::

:::pq NAT|-5|Practice 4
Let $f(x)=x^{4}+2x^{2}-8x$, $x\in\mathbb{R}$. The minimum value of $f$ on $\mathbb{R}$ is ______.

:::

:::ans Solution
**Second derivative.** $f''(x)=12x^{2}+4>0$ for every $x$, so a stationary point, if it exists, is the unique global minimizer. **Stationary point.** $f'(x)=4x^{3}+4x-8=4(x^{3}+x-2)=4(x-1)(x^{2}+x+2)$. The quadratic $x^{2}+x+2$ has discriminant $1-8<0$, so $x=1$ is the only zero. **Value.** $f(1)=1+2-8=\mathbf{-5}$.
:::


### GATE answer key
:::solution 2025 Q.51 · B, C, D
(B): $f''>0$ makes $f'$ strictly increasing (Corollary 3 on $f'$), so $f'$ is 0 at most once. (C): at a stationary point $x^*$, $f(y)>f(x^*)$ for all $y\ne x^*$ (strict first-order condition), so there is at most one global minimizer. (D): every local minimum has $f'=0$ (Theorem 2), and that happens at most once. (A) fails for $e^{x}$.

Answer **(B), (C), (D)**.
:::


## At least one is one minus none {disc=Probability & Statistics | q=GATE DA 2025 · Q.45}

:::exam GATE DA 2025 · Q.45 · MCQ · paper p. 24

A random experiment consists of throwing 100 fair dice, each die having six faces numbered 1 to 6. An event $A$ represents the set of all outcomes where at least one of the dice shows a 1. Then, $P(A)=$

- (A) $0$
- (B) $1$
- (C) $1-\left(\dfrac{5}{6}\right)^{100}$
- (D) $\left(\dfrac{5}{6}\right)^{100}$

:::

### Outcomes, events and the opposite event

The **sample space** $\Omega$ (capital omega) of an experiment is ==the set of all its possible outcomes.== Rice: throw a coin twice and record the faces, and $\Omega=\{hh,\,ht,\,th,\,tt\}$. Throw two dice, and each outcome is an ordered pair (first die, second die), from $(1,1)$ to $(6,6)$.

![A tray holding every possible pair of two small tiles, laid out in a full square grid.](assets/term-cues/sample-space.jpg){cue}

:::check
A coin is thrown three times and the faces are recorded in order. How many outcomes does $\Omega$ have?
(a) 8  (b) 6  (c) 3  (d) 9
:::

:::ans Check
**(a)** $2\times2\times2=8$.
:::

An **event** is ==a set of outcomes, a part of $\Omega$.== The event *happens* when the outcome of the experiment is one of its members. "At least one head in two throws" is the event $\{hh,\,ht,\,th\}$.

![The same square grid of tile pairs with a few cells circled together as one group.](assets/term-cues/event.jpg){cue}

:::check
Two coins are thrown. Which set is the event "exactly one head"?
(a) $\{ht,\,th\}$  (b) $\{hh,\,ht\}$  (c) $\{hh\}$  (d) $\{ht,\,th,\,hh\}$
:::

:::ans Check
**(a)** One head and one tail, in either order.
:::

The **complement** $A^{c}$ of an event $A$ is ==the event that $A$ does not happen: all the outcomes of $\Omega$ that are not in $A$.== $A$ and $A^{c}$ have no outcome in common, and together they make up all of $\Omega$.

![A square split into a small coloured patch and the rest of the square in a second colour; together they fill the square.](assets/term-cues/complement.jpg){cue}

:::check
Two coins are thrown, and $A$ = "at least one head". What is $A^{c}$?
(a) $\{tt\}$  (b) $\{hh\}$  (c) $\{ht,\,th\}$  (d) $\{tt,\,ht\}$
:::

:::ans Check
**(a)** The only outcome with no head is $tt$.
:::

Rice's **Property A** follows from the axioms of probability ($P(\Omega)=1$, and $P(A\cup B)=P(A)+P(B)$ when $A$ and $B$ have no common outcome):

:::look The complement rule (Rice, Property A)

:::wdm
$$\begin{aligned}&A\cap A^{c}=\varnothing,\quad A\cup A^{c}=\Omega &&\text{no overlap, all outcomes}\\ &P(A)+P(A^{c})=P(\Omega) &&\text{third axiom}\\ &P(A)+P(A^{c})=1 &&\text{first axiom}\\ &P(A^{c})=1-P(A) &&\text{rearrange}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&A\cap A^{c}=\varnothing,\quad A\cup A^{c}=\Omega\\ &\qquad\class{rsn}{\scriptstyle \text{no overlap, all outcomes}}\\ &P(A)+P(A^{c})=P(\Omega)\\ &\qquad\class{rsn}{\scriptstyle \text{third axiom}}\\ &P(A)+P(A^{c})=1\\ &\qquad\class{rsn}{\scriptstyle \text{first axiom}}\\ &P(A^{c})=1-P(A)\\ &\qquad\class{rsn}{\scriptstyle \text{rearrange}}\end{aligned}$$
:::

:::

:::check
$P(A)=0.37$. What is $P(A^{c})$?
(a) 0.63  (b) 0.37  (c) 1.37  (d) 0.137
:::

:::ans Check
**(a)** $1-0.37=0.63$.
:::

When all $N$ outcomes of a finite $\Omega$ have the same probability, they are **equally likely**, and ==$P(A)=\dfrac{\text{number of outcomes in }A}{N}$.== "Fair" dice and coins give equally likely outcomes. Rice warns that this count works **only** when the outcomes are equally likely.

![Six equal blocks, all the same size, one on each of six identical stands.](assets/term-cues/equally-likely.jpg){cue}

:::check
Two fair coins are thrown. What is $P(\text{at least one head})$?
(a) $\tfrac34$  (b) $\tfrac12$  (c) $\tfrac14$  (d) $1$
:::

:::ans Check
**(a)** $\{hh,ht,th\}$ has 3 of the 4 outcomes.
:::

To count the outcomes, use the **multiplication principle** (Rice §1.4.1): ==if one step has $n_1$ results and the next has $n_2$, the two together have $n_1n_2$ results==; for $k$ steps, $n_1n_2\cdots n_k$. Two dice: $6\times6=36$ outcomes. $k$ dice: $6^{k}$ outcomes.

![A branching tree: one trunk splits into three branches, and each branch splits again into two twigs, six twig tips in all.](assets/term-cues/multiplication-principle.jpg){cue}

![The 36 outcomes of two dice as a 6 by 6 grid; the 25 cells with no 1 on either die are shaded, and the 11 cells in the first row and first column hold a 1.](assets/setup-two-dice.pdf)

:::see Count "no 1" with the multiplication principle
**Two dice.** Each die must show 2, 3, 4, 5 or 6: $5\times5=25$ outcomes with no 1, out of $36$.

<->

$P(\text{no 1})=\dfrac{25}{36}$, and $P(\text{at least one 1})=1-\dfrac{25}{36}=\dfrac{11}{36}$.

In the grid: 25 shaded cells; the first row and first column hold $6+6-1=11$ cells.
:::

:::check
Three fair dice are thrown. How many outcomes show **no 6** on any die?
(a) 125  (b) 216  (c) 15  (d) 180
:::

:::ans Check
**(a)** Each die has 5 faces that are not 6: $5^{3}=125$.
:::

:::check
Three fair dice are thrown. What is $P(\text{no 6 on any die})$?
(a) $\tfrac{125}{216}$  (b) $\tfrac{15}{216}$  (c) $\tfrac{91}{216}$  (d) $\tfrac{1}{216}$
:::

:::ans Check
**(a)** $125/6^{3}=125/216$.
:::

### Independent dice

Two events $A$ and $B$ are **independent** if ==$P(A\cap B)=P(A)\,P(B)$.== Rice: intuitively, knowing that one has happened gives no information about the other. $A\cap B$ is the event that **both** happen.

![Two separate spinners side by side, not connected; each spins on its own.](assets/term-cues/independent.jpg){cue}

:::see Rice's card example
One card is drawn from a deck of 52. $A$ = "an ace", $D$ = "a diamond".

<->

$P(A)=\dfrac{4}{52}=\dfrac1{13}$, $P(D)=\dfrac14$, and $A\cap D$ = "the ace of diamonds", $P(A\cap D)=\dfrac1{52}$.

<->

$\dfrac1{13}\cdot\dfrac14=\dfrac1{52}$: the product rule holds, so $A$ and $D$ are independent.
:::

:::check
$P(A)=0.5$, $P(B)=0.4$, and $A$ and $B$ are independent. What is $P(A\cap B)$?
(a) 0.2  (b) 0.9  (c) 0.1  (d) 0.45
:::

:::ans Check
**(a)** $0.5\times0.4=0.2$.
:::

For more than two events, independence of each pair is not enough. Events $A_1,\dots,A_n$ are **mutually independent** if ==for every group of them, the probability that all in the group happen is the product of their probabilities.== Rice shows two coin throws with $A$ = "head first", $B$ = "head second", $C$ = "exactly one head": each pair is independent, but $P(A\cap B\cap C)=0\ne\tfrac18$.

![Many separate spinners in a row, none connected to any other.](assets/term-cues/mutually-independent.jpg){cue}

:::check
Two fair coins: $A$ = "head first", $B$ = "head second", $C$ = "exactly one head". What is $P(A\cap B\cap C)$?
(a) 0  (b) $\tfrac18$  (c) $\tfrac14$  (d) $\tfrac12$
:::

:::ans Check
**(a)** "Head first and head second" is $hh$, which has two heads, so $C$ fails: the three cannot happen together.
:::

Separate throws of fair dice are mutually independent: one die does not affect another. So the probability that **every** die avoids a face is a product of equal factors.

:::look Two ways to get P(no 1 on n dice)

:::wdm
$$\begin{aligned}&P(\text{die } i\text{ shows no 1})=\tfrac56 &&\text{5 faces of 6}\\ &P(\text{no 1 on all } n)=\tfrac56\cdot\tfrac56\cdots\tfrac56=\left(\tfrac56\right)^{n} &&\text{mutual independence}\\ &\text{check: }\frac{5^{n}}{6^{n}}=\left(\tfrac56\right)^{n} &&\text{multiplication principle}\end{aligned}$$
:::
:::ndm
$$\begin{aligned}&P(\text{die } i\text{ shows no 1})=\tfrac56\\ &\qquad\class{rsn}{\scriptstyle \text{5 faces of 6}}\\ &P(\text{no 1 on all } n)=\tfrac56\cdot\tfrac56\cdots\tfrac56=\left(\tfrac56\right)^{n}\\ &\qquad\class{rsn}{\scriptstyle \text{mutual independence}}\\ &\text{check: }\frac{5^{n}}{6^{n}}=\left(\tfrac56\right)^{n}\\ &\qquad\class{rsn}{\scriptstyle \text{multiplication principle}}\end{aligned}$$
:::

:::

:::check
Four fair dice are thrown. What is $P(\text{no die shows }1)$?
(a) $\left(\tfrac56\right)^{4}$  (b) $\left(\tfrac16\right)^{4}$  (c) $\tfrac46$  (d) $1-\left(\tfrac56\right)^{4}$
:::

:::ans Check
**(a)** Each die avoids 1 with probability $\tfrac56$, independently.
:::

:::check msq
Ten fair coins are thrown. Which expressions equal $P(\text{all ten show tails})$?
(a) $\left(\tfrac12\right)^{10}$  (b) $\tfrac{1}{2^{10}}$  (c) $\tfrac{10}{2}$  (d) $1-\left(\tfrac12\right)^{10}$
:::

:::ans Check
**(a), (b)** Both are $\tfrac{1}{1024}$; (d) is the chance of at least one head.
:::

### At least one is one minus none

The event **at least one** ("at least one die shows a 1") ==happens when one, two, or more of the parts succeed.== It has many cases: exactly one, exactly two, …, all of them. Counting them one by one is long.

![A row of cups, some with a ball inside; a ring is drawn round the whole row because at least one cup holds a ball.](assets/term-cues/at-least-one.jpg){cue}

**Its complement has one case only.** "Not at least one 1" means "no die shows a 1": every die shows 2 to 6. So

$$P(\text{at least one})=1-P(\text{none}).\qquad(1)$$

![A long row of ten navy dice; every die shows two or more pips, none shows a single pip.](assets/teach-no-ones.jpg)

:::check
Two fair dice are thrown. What is $P(\text{at least one 6})$?
(a) $\tfrac{11}{36}$  (b) $\tfrac{12}{36}$  (c) $\tfrac{25}{36}$  (d) $\tfrac{1}{36}$
:::

:::ans Check
**(a)** $1-\tfrac{25}{36}=\tfrac{11}{36}$.
:::

!!Do not add the chances of the parts.!! Each die shows a 1 with probability $\tfrac16$, but $P(\text{at least one 1 on two dice})\ne\tfrac16+\tfrac16$: the outcome $(1,1)$ would be counted twice. With 100 dice, adding would give $\tfrac{100}{6}>1$, which no probability can be. Rice uses the same argument against adding small risks.

:::check
A student says "with 12 dice, $P(\text{at least one 1})=12\cdot\tfrac16=2$". What is wrong?
(a) overlaps are counted many times  (b) the dice are not independent  (c) $\tfrac16$ is the wrong chance  (d) nothing, it is right
:::

:::ans Check
**(a)** Outcomes with two or more 1s are counted several times, so the sum can pass 1.
:::

Rice's **series system** works the same way. A system of $n$ parts in a line fails ==if any one part fails==. With mutually independent parts that each fail with probability $p$, the system works only if all parts work, with probability $(1-p)^{n}$, so

$$P(\text{system fails})=1-(1-p)^{n}.\qquad(2)$$

![A chain of five links in a row; one cracked link is enough to break the chain.](assets/term-cues/series-system.jpg){cue}

:::check
A series system has 10 independent parts, each failing with probability 0.05. Rice: $0.95^{10}\approx0.60$. What is $P(\text{system fails})$?
(a) about 0.40  (b) about 0.60  (c) exactly 0.50  (d) exactly 0.05
:::

:::ans Check
**(a)** $1-0.60=0.40$.
:::

**How small is "none" for many dice?** Each extra die multiplies $P(\text{none})$ by $\tfrac56$, so it shrinks by the same fraction each time. $\left(\tfrac56\right)^{10}\approx0.16$, $\left(\tfrac56\right)^{50}\approx1.1\times10^{-4}$, and $\left(\tfrac56\right)^{100}\approx1.2\times10^{-8}$.

![A row of mustard bars, each shorter than the one to its left by the same fraction, ending in a very short coral bar.](assets/teach-shrink.jpg)

:::graph dice|P(at least one 1) with n dice
graph
:::

!!Very close to 1 is not 1.!! The outcome "all 100 dice show 6" is possible and has no 1, so $P(\text{none})>0$ and $P(\text{at least one})<1$. A probability is 1 only for an event that contains every outcome.

:::check
Five fair dice are thrown. Use $\left(\tfrac56\right)^{5}\approx0.402$. What is $P(\text{at least one 1})$, to two decimal places?
(a) 0.60  (b) 0.40  (c) 0.83  (d) 0.17
:::

:::ans Check
**(a)** $1-0.402=0.598\approx0.60$.
:::

:::check msq
Eight fair coins are thrown, and $H$ = "at least one head". Which statements are true?
(a) $P(H)=1-\left(\tfrac12\right)^{8}$  (b) $P(H)<1$  (c) $P(H)=8\cdot\tfrac12$  (d) $P(H^{c})=0$
:::

:::ans Check
**(a), (b)** "All tails" can happen, so $P(H)<1$ and $P(H^{c})=\tfrac{1}{256}\ne0$; (c) adds the parts and gives 4.
:::

:::card P(at least one), step by step
1. **Name the complement.** "Not at least one" is "none". Example: not (at least one 1) = every die shows 2 to 6.
2. **Find P(none).** Count with the multiplication principle, or multiply independent chances. Example: $\left(\tfrac56\right)^{n}$ for $n$ dice.
3. **Subtract from 1.** $P(\text{at least one})=1-P(\text{none})$. Example: two dice give $1-\tfrac{25}{36}=\tfrac{11}{36}$.
4. **Never add the parts.** Adding counts overlaps again and can pass 1. Example: $100\cdot\tfrac16>1$.
5. **Close to 1 is not 1.** If "none" can happen, $P(\text{at least one})<1$. Example: $\left(\tfrac56\right)^{100}>0$.
:::

### Practice
:::card P(at least one), step by step
1. **Name the complement.** Example: not (at least one 1) = every die shows 2 to 6.
2. **Find P(none).** Example: $\left(\tfrac56\right)^{n}$ for $n$ dice.
3. **Subtract from 1.** Example: two dice give $1-\tfrac{25}{36}=\tfrac{11}{36}$.
4. **Never add the parts.** Example: $100\cdot\tfrac16>1$.
5. **Close to 1 is not 1.** Example: $\left(\tfrac56\right)^{100}>0$.
:::

:::pq NAT|230|Practice 1
Each item made by a machine is defective with probability 0.01, independently of the other items. The smallest number $m$ of items that must be inspected so that the probability of finding at least one defective item is at least 0.90 is ______.

:::

:::ans Solution
**Complement.** $P(\text{at least one defective in }m)=1-0.99^{m}$. **Condition.** $1-0.99^{m}\ge0.90$ gives $0.99^{m}\le0.10$. **Take logarithms** (both are negative, so the inequality turns round when dividing): $m\ge\dfrac{\ln0.10}{\ln0.99}=\dfrac{-2.302585}{-0.010050}\approx229.1$. **Smallest whole number:** $m=\mathbf{230}$. Check: $0.99^{229}\approx0.1003>0.10$ and $0.99^{230}\approx0.0993\le0.10$. (Rice, Problem 18, with independent items.)
:::

:::pq MCQ|A|Practice 2
A system has 8 parts connected in series: it fails if any one part fails. The parts fail independently, each with probability 0.1. The probability that the system fails, to two decimal places, is

- (A) 0.57
- (B) 0.80
- (C) 0.43
- (D) 0.10
:::

:::ans Solution
**The system works only if all 8 parts work.** $P(\text{works})=0.9^{8}\approx0.4305$ by mutual independence. **Complement.** $P(\text{fails})=1-0.4305\approx\mathbf{0.57}$. (C) is the chance that it works; (B) adds $8\times0.1$.
:::

:::pq MSQ|A,C|Practice 3
Two fair dice are thrown, and $E$ is the event that at least one die shows a 6. The table lists all 36 equally likely outcomes by the first die (rows) and the second die (columns); a ✓ marks the outcomes in $E$.

| | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | | | | | | ✓ |
| 2 | | | | | | ✓ |
| 3 | | | | | | ✓ |
| 4 | | | | | | ✓ |
| 5 | | | | | | ✓ |
| 6 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

Which of the following statements is/are correct?

- (A) $P(E)=\tfrac{11}{36}$
- (B) $P(E)=\tfrac{1}{6}+\tfrac{1}{6}$
- (C) $P(E^{c})=\tfrac{25}{36}$
- (D) $P(E)=1-\left(\tfrac{1}{6}\right)^{2}$
:::

:::ans Solution
**Count the ticks.** The last column has 6 and the last row has 6, with $(6,6)$ in both: $6+6-1=11$, so $P(E)=\tfrac{11}{36}$: (A). **Complement.** $E^{c}$ = no 6 on either die, $5\times5=25$ outcomes: (C). (B) equals $\tfrac{12}{36}$: it counts $(6,6)$ twice. (D) uses the chance of "both show 6" instead of "neither shows 6". Answer **(A), (C)**.
:::

:::pq MCQ|A|Practice 4
Fifty fair coins are tossed. The probability that at least one coin shows a head **and** at least one coin shows a tail is

- (A) $1-2^{-49}$
- (B) $1-2^{-50}$
- (C) $2^{-49}$
- (D) $1$
:::

:::ans Solution
**Complement.** The event fails only when all 50 show heads or all 50 show tails. **These two cases do not overlap**, and each has probability $\left(\tfrac12\right)^{50}=2^{-50}$ by mutual independence. So $P(\text{fails})=2\cdot2^{-50}=2^{-49}$, and $P=\mathbf{1-2^{-49}}$. (B) forgets one of the two cases; (D) forgets that "all heads" can happen.
:::


### GATE answer key
:::solution 2025 Q.45 · C
$A^{c}$ = every die shows 2–6; the 100 throws are mutually independent, so $P(A^{c})=(5/6)^{100}$ and $P(A)=1-(5/6)^{100}$ (Property A).

Answer **(C)**.
:::

