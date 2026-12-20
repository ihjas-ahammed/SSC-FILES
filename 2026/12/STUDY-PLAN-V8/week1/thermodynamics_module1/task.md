# Week 1, Thermodynamics Module 1 (special): sources, illustrations and build

## Local sources

The [index](index.md) lists every paper question with its map rank and page, the study pointers and every answer check.

| Use | Source | Pages |
| --- | --- | --- |
| Main text: thermodynamic limit, ideal gas, heat and heat capacity, zeroth law, first law, functions of state, $C_p-C_V$, reversibility, isothermal and adiabatic expansion, slopes (§§1.2–1.3, 2.1–2.2, 4.1, 11.1–11.3, 12.1–12.4 and the exercises) | Blundell & Blundell, *Concepts in Thermal Physics*, [textbook cutout](../../sem6-physics/thermodynamics/thermodynamics-textbook-module-1.pdf) | all 27 pages |
| Toolkit, extra sections (§§1.4, 4.2–4.6, 12.4) and unique solved problems 1.1–1.12 | [Module 1 notes cutout](../../sem6-physics/thermodynamics/thermodynamics-module-1.pdf) | 58 pages |
| Older-syllabus language: system and surroundings, coordinates, hydrostatic system, walls, indicator diagram, external and internal work, expansivity and compressibility, reservoirs | Zemansky & Dittman, *Heat and Thermodynamics*, Ch. 1–5 (full book in `sem6-physics/thermodynamics/books/`) | §§1.1–1.10, 2.1–2.5, 3.1–3.6, 4.1–4.7, 5.6 |
| Ensembles (microcanonical, canonical, grand canonical) | Blundell §§4.3–4.6 (full book in the same folder) | — |
| Syllabus units | [syllabus](../../sem6-physics/thermodynamics/thermodynamics.pdf), Module I | Units 1–8 |
| Question map | [module1.md](../../phy/thermodynamics/module1.md) | all 127 entries |
| Past papers | 20 HTML papers in `pyq/phy/thermodynamics/` | linked in the index |

Left out as multi-module (listed in the index): entropy, the lapse rate, Joule expansion, phase space, Maxwell-relation proofs, kinetic-theory $U=\tfrac32RT$, conduction and the Clausius statement.

## Illustrations

- New for this book, made with GPT Image through `codex exec -m gpt-6.1-terra -c model_reasoning_effort="low"`, one job per image, run in parallel: a 3×3 cue sheet `fig-cues-K1` (extensive split box, specific heat, triple-point cell, mechanical and chemical equilibrium, microcanonical boxes, grand canonical mesh cubes, coin macrostate tray, latent heat), a 2×2 sheet `fig-sheet-S1` (burst tyre, air-conditioned room, water boiling under a loaded piston, zeroth law with a thermometer), the cover and two layout references. Prompts: `textbook-designs/p_*.txt`. Every cell was checked before use; none contains text.
- Reused from the Week 1 drafts, where they were made for the same thermodynamics topics: old Day 2 cue sheets 5–8 and scene sheets E–I, old Day 1 cue sheets 3–4 and scene sheets E–F, and the Day 2 sheets `fig-cues-N2` and `fig-sheet-R`. 81 pictures in all, 9 from new cells.
- [figlabels.py](figlabels.py) maps each `@ cue`, `@ example` and `@ wide` name to a panel. Eleven cues are parts of one cell (open, closed and isolated vessels; adiabatic and diathermic walls; isochoric and isobaric vessels; reversible and irreversible tracks; monatomic and diatomic molecules); their `CROPBOX` fractions were set on 0.1-step grid previews. Tall crops are padded sideways by the builder so no cue picture is taller than it is wide. No picture carries a label.
- [plots.py](plots.py) draws 18 exact figures with TikZ/pgfplots, computed from $pV=$ const and $pV^\gamma=$ const: thermalization curves, the gas-thermometer lines meeting at $-273.15\,^\circ$C, the $N=10$ multiplicity bars, two integration paths, the piston, the indicator diagram, a cycle, two paths between the same states, isobaric and isochoric lines, four processes from one state, isotherms, the isothermal work area, an adiabat crossing isotherms, the work by four routes, an adiabatic-then-isothermal pair of steps, the isotherm and adiabat slopes at one point, and a tangent. These are the figures a student may need to redraw.
- [stems.py](stems.py) puts the given data of 4 exam stems (C 20658 Q.16, C 40625 Q.17, D 12653 Q.17, C 80281 Q.26) in aligned expression boxes, worded as printed.
- [Definition cue sheets](textbook-designs/definition-cues.pdf): 10 pages, one picture for every bolded term.

## Design

Palette: crimson headings and question bar, mustard rules, olive labels and header rule, pale-crimson question tint. Body type Erewhon, headings Chivo. The cover shows a glass vessel of gas over a flame with a thermometer and a crimson-and-mustard ribbon. The Nuclear book used violet, copper and sea green with IBM Plex.

## Build

Run `python -B build_textbooks.py` inside this folder. It needs XeLaTeX with pgfplots (fillbetween library), booktabs, colortbl, adjustbox, Erewhon and Chivo, and the Python packages beautifulsoup4, mistune 3, PyMuPDF, Pillow and NumPy. It writes `../thermodynamics_module1.pdf` and `../thermodynamics_module1_adapt.pdf` and stops unless:

- the index has 54 merged groups and 127 paper questions, and every group appears in exactly one reading;
- each question is found on the page the index gives;
- each reading has one practice item per merged question;
- every figure has a drawing;
- every paper question has a month-and-year label and no "Also asked" list is printed;
- every cue and every example has at least one `@ check | …` line, each reading has a `### Check answers` block before Practice, and the number of answers equals the number of checks;
- no reading contains a "Worked example".

Builder changes from the Nuclear book: the question-number cell `.q-num-col` (D132542) is read; paper dates are read from titles such as "(November 2021, 2019–2020 Admissions)"; paper codes such as `D 93829-B` and `D132542` are accepted; tall picture crops are padded sideways. No progress bar or count is printed beside a check (create-day rule, 2026-12-20).
