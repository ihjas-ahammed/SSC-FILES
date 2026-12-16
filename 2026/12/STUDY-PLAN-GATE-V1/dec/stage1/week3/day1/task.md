# Week 3, Day 1 sources and illustration provenance

## Local sources

The index lists printed pagination. All ranges here are one-based PDF pages. Paths are relative to `STUDY-PLAN-GATE-V1/`.

- `PYQ/DA2026.pdf` p. 39 (Q.61). Entity sets, attributes (simple, single-valued, multivalued), relationship sets, mapping cardinalities, participation and keys supported by `books/database_management_and_warehousing/Database System Concepts (Avi Silberschatz, Henry F. Korth etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf` (4th edition), pp. 40–49 (§2.1–2.3; mapping cardinalities pp. 46–47, participation pp. 47–48, keys pp. 48–49). E-R diagram symbols (rectangle, ellipse, double ellipse, diamond, underline, double line) on pp. 55–57 (§2.5). Reduction to tables on pp. 76–80 (§2.9: strong entity sets p. 76–77, relationship sets pp. 77–79 with the redundancy of the many-to-one *account-branch* table, multivalued attributes pp. 79–80). Atomic domains and first normal form on p. 265 (§7.1), functional dependencies, superkey and trivial dependencies on p. 268 (§7.3), third normal form on p. 292 (§7.7). Exercise 2.2 (car insurance) on p. 85 and Exercise 2.6 (tables for 2.2–2.4) on p. 86. Practice 1 adapts 2.2 and 2.6 (the customer, car and accident sets, with *owns* many to one and the participation of *car* total). Practice 2 (library), Practice 3 (course / teacher → room, 3NF) and Practice 4 (country and capital, one to one) are original. The patient, clubs, shop, staff/department and bank checks are original setups; the *loan*/*borrower* participation checks follow the book's §2.2.2 example. Silberschatz numbers the many-to-one combining step as part of §2.9.3; the reading calls it Rule 4.
- `PYQ/DA2024.pdf` p. 16 (Q.26). Sets, the empty set, subsets and $A\subseteq B$ supported by `books/general_aptitude/Discrete Mathematics and Its Applications, 7th Ed. (Kenneth H. Rosen) (z-library.sk, 1lib.sk, z-lib.sk).pdf` (Grossman's *Student's Solutions Guide*), pp. 59–62 (§2.1). Union, intersection and difference on pp. 62–64 (§2.2). Relations, tuples and attributes supported by Silberschatz pp. 97–100 (§3.1). Project, union, set difference and the two union-compatibility conditions on pp. 101–104 (§3.2.1), set intersection on p. 111 (§3.2.3). Chapter 3 Exercises on pp. 139–143. The subset test "$A\subseteq B$ exactly when $A\setminus B=\emptyset$" is stated in the reading with a Just look box from the definitions. Practice 1–4 and all checks are original, with names and tables different from the exam (*Course*/*Lecture*/*Lab*, *Driver*/*Bus*/*Truck*, *Student*/*Enrol*/*TA*, *Book*/*Reserve*, *Loan*).
- `PYQ/DA2025.pdf` p. 31 (Q.59). The Sandwich Theorem (Theorem 4) and Example 11 supported by `books/calculus_and_optimization/Thomas Calculus (Joel R. Hass, Christopher D. Heil etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 70–71 (§2.2), with the limits of $\sin\theta$ and $\cos\theta$ used in check 18. Limits at infinity and $1/x\to0$ on pp. 102–104 (§2.6). Absolute value, distance and the triangle inequality on pp. 1071–1072 (Appendix A.1). Sigma notation and telescoping sums supported by Rosen and Grossman pp. 77–83 (§2.4). Exercises 2.2, "Using the Sandwich Theorem", Exercises 63 and 64 on p. 73 are Practice 1 and 2. Practice 3 ($|h(x)-h(y)|\le3|x-y|^{2}$, $h(2)=5$) and Practice 4 ($f(x)=2x$, the case $p=1$) are original. The reading's bound $C(b-a)^{p}/n^{p-1}$ is a general form derived in the reading; it is never applied to the exam data.
- `PYQ/DA2025.pdf` p. 15 (Q.25). Linear independence, span, basis, the standard basis and unique coordinates supported by `books/linear_algebra/Introduction to Linear Algebra, 4th edition (Gilbert Strang) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 179–185 (§3.5). Orthonormal vectors, $Q^{T}Q=I$ and the rotation matrix as an orthogonal matrix on pp. 241–242 (§4.4). Problem Set 3.5, Problem 9 on p. 190. Problem Set 4.4, Problems 1, 2 and 4 on p. 250 and Problem 10 ("orthonormal vectors are automatically linearly independent") on p. 251. Orthogonality, orthogonal matrices and Definition 3.9 (orthonormal basis) supported by `books/linear_algebra/Mathematics for Machine Learning (Marc Peter Deisenroth, A. Aldo Faisal etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, pp. 83–85 (§3.4–3.5). Practice 1 uses 4.4 #1, Practice 2 uses 4.4 #2 and #10, Practice 3 (the rotated pair, uniqueness) is original, Practice 4 uses 3.5 #9 with 4.4 #4(b).
- Official answer keys: [2026](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf) p. 2 was downloaded on 15 December 2026 and gives Q.61 "4 to 4". The [2024](https://gate2025.iitr.ac.in/doc/download/2024/DAFinalAnswerKey.pdf) and [2025](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf) keys did not download, so 2024 Q.26 (C), 2025 Q.59 (0) and 2025 Q.25 (B; D) were verified by direct working. No key appears in either PDF.

Each reading teaches every idea its four problems need. No check question uses exam data or names the exam question. None of the four questions has a figure, so there is no exam redraw; the three relations of 2024 Q.26 and the entity lists of 2026 Q.61 are set in the expression box of the question panel.

## Illustration sources

All generated images come from GPT Image through Codex (`codex exec -m gpt-6.1-terra -c model_reasoning_effort="low"`, one job per sheet). The prompts are the `textbook-designs/p_*.txt` files and the run logs are `textbook-designs/log_*.txt`. No generated image contains text; every label was added afterwards by `make_assets.py` or typeset by XeLaTeX. Exact diagrams are written by `make_tikz.py` as `assets/*.tikz.tex` and compiled by `make_assets.py`.

**Recovered sheets.** The parallel jobs saved through one shared scratch file, so the first copies of `cues-1.png` and `cues-4.png` were wrong. Each sheet was taken again from its own Codex session folder, `~/.codex/generated_images/<session>/`, and checked by eye:

| Sheet | Prompt | Session | File |
| --- | --- | --- | --- |
| `cover.png` | `p_cover.txt` | `01a279c8-a4f1-7b32-a276-95ff7dee4b67` | `exec-f03edbce-….png` |
| `interior-single.png` | `p_single.txt` | `01a279c8-a4f0-7363-a597-eb237f6414e9` | `exec-9412bec0-….png` |
| `interior-two-column.png` | `p_double.txt` | `01a279c8-a4ed-7d52-8328-c0b2b332be83` | `exec-cbd67921-….png` |
| `cues-1.png` | `p_cues-1.txt` | `01a279d1-7692-76e2-923c-5c00934f3d4e` | `exec-b2cc34e1-….png` |
| `cues-2.png` | `p_cues-2.txt` | `01a279d1-76c1-7d80-8644-2a4fbee3ec08` | `exec-543834b2-….png` |
| `cues-3.png` | `p_cues-3.txt` | `01a279d1-7652-7ce1-9f8d-c5c5ba192d85` | `exec-76d717b2-….png` |
| `cues-4.png` | `p_cues-4.txt` | `01a279d1-773e-7c73-a7b1-43a020303814` | `exec-9786aeec-….png` (of three versions, the one whose absolute-value cell shows two rulers from zero) |
| `cues-5.png` | `p_cues-5.txt` | `01a279d1-7654-7531-8c32-6146890ab8ed` | `exec-19fb3ef8-….png` (second version: clearer upper bound and dot product) |
| `cues-6.png` | `p_cues-6.txt` | `01a279d1-76f6-7ac0-8e64-4781463a8ef2` | `exec-3673cb4a-….png` |
| `cues-7.png` | `p_cues-7.txt` | `01a279d1-76b1-7931-8f96-12c564a8ed67` | `exec-d7373af1-….png` |
| `teach-A.png` | `p_teach-A.txt` | `01a279d1-7700-7001-b2be-e50f4970756a` | `exec-0a194aa0-….png` |
| `teach-B.png` | `p_teach-B.txt` | `01a279d1-7703-7962-92fb-652b46b7dbee` | `exec-3600578c-….png` |

Run future fix-up jobs one at a time, or name a separate scratch path in each prompt.

| Embedded image | Source | Verification |
| --- | --- | --- |
| [Patient entity set](assets/setup-patient.png) | TikZ | Rectangle *patient*; ellipses *pid* (underlined), *pname*, *city*; double ellipse *phone*. Legend: underline = primary key, double ellipse = multivalued. |
| [Teachers and clubs](assets/setup-clubs.png) | TikZ | Pairs t1–c1, t1–c2, t2–c2, t3–c3; c4 has no line. So *runs* is many to many, *club* participation partial, *teacher* participation total (checks 15–17). |
| [Folded teacher table](assets/setup-repeat-rows.png) | TikZ table | Rows (t1, Rao, c1), (t1, Rao, c2), (t2, Sen, c2), (t3, Iyer, c3); t1 rows shaded with the note "t1 twice: tid is no longer a key". "Rao" stored twice (check 24). |
| [Shop E-R diagram](assets/setup-shop.png) | TikZ | *customer* (cid, cname) – *places* (arrow to customer, double line from order) – *order* (oid, odate); *order* – *contains* (qty) – *product* (pcode, pname, double ellipse colour). 6 tables before combining, 5 after. |
| [Shop tables](assets/worked-shop.png) | TikZ, answers only | customer(cid, cname), order(oid, odate, cid), product(pcode, pname), product_colour(pcode, colour), contains(oid, pcode, qty): 5 tables. |
| [Venn diagram P, Q](assets/setup-venn-pq.png) | TikZ | $P=\{1,2,5\}$, $Q=\{5,6,8\}$, 5 in the overlap. |
| [Cover region](assets/look-cover-region.png) | TikZ | Circles A, B, C; only the part of A outside $B\cup C$ shaded, marked "must be empty". |
| [Course tables](assets/setup-course-tables.png) | TikZ tables | Course {C1, C2, C3}; Lecture (C1, R4), (C2, R7); Lab (C3, B2), (C2, B5). Union {C1, C2, C3}, difference with the union empty; intersection {C2}. |
| [Hops of g](assets/setup-hops.png) | TikZ | Partition 0, 1, 2, 3 of [0, 3]; $g=1,4,2,6$; hops +3, −2, +4 (sum 5 = 6 − 1; largest absolute hop 4). |
| [Bound bars](assets/look-bound-bars.png) | TikZ | $C=1$ on [0, 2]: for $p=2$ the bound $4/n$ gives 4, 2, 1.33, 1, 0.8, 0.67; for $p=1$ it stays 2. |
| [Line y = 5x](assets/setup-line.png) | TikZ | $g(x)=5x$ on [0, 1], dashed drop at $x=1$, $y=5$. |
| [Sandwich graph](assets/setup-sandwich.png) | TikZ | $2-x^{2}\le u(x)\le2+x^{2}$ with $u=2+0.7x^{2}\sin(330x)$ (degrees), which stays between the curves; all three meet at (0, 2). |
| [Orthonormal pair](assets/setup-q-pair.png) | TikZ | $q_1=(0.6,0.8)$, $q_2=(-0.8,0.6)$ on the unit circle with a right-angle mark. |
| [Skew basis](assets/setup-skew-basis.png) | TikZ | $v_1=(1,0)$, $v_2=(1,1)$, $v=(3,2)=1v_1+2v_2$ with the dashed path "1 step of $v_1$, 2 steps of $v_2$". |
| [Turned frames](assets/look-turned-frames.png) | TikZ | The standard pair turned by 0°, 30° and 60°; each pair at a right angle on the unit circle. |
| [Left over](assets/teach-left-over.jpg) | `teach-A.png`, top left | An empty basket beside a full basket: nothing left over. Label "nothing left over: A ⊆ B" added. |
| [Two hooks](assets/teach-two-hooks.jpg) | `teach-A.png`, top right | Every coat hangs on one of two hooks. Label "every coat on a hook: A ⊆ B ∪ C" added. |
| [Staircase](assets/teach-staircase.jpg) | `teach-A.png`, bottom left | One tall step beside many small steps. Label added. |
| [Squeeze](assets/teach-squeeze.jpg) | `teach-A.png`, bottom right | Two curved walls meeting at one red point. Label added. |
| [Split table](assets/teach-split-table.jpg) | `teach-B.png`, top left | A bag of several values turns into one header card and a stack of rows. Label added. |
| [Spotlight](assets/teach-spotlight.jpg) | `teach-B.png`, top right | A lamp lights one of three perpendicular rods. Label added. |
| [Box corner](assets/teach-box-corner.jpg) | `teach-B.png`, bottom left | Three perpendicular arrows and a fourth arrow that cannot be at a right angle to all three. Label added. `teach-B.png` bottom right is empty by design. |
| 56 definition cues in `assets/term-cues/` | `cues-1.png` to `cues-7.png` | Each cell checked against its prompt. Term labels added by `make_assets.py`. The *attribute* cue is used in both database readings. |

Cue cells, in reading order (row by row, left to right; the list is `textbook-designs/cue_plan.json`):

| Sheet | Prompt | Cells |
| --- | --- | --- |
| `cues-1.png` | `p_cues-1.txt` | 1 entity, 2 entity set, 3 attribute, 4 primary key, 5 single-valued attribute, 6 multivalued attribute, 7 E-R diagram, 8 relationship, 9 relationship set |
| `cues-2.png` | `p_cues-2.txt` | 1 one to one, 2 one to many, 3 many to many, 4 total participation, 5 partial participation, 6 table (relation), 7 atomic value, 8 first normal form, 9 functional dependency |
| `cues-3.png` | `p_cues-3.txt` | 1 superkey, 2 candidate key, 3 trivial dependency, 4 third normal form, 5 set, 6 subset, 7 empty set, 8 union, 9 intersection |
| `cues-4.png` | `p_cues-4.txt` | 1 difference, 2 tuple, 3 relation, 4 project, 5 union compatible, 6 absolute value, 7 distance, 8 triangle inequality, 9 partition |
| `cues-5.png` | `p_cues-5.txt` | 1 sigma notation, 2 telescoping sum, 3 upper bound, 4 limit as $n\to\infty$, 5 sandwich theorem, 6 vector, 7 zero vector, 8 dot product, 9 length |
| `cues-6.png` | `p_cues-6.txt` | 1 unit vector, 2 orthogonal, 3 orthonormal, 4 linear combination, 5 linearly independent, 6 linearly dependent, 7 span, 8 basis, 9 standard basis |
| `cues-7.png` | `p_cues-7.txt` | 1 orthonormal basis, 2 orthogonal matrix, 3–9 blank by design |

[Cover](textbook-designs/cover.png), [single-column reference](textbook-designs/interior-single.png) and [two-column reference](textbook-designs/interior-two-column.png) set the Day 1 identity: indigo, teal, coral and saffron on cream; XCharter body and math, Montserrat headings, Fira Mono code; coral kicker over an indigo title bar, lavender question panel, white check boxes with a coral rule and a saffron progress bar, pale teal answer panels, cream practice panel with a saffron rule. `cover.jpg` is made from `cover.png` by the builder.

## Rebuild the editions

From this folder:

1. `python make_assets.py` crops the sheets, adds labels, writes the TikZ sources (through `make_tikz.py`) and compiles the diagrams (needs Pillow, PyMuPDF and XeLaTeX).
2. `python build_textbooks.py` writes `day1_textbook.pdf` and `day1_textbook_adapt.pdf` with XeLaTeX and keeps the `.tex` files. It stops if a line is more than 1 pt too wide, if the checks of a reading are not numbered 1 to n, if a reading does not have exactly four practice problems, or if a **Check answers** block does not list exactly the checks of its topic in the delayed order.
