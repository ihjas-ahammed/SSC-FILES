# Week 1, Day 2 (Semester IV): sources, illustrations and build

## Local sources

The [index](index.md) lists every paper question with its map rank and page, the study pointers and every answer check.

| Use | Source | Pages |
| --- | --- | --- |
| Electrodynamics I readings: ordinary derivatives, gradient, the del operator, divergence and curl (§§1.2.1–1.2.5, Figs 1.17–1.19, Examples 1.3–1.5) | Griffiths, *Introduction to Electrodynamics*, Ch. 1, [textbook cutout](../../../sem4-physics/electrodynamics%20i/electrodynamics-i-textbook-module-1.pdf) | PDF pp. 12–19 |
| Mechanics II reading 1: the two-body problem, centre of mass, reduced mass (§9.2, Eqs 9.1–9.6) | Kleppner and Kolenkow, *An Introduction to Mechanics*, in `../../../sem4-physics/mechanics ii/books/` (scanned) | PDF pp. 401–403 (printed 378–380) |
| Mechanics II reading 2: the equations of motion in polar form, constant $l$, the Lagrangian route (§10.4, Eqs 10.1–10.8, Exercises 10.5–10.7) | Hamill, *Intermediate Dynamics*, Ch. 10, [textbook cutout](../../../sem4-physics/mechanics%20ii/mechanics-ii-textbook-module-1.pdf) (scanned) | PDF pp. 8–11 (printed 243–246) |
| Modern Physics readings: Einstein's postulates, time dilation, length contraction (§§2.3–2.4 to velocity addition, Figs 2.8–2.13, Examples 2.4–2.7) | Krane, *Modern Physics*, Ch. 2, [textbook cutout](../../../sem4-physics/modern%20physics/modern-physics-textbook-module-1.pdf) | PDF pp. 7–13 (printed 31–37) |
| Question maps | [Electrodynamics I](../../../phy-4/electrodynamics%20i/module1.md), [Mechanics II](../../../phy-4/mechanics%20ii/module1.md), [Modern Physics](../../../phy-4/modern%20physics/module1.md) | section 2 entries |
| Past papers | 6 HTML papers in `pyq-4/` | linked in the index |

Prerequisites taught in Background boxes: partial differentiation and the chain rule (Mathematics), the polar velocity and acceleration from Day 1, Newton's third law for the two-body force, and the Lagrange equation from Mechanics I.

## Illustrations

- Made for this day with GPT Image through `codex exec -m gpt-6.1-terra -c model_reasoning_effort="low"`, one job per image, run in parallel: four 2×2 teaching sheets (`fig-sheet-A` to `D`, prompts `p_A`–`p_D.txt`), one 2×2 fix-up sheet (`fig-sheet-F`, `p_F.txt`) and one fix-up cue (`fig-cue-G`, `p_G.txt`), four 3×3 cue sheets (`fig-cues-K1` to `K4`, `p_K1`–`p_K4.txt`), the cover and two layout references. Every cell was checked against its prompt. Cells not used: K3 cells 1, 4 and 7 (a spring chain with no clear meaning, a radial arrow drawn for $\hat{\boldsymbol\theta}$, a balance with coins in place of a spring), K4 cell 5 (left empty for the TikZ Lorentz-factor graph) and K4 cell 8 (the moving ball squashed across its motion); F and G replace them. The pictures contain no text.
- [figlabels.py](figlabels.py) maps each `@ cue`, `@ example` and `@ wide` name to a panel and holds the typeset labels.
- [plots.py](plots.py) draws 19 exact TikZ/pgfplots figures a student may need to redraw: slow and fast slopes (Fig. 1.17), contours with gradient arrows, the hill example's contour map (computed ellipses), the radial gradient on a sphere, the vector functions of Figs 1.18 and 1.19, a pond velocity slice, the two-body vectors (Kleppner Fig. 9.1), orbits about the centre of mass, polar unit vectors, two radii of one orbit, the light clock at rest and moving (Krane Figs 2.8 and 2.9, with a numbered variant), the clock moving along its length (Fig. 2.10), contracted shapes (Fig. 2.11), the tilted rod (general and numbered) and the Lorentz factor.
- [models.py](models.py) holds the original model question MM8 for the Mechanics II polar-equations heading, which no past paper asks about.
- [Definition cue sheets](textbook-designs/definition-cues.pdf): one picture for every bolded cue term.

## Design

Palette: petrol-teal headings and question bar, raspberry results, warnings and practice numbers, saffron rules, slate text, pale sea-foam question tint; navy, green and rust callouts for Background, Method and Watch out, and a teal "See it" box. Body type Spectral, headings and labels Alegreya Sans. The cover shows a contoured clay hill with a gradient arrow, a paddlewheel in a whirlpool, an orbit round a star, a rocket and a light clock.

## Build

Run `python -B build_textbooks.py` inside this folder. It needs XeLaTeX with TikZ, pgfplots, booktabs, colortbl, adjustbox, mathrsfs, Spectral and Alegreya Sans, and the Python packages beautifulsoup4, mistune 3, PyMuPDF and Pillow. It writes `day2_textbook.pdf` and `day2_textbook_adapt.pdf` in this folder and stops unless:

- the index has 10 merged groups, 11 paper questions and 1 model question, and every group appears in exactly one reading;
- each paper question is found on the page the index gives;
- each reading has one practice item per merged question;
- every figure has a drawing, every cue and example has a check question, and the Check answers blocks hold exactly one answer per check, with the last block after Practice;
- each PDF prints 11 month-and-year labels, 1 "Model question" label and no paper code;
- no reading contains a "Worked example", and XeLaTeX reports no missing character.

Builder changes from Day 1: delayed answers (each topic's check answers come at the end of the next topic, the last topic's after Practice), a "See it" box (`@ point seeit`), summary cards (`@ card` … `@ end`), numbered lists that continue across blocks, hard line breaks for practice subparts, Greek letters from the exam HTML set in math (Spectral has no Greek), and `KEEP_TEX=<path>` to keep a copy of the last .tex.
