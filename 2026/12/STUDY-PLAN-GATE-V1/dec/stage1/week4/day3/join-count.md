# A row stays only when every condition is true

## Previous-year question

Consider the following two tables named Raider and Team in a relational database maintained by a Kabaddi league. The attribute ID in table Team references the primary key of the Raider table, ID.

**Raider**

| ID | Name | Raids | RaidPoints |
| --- | --- | --- | --- |
| 1 | Arjun | 200 | 250 |
| 2 | Ankush | 190 | 219 |
| 3 | Sunil | 150 | 200 |
| 4 | Reza | 150 | 190 |
| 5 | Pratham | 175 | 220 |
| 6 | Gopal | 193 | 215 |

**Team**

| City | ID | BidPoints |
| --- | --- | --- |
| Jaipur | 2 | 200 |
| Patna | 3 | 195 |
| Hyderabad | 5 | 175 |
| Jaipur | 1 | 250 |
| Patna | 4 | 200 |
| Jaipur | 6 | 200 |

The SQL query described below is executed on this database:

```sql
SELECT *
FROM Raider, Team
WHERE Raider.ID=Team.ID AND City="Jaipur" AND RaidPoints > 200;
```

The number of rows returned by this query is ______ .

## Reading

### Tables, rows and keys

A relational database keeps its data in tables. A **tuple** is ==one row of a table: all the values that belong to one thing.== The order of the rows has no meaning.

![A table grid; one whole row is amber.](assets/term-cues/tuple.jpg)

These two tables are used in the whole reading. A shop keeps its books in Book and its sales in Sale.

**Book**

| ID | Title | Price |
| --- | --- | --- |
| 1 | Atlas | 300 |
| 2 | Birds | 150 |
| 3 | Comet | 250 |

**Sale**

| City | ID | Copies |
| --- | --- | --- |
| Kochi | 1 | 20 |
| Delhi | 3 | 5 |
| Kochi | 2 | 12 |
| Kochi | 3 | 8 |

> [check 1]
> How many tuples does Bus have?
> | Route | Driver | Seats |
> | --- | --- | --- |
> | 7 | Anu | 40 |
> | 9 | Ravi | 32 |
> | 12 | Anu | 40 |
> | 15 | Sara | 50 |
> | 18 | Ravi | 32 |
> (a) 3  (b) 15  (c) 5  (d) 8

> [twin 1]
> How many tuples does Item have?
> | Code | Name | Weight |
> | --- | --- | --- |
> | P1 | Pen | 12 |
> | P2 | Ruler | 30 |
> | P3 | Glue | 45 |
> | P4 | Tape | 30 |
> (a) 3  (b) 4  (c) 7  (d) 12
> Answer: **(b)** Four rows below the heading row.

An **attribute** is ==one named column of a table.== The name stands in the heading row, and it is not counted as a tuple.

![A table grid; one whole column is amber.](assets/term-cues/attribute.jpg)

> [check 2]
> Which one is an attribute of this table Bus?
> | Route | Driver | Seats |
> | --- | --- | --- |
> | 7 | Anu | 40 |
> | 9 | Ravi | 32 |
> (a) Route  (b) Anu  (c) 40  (d) Bus

> [twin 2]
> Which one is an attribute of this table Item?
> | Code | Name | Weight |
> | --- | --- | --- |
> | P1 | Pen | 12 |
> | P2 | Ruler | 30 |
> (a) Pen  (b) Item  (c) 12  (d) Weight
> Answer: **(d)** Weight is the name of a column. Pen and 12 are values, and Item is the table.

A **primary key** is ==an attribute that never has the same value in two rows, chosen to name each row.== So one value of the key points to at most one row. In Book the key is ID.

![Four rows that begin with four different shapes; a big key points at them.](assets/term-cues/primary-key.jpg)

> [check 3]
> Which attribute can be the primary key of this table?
> | Dept | Code | Room |
> | --- | --- | --- |
> | HR | E1 | 10 |
> | IT | E2 | 12 |
> | IT | E3 | 10 |
> (a) Dept  (b) Code  (c) Room  (d) none of them

