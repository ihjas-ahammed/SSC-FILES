# Week 1, Day 3 sources and illustration provenance

## Local sources

The [day index](index.md) gives the headings, every merged group, the paper files and the answer checks.

| Course | Textbook cutout | Used for Day 3 |
| --- | --- | --- |
| Nanoscience and Technology | [Cutout](../../sem6-physics/nanoscience%20and%20technology/nanoscience-and-technology-textbook-module-1.pdf) | C&B §5.3.6(h)–(i): PDF pp. 31–34, printed 102–105, scanned (read from rendered pages). Kulkarni §1.5: PDF p. 38, printed p. 21. C&B Exercises 17–18 on PDF p. 35. |
| Electronics II | [Cutout](../../sem6-physics/electronics%20ii/electronics-ii-textbook-module-1.pdf) | Mehta §§9.5, 9.7, 9.8 (printed = PDF + 285); §8.4 for the CE stage |
| Thermodynamics | [Cutout](../../sem6-physics/thermodynamics/thermodynamics-textbook-module-1.pdf), [notes](../../sem6-physics/thermodynamics/thermodynamics-module-1.pdf) | Blundell §§1.3, 2.2, 4.2–4.6, 11.1 |
| Nuclear and Particle Physics | [Cutout](../../sem6-physics/nuclear%20and%20particle%20physics/nuclear-and-particle-physics-textbook-module-1.pdf) | Mittal, Verma and Gupta §§1.5.1, 1.5.3, 1.5.4 (PDF = printed) |

The six Electronics, Thermodynamics and Nuclear readings are the checked texts [carried from Day 2](carried-readings.md). Day 3 adds a CE-stage background box (Electronics I: $I_C\approx\beta I_B$, $\Delta V_C=-\beta R_C\Delta I_B$) to the RC-coupled reading and a binding-energy recap to the binding-energy curve reading. The two Nanoscience readings are new.

## Illustrations

- New for this day: one 2×2 sheet (`fig-sheet-U`: exciton in a crystal, band gaps of a bulk crystal and a nanocrystal, ball in a groove, two shifted transmittance edges), one 3×3 cue sheet (`fig-cues-N3`: hole, effective mass, exciton, Mott–Wannier, Frenkel, reduced mass, exciton Bohr radius, confinement, blue shift), the cover and two layout references. All made with GPT Image through `codex exec`, one job per image, in parallel. Prompts: [prompts.md](textbook-designs/prompts.md).
- Every other picture is a checked Day 2 sheet, used in place from [day2/textbook-designs](../day2/textbook-designs/); [figlabels.py](figlabels.py) points at those files instead of copying them.
- The quantum-dot vials and the bulk-to-dot table are reused draft panels (`reused-draft2-fig-sheet-I` panel 4, `reused-draft2-fig-cues-1` panel 5).
- [schematics.py](schematics.py) is a copy of Day 2's: the RC-coupled amplifier (Mehta Fig. 9.18), the cascade block and the coupling symbols.
- Labels were placed on 0.1-step grid previews and checked on the rendered pages.
- [Definition cue sheets](textbook-designs/definition-cues.pdf).

## Design

Palette: pine-green headings and question bar, amber rules and question tint, slate-blue labels, from the GPT Image layout references. Body type Libertinus Serif, headings Inter. Day 2 used indigo, coral and sage with TeX Gyre Pagella and Source Sans Pro.

## Build

Run `python -B week1/day3/build_textbooks.py` from the workspace root. It needs XeLaTeX with circuitikz, booktabs, colortbl, Libertinus and Inter, `rsvg-convert`, and the Python packages beautifulsoup4, mistune 3, PyMuPDF and Pillow. It stops unless there are 12 merged questions covering 32 paper questions, each printed once, and the practice counts are 4 per merged Nanoscience question and 1 per merged question elsewhere. Day 3 adds Markdown tables to the builder and accepts "—" as a map rank for a borderline question.
