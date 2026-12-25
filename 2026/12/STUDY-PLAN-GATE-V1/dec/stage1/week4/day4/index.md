# Week 4 · Day 4

**Theme** · Make the problem smaller first

Each of the four questions becomes easy after one step that makes it smaller. One look at the middle key removes half of the array. One unit for each number turns "positive" into "non-negative". One small leaf makes the rest of a MIN node useless. Two sums replace all data points of a fit.

## Why these questions are together

- **Programming & Data Structures · 2026 Q.31.** After a miss at most $\lfloor n/2\rfloor$ keys are left: 1000, 500, 250, 125, 62, 31, 15, 7, 3, 1, 0. Answer 10 (Cormen §2.3).
- **Probability & Statistics · 2026 Q.20.** Positive solutions $\binom{19}{3}$, all non-negative solutions $\binom{23}{3}$. Answer A (Ross §1.6).
- **Artificial Intelligence · 2025 Q.43.** A MIN node is left when its value so far is at most $\alpha$. Answer C (Russell and Norvig §5.2).
- **Machine Learning · 2025 Q.34.** $w=\sum xy/\sum x^2=4/14$. Answer 0.286 (Bishop §3.1).

The reading on counting repairs a weak point of Day 2 on purpose: say exactly what is counted, and whether 0 is allowed.

**Today's choices.** The four slots go to the courses with the lowest real-question counts ([task_createday.md](../../task_createday.md), "Balance the courses", rule 6). After Day 3 exactly four courses are at 8: PDSA, P&S, Machine Learning and Artificial Intelligence. They take one slot each, and then every course is at 9. (Day 3 left AI out of its tie because AI has no quota. Rule 6 looks only at the counts, so AI gets its slot now.)

Inside each course the lowest chapter depth goes first:

- **PDSA.** Stage 1 list #9, 2026 Q.31 (Cormen Ch. 2).
- **P&S.** Stage 1 list #11, 2026 Q.20 (Ross Ch. 1).
- **AI.** 2025 Q.43 (Russell and Norvig Ch. 5). **The note in the Stage 1 list ("y ≤ 5") is wrong.** The official page and a run of the algorithm for many values give $x\le2$ and $y\ge2$, which is option (C).
- **Machine Learning.** 2025 Q.34 has the lowest chapter that is left (Bishop Ch. 3).

**Real-question count after Week 4, Day 4:**

| Course | After Day 3 | After Day 4 |
| --- | :-: | :-: |
| Database Management & Warehousing | 9 | 9 |
| Calculus & Optimization | 9 | 9 |
| Linear Algebra | 9 | 9 |
| Programming, Data Structures & Algorithms | 8 | 9 |
| Probability & Statistics | 8 | 9 |
| Machine Learning | 8 | 9 |
| Artificial Intelligence | 8 | 9 |
| General Aptitude | 9 | 9 |
| **Total** | **68** | **72** |

All courses are equal now, so Day 5 starts again with the tie rule: the planned Week 3 quota (DBMS 8, Calculus 6, Linear Algebra 3, PDSA 2, P&S 1).

## Study checklist and page map

Pages are given as PDF page / printed page where both are known. The readings themselves name no book: this table and [task.md](task.md) are the only places with sources.

| Reading | Official paper | Textbook concept pages |
| --- | --- | --- |
| [Each look halves what is left](binary-search.md) | 2026 Q.31, p. 20 | Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*: §2.3, pp. 51–60 (divide and conquer, recursion tree; binary search is Exercise 2.3-5) |
| [Give one to each first](positive-solutions.md) | 2026 Q.20, p. 13 | Ross, *A First Course in Probability*: §1.6, pp. 27–30 (number of integer solutions, Propositions 6.1 and 6.2, Examples 6a–6c). Rice: §1.3, p. 21 |
| [Skip what cannot change the answer](alpha-beta.md) | 2025 Q.43, p. 23 | Russell, Norvig, *Artificial Intelligence*: §5.2.1, pp. 162–164 (minimax); §5.2.3, pp. 165–166 (alpha-beta pruning) |
| [One slope for all points](least-squares.md) | 2025 Q.34, p. 18 | Bishop, *Pattern Recognition and Machine Learning*: §3.1.1–3.1.2, pp. 156–164 (least squares, geometry). Thomas: §3.3 (differentiation rules) |

The readings have 14, 14, 14 and 13 checks, and each ends with exactly four GATE-level practice problems: 55 checks (5 of them MSQ) and 16 problems in all. Every check and every problem has a **twin** with new values. The reader shows a twin only when the original was answered wrong or left out. All 142 keys, twins included, are worked out by [verify_keys.py](verify_keys.py) (binary search and alpha-beta are run, the solutions are listed), and the builder stops when a printed key differs.

**Week 4, Day 4 is a web day.** The book is the interactive reader. After the Day 3 review (55 of 75, practice 8 of 16) each practice problem gives a hint and a second try before its solution, and the Just look boxes are written as textbook proofs with their own examples.

## GATE answer key

- **2026 Q.31 · 10.** **One comparison** removes the middle key and one side. In the worst case the larger side is left, $\lfloor n/2\rfloor$ keys. **Follow it:** $1000\to500\to250\to125\to62\to31\to15\to7\to3\to1\to0$. The range is not empty 10 times, so there are **10** comparisons. **The same with powers of 2:** $2^9=512\le1000<1024=2^{10}$.
- **2026 Q.20 · A.** **All solutions:** 20 units and 3 bars stand in 23 places, so there are $\binom{23}{3}$. **All positive:** give 1 unit to each of the four numbers first. 16 units are left to share freely: $\binom{16+3}{3}=\binom{19}{3}$. **Divide:** $\binom{19}{3}/\binom{23}{3}$. The number at the bottom is 3, because four numbers need three bars.
- **2025 Q.43 · C.** **Tree-1:** MAX already has 2, so $\alpha=2$ at the MIN node $B$. The right child of $B$ is pruned when the first child is small enough: $x\le2$. **Tree-2:** the MIN node $D$ gives $\alpha=\min(5,y)$. At $E$ the first child is 2, so there is a cut when $2\le\min(5,y)$. $2\le5$ is true, so the condition is $y\ge2$. A large $y$ keeps $\alpha$ high. So $x\in(-\infty,2]$ and $y\in[2,\infty)$.
- **2025 Q.34 · 0.286.** **The model** has no constant, so $w=\dfrac{\sum xy}{\sum x^2}$. **The two sums:** $\sum xy=-1-10+15=4$ and $\sum x^2=1+4+9=14$. **Divide:** $w=\dfrac{4}{14}=0.2857\dots$, to three decimal places **0.286**.

The keys were worked out directly; check them against the official keys from the GATE sites.

## Definition image sheets

[Sheet 1](textbook-designs/cues-1.png) · [Sheet 2](textbook-designs/cues-2.png) · [Sheet 3](textbook-designs/cues-3.png) · [Sheet 4](textbook-designs/cues-4.png) · Pictures drawn again: [Sheet 5](textbook-designs/cues-5.png), [Sheet 6](textbook-designs/cues-6.png)

## Editions

- Web reader: `reader/index.html` (built by `build_reader.py`), hosted at `/gate/today/` on 25 December 2026.
- [Sources, illustration provenance and the steps that are left](task.md)