> [twin 3]
> Which attribute can be the primary key of this table?
> | City | Zone | PIN |
> | --- | --- | --- |
> | Kochi | 1 | P4 |
> | Pune | 2 | P7 |
> | Kochi | 2 | P9 |
> (a) City  (b) Zone  (c) PIN  (d) none of them
> Answer: **(c)** P4, P7 and P9 are all different. Kochi stands twice, and so does 2.

A **foreign key** is ==an attribute whose values must exist as primary-key values in another table.== In Sale the attribute ID is a foreign key: it *references* the key ID of Book. So every sale belongs to exactly one book. A book can have many sales, one, or none.

![Two small tables; an arrow goes from a cell of the right one to the first cell of a row of the left one.](assets/term-cues/foreign-key.jpg)

> [check 4]
> Which row cannot be added to Sale (City, ID, Copies)? The books have the IDs 1, 2 and 3.
> (a) (Pune, 3, 9)  (b) (Pune, 1, 9)  (c) (Kochi, 2, 9)  (d) (Pune, 7, 9)

> [twin 4]
> Which row cannot be added to Staff (Name, Dept)? Dept references a table with the keys D1, D2 and D4.
> (a) (Anu, D3)  (b) (Ravi, D4)  (c) (Anu, D1)  (d) (Sara, D2)
> Answer: **(a)** D3 is not a key of the other table.

### First every pair, then the conditions

A query names its tables after `FROM`. With two tables the first step is the **Cartesian product**: ==every row of the first table is paired with every row of the second table.== Most of these pairs make no sense yet.

![Two discs joined to three squares by all six lines.](assets/term-cues/cartesian-product.jpg)

> [check 5]
> R has 6 rows and S has 4 rows. How many rows does `SELECT * FROM R, S` return?
> (a) 10  (b) 24  (c) 6  (d) 4

> [twin 5]
> R has 5 rows and S has 7 rows. How many rows does `SELECT * FROM R, S` return?
> (a) 12  (b) 7  (c) 35  (d) 5
> Answer: **(c)** Every row of R meets every row of S: $5\cdot7=35$.

The star in `SELECT *` keeps **all** columns of both tables, side by side. A name that is in both tables (here ID) then stands twice.

> [check 6]
> R has 4 attributes and S has 3 attributes. The name ID is in both. How many columns does `SELECT * FROM R, S` return?
> (a) 6  (b) 12  (c) 4  (d) 7

> [twin 6]
> R has 5 attributes and S has 2 attributes. The name ID is in both. How many columns does `SELECT * FROM R, S` return?
> (a) 7  (b) 6  (c) 10  (d) 5
> Answer: **(a)** $5+2=7$. ID stands twice, once from each table.

After `WHERE` stand the conditions. The **join condition** ==keeps only the pairs in which the two rows belong together==, for example `Book.ID = Sale.ID`.

![Two jigsaw pieces of different colours that fit together.](assets/term-cues/join-condition.jpg)

> [look] Why the join keeps one row for each sale
> $$\begin{aligned}&\qa{3}\cdot\qb{4}=12\text{ pairs} &&\text{every book with every sale}\\ &\text{each sale has }\qc{1}\text{ book} &&\text{foreign key to a primary key}\\ &\qb{4}\cdot\qc{1}=\qb{4}\text{ pairs stay} &&\text{one for each sale}\end{aligned}$$
> <->
> ![A grid with three books and four sales; one cell in each column is filled.](assets/setup-pairs.png)
> <#>
> [[b:Sale row 1]] has ID 1. It fits only [[a:Atlas]]. [[b:Sale row 2]] has ID 3, so it fits only [[a:Comet]]. Each of the [[b:4]] columns of the grid has exactly [[c:1]] filled cell.
>
> After a foreign key is joined to its primary key, count the rows of the table that holds the foreign key.

![Each row of the left table has one line to a row of the right table; two lines meet at the same row.](assets/teach-join.jpg)

> [check 7]
> Customer has 5 rows, and ID is its primary key. Orders has 9 rows, and its ID references Customer. How many rows does `SELECT * FROM Customer, Orders WHERE Customer.ID = Orders.ID` return?
> (a) 45  (b) 5  (c) 9  (d) 14

> [twin 7]
> Member has 8 rows, and ID is its primary key. Loan has 12 rows, and its ID references Member. How many rows does `SELECT * FROM Member, Loan WHERE Member.ID = Loan.ID` return?
> (a) 96  (b) 12  (c) 8  (d) 20
> Answer: **(b)** Each of the 12 loans fits exactly one member.

