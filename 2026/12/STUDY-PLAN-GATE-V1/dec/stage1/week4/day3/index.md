# Week 4 · Day 3

**Theme** · Use only what the answer depends on

Each of the four questions gives more numbers or symbols than the answer needs. The number of LOOCV splits depends only on how many samples take part, not on the classes or the dimension. The number of rows of a query depends only on its three conditions, not on Raids or BidPoints. The slope of the sigmoid depends only on its height, so $x$ is never needed. Whether a Gram matrix is invertible depends only on the independence of the vectors.

## Why these questions are together

- **Machine Learning · 2026 Q.12.** 100 of the 1000 samples are kept for testing. LOOCV makes one split for each of the other 900. Answer C (Bishop §1.3).
- **Database Management & Warehousing · 2024 Q.31.** Jaipur has the IDs 2, 1 and 6, with 219, 250 and 215 raid points. All three are above 200. Answer 3 (Silberschatz §4.2).
- **Calculus & Optimization · 2024 Q.33.** $f'=f(1-f)$, so $0.4\cdot0.6=0.24$. Answer 0.24 (Thomas §3.3, §3.6; Bishop §4.3).
- **Linear Algebra · 2025 Q.38.** $z^TAz=\lVert Xz\rVert^2>0$ for every $z\ne0$, so $A$ is positive definite and invertible. Answer A (Strang §4.2, §6.5).

The linear algebra reading repairs two notes of Day 2 on purpose: why every eigenvalue is a value of $z^TAz$ for a unit vector, and what the rules say for a matrix that is not the centering matrix.

**Today's choices.** The four slots go to the courses with the lowest real-question counts ([task_createday.md](../../task_createday.md), "Balance the courses", rule 6). After Day 2 Machine Learning was lowest (7), so it takes the first slot. Five courses were tied at 8 (DBMS, Calculus, Linear Algebra, PDSA, P&S; AI has no quota). The tie is broken by the planned Week 3 quota (DBMS 8, Calculus 6, Linear Algebra 3, PDSA 2, P&S 1), so **PDSA and P&S wait and are due first on Day 4**.

Inside each course the lowest chapter depth goes first:

- **Machine Learning.** 2026 Q.12 (Bishop Ch. 1). The summary in `map_2026.md` describes another question; the stem here is copied from the official paper.
- **DBMS.** The Stage 1 list is finished. 2024 Q.31 has the lowest chapter that is left (Silberschatz Ch. 4).
- **Calculus.** The Stage 1 list is finished. 2024 Q.33 has the lowest chapter that is left (Thomas Ch. 3).
- **Linear Algebra.** #12, 2025 Q.38 (Strang Ch. 4).

**Real-question count after Week 4, Day 3:**

| Course | After Day 2 | After Day 3 |
| --- | :-: | :-: |
| Database Management & Warehousing | 8 | 9 |
| Calculus & Optimization | 8 | 9 |
| Linear Algebra | 8 | 9 |
| Programming, Data Structures & Algorithms | 8 | 8 |
| Probability & Statistics | 8 | 8 |
| Machine Learning | 7 | 8 |
| Artificial Intelligence | 8 | 8 |
| General Aptitude | 9 | 9 |
| **Total** | **64** | **68** |

## Study checklist and page map

Pages are given as PDF page / printed page. The readings themselves name no book: this table and [task.md](task.md) are the only places with sources.

