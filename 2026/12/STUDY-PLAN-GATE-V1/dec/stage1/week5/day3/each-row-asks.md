# Every row asks its own question

## Previous-year question

Let **Account** be a relation as shown.

| AccNo | Balance |
| --- | --- |
| A1 | 5000 |
| A2 | 5000 |
| A3 | 10000 |
| A4 | 15000 |
| A5 | 18000 |

Consider the given SQL query.

```sql
SELECT AccNo FROM Account AS A
WHERE (SELECT COUNT(*) FROM Account AS B
       WHERE A.Balance < B.Balance)
   >= (SELECT COUNT(*) FROM Account AS C
       WHERE A.Balance > C.Balance)
```

The number of rows returned by the SQL query is ______ . (Answer in integer)

## Reading

### The inner query looks at the outer row

This table is used in the whole reading. It holds the run of each person in km.

**Runner**

| name | club | km |
| --- | --- | --- |
| Ana | East | 12 |
| Ben | West | 8 |
| Cem | East | 8 |
| Dia | West | 15 |
| Edo | East | 20 |
| Fay | North | 10 |

A query with an inner query can use one table twice. It then needs two short names: `Runner AS A` outside and `Runner AS B` inside. The **outer row** is ==the one row of the outer table that is tested at this moment.== The outer query tests its rows one after another.

![A row of tiles; one of them is lifted out.](assets/term-cues/outer-row.jpg)

An **outer reference** is ==a name such as `A.km` inside the inner query: it stands for the value in the outer row.== For the outer row Ana, `A.km` is 12.

![A line leads from the lifted tile into a small box.](assets/term-cues/outer-reference.jpg)

A **correlated subquery** is ==an inner query with an outer reference, so it has to be worked out again for every outer row.== Without an outer reference the inner result is the same for all rows, and once is enough.

![Three tiles; beside each tile stands its own small box.](assets/term-cues/correlated-subquery.jpg)

> [check 1]
> The outer table Runner has 6 rows. The inner query uses `A.km`. For how many outer rows must the inner result be found?
> (a) 1  (b) 6  (c) 36  (d) 5

> [twin 1]
> The outer table has 9 rows. The inner query uses no value of the outer row. How many different inner results are there?
> (a) 9  (b) 81  (c) 1  (d) 0
> Answer: **(c)** Nothing in the inner query changes, so one result is used for all 9 rows.

> [check 2]
> The outer row is Ana. What does the inner query give?
> ```sql
> SELECT COUNT(*) FROM Runner AS B
> WHERE B.km > A.km
> ```
> (a) 2  (b) 3  (c) 6  (d) 12

> [twin 2]
> The outer row is Fay. What does the inner query give?
> ```sql
> SELECT COUNT(*) FROM Runner AS B
> WHERE B.km > A.km
> ```
> (a) 2  (b) 4  (c) 10  (d) 3
> Answer: **(d)** Fay ran 10 km. Larger are 12, 15 and 20.

> [check 3]
> The outer query uses `Runner AS A`. Which inner query is correlated?
> (a) `SELECT MAX(B.km) FROM Runner AS B`  (b) `SELECT COUNT(*) FROM Runner AS B WHERE B.km > 10`  (c) `SELECT COUNT(*) FROM Runner AS B WHERE B.club = A.club`  (d) `SELECT AVG(B.km) FROM Runner AS B WHERE B.club = 'East'`

> [twin 3]
> The outer query uses `Runner AS A`. Which inner query is correlated?
> (a) `SELECT MAX(B.km) FROM Runner AS B WHERE B.km < A.km`  (b) `SELECT MIN(B.km) FROM Runner AS B`  (c) `SELECT COUNT(*) FROM Runner AS B WHERE B.club = 'West'`  (d) `SELECT SUM(B.km) FROM Runner AS B WHERE B.km > 9`
> Answer: **(a)** Only this one uses a value of the outer row, `A.km`.

The **inner count** is ==the result of `COUNT(*)` in the inner query for one outer row; when no row fits, it is 0.== So a comparison with it always works. `MAX` and `MIN` are different: over no rows they give NULL, and a comparison with NULL is not true.

![An empty tray with a counter beside it.](assets/term-cues/inner-count.jpg)

