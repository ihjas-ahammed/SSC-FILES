# How many tables does the diagram need?

## Previous-year question

Consider an ER model with the entities

$$\begin{aligned}&E1(A11,A12,A13)\quad\text{and}\\ &E2(A21,A22,A23),\end{aligned}$$

where, A11, A12, A13 are the attributes of E1, and A21, A22, A23 are the attributes of E2. Let A22 be a multi-valued attribute. A11 and A21 are the primary keys of E1 and E2, respectively.

Let R12 be a many-to-many relationship between E1 and E2. Participation of both E1 and E2 in R12 is total.

The minimum number of relations required to convert the ER model into relational model (assuming there is no other functional dependency) where each relation is in third normal form (3NF) is __________ . (Answer in integer)

## Reading

### Things, their properties and their keys

The entity-relationship (E-R) model sees the world as a collection of basic objects, the entities, and of relationships among these objects. A designer draws the model first. Then the designer turns it into tables.

An **entity** is a thing or object in the real world that we can tell apart from all other objects. One student, one book and one loan are entities. An **entity set** is a set of entities of the same type that share the same properties. All the students of one college form the entity set *student*.

![One round counter stands alone on a table, clearly different from a square block and a triangle beside it.](assets/term-cues/entity.jpg)
![Many small round counters of the same shape and colour sit together inside one tray, and one counter of a different shape sits outside the tray.](assets/term-cues/entity-set.jpg)

> [check 1]
> Which collection is an entity set?
> (a) the colour blue  (b) all the books of one library  (c) the number 7  (d) the word "and"

An **attribute** is a descriptive property that each member of an entity set has. Each entity has its own value for each attribute. For a student, *name* and *city* are attributes, and "Asha" and "Kochi" are values.

![One parcel with three tags hanging from it on strings, each tag a different colour.](assets/term-cues/attribute.jpg)

> [check 2]
> The entity set *car* has the attributes *licence*, *model* and *year*. How many values does one car have for these attributes?
> (a) 1  (b) 2  (c) 3  (d) it depends on the number of cars

A **primary key** is an attribute, or a set of attributes, that the designer chooses to identify each entity uniquely. No two entities can have the same value on the primary key. A diagram shows it underlined. A roll number can be a primary key. A name cannot, because two students can have the same name.

![A row of identical lockers, each with its own differently shaped key hanging in its lock.](assets/term-cues/primary-key.jpg)

> [check 3]
> Which attribute of *employee* is the best primary key?
> (a) employee name  (b) employee city  (c) employee id number  (d) date of joining

Attributes have two forms. A **single-valued attribute** has exactly one value for one entity. The *year* of a car is single valued.

![One jar on a shelf holds exactly one marble.](assets/term-cues/single-valued-attribute.jpg)

> [check 4]
> Which attribute is single valued for a person?
> (a) date of birth  (b) phone numbers  (c) names of children  (d) email addresses

A **multivalued attribute** can hold a set of values for one entity: zero, one or several values. An employee can have several phone numbers. A diagram draws a multivalued attribute in a double ellipse.

![One jar on a shelf holds a small handful of marbles of different colours.](assets/term-cues/multivalued-attribute.jpg)

> [check 5]
> A student can register zero, one or more hobbies. What kind of attribute is *hobby*?
> (a) a primary key  (b) single valued  (c) multivalued  (d) an entity set

An **E-R diagram** shows the whole design as a picture. A rectangle is an entity set. An ellipse is an attribute and a double ellipse is a multivalued attribute. A diamond is a relationship set. An underlined attribute is in the primary key.

![A drawing kit of four plain shapes laid out on paper: a rectangle, an oval, a double oval and a diamond, joined by short lines.](assets/term-cues/e-r-diagram.jpg)

> [check 6]
> In an E-R diagram, which shape stands for a relationship set?
> (a) rectangle  (b) ellipse  (c) diamond  (d) double ellipse

![E-R diagram of the entity set patient with attributes pid (underlined), pname, city and phone (double ellipse).](assets/setup-patient.png)

The diagram shows the entity set *patient* of a clinic.

> [check 7]
> In this diagram of *patient*, which attribute is the primary key?
> (a) pname  (b) pid  (c) city  (d) phone

> [check 8]
> In this diagram of *patient*, which attribute can hold several values for one patient?
> (a) pid  (b) pname  (c) city  (d) phone

### Relationships and how many partners

