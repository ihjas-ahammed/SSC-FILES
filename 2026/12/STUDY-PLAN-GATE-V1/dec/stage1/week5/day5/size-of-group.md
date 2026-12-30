# One row for each group, joined back to its members

## Previous-year question

Consider a table Employee(EmpID, TeamID), where the column EmpID (ID of an employee) is the primary key. The column TeamID denotes the team ID of the team of which the employee is a member. TeamID is a NOT NULL column.

We want to display the size of the team (denoted as TeamSize) in which each employee is a member by using SQL. As an example, the desired output for the given Employee table is also shown in tabular form.

Which of the following is/are correct?

**Employee**

| EmpID | TeamID |
| --- | --- |
| 1 | 8 |
| 2 | 8 |
| 3 | 8 |
| 4 | 7 |
| 5 | 7 |
| 6 | 9 |

**Output**

| EmpID | TeamSize |
| --- | --- |
| 1 | 3 |
| 2 | 3 |
| 3 | 3 |
| 4 | 2 |
| 5 | 2 |
| 6 | 1 |

- (A) `SELECT E.EmpID, B.TeamSize FROM Employee AS E, (SELECT TeamID, COUNT(TeamID) AS TeamSize FROM Employee GROUP BY TeamID) AS B WHERE E.TeamID = B.TeamID`
- (B) `SELECT A.EmpID, COUNT(B.TeamID) AS TeamSize FROM Employee AS A, Employee AS B WHERE A.TeamID = B.TeamID AND A.EmpID = B.EmpID GROUP BY A.EmpID`
- (C) `SELECT B.EmpID, B.TeamSize FROM (SELECT EmpID, COUNT(TeamID) AS TeamSize FROM Employee GROUP BY EmpID) AS B`
- (D) `SELECT A.EmpID, B.TeamSize FROM Employee AS A, (SELECT COUNT(TeamID) AS TeamSize FROM Employee GROUP BY TeamID) AS B WHERE A.TeamID = B.TeamID`

## Reading

### One row for each group

This table is used in the whole reading. The column `id` is the key, and `len` is the length in minutes.

**Song**

| id | album | len |
| --- | --- | --- |
| 1 | Sun | 4 |
| 2 | Sea | 3 |
| 3 | Sun | 5 |
| 4 | Ice | 4 |
| 5 | Sun | 2 |
| 6 | Sea | 6 |
| 7 | Sun | 4 |

The **GROUP BY clause** ==puts all rows with the same value into one group.== `GROUP BY album` makes three groups: Sun, Sea and Ice.

![Tiles sorted into three heaps.](assets/term-cues/group-by-clause.jpg)

The **grouped table** is ==the result: it has exactly one row for each group.== The single songs are gone. `COUNT(*)` or `MAX(len)` is worked out once for each group.

![A tall stack becomes a stack of three.](assets/term-cues/grouped-table.jpg)

> [check 1]
> How many rows does this query return?
> ```sql
> SELECT album, COUNT(*) FROM Song
> GROUP BY album
> ```
> (a) 7  (b) 4  (c) 3  (d) 1

> [twin 1]
> How many rows does this query return?
> ```sql
> SELECT len, COUNT(*) FROM Song
> GROUP BY len
> ```
> (a) 7  (b) 5  (c) 3  (d) 4
> Answer: **(b)** The lengths are 2, 3, 4, 5 and 6. The three songs with 4 minutes share one row.

> [check 2]
> The query is `SELECT album, COUNT(*) FROM Song GROUP BY album`. What is the count in the row of Sea?
> (a) 2  (b) 1  (c) 9  (d) 7

> [twin 2]
> The query is `SELECT album, COUNT(*) FROM Song GROUP BY album`. What is the count in the row of Sun?
> (a) 3  (b) 15  (c) 7  (d) 4
> Answer: **(d)** The songs 1, 3, 5 and 7 are on Sun.