> [check 4]
> The outer row is Edo, the largest one. What does `SELECT COUNT(*) FROM Runner AS B WHERE B.km > A.km` give?
> (a) NULL  (b) 1  (c) An error  (d) 0

> [twin 4]
> The outer row is Edo, the largest one. What does `SELECT MAX(B.km) FROM Runner AS B WHERE B.km > A.km` give?
> (a) 20  (b) NULL  (c) 0  (d) An error
> Answer: **(b)** No row fits. `MAX` over no rows gives NULL, only `COUNT` gives 0.

### Count the larger ones

For one outer row we can count two groups: the rows with a larger value and the rows with a smaller value.

The **larger count** of a row is ==the number of rows whose value is larger than its own; equal values are not counted.== For Ana it is 2. The largest row has the larger count 0.

![Bars in a row; the two bars higher than the marked one are coloured.](assets/term-cues/larger-count.jpg)

The **rank** of a row is ==its larger count plus 1.== Edo has rank 1, Dia rank 2, Ana rank 3. Ben and Cem have the same value, so both have rank 5.

![A stand with three steps.](assets/term-cues/rank.jpg)

![A staircase of blocks; from the marked step two arrows go to the higher and to the lower steps.](assets/teach-two-sides.jpg)

> [look] Two counts for one outer row
> Take the values $3,3,\qa{7},9,11,14$ and let the outer row be $\qa{7}$. The inner query with `<` counts the values above 7, which are 9, 11 and 14:
> $$\qb{L}=\qb{3}.$$
> The inner query with `>` counts the values below 7, which are 3 and 3:
> $$\qc{S}=\qc{2}.$$
> The outer row passes exactly when the first count is at least the second:
> $$\qb{3}\ge\qc{2}.$$
> So the row with 7 is kept.
> <->
> ![Six dots on a number line; the dots right of 7 and the dots left of 7 are framed.](assets/setup-counts.png)
> <#>
> For the outer row 9: larger [[b:2]], smaller [[c:3]]. $2\ge3$ is false, so this row is left out.
>
> **Equal values** are in neither count. Work out both counts **for every row**.

> [check 5]
> Which runner does this query return?
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE (SELECT COUNT(*) FROM Runner AS B
>        WHERE B.km > A.km) = 1
> ```
> (a) Edo  (b) Ana  (c) Dia  (d) Ben

> [twin 5]
> Which runner does this query return?
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE (SELECT COUNT(*) FROM Runner AS B
>        WHERE B.km > A.km) = 3
> ```
> (a) Dia  (b) Cem  (c) Ana  (d) Fay
> Answer: **(d)** Exactly three values are larger than 10: 12, 15 and 20.

> [check 6]
> What is the rank of Cem (8 km) when the largest value has rank 1?
> (a) 4  (b) 6  (c) 2  (d) 5

> [twin 6]
> What is the rank of Fay (10 km) when the largest value has rank 1?
> (a) 3  (b) 4  (c) 5  (d) 2
> Answer: **(b)** Three values are larger, and $3+1=4$.

> [check 7]
> How many rows does this query return?
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE (SELECT COUNT(*) FROM Runner AS B
>        WHERE B.km > A.km) < 5
> ```
> (a) 6  (b) 5  (c) 4  (d) 2

> [twin 7]
> How many rows does this query return?
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE (SELECT COUNT(*) FROM Runner AS B
>        WHERE B.km > A.km) < 3
> ```
> (a) 2  (b) 4  (c) 3  (d) 5
> Answer: **(c)** The larger counts below 3 are 0 (Edo), 1 (Dia) and 2 (Ana).

The **lower half test** ==keeps a row when at least as many values are larger than its own as are smaller.== It keeps the small values and, when the two counts are equal, the row in the middle.

![A balance: more blocks lie on the side of the larger ones.](assets/term-cues/lower-half-test.jpg)

> [check 8 msq]
> Which statements about this query are true?
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE (SELECT COUNT(*) FROM Runner AS B WHERE B.km > A.km)
>    >= (SELECT COUNT(*) FROM Runner AS C WHERE C.km < A.km)
> ```
> (a) Fay is in the result.  (b) Ana is in the result.  (c) The result has 3 rows.  (d) Only the rows with the smallest value are in the result.

> [twin 8]
> Which statements about this query are true?
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE (SELECT COUNT(*) FROM Runner AS B WHERE B.km > A.km)
>    <= (SELECT COUNT(*) FROM Runner AS C WHERE C.km < A.km)
> ```
> (a) Fay is in the result.  (b) Ana is in the result.  (c) The result has 3 rows.  (d) Ben is in the result.
> Answer: **(b), (c)** Now the large values stay: Ana (2 larger, 3 smaller), Dia (1, 4) and Edo (0, 5).