A **relationship** is an association among several entities. The fact that the student Asha takes the course DS101 is one relationship. A **relationship set** is a set of relationships of the same type. If $E_1$ and $E_2$ are entity sets, a relationship set $R$ is a subset of all pairs $(e_1,e_2)$ with $e_1\in E_1$ and $e_2\in E_2$. The symbol $\in$ means "is a member of".

![One string joins one round counter to one square counter.](assets/term-cues/relationship.jpg)
![Two trays of counters, one tray of round counters and one tray of square counters, with a few strings that each join one round counter to one square counter.](assets/term-cues/relationship-set.jpg)

> [check 9]
> *student* has 3 entities and *course* has 2 entities. What is the largest possible number of pairs in a relationship set between them?
> (a) 2  (b) 3  (c) 5  (d) 6

A **mapping cardinality** tells us how many entities of one set can link to one entity of the other set. For a binary relationship set between $A$ and $B$, it has one of these forms.

==Form 1: one to one.== An entity in $A$ links to at most one entity in $B$, and an entity in $B$ links to at most one entity in $A$.

![Three left pegs and three right pegs; each left peg has one string to its own right peg, and no peg has two strings.](assets/term-cues/one-to-one.jpg)

> [check 10]
> Each country has one capital city, and each capital city belongs to one country. What is the cardinality of *has-capital*?
> (a) one to one  (b) one to many  (c) many to many

==Form 2: one to many.== An entity in $A$ links to any number (zero or more) of entities in $B$. An entity in $B$ links to at most one entity in $A$. Read from $B$ to $A$, the same relationship set is *many to one*.

![One left peg has three strings that fan out to three right pegs; every right peg has only one string.](assets/term-cues/one-to-many.jpg)

> [check 11]
> A mother can have several children. A child has one mother. What is the cardinality from *mother* to *child*?
> (a) one to one  (b) one to many  (c) many to many

==Form 3: many to many.== An entity in $A$ links to any number of entities in $B$, and an entity in $B$ links to any number of entities in $A$.

![Three left pegs and three right pegs with crossing strings; some left pegs have two strings and some right pegs have two strings.](assets/term-cues/many-to-many.jpg)

> [check 12]
> A student takes several courses. A course has several students. What is the cardinality of *takes*?
> (a) one to one  (b) one to many  (c) many to many

The *participation* of an entity set $E$ in a relationship set $R$ has two forms. Participation is **total participation** if every entity in $E$ takes part in at least one relationship in $R$. A diagram draws total participation as a double line between $E$ and the diamond.

![Every counter in a tray has at least one string tied to it.](assets/term-cues/total-participation.jpg)

> [check 13]
> Every loan of a bank must belong to at least one customer. What is the participation of *loan* in *borrower*?
> (a) total  (b) partial

Participation is **partial participation** if only some entities in $E$ take part in relationships in $R$.

![Some counters in a tray have strings tied to them and some counters have none.](assets/term-cues/partial-participation.jpg)

> [check 14]
> A person can be a bank customer with no loan. What is the participation of *customer* in *borrower*?
> (a) total  (b) partial

![Teachers t1, t2, t3 on the left and clubs c1, c2, c3, c4 on the right; lines t1–c1, t1–c2, t2–c2, t3–c3; c4 has no line.](assets/setup-clubs.png)

The picture shows all pairs of the relationship set *runs* between three teachers and four clubs.

> [check 15]
> For *runs* in this picture, what is the cardinality from *teacher* to *club*?
> (a) one to one  (b) one to many  (c) many to many

> [check 16]
> For *runs* in this picture, is the participation of *club* total or partial?
> (a) total  (b) partial

> [check 17]
> For *runs* in this picture, is the participation of *teacher* total or partial?
> (a) total  (b) partial

#### Check answers · Things, their properties and their keys

1. **(b)** The books are things of the same type with the same properties.
2. **(c)** One car has one value for each of its three attributes.
3. **(c)** Names and cities can repeat. An id number is unique and does not change.
4. **(a)** A person has exactly one date of birth.
5. **(c)** One student can have a set of hobbies.
6. **(c)** A diamond is a relationship set; a rectangle is an entity set.
7. **(b)** pid is the underlined attribute.
8. **(d)** phone is in a double ellipse.

### Turn the diagram into tables

A **table** (in the relational model, a **relation**) has columns with unique names and rows of values. Each column is an attribute. Each row is one entity or one relationship. We use the words table and relation for the same thing.

![A neat grid of cards: three columns, five rows, each card in its own cell.](assets/term-cues/table-relation.jpg)