A **column alias** is ==a name for a result column, given with `AS`.== In `COUNT(*) AS n` the count is called `n`.

![A box with a blank tag.](assets/term-cues/column-alias.jpg)

> [check 3]
> The query is `SELECT album, MAX(len) AS m FROM Song GROUP BY album`. What is `m` in the row of Sun?
> (a) 4  (b) 15  (c) 6  (d) 5

> [twin 3]
> The query is `SELECT album, SUM(len) AS s FROM Song GROUP BY album`. What is `s` in the row of Sea?
> (a) 9  (b) 2  (c) 6  (d) 3
> Answer: **(a)** The lengths 3 and 6 are added.

After grouping, a **visible column** is ==a column of the `GROUP BY` clause; every other column may only stand inside a function such as `COUNT` or `MAX`.== A group has many ids, so one row cannot show "the id".

![A wall with one open window.](assets/term-cues/visible-column.jpg)

> [check 4]
> Which query is correct in standard SQL?
> (a) `SELECT id, COUNT(*) FROM Song GROUP BY album`  (b) `SELECT album, MIN(len) FROM Song GROUP BY album`  (c) `SELECT album, len FROM Song GROUP BY album`  (d) `SELECT id, album FROM Song GROUP BY album`

> [twin 4]
> Which query is correct in standard SQL?
> (a) `SELECT album, len FROM Song GROUP BY len`  (b) `SELECT id FROM Song GROUP BY len`  (c) `SELECT len, COUNT(id) FROM Song GROUP BY len`  (d) `SELECT album, SUM(len) FROM Song GROUP BY len`
> Answer: **(c)** `len` is the grouping column, and `id` stands inside `COUNT`.

### Give the count back to every member

The grouped table has one row for each album. But often every song shall show the size of its album. The way is: group first, then join.

A **derived table** is ==an inner query in the `FROM` clause: its result is used like a table and gets a name.==

![A small table on a tray.](assets/term-cues/derived-table.jpg)

To **join back** means: ==compare the grouping column of the old table with the same column of the derived table.== Every song then finds the one row of its own album.

![Six tiles, each joined to one of three tiles.](assets/term-cues/join-back.jpg)

> [see] Each song with the size of its album
> ```sql
> SELECT A.id, B.n
> FROM Song AS A,
>   (SELECT album, COUNT(*) AS n
>    FROM Song
>    GROUP BY album) AS B
> WHERE A.album = B.album
> ```
> <->
> | B.album | B.n | ids |
> | --- | --- | --- |
> | Sun | 4 | 1, 3, 5, 7 |
> | Sea | 2 | 2, 6 |
> | Ice | 1 | 4 |

![Three piles of tiles, each with a tag above it.](assets/teach-tags.jpg)

> [check 5]
> How many rows does this query return?
> ```sql
> SELECT A.id, B.n FROM Song AS A,
>   (SELECT album, COUNT(*) AS n
>    FROM Song GROUP BY album) AS B
> WHERE A.album = B.album
> ```
> (a) 3  (b) 21  (c) 10  (d) 7

> [twin 5]
> How many rows does this query return?
> ```sql
> SELECT A.id, B.n FROM Song AS A,
>   (SELECT len, COUNT(*) AS n
>    FROM Song GROUP BY len) AS B
> WHERE A.len = B.len
> ```
> (a) 7  (b) 5  (c) 35  (d) 12
> Answer: **(a)** Every song finds exactly one group, the one of its own length.

> [check 6]
> Which value of `n` stands beside the song with id 6?
> ```sql
> SELECT A.id, B.n FROM Song AS A,
>   (SELECT album, COUNT(*) AS n
>    FROM Song GROUP BY album) AS B
> WHERE A.album = B.album
> ```
> (a) 2  (b) 6  (c) 1  (d) 4

