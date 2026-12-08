# Week 1, Day 1 sources and illustration provenance

## Local sources

The [day index](index.md) links all eight papers and records the original page and concept sections for each of the 62 questions. The syllabus and textbook cutouts are in [the course materials](../../../sem6-physics/).

| Course | Syllabus | Textbook cutout | Module 1 notes |
| --- | --- | --- | --- |
| Thermodynamics | [Syllabus](../../../sem6-physics/thermodynamics/thermodynamics.pdf) | [Textbook](../../../sem6-physics/thermodynamics/thermodynamics-textbook-module-1.pdf) | [Notes](../../../sem6-physics/thermodynamics/thermodynamics-module-1.pdf) |
| Electronics II | [Syllabus](../../../sem6-physics/electronics%20ii/electronics-ii.pdf) | [Textbook](../../../sem6-physics/electronics%20ii/electronics-ii-textbook-module-1.pdf) | [Notes](../../../sem6-physics/electronics%20ii/electronics-ii-module-1.pdf) |
| Nanoscience and Technology | [Syllabus](../../../sem6-physics/nanoscience%20and%20technology/nanoscience-and-technology.pdf) | [Textbook](../../../sem6-physics/nanoscience%20and%20technology/nanoscience-and-technology-textbook-module-1.pdf) | |

## Electronics I dependencies

- BJT junction bias, active-region action, terminal currents, common-emitter current gain and output characteristics. Mehta & Mehta §§6.4–6.5, 6.11, 6.13, PDF pp. 187–189, 197–200, 206–207 (printed pp. 165–167, 175–178, 184–185). [Principles of Electronics](../../../../../../TEXTBOOKS/Principles%20of%20Electronics%20-%20EPP%20Nigeria%20%28VK%20Mehta%20Rohit%20Mehta%29%20%28z-library.sk%2C%201lib.sk%2C%20z-lib.sk%29.pdf)
- Faithful amplification, bias stability, and loaded versus unloaded voltage-divider analysis. Mehta & Mehta §§7.1–7.5 and 7.13, PDF pp. 249–255, 275–277 (printed pp. 227–233, 253–255). The second-semester Electronics I paper also tests transistor biasing. [Electronics I paper](../../../pyq/phy/electronics%20ii/APH2CJ101-PHY2CJ101-Electronics-I.html)
- Ohm’s law, Kirchhoff’s laws, dividers, parallel resistors, series capacitors, reactance, resonance, and port power. Toolkit T1–T6, PDF pp. 4–5. [Electronics II Module 1 notes](../../../sem6-physics/electronics%20ii/electronics-ii-module-1.pdf)

## Illustration sources

- D 10684 Q.15 uses the SVG circuit from the local paper on p. 2, followed by its two subparts from p. 3.
- The teaching figures are original vector schematics associated with definitions and worked examples. The [definition cue sheets](textbook-designs/definition-cues.pdf) collect the definition visuals in reading order.
- A generated 2×2 sheet supplies the tunnelling tip, capacitor plates, weighted piston, and vial in a water bath. The builder crops them beside the matching Reading passages. [Teaching sheet](textbook-designs/teaching-sheet.png)
- The [design prompts](textbook-designs/prompts.md) link the generated cover art and both interior layout references.

## Build the editions

Run `python -B week1/day1/build_textbooks.py` from the workspace root with XeLaTeX and the Python packages named in the [builder](build_textbooks.py). It reads the [editable notes](readings.md), the index, and the exam HTML, then builds the two A4 editions. The 24 practice questions are original and use data distinct from the paper problems.
