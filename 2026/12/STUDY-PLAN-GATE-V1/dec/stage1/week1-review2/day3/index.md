# Week 1 — Day 3

**Theme** · Classification by distance and by label counts

**Selected set** · Four Stage 1 rank-2 questions, with no repeats from Days 1–2.

## Why these questions are together

- **Linear Algebra · 2025 Q.55** compares squared distances to two class means.
- **Database Management & Warehousing · 2024 Q.63** ranks individual points by the same distance and counts the labels of nearby points.
- **Machine Learning · 2024 Q.62** counts labels within groups defined by an attribute and measures how much the grouping reduces uncertainty.
- **Probability & Statistics · 2024 Q.7** turns counts of equally likely outcomes into probabilities. The information-gain reading uses the same count-over-total reasoning for uniformly sampled table rows.

The two distance questions show what changes when a classifier compares class representatives or individual examples. The two counting questions connect a proportion to the set it is computed over.

Four disciplines remain for the second half of the round. AI 2024 Q.44 compares breadth-first and depth-first expansion. Calculus 2024 Q.4 sums two interleaved geometric series. Programming 2025 Q.47 traces set operations inside a loop. General Aptitude 2024 Q.29 checks tautologies. It is the next eligible General Aptitude entry because Day 2 used its rank-2 question, 2024 Q.3, under Probability & Statistics.

## Study checklist and page map

| Discipline | Exam page | Concepts and prerequisites | Practice pages and selected items |
| --- | --- | --- | --- |
| Probability & Statistics | 2024 Q.7, PDF p. 5 | Ross, §§1.2–1.4, PDF pp. 18–23, counting, permutations and combinations. Rice, §§1.2–1.3 and §1.6, PDF pp. 19–23, 40 (printed pp. 2–6, 23), sample space, equal likelihood and independence. | Ross, Ch. 1 Problems 2 and 21, PDF pp. 31–32. Rice, §1.8 Problem 1, PDF p. 43 (printed p. 26). Includes an original drill with unequal outcome probabilities. |
| Linear Algebra | 2025 Q.55, PDF p. 29 | Strang, §§1.1–1.2, PDF pp. 13–14, 22–24, 26–29 (printed pp. 2–3, 11–13, 15–18), vector coordinates, dot products and norm expansion. Bishop, Ch. 4, PDF p. 197 (printed p. 180), affine scores in classification. | Strang, Problem Set 1.2, PDF pp. 30–32 (printed pp. 19–21), especially 1–2 and 19–20 on PDF pp. 30–31. Includes original equal-distance drills. |
| Database Management & Warehousing | 2024 Q.63, PDF p. 40 | Han et al., §2.4.4, PDF pp. 94–96 (printed pp. 72–74), Eq. (2.16) and Example 2.19 for Euclidean distance. Bishop, §2.5.2, PDF pp. 142–144 (printed pp. 124–126), Eq. (2.256) and Fig. 2.27 for local class counts and voting. | Han et al., §2.6, PDF pp. 101–103 (printed pp. 79–81), especially 2.6(a) and the Euclidean part of 2.8(a) on p. 103. Bishop 2.61, PDF p. 154 (printed p. 136), covers density estimation. Original drills cover classification and ties. |
| Machine Learning | 2024 Q.62, PDF p. 39 | Bishop, §1.2, PDF pp. 30–32 (printed pp. 12–14), frequencies and conditioning. §1.6, PDF pp. 66–68 (printed pp. 48–50), Eqs. (1.92)–(1.93) for information and entropy in bits. §1.6.1, PDF p. 75 (printed p. 57), Eq. (1.121) for entropy reduction. | Bishop, Ch. 1 Exercises, PDF pp. 76–84 (printed pp. 58–66), especially 1.39 on PDF p. 83 (printed p. 65). Original exercises extend the calculation to weighted decision-tree splits. |

The Ross e-text has no stable printed pagination on the cited pages. The supplied Mitchell PDF has blank or damaged streams in Ch. 3. Day 3 uses Bishop for the entropy identities and an original decision-tree example. [Exact files and extraction ranges](task.md)

## Question-by-question study guide

### 1. Probability & Statistics · GATE DA 2024 Q.7

The official answer is **A, $3/8$**. Under the intended independent-birth model, there are eight equally likely ordered outcomes and three choices for the position of the boy. Independence is the modelling assumption used to multiply the single-birth probabilities. [Read Counting equally likely outcomes](a_first_course_in_probability_ch1_2024_q7.md)

### 2. Linear Algebra · GATE DA 2025 Q.55

The official key accepts **B and C**. Expanding gives $w=2(\mu_{green}-\mu_{red})$ and $b=\lVert\mu_{red}\rVert^2-\lVert\mu_{green}\rVert^2$. The key uses the classification convention for a linear score. In strict linear algebra, the score is affine and is linear precisely when $b=0$. [Read Squared distance to class means](introduction_to_linear_algebra_ch1_2025_q55.md)

### 3. Database Management & Warehousing · GATE DA 2024 Q.63

The official answer is **5**. The exam figure places the query at $(2,1)$ and a circle at $(1,1)$. The ordered squared distances from the diamond are $1,2,2,4,5$. The first three points contain two circles and one square. All five contain two circles and three squares. [Read Nearest neighbours and majority votes](data_mining_concepts_and_techniques_ch2_2024_q63.md)

### 4. Machine Learning · GATE DA 2024 Q.62

The official accepted range is **0.12–0.13**. In Green/Blue order the full totals are $(4,6)$, with pitch groups $(3,2)$ and $(1,4)$. The gain is $H(0.4,0.6)-[H(0.6,0.4)+H(0.2,0.8)]/2=0.124511\ldots$ bits, which rounds to **0.12**. [Read Information gain from a split](pattern_recognition_and_machine_learning_ch1_2024_q62.md)

The answers were checked against the published marking keys. [GATE 2024 final key](https://gate2024.iisc.ac.in/wp-content/uploads/2024/DAFinalAnswerKey.pdf) · [GATE 2025 key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=2)

## Figures and editions

The Q.63 plot is a GPT Image redraw checked against the official paper. It preserves the unit grid, numbered ticks, two circles, three squares, the hollow query diamond, and all six coordinate labels. The split and neighbour-ring figures are checked crops of the generated sheet. The outcome tree and equal-distance plot are redrawn from the design sheet to match the teaching examples and labels.

- [Single-column textbook](day3_textbook.pdf)
- [Two-column textbook](day3_textbook_adapt.pdf)
- [Cover art](textbook-designs/cover.jpg) · [Single-column design](textbook-designs/interior-single.png) · [Two-column design](textbook-designs/interior-two-column.png) · [Figure sheet](textbook-designs/figure-sheet.png)