> [twin 6]
> Which value of `n` stands beside the song with id 4?
> ```sql
> SELECT A.id, B.n FROM Song AS A,
>   (SELECT len, COUNT(*) AS n
>    FROM Song GROUP BY len) AS B
> WHERE A.len = B.len
> ```
> (a) 1  (b) 3  (c) 4  (d) 2
> Answer: **(b)** The song 4 has 4 minutes. The songs 1, 4 and 7 have this length.

> [check 7]
> The join condition was forgotten. How many rows does the query return?
> ```sql
> SELECT A.id, B.n FROM Song AS A,
>   (SELECT album, COUNT(*) AS n
>    FROM Song GROUP BY album) AS B
> ```
> (a) 7  (b) 3  (c) 21  (d) 49

> [twin 7]
> The join condition was forgotten. How many rows does the query return?
> ```sql
> SELECT A.id, B.n FROM Song AS A,
>   (SELECT len, COUNT(*) AS n
>    FROM Song GROUP BY len) AS B
> ```
> (a) 7  (b) 49  (c) 12  (d) 35
> Answer: **(d)** Every song is paired with all five groups: $7\cdot5=35$.

The **self-join count** does the same without a derived table: ==join the table with itself on the grouping column, group by the key of the first copy, and count the partners.== A song is its own partner too, so the count is never 0.

![One disc is joined to all three discs of its set.](assets/term-cues/self-join-count.jpg)

> [look] The count is the size of the group
> Take one row of the first copy, with the key $\qa{i}$ and the group $\qb{g}$. Let $\qc{k}$ rows of the table have the group $\qb{g}$. The join condition compares only the group, so the row $\qa{i}$ is paired with each of these rows and with no other row:
> $$\text{pairs of row }\qa{i}\;=\;\qc{k}.$$
> `GROUP BY A.id` puts exactly these pairs into one group, and the count of this group is
> $$n(\qa{i})=\qc{k}\ge1.$$
> It is never 0, because the row $\qa{i}$ itself is one of the $\qc{k}$ rows.
> <->
> ![Two copies of five seats; lines join every seat to the seats of the same room.](assets/setup-partners.png)
> <#>
> The seats 1, 2, 3, 4, 5 are in the rooms K, L, K, K, L. Seat [[a:2]] is paired with the seats [[b:2]] and [[b:5]], so its count is [[c:2]]. Each seat of room K gets the count 3.
>
> **Compare only the group.** With `A.id = B.id` as well, only the pair with itself is left, and **every count is 1**.

> [check 8 msq]
> Which statements about this query are true?
> ```sql
> SELECT A.id, COUNT(*) AS n
> FROM Song AS A, Song AS B
> WHERE A.album = B.album
> GROUP BY A.id
> ```
> (a) It returns 7 rows.  (b) The song 1 has n = 4.  (c) The song 4 is missing.  (d) The song 6 has n = 1.

> [twin 8]
> Which statements about this query are true?
> ```sql
> SELECT A.id, COUNT(*) AS n
> FROM Song AS A, Song AS B
> WHERE A.album = B.album AND A.id <> B.id
> GROUP BY A.id
> ```
> (a) It returns 7 rows.  (b) The song 1 has n = 3.  (c) The song 4 is missing.  (d) The song 6 has n = 1.
> Answer: **(b), (c), (d)** Now a song is not its own partner, so each count is one smaller. The song 4 has no partner at all and falls out of the join: 6 rows.

#### Check answers · One row for each group

1. **(c)** The groups are Sun, Sea and Ice.
2. **(a)** The songs 2 and 6 are on Sea.
3. **(d)** The lengths on Sun are 4, 5, 2 and 4.
4. **(b)** `album` is the grouping column, and `len` stands inside `MIN`.

### Where the count goes wrong

A **key group** ==has only one row: when you group by the key, every group has the size 1.== So the grouping column must be the one whose groups you want to count.

![Six plates with one tile each.](assets/term-cues/key-group.jpg)