**Which ID?** When both tables have an attribute with the same name, write the table in front of it: `Book.ID` or `Sale.ID`. The bare name `ID` is an error, because the database cannot know which one is meant. A name that is in only one table needs no table in front.

> [check 8]
> The query starts with `SELECT * FROM Book, Sale WHERE`. Which condition gives an error?
> (a) `ID = 3`  (b) `Price > 200`  (c) `Book.ID = 3`  (d) `City = 'Kochi'`

> [twin 8]
> The tables are Member (ID, Name) and Loan (ID, Days). The query starts with `SELECT * FROM Member, Loan WHERE`. Which condition gives an error?
> (a) `Days > 5`  (b) `Member.ID = 4`  (c) `ID = 4`  (d) `Name = 'Anu'`
> Answer: **(c)** ID is in both tables. Days and Name are in one table only.

#### Check answers · Tables, rows and keys

1. **(c)** Five rows below the heading row.
2. **(a)** Route is the name of a column. Anu and 40 are values, and Bus is the table.
3. **(b)** E1, E2 and E3 are all different. IT stands twice, and so does 10.
4. **(d)** There is no book with the ID 7.

### Count the rows that stay

A **predicate** is ==a condition that is true or false for one row.== The row stays only when it is true. Read the comparison sign with care: `>` leaves out a value that is equal, and `>=` keeps it. Text stands in quotation marks.

![A gate: one disc has passed, another has fallen into a bin.](assets/term-cues/predicate.jpg)

> [check 9]
> How many rows satisfy `Price > 200`?
> | ID | Price |
> | --- | --- |
> | 1 | 300 |
> | 2 | 150 |
> | 3 | 250 |
> | 4 | 200 |
> | 5 | 200 |
> (a) 4  (b) 3  (c) 5  (d) 2

> [twin 9]
> How many rows satisfy `Mark > 40`?
> | ID | Mark |
> | --- | --- |
> | 1 | 40 |
> | 2 | 55 |
> | 3 | 62 |
> | 4 | 70 |
> | 5 | 40 |
> (a) 5  (b) 3  (c) 2  (d) 4
> Answer: **(b)** 55, 62 and 70. The value 40 is not greater than 40.

Conditions are often joined. A condition with **AND** ==is true only when both of its parts are true.== With three parts, all three must be true. One false part is enough to drop the row, so drop a row as soon as you see one.

![Three open gates in a row and one ball that has rolled through all of them.](assets/term-cues/logical-and.jpg)

> [check 10]
> How many rows satisfy `City = 'Pune' AND Qty > 10`?
> | City | Item | Qty |
> | --- | --- | --- |
> | Pune | Pen | 12 |
> | Delhi | Pen | 30 |
> | Pune | Ink | 10 |
> | Pune | Cap | 25 |
> | Delhi | Ink | 8 |
> (a) 3  (b) 2  (c) 4  (d) 1

> [twin 10]
> How many rows satisfy `City = 'Goa' AND Qty > 9`?
> | City | Item | Qty |
> | --- | --- | --- |
> | Goa | Pen | 5 |
> | Goa | Ink | 20 |
> | Pune | Pen | 20 |
> | Goa | Cap | 9 |
> | Pune | Ink | 3 |
> (a) 1  (b) 2  (c) 3  (d) 4
> Answer: **(a)** Only (Goa, Ink, 20). The value 9 is not greater than 9.

**The quick way to count.** Do not write all pairs. Start with the table that holds the foreign key, and test its own condition first. Then look up the one partner of each row that is left.

> [look] Count the rows of a join with two more conditions
> $$\begin{aligned}&\qb{4}\text{ sales} &&\text{start with the foreign key}\\ &\qb{3}\text{ sales in Kochi: ID }1,2,3 &&\text{drop Delhi}\\ &\text{prices }\qa{300},\ \qa{150},\ \qa{250} &&\text{look up each book}\\ &\qa{300}\text{ and }\qa{250}\text{ are}>200 &&\text{drop }150\\ &\qd{2}\text{ rows stay} &&\text{all three are true}\end{aligned}$$
> <->
> ![Many discs fall through three sieves; fewer are left after each one.](assets/teach-sieves.jpg)
> <#>
> The query is `SELECT * FROM Book, Sale WHERE Book.ID = Sale.ID AND City = 'Kochi' AND Price > 200`. It returns (1, Atlas, 300, [[b:Kochi, 1, 20]]) and (3, Comet, 250, [[b:Kochi, 3, 8]]).
>
> The columns Title and Copies were never read. They go into the output, but they do not decide which rows stay.

