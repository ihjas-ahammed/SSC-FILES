# Week 3 · Day 4

**Theme** · What cannot happen

Each of the four questions is decided by ruling something out. In the relational expression, no row of the left result can agree with a row of the right result on all three shared columns, so nothing is left. A flat point where the curve bends upward cannot be a peak, so it is a local minimum, but nothing rules out a lower point far away. A curve with $f''>0$ everywhere cannot have two flat points, so it cannot have two minima, but nothing forces it to have one. And "at least one die shows a 1" fails only in the single case "no die shows a 1".

## Why these questions are together

- **Database Management & Warehousing · 2026 Q.42.** $X\bowtie Y$ on $(P,Q)$ gives (P1, Q1, R1, 2) and (P3, Q3, R2, 1); the selection $Q=Q3\vee R=R2$ keeps only (P3, Q3, R2, 1). $Y\bowtie Z$ on $P$ gives four rows, and $S>1$ keeps (P1, Q1, 2, T1) and (P1, Q2, 5, T1). The outer join matches on all shared names $P$, $Q$, $S$; no pair agrees, so the output has zero rows. The reading teaches selection with $\wedge$ and $\vee$, NULL, natural join on every shared column, the empty relation and inside-out evaluation (Silberschatz §3.2.1, §3.2.3.2, §3.3.4).
- **Calculus & Optimization · 2024 Q.15.** $f'(x^*)=0$ and $f''(x^*)>0$ give a local minimum by the Second Derivative Test; the test looks only near $x^*$, so it does not promise a global minimum ($x^{3}-3x$ at $x=1$). Answer A (Thomas §4.1, §4.3, §4.4).
- **Calculus & Optimization · 2025 Q.51.** $f''>0$ on $\mathbb{R}$ makes $f'$ strictly increasing, so $f'=0$ at most once (B), and a stationary point is the unique global minimizer (C) and the only possible local minimum (D). $e^{x}$ shows that a minimum need not exist, so (A) is not always true. Answer B, C, D (Thomas §4.3 Corollary 3; Boyd §3.1.1, §3.1.3, §3.1.4).
- **Probability & Statistics · 2025 Q.45.** $A^{c}$ = no die shows a 1, with probability $(5/6)^{100}$ by mutual independence, so $P(A)=1-(5/6)^{100}$. Answer C (Rice §1.2, §1.3, §1.4, §1.6).

The two calculus questions are taught in order: the local test first (2024 Q.15), then what $f''>0$ everywhere adds (2025 Q.51).

**Week 3 quota and today's choices.** The Week 3 plan in [Day 1](../day1/index.md) gives Day 4 one DBMS question, two Calculus questions and one Probability & Statistics question. No day was added, so the quota stands. Inside each course the lowest chapter depth in the [Stage 1 list](../../../stage1.md) goes first:

- **DBMS (1 today).** Day 3 took #11 and #13 (#12, 2026 Q.11, is a Machine Learning question). The next entry, #14, 2026 Q.42 (Silberschatz Ch. 3, composed selection, projection and natural join), is taken. #15, 2026 Q.59, is left for Day 5.
- **Calculus (2 today).** Day 3 took #8. #9, 2025 Q.34 (least-squares slope), #10, 2025 Q.48 (ReLU) and #12, 2026 Q.29 (one SGD step) are in the Machine Learning list of unscheduled real questions, so they are not in the Calculus quota. #11, 2025 Q.51 (Boyd Ch. 3, Thomas Ch. 3), and #13, 2024 Q.15 (Thomas Ch. 4), are the next two Calculus questions.
- **Probability & Statistics (1 today).** Entries #1–#8 are scheduled. #9, 2025 Q.45 (Rice Ch. 1), is next.

**Real-question count after Day 4:**

| Course | Before Week 3 | After Day 3 | After Day 4 | Week 3 quota left |
| --- | :-: | :-: | :-: | :-: |
| Database Management & Warehousing | 0 | 6 | 7 | 1 |
| Calculus & Optimization | 1 | 4 | 6 | 1 |
| Linear Algebra | 4 | 6 | 6 | 1 |
| Programming, Data Structures & Algorithms | 5 | 6 | 6 | 1 |
| Probability & Statistics | 6 | 6 | 7 | 0 |
| Machine Learning | 7 | 7 | 7 | 0 |
| Artificial Intelligence | 8 | 8 | 8 | 0 |
| General Aptitude | 9 | 9 | 9 | 0 |
| **Total** | **40** | **52** | **56** | **4** |

**End of Week 3.** Week 3 ended with this day: the user went on to Week 4, Day 1. The table above is the count at the end of Week 3 (56 real questions). The 4 unused slots (DBMS, Calculus, Linear Algebra, PDSA) go to the courses with the lowest counts from Week 4 on ([task_createday.md](../../task_createday.md), "Balance the courses", rule 6). The answers of this day are reviewed in [day4_review.md](day4_review.md).

## Study checklist and page map

Pages are PDF / printed.

