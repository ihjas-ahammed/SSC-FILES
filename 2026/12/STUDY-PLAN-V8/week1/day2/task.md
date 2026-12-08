# Week 1, Day 2 sources and illustration provenance

## Local sources

The [day index](index.md) gives the section split, every merged group, the paper files and the answer checks.

| Course | Textbook cutout | Used for section 2 |
| --- | --- | --- |
| Nanoscience and Technology | [Cutout](../../sem6-physics/nanoscience%20and%20technology/nanoscience-and-technology-textbook-module-1.pdf) | C&B §5.3.6(a)–(f) |
| Electronics II | [Cutout](../../sem6-physics/electronics%20ii/electronics-ii-textbook-module-1.pdf) | Mehta §§9.1–9.6 |
| Thermodynamics | [Cutout](../../sem6-physics/thermodynamics/thermodynamics-textbook-module-1.pdf), [notes](../../sem6-physics/thermodynamics/thermodynamics-module-1.pdf) | §§4.1, 11.1; Zemansky and Dittman for system and wall wording |
| Nuclear and Particle Physics | [Cutout](../../sem6-physics/nuclear%20and%20particle%20physics/nuclear-and-particle-physics-textbook-module-1.pdf) | Mittal, Verma and Gupta §§1.3–1.5 |

Much of the Nanoscience, Electronics and Thermodynamics text comes from the checked readings in [old_drafts](../old_drafts/), cut down to section 2. The Nuclear readings and the nanosheet passage are new. The other headings of section 2 are [carried to Day 3](../day3/carried.md).

## Illustrations

- New for this day: four 2×2 sheets (`fig-sheet-P` to `S`), two 3×3 cue sheets (`fig-cues-N1`, `N2`), the cover and two layout references, generated with GPT Image through `codex exec`. Prompts are in [prompts.md](textbook-designs/prompts.md).
- `reused-draft1-*` and `reused-draft2-*` are copies of checked sheets from the old drafts.
- [figlabels.py](figlabels.py) maps every pictured figure to a panel and holds the typeset labels.
- [schematics.py](schematics.py) draws the circuits, block diagrams and the STM as exam-style line diagrams. The three coupled amplifiers copy Mehta Figs 9.18, 9.24 and 9.28; their headings are now carried to Day 3. `fig-sheet-P` and `S` (3D circuit boards) are no longer used.
- [Definition cue sheets](textbook-designs/definition-cues.pdf).

## Build

Run `python -B week1/day2/build_textbooks.py` from the workspace root. It needs XeLaTeX with circuitikz, TeX Gyre Pagella and Source Sans Pro, `rsvg-convert`, and the Python packages beautifulsoup4, mistune 3, PyMuPDF and Pillow. It stops unless there are 21 merged questions covering 51 paper questions, each printed once, and the practice counts are 4 per merged Nanoscience question and 1 per merged question elsewhere.
