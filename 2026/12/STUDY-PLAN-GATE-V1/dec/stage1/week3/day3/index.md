# Week 3 · Day 3

**Theme** · What is promised every time

Each of the four questions asks what holds in **every** case, not only in one example. A foreign key promises that every reference lands on a real row, and only two kinds of change can break that promise. Division keeps only the customers who are paired with every branch. A sum, a product or a quotient of functions that are differentiable at $c$ is always differentiable at $c$, but a composition needs more. A subspace always passes through the origin, so its cut of a ball centred at the origin always has the full radius.

## Why these questions are together

- **Database Management & Warehousing · 2026 Q.26.** The foreign-key constraint is the subset $\Pi_E(s)\subseteq\Pi_A(r)$. Inserting into the referenced relation $r$ only enlarges the right side, and deleting from the referencing relation $s$ only shrinks the left side, so neither can ever break it. Deleting from $r$ and inserting into $s$ can. The reading teaches keys, the two sides of a foreign key, the subset form and the four kinds of change (Silberschatz §3.1.3 and §6.2).
- **Database Management & Warehousing · 2025 Q.62.** $\pi_{branch,customer}(Loan\bowtie Borrower)\div\pi_{branch}(Loan)$ asks for the customers with a loan at **all** four branches. Only Karteek (Banjara Hills, Kondapur, SR Nagar, Balanagar) qualifies: 1 tuple. The reading teaches join and projection, then division as a checklist and as $c-\pi_{R-S}((c\times s)-r)$ (Silberschatz §3.2.3.3).
- **Calculus & Optimization · 2025 Q.24.** The Sum, Product and Quotient Rules need only differentiability at $c$ (and $g(c)\ne0$, which $g:\mathbb{R}\to(1,\infty)$ guarantees). The Chain Rule needs $f$ differentiable at $g(c)$, which is not given, so $f\circ g+g\circ f$ is not always differentiable. Answer A, B, C (Thomas §3.3, §3.6).
- **Linear Algebra · 2026 Q.22.** A two-dimensional subspace of $\mathbb{R}^3$ is a plane through the origin. It cuts the ball $x^Tx\le16$ (radius 4) in a disk of radius 4, area $16\pi$ (Strang §3.1, §3.5; Boyd §2.2.2).

All four are "always" questions: a rule that holds for every row, every branch, every pair of functions, every plane through the origin. One counterexample is enough to say "not always".

**Week 3 quota and today's choices.** The Week 3 plan in [Day 1](../day1/index.md) gives Day 3 two DBMS questions, one Calculus question and one Linear Algebra question. Inside each course the lowest chapter depth in the [Stage 1 list](../../../stage1.md) goes first:

- **DBMS (2 today).** Day 2 took #9 and #10. The next entry, #11, 2025 Q.62 (Silberschatz Ch. 3, division), is taken. #12, 2026 Q.11, asks for the angle between principal components: it tests orthogonality of PCA directions, so it is a Machine Learning question and not in the DBMS quota (it is also not in the unscheduled DBMS list). #13, 2026 Q.26 (Silberschatz Ch. 3, foreign keys), is taken.
- **Calculus (1 today).** Day 2 took #7. #8, 2025 Q.24 (Thomas Ch. 3), is next.
- **Linear Algebra (1 today).** Day 1 took #7. #8, 2026 Q.22 (Strang Ch. 3), is next.

**Real-question count after Day 3:**

| Course | Before Week 3 | After Day 2 | After Day 3 | Week 3 quota left |
| --- | :-: | :-: | :-: | :-: |
| Database Management & Warehousing | 0 | 4 | 6 | 2 |
| Calculus & Optimization | 1 | 3 | 4 | 3 |
| Linear Algebra | 4 | 5 | 6 | 1 |
| Programming, Data Structures & Algorithms | 5 | 6 | 6 | 1 |
| Probability & Statistics | 6 | 6 | 6 | 1 |
| Machine Learning | 7 | 7 | 7 | 0 |
| Artificial Intelligence | 8 | 8 | 8 | 0 |
| General Aptitude | 9 | 9 | 9 | 0 |
| **Total** | **40** | **48** | **52** | **8** |

## Study checklist and page map

Pages are PDF / printed.

