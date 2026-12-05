# Week 2 · Day 1

**Theme** · Tracing structure

This is the sixth study session and the second half of the third scheduling round. It takes the four rank-3 entries deferred on [Week 1, Day 5](../../week1/day5/index.md). None of the four was assigned in the first five sessions.

## Why these questions are together

- **Artificial Intelligence · 2025 Q.44.** A* keeps the graph fixed while it updates the route and priority of a state.
- **Calculus & Optimization · 2024 Q.47.** A shift preserves a line's direction and can remove the origin. The reading tests whether sets keep the origin and are closed under linear combinations.
- **Linear Algebra · 2024 Q.48.** A new right-hand side changes which outputs a system asks for. The matrix still determines the number of free variables for every attainable output.
- **Programming, Data Structures & Algorithms · 2026 Q.16.** A call can update the contents of the same list or supply a separate list.

In each problem, identify what stays fixed before tracing what changes. The other four disciplines were assigned on Week 1, Day 5.

## Study checklist and page map

| Reading | Official paper | Textbook concept pages, PDF / printed | Related exercises |
| --- | --- | --- | --- |
| [A* search and the frontier](astar.md) | 2025 Q.44, p. 24 | Russell & Norvig §§3.3.1–3.3.3, 3.5.2, pp. 86–88, 98–102 / 73–75, 85–89 | Five original frontier and heuristic drills. AIMA 4e directs exercises to its online materials. |
| [Span, closure, and shifted lines](subspaces.md) | 2024 Q.47, p. 30 | Boyd & Vandenberghe §§2.1.2, 2.2.1, pp. 36–37, 42–43 / 21–22, 27–28. Deisenroth et al. §§2.4.3, 2.8.1, pp. 45, 67 / 39, 61 | Boyd Ex. 2.2 and 2.4, p. 75 / 60. Deisenroth et al. Ex. 2.9, p. 72 / 66. |
| [One matrix, different solution counts](systems.md) | 2024 Q.48, p. 31 | Strang §§2.1, 2.2, 2.5, pp. 47, 57–58, 97 / 36, 46–47, 86. Deisenroth et al. §§2.3.1, 2.6.2, pp. 33, 53 / 27, 47 | Strang Problem Sets 2.1, 2.2, 2.5, pp. 51–55, 62–66, 100–105 / 40–44, 51–55, 89–94, especially §2.2 Problems 1–2 on PDF p. 62. Deisenroth et al. Ex. 2.7, p. 72 / 66. |
| [Tracking a Python default list](python-defaults.md) | 2026 Q.16, p. 11 | Goodrich et al. §§1.2.3, 1.5.1, pp. 29–33, 46–49 / 7–11, 24–27 | §1.12, pp. 73–77 / 51–55. Compare C-1.16, PDF p. 74 / 52, on how function calls affect a list. The five mutable-default exercises in the reading are original. |

## GATE answer key

- **2025 Q.44 · C.** The queue selects $A:6$, $E:7$, then $B:8$ since the entry for $C$ through $E$ has $g=3$ and $h=6$, so $f=9$. The route through $B$ gives a worse $g=8$ for $C$. The remaining selections are $C$, $D$, $G$, which return $S,E,C,D,G$ at cost $9$. [Official 2025 key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=2)
- **2024 Q.47 · A and C.** A is a span and C is the solution set of a homogeneous system. In B, $(1,2,0)$ belongs but its opposite would require $\alpha^2=-1$. D excludes the origin. [Official 2024 key](https://gate2025.iitr.ac.in/doc/download/2024/DAFinalAnswerKey.pdf#page=2)
- **2024 Q.48 · B and D.** For B, use the diagonal matrix with diagonal $(1,0,0)$, $p=(0,1,0)^T$ and $q=0$. For D, take the first two columns of the identity matrix and choose $p=(1,2,0)^T$, $q=(0,0,1)^T$. The alternatives A and C would require the same matrix to yield different free-variable counts for two consistent systems. [Official 2024 key](https://gate2025.iitr.ac.in/doc/download/2024/DAFinalAnswerKey.pdf#page=2)
- **2026 Q.16 · B.** The first two calls share the default list. The third call supplies its own empty list. The printed lines are `[1]`, `[1, 2]`, `[3]`. [Official 2026 key](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=1)

## Definition image sheets

[Sheet 1](assets/term-cues/sheet-01.png) · [Sheet 2](assets/term-cues/sheet-02.png) · [Sheet 3](assets/term-cues/sheet-03.png)

## Editions

- [Single-column textbook](day1_textbook.pdf)
- [Two-column textbook](day1_textbook_adapt.pdf)
- [Sources and illustration provenance](task.md)
