# Filter, join, then keep the columns you need

## Previous-year question

Consider the following three relations:

$$\begin{aligned}&\texttt{Car}\ (\texttt{model, year, }\underline{\texttt{serial}}\texttt{, color})\\ &\texttt{Make}\ (\texttt{maker, }\underline{\texttt{model}})\\ &\texttt{Own}\ (\underline{\texttt{owner}}\texttt{, }\underline{\texttt{serial}})\end{aligned}$$

A tuple in Car represents a specific car of a given model, made in a given year, with a serial number and a color. A tuple in Make specifies that a maker company makes cars of a certain model. A tuple in Own specifies that an owner owns the car with a given serial number. Keys are underlined; (owner, serial) together form key for Own. ($\bowtie$ denotes natural join)

$$\pi_{\texttt{owner}}\bigl(\texttt{Own}\bowtie\bigl(\sigma_{\texttt{color}=\text{“red”}}\bigl(\texttt{Car}\bowtie(\sigma_{\texttt{maker}=\text{“ABC”}}\texttt{Make})\bigr)\bigr)\bigr)$$

Which one of the following options describes what the above expression computes?

- (A) All owners of a red car, a car made by ABC, or a red car made by ABC
- (B) All owners of more than one car, where at least one car is red and made by ABC
- (C) All owners of a red car made by ABC
- (D) All red cars made by ABC

## Reading

### Relations, keys and the symbols of the algebra

A **relation** is a table whose rows are all different. Each row is a **tuple**: one value for each column, in a fixed order. Each column is an **attribute** and has a name. We write a relation as its name followed by its attributes, for example $Book(bid, title, genre, price)$. This list is the *relation schema*.

![A stack of index cards, every card divided into the same four coloured cells in the same order, and no two cards alike.](assets/term-cues/relation.jpg)

> [check 1]
> The relation $Flight(fno, src, dst, fare)$ has 12 rows. How many values does one tuple of $Flight$ hold?
> (a) 1  (b) 4  (c) 12  (d) 48

A **key** of a relation is a set of attributes whose values are different in every tuple. A schema shows the key underlined. If two attributes are underlined, only the pair together is unique: in $Visit(\underline{pid},\underline{day})$ one patient can come on many days, and one day can have many patients, but a (patient, day) pair occurs once.

![A row of identical lockers, each with its own differently cut key; two keys on one ring open one locker together.](assets/term-cues/key.jpg)

> [check 2]
> In $Enrol(\underline{sid},\underline{cid})$ the key is the pair $(sid, cid)$. Which statement is true?
> (a) each student takes one course only  (b) a student can take many courses, but each (student, course) pair occurs once  (c) each course has one student only

The **relational algebra** is a query language: a set of operations that each take one or two relations as input and give a new relation as output. Because the output is again a relation, we can feed it into the next operation. An operation on one relation is *unary*; an operation on two relations is *binary*.