> [check 18]
> A table has the columns *isbn*, *title*, *year* and 40 rows. How many books does it describe?
> (a) 3  (b) 40  (c) 43  (d) 120

Columns must hold simple values. A value is **atomic** if we do not split it into smaller parts. A number is atomic. A set of phone numbers is not atomic, because it has parts: the phone numbers in it.

![One solid, unbroken stone beside a bag that holds several small stones.](assets/term-cues/atomic-value.jpg)

> [check 19]
> Which value is atomic?
> (a) $\{9847, 9912\}$  (b) $9847$  (c) $\{\}$, a set with no members  (d) $\{\text{red}, \text{blue}\}$

A table is in **first normal form** (1NF) if every column holds only atomic values. The relational model uses 1NF tables only, so a multivalued attribute cannot be a column.

![A shelf of jars where every jar holds exactly one marble, and no jar holds a bag.](assets/term-cues/first-normal-form.jpg)

> [check 20]
> A table *staff(eid, name, phones)* stores the value $\{9847, 9912\}$ in *phones* for one row. Is the table in 1NF?
> (a) yes  (b) no

![A drawing of one box with three tags and one bag of marbles turns into two stacks of cards: a wide stack for the box with its tags, and a narrow stack with one card for each marble.](assets/teach-split-table.jpg)

Use four rules to turn an E-R diagram into tables. Each rule makes columns that hold one atomic value per row.

==Rule 1: one table for each entity set.== Make one column for each single-valued attribute. The primary key of the entity set is the primary key of the table. Leave out the multivalued attributes.

==Rule 2: one more table for each multivalued attribute.== For a multivalued attribute $M$ of the entity set $E$, make a table with the primary key of $E$ and one column for $M$. Each value of $M$ is one row. The primary key of this table is both columns together.

> [look] One phone per row
> $$\begin{aligned}\text{P7 has}&\ \{9847,\,9912,\,9765\} &&\text{a set: not atomic}\\ \text{rows}&=(P7,\,9847) &&\text{one value per row}\\ &\phantom{=}\ (P7,\,9912),\ (P7,\,9765) &&\\ \text{key}&=\{pid,\ phone\} &&pid\text{ alone repeats}\end{aligned}$$

> [check 21]
> The entity set *patient* has the attributes *pid* (primary key), *pname*, *city* and the multivalued attribute *phone*. Patient P3 has 2 phones and patient P5 has 4 phones. How many rows for these two patients are in the table *patient\_phone*?
> (a) 2  (b) 4  (c) 6  (d) 8

==Rule 3: one table for each relationship set.== Make one column for the primary key of each entity set that takes part, and one column for each descriptive attribute of the relationship. For a many-to-many relationship set, the primary key of the table is the union of the two primary keys.

> [check 22]
> *student(roll, sname)* and *course(code, title)* are joined by the many-to-many relationship set *takes* with the attribute *grade*. What is the primary key of the table *takes*?
> (a) roll  (b) code  (c) $\{roll,\ code\}$  (d) $\{roll,\ code,\ grade\}$

==Rule 4: combine tables when one partner is certain.== Let $AB$ be a many-to-one relationship set from $A$ to $B$, and let the participation of $A$ be total. Then every entity of $A$ has exactly one partner in $B$. So we can add the primary key of $B$ as one more column of the table $A$, and drop the table $AB$.

> [look] Why one column is enough
> $$\begin{aligned}\text{many to one from }A\text{ to }B &\Rightarrow \text{at most one partner} &&\text{cardinality}\\ \text{total participation of }A &\Rightarrow \text{at least one partner} &&\text{participation}\\ \text{so each row of }A &\text{ gets exactly one value} &&\text{one atomic column}\end{aligned}$$

> [check 23]
> Each account is kept at exactly one branch, and a branch keeps many accounts. *account(ano, balance)* and *branch(bname, city)* are joined by *account-branch*. After Rule 4, which table holds the column *bname* of the branch?
> (a) only *branch*  (b) *account* and *branch*  (c) a third table *account-branch*  (d) no table

![Teacher table that absorbs the club column: teacher t1 appears in two rows, (t1, Rao, c1) and (t1, Rao, c2), with the repeated cells shaded.](assets/setup-repeat-rows.png)

!!A many-to-many relationship cannot fold into an entity table.!! An entity can have several partners. In the picture, teacher t1 runs two clubs, so t1 needs two rows. Then the teacher id no longer identifies a row, and the teacher's name is stored twice. Total participation does not help: it says "at least one partner", not "exactly one".

