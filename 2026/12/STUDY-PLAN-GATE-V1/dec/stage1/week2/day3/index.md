# Week 2 · Day 3

**Theme** · Where each thing belongs

This is the eighth study session and the second half of the fourth scheduling round. Every question sorts things into groups by one test: a search algorithm belongs to a group by the rule that chooses its next node, a word pair by the sentence that links it, a point in a figure by the shapes that hold it, and a list by the function call that made it.

## Why these questions are together

- **Artificial Intelligence · 2026 Q.13.** A search is informed only if its rule for the next node uses an estimate $h(n)$ of the cost to the goal. The depth, the order of arrival and the path cost $g(n)$ do not count.
- **General Aptitude · 2025 Q.1.** A word pair belongs to a kind of relationship: synonym, antonym or word and intensity. The sentence that links the first pair also selects the option.
- **Probability & Statistics · 2025 Q.4.** A region of a figure belongs to the set of shapes that contain it. With the numbers 1, 2 and 3, the label of a region is the sum of the numbers of those shapes.
- **Programming, Data Structures & Algorithms · 2026 Q.50.** A list belongs to the call of `outer` that made it. Each call runs `x = []` again, so `f1` and `f2` keep separate lists.

Day 2 took Calculus & Optimization, Linear Algebra, Machine Learning and Database Management for the first half of round 4. Day 3 takes the other four disciplines and completes the round. AI takes its #4 candidate (2026 Q.13) and PDSA its #4 candidate (2026 Q.50). General Aptitude #4 was used, so GA takes #5 (2025 Q.1). Probability & Statistics #4 (2024 Q.58) and #5 (2024 Q.65) were taught as Machine Learning on Week 1, Days 1 and 5, so P&S takes #6 (2025 Q.4).

## Study checklist and page map

| Reading | Official paper | Textbook concept pages, PDF / printed | Related exercises |
| --- | --- | --- | --- |
| [What a search knows about the goal](uninformed-search.md) | 2026 Q.13, p. 9 | Russell & Norvig, *AIMA* 4e, §§3.3–3.5, pp. 84–102 / 71–89 (search tree, frontier, best-first search, BFS, UCS, DFS, depth-limited and iterative deepening, heuristic function, greedy best-first, A*) | *AIMA* 4e prints no end-of-chapter exercises (they are online only). The four practice items are original drills on these pages. |
| [Find the relation, then match it](word-analogies.md) | 2025 Q.1, p. 1 | Aggarwal, *A Modern Approach to Verbal & Non-Verbal Reasoning*, Ch. 1 Analogy, pp. 22–27 / 1–6 (kinds of relationship, illustrative examples). Lewis, *Word Power Made Easy*, A Test of Verbal Speed, pp. 34–35 (same / opposite / different word pairs) | Aggarwal Exercise 1A, pp. 27–32 / 6–11, and Exercise 1B from p. 33 / 12. Practice 4 follows the format of the Lewis test. |
| [Name each region by the shapes that hold it](venn-regions.md) | 2025 Q.4, p. 3 | Rice, *Mathematical Statistics and Data Analysis* 3e, §§1.2–1.3, pp. 19–23 / 2–6 (sample space, events, union, intersection, complement, empty set, disjoint events, Venn diagrams, addition law) | Rice §1.8 Problems 1, 4 and 5, pp. 43–44 / 26–27. Practice 2 is adapted from Problem 5. |
| [Each call of outer makes its own list](closures.md) | 2026 Q.50, p. 33 | Goodrich, Tamassia & Goldwasser, *Data Structures and Algorithms in Python*, §1.2, pp. 26–33 / 4–11 (identifiers, aliases, mutable objects); §1.5.1, pp. 45–49 / 23–27 (calls, local scope, functions as first-class objects); §1.10, pp. 68–69 / 46–47 (namespaces, name resolution, first-class objects) | Goodrich §1.12 Exercises, pp. 73–76 / 51–54. The book does not define *closure*; the reading gives a plain-language definition. The four practice items are original tracing drills. |

Each reading ends with exactly four practice problems. Before them, a **Check answers** block answers the numbered check questions of the reading (AI 28, General Aptitude 13, Probability & Statistics 19, PDSA 16). The checks replace the solved worked examples; none of them answers the GATE question.

## GATE answer key

- **2026 Q.13 · C.** A* chooses the node with the smallest $f(n)=g(n)+h(n)$, and $h(n)$ estimates the cost to the goal, so A* is informed. BFS (FIFO queue), DFS (stack) and depth-limited search (stack with a depth limit) use no estimate and are uninformed. [Official 2026 key](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=1)
- **2025 Q.1 · A.** Bravery means almost the same as courage, so the pair is a synonym pair. Longing means almost the same as yearning. Yelling and Yawning start like Yearning but have other meanings, and Glaring is not related. [Official 2025 key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1)
- **2025 Q.4 · A.** The printed labels fix the rule: region 4 is inside the rectangle and the ellipse only, and $1+3=4$, so a label is the sum of the numbers of its shapes. $P$ is inside all three shapes: $1+2+3=6$. $Q$ is inside the triangle and the ellipse, to the right of the rectangle: $2+3=5$. $R$ is inside the rectangle and the triangle, above the ellipse: $1+2=3$. [Official 2025 key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1)
- **2026 Q.50 · B and D.** Each call of `outer` runs `x = []`, so `f1` and `f2` have different lists (A is false). Line P prints `[10]` and Line Q prints `[10, 20]` (B is true). Line R uses the list of `f2` and prints `[30]` (C is false). Line S prints `[10, 20, 40]` (D is true). [Official 2026 key](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=2)

## Definition image sheets

[Sheet 1](textbook-designs/cues-1.png) · [Sheet 2](textbook-designs/cues-2.png) · [Sheet 3](textbook-designs/cues-3.png) · [Sheet 4](textbook-designs/cues-4.png) · [Sheet 5](textbook-designs/cues-5.png) · [Sheet 6](textbook-designs/cues-6.png) · [Sheet 7](textbook-designs/cues-7.png)

## Editions

- [Single-column textbook](day3_textbook.pdf)
- [Two-column textbook](day3_textbook_adapt.pdf)
- [Sources and illustration provenance](task.md)
