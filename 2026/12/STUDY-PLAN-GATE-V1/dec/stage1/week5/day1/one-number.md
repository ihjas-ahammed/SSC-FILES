# First the inner number, then the rows

## Previous-year question

On a relation named **Loan** of a bank:

| loan_number | branch_name | amount |
| --- | --- | --- |
| L11 | Banjara Hills | 90000 |
| L14 | Kondapur | 50000 |
| L15 | SR Nagar | 40000 |
| L22 | SR Nagar | 25000 |
| L23 | Balanagar | 80000 |
| L25 | Kondapur | 70000 |
| L19 | SR Nagar | 65000 |

the following SQL query is executed.

```sql
SELECT L1.loan_number
FROM Loan L1
WHERE L1.amount > (SELECT MAX (L2.amount)
                   FROM Loan L2
                   WHERE L2.branch_name = 'SR Nagar');
```

The number of rows returned by the query is ______ . (Answer in integer)

## Reading

### One number from many rows

A query reads a table and gives back a table. `SELECT` names the columns of the result, `FROM` names the table, and `WHERE` holds a condition. This table is used in the whole reading.

**Player**

| name | team | points |
| --- | --- | --- |
| Abe | Red | 40 |
| Bea | Blue | 55 |
| Cid | Red | 62 |
| Dot | Green | 30 |
| Eli | Blue | 70 |
| Fay | Red | 48 |

An **aggregate function** ==takes the values of one column in many rows and gives back one value.== The five most used are `MAX` (largest), `MIN` (smallest), `SUM` (total), `AVG` (total divided by the number of values) and `COUNT` (how many).

![Five balls fall into a wide funnel and one ball comes out.](assets/term-cues/aggregate-function.jpg)

The **maximum** of a column is ==its largest value: one number, even when several rows hold it.== In Player, `MAX(points)` is 70.

![Five bars of different height; the tallest one carries a flag.](assets/term-cues/maximum.jpg)

> [check 1]
> How many rows does `SELECT MAX(points) FROM Player` give back?
> (a) 6  (b) 1  (c) 3  (d) 70

> [twin 1]
> How many rows does `SELECT SUM(points) FROM Player` give back?
> (a) 1  (b) 6  (c) 305  (d) 3
> Answer: **(a)** One total for all six rows: one row, and it holds the number 305.

The **WHERE clause** ==tests every row of the table and keeps only the rows for which its condition is true.== It works first. The aggregate function sees only the rows that are left.

![A sieve; three big balls stay on it and four small balls fell through.](assets/term-cues/where-clause.jpg)

> [see] First WHERE, then the aggregate
> ```sql
> SELECT MAX(points)
> FROM Player
> WHERE team = 'Red';
> ```
> <->
> | name | points |
> | --- | --- |
> | Abe | 40 |
> | Cid | 62 |
> | Fay | 48 |
>
> `WHERE` keeps these three rows. Then `MAX` gives **62**.
>
> The 70 of Eli is not seen: Eli is not in team Red.

> [check 2]
> What does this query on Player give?
> ```sql
> SELECT MIN(points) FROM Player WHERE team = 'Blue';
> ```
> (a) 30  (b) 70  (c) 40  (d) 55

> [twin 2]
> What does this query on Player give?
> ```sql
> SELECT MIN(points) FROM Player WHERE team = 'Red';
> ```
> (a) 30  (b) 40  (c) 48  (d) 62
> Answer: **(b)** Team Red has 40, 62 and 48. The smallest is 40; the 30 belongs to team Green.

The **row count** `COUNT(*)` is ==the number of rows that are left after WHERE.== It does not add any values.

![Four flat boxes in a pile and a hand clicker beside them.](assets/term-cues/count-of-rows.jpg)

> [check 3]
> What does this query on Player give?
> ```sql
> SELECT COUNT(*) FROM Player WHERE points >= 48;
> ```
> (a) 4  (b) 3  (c) 5  (d) 235

> [twin 3]
> What does this query on Player give?
> ```sql
> SELECT COUNT(*) FROM Player WHERE points > 48;
> ```
> (a) 4  (b) 187  (c) 2  (d) 3
> Answer: **(d)** 55, 62 and 70 are larger than 48. The row with exactly 48 is not kept.