| Reading | Official paper | Textbook concept pages | Related exercises |
| --- | --- | --- | --- |
| [Join, filter, then join again](join-filter.md) | 2026 Q.42, p. 27 | Silberschatz, Korth and Sudarshan, *Database System Concepts* 4e, §3.2, §3.2.1.1–3.2.1.3, pp. 101–103 / 89–91 (select, predicates with $\wedge$ and $\vee$, project, composition); §3.2.1.6, p. 104 / 92 (Cartesian product); §3.2.3.2, pp. 111–113 / 99–101 (natural join, its formal definition, $r\bowtie s=r\times s$ when nothing is shared); §3.3.4, p. 122 / 110 (null values in select and join) | Practice 1 is Silberschatz Exercise 3.5(d), p. 140 / 128, on small original data. Practice 2–4 are original. |
| [A flat point at the bottom of a cup](flat-point.md) | 2024 Q.15, p. 11 | Thomas, *Calculus*, §4.1, pp. 204–206 / 185–187 (local and absolute extrema, Theorem 2, critical points); §4.3, pp. 216–218 / 197–199 (Corollary 3, First Derivative Test); §4.4, pp. 221–222 / 202–203 (concavity, Second Derivative Test for Concavity); p. 225 / 206 (Theorem 5, Second Derivative Test for Local Extrema) | Thomas Exercises 4.4, #17 and #19, p. 230 / 211 (Practice 2 and 1). Practice 3 and 4 are original. |
| [A curve that only bends upward](bend-up.md) | 2025 Q.51, p. 27 | Thomas §4.2–4.3, pp. 211, 215–216 / 192, 196–197 (Mean Value Theorem, Corollary 3); Boyd and Vandenberghe, *Convex Optimization*, §3.1.1, p. 82 / 67 (convex and strictly convex); §3.1.3, pp. 84–85 / 69–70 (first-order condition); §3.1.4, p. 86 / 71 (second-order condition, $x^{4}$, Remark 3.1 on $1/x^{2}$) | Practice 3 is Boyd's Remark 3.1, p. 86 / 71. Practice 1, 2 and 4 are original. |
| [At least one is one minus none](at-least-one.md) | 2025 Q.45, p. 24 | Rice, *Mathematical Statistics and Data Analysis* 3e, §1.2, pp. 19–20 / 2–3 (sample space, events, complement); §1.3, pp. 21–22 / 4–5 (axioms, Property A); §1.4, pp. 23–25 / 6–8 (equally likely outcomes, multiplication principle); §1.6, pp. 40–42 / 23–25 (independence, mutual independence, Examples A, C, F) | Practice 1 adapts Rice Problem 18, p. 45 / 28 (items independent). Practice 2–4 are original. |

Each reading ends with exactly four practice problems, now GATE-level questions with options (MCQ, MSQ or NAT), an answer key and a worked solution, graded by the Practice topic's Evaluate button. The check questions are numbered within each reading (join 18, flat point 16, bends upward 15, at least one 16; 65 in all), and 8 of them are MSQ. The answers of each topic are printed at the end of the next topic, and those of the last topic after Practice. No check uses the exam data or names the exam question.

**Day 4 is a web day.** The book is the interactive reader at `/gate/today/` (Day 3 moved to `/gate/week3/day3/`). The Day 3 review changes are in the reader: square corners, topic-level progress, the GATE virtual calculator, draggable and resizable pins, GATE-level practice with evaluation and solutions, MSQ checks, smooth scrolling to the next topic, a phone layout, links to unanswered questions before evaluation and full wrong-answer cards with solutions after it, and interactive graphs in three readings.

## GATE answer key

- **2026 Q.42 · D.** $\sigma_{Q=Q3\vee R=R2}(X\bowtie Y)$ = {(P3, Q3, R2, 1)} on $(P,Q,R,S)$; $\sigma_{S>1}(Y\bowtie Z)$ = {(P1, Q1, 2, T1), (P1, Q2, 5, T1)} on $(P,Q,S,T)$. The outer natural join matches on $P$, $Q$ and $S$; P3 never equals P1, so no pair agrees and the result, and its projection, has zero rows. Options (A)–(C) come from joining without the selection or on fewer columns.
- **2024 Q.15 · A.** Second Derivative Test (Thomas, Theorem 5). Even without continuity of $f''$: $f''(x^*)=\lim_{x\to x^*}\dfrac{f'(x)-f'(x^*)}{x-x^*}=\lim_{x\to x^*}\dfrac{f'(x)}{x-x^*}>0$, so near $x^*$ the slope $f'(x)$ has the sign of $x-x^*$: negative on the left, positive on the right. By the First Derivative Test $f$ has a local minimum at $x^*$. Global is not promised: $x^{3}-3x$ at $x=1$.
- **2025 Q.51 · B, C, D.** (B): $f''>0$ makes $f'$ strictly increasing (Corollary 3 on $f'$), so $f'$ is 0 at most once. (C): at a stationary point $x^*$, $f(y)>f(x^*)$ for all $y\ne x^*$ (strict first-order condition), so there is at most one global minimizer. (D): every local minimum has $f'=0$ (Theorem 2), and that happens at most once. (A) fails for $e^{x}$.
- **2025 Q.45 · C.** $A^{c}$ = every die shows 2–6; the 100 throws are mutually independent, so $P(A^{c})=(5/6)^{100}$ and $P(A)=1-(5/6)^{100}$ (Property A).

The keys were worked out directly; check them against the official keys ([2025](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf); 2024 and 2026 from the GATE sites).

## Definition image sheets

[Sheet 1](textbook-designs/cues-1.png) · [Sheet 2](textbook-designs/cues-2.png) · [Sheet 3](textbook-designs/cues-3.png) · [Sheet 4](textbook-designs/cues-4.png) · [Sheet 5](textbook-designs/cues-5.png)

## Editions

- Web reader: `reader/index.html`, hosted at `/gate/today/` (built by `build_reader.py`).
- [Sources and illustration provenance](task.md)
