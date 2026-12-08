# Week 1, Day 2 sources and illustration provenance

## Local sources

The [day index](index.md) links all seven papers. It records the original page and study sections for each of the 62 questions. The syllabi and textbook cutouts are in [the course materials](../../../sem6-physics/).

| Course | Syllabus | Textbook cutout | Module 1 notes |
| --- | --- | --- | --- |
| Thermodynamics | [Syllabus](../../../sem6-physics/thermodynamics/thermodynamics.pdf) | [Textbook](../../../sem6-physics/thermodynamics/thermodynamics-textbook-module-1.pdf) | [Notes](../../../sem6-physics/thermodynamics/thermodynamics-module-1.pdf) |
| Electronics II | [Syllabus](../../../sem6-physics/electronics%20ii/electronics-ii.pdf) | [Textbook](../../../sem6-physics/electronics%20ii/electronics-ii-textbook-module-1.pdf) | [Notes](../../../sem6-physics/electronics%20ii/electronics-ii-module-1.pdf) |
| Nanoscience and Technology | [Syllabus](../../../sem6-physics/nanoscience%20and%20technology/nanoscience-and-technology.pdf) | [Textbook](../../../sem6-physics/nanoscience%20and%20technology/nanoscience-and-technology-textbook-module-1.pdf) | |

Several Day 2 Thermodynamics questions use the wording of Zemansky and Dittman: systems, macroscopic coordinates, walls, hydrostatic systems, internal and external work, and the copper and mercury problems. The cutout does not contain these sections, so the readings follow the full book: [Heat and Thermodynamics](../../../../../../TEXTBOOKS/Heat%20and%20thermodynamics%20%28M.%20W.%20Zemansky%2C%20Richard%20H.%20Dittman%29%20%28z-library.sk%2C%201lib.sk%2C%20z-lib.sk%29.pdf), §§1.1–1.5, 2.3–2.4, 3.1–3.2, 3.6 (book PDF pp. 25–31, 54–59, 71–73, 79–80; printed pp. 3–9, 32–37, 49–51, 57–58). Its §3.6 copper example prints $4.08\,$J. Its own data give $0.0408\,$J. Reading 15 and the answer checks use the correct arithmetic.

## Electronics I dependencies

- Current amplification factors $\alpha$ and $\beta$, CE connection, and leakage. Mehta & Mehta §§6.9, 6.11, book PDF pp. 192–198 (printed pp. 170–176). [Principles of Electronics](../../../../../../TEXTBOOKS/Principles%20of%20Electronics%20-%20EPP%20Nigeria%20%28VK%20Mehta%20Rohit%20Mehta%29%20%28z-library.sk%2C%201lib.sk%2C%20z-lib.sk%29.pdf)
- Load line and operating point. §§6.18–6.19, PDF pp. 212–216 (printed pp. 190–194). Chapter 6 review question 14 (PDF p. 246) is D 10246 Q.20 word for word.
- Voltage-divider bias. §7.13, PDF pp. 275–277 (printed pp. 253–255). D 10246 Q.28 uses the unloaded-divider approximation. The second-semester Electronics I paper also tests biasing. [Electronics I paper](../../../pyq/phy/electronics%20ii/APH2CJ101-PHY2CJ101-Electronics-I.html)
- Advantages of transistors over vacuum tubes. The book has no list. Reading 3 builds one from the absence of a heated filament and the solid crystal. Each item is checkable.
- Reactance, parallel resistance, logarithms, and resonance. Toolkit T1–T6, PDF pp. 4–5. [Electronics II Module 1 notes](../../../sem6-physics/electronics%20ii/electronics-ii-module-1.pdf)

## Illustration sources

- D 30587 Q.16 and D 30198 Q.26 use the SVG circuits from the local papers (p. 2 and p. 3). The builder converts them to vector PDF.
- Teaching figures come from nine GPT Image 2×2 sheets (`textbook-designs/fig-sheet-A.png` to `fig-sheet-I.png`). Definition cues come from eight 3×3 sheets (`fig-cues-1.png` to `fig-cues-8.png`). All were generated through Codex in a 3D clay style, in teal, saffron, plum and steel, with no text. [figlabels.py](figlabels.py) maps each figure to a panel and overlays typeset labels.
- The [definition cue sheets](textbook-designs/definition-cues.pdf) collect every bolded definition with its picture in reading order.
- The [design prompts](textbook-designs/prompts.md) record the cover, both layout references, and each sheet prompt.

## Build the editions

Run `python -B week1/day2/build_textbooks.py` from the workspace root. It needs XeLaTeX with Source Serif Pro and Fira Sans (both in TeX Live), plus beautifulsoup4, mistune 3, PyMuPDF and Pillow. The builder reads the [editable notes](readings.md), the index and the exam HTML, then builds both A4 editions. It stops if any of the 62 questions is missing or repeated. It also stops if a reading lacks exactly four practice items per Nanoscience question and one per Electronics or Thermodynamics question, or if any figure has no panel. The 68 practice questions are original and use data different from the paper problems.