> [check 11]
> `SELECT * FROM Student, Joined WHERE Student.ID = Joined.ID AND Club = 'Chess' AND Mark > 50` returns how many rows?
>
> **Student**
>
> | ID | Name | Mark |
> | --- | --- | --- |
> | 1 | Anu | 70 |
> | 2 | Ben | 45 |
> | 3 | Cia | 88 |
>
> **Joined**
>
> | Club | ID |
> | --- | --- |
> | Chess | 1 |
> | Chess | 2 |
> | Music | 3 |
> | Chess | 3 |
> (a) 3  (b) 1  (c) 2  (d) 4

> [twin 11]
> `SELECT * FROM Student, Joined WHERE Student.ID = Joined.ID AND Club = 'Music' AND Mark > 40` returns how many rows?
>
> **Student**
>
> | ID | Name | Mark |
> | --- | --- | --- |
> | 1 | Anu | 70 |
> | 2 | Ben | 45 |
> | 3 | Cia | 88 |
>
> **Joined**
>
> | Club | ID |
> | --- | --- |
> | Music | 1 |
> | Chess | 2 |
> | Music | 3 |
> | Music | 2 |
> | Chess | 3 |
> (a) 2  (b) 5  (c) 1  (d) 3
> Answer: **(d)** Music has the IDs 1, 3 and 2, with the marks 70, 88 and 45. All three are greater than 40.

> [check 12 msq]
> The query is `SELECT * FROM Book, Sale WHERE Book.ID = Sale.ID AND City = 'Kochi' AND Price > 200`. It returns 2 rows for the tables Book and Sale of this reading. Each change below is made alone. After which changes is the number of rows still 2?
> (a) Every value of Copies becomes 0.  (b) Atlas gets the title Maps.  (c) The price of Atlas becomes 100.  (d) The condition on City is removed.

> [twin 12]
> The query is `SELECT * FROM Book, Sale WHERE Book.ID = Sale.ID AND City = 'Kochi' AND Price > 200`. It returns 2 rows for the tables Book and Sale of this reading. Each change below is made alone. After which changes is the number of rows still 2?
> (a) The price of Birds becomes 400.  (b) The first sale has 90 copies.  (c) The condition on Price is removed.  (d) Comet gets the title Stars.
> Answer: **(b), (d)** Copies and Title stand in no condition. With (a) the sale of Birds in Kochi stays as well: 3 rows. With (c) all three sales in Kochi stay.

A **projection** is ==the choice of columns after `SELECT`.== It changes the width of the result, not the number of rows. Equal rows are kept, because SQL removes them only when the query says `SELECT DISTINCT`.

![A wide table and an arrow to a narrow table with two of its columns.](assets/term-cues/projection.jpg)

> [check 13]
> How many rows does `SELECT City FROM Trip` return?
> | City | Day |
> | --- | --- |
> | Pune | 1 |
> | Goa | 1 |
> | Pune | 2 |
> | Pune | 3 |
> | Goa | 4 |
> (a) 5  (b) 2  (c) 3  (d) 1

> [twin 13]
> How many rows does `SELECT Class FROM Pupil` return?
> | Name | Class |
> | --- | --- |
> | Anu | X |
> | Ben | Y |
> | Cia | X |
> | Dev | Z |
> | Eva | X |
> | Fay | Y |
> (a) 3  (b) 1  (c) 6  (d) 2
> Answer: **(c)** One output row for each of the 6 rows. X, Y and Z repeat, and they stay.

**AND comes before OR.** A condition with **OR** is true when at least one part is true. In `p AND q OR r` the AND is worked out first, so it means `(p AND q) OR r`. Then a pair can stay through `r` alone, even when the two rows do not belong together.

