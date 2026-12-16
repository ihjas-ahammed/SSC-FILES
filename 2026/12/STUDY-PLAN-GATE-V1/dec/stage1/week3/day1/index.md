# Week 3 · Day 1

**Theme** · What must always hold

Each of the four questions asks for a condition that holds for every case, not only for one example. Every attribute value of a table must be atomic and every non-key column must depend on a key (third normal form). Every name in *Team* must be in *Defender* or *Forward*, so nothing is left over after a difference. The bound $|f(x)-f(y)|\le(x-y)^{2}$ holds for every pair, so a squeezed gap must be zero. Orthonormal vectors are independent for every choice of them, but the basis itself is not unique.

## Why these questions are together

- **Database Management & Warehousing · 2026 Q.61.** An E-R diagram with a multivalued attribute and a many-to-many relationship with total participation on both sides. The reduction rules give one table per entity set, one per multivalued attribute and one per many-to-many relationship set. Total participation does not let a many-to-many relationship fold into an entity table, so the answer is 4.
- **Database Management & Warehousing · 2024 Q.26.** "Every name in *Team* appears in *Defender* or *Forward*" is the subset test $A\subseteq B\cup C$, written in relational algebra as $\Pi_{name}(Team)\setminus(\Pi_{name}(Defender)\cup\Pi_{name}(Forward))=\phi$.
- **Calculus & Optimization · 2025 Q.59.** Split $[0,1]$ into $n$ steps, add the bounds of the steps with the triangle inequality, and get $|f(1)-f(0)|\le 1/n$ for every $n$. The sandwich theorem gives $f(1)-f(0)=0$.
- **Linear Algebra · 2025 Q.25.** Orthonormal vectors are always linearly independent (dot both sides of $\sum c_iq_i=0$ with $q_j$), but independent vectors need not be orthonormal, and $\mathbb R^{n}$ has infinitely many orthonormal bases (every rotation of the standard basis is one). The correct statements are B and D.

All four answers come from a rule that must hold everywhere: a key rule, a subset rule, a bound for every pair, a dot-product rule for every pair. The two database questions share the set language: a relation is a set of rows, and an empty difference says "nothing is left over".

**Week 3 quota and today's choices.** From Week 3 the course balance replaces the rounds ([task_createday.md](../../task_createday.md), "Balance the courses"). The real-question count after Week 2, Day 5 is DBMS 0, Calculus 1, Linear Algebra 4, PDSA 5, P&S 6, ML 7, AI 8, GA 9 (40 questions), and the Week 3 quota is DBMS 8, Calculus 6, Linear Algebra 3, PDSA 2, P&S 1. No day was added after Week 2, Day 5, so the quota stands. It is spread over the week so that no course is left for the last day:

| Day | DBMS | Calculus | Linear Algebra | PDSA | P&S |
| --- | :-: | :-: | :-: | :-: | :-: |
| 1 | 2 | 1 | 1 | – | – |
| 2 | 2 | 1 | – | 1 | – |
| 3 | 2 | 1 | 1 | – | – |
| 4 | 1 | 2 | – | – | 1 |
| 5 | 1 | 1 | 1 | 1 | – |
| **Week 3** | **8** | **6** | **3** | **2** | **1** |

Inside each course the lowest chapter depth in the [Stage 1 list](../../../stage1.md) goes first:

- **DBMS (2 today).** DBMS entries #1–#5 (Han and Kamber, Ch. 2) are scheduled, and #7 (2026 Q.62) is a sample-variance question, so it counts as Probability & Statistics and is not in the DBMS quota. That leaves #6, 2026 Q.61 (Silberschatz Ch. 2), as the only unscheduled DBMS question at Ch. 2. The next is #8, 2024 Q.26, the first Ch. 3 entry in list order (2025 Q.17, 2025 Q.62, 2026 Q.26, 2026 Q.42 and 2026 Q.59 follow at Ch. 3).
- **Calculus (1 today).** Entries #1, #2 and #5 are scheduled, and #3 and #4 (2024 Q.47 and Q.53) are not in the unscheduled Calculus list. #6, 2025 Q.59 (Thomas Ch. 2), is the last unscheduled Calculus question at Ch. 2. The Ch. 3 entries (2024 Q.37, 2025 Q.24, …) come next.
- **Linear Algebra (1 today).** Entries #1–#6 are scheduled. #7, 2025 Q.25 (Strang Ch. 3), is the first unscheduled entry; 2026 Q.22, Q.52 and Q.65 follow at Ch. 3.