> [check 4]
> What does this query on Player give?
> ```sql
> SELECT AVG(points) FROM Player WHERE team = 'Red';
> ```
> (a) 48  (b) 150  (c) 50  (d) 62

> [twin 4]
> What does this query on Player give?
> ```sql
> SELECT AVG(points) FROM Player WHERE team = 'Blue';
> ```
> (a) 125  (b) 55  (c) 62.5  (d) 70
> Answer: **(c)** Team Blue has 55 and 70: $125/2=62.5$.

### A query inside a query

Who has more points than **every** player of team Red? You need the best Red number first. But `WHERE points > MAX(points)` is not allowed: `WHERE` looks at one row at a time, and an aggregate needs many rows. So the maximum gets a query of its own.

A **subquery** is ==a complete query in brackets that stands inside another query.== We call it the *inner* query, and the query around it the *outer* query.

![A small closed box stands inside a big open box.](assets/term-cues/subquery.jpg)

A **scalar subquery** is ==a subquery that gives back one row with one column: a single value.== You can use it at every place where a number can stand, for example at the right of `>`.

![One ball rolls out of a small closed box.](assets/term-cues/scalar-subquery.jpg)

![One ball comes out of the inner box and lands on a measuring post.](assets/teach-inner.jpg)

Both queries often read the same table. A **table alias** is ==a second, short name for a table in one query.== `FROM Player A` means: read Player and call it A. With A for the outer query and B for the inner query, `A.points` and `B.points` cannot be mixed up.

![Two identical tables; each carries a tag of its own.](assets/term-cues/table-alias.jpg)

> [see] The inner query first, then the outer query
> ```sql
> SELECT A.name
> FROM Player A
> WHERE A.points > (SELECT MAX(B.points)
>                   FROM Player B
>                   WHERE B.team = 'Red');
> ```
> <->
> **Inner query:** team Red has 40, 62, 48. It gives **62**.
>
> **Outer query:** it is now `WHERE A.points > 62`, and it tests **all six** rows. Only Eli (70) is left: **one** row.

The condition `team = 'Red'` belongs only to the inner query. The outer query has no condition on the team, so it looks at every player.

> [check 5]
> What number does the inner query give?
> ```sql
> SELECT A.name FROM Player A
> WHERE A.points < (SELECT MIN(B.points)
>                   FROM Player B
>                   WHERE B.team = 'Red');
> ```
> (a) 30  (b) 62  (c) 48  (d) 40

> [twin 5]
> What number does the inner query give?
> ```sql
> SELECT A.name FROM Player A
> WHERE A.points > (SELECT MAX(B.points)
>                   FROM Player B
>                   WHERE B.team = 'Green');
> ```
> (a) 70  (b) 62  (c) 30  (d) 1
> Answer: **(c)** Team Green has only Dot, with 30. The largest of one value is this value.

> [check 6]
> How many rows does the whole query give?
> ```sql
> SELECT A.name FROM Player A
> WHERE A.points < (SELECT MIN(B.points)
>                   FROM Player B
>                   WHERE B.team = 'Red');
> ```
> (a) 2  (b) 3  (c) 1  (d) 0

> [twin 6]
> How many rows does the whole query give?
> ```sql
> SELECT A.name FROM Player A
> WHERE A.points < (SELECT MIN(B.points)
>                   FROM Player B
>                   WHERE B.team = 'Blue');
> ```
> (a) 3  (b) 2  (c) 0  (d) 4
> Answer: **(a)** The inner number is 55. Abe (40), Dot (30) and Fay (48) are below it.

An inner query that names **only its own alias** does not depend on the row that the outer query looks at. So its value is the same for every row, and you work it out once.

> [check 7]
> A table has 500 rows. The inner query names only its own alias. How many different values does it give while the outer query goes through the rows?
> (a) 1  (b) 500  (c) 250  (d) 499

> [twin 7]
> A table has 80 rows. The inner query names only its own alias. How many different values does it give while the outer query goes through the rows?
> (a) 80  (b) 40  (c) 79  (d) 1
> Answer: **(d)** Nothing in the inner query changes from row to row, so its value is always the same.