```python
# The query of this reading as two loops: every pair, then the three conditions
Book = [(1, "Atlas", 300), (2, "Birds", 150), (3, "Comet", 250)]
Sale = [("Kochi", 1, 20), ("Delhi", 3, 5), ("Kochi", 2, 12), ("Kochi", 3, 8)]
rows = []
for bid, title, price in Book:
    for city, sid, copies in Sale:
        if bid == sid and city == "Kochi" and price > 200:
            rows.append((bid, title, price, city, sid, copies))
for r in rows:
    print(r)
print(len(rows), "rows")
```

#### Check answers · First every pair, then the conditions

5. **(b)** Every row of R meets every row of S: $6\cdot4=24$.
6. **(d)** $4+3=7$. ID stands twice, once from each table.
7. **(c)** Each of the 9 orders fits exactly one customer.
8. **(a)** ID is in both tables. Price and City are in one table only.

## Practice

1. [NAT] PID is the primary key of Player, and the PID in Plays references it. The number of rows returned by `SELECT * FROM Player, Plays WHERE Player.PID = Plays.PID AND Sport = 'Judo' AND Age >= 21` is ______ .
   **Player**
   | PID | Name | Age |
   | --- | --- | --- |
   | 1 | Asha | 19 |
   | 2 | Bala | 23 |
   | 3 | Citra | 21 |
   | 4 | Dev | 25 |
   **Plays**
   | Sport | PID | Hours |
   | --- | --- | --- |
   | Judo | 1 | 4 |
   | Judo | 2 | 6 |
   | Golf | 2 | 3 |
   | Judo | 4 | 5 |
   | Golf | 3 | 2 |
   | Judo | 3 | 7 |
   Answer: 3
   Solution: **Start with the foreign key.** Judo has the PIDs 1, 2, 4 and 3. **Look up the ages.** 19, 23, 25 and 21. **Test.** `Age >= 21` keeps 23, 25 and also 21, because the sign includes equality. 19 is dropped. The query returns $\mathbf{3}$ rows. Hours is never read.
1b. [NAT] PID is the primary key of Player, and the PID in Plays references it. The number of rows returned by `SELECT * FROM Player, Plays WHERE Player.PID = Plays.PID AND Sport = 'Golf' AND Age > 21` is ______ .
   **Player**
   | PID | Name | Age |
   | --- | --- | --- |
   | 1 | Asha | 19 |
   | 2 | Bala | 23 |
   | 3 | Citra | 21 |
   | 4 | Dev | 25 |
   **Plays**
   | Sport | PID | Hours |
   | --- | --- | --- |
   | Golf | 1 | 4 |
   | Golf | 2 | 6 |
   | Judo | 2 | 3 |
   | Golf | 4 | 5 |
   | Judo | 4 | 2 |
   | Golf | 3 | 7 |
   Answer: 2
   Solution: **Start with the foreign key.** Golf has the PIDs 1, 2, 4 and 3. **Look up the ages.** 19, 23, 25 and 21. **Test.** `Age > 21` keeps 23 and 25 and drops 21. The query returns $\mathbf{2}$ rows.
2. [NAT] In the tables R and S the attribute B is **not** a key. The number of rows returned by `SELECT * FROM R, S WHERE R.B = S.B` is ______ .
   **R**
   | A | B |
   | --- | --- |
   | 1 | x |
   | 2 | x |
   | 3 | y |
   | 4 | z |
   **S**
   | B | C |
   | --- | --- |
   | x | 5 |
   | x | 6 |
   | y | 7 |
   | w | 8 |
   Answer: 5
   Solution: **Without a key, count each value on both sides.** x: 2 rows in R and 2 rows in S make $2\cdot2=4$ pairs. y: $1\cdot1=1$ pair. z and w have no partner. **Add.** $4+1=\mathbf{5}$. The rule "one row for each foreign key" does not apply, because x names two rows of each table.
2b. [NAT] In the tables R and S the attribute B is **not** a key. The number of rows returned by `SELECT * FROM R, S WHERE R.B = S.B` is ______ .
   **R**
   | A | B |
   | --- | --- |
   | 1 | x |
   | 2 | y |
   | 3 | y |
   | 4 | z |
   **S**
   | B | C |
   | --- | --- |
   | y | 5 |
   | y | 6 |
   | y | 7 |
   | x | 8 |
   Answer: 7
   Solution: **Count each value on both sides.** x: $1\cdot1=1$ pair. y: $2\cdot3=6$ pairs. z has no partner. **Add.** $1+6=\mathbf{7}$.
