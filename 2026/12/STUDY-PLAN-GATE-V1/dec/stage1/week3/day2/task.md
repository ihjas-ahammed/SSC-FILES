# Week 3, Day 2 sources and illustration provenance

## Local sources

The index lists PDF / printed pages. All ranges here are one-based PDF pages. Paths are relative to `STUDY-PLAN-GATE-V1/`.

- `PYQ/DA2024.pdf` p. 17 (Q.27). Mean supported by `books/database_management_and_warehousing/Data Mining (Jiawei Han etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf` (3rd edition, printed = PDF − 22), pp. 67–69 (§2.2.1). Range, variance and standard deviation on pp. 70–73 (§2.2.2); the reading uses the population form $\sigma^{2}=\frac1n\sum(v_i-\bar A)^{2}$, as Han does. Min-max, z-score and decimal-scaling normalization on pp. 135–137 (§3.5.2), with the warning that large-range attributes outweigh small ones. Exercises 3.6 and 3.7 on p. 143: Practice 1 is 3.6 (a), (b), (d) on 200, 300, 400, 600, 1000 (mean 500, $\sigma=\sqrt{80000}\approx282.8$); Practice 2 is 3.7 (age: minimum 13, maximum 70, mean 29.96, $\sigma=12.94$, value 35). Practice 3 (height and weight) and Practice 4 (mean 80, $\sigma=12$) are original. The exam's minimum and maximum are never used in the checks.
- `PYQ/DA2025.pdf` p. 12 (Q.17). Select, project, composition and the Cartesian product supported by `books/database_management_and_warehousing/Database System Concepts (Avi Silberschatz, Henry F. Korth etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf` (4th edition, printed = PDF − 12), pp. 101–104 (§3.2.1). Natural join and its formula $r\bowtie s=\Pi_{R\cup S}(\sigma_{r.A_1=s.A_1\wedge\dots}(r\times s))$ on pp. 111–113 (§3.2.3). Exercise 3.5 (employee, works, company) on p. 140 is Practice 1 (a)–(c). Practice 2 (Book / Author), Practice 3 (clinic) and Practice 4 (counting tuples) are original. The *Book*, *Flight*, *Visit*, *Emp*/*Dept* and *Student*/*Enrol*/*Course* tables of the checks are original.
- `PYQ/DA2024.pdf` p. 22 (Q.37). Piecewise-defined functions supported by `books/calculus_and_optimization/Thomas Calculus (Joel R. Hass, Christopher D. Heil etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf` (printed = PDF − 19), pp. 23–24 (§1.1). One-sided limits on pp. 84–85 (§2.4). Continuity at a point and the jump on pp. 92–93 (§2.5). One-sided derivatives, the corner of $|x|$ and "differentiable implies continuous" on pp. 128–130 (§3.2). Exercises 2.5 on p. 101 give Practice 1 (the function $-2$, $ax-b$, $3$); Exercises 3.2 on p. 132 give Practice 2 ($2x-1$ and $x^{2}+2x+7$). Practice 3 (answer $a=-2$, $b=-4$) and Practice 4 (answer $p=1$, $q=2$, $r=0$) are original and were solved before printing.
- `PYQ/DA2024.pdf` p. 25 (Q.40). Binary search and its recursive code supported by `books/programming_data_structures_and_algorithms/Data Structures and Algorithms in Python (Michael T. Goodrich, Roberto Tamassia etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf` (printed = PDF − 22), pp. 177–178 (§4.1.3); the reading shortens the names to `bsearch` and `t` so that the code fits the two-column page, and the logic is the book's. The $O(\log n)$ remark on p. 184 (§4.2). Divide and conquer and recurrences supported by `books/programming_data_structures_and_algorithms/Introduction to Algorithms (Thomas H. Cormen, Charles E. Leiserson etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf` (3rd edition, printed = PDF − 21), pp. 51–56 (§2.3.1–2.3.2); floors and ceilings on p. 75 (§3.2). Exercise 2.3-5 (binary search pseudocode and worst case) on p. 60 is Practice 1. Practice 2 (the 11-entry array), Practice 3 (sequential search and `largest`) and Practice 4 (the table of $C(m)$) are original.
- Official answer keys: [2024](https://gate2025.iitr.ac.in/doc/download/2024/DAFinalAnswerKey.pdf) and [2025](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf). As on Day 1 they were not downloaded; 2024 Q.27 (B), 2025 Q.17 (C), 2024 Q.37 (A) and 2024 Q.40 (A) were verified by direct working.

Each reading teaches every idea its four problems need. No check question uses exam data or names the exam question. 2024 Q.37 has its piecewise function set in the question panel; 2025 Q.17 has its three schemas and its expression set in expression boxes (the expression is scaled down only if it is wider than the column).

## Illustration sources

All generated images come from GPT Image through Codex (`codex exec -m gpt-6.1-terra -c model_reasoning_effort="low"`, one job per sheet). The prompts are the `textbook-designs/p_*.txt` files, the shared style is `textbook-designs/style.txt`, and the run logs are `textbook-designs/log_*.txt` (the logs that hold image data are not committed). No generated image contains text; every label was added afterwards by `make_assets.py` or typeset by XeLaTeX. Exact diagrams are written by `make_tikz.py` as `assets/*.tikz.tex` and compiled by `make_assets.py`.

Every sheet was checked by eye, cell by cell, against its own prompt, and none is a copy of another job's image. No sheet needed to be recovered from `~/.codex/generated_images/`.

| Embedded image | Source | Verification |
| --- | --- | --- |
| [Shift and scale](assets/look-shift-scale.png) | TikZ | Three number lines: value ($\bar A-\sigma$, $\bar A$, $\bar A+\sigma$), deviation (shift by $-\bar A$), z-score $-1$, 0, 1 (scale by $\div\sigma$); the same dot on each line. |
| [Marks line](assets/setup-marks-line.png) | TikZ | Marks 20–80, mean 50, braces "$\sigma=10$" on each side, $-1\sigma$ and $+1\sigma$ under 40 and 60 (checks 13–15). |
| [Flight](assets/setup-flight.png) | TikZ table | F1 COK DEL 6000, F2 COK BLR 2500, F3 BOM DEL 4500, F4 COK DEL 3900 (checks 6–8). |
| [Visit](assets/setup-visit.png) | TikZ table | (P1, Rao, Mon), (P2, Rao, Tue), (P1, Sen, Tue), (P3, Rao, Mon) (checks 10, 11, 13 and 14). |
| [Student and Enrol](assets/setup-enrol.png) | TikZ tables | Student S1 Ira, S2 Jay, S3 Kim; Enrol (S1, C1), (S1, C2), (S3, C1) (checks 18–20). |
| [Student, Enrol, Course](assets/setup-chain.png) | TikZ tables | Enrol (S1, C1), (S2, C2), (S3, C3), (S2, C3); Course C1 DBMS CS, C2 Optics PHY, C3 Networks CS (Just look and checks 23–25). |
| [Step function g](assets/setup-step-g.png) | TikZ | $g=x+1$ for $x<1$ (hollow dot at (1, 2)), $g=3$ for $x\ge1$ (filled dot at (1, 3)). |
| [Smooth v](assets/setup-smooth-v.png) | TikZ | $x^{2}$ for $x<1$ and $2x-1$ for $x\ge1$, meeting at (1, 1) with slope 2 on both sides. |
| [Seam of z](assets/setup-seam-z.png) | TikZ | $z=3$ for $x<0$, dashed $mx^{2}+nx+3$ for $x\ge0$, seam at $x=0$ (checks 20–21). |
| [Two seams](assets/setup-two-seams.png) | TikZ | $e=2$ outside $[0,4]$, dashed $ax^{2}+bx+c$ inside, seams at 0 and 4 (checks 23–24). |
| [Array of 9](assets/setup-array9.png) | TikZ | Indices 0–8, data 3, 8, 11, 17, 24, 31, 40, 52, 66 (checks 9–11). |
| [Two sides](assets/look-sides.png) | TikZ | $m=8$ and $m=7$ cells with *mid* shaded; sides 3 and 4, and 3 and 3. |
| [Halving chain](assets/look-halving-chain.png) | TikZ | 16 → 8 → 4 → 2 → 1 → 0, "+1" on each arrow: 5 comparisons. |
| [Outweigh](assets/teach-outweigh.jpg) | `teach-A.png`, top left | A heavy crate outweighs a pebble; two equal blocks balance. Label "big numbers outweigh small ones". |
| [Common ruler](assets/teach-common-ruler.jpg) | `teach-A.png`, top right | Two tapes with different tick spacing; each ball sits the same number of ticks from the post. Label added. |
| [Pipeline](assets/teach-pipeline.jpg) | `teach-A.png`, bottom left | Cards, a sieve, joined puzzle pieces and a slot: filter, join, keep columns. Label added. |
| [Inside out](assets/teach-inside-out.jpg) | `teach-A.png`, bottom right | Three nested bowls with an arrow spiralling outwards. Label added. |
| [Joins](assets/teach-joins.jpg) | `teach-B.png`, top left | Two strips with a gap, with a bend, and joined straight. Label "gap, corner, smooth join". |
| [Car at a corner](assets/teach-car-corner.jpg) | `teach-B.png`, top right | A car on a track with a sharp corner, two arrows for the two directions. Label added. |
| [Halves](assets/teach-halves.jpg) | `teach-B.png`, bottom left | Sixteen cards in groups 8, 4, 2, 1 and one orange card. Label "halve what is left". |
| [Dictionary](assets/teach-dictionary.jpg) | `teach-B.png`, bottom right | A hand opens a book at the middle. Label "open at the middle". |
| 40 definition cues in `assets/term-cues/` | `cues-1.png` to `cues-5.png` | Each cell checked against its prompt. Term labels added by `make_assets.py`. |

Cue cells, in reading order (row by row, left to right; the list is `textbook-designs/cue_plan.json`):

| Sheet | Prompt | Cells |
| --- | --- | --- |
| `cues-1.png` | `p_cues-1.txt` | 1 numeric attribute, 2 mean, 3 range, 4 deviation, 5 standard deviation, 6 outlier, 7 normalization, 8 min-max normalization, 9 decimal scaling |
| `cues-2.png` | `p_cues-2.txt` | 1 z-score, 2 relation, 3 key, 4 relational algebra, 5 select, 6 project, 7 composition, 8 Cartesian product, 9 natural join |
| `cues-3.png` | `p_cues-3.txt` | 1 interval, 2 piecewise function, 3 left-hand limit, 4 right-hand limit, 5 continuous at a point, 6 jump discontinuity, 7 derivative, 8 right-hand derivative, 9 left-hand derivative |
| `cues-4.png` | `p_cues-4.txt` | 1 corner, 2 array, 3 sorted, 4 comparison, 5 sequential search, 6 worst case, 7 floor, 8 ceiling, 9 candidates |
| `cues-5.png` | `p_cues-5.txt` | 1 binary search, 2 recurrence, 3 divide and conquer, 4 logarithm (lg), 5–9 blank by design |

[Cover](textbook-designs/cover.png), [single-column reference](textbook-designs/interior-single.png) and [two-column reference](textbook-designs/interior-two-column.png) set the Day 2 identity: cut-paper collage; plum titles, sky-blue terms, tangerine checks, olive rules and progress bars on a pale grey page; Libertinus Serif and Libertinus Math body, Inter headings, Inconsolata code; green **See it** panels and plum-headed **Rules card** boxes. `cover.jpg` is made from `cover.png` by the builder.

## Rebuild the editions

From this folder:

1. `python make_assets.py` crops the sheets, adds labels, writes the TikZ sources (through `make_tikz.py`) and compiles the diagrams (needs Pillow, PyMuPDF and XeLaTeX).
2. `python build_textbooks.py` writes `day2_textbook.pdf` and `day2_textbook_adapt.pdf` with XeLaTeX and keeps the `.tex` files. It stops on the same faults as Day 1: a line more than 1 pt too wide, checks not numbered 1 to n, a reading without exactly four practice problems, or a **Check answers** block that does not list exactly the checks of its topic in the delayed order.

Markdown boxes added on Day 2: `> [see] Title` (parts side by side are split by a line `<->`; parts that always stack are split by `<==>`) and `> [card] Title` (a numbered list of rules).
