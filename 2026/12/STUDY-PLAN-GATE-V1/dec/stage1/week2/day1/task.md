# Week 2, Day 1 sources and illustration provenance

## Local sources

The index lists printed pagination. All ranges here are one-based PDF pages.

- `PYQ/DA2025.pdf` p. 24. A* supported by `books/artificial_intelligence/Artificial Intelligence A Modern Approach (4th ed.) (Stuart Russell, Peter Norvig) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 86–88, 98–102.
- `PYQ/DA2024.pdf` p. 30. Affine sets and hyperplanes supported by `books/calculus_and_optimization/Convex Optimization (Stephen Boyd, Lieven Vandenberghe) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 36–37, 42–43, 75–81.
- `PYQ/DA2024.pdf` p. 31. Elimination, matrix form and invertibility supported by `books/linear_algebra/Introduction to Linear Algebra, 4th edition (Gilbert Strang) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 47, 51–55, 57–58, 62–66, 97, 100–105.
- Additional support for both mathematics questions in `books/machine_learning/Mathematics for Machine Learning (Marc Peter Deisenroth, A. Aldo Faisal etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 33, 45, 53, 67, 70–75.
- `PYQ/DA2026.pdf` p. 11. Information passing, aliasing and lists supported by `books/programming_data_structures_and_algorithms/Data Structures and Algorithms in Python (Michael T. Goodrich, Roberto Tamassia etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 29–33, 46–49, 73–77.

## Illustration sources

The [cover](textbook-designs/cover.jpg), [single-column design](textbook-designs/interior-single.png), and [two-column design](textbook-designs/interior-two-column.png) are new GPT Image references. Both editions use the four verified teaching crops from the [earlier GPT Image sheet](textbook-designs/teaching-sheet.png), along with 21 drawn definition cues. The [image prompts](textbook-designs/prompts.md) include the prompts for the new images and the earlier teaching sheet.

| Embedded image | Verification |
| --- | --- |
| [Worked A* graph](assets/routes.jpg) | Five directed arrows with costs 2, 1, 5, 2, 2 in the specified places. The purple branch follows $S\to Q\to R$. |
| [Shifted lines](assets/shifted-lines.jpg) | Solid line through $(0,0)$, dashed line through $(3,0)$. Parallel directions and equation labels checked. Schematic axes without a scale. |
| [Elimination outcomes](assets/elimination.jpg) | Row 2 minus twice row 1 pairs $(3,6)$ with $0=0$ and $(3,7)$ with $0=1$. |
| [List snapshots](assets/list-snapshots.jpg) | Both omitted calls use the purple default object. The explicit argument uses the orange supplied list. All three call strings and contents checked. |
| [Official Q.44 graph](assets/official-q44.png) | Direct crop of 2025 p. 24. Seven directed edges, six heuristic labels, and $h(C)=6$. |

The readings apply earlier review feedback by introducing terms before using them, illustrating worked examples, and making each of the 20 practice prompts independent. The two mathematics lessons use original practice based on the checked source exercises.

## Rebuild the editions

Run `python build_textbooks.py --katex /path/to/node_modules/katex` from this folder. The builder uses Node.js for KaTeX and Python-Markdown, Pillow, and ReportLab for the PDF. Set `GATE_FONT_DIR` if the DejaVu font family is installed outside the usual Linux font directories.
