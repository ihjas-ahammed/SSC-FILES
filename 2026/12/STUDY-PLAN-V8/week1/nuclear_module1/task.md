# Week 1, Nuclear Module 1 (special): sources, illustrations and build

## Local sources

The [index](index.md) lists every paper question with its map rank and page, the study pointers and every answer check.

| Use | Source | Pages |
| --- | --- | --- |
| Main text: constituents, size, mass, density, energy, charge, binding energy, packing fraction, angular momentum, moments, parity, statistics, nuclear force, Yukawa theory (§§1.1–1.10) | Mittal, Verma & Gupta, *Introduction to Nuclear and Particle Physics*, Ch. 1, [textbook cutout](../../sem6-physics/nuclear%20and%20particle%20physics/nuclear-and-particle-physics-textbook-module-1.pdf) | pp. 1–35 (PDF page = printed page) |
| Liquid drop model, mass formula, most stable isobar, shell model, square well, oscillator, spin–orbit, predictions, achievements and failures (§§2.1–2.3.6) | same, Ch. 2 | pp. 60–88 |
| Syllabus units | [syllabus](../../sem6-physics/nuclear%20and%20particle%20physics/syllabus.pdf), Module I | Units 1–7 |
| Question map | [module1.md](../../phy/nuclear%20and%20particle%20physics/module1.md) | all 88 entries |
| Past papers | 23 HTML papers in `pyq/phy/nuclear and particle physics/` | linked in the index |
| Readings 4–7 | [Day 2 readings](../day2/readings.md) (mass defect, calculations) and [Day 3 readings](../day3/readings.md) (binding-energy curve, separation energies) | reused with additions |

Outside the module and left out: §1.11 Bainbridge spectrograph, §1.12 Moseley's law, §2.4 Fermi gas model, §2.5 collective model. Measured values not in the textbook: the binding-energy curve points and the $A=64$ atomic masses (standard mass-table values), drawn in `plots.py`.

## Illustrations

- New for this book, all made with GPT Image through `codex exec`, one job per image, run in parallel: five 2×2 sheets (`fig-sheet-A` to `E`), six 3×3 cue sheets (`fig-cues-K1` to `K6`; K5 has four cells used, K6 holds the one-cue-per-form pictures), the cover and two layout references. Prompts: [prompts.md](textbook-designs/prompts.md). Every panel was checked before use. Panel E3 was not used: it paired a proton with a neutron, which contradicts the like-with-like pairing in the text; K5 cell 2 shows the right picture.
- Reused from Day 2: the binding-energy cue sheet `fig-cues-N1` and the balance sheet `fig-sheet-Q`, which belong to the reused readings 4–7.
- [figlabels.py](figlabels.py) maps each `@ cue`, `@ example` and `@ wide` name to a panel and holds the typeset labels. Labels were placed on 0.1-step grid previews and checked on the rendered pages.
- [plots.py](plots.py) draws 20 exact figures with TikZ/pgfplots from the readings' own numbers: head-on Rutherford scattering, the force geometry, packing fraction, the binding-energy curve, the current loop, multipole geometry, nuclear shapes, the nucleon–nucleon potential, pion exchange diagrams, the charged-sphere build-up, the mass-formula terms, odd- and even-$A$ mass parabolas, the $N$–$Z$ line of stability, last-neutron separation energies, the three shell-model wells, the full spin–orbit level scheme (its closures are checked against the magic numbers when the figure is built) and three filling diagrams. These are the figures a student may need to redraw.
- [Definition cue sheets](textbook-designs/definition-cues.pdf): 7 pages, one picture for every bolded term.

## Design

Palette: deep violet headings and question bar, copper rules, sea-green labels and header rule, pale-violet question tint. Body type IBM Plex Serif, headings IBM Plex Sans. The cover shows violet shelves, a sea-green binding-energy ribbon and a half-translucent nucleus. Day 3 special used burgundy, sand and teal with XCharter and Archivo.

## Build

Run `python -B build_textbooks.py` inside this folder. It needs XeLaTeX with pgfplots (and its groupplots library), booktabs, colortbl, adjustbox and IBM Plex, and the Python packages beautifulsoup4, mistune 3, PyMuPDF, Pillow and NumPy. It writes `../nuclear_module1.pdf` and `../nuclear_module1_adapt.pdf` and stops unless:

- the index has 39 merged groups and 88 paper questions, and every group appears in exactly one reading;
- each question is found on the page the index gives;
- each reading has one practice item per merged question;
- every figure has a drawing;
- every paper marker (`PAPER · Q.n · p. n`) appears exactly once in each PDF.
- every cue and every example has at least one `@ check | …` line under it, each reading has a `### Check answers` block before Practice, and the number of answers equals the number of checks;
- no reading contains a "Worked example".

GATE week 2 additions (2026-12-10): `stems.py` holds the 9 exam stems whose data go in an aligned expression box (`\ExprBox`); `@ just … @ end` blocks become Just look boxes (`\JustLook`, reasons with `\why{}`); check questions print as numbered "Check n" lines under their cue or example; bold words are coloured by role (`\DefTerm`, `\KeyTerm` for run-in step names that end in a full stop, `\WarnTerm` in Watch out boxes). In the two-column edition a cue picture is 33 mm wide with its labels; a break point after each wrapped picture lets a run of cues split across columns, and a display formula joins the paragraph above it, so no empty line opens it.

Builder changes from Day 3 and the Day 3 special: the reading header names a syllabus unit (`@ Unit 3: N11`) and the contents are grouped by unit; one course table in the index; the schematic file uses the book's font; wide pictures are 42% of the text width in the single-column edition.
