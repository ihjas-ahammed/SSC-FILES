# Week 3, Day 3 sources and illustration provenance

Day 3 is the first **web day**: the book is the interactive reader in `reader/`, hosted at `/gate/today/`. No textbook PDF was built (build them only on request). The web reader was planned and checked with the same steps as a textbook: a design identity, generated layout references, generated teaching pictures and definition cues, exact TikZ diagrams, and an automated test in place of the PDF overflow checks.

## Local sources

The index lists PDF / printed pages. All ranges here are one-based PDF pages. Paths are relative to `STUDY-PLAN-GATE-V1/`.

- `PYQ/DA2026.pdf` p. 18 (Q.26, MSQ). Foreign keys supported by `books/database_management_and_warehousing/Database System Concepts (Avi Silberschatz, Henry F. Korth etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf` (4th edition, printed = PDF − 12 in chapter 3, PDF − 8 in chapter 6): foreign key, referencing and referenced relation on p. 99 (§3.1.3); dangling tuples and $\Pi_\alpha(r_2)\subseteq\Pi_K(r_1)$ on p. 236 (§6.2.1); the insert, delete and update tests on pp. 237–238 (§6.2.3); on delete cascade on p. 238 (§6.2.4). Practice 1 is the book's *account* / *branch* pair. Practice 2–4 and every table of the checks and practice (*Emp*, *Dept*, *Course*, *Enrol*, *Staff*, *Bus*, *Ticket* and the others) are original.
- `PYQ/DA2025.pdf` p. 32 (Q.62, NAT). Project, Cartesian product and set difference supported by the same Silberschatz, pp. 101–104 (§3.2.1); natural join on pp. 111–113 (§3.2.3.2); division, its definition and the formula $r\div s=\Pi_{R-S}(r)-\Pi_{R-S}((\Pi_{R-S}(r)\times s)-\Pi_{R-S,S}(r))$ on pp. 113–115 (§3.2.3.3). Practice 1 is the book's Brooklyn example (Figures 3.23–3.24) done with a grid. Practice 2–4 and the *Visit*, *Ward*, *Takes*, *Course*, *Exam*, *Paper*, *Part* and *Supplies* tables are original.
- `PYQ/DA2025.pdf` p. 15 (Q.24, MSQ). Supported by `books/calculus_and_optimization/Thomas Calculus (Joel R. Hass, Christopher D. Heil etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf` (printed = PDF − 19): composite functions on pp. 34–35 (§1.2); differentiable implies continuous on pp. 128–130 (§3.2); Sum, Product and Quotient Rules with proofs on pp. 135–139 (§3.3); the Chain Rule on pp. 161–162 (§3.6). Exercises 3.3 #39 (checks 9 and 11) and #40 (Practice 1) on p. 141; Exercises 3.6 #75 on p. 165 (Practice 2 adapts its table). Practice 3 and 4 are original and were solved before writing.
- `PYQ/DA2026.pdf` p. 14 (Q.22). Supported by Strang, *Introduction to Linear Algebra* 4e (printed = PDF − 11; its page index is `books/linear_algebra/index_introduction_to_linear_algebra.md`): subspaces and the subspaces of $\mathbb{R}^3$ on pp. 132–133 (§3.1); dimension on p. 185 (§3.5); orthonormal vectors on pp. 241–242 (§4.4); Problem Set 3.1 #10 (a), (b), (c), (e) on p. 139 (Practice 1). Boyd and Vandenberghe, `books/calculus_and_optimization/Convex Optimization (Stephen Boyd, Lieven Vandenberghe) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, the Euclidean ball on p. 44 (printed pp. 29–30, §2.2.2) (Practice 2). Practice 3 and 4 are original.
- Answer keys: 2026 Q.26 (A, B), 2025 Q.62 (1), 2025 Q.24 (A, B, C) and 2026 Q.22 (A) were worked out directly; the official keys were not downloaded ([2025](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf)). The reader takes them from `index.md` (letters for MCQ/MSQ, a number for NAT).

Each reading teaches every idea its four problems need. No check question uses exam data or names the exam question.

## Illustration sources

All generated images come from GPT Image through Codex (`codex exec -m gpt-6.1-terra -c model_reasoning_effort="low"`, one job per sheet). The prompts are the `textbook-designs/p_*.txt` files, the shared style is `textbook-designs/style.txt` (mid-century modern gouache: forest green, terracotta, ochre and slate blue on oatmeal paper), and the run logs are `textbook-designs/log_*.txt` (the logs that hold image data are not committed). No generated image contains text; every label was added afterwards by `make_assets.py` or set in TikZ. Exact diagrams are written by `make_tikz.py` as `assets/*.tikz.tex` and compiled by `make_assets.py`.

