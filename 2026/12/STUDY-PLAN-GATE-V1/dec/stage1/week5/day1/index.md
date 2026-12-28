# Week 5 · Day 1

**Theme** · Settle one part first, then count the rest

Each of the four questions has one part that can be settled at once. The inner query is one number. The missing end of an interval cannot hold a maximum or a minimum. The zeros below the diagonal are there already. Keys that stand in the right order need only one look each. After that, the rest is counting.

## Why these questions are together

- **Database Management & Warehousing · 2025 Q.33.** The inner query gives 65000, then three amounts are larger. Answer 3 (Silberschatz §4.4 and §4.6).
- **Calculus & Optimization · 2026 Q.27.** Candidates 0, 2 and 3; the end −1 is missing. Answer B, D (Thomas §4.1).
- **Linear Algebra · 2025 Q.12.** No row has to change, so back substitution is what is left: $n^2/2$. Answer B (Strang §2.2 and §2.6).
- **Programming & Data Structures · 2026 Q.49.** Insertion sort makes 5 comparisons, bubble sort 10 (7 with an early stop). Answer B, C, D (Cormen §2.1, Problem 2-2).

The sorting reading continues Week 4 Day 1 (what a pass settles) and Week 4 Day 2 (swaps are wrong pairs): it counts the comparisons. The calculus reading continues Week 4 Day 2 (closed intervals): here one end is missing.

**Today's choices.** The four slots go to the courses with the lowest real-question counts ([task_createday.md](../../task_createday.md), "Balance the courses", rule 6). After Week 4 Day 4 all eight courses are at 9. The tie is broken by the planned Week 3 quota (DBMS 8, Calculus 6, Linear Algebra 3, PDSA 2), so these four take one slot each. P&S, Machine Learning, Artificial Intelligence and General Aptitude are due next.

Inside each course the lowest chapter depth goes first:

- **DBMS.** All 15 entries of the Stage 1 list are used or belong to other courses. The lowest chapter that is left is Silberschatz Ch. 4: 2025 Q.33.
- **Calculus.** The Stage 1 list is finished. The lowest chapter that is left is Thomas Ch. 4: 2026 Q.27.
- **Linear Algebra.** 2025 Q.12 (Strang Ch. 2) is lower than the list entries #14 and #15 (Ch. 5 and 6).
- **PDSA.** Stage 1 list #10, 2026 Q.49 (Cormen Ch. 2).

**Real-question count after Week 5, Day 1:**

| Course | After Week 4, Day 4 | After Week 5, Day 1 |
| --- | :-: | :-: |
| Database Management & Warehousing | 9 | 10 |
| Calculus & Optimization | 9 | 10 |
| Linear Algebra | 9 | 10 |
| Programming, Data Structures & Algorithms | 9 | 10 |
| Probability & Statistics | 9 | 9 |
| Machine Learning | 9 | 9 |
| Artificial Intelligence | 9 | 9 |
| General Aptitude | 9 | 9 |
| **Total** | **72** | **76** |

## Study checklist and page map

Pages are PDF pages. The readings themselves name no book: this table and [task.md](task.md) are the only places with sources.

| Reading | Official paper | Textbook concept pages |
| --- | --- | --- |
| [First the inner number, then the rows](one-number.md) | 2025 Q.33, p. 18 | Silberschatz, Korth, Sudarshan, *Database System Concepts*: §4.4, pp. 156–157 (aggregate functions); §4.5–4.6 (null values, nested subqueries, set comparison) |
| [An end that is not there](missing-end.md) | 2026 Q.27, p. 18 | Thomas, *Calculus*: §4.1, pp. 191–201 (extreme values); §2.5 (intermediate value theorem) |
| [The zeros are there already](triangular.md) | 2025 Q.12, p. 10 | Strang, *Introduction to Linear Algebra*: §2.2, pp. 50–63 (elimination, back substitution); §2.6, pp. 109–111 (the cost of elimination) |
| [How often a sort looks](sort-looks.md) | 2026 Q.49, p. 32 | Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*: §2.1–2.2, pp. 37–48 (insertion sort and its analysis); Problem 2-2 (bubble sort) |

The readings have 13, 13, 14 and 14 checks, and each ends with exactly four GATE-level practice problems: 54 checks (4 of them MSQ) and 16 problems in all. Every check and every problem has a **twin** with new values. The reader shows a twin only when the original was answered wrong or left out. All 140 keys, twins included, are worked out by [verify_keys.py](verify_keys.py) (the queries are run on the printed tables, both sorts are run with a counter), and the builder stops when a printed key differs.

**Week 5, Day 1 is a web day.** The book is the interactive reader. It was made ahead as Week 4, Day 5 and brought to the rules of the Week 4, Day 4 review on 28 December. [task.md](task.md) lists the sources and the checks.

## GATE answer key

- **2025 Q.33 · 3.** **Inner query:** SR Nagar has 40000, 25000 and 65000, so the maximum is 65000. **Outer query:** it tests all seven rows, not only SR Nagar. Larger than 65000 are 90000 (L11), 80000 (L23) and 70000 (L25): **3** rows. L19 has exactly 65000, and $65000>65000$ is false.
- **2026 Q.27 · B, D.** **Slope:** $f'(x)=3x(x-2)$, so the critical points are 0 and 2. **Values:** edge value at $-1$: $-2$; $f(0)=2$; $f(2)=-2$; $f(3)=2$. **(A)** $f(-0.9)=-1.159$ and $f(0)=2$, and $f$ only rises between them: exactly one root, false. **(B)** The smallest value $-2$ is taken at 2; the end $-1$ is missing: true. **(C)** The largest value 2 is taken at 0 and at 3: false. **(D)** $f(1)=1-3+2=0$: true.
- **2025 Q.12 · B.** **Elimination:** all entries below the diagonal are 0 already, so no row has to change. **Back substitution:** the rows need $0+1+\dots+(n-1)=\frac{n(n-1)}{2}$ multiplications and as many additions. **Order:** $n^2$.
- **2026 Q.49 · B, C, D.** **Bubble sort** makes $4+3+2+1=10$ comparisons, or $4+3=7$ with an early stop. **Insertion sort:** 2, 3 and 5 need one look each; 4 looks at 5 and at 3: $1+1+1+2=5$. **(A)** `N2` is 5, not 4: false. **(B)** $10>5$, and also $7>5$: true. **(C)** Only the pair (5, 4) is wrong: one swap, true. **(D)** Both compare 1 with 2, which are in order: true.

The keys were worked out directly; check them against the official keys from the GATE sites. For 2025 Q.12 the wording is loose: elimination alone needs no operation on such a matrix, and the order in the options is that of the back substitution.

## Definition image sheets

[Sheet 1, drawn plain](textbook-designs/cues-5.png) · [Sheet 2](textbook-designs/cues-2.png) · [Sheet 3](textbook-designs/cues-3.png) · [Sheet 4](textbook-designs/cues-4.png) · Pictures drawn again: [Sheet 6](textbook-designs/cues-6.png) · Not used: [the first sheet 1](textbook-designs/cues-1.png)

## Editions

- Web reader: `reader/index.html` (built by `build_reader.py`), hosted at `/gate/today/`.
- [Sources, illustration provenance and checks](task.md)
