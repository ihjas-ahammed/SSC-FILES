# A key value never comes twice

## Previous-year question

Consider the following two relations, named `Customer` and `Person`, in a database:

```text
Person (
    aadhaar CHAR(12) PRIMARY KEY,
    name VARCHAR(32));
Customer (
    name VARCHAR(32),
    email VARCHAR(32) PRIMARY KEY,
    phone CHAR(10),
    aadhaar CHAR(12),
        FOREIGN KEY (aadhaar) REFERENCES Person(aadhaar));
```

Which of the following statements is/are correct?

- (A) `aadhaar` is a candidate key in the `Customer` relation
- (B) `phone` can be NULL in the `Customer` relation
- (C) `aadhaar` is a candidate key in the `Person` relation
- (D) `aadhaar` can be NULL in the `Person` relation

## Reading

### What tells two rows apart

A **superkey** is ==a set of columns in which no two rows ever agree.== Take the table `Room(building, number, floor, beds)`. The same number may be used in two buildings, but only once in one building. So {building, number} is a superkey.

![Five keys on a bar; one ring goes round two of them.](assets/term-cues/superkey.jpg)

> [check 1]
> Which set is a superkey of `Room`?
> (a) {number}  (b) {building, floor}  (c) {number, beds}  (d) {building, number, beds}

> [twin 1]
> Which set is **not** a superkey of `Room`?
> (a) {building, number}  (b) {building, number, floor}  (c) {number, floor, beds}  (d) {building, number, beds}
> Answer: **(c)** Two buildings can have the same number on the same floor with the same beds.

A **candidate key** is ==a superkey from which no column can be left out.== A table can have more than one.

![One slim key alone, and two keys apart from it.](assets/term-cues/candidate-key.jpg)

> [check 2]
> Which set is a candidate key of `Room`?
> (a) {building, number}  (b) {number}  (c) {building, number, floor}  (d) {building, number, beds}

> [twin 2]
> In `Bike(frame, plate, colour)` no two bikes have the same frame number, and no two have the same plate. How many candidate keys are there?
> (a) 1  (b) 2  (c) 3  (d) 0
> Answer: **(b)** {frame} and {plate}. With {frame, plate} one column can be left out.

The **primary key** is ==the candidate key that the table is declared with: its values never repeat and are never empty.==

![Three keys on a bar; the middle one has a crown.](assets/term-cues/primary-key.jpg)

A **composite key** is ==a key of two or more columns: only the combination must be new, one column alone may repeat.==

![Two half keys that fit together.](assets/term-cues/composite-key.jpg)

> [check 3]
> `Room` has `PRIMARY KEY (building, number)` and holds (A, 1), (A, 2) and (B, 1). Which new row is not accepted?
> (a) (B, 2)  (b) (B, 1)  (c) (A, 3)  (d) (C, 1)

> [twin 3]
> `Room` has `PRIMARY KEY (building, number)` and holds (A, 1), (A, 2) and (B, 1). Which new row is accepted?
> (a) (A, 1)  (b) (B, 1)  (c) (A, 2)  (d) (B, 2)
> Answer: **(d)** B and 2 are both there already, but not together.

> [look] A set that contains a key is a superkey
> Let $\qa{K}$ be a key, and let the set $\qb{L}$ contain all columns of $\qa{K}$. Take two rows that agree in $\qb{L}$:
> $$\text{equal in }\qb{L}\ \Rightarrow\ \text{equal in }\qa{K}.$$
> No two different rows agree in the key $\qa{K}$, so
> $$\text{equal in }\qa{K}\ \Rightarrow\ \text{the same row}.$$
> Together: whoever agrees in $\qb{L}$ is the same row. This says that $\qb{L}$ is a superkey.
> <->
> ![A table with four columns; one column is the key K, and a wider frame of three columns around it is the set L.](assets/setup-superkey.png)
> <#>
> In `Room` with [[a:{building, number}]] each of the two other columns can be added or not. This gives $2\cdot2=4$ sets $\qb{L}$, all of them superkeys.
>
> **More columns** can never destroy a key. **Fewer columns** can.

> [check 4]
> A table has 4 columns and one candidate key, which is a single column. How many superkeys are there?
> (a) 1  (b) 4  (c) 8  (d) 16

> [twin 4]
> A table has 4 columns and one candidate key, which has two columns. How many superkeys are there?
> (a) 4  (b) 2  (c) 8  (d) 3
> Answer: **(a)** The two other columns can be added or not: $2\cdot2=4$.

### Empty, or never empty

A **null value** is ==the mark for a missing value: unknown, or not there at all.== It is not 0 and not an empty text.