> [check 9]
> Which counts does this query show?
> ```sql
> SELECT id, COUNT(album) AS n FROM Song
> GROUP BY id
> ```
> (a) 4, 2 and 1  (b) Only the count 1  (c) Only the count 7  (d) 4 for four songs, 2 for two songs, 1 for one song

> [twin 9]
> How many rows does this query return?
> ```sql
> SELECT id, COUNT(album) AS n FROM Song
> GROUP BY id
> ```
> (a) 1  (b) 3  (c) 7  (d) 4
> Answer: **(c)** The key has 7 different values, so there are 7 groups with one row each.

The **HAVING clause** ==tests whole groups, after the counting.== `WHERE` tests single rows, before the grouping.

![Three heaps above a bar with a gap; only the heap of three goes through.](assets/term-cues/having-clause.jpg)

> [graph] pairs How many rows does the self-join make?

> [check 10]
> How many rows does this query return?
> ```sql
> SELECT album FROM Song
> GROUP BY album HAVING COUNT(*) >= 2
> ```
> (a) 2  (b) 6  (c) 3  (d) 1

> [twin 10]
> How many rows does this query return?
> ```sql
> SELECT album FROM Song WHERE len >= 4
> GROUP BY album HAVING COUNT(*) >= 2
> ```
> (a) 2  (b) 1  (c) 3  (d) 5
> Answer: **(b)** First `WHERE` keeps the songs 1, 3, 4, 6 and 7. Then only Sun has two or more.

A **NULL-skipping count** is ==`COUNT(column)`: it counts only the rows in which the column has a value.== `COUNT(*)` counts all rows. When the column is NOT NULL, both give the same number.

![Four discs, one of them only an outline.](assets/term-cues/null-skipping-count.jpg)

> [check 11]
> In the table Note(id, tag) the tags are red, NULL, blue, NULL and red. What do `COUNT(*)` and `COUNT(tag)` give?
> (a) 5 and 5  (b) 3 and 3  (c) 5 and 2  (d) 5 and 3

> [twin 11]
> In the table Note(id, tag) the tags are NULL, blue, blue, NULL, NULL and red. What do `COUNT(*)` and `COUNT(tag)` give?
> (a) 6 and 3  (b) 6 and 2  (c) 3 and 3  (d) 6 and 6
> Answer: **(a)** There are 6 rows, and three of them have a tag. Equal tags are counted twice.

> [check 12]
> What is `n` in the row of the song 1?
> ```sql
> SELECT A.id, COUNT(*) AS n
> FROM Song AS A, Song AS B
> WHERE A.len = B.len AND A.id = B.id
> GROUP BY A.id
> ```
> (a) 3  (b) 1  (c) 4  (d) 7

> [twin 12]
> What is `n` in the row of the song 1?
> ```sql
> SELECT A.id, COUNT(*) AS n
> FROM Song AS A, Song AS B
> WHERE A.len = B.len
> GROUP BY A.id
> ```
> (a) 1  (b) 4  (c) 3  (d) 7
> Answer: **(c)** The songs 1, 4 and 7 have 4 minutes.

> [check 13]
> What happens with this query?
> ```sql
> SELECT A.id, B.n FROM Song AS A,
>   (SELECT COUNT(*) AS n
>    FROM Song GROUP BY len) AS B
> WHERE A.len = B.len
> ```
> (a) It returns 7 rows.  (b) It returns 35 rows.  (c) It gives an error.  (d) It returns no rows.

> [twin 13]
> What happens with this query?
> ```sql
> SELECT A.id, B.n FROM Song AS A,
>   (SELECT album AS a, COUNT(*) AS n
>    FROM Song GROUP BY album) AS B
> WHERE A.album = B.a
> ```
> (a) It gives an error.  (b) It returns 21 rows.  (c) It returns 3 rows.  (d) It returns 7 rows.
> Answer: **(d)** The column `album` of the derived table is called `a`, and the condition uses this name.

Change the grouping column, the function or the table, and run the query again.

