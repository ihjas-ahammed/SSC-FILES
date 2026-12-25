# Week 5 · Day 2

**Theme** · Take one step, and see what stays.

A correlated query goes to the next outer row, and the inner query is worked out again. A limit zooms in until only the first power is left. An orthogonal matrix moves a vector, and its length stays. A recursive call makes one small step down, and the rest waits.

## Why these questions are together

- **Database Management & Warehousing · 2026 Q.60.** Two inner counts for every outer row. Answer 3 (Silberschatz §4.6).
- **Calculus & Optimization · 2024 Q.60.** $1-\frac12$ from two small models. Answer 0.5 (Thomas §7.5).
- **Linear Algebra · 2025 Q.52.** $A^TA=I$. Answer A, D (Strang §4.4).
- **Programming, Data Structures & Algorithms · 2025 Q.63.** $(a+1)\cdot b$ with $a=15$, $b=10$. Answer 160 (Goodrich §4.1, §4.4).

The database reading continues Week 4 Day 5: there the inner query gave one number for all rows, here it depends on the outer row. The matrix reading continues Week 3 Day 1 (orthonormal vectors): there the columns were a basis, here the matrix acts on a vector.

**Today's choices.** After Week 5 Day 1 all eight courses are at 10. This day takes the four courses that Day 1 did not take; Day 3 takes the other four again ([task_createday.md](../../task_createday.md), "Balance the courses", rule 6).

**Real-question count after Week 5, Day 2:** Database Management, Calculus, Linear Algebra and Programming 11, the other four 10, total 84.

## Study checklist and page map

The readings name no book: this table and task.md are the only places with sources.

| Reading | Official paper | Textbook concept pages |
| --- | --- | --- |
| [Every row asks its own question](each-row-asks.md) | 2026 Q.60, p. 38 | Silberschatz, Korth, Sudarshan, *Database System Concepts*: §4.6, pp. 159–164 (nested subqueries, set comparison, the exists test) |
| [Zoom in until only the first power is left](zoom-in.md) | 2024 Q.60, p. 38 | Thomas, *Calculus*: §7.5, pp. 426–433 (indeterminate forms and l'Hôpital's rule, powers through the logarithm) |
| [A matrix that keeps every length](same-length.md) | 2025 Q.52, p. 28 | Strang, *Introduction to Linear Algebra*: §4.4, pp. 241–244 (orthogonal matrices, rotation, permutation, reflection, lengths stay) |
| [Down to the stop, then back up](call-chain.md) | 2025 Q.63, p. 33 | Goodrich, Tamassia, Goldwasser, *Data Structures and Algorithms in Python*: §4.1.1, pp. 172–173 (recursion trace); §4.2, pp. 183–186 (counting calls); §4.4, pp. 191–196 (linear and binary recursion, repeated squaring) |

Each reading has 13 checks (one MSQ) and exactly four practice problems, and all of them have a twin: 52 checks, 16 problems, 140 keys with the GATE keys.

## GATE answer key

- **2026 Q.60 · 3.** **Counts (larger, smaller).** 5000: 3 and 0, for both rows. 10000: 2 and 2. 15000: 1 and 3. 18000: 0 and 4. **Kept** when larger ≥ smaller: A1, A2 and A3.
- **2024 Q.60 · 0.5.** **Split:** $\ln(1+x^2)+\ln(\cos x)$. **Small models:** $x^2-\frac{x^2}{2}=\frac{x^2}{2}$. Divided by $x^2$: $\frac12$.
- **2025 Q.52 · A, D.** **(A)** $x^TA^TAx=x^Tx$ for every $x$ gives $A^TA=I$: true. **(B)** Every turn and every mirror is a solution: false. **(C)** The turn by 90° has the eigenvalues $i$ and $-i$: false. **(D)** $Ax=0$ gives $\lVert x\rVert=0$: true.
- **2025 Q.63 · 160.** **Down:** 15, 7, 3, 1, 0. **Up:** $f(0)=10$, then double four times: 20, 40, 80, 160. The even rule is never used here. In general $f(a,b)=(a+1)\cdot b$.

The keys were worked out directly; check them against the official keys from the GATE sites.