> [check 8 msq]
> Which statements about this query are true?
> ```sql
> SELECT A.name FROM Player A
> WHERE A.points > (SELECT MAX(B.points)
>                   FROM Player B
>                   WHERE B.team = 'Blue');
> ```
> (a) The inner query gives the number 70.  (b) The outer query tests only Blue rows.  (c) The outer query tests all six rows.  (d) The result holds the row of Eli.

> [twin 8]
> Which statements about this query are true?
> ```sql
> SELECT A.name FROM Player A
> WHERE A.points < (SELECT MIN(B.points)
>                   FROM Player B
>                   WHERE B.team = 'Blue');
> ```
> (a) The result can hold a Blue row.  (b) The inner query gives the number 55.  (c) The outer query tests only Blue rows.  (d) The result holds a Red row.
> Answer: **(b), (d)** The inner number is 55. The outer query tests all six rows and keeps Abe, Dot and Fay; Abe and Fay are Red. No Blue row is below the Blue minimum.

#### Check answers · One number from many rows

1. **(b)** One value for all rows: one row, and it holds the number 70.
2. **(d)** Team Blue has 55 and 70. The smallest is 55; the 30 belongs to team Green.
3. **(a)** 55, 62, 70 and 48 are at least 48. The number 235 is their sum, not their count.
4. **(c)** Team Red has 40, 62 and 48: $150/3=50$.

### Compare every row with the number

When the inner number is known, the outer query is a simple test. Now one sign decides. A **strict comparison** (`>` or `<`) ==is false when the two values are equal.== The signs `>=` and `<=` also keep the equal values.

![Three pillars at a level bar: one below it, one exactly at it, one above it.](assets/term-cues/strict-comparison.jpg)

![Six pillars at a level bar; two rise above it and one ends exactly at it.](assets/teach-bar.jpg)

So the row that holds the maximum of its group is never in the result of `> (SELECT MAX …)` for the same group. With `>=` it is.

> [check 9]
> The inner query gives 62, the maximum of team Red. How many rows of Player pass the test `A.points >= 62`?
> (a) 1  (b) 2  (c) 3  (d) 4

> [twin 9]
> The inner query gives 55, the minimum of team Blue. How many rows of Player pass the test `A.points <= 55`?
> (a) 3  (b) 5  (c) 2  (d) 4
> Answer: **(d)** 40, 55, 30 and 48. The equal value 55 is kept because of the sign `<=`.

> [check 10]
> How many rows does the query give?
>
> | room | floor | price |
> | --- | --- | --- |
> | 11 | 1 | 900 |
> | 12 | 1 | 1200 |
> | 21 | 2 | 1200 |
> | 22 | 2 | 1500 |
> | 31 | 3 | 1100 |
> | 32 | 3 | 2000 |
>
> ```sql
> SELECT A.room FROM Room A
> WHERE A.price > (SELECT MAX(B.price)
>                  FROM Room B WHERE B.floor = 1);
> ```
> (a) 3  (b) 4  (c) 2  (d) 1

> [twin 10]
> How many rows does the query give?
>
> | room | floor | price |
> | --- | --- | --- |
> | 11 | 1 | 900 |
> | 12 | 1 | 1200 |
> | 21 | 2 | 1200 |
> | 22 | 2 | 1500 |
> | 31 | 3 | 1100 |
> | 32 | 3 | 2000 |
>
> ```sql
> SELECT A.room FROM Room A
> WHERE A.price > (SELECT MAX(B.price)
>                  FROM Room B WHERE B.floor = 2);
> ```
> (a) 2  (b) 1  (c) 3  (d) 0
> Answer: **(b)** The inner number is 1500. Only 2000 is larger; 1500 is equal, so it is not kept.

