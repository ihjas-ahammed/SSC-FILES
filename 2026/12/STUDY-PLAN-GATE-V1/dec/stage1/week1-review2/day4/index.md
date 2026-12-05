# Week 1 — Day 4

**Theme** · Following rules through sequences, conditions, and state changes

**Selected set** · The four disciplines remaining after Day 3 in the second round.

## Why these questions are together

- **Calculus & Optimization · 2024 Q.4** separates a displayed sequence into geometric streams and tracks the contribution of each to the total.
- **General Aptitude · 2024 Q.29** evaluates compound conditions and checks every possible truth assignment.
- **Programming, Data Structures & Algorithms · 2025 Q.47** follows membership tests and set updates in execution order.
- **Artificial Intelligence · 2024 Q.44** compares two frontier selection rules and tracks when search reaches a goal.

The questions share a practical method. Write down what the rule operates on, apply it one step at a time, and check what determines the result. Day 4 completes the round with Day 3’s four disciplines. General Aptitude uses rank 3 because its rank-2 entry, 2024 Q.3, was already used under Probability & Statistics on Day 2. The other three use rank 2. [Day 2 index](../day2/index.md) · [Day 3 index](../day3/index.md)

## Study checklist and page map

| Discipline | Exam page | Concepts and prerequisites | Practice pages and selected items |
| --- | --- | --- | --- |
| Calculus & Optimization | 2024 Q.4, PDF p. 3 | Thomas, §§2.2 and 2.6, PDF pp. 67–68, 102–104 (printed pp. 48–49, 83–85), the sum law and limits at infinity. §10.2, PDF pp. 595–601 (printed pp. 576–582), partial sums, geometric series, Example 2 and Example 4 on p. 598, and the sum rule on p. 600. Rosen and Grossman, §2.4, PDF pp. 77–79, 82–84 (printed pp. 68–70, 73–75), finite geometric sums and reindexing. | Thomas Exercises 10.2, PDF pp. 602–604 (printed pp. 583–585), especially 15–30 on p. 602. Rosen and Grossman §2.4, Exercise 31 on PDF p. 83 (printed p. 74). The two-stream drill is original. |
| General Aptitude | 2024 Q.29, PDF p. 18 | Rosen and Grossman, §§1.1 and 1.3, PDF pp. 10–16 and 20–23 (printed pp. 1–7 and 11–14), propositions, the false case of a conditional, truth tables, and tests for a tautology. | §1.1, Exercise 33, PDF pp. 14–15 (printed pp. 5–6). §1.3, Exercises 9 and 11, PDF pp. 21–22 (printed pp. 12–13). |
| Programming, Data Structures & Algorithms | 2025 Q.47, PDF p. 26 | Goodrich et al., §§1.2–1.4 and §1.9.3, PDF pp. 26–27, 32–33, 37–42, 66–67 (printed pp. 4–5, 10–11, 15–20, 44–45). Set operators are on p. 37, control flow on pp. 40–42, and packing and unpacking on pp. 66–67. Rosen and Grossman, §2.2, PDF pp. 62–63 (printed pp. 53–54), set difference and union. | Goodrich et al., §1.12, PDF pp. 73–77 (printed pp. 51–55), with repetition practice in C-1.21 on p. 74. The Python trace drills are original. The basic set drill follows Rosen and Grossman §2.2 Exercise 3 on PDF p. 63. |
| Artificial Intelligence | 2024 Q.44, PDF p. 28 | Russell and Norvig, §§3.1 and 3.3, PDF pp. 78–79, 84–88 (printed pp. 65–66, 71–75), states, nodes, the frontier, and redundant paths. §§3.4.1, 3.4.3 and 3.4.6, PDF pp. 89–93, 97 (printed pp. 76–80, 84), BFS, DFS, and goal-test timing. | The supplied edition has no printed chapter exercise set. The note gives four original trace exercises. |

The supplied Rosen volume is Grossman’s student solutions guide. [Exact source files and figure provenance](task.md)

## Question-by-question study guide

### 1. Calculus & Optimization · GATE DA 2024 Q.4

**B, $7/2$.** The leading $2$ is separate. The two streams start at $1/2$ and $1/3$, with common ratios $1/2$ and $1/3$. They sum to $1$ and $1/2$, respectively. [Read Recognising geometric series](thomas_calculus_ch2_2024_q4.md)

### 2. General Aptitude · GATE DA 2024 Q.29

**B, C and D.** Option A fails at $x=F,y=T$. For the others, the only row with a true outer hypothesis makes the inner conditional true. The other rows have a false outer hypothesis. [Read Implication and tautologies](discrete_mathematics_and_its_applications_ch1_2024_q29.md)

### 3. Programming, Data Structures & Algorithms · GATE DA 2025 Q.47

**B, only B.** After the first full iteration, $A$ contains “other” and “this”, $B$ contains “this” and “that”, and $C$ contains “that” and “other”. The next difference assignment leaves $A$ with “other”, $B$ with “this”, and $C$ with “that”. The second conditional then fails and the loop ends. [Read Tracing Python sets and loops](data_structures_and_algorithms_in_python_ch1_2025_q47.md)

### 4. Artificial Intelligence · GATE DA 2024 Q.44

**C, both expand the same number of states.** With the specified ascending ordering and a goal test when selecting from the frontier, both expand the distinct states 1 through 5 before selecting 6. The standard queue and stack traces also visit them in order for this successor rule if the stack takes the smaller successor first and repeated states are skipped. The book also presents a BFS variant that tests for a goal on generation. Keep goal-test timing consistent when comparing counts. [Read Breadth-first and depth-first search](artificial_intelligence_a_modern_approach_ch3_2024_q44.md)

[GATE 2024 final answer key](https://gate2024.iisc.ac.in/wp-content/uploads/2024/DAFinalAnswerKey.pdf) · [GATE 2025 DA answer key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=2)

## Textbook editions

- [Single-column PDF](day4_textbook.pdf)
- [Two-column PDF](day4_textbook_adapt.pdf)
- [Cover art](textbook-designs/cover.jpg) · [Single-column design](textbook-designs/interior-single.png) · [Two-column design](textbook-designs/interior-two-column.png) · [Figure sheet](textbook-designs/figure-sheet.png)