> [check 24]
> In the folded teacher table of this picture, how many times is the name "Rao" of t1 stored?
> (a) 0  (b) 1  (c) 2  (d) 4

![E-R diagram of a shop: customer (cid, cname) — places (many to one, double line from order) — order (oid, odate); order — contains (many to many, attribute qty) — product (pcode, pname, multivalued colour).](assets/setup-shop.png)

The diagram shows a shop. Each order is placed by exactly one customer, and a customer places many orders. *contains* is many to many, with the attribute *qty*. *colour* is a multivalued attribute of *product*.

> [check 25]
> For this shop diagram, how many tables do Rules 1, 2 and 3 give, before any combining?
> (a) 4  (b) 5  (c) 6  (d) 7

> [check 26]
> For this shop diagram, which relationship set can fold into an entity table by Rule 4?
> (a) places  (b) contains  (c) both  (d) neither

> [check 27]
> For this shop diagram, what is the smallest number of tables after Rule 4?
> (a) 3  (b) 4  (c) 5  (d) 6

#### Check answers · Relationships and how many partners

9. **(d)** All pairs: $3\times2=6$.
10. **(a)** At most one partner on each side.
11. **(b)** One mother links to many children; each child links to one mother.
12. **(c)** Many partners on both sides.
13. **(a)** Every loan takes part.
14. **(b)** Some customers do not take part.
15. **(c)** t1 has two clubs (c1, c2), and club c2 has two teachers (t1, t2).
16. **(b)** Club c4 has no line.
17. **(a)** t1, t2 and t3 each have at least one line.

### Keys, dependencies and third normal form

A **functional dependency** $\alpha\to\beta$ on a table holds if any two rows that agree on the columns $\alpha$ also agree on the columns $\beta$. Here $\alpha$ and $\beta$ are sets of columns. For example, $roll\to sname$: one roll number gives one name.

![Two identical keys open two identical doors that show the same room behind them.](assets/term-cues/functional-dependency.jpg)

> [check 28]
> In a table of loans, two rows have the same *loan-number*. Because $loan\text{-}number\to amount$ holds, what is true of their *amount* values?
> (a) they differ  (b) they are equal  (c) one is empty  (d) nothing is known

A **superkey** is a set of columns $K$ such that no two different rows agree on $K$. Then $K$ determines every column of the table.

![A full ring of keys that together open one particular box among many identical boxes.](assets/term-cues/superkey.jpg)

> [check 29]
> In *customer(cid, cname, city)*, *cid* is the primary key. Is $\{cid,\ city\}$ a superkey?
> (a) yes  (b) no

A **candidate key** is a superkey with no smaller superkey inside it, so no column in it is extra.

![From a ring of three keys, two keys are taken off and the single remaining key still opens the box.](assets/term-cues/candidate-key.jpg)

> [check 30]
> In *customer(cid, cname, city)*, *cid* is the primary key. Is $\{cid,\ city\}$ a candidate key?
> (a) yes  (b) no

A functional dependency $\alpha\to\beta$ is a **trivial dependency** if $\beta$ is part of $\alpha$. For example, $\{roll, sname\}\to sname$ holds in every table, so it tells us nothing.

![A box that holds a red ball and a blue ball; an arrow from the box points to the same red ball.](assets/term-cues/trivial-dependency.jpg)

> [check 31]
> Which functional dependency is trivial?
> (a) $roll\to sname$  (b) $\{roll, code\}\to code$  (c) $code\to title$  (d) $sname\to roll$

A table is in **third normal form** (3NF) if, for every functional dependency $\alpha\to\beta$ that holds on it, at least one of these is true: $\alpha\to\beta$ is trivial, $\alpha$ is a superkey, or each column of $\beta$ that is not in $\alpha$ is part of some candidate key.

![A building where every pipe starts at the one main tank on the roof; no pipe runs from one room to another room.](assets/term-cues/third-normal-form.jpg)

> [check 32]
> In a 3NF table, a non-trivial dependency $\alpha\to\beta$ holds, and $\beta$ is not part of any candidate key. What must $\alpha$ be?
> (a) a superkey  (b) an empty set  (c) a single column  (d) a multivalued attribute

> [look] Tables from the rules are in 3NF
> $$\begin{aligned}\text{entity table:}\ &key\to\text{other columns} &&\text{left side is a superkey}\\ \text{multivalued table:}\ &\text{key}=\text{both columns} &&\text{only trivial dependencies}\\ \text{many-to-many table:}\ &\text{key}=\text{both keys} &&\text{left side is a superkey}\end{aligned}$$