| Reading | Official paper | Textbook concept pages | Related exercises |
| --- | --- | --- | --- |
| [Every reference must land on a real row](fk-safe.md) | 2026 Q.26, p. 18 | Silberschatz, Korth and Sudarshan, *Database System Concepts* 4e, §3.1.3, p. 99 / 87 (foreign key, referencing and referenced relation); §6.2.1, p. 236 / 228 (dangling tuples, referential integrity, $\Pi_\alpha(r_2)\subseteq\Pi_K(r_1)$); §6.2.3, pp. 237–238 / 229–230 (the insert, delete and update tests); §6.2.4, p. 238 / 230 (on delete cascade) | Silberschatz §6.2.3 gives Practice 1 (the bank's *account* and *branch*). Practice 2–4 are original. |
| [Keep only those who have every one](division.md) | 2025 Q.62, p. 32 | Silberschatz §3.2.1, pp. 101–104 / 89–92 (project, Cartesian product, set difference); §3.2.3.2, pp. 111–113 / 99–101 (natural join); §3.2.3.3, pp. 113–115 / 101–103 (division, its definition and its formula) | Practice 1 is Silberschatz's own Brooklyn example (Figures 3.23–3.24), done with a grid. Practice 2–4 are original. |
| [Which combinations stay smooth at c](combine-diff.md) | 2025 Q.24, p. 15 | Thomas, *Calculus*, §1.2, pp. 34–35 / 15–16 (composite functions); §3.2, pp. 128–130 / 109–111 (differentiable implies continuous); §3.3, pp. 135–139 / 116–120 (Sum, Product and Quotient Rules with proofs); §3.6, pp. 161–162 / 142–143 (the Chain Rule, Theorem 2) | Thomas Exercises 3.3, #39 and #40, p. 141 / 122 (checks 9 and 11 use #39; Practice 1 is #40). Exercises 3.6, #75, p. 165 / 146 (Practice 2 adapts its table). Practice 3 and 4 are original. |
| [A plane through the centre cuts the widest disk](ball-plane.md) | 2026 Q.22, p. 14 | Strang, *Introduction to Linear Algebra* 4e, §3.1, pp. 132–133 / 121–122 (subspace, the zero vector, subspaces of $\mathbb{R}^3$); §3.5, p. 185 / 174 (dimension); §4.4, pp. 241–242 / 230–231 (orthonormal vectors). Boyd and Vandenberghe, *Convex Optimization*, §2.2.2, p. 44 / 29–30 (Euclidean ball) | Strang Problem Set 3.1, #10 (a), (b), (c), (e), p. 139 / 128 (Practice 1). Boyd §2.2.2 (Practice 2). Practice 3 and 4 are original. |

Each reading ends with exactly four practice problems. The check questions are numbered within each reading (foreign keys 20, division 22, combinations 18, ball and plane 18; 78 in all). The answers of each topic are printed at the end of the next topic, and those of the last topic after Practice. No check uses the exam data or names the exam question.

**Day 3 is a web day.** From this day the book is the interactive reader at `/gate/today/` (Day 2 moved to `/gate/week3/day2/`). The textbook PDFs are built only on request. The Day 2 review changes are in the reader: one Evaluate button per topic with a list of the wrong questions under it, accordions that close the other topics, a Casio-style calculator, long-press pins for figures, tables and equations, rules cards with an example under each rule, options of equal length, and only the four readings on the page.

## GATE answer key

- **2026 Q.26 · A, B.** The constraint is $\Pi_E(s)\subseteq\Pi_A(r)$. Inserting into $r$ only adds primary-key values; deleting from $s$ only removes foreign-key values. Deleting from $r$ can remove a value that $s$ still uses, and inserting into $s$ can add a value that $r$ lacks.
- **2025 Q.62 · 1.** The pairs are Banjara Hills: Anand, Karteek; Kondapur: Karteek, Sunil; SR Nagar: Ankita, Karteek, Gopal; Balanagar: Karteek, Sunil. The divisor holds four branches. Only Karteek is paired with all four, so the quotient has 1 tuple.
- **2025 Q.24 · A, B, C.** Sum and Difference Rules give (A); the Product Rule gives (B); the Quotient Rule with $g(c)>1\ne0$ gives (C). For (D), take $c=0$, $f(x)=|x-2|$ and $g(x)=x^2+x+2$ (values $\ge1.75>1$): $f$ is differentiable at 0, but $f\circ g=|x^2+x|$ has a corner at 0 while $g\circ f$ is a polynomial near 0, so the sum is not differentiable at 0.
- **2026 Q.22 · A.** $S_2$ is a plane through the origin; with an orthonormal basis $u,v$ of $S_2$, $x=c_1u+c_2v$ and $x^Tx=c_1^2+c_2^2\le16$: a disk of radius 4, area $16\pi$.

The keys were worked out directly; the official keys were not downloaded ([2025](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf); 2026 from the GATE 2026 site). Check them against the official keys.

## Definition image sheets

[Sheet 1](textbook-designs/cues-1.png) · [Sheet 2](textbook-designs/cues-2.png) · [Sheet 3](textbook-designs/cues-3.png) · [Sheet 4](textbook-designs/cues-4.png)

## Editions

- Web reader: `reader/index.html`, hosted at `/gate/today/` (built by `build_reader.py`).
- [Sources and illustration provenance](task.md)