> [look] Larger than the maximum means larger than every value
> Let the inner rows hold the values $\qa{a_1,\dots,a_k}$, and let $\qb{m}$ be their maximum. By the meaning of a maximum,
> $$\qa{a_i}\le\qb{m}\quad\text{for every }i.$$
> Suppose the test keeps a row with the value $\qc{x}$, so $\qc{x}>\qb{m}$. Then
> $$\qc{x}>\qb{m}\ge\qa{a_i}\quad\text{for every }i,$$
> so $\qc{x}$ is larger than all inner values. Now suppose that $\qc{x}$ is larger than all inner values. The maximum $\qb{m}$ is one of them. Hence
> $$\qc{x}>\qb{m},$$
> and the test keeps the row. The two conditions are the same.
> <->
> ![Three marks at 40, 48 and 62 on a line; the part to the right of 62 is coloured.](assets/setup-over.png)
> <#>
> The value [[c:70]] is above [[b:62]], so it is larger than [[a:40]], [[a:48]] and [[a:62]]. But [[c:55]] is not: it is larger than two of them only.
>
> Larger than the **maximum** is larger than **all**. Larger than the **minimum** is larger than **at least one**.

SQL can also say this in words. `x > ALL (subquery)` is true when $x$ is larger than every value of the subquery. `x > SOME (subquery)` is true when $x$ is larger than at least one value.

> [check 11]
> The subquery gives some values, and none is missing. Which test is the same as `x > SOME (subquery)`?
> (a) $x$ > the maximum  (b) $x$ < the maximum  (c) $x$ < the minimum  (d) $x$ > the minimum

> [twin 11]
> The subquery gives some values, and none is missing. Which test is the same as `x < ALL (subquery)`?
> (a) $x$ < the minimum  (b) $x$ > the minimum  (c) $x$ < the maximum  (d) $x$ > the maximum
> Answer: **(a)** Smaller than every value means smaller than the smallest one.

What if no row passes the inner `WHERE`? Then `MAX` has nothing to look at and gives null. A **null value** is ==a mark that says "no value is known here": it is not 0.== A comparison with null is never true, so `WHERE` keeps no row at all.

![Four trays; three hold a ball, one is empty and has a dashed rim.](assets/term-cues/null-value.jpg)

> [check 12]
> Player has no row of team Pink. How many rows does the query give?
> ```sql
> SELECT A.name FROM Player A
> WHERE A.points > (SELECT MAX(B.points)
>                   FROM Player B
>                   WHERE B.team = 'Pink');
> ```
> (a) 0  (b) 6  (c) 1  (d) 5

> [twin 12]
> Player has no row of team Grey. How many rows does the query give?
> ```sql
> SELECT A.name FROM Player A
> WHERE A.points < (SELECT MIN(B.points)
>                   FROM Player B
>                   WHERE B.team = 'Grey');
> ```
> (a) 6  (b) 1  (c) 0  (d) 3
> Answer: **(c)** The inner query gives null. No comparison with null is true, so no row is kept.

> [check 13]
> The average of all points in Player is about 50.8. How many rows does the query give?
> ```sql
> SELECT A.name FROM Player A
> WHERE A.points > (SELECT AVG(B.points)
>                   FROM Player B);
> ```
> (a) 2  (b) 3  (c) 4  (d) 1

> [twin 13]
> The average of the points of team Blue is 62.5. How many rows does the query give?
> ```sql
> SELECT A.name FROM Player A
> WHERE A.points > (SELECT AVG(B.points)
>                   FROM Player B
>                   WHERE B.team = 'Blue');
> ```
> (a) 2  (b) 1  (c) 3  (d) 0
> Answer: **(b)** Only Eli (70) is above 62.5. Cid (62) is just below it.

Change the team, the sign or the function, and run the query again.

```sql
--! Player(name, team, points): Abe, Red, 40; Bea, Blue, 55; Cid, Red, 62; Dot, Green, 30; Eli, Blue, 70; Fay, Red, 48
SELECT A.name, A.points
FROM Player A
WHERE A.points > (SELECT MAX(B.points)
                  FROM Player B
                  WHERE B.team = 'Red');
```

#### Check answers · A query inside a query

5. **(d)** Team Red has 40, 62 and 48. The smallest is 40.
6. **(c)** Only Dot (30) is below 40.
7. **(a)** Nothing in the inner query changes from row to row, so its value is always the same.
8. **(a), (c)** The inner number is 70, and the outer query tests all six rows. Eli has exactly 70, and $70>70$ is false.

## Practice

