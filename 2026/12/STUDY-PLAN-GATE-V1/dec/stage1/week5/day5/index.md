# Week 5 · Day 5

**Theme** · Cut it into pieces.

A table is cut into groups, a line into unit pieces, a vector into a kept part and a lost part, and a sorted list into halves. Each time one piece is easy, and the question is how the pieces come together again.

## Why these questions are together

- **Database Management & Warehousing · 2026 Q.51.** One row for each group, then back to every member. Answer A (Silberschatz §4.4 and §4.8).
- **Calculus & Optimization · 2025 Q.41.** $\lfloor X\rfloor=1$ is the piece from 1 to 2 below the curve. Answer A (Thomas §1.1, §2.5, §8.9).
- **Linear Algebra · 2025 Q.50.** A sum of $xx^T$ keeps some directions and loses the others. Answer A, B (Strang §4.2 and §4.4).
- **Programming, Data Structures & Algorithms · 2025 Q.27.** Halving needs the middle item, and a list reaches it only by walking. Answer C (Goodrich §4.1.3 and §7.1).

The database reading continues Week 5 Day 1 (aggregates) and Day 3 (nested queries): here the inner query stands in the `FROM` clause. The linear algebra reading continues Day 3 (orthonormal columns), now with fewer directions than the space has.

**Today's choices.** After Week 5 Day 4 all eight courses are at 11, so the turn goes back to these four ([task_createday.md](../../task_createday.md), "Balance the courses", rule 6).

**Real-question count after Week 5, Day 5:** Databases, Calculus, Linear Algebra and Programming 12, the other four 11, total 92.

## Study checklist and page map

The readings name no book: this table and task.md are the only places with sources.

| Reading | Official paper | Textbook concept pages (PDF pages) |
| --- | --- | --- |
| [One row for each group, joined back to its members](size-of-group.md) | 2026 Q.51, p. 34 | Silberschatz, Korth, Sudarshan, *Database System Concepts*: §4.4, pp. 157–158 (aggregate functions, group by, having); §4.8.1, pp. 165–166 (derived relations) |
| [The floor cuts a line into unit pieces](floor-pieces.md) | 2025 Q.41, p. 21 | Thomas, *Calculus*: §1.1, p. 24 (floor function); §2.5, pp. 91–93 (jumps); §8.9, pp. 526–530 (probability density, exponential distribution) |
| [Keep some directions, lose the rest](kept-directions.md) | 2025 Q.50, p. 27 | Strang, *Introduction to Linear Algebra*: §4.2, pp. 217–220 (projection matrices, orthogonal complement); §4.4, pp. 241–244 (orthonormal vectors) |
| [To halve a list, you must reach its middle](reach-the-middle.md) | 2025 Q.27, p. 16 | Goodrich, Tamassia, Goldwasser, *Data Structures and Algorithms in Python*: §4.1.3, pp. 177–178 (binary search); §5.2, pp. 207–208 (arrays in memory); §7.1, pp. 278–279 (linked lists) |

Each reading has 13 checks and exactly four practice problems, and all of them have a twin: 52 checks, 16 problems, 140 keys with the GATE keys.

## GATE answer key

- **2026 Q.51 · A.** **(A)** The derived table has one row for each team, and `E.TeamID = B.TeamID` gives this size to every member: true. **(B)** The condition also asks for equal keys, so every employee is paired only with itself and every count is 1: false. **(C)** Grouped by the key `EmpID` every group has one row, so every size is 1: false. **(D)** The derived table shows only `TeamSize`. The column `B.TeamID` does not exist, so the query fails: false.
- **2025 Q.41 · A.** **Rate:** the mean is $\frac1{\ln10}$, so $\lambda=\ln10$. **Tail:** $P(X\ge a)=e^{-a\ln10}=10^{-a}$. **Piece:** $P(Y=\ell)=P(\ell\le X<\ell+1)=10^{-\ell}-10^{-\ell-1}=(0.1)^{\ell}(1-0.1)$. **Compare:** $q=0.1$.
- **2025 Q.50 · A, B.** **Eigenvalues:** $Ax_i=x_i$ for the five kept directions, and $Av=0$ for the five directions perpendicular to them: 1 five times and 0 five times. **(A)** $A$ is symmetric and no eigenvalue is negative, so the singular values are the eigenvalues: true. **(B)** They are 1 or 0: true. **(C)** The determinant is the product of the eigenvalues, and this is 0: false. **(D)** A vector $v\ne0$ is sent to 0, so there is no inverse: false.
- **2025 Q.27 · C.** Two things are needed: the order, to lose a half after one comparison, and direct access, to reach the middle item in one step. **(A)** and **(B)** have no order: one comparison rules out only one item: false. **(C)** has both, so about $\log_2n$ rounds with one step each: true. **(D)** The comparisons are few, but the way to the middle items has about $n$ steps in the worst case: false.

The keys were worked out directly; check them against the official keys from the GATE sites.