Every sheet was checked by eye, cell by cell, against its own prompt.

| Embedded image | Source | Verification |
| --- | --- | --- |
| [Foreign-key arrow](assets/setup-fk-arrow.png) | TikZ | *Emp*(eid, ename, **dno**) with a terracotta arrow labelled "foreign key" to *Dept*(<u>dno</u>, dname); "referencing" and "referenced" under the two schemas. |
| [Corner of $\lvert x-1\rvert$](assets/setup-corner.png) | TikZ | $y=\lvert x-1\rvert$, slope $-1$ on the left, $+1$ on the right, "corner at $x=1$". |
| [Box diagonal](assets/look-box-diagonal.png) | TikZ | Floor leg $d_1$ (from $x_1$, $x_2$), upright $x_3$, the arrow $\lVert x\rVert$ to $(x_1,x_2,x_3)$. |
| [Slice triangle](assets/look-slice-triangle.png) | TikZ | Centre, distance $d$ to the plane, radius $\rho$ of the cut, ball radius $r$; $\rho^{2}+d^{2}=r^{2}$. |
| [Remove a target](assets/teach-remove-target.jpg) | `teach-A.png`, top row | An unused target removed is fine; a target an arrow points at, removed, leaves the arrow hanging. |
| [Every shelf](assets/teach-every-shelf.jpg) | `teach-A.png`, bottom left | Shelves with discs; only one person covers every shelf. |
| [Checklist](assets/teach-checklist.jpg) | `teach-A.png`, bottom right | A tick grid with one full column. |
| [Machines](assets/teach-machines.jpg) | `teach-B.png`, top left | Two machines in a row: the output of *g* is the input of *f*. |
| [Raised floor](assets/teach-raised-floor.jpg) | `teach-B.png`, top right | A curve above a raised floor that never reaches zero. |
| [Centre slice](assets/teach-centre-slice.jpg) | `teach-B.png`, bottom left | A ball cut through its centre: the cut is as wide as the ball. |
| [Off-centre slice](assets/teach-off-centre.jpg) | `teach-B.png`, bottom right | A ball cut away from its centre: a smaller disk. |
| 36 definition cues in `assets/term-cues/` | `cues-1.png` to `cues-4.png` | Each cell checked against its prompt. Term labels added by `make_assets.py`. |

Cue cells, row by row, left to right (the list is `textbook-designs/cue_plan.json`):

| Sheet | Cells |
| --- | --- |
| `cues-1.png` | primary key, foreign key, referencing relation, referenced relation, referential integrity, dangling tuple, insertion, deletion, cascade |
| `cues-2.png` | natural join, projection, duplicate, for-all query, division, divisor, quotient, set difference, Cartesian product |
| `cues-3.png` | differentiable, codomain, composite function, sum rule, product rule, quotient rule, chain rule, counterexample, always |
| `cues-4.png` | norm, dot product, ball, subspace, dimension, plane through origin, intersection, disk, disk area |

## Web identity and layout references

[Cover](textbook-designs/cover.png) (the reader's hero picture), [phone layout](textbook-designs/web-phone.png) and [desktop layout](textbook-designs/web-desktop.png) set the Day 3 identity, and the reader's theme was written from them: oatmeal page, forest-green title band and topic bars with an ochre underline, a terracotta tab and check rules, slate-blue terms and question panels, sage **See it**, pale ochre **Just look**, forest-framed **Rules card** with an example under each rule, pale terracotta **Practice**. Fraunces headings, Source Serif 4 body, IBM Plex Mono labels. The logo (`reader/icon.svg`, PNGs made by the builder) is a terracotta ball cut by an ochre plane on a forest disc, with a slate tick.

## Rebuild and test

From this folder:

1. `python make_assets.py` crops the sheets, adds labels, writes the TikZ sources (through `make_tikz.py`) and compiles the diagrams (needs Pillow, PyMuPDF and XeLaTeX).
2. `python build_reader.py` writes `reader/index.html`, its manifest, service worker and icons. It stops if a formula does not render, if checks are not numbered 1 to n, or if a reading does not have exactly four practice problems.
3. `NODE_PATH=~/.cache/review-html/node_modules node test_reader.js [url]` runs the reader at 390×844 and 1366×900 in light and dark: four sections, per-topic evaluation (one wrong and one blank answer on purpose), the wrong-answer list, the GATE evaluation, maths in every widget (raw TeX, zero size, contrast), one topic open at a time, a long-press pin, the calculator with no focused text field, and no sideways scrolling. Screenshots go to `build/reader-shots/`.

On the web, a derivation with a reasons column (`&&\text{...}`) gets a second, stacked form for phones (each reason in small grey type under its step), and `\tag{n}` is written as a plain (n).