**Real-question count after Day 1:**

| Course | Before Week 3 | After Day 1 | Week 3 quota left |
| --- | :-: | :-: | :-: |
| Database Management & Warehousing | 0 | 2 | 6 |
| Calculus & Optimization | 1 | 2 | 5 |
| Linear Algebra | 4 | 5 | 2 |
| Programming, Data Structures & Algorithms | 5 | 5 | 2 |
| Probability & Statistics | 6 | 6 | 1 |
| Machine Learning | 7 | 7 | 0 |
| Artificial Intelligence | 8 | 8 | 0 |
| General Aptitude | 9 | 9 | 0 |
| **Total** | **40** | **44** | **16** |

## Study checklist and page map

| Reading | Official paper | Textbook concept pages, PDF / printed | Related exercises |
| --- | --- | --- | --- |
| [How many tables does the diagram need?](er-tables.md) | 2026 Q.61, p. 39 | Silberschatz, Korth and Sudarshan, *Database System Concepts* 4e, §2.1–2.3, pp. 40–49 / 27–36 (entity sets, attributes, simple / multivalued attributes, relationship sets, mapping cardinalities, participation, keys); §2.5, pp. 55–57 / 42–44 (E-R diagram symbols); §2.9, pp. 76–80 / 63–67 (tables for strong entity sets, relationship sets, combining a many-to-one set with total participation, multivalued attributes); §7.1, p. 265 / 258 (atomic domains, 1NF); §7.3, p. 268 / 261 (functional dependencies, superkey, trivial dependency); §7.7, p. 292 / 285 (3NF) | Silberschatz Exercises 2.2 and 2.6, pp. 85–86 / 72–73 (Practice 1 adapts the car-insurance design of 2.2 and the tables of 2.6). Practice 2–4 are original. |
| [Nothing left over means every one is covered](cover-check.md) | 2024 Q.26, p. 16 | Rosen and Grossman, *Student's Solutions Guide* to Rosen 7e, §2.1, pp. 59–62 / 50–53 (sets, empty set, subsets); §2.2, pp. 62–64 / 53–55 (union, intersection, difference). Silberschatz §3.1, pp. 97–100 / 85–88 (relations, tuples, attributes); §3.2.1, pp. 101–104 / 89–92 (project, union, set difference, union compatibility); §3.2.3, p. 111 / 99 (intersection) | Silberschatz Chapter 3 Exercises, pp. 139–143 / 127–131, give the relational-algebra style. Practice 1–4 are original drills with tables different from the exam. |
| [Squeeze the gap to zero](squeeze.md) | 2025 Q.59, p. 31 | Thomas, *Calculus*, §2.2, pp. 70–71 / 51–52 (the Sandwich Theorem, Theorem 4, Example 11); §2.6, pp. 102–104 / 83–85 (limits as $x\to\pm\infty$, $1/x\to0$). Thomas Appendix A.1, pp. 1071–1072 / AP-4–AP-5 (absolute value, distance, the triangle inequality). Rosen and Grossman §2.4, pp. 77–83 / 68–74 (sigma notation, telescoping sums). | Thomas Exercises 2.2, "Using the Sandwich Theorem", Exercises 63–64, p. 73 / 54 (Practice 1 and 2). Practice 3 and 4 are original. |
| [Right angles make independence automatic](orthonormal.md) | 2025 Q.25, p. 15 | Strang, *Introduction to Linear Algebra* 4e, §3.5, pp. 179–185 / 168–174 (linear independence, span, basis, standard basis, uniqueness of coordinates); §4.4, pp. 241–242 / 230–231 (orthonormal vectors, $Q^{T}Q=I$, rotation as an orthogonal matrix). Deisenroth, Faisal and Ong, *Mathematics for Machine Learning*, §3.4–3.5, pp. 83–85 / 77–79 (orthogonality, orthogonal matrix, Definition 3.9 orthonormal basis) | Strang Problem Set 4.4, Problems 1, 2 and 4, p. 250 / 239, and Problem 10 ("orthonormal vectors are automatically linearly independent"), p. 251 / 240. Problem Set 3.5, Problem 9, p. 190 / 179. Practice 1 uses 4.4 #1; Practice 2 uses 4.4 #2 and #10; Practice 3 (rotations, uniqueness) is original; Practice 4 uses 3.5 #9 with 4.4 #4b. |

