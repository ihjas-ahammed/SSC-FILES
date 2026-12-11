# Week 2, Day 4 sources and illustration provenance

## Local sources

The index lists printed pagination. All ranges here are one-based PDF pages. Paths are relative to `STUDY-PLAN-GATE-V1/`.

- `PYQ/DA2025.pdf` p. 17 (Q.32). Informal limits, the limit laws, cancelling a common factor, the calculator trap and the conjugate supported by `books/calculus_and_optimization/Thomas Calculus (Joel R. Hass, Christopher D. Heil etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 64–70 (§2.2: Example 1 and Table 2.2 on pp. 64–65, Theorem 1 on p. 67, Example 7 on p. 69, Examples 8–9 and Table 2.3 on pp. 69–70). Limits at infinity, Theorem 12, Example 3 (divide by the highest power, $5x^{2}+8x-3$ over $3x^{2}+2$) and horizontal asymptotes on pp. 103–105 (§2.6). Exercises 2.6, 84–90 ("Finding Limits of Differences When $x\to\pm\infty$") on p. 114. Practice 1, 2 and 3 are Exercises 84, 88 and 89. Practice 4, the table of $h(t)=\sqrt{t^{2}+6t}-t$, the three $\infty-\infty$ differences and the square picture are original.
- `PYQ/DA2025.pdf` p. 10 (Q.13). The row way of $Ax$ and the all-ones vector supported by `books/linear_algebra/Introduction to Linear Algebra, 4th edition (Gilbert Strang) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, p. 54 (Problem Set 2.1, Problems 25 and 31). Matrix products, the associative law and powers on pp. 78–80 (§2.4). Worked Example 2.5 A on p. 98 ("If I change $a_{13}$ to $-1$, then all rows of $A$ add to zero … $x=(1,1,1)$ … can't be inverted"). The nullspace, closure under sums and multiples and the special solution $s=(-2,1)$ of Example 2 on pp. 143–145 (§3.2). The complete solution $x=x_p+x_n$ on pp. 168–170 (§3.4). Practice 1 is Problem Set 2.1 Problem 31. Practice 2 follows Worked Example 2.5 A. Practices 3 and 4 and the row-sum checks are original.
- `PYQ/DA2025.pdf` p. 11 (Q.15). Propositions, the connectives, the false row of a conditional, "only if", converse / contrapositive / inverse and $2^{n}$ rows supported by `books/general_aptitude/Discrete Mathematics and Its Applications, 7th Ed. (Kenneth H. Rosen) (z-library.sk, 1lib.sk, z-lib.sk).pdf` (Grossman's *Student's Solutions Guide*), pp. 10–13 (§1.1, Exercises 1, 3, 5, 17, 23, 27, 29). Logical equivalence by identical columns, De Morgan's laws in English, chains of equivalences with Table 7 and absorption on pp. 20–22 (§1.3, Exercises 1–13). $\neg(p\to q)\equiv p\wedge\neg q$ on p. 37. The supplied volume is the solutions guide, so the reading states the textbook definitions in plain words and takes its examples from the worked solutions. Practice 1 is §1.3 Exercise 7, Practice 2 is §1.3 Exercise 13, Practice 3 is §1.1 Exercise 27(a). Practice 4 is an original drill in the exam format with different statements ($T_1\equiv T_2$ is the correct option).
- `PYQ/DA2025.pdf` p. 17 (Q.31). The fruit-box example, joint and conditional probability, the sum and product rules, Bayes' theorem, prior and posterior supported by `books/machine_learning/Pattern Recognition and Machine Learning (Christopher M. Bishop) (z-library.sk, 1lib.sk, z-lib.sk)(1).pdf`, pp. 30–35 (§1.2, Eqs. 1.5–1.23). Exercise 1.3 on p. 76. Conditional probability, the multiplication law, the law of total probability (with its proof), Bayes' rule and the polygraph example supported by `books/probability_and_statistics/Mathematical Statistics and Data Analysis 3ed (Duxbury Advanced) (John A. Rice) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 33–39 (§1.5), with §1.8 Problems 46, 59 and 61 on pp. 47–49. The cloudy-and-raining product (0.3 × 0.2) is Rice Example B. The email table, the machine tree, the disease test and the bulb suppliers are original setups with data different from the exam.
- Official answer key: [2025](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf) p. 1. The key could not be downloaded from this machine on 11 December 2026, so the four answers in the index (Q.13 C, Q.15 A, Q.31 0.25, Q.32 0.5) were verified by direct computation. Check them against the linked key. No key appears in either PDF.

Each reading teaches every idea its four problems need. No check question uses exam data or names the exam question.

## Illustration sources

All generated images come from GPT Image through Codex (`codex exec`, one job per sheet). The prompts are the `textbook-designs/p_*.txt` files. No generated image contains text; every label was added afterwards by `make_assets.py` or typeset by XeLaTeX. None of the four questions has a figure, so there is no exam redraw. Exact diagrams are written by `make_tikz.py` as `assets/*.tikz.tex` and compiled by `make_assets.py`.

| Embedded image | Source | Verification |
| --- | --- | --- |
| [Graph of h(t)](assets/setup-graph.png) | TikZ, plotted from $\sqrt{t^{2}+6t}-t$ on $0<t\le60$ | Curve stays under the dashed line $y=3$; the marked point (10, 2.65) matches the table value 2.6491. |
| [Square of side t + 3](assets/look-square.png) | TikZ | Areas $t^{2}$, two strips $3t$, dashed corner $9$: $(t+3)^{2}=t^{2}+6t+9$. |
| [Nullspace line](assets/setup-nullline.png) and [answer version](assets/worked-nullline.png) | TikZ redraw of Strang §3.2 Example 2 | Line $x_1+2x_2=0$; $s=(-2,1)$, $2s=(-4,2)$, $-s=(2,-1)$ on it; $(2,1)$ off it in the answer version only. |
| [Machine tree](assets/setup-tree.png) and [answer version](assets/worked-tree.png) | TikZ | Branches 0.6 / 0.4 and 0.05 / 0.95, 0.10 / 0.90; path products 0.03, 0.57, 0.04, 0.36 and the sum 0.07 only in the answer version. |
| [Partition picture](assets/look-partition.png) | TikZ | Three slices $B_1,B_2,B_3$ of the rectangle; the oval $A$ is cut into three disjoint pieces. |
| [Fruit boxes](assets/setup-fruit.png) | TikZ redraw of Bishop Figure 1.9 in the day palette | Red box: 2 apples, 6 oranges; blue box: 3 apples, 1 orange; 40% / 60%. Apples are green as in the book. |
| [Disease test tree](assets/setup-test.png) and [answer version](assets/worked-test.png) | TikZ | 1% / 99%, 90% / 10%, 5% / 95%; the counts 10, 990, 9, 1, 49.5, 940.5 and the posterior 0.154 only in the answer version. |
| [Filled Bayes table](assets/worked-bayes-table.png) | TikZ | Products 0.005, 0.006, 0.008; sum 0.019; posteriors 0.26, 0.32, 0.42 (they add to 1.00). |
| [Two towers](assets/teach-towers.jpg) | `teach-A.png`, top left | Two tall towers, small fixed gap at the top. Label added. |
| [Paint pots](assets/teach-paint.jpg) | `teach-A.png`, top right | Three pots of the same blue feed three bowls through pipes of different widths; all bowls the same blue. Label added. |
| [Promise scenes](assets/teach-promise.jpg) | `teach-A.png`, bottom left | Four scenes: scroll and medal (tick), scroll and no medal (cross), no scroll and medal (tick), no scroll and no medal (tick). Label added. |
| [Two machines](assets/teach-machines.jpg) | `teach-A.png`, bottom right | Gear machine and lever machine, same four inputs, same lamp column on, on, off, on. Label added. |
| [Trace back](assets/teach-trace-back.jpg) | `teach-B.png`, top left | Ball out of a pipe; arrows of three widths back to three boxes, widest to the middle box. Label added. |
| [Spotlight](assets/teach-spotlight.jpg) | `teach-B.png`, top right | One lit column of envelopes. Label added. |
| [Runner and fence](assets/teach-approach.jpg) | `teach-B.png`, bottom left | Path rises toward the fence and stays below it. Label added. `teach-B.png` bottom right is empty by design. |
| 58 definition cues in `assets/term-cues/` | `cues-1.png` to `cues-7.png` | Each cell checked against its prompt. Term labels added by `make_assets.py`. The weighted-average cue is used in both the Linear Algebra and the Machine Learning readings. |

Cue cells, in reading order (row by row, left to right):

| Sheet | Prompt | Cells |
| --- | --- | --- |
| `cues-1.png` | `p_cues-1.txt` | 1 limit, 2 limit at infinity, 3 limit laws, 4 rational function, 5 0/0 form, 6 ∞/∞ form, 7 ∞ − ∞ form, 8 conjugate, 9 rationalize |
| `cues-2.png` | `p_cues-2.txt` | 1 horizontal asymptote, 2 absolute value, 3 matrix, 4 dot product, 5 all-ones vector, 6 row sum, 7 weighted average, 8 matrix power, 9 identity matrix |
| `cues-3.png` | `p_cues-3.txt` | 1 matrix polynomial, 2 homogeneous equation, 3 zero solution, 4 nullspace, 5 invertible, 6 singular, 7 exactly one solution, 8 infinitely many solutions, 9 no solution |
| `cues-4.png` | `p_cues-4.txt` | 1 proposition, 2 truth value, 3 negation, 4 conjunction, 5 disjunction, 6 compound proposition, 7 truth table, 8 the one false row, 9 false hypothesis |
| `cues-5.png` | `p_cues-5.txt` | 1 converse, 2 contrapositive, 3 inverse, 4 logical equivalence, 5 tautology, 6 not (p and q), 7 not (p or q), 8 sample space, 9 event |
| `cues-6.png` | `p_cues-6.txt` | 1 probability, 2 random variable, 3 joint probability, 4 conditional probability, 5 product rule, 6 probability tree, 7 partition, 8 total probability, 9 Bayes' theorem |
| `cues-7.png` | `p_cues-7.txt` | 1 prior, 2 likelihood, 3 posterior, 4 normalization, 5–9 blank by design |

[Cover](textbook-designs/cover.png), [single-column reference](textbook-designs/interior-single.png) and [two-column reference](textbook-designs/interior-two-column.png) set the Day 4 identity: risograph prints in cobalt, magenta, ochre and vermilion; Erewhon body and math, Cooper Hewitt headings, Inconsolata code. `cover.jpg` is made from `cover.png` by the builder.

## Rebuild the editions

From this folder:

1. `python make_assets.py` writes the TikZ sources (through `make_tikz.py`), crops the sheets, adds labels and compiles the diagrams (needs Pillow, PyMuPDF and XeLaTeX).
2. `python build_textbooks.py` writes `day4_textbook.pdf` and `day4_textbook_adapt.pdf` with XeLaTeX. It stops if a line is more than 1 pt too wide, if the checks are not numbered 1 to n, or if a reading does not have exactly four practice problems.
