# Week 1, Day 1 (Semester IV): sources, illustrations and build

## Local sources

The [index](index.md) lists every paper question with its map rank and page, the study pointers and every answer check.

| Use | Source | Pages |
| --- | --- | --- |
| Electrodynamics I readings: vector operations, components, triple products, position and separation vectors (§§1.1.1–1.1.4) | Griffiths, *Introduction to Electrodynamics*, Ch. 1, [textbook cutout](../../../sem4-physics/electrodynamics%20i/electrodynamics-i-textbook-module-1.pdf) | PDF pp. 1–9 |
| Mechanics II readings: Kepler's laws, central forces, constant angular momentum, plane motion, Worked Example 10.1 (§§10.1–10.3); equal areas from §10.9 | Hamill, *Intermediate Dynamics*, Ch. 10, [textbook cutout](../../../sem4-physics/mechanics%20ii/mechanics-ii-textbook-module-1.pdf) (scanned) | PDF pp. 1–8 and 26–28 |
| Modern Physics readings: inertial frames, Galilean transformation, Examples 2.1–2.3, ether and Michelson–Morley (§§2.1–2.2, start of §2.3) | Krane, *Modern Physics*, Ch. 2, [textbook cutout](../../../sem4-physics/modern%20physics/modern-physics-textbook-module-1.pdf) | PDF pp. 2–7 |
| Question maps | [Electrodynamics I](../../../phy-4/electrodynamics%20i/module1.md), [Mechanics II](../../../phy-4/mechanics%20ii/module1.md), [Modern Physics](../../../phy-4/modern%20physics/module1.md) | section 1 entries |
| Past papers | 9 HTML papers in `pyq-4/` | linked in the index |

Prerequisites taught in Background boxes: polar-coordinate velocity and acceleration and the Lagrangian proof of constant $l$ (Mechanics I), the reduced mass, and the binomial approximation.

## Illustrations

- Made for this day with GPT Image through `codex exec`, one job per image, run in parallel: three 2×2 teaching sheets (`fig-sheet-A` to `C`, prompts `p_A`–`p_C.txt`), four 3×3 cue sheets (`fig-cues-K1` to `K4`, prompts `p_K1`–`p_K4.txt`), the cover and two layout references. Every cell was checked against its prompt before use. The pictures contain no text.
- [figlabels.py](figlabels.py) maps each `@ cue`, `@ example` and `@ wide` name to a panel and holds the typeset labels, placed on 0.1-step grid previews and checked on rendered pages.
- [plots.py](plots.py) draws 17 exact TikZ figures a student may need to redraw: vector addition and subtraction, dot and cross products, two 3D vectors, the parallelepiped, the separation vector (Fig. 1.14), the orbit plane (Fig. 10.2), a circular orbit, the ellipse with its foci and axes, the swept triangle, equal areas (sectors computed from Kepler's equation), a quarter orbit, two frames (Fig. 2.2), two cars, the wind triangle, the river race (Fig. 2.5), the interferometer beam diagram (Fig. 2.6) and the transverse light path.
- [models.py](models.py) holds the two original model questions (EM1, EM3) for Electrodynamics headings that no past paper asks about.
- [Definition cue sheets](textbook-designs/definition-cues.pdf): one picture for every bolded cue term.

## Design

Palette: cobalt headings and question bar, coral results and warnings, ochre-mustard rules and method notes, graphite text, ivory question tint. Body type Cochineal, headings and labels Montserrat. Math in Computer Modern with `mathrsfs` for the script separation vector. The cover shows clay axes, the Sun with an orbit, and an interferometer on a stone slab.

## Build

Run `python -B build_textbooks.py` inside this folder. It needs XeLaTeX with TikZ, booktabs, colortbl, adjustbox, mathrsfs, Cochineal and Montserrat, and the Python packages beautifulsoup4, mistune 3, PyMuPDF and Pillow. It writes `day1_textbook.pdf` and `day1_textbook_adapt.pdf` in this folder and stops unless:

- the index has 13 merged groups, 20 paper questions and 2 model questions, and every group appears in exactly one reading;
- each paper question is found on the page the index gives;
- each reading has one practice item per merged question;
- every figure has a drawing, every cue and example has a check question, and each Check answers block has one answer per check;
- each PDF prints 20 month-and-year labels, 2 "Model question" labels and no paper code;
- no reading contains a "Worked example", and XeLaTeX reports no missing character.

Builder changes from the Nuclear Module 1 book: readings are headed by course (`@ Mechanics II: M1, M2`); questions merge day-book style (first in full with its date, then "Also asked", each with its date, or "same wording"); the `qno` table layout of the 2026 papers is parsed; dates may be followed by an admission year in the paper title.
