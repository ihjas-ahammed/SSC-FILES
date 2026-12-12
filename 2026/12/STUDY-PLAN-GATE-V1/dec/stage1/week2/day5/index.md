# Week 2 · Day 5 — Compare and choose

[Single-column textbook](day5_textbook.pdf) · [Two-column textbook](day5_textbook_adapt.pdf) · [Sources and rebuild instructions](task.md)

## Why these four questions belong together

A comparison has a different job in each reading. A player keeps a guarantee, a clustering algorithm keeps the nearest pair, a classifier chooses a label, and a loop decides whether a stretch can continue. In each case, first identify what the numbers measure. Then decide what to keep.

This is session 10, the second half of round 5. [Day 4](../day4/index.md) took calculus, linear algebra, aptitude and machine learning. These are the four remaining slots from the [Stage 1 plan](../../../stage1.md), checked against the nine earlier day indexes. None of these four paper and question combinations has been taught before.

| Stage 1 slot | Paper and PDF page | Course for the syllabus tally | Reading |
| --- | --- | --- | --- |
| AI #5 | 2024 Q.25, p. 16 | Artificial Intelligence | [Which branch can you skip?](pruning.md) |
| Database Management & Warehousing #5 | 2026 Q.36, p. 22 | Machine Learning | [Which points meet first?](first-merge.md) |
| Probability & Statistics #8 | 2025 Q.35, p. 18 | Machine Learning | [How often is this choice wrong?](bayes-error.md) |
| Programming, Data Structures & Algorithms #5 | 2024 Q.39, p. 24 | Programming, Data Structures & Algorithms | [What survives a drop?](runs.md) |

The probability list passes over #4 and #5 (2024 Q.58 and Q.65, already used in Week 1), #6 (2025 Q.4, Week 2 Day 3) and #7 (2025 Q.31, Week 2 Day 4). Its next entry, 2025 Q.35, also occurs under machine learning. Count it once. The two machine learning questions test hierarchical clustering and classification respectively.

## Study checklist and page map

Each pair of page ranges gives **PDF pages / printed pages**. The four readings each have nine checks and four problems. Check numbers restart at 1 with each reading. The orange bar counts all 36 checks. Each topic’s key follows the next topic, with the last key after practice.

| Reading | Study pages | Practice and related exercises |
| --- | --- | --- |
| Game trees | Russell & Norvig, *Artificial Intelligence: A Modern Approach*, 4e, §§5.1.1–5.2.1, 160–163 / 147–150. Figures 5.2–5.3 give the minimax rule. §5.2.3, 165–168 / 152–155 covers the two bounds, the partial tree in Fig. 5.5, the cutoff tests in Fig. 5.7 and move ordering. | This edition has no printed exercise set for the section. Four original problems vary the leaf scores, the inherited bounds, equality and visit order. |
| First merge | Han, Kamber & Pei, *Data Mining*, 3e, §1.4.4, 41–42 / 19–20, Example 1.9. §2.4.4, 94–96 / 72–74, Eqs. (2.17)–(2.18) and Example 2.19. §10.3.1, 478–479 / 459–460, Example 10.3 and Figs. 10.6–10.7 explain bottom-up merging. | §1.9, 56–57 / 34–35, Ex. 1.3 on grouping. §2.6, 101–103 / 79–81. Problems 1 and 2 adapt Ex. 2.6(b) and the Manhattan part of 2.8(a) on 103 / 81. Problems 3–4 are original. |
| Conditional error | Rice, *Mathematical Statistics and Data Analysis*, 3e, §§1.5–1.5.2, 33–39 / 16–22, especially total probability and Bayes’ rule on 35–37 / 18–20. Bishop, *Pattern Recognition and Machine Learning*, §§1.2 and 1.2.3, 30–35 / 12–17 and 39–41 / 21–23, Eqs. (1.12)–(1.13). §1.5.1, 57–58 / 39–40, Eqs. (1.77)–(1.79), separates the local choice from total error. | Rice §1.8, 43–51 / 26–34. Problems 59 and 61 on 49 / 32 ask about an unknown source. Practice 2 adapts 61. Bishop Ex. 1.3 on 76 / 58 and 1.21–1.22 on 81 / 63 concern conditioning and the decision criterion. Practices 1, 3 and 4 are original. |
| Loop trace | Cormen et al., *Introduction to Algorithms*, §2.1, 38–43 / 17–22. Fig. 2.2 shows a trace. The pseudocode conventions cover indexing, loop limits and return. Goodrich, Tamassia & Goldwasser, *Data Structures and Algorithms in Python*, §§1.4.1–1.4.2, 40–44 / 18–22, explains tests and index-based loops. The paper uses one-based indexing. | Cormen §2.1, 43–44 / 22–23, Ex. 2.1-1 and 2.1-3. Practice 1 uses the array from 2.1-1 with a different task. The rest are original. Goodrich §1.12, 73–77 / 51–55, R-1.3 and R-1.8–10 on 73 / 51 cover a scan, indices and ranges. |

## GATE answer key for verification

These answers are kept outside both student editions.

- **2024 Q.25 — C.** On the current path MAX’s guarantee increases by taking a maximum, and MIN’s ceiling decreases by taking a minimum. The blanks are highest and lowest.
- **2026 Q.36 — D.** In pair order 12, 13, 14, 23, 24, 34 the distances are $5,12,5,7,4,7$. Only $P2,P4$ attain 4.
- **2025 Q.35 — 0.40.** The two joint scores are $1/4$ and $1/6$. Predict the first class. The second class accounts for $(1/6)/(1/4+1/6)=2/5$ of the matching observations.
- **2024 Q.39 — D.** A drop starts a fresh count at 1. Both rises extend the immediately preceding count. The returned row is $[1,1,2,1,2]$.
