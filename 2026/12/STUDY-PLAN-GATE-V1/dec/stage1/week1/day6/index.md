# Week 1 · Day 6

Day 6 completes the third round with the four disciplines deferred on [Day 5](../day5/index.md). A* tracks the best known route to each state. The two mathematics questions distinguish the properties of a fixed subspace or matrix from the effects of an offset. The Python question separates a list object's identity from its changing contents.

| Reading | Official paper | Textbook concept pages, PDF / printed | Related exercises |
| --- | --- | --- | --- |
| [A* search and the frontier](astar.md) | 2025 Q.44, p. 24 | Russell & Norvig §§3.3.1–3.3.3, 3.5.2, pp. 86–88, 98–102 / 73–75, 85–89 | Five original frontier and heuristic drills. AIMA 4e directs exercises to its online materials. |
| [Span, closure, and shifted lines](subspaces.md) | 2024 Q.47, p. 30 | Boyd & Vandenberghe §§2.1.2, 2.2.1, pp. 36–37, 42–43 / 21–22, 27–28. Deisenroth et al. §§2.4.3, 2.8.1, pp. 45, 67 / 39, 61 | Boyd Ex. 2.1, p. 75 / 60. Deisenroth et al. Ex. 2.9, p. 72 / 66. |
| [One matrix, different solution counts](systems.md) | 2024 Q.48, p. 31 | Strang §§2.1, 2.2, 2.5, pp. 47, 57–58, 97 / 36, 46–47, 86. Deisenroth et al. §§2.3.1, 2.6.2, pp. 33, 53 / 27, 47 | Strang Problem Sets 2.1, 2.2, 2.5, pp. 51–55, 62–66, 100–105 / 40–44, 51–55, 89–94. Deisenroth et al. Ex. 2.7, p. 72 / 66. |
| [Tracking a Python default list](python-defaults.md) | 2026 Q.16, p. 11 | Goodrich et al. §§1.2.3, 1.5.1, pp. 29–33, 46–49 / 7–11, 24–27 | §1.12, pp. 73–77 / 51–55. The five mutable-default exercises are original. |

## GATE answer key

- **2025 Q.44 · C.** The queue selects $A:6$, $E:7$, then $B:8$ since the entry for $C$ through $E$ has $g=3$ and $h=6$, so $f=9$. The route through $B$ gives a worse $g=8$ for $C$. The remaining selections are $C$, $D$, $G$. [Official 2025 keys](https://gate2025.iitr.ac.in/question-papers.html)
- **2024 Q.47 · A and C.** A is a span and C is the solution set of a homogeneous system. In B, $(1,2,0)$ belongs but its opposite would require $\alpha^2=-1$. D excludes the origin. [Official 2024 key](https://gate2025.iitr.ac.in/doc/download/2024/DAFinalAnswerKey.pdf#page=2)
- **2024 Q.48 · B and D.** For B, use the diagonal matrix with diagonal $(1,0,0)$, $p=(0,1,0)^T$ and $q=0$. For D, take the first two columns of the identity matrix and choose $p=(1,2,0)^T$, $q=(0,0,1)^T$. The alternatives A and C would require the same matrix to yield different free-variable counts for two consistent systems. [Official 2024 key](https://gate2025.iitr.ac.in/doc/download/2024/DAFinalAnswerKey.pdf#page=2)
- **2026 Q.16 · B.** The first two calls share the default list. The third call supplies its own empty list. The printed lines are `[1]`, `[1, 2]`, `[3]`. [Official 2026 key](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=1)

## Editions

- [Single-column textbook](day6_textbook.pdf)
- [Two-column textbook](day6_textbook_adapt.pdf)
- [Sources and illustration provenance](task.md)