| Reading | Official paper | Textbook concept pages |
| --- | --- | --- |
| [One split for each training sample](loocv.md) | 2026 Q.12, p. 8 | Bishop, *Pattern Recognition and Machine Learning*: §1.3, pp. 50–51 / 32–33 (validation set, S-fold cross-validation, leave-one-out) |
| [A row stays only when every condition is true](join-count.md) | 2024 Q.31, p. 19 | Silberschatz, Korth, Sudarshan, *Database System Concepts* 4e: §4.2, pp. 147–154 / 137–144 (select, where, from, duplicates) |
| [The slope needs only the height](sigmoid-slope.md) | 2024 Q.33, p. 20 | Thomas, *Calculus*: §3.3, pp. 134–142 (differentiation rules); §3.6, pp. 160–162 / 141–143 (chain rule); §7.3, pp. 405–409 / 386–390 (exponential function). Bishop: §4.3 (sigmoid) |
| [Independent vectors make an invertible matrix](gram-matrix.md) | 2025 Q.38, p. 19 | Strang, *Introduction to Linear Algebra* 4e: §3.5, pp. 179–181 (independence); §4.2, pp. 221–222 / 210–211 ($A^TA$ is invertible); §6.5, pp. 354–357 / 343–346 (positive definite, $R^TR$) |

The readings have 14, 13, 14 and 14 checks, and each ends with exactly four GATE-level practice problems: 55 checks (4 of them MSQ) and 16 problems in all. Every check and every problem has a **twin** with new values. The reader shows a twin only when the original was answered wrong or left out. All 142 keys, twins included, are worked out by [verify_keys.py](verify_keys.py) (the SQL keys by running the printed query on the printed tables), and the builder stops when a printed key differs.

**Week 4, Day 3 is a web day.** The book is the interactive reader at `/gate/today/`, and Day 2 moved to `/gate/week4/day2/`.

## GATE answer key

- **2026 Q.12 · C.** **First take out the test samples:** $1000-100=900$ samples take part in the selection of the model. **LOOCV** validates on one sample in each split, and every sample takes one turn. So there are **900** splits, and each one trains on 899 samples. The 10 classes and the 512 numbers of an input change the size of the data table, not the number of its rows.
- **2024 Q.31 · 3.** **Start with the table that holds the foreign key.** Team has three rows with the city Jaipur: the IDs 2, 1 and 6. **Look up each ID in Raider:** Ankush 219, Arjun 250, Gopal 215. **Last condition:** all three values are greater than 200. ID is the primary key of Raider, so each Team row fits exactly one raider. The query returns **3** rows. Raids and BidPoints are in the output, but they stand in no condition.
- **2024 Q.33 · 0.24.** Write $f=\dfrac1u$ with $u=1+e^{-x}$. **Chain rule:** $f'=-\dfrac{1}{u^2}\cdot(-e^{-x})=\dfrac1u\cdot\dfrac{e^{-x}}{u}$. **Use the height:** $\dfrac1u=f$ and $\dfrac{e^{-x}}{u}=\dfrac{u-1}{u}=1-f$. So $f'=f(1-f)$, and at the height 0.4 the slope is $0.4\cdot0.6=0.24$. There is no need to find $x=\ln\tfrac23$.
- **2025 Q.38 · A.** Let $X$ be the matrix with the columns $x_1,\dots,x_n$. Then $A=X^TX$. **Squared length:** $z^TAz=(Xz)^T(Xz)=\lVert Xz\rVert^2$. **Independence:** for $z\ne0$ the vector $Xz$ is not 0, so $z^TAz>0$, and (D) is false. **Invertible:** if $Az=0$, then $z^TAz=0$, so $z=0$. Only the zero vector goes to 0, and (A) is true. **The others:** an invertible matrix has a determinant that is not 0 and no singular value 0, so (B) and (C) are false.

The keys were worked out directly; check them against the official keys from the GATE sites.

## Definition image sheets

[Sheet 1](textbook-designs/cues-1.png) · [Sheet 2](textbook-designs/cues-2.png) · [Sheet 3](textbook-designs/cues-3.png) · [Sheet 4](textbook-designs/cues-4.png) · [Nine cells drawn again](textbook-designs/cues-5.png)

## Editions

- Web reader: `reader/index.html`, hosted at `/gate/today/` (built by `build_reader.py`).
- [Sources and illustration provenance](task.md)
