# Week 2, Day 2 sources and illustration provenance

## Local sources

The index lists printed pagination. All ranges here are one-based PDF pages. Paths are relative to `STUDY-PLAN-GATE-V1/`.

- `PYQ/DA2024.pdf` p. 35 (Q.53). Hyperplanes, halfspaces, convex hulls and separating hyperplanes supported by `books/calculus_and_optimization/Convex Optimization (Stephen Boyd, Lieven Vandenberghe) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 38–39, 42–43, 61–64, 75–78. Linear separability and decision boundaries supported by `books/machine_learning/Pattern Recognition and Machine Learning (Christopher M. Bishop) (z-library.sk, 1lib.sk, z-lib.sk)(1).pdf`, pp. 196, 198.
- `PYQ/DA2024.pdf` p. 32 (Q.49). Basis and dimension, projections and the nullspace supported by `books/linear_algebra/Introduction to Linear Algebra, 4th edition (Gilbert Strang) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 143–147, 198–199, 217–222, 225–228. Projections and idempotent matrices also in `books/machine_learning/Mathematics for Machine Learning (Marc Peter Deisenroth, A. Aldo Faisal etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 85–86, 88, 102–103.
- `PYQ/DA2025.pdf` p. 13 (Q.20). Expectation, variance, covariance and the Gaussian supported by the Bishop PDF above, pp. 37–38, 42, 76–77, and the Deisenroth PDF above, pp. 193–194, 198–200.
- `PYQ/DA2026.pdf` p. 4 (Q.7). Mean, median, mode and multimodal data supported by `books/database_management_and_warehousing/Data Mining (Jiawei Han etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 67–69, 102, and `books/probability_and_statistics/Introduction to Probability and Statistics for Engineers and Scientists, Sixth Edition (Sheldon M. Ross) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 36–37, 67–76.
- Official answer keys: [2024](https://gate2025.iitr.ac.in/doc/download/2024/DAFinalAnswerKey.pdf) p. 2, [2025](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf) p. 1, [2026](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf) p. 1. The keys were checked for 2024 Q.49 (B;C;D), 2024 Q.53 (A;D), 2025 Q.20 (A) and 2026 Q.7 (B). No key appears in either PDF.

All sixteen practice problems are original drills built on the pages above. Each reading teaches every idea its four problems need.

## Illustration sources

All generated images come from GPT Image through Codex (`codex exec`, one job per sheet). The prompts are in [textbook-designs/prompts.md](textbook-designs/prompts.md) and the `textbook-designs/p_*.txt` files. No generated image contains text; every label was added afterwards by `make_assets.py` or typeset by XeLaTeX.

| Embedded image | Source | Verification |
| --- | --- | --- |
| [Official Q.53 figure](assets/official-q53.png) | 300 dpi crop of `PYQ/DA2024.pdf` p. 35 | Four panels with every circle and square in the printed place. |
| [Three data sets](assets/worked-sets.png) | TikZ redraw, `assets/worked-sets.tikz.tex` | Set 1 coordinates and the line $x_2=x_1$; Set 2 diagonals meet at $(1,1)$; Set 3 circle at the midpoint of $(0,1)$ and $(2,1)$. |
| [Slots for the worked count](assets/worked-slots.png) | TikZ redraw, `assets/worked-slots.tikz.tex` | Slots $x_1\le x_2\le 7\le 9\le 9$ and the three brackets match the worked example. |
| [Halfspace sides](assets/teach-halfspace.jpg) | `teach-A2.png`, top left | Arrow points into the tinted side; three spheres on it, three cubes off it. Labels $a$, score > 0, score < 0 added. |
| [Crossing segments](assets/teach-crossing.jpg) | `teach-A2.png`, top right | Sphere rod and cube rod cross at the ring in the centre. |
| [Floor and vertical axis](assets/teach-room.jpg) | `teach-A2.png`, bottom left | Shadow on the floor, height on the vertical axis, dashed drop between the tips. Labels $b$, $p_1$, $p_2$, $e$ added. |
| [Projection onto a line](assets/teach-line.jpg) | `teach-A2.png`, bottom right | Dashed error meets the line at a right-angle marker. Labels $b$, $e$, $p$, $a$ added. |
| [Sign of a](assets/teach-sign.jpg) | `teach-B.png`, top row | Rising and falling bead lines with the same steepness. Headings typeset. |
| [Bell with posts](assets/teach-bell.jpg) | `teach-B.png`, bottom left | Centre post under the peak and two equal side posts. Labels −1, 0, +1 added under the posts. |
| [Sorted blocks](assets/teach-slots.jpg) | `teach-B.png`, bottom right | Five blocks by height, middle saffron, last two equal. |
| 33 definition cues in `assets/term-cues/` | `cues-1.png` to `cues-6.png`, 3×3 sheets | Each cell checked against its prompt. Term labels added by `make_assets.py`. `unimodal.jpg` reuses the `mode` cell. |

Notes on the sheets:

- `teach-A.png` is superseded. Its objects were too small to read at print size; `teach-A2.png` asks for scenes that fill 85 percent of each quadrant.
- `p_cues-5.txt` includes a stray first cell copied from the `cues-1` template (the glass sheet). That cell is unused. `feature` is cell 2 and `class` is cell 3.
- `cues-6.png` regenerates only the `idempotent` cell. The first version in `cues-2.png` cell 6 did not show "unchanged" clearly.
- [Cover](textbook-designs/cover.png), [single-column reference](textbook-designs/interior-single.png) and [two-column reference](textbook-designs/interior-two-column.png) set the palette and layout. `cover.jpg` is made from `cover.png` by the builder.

## Rebuild the editions

From this folder:

1. `python make_assets.py` crops the sheets, adds labels and compiles the TikZ diagrams (needs Pillow, PyMuPDF and XeLaTeX).
2. `python build_textbooks.py` writes `day2_textbook.pdf` and `day2_textbook_adapt.pdf` with XeLaTeX (TeX Gyre Pagella, Pagella Math and Heros, loaded by file name). It stops if a line is more than 1 pt too wide or if a reading does not have exactly four practice problems.