#### Check answers · The inner query looks at the outer row

1. **(b)** The value `A.km` changes with the outer row, so there is one inner result for each of the 6 rows.
2. **(a)** Ana ran 12 km. Larger are 15 and 20.
3. **(c)** Only this one uses a value of the outer row, `A.club`.
4. **(d)** No row is larger than 20, and `COUNT(*)` over no rows is 0.

### Is there one at all?

Often the number does not matter, only whether there is a fitting row. The **EXISTS test** ==is true when the inner query gives at least one row.== What stands after the inner `SELECT` plays no part: `SELECT *` and `SELECT 1` give the same test.

![A box with a lid that is open a little; one ball is inside.](assets/term-cues/exists-test.jpg)

The **NOT EXISTS test** ==is true when the inner query gives no row at all.== It is the way to say "there is no better one".

![An open box that is empty.](assets/term-cues/not-exists-test.jpg)

> [see] The largest row of each club
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE NOT EXISTS
>   (SELECT * FROM Runner AS B
>    WHERE B.club = A.club
>      AND B.km > A.km);
> ```
> <->
> | outer row | larger in its club | kept |
> | --- | --- | --- |
> | Ana | Edo | no |
> | Ben | Dia | no |
> | Cem | Ana, Edo | no |
> | Dia | none | yes |
> | Edo | none | yes |
> | Fay | none | yes |

> [graph] counts Larger and smaller values, counted from every place

> [check 9]
> How many rows does this query return?
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE EXISTS (SELECT * FROM Runner AS B
>               WHERE B.club = A.club AND B.km > A.km)
> ```
> (a) 2  (b) 3  (c) 4  (d) 6

> [twin 9]
> How many rows does this query return?
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE EXISTS (SELECT * FROM Runner AS B
>               WHERE B.club <> A.club AND B.km = A.km)
> ```
> (a) 2  (b) 1  (c) 0  (d) 6
> Answer: **(a)** Ben and Cem have the same value and different clubs. Each of them finds the other one.

> [check 10]
> In an `EXISTS` test, `SELECT *` is changed into `SELECT 1`. What happens to the result?
> (a) Nothing changes.  (b) Only one row is returned.  (c) The test is always true.  (d) The test is always false.

> [twin 10]
> The inner query of an `EXISTS` test gives one row, and this row holds only NULL. What is the test?
> (a) False  (b) An error  (c) True  (d) NULL
> Answer: **(c)** There is a row, and what it holds plays no part.

> [check 11]
> What does this query list?
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE NOT EXISTS (SELECT * FROM Runner AS B
>                   WHERE B.km > A.km)
> ```
> (a) All runners except the best one  (b) The runners who are alone in their club  (c) The best runner of each club  (d) The runner or runners with the largest value

> [twin 11]
> What does this query list?
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE EXISTS (SELECT * FROM Runner AS B
>               WHERE B.km > A.km)
> ```
> (a) The best runner of each club  (b) All runners except the best one  (c) The runner or runners with the largest value  (d) The runners who are alone in their club
> Answer: **(b)** Everybody for whom there is a larger value. Only the largest value finds none.

The **group size** of a row can be found in the same way: it is ==the number of rows that agree with the outer row in one column.== The outer row agrees with itself, so its group size is at least 1.

![Tiles of three shapes; the tiles of the same shape as the lifted one are coloured.](assets/term-cues/group-size.jpg)

> [check 12]
> How many rows does this query return?
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE (SELECT COUNT(*) FROM Runner AS B
>        WHERE B.club = A.club) >= 2
> ```
> (a) 2  (b) 3  (c) 5  (d) 6

> [twin 12]
> How many rows does this query return?
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE (SELECT COUNT(*) FROM Runner AS B
>        WHERE B.club = A.club) = 3
> ```
> (a) 3  (b) 1  (c) 6  (d) 2
> Answer: **(a)** Only East has three runners: Ana, Cem and Edo. Each of them is returned.

> [check 13]
> Here the outer reference was forgotten. How many rows does the query return?
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE EXISTS (SELECT * FROM Runner AS B
>               WHERE B.km > 18)
> ```
> (a) 1  (b) 6  (c) 0  (d) 5

