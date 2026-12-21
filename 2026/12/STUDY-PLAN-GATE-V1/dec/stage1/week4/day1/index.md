# Week 4 · Day 1

**Theme** · Test each candidate on its own

In each of the four questions you try every candidate on its own, and none of them stands for the others. The calculus query tries each row of $X$: it is kept when it has one witness in $Y$. A row is always its own witness in $X$, so that clause never removes anything. Each sorting algorithm is run for exactly two passes, and you look at what those two passes have settled: the end, the front, or only a prefix. Each root of $f'$ is read from the sign of $f'$ on its two sides. Each property of the centering matrix is checked on its own: symmetric, idempotent, an involution, and its trace.

## Why these questions are together

- **Database Management & Warehousing · 2026 Q.59.** The free variable $t$ ranges over $X$. $\exists z\in X\,(t[P]=z[P])$ is true for every row, because $t$ is its own witness. $\exists m\in Y\,(m[P]=t[P]\wedge m[S]>1)$ holds for P1 (10, 15) and P2 (20), but not for P3 (1). Two tuples are returned. The reading teaches the tuple relational calculus: tuple variables, $t[A]$, membership, $\exists$ and witnesses, free and bound variables, $\forall$ and $\neg$ (Silberschatz §3.6).
- **Programming, Data Structures & Algorithms · 2024 Q.45.** After two passes on [4, 3, 2, 1, 5]: bubble sort gives [2, 1, 3, 4, 5], since only the last two keys are settled. Insertion sort gives [2, 3, 4, 1, 5], since only a three-key prefix is sorted. Selection sort gives [1, 2, 3, 4, 5]. Answer B (CLRS §2.1, Exercise 2.2-2, Problem 2-2; Goodrich §5.5.2).
- **Calculus & Optimization · 2024 Q.50.** $f'(x)=x^3-2x^2-3x=x(x-3)(x+1)$. The sign chart $-,+,-,+$ gives a local minimum at $-1$, a local maximum at $0$ and a local minimum at $3$. Answer A, B (Thomas §4.1, §4.3, §4.4).
- **Linear Algebra · 2026 Q.52.** $M=I-\tfrac1n\mathbf{1}\mathbf{1}^T$ centers a vector. It is symmetric, and $M^2=M$ because $\mathbf{1}^T\mathbf{1}=n$, so it is a projection matrix. $M\mathbf{1}=0$, so $M^2\ne I$. $\mathrm{tr}\,M=n-1$. Answer A, D (Strang §2.7, §4.2, §6.1).

The calculus reading answers the Week 3, Day 4 review note "I don't know why $x^4$ has min even though $f''$ is zero". The first derivative test reads only the sign of $f'$, and it decides the cases where $f''(c)=0$.

**Today's choices (from Week 4).** There is no quota table now. The four slots go to the courses with the lowest real-question counts ([task_createday.md](../../task_createday.md), "Balance the courses", rule 6). After Week 3 the counts were DBMS 7, Calculus 6, Linear Algebra 6, PDSA 6, P&S 7, ML 7, AI 8 and GA 9.

- **Calculus, Linear Algebra and PDSA** are tied lowest at 6, so each gets one slot.
- **DBMS** takes the fourth slot. It is tied at 7 with P&S and ML, and the tie goes to the largest planned Week 3 quota (DBMS 8, P&S 1, ML 0).

Inside each course the lowest chapter depth in the [Stage 1 list](../../../stage1.md) goes first:

- **DBMS.** #15, 2026 Q.59 (Silberschatz Ch. 3), the entry Week 3, Day 4 left for its next day.
- **Calculus.** #13 was Week 3, Day 4. #14, 2024 Q.50 (Thomas Ch. 4), is next.
- **Linear Algebra.** #7 and #8 were Week 3, Days 1 and 3. #9, 2026 Q.52 (Strang Ch. 3), is next.
- **PDSA.** #5 and #6 were Week 2, Day 4 and Week 3, Day 2. #7, 2024 Q.45 (CLRS Ch. 2), is next.

**Real-question count after Week 4, Day 1:**

| Course | After Week 3 | After Week 4, Day 1 |
| --- | :-: | :-: |
| Database Management & Warehousing | 7 | 8 |
| Calculus & Optimization | 6 | 7 |
| Linear Algebra | 6 | 7 |
| Programming, Data Structures & Algorithms | 6 | 7 |
| Probability & Statistics | 7 | 7 |
| Machine Learning | 7 | 7 |
| Artificial Intelligence | 8 | 8 |
| General Aptitude | 9 | 9 |
| **Total** | **56** | **60** |

## Study checklist and page map

Pages are given as PDF page / printed page.

