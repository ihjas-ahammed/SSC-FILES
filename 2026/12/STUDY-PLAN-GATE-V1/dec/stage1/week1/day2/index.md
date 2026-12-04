# Week 1 — Day 2

**Theme:** Rules and patterns in ordered choices

**Selected set:** Stage 1 rank 1 in the four disciplines left after Day 1.

## Why these questions are together

- **Artificial Intelligence · 2024 Q.23.** Check which rule preserves an upper bound on estimated search cost.
- **General Aptitude · 2024 Q.1.** Preserve a direction of increasing intensity in a word analogy.
- **Probability & Statistics · 2024 Q.3.** Filter digit sets by a divisibility rule, then count the orders of each set.
- **Programming, Data Structures & Algorithms · 2025 Q.23.** Distinguish appending one object from adding the elements of an ordered list.

All four involve preserving a rule while combining or ordering inputs. Day 2 completes the first rank alongside Day 1’s Calculus, Linear Algebra, Database Management & Warehousing, and Machine Learning. The Stage 1 list also classifies 2024 Q.3 under General Aptitude rank 2. Its use here consumes the exact exam question for later schedules.

## Study checklist and page map

| Discipline | Exam page | Main textbook concept | Practice and supporting reading |
| --- | --- | --- | --- |
| Artificial Intelligence | 2024 Q.23, PDF p. 15 | Russell & Norvig, §3.5.2, PDF pp. 98–102 (printed 85–89). §3.6, PDF pp. 110–117 (printed 97–104), especially sliding-tile bounds and pointwise maximum. | The supplied edition has no printed exercise set. The note has original drills on admissibility and bounds. |
| General Aptitude | 2024 Q.1, PDF p. 1 | Aggarwal, Ch. 1, PDF pp. 26–27 (printed 5–6), Word and Intensity, Word and Synonym, and the analogous-pair examples. PDF pp. 22–25 (printed 1–4) give broader context. | Aggarwal, Exercise 1B, item 20 on PDF p. 34 (printed 13). Lewis, A Test of Verbal Speed, Part 1, PDF pp. 34–35. |
| Probability & Statistics | 2024 Q.3, PDF p. 3 | Ross, §§1.2–1.3, PDF pp. 18–20, the counting principle and permutations. Khattar, divisibility by 3, PDF p. 24 (printed 1.5). | Ross, Ch. 1 Problems, PDF p. 31, items 1, 3, and 8(a). Khattar, Number exercises, PDF pp. 26–36, with a related digit-sum item on PDF p. 34 (printed 1.15). |
| Programming, Data Structures & Algorithms | 2025 Q.23, PDF p. 15 | Goodrich et al., §1.2.3, PDF pp. 29–33 (printed 7–11), list definition and mutability. PDF p. 47 (printed 25) covers aliases. §5.4 PDF pp. 226 and 229 (printed 204 and 207) covers method signatures and extension. | §1.12 Exercises, PDF pp. 73–76 (printed 51–54), especially C-1.13 on PDF p. 74 (printed 52). The method comparison drills are original. |

The Ross electronic pages and Lewis test pages are cited by PDF page. The full file paths and extraction ranges are in [the source map](task.md).

The answers were checked against the official keys. [GATE 2024 final key](https://gate2024.iisc.ac.in/wp-content/uploads/2024/DAFinalAnswerKey.pdf) · [GATE 2025 DA key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf)

## Question-by-question study guide

### 1. Artificial Intelligence · GATE DA 2024 Q.23

[Read Admissible heuristics](artificial_intelligence_a_modern_approach_ch3_2024_q23.md). Review $f=g+h$, admissibility, and the pointwise maximum. The answer is **D** under the usual convention of nonnegative cost estimates. The absolute difference of two nonnegative values is at most their maximum. Allowing negative estimates with only an upper bound would change the conclusion.

### 2. General Aptitude · GATE DA 2024 Q.1

[Read Word intensity and analogy](verbal_and_non_verbal_reasoning_ch1_2024_q1.md). Compare degree of intensity with ordinary synonymy, then try the timed classification drill. The GATE option is **D, vain**. Treat the wording as an exam analogy rather than a general dictionary scale for *silly*, *vain*, and *daft*.

### 3. Probability & Statistics · GATE DA 2024 Q.3

[Read Counting without repetition](a_first_course_in_probability_ch1_2024_q3.md). Group the counting problem by allowed digit sets, then permute each set. The answer is **B, 48**. The full digit sum is 21, so omitting 3 or 6 gives the two eligible sets. Each has $4!=24$ orders.

### 4. Programming, Data Structures & Algorithms · GATE DA 2025 Q.23

[Read How Python lists grow](data_structures_and_algorithms_in_python_ch1_2025_q23.md). Check the effects of appending, extending, and inserting. The answer is **A, `A.extend(B)`**.

## Figures

The four original teaching diagrams show a weighted path, a word-intensity ladder, three ordered slots, and an extension of an existing list. Both PDFs use the Day 2 cover and the same four readings.

## Background reading added after the first build

| Question | Foundation | Source pages |
| --- | --- | --- |
| Artificial Intelligence | States, paths, frontier, node expansion, best-first selection, A* execution, and Manhattan distance | Russell & Norvig, §§3.1.1, 3.3 and 3.5.2, PDF pp. 78, 84–87, 98–99 (printed pp. 65, 71–74, 85–86). Sliding-tile bounds, PDF pp. 110–111 (printed pp. 97–98). |
| General Aptitude | What an analogy compares and how to read its notation. Brief glosses clarify the exam vocabulary. | Aggarwal, PDF pp. 26–27 (printed pp. 5–6), plus short context glosses for the GATE wording. |
| Probability & Statistics | Digits, place value, divisibility, and factorial notation | Khattar, PDF pp. 20, 24 (printed pp. 1.1, 1.5). Ross, PDF pp. 18–20. |
| Programming | Assignment, aliases, list literals, method calls, iterables, and loop execution | Goodrich et al., PDF pp. 26–27, 31, 44, 47, 61, 226, 229 (printed pp. 4–5, 9, 22, 25, 39, 204, 207). |

## Textbook editions

- [Single-column PDF](day2_textbook.pdf)
- [Two-column PDF](day2_textbook_adapt.pdf)
- [Cover](textbook-designs/cover.png) · [Single-column design](textbook-designs/interior-single.png) · [Two-column design](textbook-designs/interior-two-column.png) · [Figure sheet](textbook-designs/figure-sheet.png)