![Three trays of cards pass one after another through two machines; each machine takes a tray in and puts a new tray out, and the second machine takes the first machine's output tray.](assets/term-cues/relational-algebra.jpg)

> [check 3]
> What does every relational-algebra operation give as its output?
> (a) a number  (b) a relation  (c) true or false  (d) a diagram

The algebra uses Greek letters and set symbols. Learn them before the first expression:

| symbol | read as | what it does |
| --- | --- | --- |
| $\sigma_{P}(r)$ | sigma, **select** | keeps the rows of $r$ that make $P$ true |
| $\Pi_{A,B}(r)$ or $\pi_{A,B}(r)$ | pi, **project** | keeps only the columns $A$, $B$ of $r$ |
| $r\times s$ | times, **Cartesian product** | pairs every row of $r$ with every row of $s$ |
| $r\bowtie s$ | bow-tie, **natural join** | pairs the rows that agree on the common columns |
| $\wedge$, $\vee$, $\neg$ | and, or, not | join conditions inside $P$ |

> [check 4]
> Which symbol keeps only some of the columns of a relation?
> (a) $\sigma$  (b) $\Pi$  (c) $\times$  (d) $\wedge$

### Select keeps rows, project keeps columns

The **select** operation $\sigma_{P}(r)$ keeps the tuples of $r$ that satisfy the **predicate** $P$. A predicate is a condition that is true or false for each tuple, such as $genre=\text{“poetry”}$ or $price<300$. The predicate is written as a subscript to $\sigma$, and the relation follows in parentheses. A predicate can use the comparisons $=,\ne,<,\le,>,\ge$, and it can join conditions with $\wedge$ (and), $\vee$ (or) and $\neg$ (not).

![A sieve over a tray: cards of one colour fall through into the tray and the other cards stay on top of the sieve.](assets/term-cues/select.jpg)

> [check 5]
> A table has 5 rows with the prices 120, 450, 300, 80 and 610. How many rows has $\sigma_{price>300}$ of this table?
> (a) 1  (b) 2  (c) 3  (d) 5

> [see] Select on Book
> | bid | title | genre | price |
> | --- | --- | --- | --- |
> | B1 | Gitanjali | poetry | 250 |
> | B2 | Malgudi Days | fiction | 300 |
> | B3 | Wings of Fire | memoir | 200 |
> | B4 | Leaves of Grass | poetry | 450 |
> <->
> $\sigma_{genre=\text{“poetry”}}(Book)$ keeps B1 and B4: 2 rows, all 4 columns.
>
> $\sigma_{genre=\text{“poetry”}\wedge price<300}(Book)$ keeps only B1: both conditions must be true for the same row.
>
> $\sigma_{genre=\text{“poetry”}\vee price<300}(Book)$ keeps B1, B3 and B4: one true condition is enough.

![The relation Flight with four rows: F1 COK DEL 6000, F2 COK BLR 2500, F3 BOM DEL 4500, F4 COK DEL 3900.](assets/setup-flight.png)

> [check 6]
> For this $Flight$ table, how many rows has $\sigma_{src=\text{“COK”}}(Flight)$?
> (a) 1  (b) 2  (c) 3  (d) 4

> [check 7]
> For this $Flight$ table, which flights are in $\sigma_{src=\text{“COK”}\wedge fare<5000}(Flight)$?
> (a) F1, F2, F4  (b) F2, F4  (c) F2, F3, F4  (d) F4 only

> [check 8]
> For this $Flight$ table, how many rows has $\sigma_{dst=\text{“DEL”}\vee fare<3000}(Flight)$?
> (a) 1  (b) 2  (c) 3  (d) 4

The **project** operation $\Pi_{A_1,\dots,A_k}(r)$ keeps only the listed attributes of $r$ and leaves the other columns out. A relation is a set, so ==project removes duplicate rows==. In the *Book* table above, $\Pi_{genre}(Book)$ is poetry, fiction, memoir: 3 rows, not 4, because "poetry" occurs twice.

![A stack of cards passes through a narrow slot that lets only one coloured strip of each card through; identical strips fall onto one single pile.](assets/term-cues/project.jpg)

> [check 9]
> A table has 4 rows whose *city* values are Kochi, Pune, Kochi and Kochi. How many rows has $\Pi_{city}$ of this table?
> (a) 1  (b) 2  (c) 3  (d) 4

![The relation Visit with four rows: P1 Rao Mon, P2 Rao Tue, P1 Sen Tue, P3 Rao Mon.](assets/setup-visit.png)

> [check 10]
> For this $Visit$ table, how many rows has $\Pi_{doctor}(Visit)$?
> (a) 1  (b) 2  (c) 3  (d) 4

> [check 11]
> For this $Visit$ table, how many rows has $\Pi_{doctor,\,day}(Visit)$?
> (a) 2  (b) 3  (c) 4  (d) 6

We can put one operation inside another. This is **composition**: the output of the inner operation is the input of the outer one. ==Read an expression from the inside out:== work out the innermost parentheses first.

![Three nesting bowls: a small bowl inside a medium bowl inside a large bowl, with a ball in the smallest bowl.](assets/term-cues/composition.jpg)

> [check 12]
> In $\Pi_{A}(\sigma_{P}(r))$, which operation is done first?
> (a) $\Pi_{A}$  (b) $\sigma_{P}$  (c) both at the same time

> [see] Read from the inside out
> $\Pi_{title}(\sigma_{genre=\text{“poetry”}}(Book))$ on the *Book* table above:
>
> **Inside:** $\sigma_{genre=\text{“poetry”}}(Book)$ gives the rows B1 and B4.
>
> **Outside:** $\Pi_{title}$ of those rows gives Gitanjali, Leaves of Grass.
>
> In words: the titles of the poetry books.

!!The order matters.!! Once project removes a column, a later select cannot test that column. $\sigma_{genre=\text{“poetry”}}(\Pi_{title}(Book))$ has no meaning, because the inner result has no column *genre*.

> [check 13]
> For the $Visit$ table above (P1 Rao Mon, P2 Rao Tue, P1 Sen Tue, P3 Rao Mon), what is $\Pi_{pid}(\sigma_{doctor=\text{“Rao”}}(Visit))$?
> (a) $\{P1\}$  (b) $\{P1,P2\}$  (c) $\{P1,P2,P3\}$  (d) $\{Rao\}$

> [check 14]
> We want the patients who saw Sen in $Visit(pid, doctor, day)$. Which expression has a meaning?
> (a) $\Pi_{pid}(\sigma_{doctor=\text{“Sen”}}(Visit))$  (b) $\sigma_{doctor=\text{“Sen”}}(\Pi_{pid}(Visit))$  (c) both  (d) neither

#### Check answers · Relations, keys and the symbols of the algebra

1. **(b)** One value for each of the 4 attributes.
2. **(b)** Only the pair is unique; each part alone can repeat.
3. **(b)** The output is again a relation, so we can feed it into the next operation.
4. **(b)** $\Pi$ projects onto the listed columns.

### Cartesian product and natural join

![Cards pass first through a sieve that keeps only one colour, then each kept card clicks into a matching jigsaw card from a second pile, and finally a slot cuts off one strip of each joined pair.](assets/teach-pipeline.jpg)

Many questions need data from two relations at once. The **Cartesian product** $r\times s$ pairs every tuple of $r$ with every tuple of $s$. Its attributes are those of $r$ followed by those of $s$. If $r$ has $n_1$ tuples and $s$ has $n_2$ tuples, then $r\times s$ has $n_1n_2$ tuples. When both relations have an attribute with the same name, we put the relation name in front to tell them apart, as in $r.A$ and $s.A$.

![Two cards of one colour on the left and three cards of another colour on the right; strings join every left card to every right card, six strings in all.](assets/term-cues/cartesian-product.jpg)

> [check 15]
> $r$ has 3 tuples and $s$ has 4 tuples. How many tuples has $r\times s$?
> (a) 7  (b) 12  (c) 3  (d) 4

> [see] Product of Colour and Size
> | colour |
> | --- |
> | red |
> | blue |
> <->
> | size |
> | --- |
> | S |
> | M |
> | L |
> <->
> $Colour\times Size$: (red, S), (red, M), (red, L), (blue, S), (blue, M), (blue, L). That is $2\times3=6$ rows and $1+1=2$ columns.

> [check 16]
> $r$ has 4 tuples and 3 attributes. $s$ has 5 tuples and 2 other attributes. How many tuples and attributes has $r\times s$?
> (a) 9 tuples, 5 attributes  (b) 20 tuples, 5 attributes  (c) 20 tuples, 6 attributes  (d) 9 tuples, 6 attributes

Most pairs of a product make no sense: an employee paired with another employee's department. The **natural join** $r\bowtie s$ keeps only the sensible pairs. It works in three steps:

1. Form the Cartesian product $r\times s$.
2. Keep the pairs that have ==equal values on every attribute that appears in both schemas== (the *common attributes*).
3. Keep one copy of each common attribute.

$$r\bowtie s=\Pi_{R\cup S}\bigl(\sigma_{r.A_1=s.A_1\wedge\dots\wedge r.A_n=s.A_n}(r\times s)\bigr), \tag{1}$$

where $R$ and $S$ are the attribute lists of $r$ and $s$, and $A_1,\dots,A_n$ are the common attributes.

![Two cards with jigsaw-puzzle edges lock together only where the tab shape on one card matches the gap shape on the other; a card with a different tab stays apart.](assets/term-cues/natural-join.jpg)

> [check 17]
> Which pairs of tuples does $r\bowtie s$ keep?
> (a) every pair  (b) the pairs that agree on every common attribute  (c) the pairs that differ on the common attributes  (d) only the first pair

> [see] Emp joined with Dept on the common attribute did
> | eid | ename | did |
> | --- | --- | --- |
> | E1 | Anu | D1 |
> | E2 | Ben | D2 |
> | E3 | Chen | D1 |
> <->
> | did | dname |
> | --- | --- |
> | D1 | Sales |
> | D2 | Audit |
> | D3 | Legal |
> <==>
> | eid | ename | did | dname |
> | --- | --- | --- | --- |
> | E1 | Anu | D1 | Sales |
> | E2 | Ben | D2 | Audit |
> | E3 | Chen | D1 | Sales |
>
> The product has $3\times3=9$ pairs. Only 3 pairs agree on *did*. D3 has no employee, so Legal is not in the result.

![Two relations: Student(sid, sname) with S1 Ira, S2 Jay, S3 Kim; Enrol(sid, cid) with S1 C1, S1 C2, S3 C1.](assets/setup-enrol.png)

> [check 18]
> For these tables, how many tuples has $Student\bowtie Enrol$?
> (a) 2  (b) 3  (c) 6  (d) 9

> [check 19]
> For these tables, which student does not appear in $Student\bowtie Enrol$?
> (a) Ira  (b) Jay  (c) Kim  (d) every student appears

> [check 20]
> For these tables, what are the attributes of $Student\bowtie Enrol$?
> (a) sid, sname, cid  (b) sid, sname, sid, cid  (c) sname, cid  (d) sid only

The common attributes decide the join. If $r$ and $s$ have no attribute in common, step 2 has nothing to test, and $r\bowtie s=r\times s$. The natural join is also *associative*: $(r\bowtie s)\bowtie t=r\bowtie(s\bowtie t)$, so we can join three relations in a chain without worrying about the brackets.

> [check 21]
> $r(a,b,c)$ and $s(c,d)$ are joined. On which attribute does $r\bowtie s$ match tuples?
> (a) $a$  (b) $c$  (c) $d$  (d) no attribute: it is $r\times s$

> [check 22]
> $p(a,b)$ and $q(c,d)$ have no common attribute. What is $p\bowtie q$?
> (a) an empty relation  (b) $p\times q$  (c) $p$  (d) it is not defined

#### Check answers · Select keeps rows, project keeps columns

5. **(b)** Only 450 and 610 are greater than 300; 300 itself is not.
6. **(c)** F1, F2 and F4 start at COK.
7. **(b)** F1 is from COK but its fare 6000 is not below 5000.
8. **(d)** F1, F3, F4 go to DEL and F2 costs 2500.
9. **(b)** Kochi and Pune; the three "Kochi" rows become one.
10. **(b)** Rao and Sen; the three "Rao" values become one row.
11. **(b)** (Rao, Mon), (Rao, Tue), (Sen, Tue); (Rao, Mon) occurs twice.
12. **(b)** The innermost parentheses come first.
13. **(c)** Rao saw P1 (Mon), P2 and P3.
14. **(a)** In (b) the inner project removes *doctor*, so the select cannot test it.

### Read a chain of operations in words

![Three nested bowls, the smallest inside the middle one inside the largest; an arrow spirals from the smallest bowl outwards.](assets/teach-inside-out.jpg)

A long expression is a chain of the steps above. Each tuple of the final result comes from ==one tuple of each joined relation, and all these tuples agree on their common attributes==. So every condition in the chain holds for that same combined tuple at the same time.


![Three relations: Student(sid, sname) with S1 Ira, S2 Jay, S3 Kim; Enrol(sid, cid) with S1 C1, S2 C2, S3 C3, S2 C3; Course(cid, title, dept) with C1 DBMS CS, C2 Optics PHY, C3 Networks CS.](assets/setup-chain.png)

> [look] $\Pi_{sname}(Student\bowtie Enrol\bowtie\sigma_{dept=\text{“CS”}}(Course))$, inside out
> $$\begin{aligned}&\sigma_{dept=\text{“CS”}}(Course)=\{C1,\,C3\} &&\text{keep CS courses}\\ &Enrol\bowtie\text{that}=(S1,C1),(S3,C3),(S2,C3) &&\text{match on }cid\\ &Student\bowtie\text{that}=Ira,\ Kim,\ Jay &&\text{match on }sid\\ &\Pi_{sname}=\{Ira,\ Jay,\ Kim\} &&\text{keep the names}\end{aligned}$$

Jay takes Optics (PHY) and Networks (CS). The Networks enrolment is enough to put Jay in the result. So the expression means "the names of students who take **at least one** CS course". It does not mean "only CS courses", and it does not need two courses.

> [check 23]
> For these three tables, which names are in $\Pi_{sname}(Student\bowtie Enrol\bowtie\sigma_{dept=\text{“PHY”}}(Course))$?
> (a) Jay  (b) Ira, Kim  (c) Ira, Jay, Kim  (d) no name

> [check 24]
> In words, what does $\Pi_{title}(\sigma_{sname=\text{“Kim”}}(Student)\bowtie Enrol\bowtie Course)$ compute?
> (a) the titles of all courses  (b) the titles of the courses that Kim takes  (c) the students who take Kim's courses  (d) Kim's name

> [check 25]
> $\Pi_{sname}(Student\bowtie Enrol\bowtie\sigma_{dept=\text{“CS”}\wedge title=\text{“DBMS”}}(Course))$ gives the names of students who take:
> (a) a CS course or a DBMS course  (b) one course that is both a CS course and titled DBMS  (c) at least two courses  (d) every CS course

> [card] Read a relational-algebra expression
> 1. **Inside first:** start at the innermost parentheses and work outwards.
> 2. **Select $\sigma_{P}$:** keep the rows that make $P$ true; $\wedge$ needs both conditions in the same row, $\vee$ needs one.
> 3. **Join $\bowtie$:** pair the rows that agree on every common attribute; a row with no partner drops out.
> 4. **Project $\Pi$:** keep the listed columns and remove duplicate rows; test a column before you project it away.
> 5. **Say it in words:** every condition in the chain holds for one combined row, so the result lists the things that meet all the conditions together.

#### Check answers · Cartesian product and natural join

15. **(b)** Every one of the 3 tuples pairs with every one of the 4: $3\times4=12$.
16. **(b)** $4\times5=20$ tuples; $3+2=5$ attributes.
17. **(b)** Step 2 keeps the pairs with equal values on the common attributes.
18. **(b)** S1 matches twice (C1, C2) and S3 once (C1).
19. **(b)** S2 (Jay) has no row in $Enrol$.
20. **(a)** One copy of the common attribute *sid*.
21. **(b)** $c$ is the only attribute in both schemas.
22. **(b)** With no common attribute, nothing is tested.

## Practice

1. A company database has these relations (keys underlined):
   $employee(\underline{person\text{-}name}, street, city)$, $works(\underline{person\text{-}name}, company\text{-}name, salary)$, $company(\underline{company\text{-}name}, city)$.
   Write a relational-algebra expression for each query.
   a) Find the names of all employees who work for First Bank Corporation.
   b) Find the names and cities of residence of all employees who work for First Bank Corporation.
   c) Find the names, street addresses and cities of residence of all employees who work for First Bank Corporation and earn **more than** ₹10,000.