![Four boxes; three hold a ball and one is empty.](assets/term-cues/null-value.jpg)

A column with **not null** ==must have a value in every row.== A primary key has this rule without saying it. Every other column may be null, unless the declaration forbids it.

![A box with a ball, closed by a thick lid.](assets/term-cues/not-null.jpg)

```text
Member (
    id INT PRIMARY KEY,
    nick VARCHAR(20) UNIQUE,
    city VARCHAR(30) NOT NULL,
    note VARCHAR(80));
```

> [check 5]
> Which of these columns of `Member` can be null?
> (a) `id`  (b) `city`  (c) `note`  (d) none of them

> [twin 5]
> A new row for `Member` has no value for `city`. What happens?
> (a) It is stored with null  (b) It is stored with ''  (c) It is stored with 0  (d) It is not accepted
> Answer: **(d)** `city` is declared `NOT NULL`.

A **unique column** ==never has the same value in two rows.== Null is not a value, so `UNIQUE` alone allows several rows with null.

![Four boxes with four different shapes.](assets/term-cues/unique-column.jpg)

> [check 6]
> `Member` holds the row (1, 'kim', 'Goa', null). Which new row is accepted?
> (a) (1, 'lea', 'Pune', null)  (b) (2, 'kim', 'Pune', null)  (c) (3, 'lea', null, null)  (d) (2, null, 'Goa', null)

> [twin 6]
> `Member` holds the row (1, 'kim', 'Goa', null). Which new row is not accepted?
> (a) (2, null, 'Goa', null)  (b) (2, 'kim', 'Pune', 'new')  (c) (2, 'lea', 'Goa', null)  (d) (5, 'ann', 'Goa', 'new')
> Answer: **(b)** The nick 'kim' is taken.

A key is a rule about all rows that may ever come. The rows of today can show that a set is **not** a key. They can never prove that it is one.

> [check 7]
> A table with the columns $a$, $b$, $c$ holds the rows (1, x, 5), (2, x, 6) and (3, y, 5). Which set is surely not a key?
> (a) {a}  (b) {b}  (c) {a, b}  (d) {b, c}

> [twin 7]
> A table with the columns $a$, $b$, $c$ holds the rows (1, x, 5), (2, x, 5) and (3, y, 5). Which set is surely not a key?
> (a) {a}  (b) {a, c}  (c) {a, b}  (d) {b, c}
> Answer: **(d)** The first two rows agree in $b$ and $c$.

```text
Course (
    code CHAR(6) PRIMARY KEY,
    title VARCHAR(40) NOT NULL UNIQUE,
    room CHAR(4));
```

> [check 8 msq]
> Which statements about `Course` are correct?
> (a) {title} is a candidate key  (b) `room` can be null  (c) Two courses can have the same title  (d) `code` can be null

> [twin 8]
> Which statements about the column `room` of `Course` are correct?
> (a) It can repeat  (b) It can be null  (c) {room} is a candidate key  (d) It must have a value
> Answer: **(a), (b)** Nothing is declared for `room` except its type.

#### Check answers · What tells two rows apart

1. **(d)** It contains {building, number}.
2. **(a)** Without one of the two columns, rows can agree.
3. **(b)** B and 1 are there already, together.
4. **(c)** The three other columns can be added or not: $2^3=8$.

### Point to another table

A **foreign key** is ==a column whose values must be found in the key of another table, or be null.==

![Two tables; an arrow goes from a cell of one to a cell of the other.](assets/term-cues/foreign-key.jpg)

```text
Branch (
    code CHAR(2) PRIMARY KEY,
    town VARCHAR(30));
Staff (
    sid INT PRIMARY KEY,
    name VARCHAR(30),
    branch CHAR(2),
    FOREIGN KEY (branch)
        REFERENCES Branch(code));
```

> [check 9]
> `Branch` holds the codes B1 and B2. Which value of `branch` is not accepted in `Staff`?
> (a) B1  (b) null  (c) B3  (d) B2

> [twin 9]
> `Branch` holds the codes M, N and P. Which five values can stand in the column `branch` of `Staff`?
> (a) M, M, M, M, M  (b) M, N, Q, P, M  (c) R, N, P, M, M  (d) S, S, S, S, S
> Answer: **(a)** Every value is found in `Branch`. The values may repeat.

A **repeated reference** means: ==many rows may point to the same row of the other table.== So `FOREIGN KEY` alone does not make a key.

![Three balls; from each an arrow goes to the same large ball.](assets/term-cues/repeated-reference.jpg)

![Three cards point to a table; two of them point to the same row.](assets/teach-point.jpg)