> [twin 13]
> Here the outer reference was forgotten. How many rows does the query return?
> ```sql
> SELECT A.name FROM Runner AS A
> WHERE EXISTS (SELECT * FROM Runner AS B
>               WHERE B.km > 25)
> ```
> (a) 6  (b) 1  (c) 5  (d) 0
> Answer: **(d)** No value is above 25, so the same test is false for all six rows.

```sql
--! Account(AccNo, Balance): A1, 900; A2, 400; A3, 700; A4, 400; A5, 200; A6, 700
SELECT A.AccNo,
  (SELECT COUNT(*) FROM Account AS B WHERE A.Balance < B.Balance) AS larger,
  (SELECT COUNT(*) FROM Account AS C WHERE A.Balance > C.Balance) AS smaller
FROM Account AS A;
```

#### Check answers · Count the larger ones

5. **(c)** Exactly one value is larger than 15, the 20 of Edo.
6. **(d)** Four values are larger than 8, and $4+1=5$. Ben has the same rank.
7. **(a)** The largest count is 4, for Ben and Cem. So all six rows pass.
8. **(a), (c)** Ben and Cem have 4 larger and 0 smaller values, Fay has 3 and 2. Ana has 2 and 3, so she is left out.

## Practice

1. [NAT] The table Stock has one row for each item. The number of rows returned by the query is ______ .

   | item | qty |
   | --- | --- |
   | P | 4 |
   | Q | 9 |
   | R | 6 |
   | S | 4 |
   | T | 9 |
   | U | 15 |
   | V | 9 |

   `SELECT A.item FROM Stock AS A WHERE (SELECT COUNT(*) FROM Stock AS B WHERE A.qty < B.qty) >= (SELECT COUNT(*) FROM Stock AS C WHERE A.qty > C.qty)`

   Answer: 3
   Hint: Sort the quantities. For each value, write how many are larger and how many are smaller.
   Solution: **Sorted.** 4, 4, 6, 9, 9, 9, 15. **Counts (larger, smaller).** 4: 5 and 0. 6: 4 and 2. 9: 1 and 3. 15: 0 and 6. **Kept.** Both rows with 4 and the row with 6: $\mathbf{3}$.
   ![The seven quantities in order with the larger and smaller counts.](assets/sol-stock.png)
1b. [NAT] The table Stock has one row for each item. The number of rows returned by the query is ______ .

   | item | qty |
   | --- | --- |
   | P | 5 |
   | Q | 12 |
   | R | 2 |
   | S | 5 |
   | T | 8 |
   | U | 5 |
   | V | 11 |

   `SELECT A.item FROM Stock AS A WHERE (SELECT COUNT(*) FROM Stock AS B WHERE A.qty < B.qty) >= (SELECT COUNT(*) FROM Stock AS C WHERE A.qty > C.qty)`

   Answer: 4
   Solution: **Sorted.** 2, 5, 5, 5, 8, 11, 12. **Counts (larger, smaller).** 2: 6 and 0. 5: 3 and 1. 8: 2 and 4. 11: 1 and 5. 12: 0 and 6. **Kept.** The row with 2 and the three rows with 5: $\mathbf{4}$.
2. [NAT] In SQL, `COUNT(DISTINCT x)` counts equal values only once. The number of rows returned by the query is ______ .

   | id | v |
   | --- | --- |
   | 1 | 9 |
   | 2 | 7 |
   | 3 | 7 |
   | 4 | 5 |
   | 5 | 9 |

   `SELECT A.id FROM Score AS A WHERE (SELECT COUNT(DISTINCT B.v) FROM Score AS B WHERE B.v > A.v) = 1`

   Answer: 2
   Hint: List the different values from large to small. Find the value with one different value above it, then count its rows.
   Solution: **Different values.** 9, 7, 5. **Exactly one larger value** has the 7: only the 9 is larger, and it counts once. **Rows with 7.** The ids 2 and 3: $\mathbf{2}$.
