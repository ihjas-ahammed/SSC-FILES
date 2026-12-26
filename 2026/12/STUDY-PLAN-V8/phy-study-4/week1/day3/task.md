# Week 1, Day 3 (Semester IV): sources, illustrations and build

## Local sources

The [index](index.md) lists every paper question with its map rank and page, the study pointers and every answer check.

| Use | Source | Pages |
| --- | --- | --- |
| Electrodynamics I readings: product rules, second derivatives, line, surface and volume integrals, gradient theorem (§§1.2.6–1.3.3) | Griffiths, *Introduction to Electrodynamics*, Ch. 1, [textbook cutout](../../../sem4-physics/electrodynamics%20i/electrodynamics-i-textbook-module-1.pdf) | PDF pp. 20–30 |
| Mechanics II readings: effective potential energy and the radial equation (§§10.5–10.6, Exercise 10.10) | Hamill, *Intermediate Dynamics*, Ch. 10, [textbook cutout](../../../sem4-physics/mechanics%20ii/mechanics-ii-textbook-module-1.pdf) (scanned, read from page images) | PDF pp. 11–16 (printed 246–251) |
| Modern Physics readings: velocity addition and the relativistic Doppler effect (§2.4) | Krane, *Modern Physics*, Ch. 2, [textbook cutout](../../../sem4-physics/modern%20physics/modern-physics-textbook-module-1.pdf) | PDF pp. 13–16 (printed 37–40) |
| Question maps | [Electrodynamics I](../../../phy-4/electrodynamics%20i/module1.md), [Mechanics II](../../../phy-4/mechanics%20ii/module1.md), [Modern Physics](../../../phy-4/modern%20physics/module1.md) | §§1.2.7–1.3.3, 10.5–10.6, 2.4 |
| Past papers | 5 HTML papers in `pyq-4/` | linked in the index |

Prerequisites taught in the readings: the ordinary product rule, mixed partial derivatives, the fundamental theorem of calculus, the chain rule $\ddot r=v\,dv/dr$, the binomial approximation, and from Day 2 the gradient, divergence, curl, angular momentum in polar form, time dilation and length contraction.

## Illustrations

- GPT Image through `codex exec -m gpt-6.1-terra -c model_reasoning_effort="low"`, one job per image, run in parallel: three 2×2 teaching sheets (`fig-sheet-A` to `C`), five 3×3 cue sheets (`fig-cues-K1` to `K5`), two single cues (`fig-cue-G`, and `fig-cue-H` replacing a wrong flux cell), the cover and two layout references. Each prompt is the matching `p_*.txt` in `textbook-designs/`. The pictures contain no text.
- [figlabels.py](figlabels.py) maps each `@ cue`, `@ example` and `@ wide` name to a sheet cell. Cell 1 of K3 and cell 3 of K2 (its arrow ran along the surface) are not used.
- [plots.py](plots.py) draws 23 exact TikZ/pgfplots figures a student may need to redraw: the five second derivatives, field and path sketches, the box with outward normals, gradient paths, the effective potential and energy diagrams (Hamill Figs 10.4, 10.5), the four conic orbits, the solution route, the timing device (Krane Fig. 2.14), the velocity-addition graph, the Doppler source (Fig. 2.16) and the Doppler ratio graph.
- [models.py](models.py) holds the model questions MM10 and PM9.
- [Definition cue sheets](textbook-designs/definition-cues.pdf): one picture for every bolded cue term.

## Design

Palette: deep indigo headings and question bar, vermilion results and practice numbers, moss olive rules, pale lavender question tint; navy, green and rust callouts, indigo "See it" box. Body type Libertinus Serif, headings and labels Fira Sans.

## Build

Run `python -B build_textbooks.py` inside this folder. It needs XeLaTeX with TikZ, pgfplots, booktabs, colortbl, adjustbox, mathrsfs, Libertinus Serif and Fira Sans, and the Python packages beautifulsoup4, mistune 3, PyMuPDF, Pillow and numpy. It writes `day3_textbook.pdf` and `day3_textbook_adapt.pdf` and stops unless the question counts, pages, practice counts, figure names, check answers, date and model labels and missing-character checks all pass (the same checks as Day 2, with 8 merged, 6 paper and 2 model questions).