So when no other functional dependency holds, every table that the four rules give is in 3NF. A table fails 3NF only when a column depends on something that is not a key.

*staff(eid, ename, dept, dphone)* has the key *eid*. Each department has one phone, so $dept\to dphone$ also holds.

> [check 33]
> Is *staff(eid, ename, dept, dphone)* with $eid\to ename,dept,dphone$ and $dept\to dphone$ in 3NF?
> (a) yes  (b) no, because *dept* is not a superkey and *dphone* is in no candidate key

> [check 34]
> Which pair of tables puts the data of *staff(eid, ename, dept, dphone)*, with $dept\to dphone$, into 3NF?
> (a) $(eid, ename)$ and $(dept, dphone)$  (b) $(eid, ename, dept)$ and $(dept, dphone)$  (c) $(eid, dphone)$ and $(ename, dept)$

#### Check answers · Turn the diagram into tables

18. **(b)** One row describes one book.
19. **(b)** A single number has no parts. The other values are sets.
20. **(b)** A set of numbers in one cell is not atomic.
21. **(c)** One row for each phone: $2+4=6$.
22. **(c)** For many to many, the key is the union of the two primary keys. *grade* depends on the pair, so it is not part of the key.
23. **(b)** Rule 4 adds *bname* to *account* as one more column. *branch* keeps *bname* as its primary key. The table *account-branch* is dropped.
24. **(c)** t1 has two rows, so "Rao" is stored two times.
25. **(c)** customer, order, product (Rule 1), product\_colour (Rule 2), places and contains (Rule 3): 6 tables.
26. **(a)** *places* is many to one from *order* to *customer*, and *order* takes part totally. *contains* is many to many.
27. **(c)** Fold *places* into *order(oid, odate, cid)*: $6-1=5$ tables.

    ![The five shop tables: customer(cid, cname), order(oid, odate, cid), product(pcode, pname), product_colour(pcode, colour), contains(oid, pcode, qty).](assets/worked-shop.png)

## Practice

1. A car-insurance company has customers who own one or more cars each. The entity set *customer* has the attributes *cid* (primary key), *name* and *address*. The entity set *car* has *licence* (primary key), *model* and the multivalued attribute *accident-date*: a car has zero or more recorded accidents. Each car is owned by **exactly one** customer, so *owns* is many to one from *car* to *customer*, and the participation of *car* is total.
   a) List the tables that Rules 1, 2 and 3 give, with their columns and primary keys.
   b) Which table can Rule 4 remove? Give the smallest number of tables.
   c) Show that each final table is in 3NF, if no other functional dependency holds.
2. A library has the entity sets *member(mid, mname, phone)* and *book(isbn, title, author)*. *phone* and *author* are multivalued (a book can have several authors). The relationship set *borrows* is **many to many** with the attribute *due-date*. The participation of both entity sets is partial.
   a) List all the tables with their columns and primary keys.
   b) Why can *borrows* not fold into *member* or *book*?
   c) How many tables does the design need?
3. The table *course(code, title, teacher, room)* has the key *code*. Each teacher always uses one room, so $teacher\to room$ also holds.
   a) Find a candidate key of *course*.
   b) Is *course* in 3NF? Name the dependency that decides it.
   c) Split *course* into two tables that are both in 3NF.
4. Each country has exactly one capital city, and each capital city belongs to exactly one country. The entity sets are *country(code, cname)* and *capital(cid, city-name)*. *has-capital* is **one to one**, and the participation of *country* is total.
   a) How many tables do Rules 1 and 3 give?
   b) Use Rule 4 to fold *has-capital* into *country*. Write the new *country* table.
   c) In the new *country* table, $code\to cname, cid$ and $cid\to code$ hold. Is it in 3NF?

#### Check answers · Keys, dependencies and third normal form

28. **(b)** Rows that agree on the left side agree on the right side.
29. **(a)** *cid* alone separates the rows, so any set that holds *cid* does too.
30. **(b)** *city* is extra: *cid* alone is already a superkey.
31. **(b)** *code* is part of $\{roll, code\}$.
32. **(a)** Only the superkey case is left.
33. **(b)** $dept\to dphone$ is not trivial, *dept* is not a superkey (many staff share a department), and *dphone* is in no candidate key.
34. **(b)** In $(eid, ename, dept)$ the only dependency starts at the key *eid*. In $(dept, dphone)$ the key is *dept*. Pair (a) loses the link between an employee and the department.