1. [NAT] The table Flat is given. The number of rows returned by the query is ______ .

   | flat | area | rent |
   | --- | --- | --- |
   | F1 | North | 18 |
   | F2 | South | 24 |
   | F3 | East | 30 |
   | F4 | South | 27 |
   | F5 | North | 33 |
   | F6 | East | 21 |
   | F7 | South | 36 |

   `SELECT A.flat FROM Flat A WHERE A.rent > (SELECT MIN(B.rent) FROM Flat B WHERE B.area = 'South') AND A.rent < (SELECT MAX(C.rent) FROM Flat C WHERE C.area = 'North')`
   Answer: 2
   Hint: Work out each inner query alone first. You get two numbers. Then test every row of the table against both, and look at the signs: is an equal value kept?
   Solution: **First inner number.** South has 24, 27, 36: the minimum is 24. **Second inner number.** North has 18, 33: the maximum is 33. **All seven rows.** $24<\text{rent}<33$ keeps 30 (F3) and 27 (F4): $\mathbf{2}$ rows. The ends 24 and 33 are not kept.
   ![The seven rents on a line; only 27 and 30 lie between 24 and 33.](assets/sol-between.png)
1b. [NAT] The table Flat is given. The number of rows returned by the query is ______ .

   | flat | area | rent |
   | --- | --- | --- |
   | F1 | North | 18 |
   | F2 | South | 24 |
   | F3 | East | 30 |
   | F4 | South | 27 |
   | F5 | North | 33 |
   | F6 | East | 21 |
   | F7 | South | 36 |

   `SELECT A.flat FROM Flat A WHERE A.rent >= (SELECT MIN(B.rent) FROM Flat B WHERE B.area = 'East') AND A.rent < (SELECT MAX(C.rent) FROM Flat C WHERE C.area = 'South')`
   Answer: 5
   Solution: **First inner number.** East has 30, 21: the minimum is 21. **Second inner number.** South has the maximum 36. **All seven rows.** $21\le\text{rent}<36$ keeps 24, 30, 27, 33 and 21: $\mathbf{5}$ rows. The equal value 21 is kept, the equal value 36 is not.
2. [NAT] The table Trip is given. The query returns one row with one number. This number is ______ .

   | trip | driver | km |
   | --- | --- | --- |
   | 1 | Ann | 24 |
   | 2 | Bob | 30 |
   | 3 | Ann | 36 |
   | 4 | Cy | 27 |
   | 5 | Bob | 18 |
   | 6 | Ann | 27 |
   | 7 | Cy | 33 |

   `SELECT COUNT(*) FROM Trip A WHERE A.km > (SELECT AVG(B.km) FROM Trip B WHERE B.driver = 'Ann')`
   Answer: 3
   Hint: First find the average of Ann's trips only. Then go through all trips of all drivers, not only hers.
   Solution: **Inner number.** Ann has 24, 36, 27: $87/3=29$. **All seven rows.** 30, 36 and 33 are larger than 29. **Count.** `COUNT(*)` gives the number $\mathbf{3}$. The result has one row; the question asks for the number in it.
2b. [NAT] The table Trip is given. The query returns one row with one number. This number is ______ .

   | trip | driver | km |
   | --- | --- | --- |
   | 1 | Ann | 24 |
   | 2 | Bob | 30 |
   | 3 | Ann | 36 |
   | 4 | Cy | 27 |
   | 5 | Bob | 18 |
   | 6 | Ann | 27 |
   | 7 | Cy | 33 |

   `SELECT COUNT(*) FROM Trip A WHERE A.km > (SELECT AVG(B.km) FROM Trip B WHERE B.driver = 'Bob')`
   Answer: 5
   Solution: **Inner number.** Bob has 30, 18: $48/2=24$. **All seven rows.** 30, 36, 27, 27 and 33 are larger than 24; the 24 itself is not. **Count.** The number is $\mathbf{5}$.
