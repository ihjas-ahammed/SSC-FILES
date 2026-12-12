# Day 5 sources and build

Run the following from this directory using Python 3.10 or later with Pillow and PyMuPDF, plus XeLaTeX with the Constantia, Segoe UI and Consolas fonts. The four Markdown readings supply the text and practice tables. The asset step is needed only to recreate the crops or vector diagrams.

~~~powershell
py make_assets.py
py build_textbooks.py
~~~

The builder checks question and key numbering, source topic, order, figure paths and practice counts, and runs XeLaTeX twice per edition. It keeps both TeX sources. To edit the content, change the reading files before rebuilding. The [index](index.md) gives printed page numbers, exercise choices, selection history and the separate exam key.

## Official papers

| Local file | PDF pages | Content verified from the rendered original |
| --- | --- | --- |
| [2024](../../../../PYQ/DA2024.pdf) | 16, 24 | Q.25 has two blanks and four options. Q.39 uses a one-based loop, an inclusive comparison, an update inside the test, and the return outside the loop. |
| [2025](../../../../PYQ/DA2025.pdf) | 18 | Q.35 gives both priors and both likelihoods. The answer is rounded to two decimals. |
| [2026](../../../../PYQ/DA2026.pdf) | 22 | Q.36 gives four triples, including the minus signs in the first and third points, and four possible pairs. |

The paper PDFs contain no diagram for these four questions. All exam text and code is typeset. No paper or book image appears in the student editions.

## Book files

The repository stores short relative-path pointers in the books directory on this checkout. Each target below is relative to this day directory. All ranges are one-based PDF pages.

- `../../../../books/artificial_intelligence/Artificial Intelligence A Modern Approach (4th ed.) (Stuart Russell, Peter Norvig) (z-library.sk, 1lib.sk, z-lib.sk).pdf` — 160–163, 165–168. The target is `../../../../../../../TEXTBOOKS/Artificial Intelligence A Modern Approach (4th ed.) (Stuart Russell, Peter Norvig) (z-library.sk, 1lib.sk, z-lib.sk).pdf`.
- `../../../../books/database_management_and_warehousing/Data Mining (Jiawei Han etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf` — 41–42, 56–57, 94–96, 101–103, 478–479. The target is `../../../../../../../TEXTBOOKS/Data Mining (Jiawei Han etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf`.
- `../../../../books/probability_and_statistics/Mathematical Statistics and Data Analysis 3ed (Duxbury Advanced) (John A. Rice) (z-library.sk, 1lib.sk, z-lib.sk).pdf` — 33–39, 43–51. The target is `../../../../../../../TEXTBOOKS/Mathematical Statistics and Data Analysis 3ed (Duxbury Advanced) (John A. Rice) (z-library.sk, 1lib.sk, z-lib.sk).pdf`.
- `../../../../books/machine_learning/Pattern Recognition and Machine Learning (Christopher M. Bishop) (z-library.sk, 1lib.sk, z-lib.sk)(1).pdf` — 30–35, 39–41, 56–58, 76–84. The target is `../../../../../../../TEXTBOOKS/Pattern Recognition and Machine Learning (Christopher M. Bishop) (z-library.sk, 1lib.sk, z-lib.sk)(1).pdf`.
- `../../../../books/programming_data_structures_and_algorithms/Introduction to Algorithms (Thomas H. Cormen, Charles E. Leiserson etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf` — 38–44. The target is `../../../../../../../TEXTBOOKS/Introduction to Algorithms (Thomas H. Cormen, Charles E. Leiserson etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf`.
- `../../../../books/programming_data_structures_and_algorithms/Data Structures and Algorithms in Python (Michael T. Goodrich, Roberto Tamassia etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf` — 40–44, 73–77. The target is `../../../../../../../TEXTBOOKS/Data Structures and Algorithms in Python (Michael T. Goodrich, Roberto Tamassia etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf`.

## Illustrations

The built-in GPT Image tool generated the four source images. Links in the first column open the prompts. Each sheet uses row order, from left to right. The layout spread supplies both reference pages. Its sample text and mathematics are visual placeholders only.

| Prompt | Source | Use |
| --- | --- | --- |
| [Cover](textbook-designs/cover.txt) | [PNG](textbook-designs/cover.png) | Shared full-page cover, compressed at native size as cover.jpg |
| [Page references](textbook-designs/interiors.txt) | [Spread](textbook-designs/interiors.png) | Left page for single-column, right for two-column |
| [Definition sheet](textbook-designs/cues.txt) | [3 × 3 sheet](textbook-designs/cues.png) | Row 1 — game, tree, clusters. Row 2 — singletons, merge, classes. Row 3 — prior, mistake, array. |
| [Teaching sheet](textbook-designs/teaching.txt) | [2 × 2 sheet](textbook-designs/teaching.png) | Row 1 — prune, streets. Row 2 — jars, bars. The pruning diagram carries three typeset labels. |

[make_assets.py](make_assets.py) creates original scale drawings, trees, diagrams and array traces for every other check. PNG previews are used in Markdown. The PDF editions use vector files with matching stems when present. The grid for the coordinate check uses the points in Han Example 2.19. The game trees use new examples based on the rules in Russell & Norvig. No figure is copied from a source page.

| Reading | Check numbers, terms and asset names |
| --- | --- |
| [Which branch can you skip?](pruning.md) | 1 [Adversarial search](assets/game.png) · 2 [game tree](assets/tree.png) · 3 [Minimax](assets/minimax.png) · 4 [Alpha](assets/alpha.png) · 5 [Beta](assets/beta.png) · 6 [search window](assets/window.png) · 7 [Pruning at MIN](assets/cutmin.png) · 8 [Pruning at MAX](assets/cutmax.png) · 9 [Move ordering](assets/order.png) |
| [Which points meet first?](first-merge.md) | 1 [cluster](assets/clusters.png) · 2 [singleton](assets/singletons.png) · 3 [Agglomerative clustering](assets/merge.png) · 4 [coordinate](assets/axes.png) · 5 [absolute difference](assets/gap.png) · 6 [Manhattan distance](assets/streets.png) · 7 [distance matrix](assets/matrix.png) · 8 [minimum distance](assets/minimum.png) · 9 [tie](assets/tie.png) |
| [How often is this choice wrong?](bayes-error.md) | 1 [class](assets/classes.png) · 2 [prior probability](assets/prior.png) · 3 [likelihood](assets/jars.png) · 4 [joint probability](assets/joint.png) · 5 [evidence](assets/evidence.png) · 6 [posterior probability](assets/posterior.png) · 7 [Bayes decision](assets/decision.png) · 8 [misclassification](assets/mistake.png) · 9 [conditional error](assets/error.png) |
| [What survives a drop?](runs.md) | 1 [array](assets/array.png) · 2 [index](assets/index.png) · 3 [assignment](assets/write.png) · 4 [for loop](assets/loop.png) · 5 [condition](assets/equal.png) · 6 [initial value](assets/initial.png) · 7 [nondecreasing run](assets/bars.png) · 8 [extension](assets/extend.png) · 9 [restart](assets/restart.png) |