2b. [NAT] In SQL, `COUNT(DISTINCT x)` counts equal values only once. The number of rows returned by the query is ______ .

   | id | v |
   | --- | --- |
   | 1 | 6 |
   | 2 | 9 |
   | 3 | 8 |
   | 4 | 6 |
   | 5 | 8 |
   | 6 | 3 |
   | 7 | 6 |

   `SELECT A.id FROM Score AS A WHERE (SELECT COUNT(DISTINCT B.v) FROM Score AS B WHERE B.v > A.v) = 2`

   Answer: 3
   Solution: **Different values.** 9, 8, 6, 3. **Exactly two larger values** has the 6: 9 and 8. **Rows with 6.** The ids 1, 4 and 7: $\mathbf{3}$.
3. [MSQ] The table Emp(id, team, pay) has the key id and holds no NULL. Which conditions after `SELECT A.id FROM Emp AS A WHERE` list exactly the best paid employees of each team?
   (A) `NOT EXISTS (SELECT * FROM Emp AS B WHERE B.team = A.team AND B.pay > A.pay)`
   (B) `A.pay = (SELECT MAX(B.pay) FROM Emp AS B WHERE B.team = A.team)`
   (C) `A.pay = (SELECT MAX(B.pay) FROM Emp AS B)`
   (D) `(SELECT COUNT(*) FROM Emp AS B WHERE B.team = A.team AND B.pay > A.pay) = 0`
   Answer: A, B, D
   Hint: Ask for each condition: whose pay is it compared with, the own team or the whole table?
   Solution: **(A)** Nobody in the same team has more: right. **(B)** The pay is the maximum of its own team: right. **(C)** The outer reference is missing: this is the maximum of the whole table, wrong. **(D)** The number of better paid people in the team is 0: right. Answer **(A), (B), (D)**.
3b. [MSQ] The table Emp(id, team, pay) has the key id and holds no NULL. Which conditions after `SELECT A.id FROM Emp AS A WHERE` list exactly the employees who are not alone in their team?
   (A) `EXISTS (SELECT * FROM Emp AS B WHERE B.team = A.team)`
   (B) `EXISTS (SELECT * FROM Emp AS B WHERE B.team = A.team AND B.id <> A.id)`
   (C) `(SELECT COUNT(*) FROM Emp AS B WHERE B.team = A.team) >= 2`
   (D) `NOT EXISTS (SELECT * FROM Emp AS B WHERE B.team = A.team AND B.id <> A.id)`
   Answer: B, C
   Solution: **(A)** Every row finds itself, so the test is always true: wrong. **(B)** There is another employee in the team: right. **(C)** The group size counts the employee too, so 2 is needed: right. **(D)** This lists those who are alone: wrong. Answer **(B), (C)**.
4. [MCQ] Customer has the key cid, and each row of Orders names one customer in its column cid. What does the query list?

   `SELECT C.cid FROM Customer AS C WHERE NOT EXISTS (SELECT * FROM Orders AS O WHERE O.cid = C.cid AND O.amount > 100)`

   (A) The customers without any order
   (B) The customers with at least one order of at most 100
   (C) The customers without an order above 100
   (D) The customers whose orders are all above 100
   Answer: C
   Hint: Say what the inner query returns for one customer. Then think of a customer without any order.
   Solution: **Inner query.** The orders above 100 of this customer. **NOT EXISTS.** There is none. A customer without any order is listed too, but not only such customers. Answer **(C)**.
4b. [MCQ] Customer has the key cid, and each row of Orders names one customer in its column cid. What does the query list?

   `SELECT C.cid FROM Customer AS C WHERE EXISTS (SELECT * FROM Orders AS O WHERE O.cid = C.cid AND O.amount > 100)`

   (A) The customers whose orders are all above 100
   (B) The customers with at least one order above 100
   (C) The customers with exactly one order above 100
   (D) The customers with at least one order
   Answer: B
   Solution: **Inner query.** The orders above 100 of this customer. **EXISTS.** There is at least one. Other orders may be smaller, and there may be more than one large order. Answer **(B)**.

#### Check answers · Is there one at all?

9. **(b)** Ana and Cem find a larger value in East, Ben finds one in West.
10. **(a)** The test only asks whether there is a row.
11. **(d)** For the largest value there is no larger one. If two runners shared it, both would be listed.
12. **(c)** East has 3 runners and West has 2. Fay is alone in North.
13. **(b)** Edo ran 20 km, so the inner query always gives a row, and the test is true for every outer row.