3. [MSQ] The table Score is given. Which of the following statements is/are correct?

   | id | grp | v |
   | --- | --- | --- |
   | 1 | X | 5 |
   | 2 | X | 9 |
   | 3 | Y | 9 |
   | 4 | Y | 12 |
   | 5 | Z | 12 |
   | 6 | Z | 3 |

   (A) The test v > (SELECT MAX(v) FROM Score WHERE grp = 'X') keeps 2 rows
   (B) The test v >= (SELECT MAX(v) FROM Score WHERE grp = 'Y') keeps 1 row
   (C) The test v < (SELECT MIN(v) FROM Score WHERE grp = 'Y') keeps 2 rows
   (D) The test v > (SELECT MAX(v) FROM Score WHERE grp = 'W') keeps 6 rows
   Answer: A, C
   Hint: Turn each inner query into one number and write it down. Then count rows, equal values too. For (D), ask what MAX gives when there is no row at all.
   Solution: **(A)** The number is 9; 12 and 12 are larger: true. **(B)** The number is 12; both rows with 12 are kept: 2 rows, false. **(C)** The number is 9; 5 and 3 are smaller: true. **(D)** No row has the group W, so the number is null and no row is kept: false. Answer **(A), (C)**.
3b. [MSQ] The table Score is given. Which of the following statements is/are correct?

   | id | grp | v |
   | --- | --- | --- |
   | 1 | X | 7 |
   | 2 | X | 4 |
   | 3 | Y | 10 |
   | 4 | Y | 7 |
   | 5 | Z | 10 |
   | 6 | Z | 2 |

   (A) The test v < (SELECT MIN(v) FROM Score WHERE grp = 'X') keeps 2 rows
   (B) The test v > (SELECT MAX(v) FROM Score WHERE grp = 'X') keeps 2 rows
   (C) The test v >= (SELECT MAX(v) FROM Score WHERE grp = 'Z') keeps 2 rows
   (D) The test v < (SELECT MIN(v) FROM Score WHERE grp = 'W') keeps 6 rows
   Answer: B, C
   Solution: **(A)** The number is 4; only 2 is smaller: 1 row, false. **(B)** The number is 7; 10 and 10 are larger: true. **(C)** The number is 10; both rows with 10 are kept: true. **(D)** There is no group W, the number is null, no row is kept: false. Answer **(B), (C)**.
4. [MCQ] A table Score(id, grp, v) has no null values. Which query gives the ids of all rows that hold the largest v of the whole table?
   (A) `SELECT id FROM Score WHERE v = MAX(v)`
   (B) `SELECT id FROM Score WHERE v = (SELECT MAX(v) FROM Score)`
   (C) `SELECT id FROM Score WHERE v > (SELECT MAX(v) FROM Score)`
   (D) `SELECT id FROM Score WHERE v > ALL (SELECT v FROM Score)`
   Answer: B
   Hint: Test each query on a tiny table, for example with the values 5, 9, 9. Which query gives back both rows with 9?
   Solution: **(A)** An aggregate cannot stand directly in `WHERE`: an error. **(B)** The inner number is the largest v, and every row that is equal to it is kept: right. **(C)** No row is larger than the maximum: empty. **(D)** No row is larger than every row, because it is not larger than itself: empty. Answer **(B)**.
4b. [MCQ] A table Score(id, grp, v) has no null values, and group X is not empty. Which query gives the ids of all rows with a v larger than every v of group X?
   (A) `SELECT id FROM Score WHERE v > (SELECT MIN(v) FROM Score WHERE grp = 'X')`
   (B) `SELECT id FROM Score WHERE v >= (SELECT MAX(v) FROM Score WHERE grp = 'X')`
   (C) `SELECT id FROM Score WHERE v = (SELECT MAX(v) FROM Score WHERE grp = 'X')`
   (D) `SELECT id FROM Score WHERE v > (SELECT MAX(v) FROM Score WHERE grp = 'X')`
   Answer: D
   Solution: **Larger than every value** is larger than the maximum: (D). **(A)** Larger than the minimum is larger than at least one value only. **(B)** This also keeps the rows equal to the maximum. **(C)** This keeps only the equal rows. Answer **(D)**.

#### Check answers · Compare every row with the number

9. **(b)** 62 and 70. The equal value 62 is kept because of the sign `>=`.
10. **(c)** The inner number is 1200. 1500 and 2000 are larger; the 1200 on floor 2 is equal, so it is not kept.
11. **(d)** Larger than at least one value means larger than the smallest one.
12. **(a)** The inner query gives null. No comparison with null is true, so no row is kept.
13. **(b)** 55, 62 and 70 are above the average.