```sql
--! Song(id, album, len): 1, Sun, 4; 2, Sea, 3; 3, Sun, 5; 4, Ice, 4; 5, Sun, 2; 6, Sea, 6; 7, Sun, 4
SELECT A.id, A.album, B.n
FROM Song AS A,
  (SELECT album, COUNT(*) AS n
   FROM Song
   GROUP BY album) AS B
WHERE A.album = B.album
ORDER BY A.id;
```

#### Check answers · Give the count back to every member

5. **(d)** Every song finds exactly one group, the one of its own album.
6. **(a)** The song 6 is on Sea, and Sea has two songs.
7. **(c)** Every song is paired with all three groups: $7\cdot3=21$.
8. **(a), (b)** Each song has a row, because it is its own partner. The song 4 has the count 1 and the song 6 has 2.

## Practice

1. [NAT] The number of rows returned by the query is ______ .

   | item | shelf |
   | --- | --- |
   | 1 | P |
   | 2 | Q |
   | 3 | P |
   | 4 | R |
   | 5 | Q |
   | 6 | P |
   | 7 | S |
   | 8 | P |

   `SELECT A.item, B.n FROM Stock AS A, (SELECT shelf, COUNT(*) AS n FROM Stock GROUP BY shelf) AS B WHERE A.shelf = B.shelf AND B.n >= 2`

   Answer: 6
   Hint: Write the size of every shelf first. Then ask which items still have a row after the size is tested.
   Solution: **Groups.** P 4, Q 2, R 1, S 1. **Kept.** The sizes 4 and 2 pass the test. Every item of P and of Q gives one row. **Count.** Add the members of these two shelves:
   $$4+2=\mathbf{6}.$$
1b. [NAT] The number of rows returned by the query is ______ .

   | item | shelf |
   | --- | --- |
   | 1 | P |
   | 2 | Q |
   | 3 | Q |
   | 4 | R |
   | 5 | Q |
   | 6 | P |
   | 7 | S |
   | 8 | T |

   `SELECT A.item, B.n FROM Stock AS A, (SELECT shelf, COUNT(*) AS n FROM Stock GROUP BY shelf) AS B WHERE A.shelf = B.shelf AND B.n <= 2`

   Answer: 5
   Solution: **Groups.** P 2, Q 3, R 1, S 1, T 1. **Kept.** The items of P, R, S and T. **Count.** $2+1+1+1=\mathbf{5}$.
2. [NAT] The number that the query returns is ______ .

   | id | city |
   | --- | --- |
   | 1 | U |
   | 2 | V |
   | 3 | U |
   | 4 | U |
   | 5 | W |
   | 6 | V |

   `SELECT COUNT(*) FROM Shop AS A, Shop AS B WHERE A.city = B.city`

   Answer: 14
   Hint: A shop is paired with every shop of its own city, and with itself too. Count the pairs city by city.
   Solution: **Groups.** U 3, V 2, W 1. **Pairs.** In a city with $k$ shops each of the $k$ rows meets $k$ partners, so the city gives $k\cdot k$ rows.
   ![A grid of all pairs of shops; the pairs of one city form a square: 3 by 3, 2 by 2 and 1 by 1.](assets/sol-pairs.png)
   **Sum.** Add the three squares:
   $$9+4+1=\mathbf{14}.$$
2b. [NAT] The number that the query returns is ______ .

   | id | city |
   | --- | --- |
   | 1 | U |
   | 2 | U |
   | 3 | V |
   | 4 | U |
   | 5 | V |
   | 6 | U |

   `SELECT COUNT(*) FROM Shop AS A, Shop AS B WHERE A.city = B.city AND A.id < B.id`

   Answer: 7
   Solution: **Groups.** U 4, V 2. **Each pair once.** Nobody is paired with itself, and `A.id < B.id` keeps one of the two orders: $\frac{k(k-1)}2$ rows. **Sum.** $6+1=\mathbf{7}$.