3. [MSQ] DID is the primary key of Dept, which has 5 rows. Emp has 40 rows, and its attribute DID references Dept and is never empty. Which of the following statements is/are correct?
   (A) `SELECT * FROM Dept, Emp` returns 200 rows
   (B) `SELECT * FROM Dept, Emp WHERE Dept.DID = Emp.DID` returns 40 rows
   (C) With one more condition joined by AND, the query in (B) can return more than 40 rows
   (D) `SELECT * FROM Dept, Emp WHERE Dept.DID = Emp.DID` returns 5 rows
   Answer: A, B
   Solution: **Product.** $5\cdot40=200$: (A) is true. **Join.** Each of the 40 rows of Emp fits exactly one department: 40 rows, so (B) is true and (D) is false. **One more condition.** AND can only drop rows, never add them: (C) is false. Answer **(A), (B)**.
3b. [MSQ] CID is the primary key of City, which has 8 rows. Shop has 30 rows, and its attribute CID references City and is never empty. Which of the following statements is/are correct?
   (A) `SELECT * FROM City, Shop` returns 38 rows
   (B) `SELECT * FROM City, Shop WHERE City.CID = Shop.CID` returns 30 rows
   (C) With one more condition joined by AND, the query in (B) returns at most 30 rows
   (D) `SELECT * FROM City, Shop WHERE City.CID = Shop.CID` returns at most 8 rows
   Answer: B, C
   Solution: **Product.** $8\cdot30=240$: (A) is false. **Join.** One row for each of the 30 shops: (B) is true and (D) is false. **One more condition.** AND can only drop rows: (C) is true. Answer **(B), (C)**.
4. [MCQ] How many rows does `SELECT * FROM Item, Stock WHERE Item.ID = Stock.ID AND City = 'Pune' OR Qty > 20` return?
   **Item**
   | ID | Price |
   | --- | --- |
   | 1 | 10 |
   | 2 | 30 |
   **Stock**
   | City | ID | Qty |
   | --- | --- | --- |
   | Pune | 1 | 5 |
   | Goa | 2 | 25 |
   | Pune | 2 | 8 |
   (A) 2
   (B) 3
   (C) 6
   (D) 4
   Answer: D
   Solution: **AND first.** The condition means (`Item.ID = Stock.ID` and Pune) or `Qty > 20`. **First part.** Item 1 with (Pune, 1, 5) and item 2 with (Pune, 2, 8): 2 pairs. **Second part.** The stock row (Goa, 2, 25) has Qty 25, so it stays with **both** items: 2 more pairs, also the pair in which the IDs differ. **Add.** $2+2=4$. Answer **(D)**.
4b. [MCQ] How many rows does `SELECT * FROM Item, Stock WHERE Item.ID = Stock.ID AND City = 'Pune' OR Qty > 7` return?
   **Item**
   | ID | Price |
   | --- | --- |
   | 1 | 10 |
   | 2 | 30 |
   **Stock**
   | City | ID | Qty |
   | --- | --- | --- |
   | Pune | 1 | 5 |
   | Goa | 2 | 25 |
   | Pune | 2 | 8 |
   (A) 5
   (B) 2
   (C) 6
   (D) 3
   Answer: A
   Solution: **AND first.** The condition means (`Item.ID = Stock.ID` and Pune) or `Qty > 7`. **Second part.** The rows with Qty 25 and Qty 8 stay with both items: 4 pairs. **First part.** Item 1 with (Pune, 1, 5) is new. Item 2 with (Pune, 2, 8) is already counted. **Add.** $4+1=5$. Answer **(A)**.

#### Check answers · Count the rows that stay

9. **(d)** 300 and 250. The value 200 is not greater than 200.
10. **(b)** (Pune, Pen, 12) and (Pune, Cap, 25). The value 10 is not greater than 10.
11. **(c)** Chess has the IDs 1, 2 and 3, with the marks 70, 45 and 88. Two of them are greater than 50.
12. **(a), (b)** Copies and Title stand in no condition. With (c) only the sale of Comet stays. With (d) the sale of Comet in Delhi stays as well: 3 rows.
13. **(a)** One output row for each of the 5 rows. Pune and Goa repeat, and they stay.