> [see] What each word forbids
> | declared | may repeat | may be null |
> | --- | --- | --- |
> | `PRIMARY KEY` | no | no |
> | `UNIQUE` | no | yes |
> | `NOT NULL` | yes | no |
> | `FOREIGN KEY` | yes | yes |
> | nothing | yes | yes |
> <->
> **Two questions** for every column: may a value come again, and may it be missing?
>
> **The word, not the name:** a column can have the same name in two tables and follow different rules.

> [check 10]
> What must be added to the column `branch` so that {branch} becomes a candidate key of `Staff`?
> (a) nothing  (b) `NOT NULL`  (c) `REFERENCES`  (d) `NOT NULL UNIQUE`

> [twin 10]
> Each branch may have at most one row in `Staff`, but a person without a branch is allowed. What is added to `branch`?
> (a) `NOT NULL`  (b) `UNIQUE`  (c) `PRIMARY KEY`  (d) nothing
> Answer: **(b)** `UNIQUE` forbids the repeat and still allows null.

> [check 11]
> `Staff` has 40 rows and `Branch` has 6 rows. How many different values, without null, can stand in `branch` at most?
> (a) 6  (b) 40  (c) 34  (d) 46

> [twin 11]
> `branch` is declared `NOT NULL UNIQUE`, and `Branch` has 6 rows. How many rows can `Staff` have at most?
> (a) 40  (b) 5  (c) 6  (d) no limit
> Answer: **(c)** Every row needs a branch of its own.

A **refused row** is ==a row that breaks a declared rule; the database does not store it.== The same holds for a deletion: a row that others point to stays, unless the foreign key says `ON DELETE CASCADE` or `ON DELETE SET NULL`.

![A row of boxes before a closed barrier.](assets/term-cues/refused-row.jpg)

> [check 12]
> Three rows of `Staff` point to B2. Somebody wants to delete the row B2 from `Branch`. What happens?
> (a) The three rows are deleted too  (b) The deletion is not accepted  (c) `branch` becomes 0  (d) `branch` becomes null

> [twin 12]
> The foreign key says `ON DELETE SET NULL`. Three rows of `Staff` point to B2, and the row B2 is deleted from `Branch`. What happens?
> (a) The three rows are deleted too  (b) The deletion is not accepted  (c) `branch` becomes null  (d) `branch` keeps B2
> Answer: **(c)** The rows stay, and their pointer is emptied.

> [check 13]
> `Enrol(student, course, mark)` has `PRIMARY KEY (student, course)`. Can the same student stand in two rows?
> (a) Yes, with another course  (b) No, never  (c) Yes, with the same course  (d) Only if `mark` is null

> [twin 13]
> `Enrol(student, course, mark)` has `PRIMARY KEY (student)`. In how many courses can one student be at most?
> (a) 0  (b) 1  (c) 2  (d) no limit
> Answer: **(b)** The student alone may not repeat.

> [graph] adding Superkeys of a table

#### Check answers · Empty, or never empty

5. **(c)** Nothing forbids null in `note`. `id` is the primary key, and `city` is `NOT NULL`.
6. **(d)** The id is new, and a missing nick is allowed. The others repeat the id, repeat the nick, or leave the city empty.
7. **(b)** Two rows have the value x.
8. **(a), (b)** `title` is never null and never repeats. `code` is the primary key.

## Practice

1. [MSQ] A gym has the table `Member(id, ...)` with the primary key `id`, and this table:

   `Locker (no INT PRIMARY KEY, hall CHAR(1) NOT NULL, tag CHAR(8) UNIQUE, holder INT, FOREIGN KEY (holder) REFERENCES Member(id))`

   Which statements are correct?
   (A) Two lockers can have the same holder
   (B) A locker can have no holder
   (C) {hall} is a candidate key
   (D) Two lockers can both have null as tag
   Answer: A, B, D
   Hint: Ask two questions for each column: may a value come again, and may it be missing? Only the declared words decide.
   Solution: **(A)** `holder` is a foreign key without `UNIQUE`, so many lockers may point to one member: right. **(B)** There is no `NOT NULL`, so null is allowed: right. **(C)** `NOT NULL` does not forbid a repeat: wrong. **(D)** `UNIQUE` forbids equal values, and null is not a value: right. Answer **(A), (B), (D)**.
