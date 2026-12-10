# Week 2, Day 3 sources and illustration provenance

## Local sources

The index lists printed pagination. All ranges here are one-based PDF pages. Paths are relative to `STUDY-PLAN-GATE-V1/`.

- `PYQ/DA2026.pdf` p. 9 (Q.13). Search problems, search trees, the frontier, best-first search, breadth-first, uniform-cost, depth-first, depth-limited and iterative deepening search, heuristic functions, greedy best-first search and A* supported by `books/artificial_intelligence/Artificial Intelligence A Modern Approach (4th ed.) (Stuart Russell, Peter Norvig) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 84–102 (§§3.3–3.5). The 4th edition prints no exercises, so the four practice items are original drills.
- `PYQ/DA2025.pdf` p. 1 (Q.1). The meaning of analogy, the kinds of relationship and the illustrative examples (Vigilant : Alert, Cattle : Herd) supported by `books/general_aptitude/A Modern App.To Verbal x26 Non Verbal Reasoning (By R.S. Aggarwal) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 22–27, with Exercise 1A on pp. 27–32 and Exercise 1B from p. 33. The same / opposite / different pair test supported by `books/general_aptitude/Word Power Made Easy The Complete Handbook for Building a Superior Vocabulary (Lewis, Norman) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 34–35 (A Test of Verbal Speed). The vocabulary table gives plain-language meanings written for this reading. The two worked analogies and the practice pairs reuse word pairs from the Aggarwal relationship list.
- `PYQ/DA2025.pdf` p. 3 (Q.4). Sample space, events, union, intersection, complement, the empty set, disjoint events, Venn diagrams and the addition law supported by `books/probability_and_statistics/Mathematical Statistics and Data Analysis 3ed (Duxbury Advanced) (John A. Rice) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 19–23 (§§1.2–1.3; the three-traffic-light example is from p. 19), with §1.8 Problems 1, 4 and 5 on pp. 43–44. Practice 2 is adapted from Problem 5. The region-code rule and the 1, 2, 4 circles are original.
- `PYQ/DA2026.pdf` p. 33 (Q.50). Identifiers, aliases and mutable objects supported by `books/programming_data_structures_and_algorithms/Data Structures and Algorithms in Python (Michael T. Goodrich, Roberto Tamassia etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 26–33 (§1.2). Function calls, local scope and functions as first-class objects on pp. 45–49 (§1.5.1). Namespaces, name resolution and first-class objects on pp. 68–69 (§1.10). Exercises §1.12 on pp. 73–76. The book does not define *closure* or *nested function*; the reading gives plain-language definitions built on §1.10. The four practice programs are original tracing drills.
- Official answer keys: [2025](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf) p. 1, [2026](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf) pp. 1–2. The keys were checked for 2025 Q.1 (A), 2025 Q.4 (A), 2026 Q.13 (C) and 2026 Q.50 (B;D). No key appears in either PDF.

Each reading teaches every idea its four problems need.

## Illustration sources

Day 3 was remade on 10 December 2026 after the Day 2 review: every printed figure is a redraw (no official or textbook crop), worked examples became numbered check questions with a Check answers block before each Practice, every cue has a check question, concepts with more than one form have one cue per form, short derivations sit in Just look boxes, and the exam analogy line is in an expression box.

All generated images come from GPT Image through Codex (`codex exec`, one job per sheet). The prompts are in [textbook-designs/prompts.md](textbook-designs/prompts.md) and the `textbook-designs/p_*.txt` files. No generated image contains text; every label was added afterwards by `make_assets.py` or typeset by XeLaTeX.

| Embedded image | Source | Verification |
| --- | --- | --- |
| [GATE Q.4 figure](assets/exam-q4.png) | TikZ redraw in the Day 3 palette, `assets/exam-q4.tikz.tex`; coordinates measured on a 300 dpi render of `PYQ/DA2025.pdf` p. 3 | Rectangle (plum), triangle (forest) and ellipse (coral) with the same corners, apex, centre and radii as the paper; the rectangle bottom and triangle base on one line; labels 1, 2, 3, 4, P, Q and R in the printed places. Compared with the check crop `textbook-designs/check-official-q4.png`, which is not printed. |
| [Search tree setup](assets/setup-tree.png) | TikZ, `assets/setup-tree.tikz.tex` | Same tree as the answer figure: S; A, B; C, D, E, G; goal G; no order numbers. |
| [Region-code setup](assets/setup-codes.png) | TikZ, `assets/setup-codes.tikz.tex` | Same circles 1, 2, 4 as `worked-codes`; letters a–h in the eight regions match the check answers (e = 1 and 4 only, f = 2 and 4 only, c = 1 and 2 only, d = 4 only, h = outside). |
| [Three search orders](assets/worked-orders.png) (answer to Checks 20–24) | TikZ redraw, `assets/worked-orders.tikz.tex` (two-column: `worked-orders-narrow.tikz.tex`) | Numbers on the nodes match the table: BFS S, A, B, C, D, E, G; DFS S, A, C, D, B, E, G; depth-limited ℓ = 1 stops at S, A, B. |
| [Commuter regions](assets/worked-commuter.png) (answer to Check 12) | TikZ redraw, `assets/worked-commuter.tikz.tex` | Each of the eight outcomes is in the region that the text lists. |
| [Region codes](assets/worked-codes.png) (answer to Checks 15–18) | TikZ redraw, `assets/worked-codes.tikz.tex` | Circles 1, 2, 4; every region shows the sum of its circles, 0 to 7, and matches the table. |
| [Two tallies](assets/worked-tallies.png) (answer to Checks 12–14) | TikZ redraw, `assets/worked-tallies.tikz.tex` (two-column: `worked-tallies-narrow.tikz.tex`) | `a` → add (1st) → call 1 → `['x', 'z']`; `b` → add (2nd) → call 2 → `['y']`. |
| [Frontier grid](assets/teach-frontier.jpg) | `teach-B.png`, bottom right | Plum centre block, green ring, cream outside. Legend (expanded / frontier / not reached) added. |
| [Uninformed and informed fork](assets/teach-informed.jpg) | `teach-A.png`, top left and top right, joined at equal height | Left: plain fork and cloud, no signs. Right: signposts of three heights, figure on the shortest-post path to the flag. Headings added. |
| [Analogy bridge](assets/teach-bridge.jpg) | `teach-A.png`, bottom left | Same arch on both pairs; dashed coral card for the missing word. Labels abandon, desert, assist, ? added. |
| [Same strength or higher degree](assets/teach-strength.jpg) | `teach-A.png`, bottom right | Two equal flames; small flame and large blaze with a rising arrow. Labels added. |
| [Point inside all three shapes](assets/teach-inside.jpg) | `teach-B.png`, top left | Token in the part that is inside the rectangle, the triangle and the ellipse. |
| [Workshop and two robots](assets/teach-factory.jpg) | `teach-B.png`, top right | Two robots, each with its own empty basket. Labels `make_tally()`, `a`, `b` added. |
| [Robot a fills its own basket](assets/teach-own-basket.jpg) | `teach-B.png`, bottom left | Left basket gets a ball; right basket stays empty. Labels added. |
| 50 definition cues in `assets/term-cues/` | `cues-1.png` to `cues-7.png` | Each cell checked against its prompt. Term labels added by `make_assets.py`. |

Cue cells, in reading order (row by row, left to right):

| Sheet | Prompt | Cells |
| --- | --- | --- |
| `cues-1.png` (3×3) | `p_cues-1.txt` | 1 unused (see below), 2 state, 3 search tree, 4 frontier, 5 uninformed search, 6 heuristic function, 7 informed search, 8 breadth-first search, 9 FIFO queue |
| `cues-2.png` (3×3) | `p_cues-2.txt` | 1 depth-first search, 2 stack, 3 depth-limited search, 4 A* search, 5 analogy, 6 synonym, 7 antonym, 8 word and intensity, 9 distractor |
| `cues-3.png` (3×3) | `p_cues-3.txt` | 1 sample space, 2 event, 3 union, 4 intersection, 5 complement, 6 empty set, 7 disjoint, 8 Venn diagram, 9 region |
| `cues-4.png` (3×3) | `p_cues-4.txt` | 1 alias, 2 mutable, 3 namespace, 4 local scope, 5 name resolution, 6 first-class object, 7 nested function, 8 closure, 9 blank by design |
| `cues-5.png` (single) | `p_cues-5.txt` | whole image: path cost |
| `cues-6.png` (3×3) | `p_cues-6.txt` | 1 best-first search, 2 uniform-cost search, 3 greedy best-first search, 4 limit above the goal, 5 limit reaches the goal, 6 branching factor, 7 sound-alike distractor, 8 relation distractor, 9 subset |
| `cues-7.png` (3×3) | `p_cues-7.txt` | 1 probability, 2 regions of two shapes, 3 regions of three shapes, 4 list made in each call, 5 one shared list, 6 order of growth, 7 unused (balance scale), 8–9 blank by design |

Notes on the sheets:

- `cues-1.png` cell 1 (path cost) did not show a sum of step costs clearly. `cues-5.png` regenerates it as one image, and cell 1 is unused.
- `cues-4.png` cell 9 is empty cream by design.
- `teach-uninformed.jpg` and `teach-informed-right.jpg` in `assets/` are intermediate crops; only the joined `teach-informed.jpg` is printed.
- [Cover](textbook-designs/cover.png), [single-column reference](textbook-designs/interior-single.png) and [two-column reference](textbook-designs/interior-two-column.png) set the palette and layout. `cover.jpg` is made from `cover.png` by the builder.

## Rebuild the editions

From this folder:

1. `python make_assets.py` crops the sheets, adds labels and compiles the TikZ diagrams (needs Pillow, PyMuPDF and XeLaTeX). Delete any `assets/*-narrow.png` it leaves; the two-column edition uses the `-narrow.pdf` files.
2. `python build_textbooks.py` writes `day3_textbook.pdf` and `day3_textbook_adapt.pdf` with XeLaTeX (Libertinus Serif and Math, Fira Sans and Fira Mono). It stops if a line is more than 1 pt too wide or if a reading does not have exactly four practice problems.