Each reading ends with exactly four practice problems. The check questions are numbered within each reading (DBMS E-R 34, DBMS sets 20, Calculus 20, Linear Algebra 24; 98 in the book). Each check box shows its number in the reading and a bar with the count for the whole book. The answers of each topic are printed at the end of the next topic, and those of the last topic after Practice. The checks use their own setups; none uses the exam data or names the exam question.

**Where to find each reading in the PDFs** (printed page numbers equal PDF page numbers; the cover is page 1):

| Reading | Single column: start · Practice | Two column: start · Practice |
| --- | --- | --- |
| How many tables does the diagram need? | p. 2 · p. 11 | p. 2 · p. 7 |
| Nothing left over means every one is covered | p. 12 · p. 17 | p. 8 · p. 11 |
| Squeeze the gap to zero | p. 18 · p. 24 | p. 12 · p. 15 |
| Right angles make independence automatic | p. 25 · p. 32 | p. 16 · p. 20 |

## GATE answer key

- **2026 Q.61 · 4.** $E1(\underline{A11},A12,A13)$; $E2(\underline{A21},A23)$ without the multivalued $A22$; $E2\_A22(\underline{A21,A22})$; $R12(\underline{A11,A21})$ for the many-to-many relationship. Total participation does not let a many-to-many set fold into an entity table, and with no other functional dependency each table is in 3NF. [Official 2026 key](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=2) (Q.61, "4 to 4", checked on 15 December 2026).
- **2024 Q.26 · C.** Every name of *Team* is in *Defender* or *Forward* exactly when $\Pi_{name}(Team)\subseteq\Pi_{name}(Defender)\cup\Pi_{name}(Forward)$, that is, when the difference is empty. A uses $\cap$ (requires both); B and D test the reverse inclusion. [Official 2024 key](https://gate2025.iitr.ac.in/doc/download/2024/DAFinalAnswerKey.pdf#page=2)
- **2025 Q.59 · 0.** For $n$ equal steps of $[0,1]$, $|f(1)-f(0)|\le\sum_{k=1}^{n}|f(k/n)-f((k-1)/n)|\le n\cdot(1/n)^{2}=1/n$. So $0\le|f(1)-f(0)|\le1/n$ for every $n$, and the sandwich theorem gives $f(1)-f(0)=0$. [Official 2025 key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1)
- **2025 Q.25 · B; D.** Each rotation of the standard basis is an orthonormal basis, so the set is not unique (A false, B true). $(1,0),(1,1)$ are independent but not orthonormal (C false). Dotting $\sum c_iq_i=0$ with $q_j$ gives $c_j=0$ (D true). [Official 2025 key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1)

The 2024 and 2025 keys did not download from this machine on 15 December 2026, so 2024 Q.26, 2025 Q.59 and 2025 Q.25 were verified by direct working. Check them against the linked keys.

## Definition image sheets

[Sheet 1](textbook-designs/cues-1.png) · [Sheet 2](textbook-designs/cues-2.png) · [Sheet 3](textbook-designs/cues-3.png) · [Sheet 4](textbook-designs/cues-4.png) · [Sheet 5](textbook-designs/cues-5.png) · [Sheet 6](textbook-designs/cues-6.png) · [Sheet 7](textbook-designs/cues-7.png)

## Editions

- [Single-column textbook](day1_textbook.pdf) (33 pages)
- [Two-column textbook](day1_textbook_adapt.pdf) (20 pages)
- [Sources and illustration provenance](task.md)