3. [MSQ] The table Emp(id, team, pay) has the key id and holds no NULL. Each employee shall be shown with the total pay of the own team. Which queries are correct?
   (A) `SELECT A.id, B.t FROM Emp AS A, (SELECT team, SUM(pay) AS t FROM Emp GROUP BY team) AS B WHERE A.team = B.team`
   (B) `SELECT A.id, SUM(B.pay) AS t FROM Emp AS A, Emp AS B WHERE A.team = B.team GROUP BY A.id`
   (C) `SELECT id, SUM(pay) AS t FROM Emp GROUP BY id`
   (D) `SELECT A.id, SUM(A.pay) AS t FROM Emp AS A, Emp AS B WHERE A.team = B.team GROUP BY A.id`
   Answer: A, B
   Hint: Ask two things for each query: whose pay is added, and over which rows?
   Solution: **(A)** The derived table is joined back: right. **(B)** The pay of all partners is added: right. **(C)** These are key groups, so only the own pay appears: wrong. **(D)** The own pay is added once for each partner: wrong. Answer **(A), (B)**.
3b. [MSQ] The table Emp(id, team, pay) has the key id and holds no NULL. Each employee shall be shown with the largest pay of the own team. Which queries are correct?
   (A) `SELECT A.id, MAX(A.pay) AS m FROM Emp AS A, Emp AS B WHERE A.team = B.team GROUP BY A.id`
   (B) `SELECT A.id, MAX(B.pay) AS m FROM Emp AS A, Emp AS B WHERE A.team = B.team GROUP BY A.id`
   (C) `SELECT A.id, B.m FROM Emp AS A, (SELECT MAX(pay) AS m FROM Emp) AS B`
   (D) `SELECT A.id, B.m FROM Emp AS A, (SELECT team, MAX(pay) AS m FROM Emp GROUP BY team) AS B WHERE A.team = B.team`
   Answer: B, D
   Solution: **(A)** This is only the own pay: wrong. **(B)** The largest pay of all partners: right. **(C)** This is the maximum of the whole table: wrong. **(D)** The derived table is joined back: right. Answer **(B), (D)**.
4. [NAT] The number of rows returned by the query is ______ .

   | id | team |
   | --- | --- |
   | 1 | K |
   | 2 | L |
   | 3 | M |
   | 4 | K |
   | 5 | L |
   | 6 | N |
   | 7 | O |

   `SELECT B.n, COUNT(*) FROM (SELECT team, COUNT(*) AS n FROM Emp GROUP BY team) AS B GROUP BY B.n`

   Answer: 2
   Hint: Write the result of the inner query as a small table. The outer query groups this table by its number column.
   Solution: **First grouping.** K 2, L 2, M 1, N 1, O 1. **Second grouping.** The outer query groups by `n`, and `n` has only the values 2 and 1. **Rows.** One row for each value: $\mathbf{2}$.
4b. [NAT] The number of rows returned by the query is ______ .

   | id | team |
   | --- | --- |
   | 1 | K |
   | 2 | K |
   | 3 | M |
   | 4 | K |
   | 5 | L |
   | 6 | M |
   | 7 | O |

   `SELECT B.n, COUNT(*) FROM (SELECT team, COUNT(*) AS n FROM Emp GROUP BY team) AS B GROUP BY B.n`

   Answer: 3
   Solution: **First grouping.** K 3, M 2, L 1, O 1. **Second grouping.** The outer query groups by `n`, and `n` has the values 3, 2 and 1. **Rows.** One row for each value: $\mathbf{3}$.

#### Check answers · Where the count goes wrong

9. **(b)** Each group is a key group with one row.
10. **(a)** Sun has 4 songs and Sea has 2. Ice has only one.
11. **(d)** There are 5 rows, and two of them have no tag.
12. **(b)** With `A.id = B.id` the song has only itself as a partner.
13. **(c)** The derived table has only the column `n`. So `B.len` does not exist.