2. The relations are $Book(bid, title, aid)$ with rows (B1, Godan, A1), (B2, Ignited Minds, A2), (B3, Kim, A3), (B4, Gaban, A1), and $Author(aid, aname, country)$ with rows (A1, Premchand, India), (A2, Kalam, India), (A3, Kipling, UK).
   a) List the tuples of $\sigma_{country=\text{“India”}}(Author)$.
   b) List the tuples of $Book\bowtie\sigma_{country=\text{“India”}}(Author)$.
   c) What is $\Pi_{title}(Book\bowtie\sigma_{country=\text{“India”}}(Author))$?
3. A clinic has $Patient(pid, pname, city)$, $Visit(pid, did, day)$ and $Doctor(did, dname, dept)$. Say in words what each expression computes.
   a) $\Pi_{pname}(Patient\bowtie Visit\bowtie\sigma_{dept=\text{“ENT”}}(Doctor))$
   b) $\Pi_{dname}(\sigma_{city=\text{“Kochi”}}(Patient)\bowtie Visit\bowtie Doctor)$
   c) Why has $\sigma_{dept=\text{“ENT”}}(\Pi_{pname}(Patient\bowtie Visit\bowtie Doctor))$ no meaning?
4. The relation $r(A,B)$ has **6** tuples, $s(B,C)$ has **4** tuples and $t(D,E)$ has **3** tuples.
   a) How many tuples and attributes has $r\times t$?
   b) What are the attributes of $r\bowtie s$? What is the largest possible number of tuples of $r\bowtie s$?
   c) Why is $r\bowtie t$ the same as $r\times t$?

#### Check answers · Read a chain of operations in words

23. **(a)** Only C2 is a PHY course, and only Jay (S2) takes C2.
24. **(b)** Kim's row joins with Kim's enrolments and then with those courses.
25. **(b)** Both conditions hold for the same course tuple.