1b. [MSQ] The table `Citizen(cid, ...)` has the primary key `cid`. Look at this table:

   `Passport (pid CHAR(9) PRIMARY KEY, owner INT NOT NULL UNIQUE, issued DATE, FOREIGN KEY (owner) REFERENCES Citizen(cid))`

   Which statements are correct?
   (A) {owner} is a candidate key
   (B) One citizen can have two passports
   (C) `issued` can be null
   (D) Every citizen has a passport
   Answer: A, C
   Solution: **(A)** `owner` never repeats and is never null: right. **(B)** The same owner would come twice: wrong. **(C)** Nothing is declared: right. **(D)** The arrow goes from the passport to the citizen. A citizen without a passport breaks no rule: wrong. Answer **(A), (C)**.
2. [NAT] A table has the columns $A,B,C,D,E$. Its candidate keys are $\{A\}$ and $\{B,C\}$. The number of superkeys is ______ .
   Answer: 20
   Hint: Count the sets that contain the first key and the sets that contain the second key. Some sets are counted twice.
   Solution: **With $A$.** The four other columns are free: $2^4=16$. **With $B$ and $C$.** The three other columns are free: $2^3=8$.
   ![Two overlapping circles: 16 sets with A, 8 sets with B and C, 4 sets in both.](assets/sol-superkeys.png)
   **Both.** Sets with $A$, $B$ and $C$: $2^2=4$, counted twice.
   $$16+8-4=\mathbf{20}.$$
2b. [NAT] A table has the columns $A,B,C,D$. Its candidate keys are $\{A\}$ and $\{B\}$. The number of superkeys is ______ .
   Answer: 12
   Solution: **With $A$.** $2^3=8$. **With $B$.** $2^3=8$. **Both.** $2^2=4$ sets are counted twice. **Sum.** $8+8-4=\mathbf{12}$.
3. [NAT] `Booking(room, day, guest)` has `PRIMARY KEY (room, day)` and `UNIQUE (guest, day)`. It is empty. These rows come one after the other, and a row that breaks a rule is left out:

   (1, Mon, Asha), (2, Mon, Asha), (1, Tue, Asha), (1, Mon, Ravi), (2, Mon, Ravi), (2, Tue, null), (3, Tue, null)

   The number of rows in the table at the end is ______ .
   Answer: 5
   Hint: Go row by row. For each row ask first whether room and day are taken, then whether the guest has a room on this day.
   Solution: **Accepted:** (1, Mon, Asha). **Left out:** (2, Mon, Asha), because Asha has a room on Monday. **Accepted:** (1, Tue, Asha). **Left out:** (1, Mon, Ravi), because room 1 is taken on Monday. **Accepted:** (2, Mon, Ravi), and both rows with null, because null never counts as a repeat. **Count.** $\mathbf{5}$.
3b. [NAT] `Booking(room, day, guest)` has `PRIMARY KEY (room, day)` and `UNIQUE (guest, day)`. It is empty. These rows come one after the other, and a row that breaks a rule is left out:

   (1, Mon, Ravi), (2, Mon, Ravi), (1, Mon, null), (2, Mon, null), (1, Tue, Ravi), (2, Tue, Ravi)

   The number of rows in the table at the end is ______ .
   Answer: 3
   Solution: **Accepted:** the first, the fourth and the fifth row. **Left out:** the second and the sixth, because Ravi has a room on that day, and the third, because room 1 is taken. **Count.** $\mathbf{3}$.
4. [MCQ] A table with the columns $A$, $B$, $C$ holds the rows (1, 1, 2), (1, 2, 2), (2, 1, 1) and (2, 2, 2). Which set can be a candidate key?
   (A) {A}
   (B) {B, C}
   (C) {A, B}
   (D) {A, C}
   Answer: C
   Hint: The rows can only say no. For each set look for two rows that agree in all its columns.
   Solution: **{A}.** The first two rows agree: no key. **{B, C}.** The second and the fourth row agree in (2, 2): no key. **{A, C}.** The first two rows agree in (1, 2): no key. **{A, B}.** The four pairs 11, 12, 21, 22 are all different, and neither column is enough alone. Answer **(C)**.
4b. [MCQ] A table with the columns $A$, $B$, $C$ holds the rows (x, 1, p), (y, 1, p), (x, 2, q) and (y, 3, p). Which set can be a candidate key?
   (A) {A, B}
   (B) {A, C}
   (C) {B, C}
   (D) {B}
   Answer: A
   Solution: **{B} and {B, C}.** The first two rows agree. **{A, C}.** The second and the fourth row agree in (y, p). **{A, B}.** All four pairs are different. Answer **(A)**.

#### Check answers · Point to another table

9. **(c)** B3 is not in `Branch`. A null points nowhere and is allowed.
10. **(d)** A key may not repeat and may not be missing.
11. **(a)** Every value must be one of the 6 codes.
12. **(b)** The three rows would point to nothing.
13. **(a)** Only the pair of student and course may not repeat.