| Reading | Official paper | Textbook concept pages | Related exercises |
| --- | --- | --- | --- |
| [Keep a row when a witness exists](witness.md) | 2026 Q.59, p. 38 | Silberschatz, Korth and Sudarshan, *Database System Concepts* 4e: §3.6, p. 130 / 118 (tuple relational calculus, $\{t\mid P(t)\}$, $t[A]$, $t\in r$); §3.6.1, pp. 130–133 / 118–121 (example queries with $\exists$, $\neg$, $\forall$, $\Rightarrow$); §3.6.2, pp. 133–134 / 121–122 (formal definition: atoms, free and bound variables, the three equivalences) | Practice 1 is Silberschatz §3.6.1 (the Perryridge query, Figure 3.37), on small data. Practice 2–4 are original. |
| [What each pass settles](two-passes.md) | 2024 Q.45, p. 28 | Cormen, Leiserson, Rivest and Stein, *Introduction to Algorithms* 3e: §2.1, pp. 37–44 / 16–23 (the sorting problem, INSERTION-SORT, Figure 2.2, loop invariant); Exercise 2.2-2, p. 50 / 29 (selection sort); Problem 2-2, p. 61 / 40 (bubblesort). Goodrich, Tamassia and Goldwasser, *Data Structures and Algorithms in Python*: §5.5.2, pp. 236–237 / 214–215 (`insertion_sort` in Python) | Practice 1 uses the data of CLRS Exercise 2.1-1, p. 43 / 22. Practice 2–4 are original. |
| [Test every flat point on its own](sign-chart.md) | 2024 Q.50, p. 32 | Thomas, *Calculus*: §4.1, pp. 204–206 / 185–187 (local extrema, Theorem 2, critical points, $x^3$); §4.3, pp. 216–218 / 197–199 (increasing and decreasing, First Derivative Test); §4.4, pp. 221–225 / 202–206 (concavity, Second Derivative Test, $x^4$) | Thomas Exercises 4.3, #3 and #5, p. 220 / 201, are the model for checks 10 and 11. Practice 1–4 are original. |
| [Subtract the mean, twice changes nothing](centering.md) | 2026 Q.52, p. 35 | Strang, *Introduction to Linear Algebra* 4e: §2.7, p. 118 / 107 (transpose rules, symmetric matrices); §4.2, pp. 217–219 / 206–208 (projection onto a line, $P=aa^T/a^Ta$, $P^2=P$, $P^T=P$, $I-P$); §6.1, p. 300 / 289 (trace = sum of eigenvalues) | Strang Problem Set 4.2, pp. 225–228 / 214–217, is the model for Practice 1 (Problem 4.2 #1–#3 style). Practice 2–4 are original. |

Each reading ends with exactly four GATE-level practice problems. Each has options (MCQ, MSQ or NAT), an answer key and a worked solution, and the Practice topic's Evaluate button grades them. One NAT (sign chart, Practice 4) has a list as its answer, and it prints its answer format.

The check questions are numbered within each reading: 16 per reading, 64 in all, 8 of them MSQ. The single-answer keys are spread over (a)–(d) in each reading, and no letter holds more than 4 of a reading's 14. The answers of each topic are printed at the end of the next topic, and those of the last topic after Practice. No check uses the exam data or names the exam question.

**Week 4, Day 1 is a web day.** The book is the interactive reader at `/gate/today/`, and Week 3, Day 4 moved to `/gate/week3/day4/`. The reader carries the changes from the Week 3, Day 4 review:

- the GATE question laid out as in the paper, with its two tables side by side;
- a column switch on desktop (centre, left, right) with a side view for pins and notes;
- notes tagged Createday or Review, saved to the cloud, plus a notes strip on the phone;
- pins named after what they hold;
- graphs that can be pinned and have no sliders;
- a calculator without instructions;
- list answers for NAT questions, with their format;
- a study timer whose sessions show as a day view in Settings.

## GATE answer key

- **2026 Q.59 · 2.** $t$ ranges over $X$. The first clause $\exists z\in X\,(t[P]=z[P])$ holds for every row, since $z=t$ is a witness. The second clause needs a row of $Y$ with the same $P$ and $S>1$. P1 has (P1, 10) and (P1, 15), and P2 has (P2, 20), so both pass. P3 has only (P3, 1), and $1>1$ is false. The rows (P1, Q1, R1) and (P2, Q2, R2) are returned: **2** tuples.
- **2024 Q.45 · B.** Two passes on [4, 3, 2, 1, 5]:
  - **Bubble sort** (left to right): [3, 2, 1, 4, 5], then [2, 1, 3, 4, 5]. Not sorted. Cormen's right-to-left version gives [1, 4, 3, 2, 5], then [1, 2, 4, 3, 5], also not sorted.
  - **Insertion sort**: [3, 4, 2, 1, 5], then [2, 3, 4, 1, 5]. Not sorted.
  - **Selection sort**: [1, 3, 2, 4, 5], then [1, 2, 3, 4, 5]. Sorted.

  Only (iii).
- **2024 Q.50 · A, B.** $f'(x)=x^3-2x^2-3x=x(x-3)(x+1)$, and $f'$ has the signs $-,+,-,+$ on $(-\infty,-1)$, $(-1,0)$, $(0,3)$, $(3,\infty)$. So $-1$ is a local minimum, $0$ a local maximum and $3$ a local minimum. The second derivative test agrees: $f''(x)=3x^2-4x-3$ gives $f''(0)=-3$, $f''(3)=12$ and $f''(-1)=4$. (C) and (D) are false.
- **2026 Q.52 · A, D.**
  - $M^T=I-\tfrac1n(\mathbf{1}\mathbf{1}^T)^T=M$.
  - $M^2=I-\tfrac2n\mathbf{1}\mathbf{1}^T+\tfrac1{n^2}\mathbf{1}(\mathbf{1}^T\mathbf{1})\mathbf{1}^T=M$. So $M$ is a symmetric idempotent matrix, a projection onto the vectors with mean 0.
  - (B) fails because $M\mathbf{1}=0$. (C) fails because $\mathrm{tr}\,M=n-1$.

The keys were worked out directly; check them against the official keys from the GATE sites.

## Definition image sheets

[Sheet 1](textbook-designs/cues-1.png) · [Sheet 2](textbook-designs/cues-2.png) · [Sheet 3](textbook-designs/cues-3.png) · [Sheet 4](textbook-designs/cues-4.png) · [Sheet 5](textbook-designs/cues-5.png)

## Editions

- Web reader: `reader/index.html`, hosted at `/gate/today/` (built by `build_reader.py`).
- [Sources and illustration provenance](task.md)
