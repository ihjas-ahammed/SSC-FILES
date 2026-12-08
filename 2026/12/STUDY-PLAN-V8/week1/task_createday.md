# Create a daily FYUG Physics textbook

Start with the [study-index workflow](dayindex.md), the [Module 1 maps](../phy/), and earlier day indexes. Keep the readings and source map together in the day folder.

## Schedule the questions in rounds

- Start with the four available Module 1 maps for Thermodynamics, Electronics II, Nanoscience and Technology, and Nuclear and Particle Physics. Bring the other Semester VI courses into later rounds when their question maps are ready.
- When the day already has an approved question list, use every indexed question. When selecting a new set, consider the next eligible entries and group them by a genuine link in reasoning, topic, or prerequisite depth.
- Check earlier day indexes using paper code, exam session, question-paper ID, and question number. Include the admission scheme where needed. Skip duplicates and note any skip that affects the set.
- Plan only the requested day. In `dayN/index.md`, record the selection rationale, exact PYQ location, concept sections, PDF and printed pages, and exercise numbers. List exact paths and page ranges in `dayN/task.md`.

## Day size: two headings per course

Long days were too much to study.

- A day has exactly **two headings (readings) per course**: Nanoscience and Technology, and the three majors (Electronics II, Thermodynamics, Nuclear and Particle Physics).
- Split each course's Module 1 teaching hours into five sections along syllabus unit edges, and divide the section into headings. Give the day the first two.
- Note the remaining headings in the next day's folder (`day<N+1>/carried.md`, with their questions, answer checks and any written text). The next day takes them first. Do not build the next day until asked.
- Include a question when it needs that section and nothing later. Earlier sections may be prerequisites, but skip questions that need only earlier sections.
- Merge similar questions: print one in full and list the others under it. Count practice per merged question: 4 for Nanoscience, 1 for each major.

## Circuits and two-column layout

Draw every circuit and block diagram with standard symbols (circuitikz/TikZ, see `day2/schematics.py`), copying the textbook's circuit, so a student can reproduce it in the exam. Never use rendered or 3D circuit pictures.

In the two-column edition, wrap text beside and under small pictures, set it ragged-right, keep inline formulas whole, and leave labels off thumbnails.

## Never follow make-review

This workflow never follows the make-review workflow (`createreviewbooklet.md`, `make_review_default.md`) or its notes. A day's `review.md` holds notes for the review booklet; use it only when the user asks to rebuild that day's textbook from it. Do not copy review guidance, flagged problems, or worked PYQ solutions into the day's readings, index, or this file.

## Prepare the readings

1. Open the local university paper under `pyq/phy/` and transcribe the entire question, including all subparts, options, equations, units, and figures. Figures inside the question may be cropped, regenerated with GPT Image, or redrawn. Compare any replacement with the rendered original before using it, and verify the answer privately for the index.
2. Read the relevant textbook and supporting pages individually. Extract text by page, use OCR for scanned pages, and compare ambiguous symbols, wording, or formatting against the rendered source. Check a related exercise set for each topic. Where the supplied text lacks suitable exercises, use a short original practice set and identify that choice in the index.
3. Write self-contained Markdown notes in the day folder. Use topic headings, keep the relevant textbook wording in selected excerpts, and integrate supporting explanations in reading order, use ASD-STE100 style without calling it out in the reading, and preserve the relevant information when editing OCR text. Repair the line breaks and equations, use LaTeX delimiters for math, and preserve code as code. Keep book names, source page numbers, and exercise identifiers in the index or source map, outside the reading notes. Use figures that teach a specific concept.
4. Present each reading as **Previous-year question**, **Reading**, and **Practice**. Keep textbook worked examples that teach a method. Keep the PYQ worked solution and answer key outside both student PDFs.
5. Number the practice problems consecutively within each reading, starting at 1. Use a numbered list in the Markdown and preserve the numbering in both PDFs, including when the textbook presents the problems as bullets. Give each practice problem its own setup and all the information it needs. Put any shared reference table before the problems that use it.
6. For Electronics II, check the relevant Electronics I dependencies before drafting. Teach the circuit laws, transistor action, current relations, bias assumptions, device limits, and component behavior needed by that day's questions. Put the dependency where it is first used and cite its local source in the source map.

## Illustrate the bolded definitions

After drafting the notes, list every bolded term with a definition in the readings. Include bolded synonyms. Use bolded exam instructions and labels such as “Worked example” as ordinary text emphasis.

1. Create a set of 3×3 image sheets in reading order, with one cell per term. Give every cell a pictorial representation that shows the meaning through objects, diagrams, or visual relationships. Use text, numbers, and formulas as labels or annotations. A text-only example, equation, or symbol rendered into an image file does not satisfy this step. Use precise drawn diagrams for notation, counts, or geometry that require exact placement. Leave unused cells blank on the final sheet.
2. Label each cell with its term and leave clear gutters. Review every populated cell before saving the sheets. If a cell relies entirely on words or notation to explain the term, redraw it as a concrete visual example before cropping. Crop each approved visual into its own image and give it descriptive alternative text. Keep the crop with the definition in the Markdown and display it on the left side of that definition (large enough for clear visibility, e.g., ~20–24 mm wide) in both PDF editions.
3. Match the bolded term list against the crops. Check each crop against its definition and verify that the picture itself communicates the example or relationship. Render both editions and check that each cue is readable at print size and stays on the same page and in the same column as its definition. Adjust the layout around the cues to prevent short spillover pages.

## Figures are GPT Image sheets with typeset labels (lessons from Day 1)

Hand-coded SVG/matplotlib figures look like code and were rejected. Teaching figures such as graphs, waveforms and physical scenes come from GPT Image 2×2 sheets. Circuits and block diagrams are the exception: draw them as described in "Circuits and two-column layout".

1. Batch the figures into 2×2 sheets, four per sheet, grouped by reading. Run all sheets in parallel (`codex exec` with the built-in image tool, one background job per sheet). Ask for premium 3D clay-render, studio-lit physical-object scenes (chunky rod axes with cone arrowheads, glossy ribbon curves) with no frames, wide gutters, and **no text, letters, numerals or labels**. Flat 2D line charts and thin vector-style lines look like code and are rejected.
2. Describe each picture's geometry exactly: which curve is steeper, which way each current arrow points (NPN: base and collector currents enter, emitter current leaves), what is open or closed. Look at every panel before use. Regenerate in a fix-up sheet when a panel is wrong (Day 1: a bumpy matching curve and a wrong-direction collector arrow). Do not fix errors by editing the picture.
3. Never let the image model write labels or equations. Put every label and formula in `figlabels.py` as LaTeX (`$R_C$`, `$V_{CC}$`, `$A_{\rm mid}/\sqrt2$`, `$\psi''$`), positioned by x/y fractions of the inset-cropped panel. The builder overlays them with TikZ so fractions, subscripts and primes are real math. Check coordinates against a 0.1-step grid preview of each panel.
4. Turn every paragraph that defines a bolded term into a one-line `@ cue name | paragraph` and map the cue to a cell of a 3×3 definition-cue sheet (`fig-cues-N.png`, entries like `"d-name": ("K1", 0)` in `figlabels.PANELS`, no label overlay needed). Generate the 3×3 sheets in parallel with the 2×2 sheets. Do this as you write the readings, so no bolded definition lacks a picture. Map each `@ cue`, `@ example`, and `@ wide` name in the readings to a sheet panel in `figlabels.PANELS`. Reuse a panel for a repeated concept with a different label set (for example the load line with symbols, then with numbers).
5. Keep exact exam figures from the paper. Keep a vector drawing only where a student must read exact values off it.

## Teach from scratch, in this order

Apply to every cluster, not only the ones a review names.

- Introduce each term on the page where it first appears, before any equation that uses it. Show the labelled diagram and explain what changes, then give the equation, then the practice.
- Show every derivation itself, not a list of steps: write the set-up, each boundary or loop equation as a displayed equation, the algebra line by line, and the result, then give the shortcut. Name each step in bold. Number the equations that later lines use. Never replace the algebra with a sentence that says it can be done.
- Define every current, voltage, gain, and symbol with units before use (for transistors: terminals, junctions, bias, regions, I_B, I_C, I_E, α, β, I_CBO).
- Show why a boundary condition holds, not only that it holds.
- Put a note when the full derivation may not be examinable and ask the teacher.

## Review the reading after drafting

Apply general teaching feedback from earlier day reviews to the newly scheduled questions. Leave topic-specific follow-ups, flagged problem numbers, and solution reviews for the separate review textbook. Place a labelled figure beside each complex concept that depends on a graph, geometry, or changing state, and tie its labels to a worked example.

1. Read the completed day straight through from each PYQ stem to the last practice item. Mark any term, symbol, figure label, algorithm step, or piece of notation that the reading uses before teaching it. Check the additions themselves for further unexplained terms.
2. Reopen the supplied textbooks, including earlier sections and other listed supporting books. Bring in the shortest relevant definition or example, preserving textbook wording where it reads clearly. Introduce it in the main reading before its first explanatory use. Keep the exam wording, subparts, options, units, and equations as printed. Put source page references and figure provenance in the day index or source map.
3. Define each symbol and its units before using a formula. State the sign convention and any approximations. For a circuit, graph, or apparatus, identify the parts and explain what the labels represent.
4. Work through each previous-year question and each practice problem using only its stated data and the reading. Check the required definitions, circuit conventions, assumptions, formula rearrangements, unit conversions, interpretation of results, and each subpart. Add missing information to the reading before the learner needs it. Demonstrate each method in a worked example with different values and keep answer checks outside the student PDFs.

## Design and build

1. Use **GPT Image for a fresh cover and original interior design every new day**. The visual identity should change in palette, typography, or composition. Generate one single-column and one two-column layout reference for the same day. Use that day’s cover for both editions. Save final references in `textbook-designs/`.
2. Read the draft and identify places where the learner needs to see a spatial arrangement, a process, or a physical constraint. Generate those views in a **2×2 GPT Image teaching sheet** with generous centre gutters. Crop the four checked panels and place each beside the passage it explains. Use exact diagrams where scale, symbols, or circuit connections matter. Preserve exam figures from the paper or verify a redraw against it. Record the prompt, panel placement, and figure provenance.
3. Reproduce the reference designs in typeset pages using the verified Markdown as content. Preserve readable equations, monospaced code, and correctly scaled figures. Use comfortable, readable typography across both editions (e.g., `~10.5–11 pt` body and `~9–10 pt` tables/code/drills in single-column; `~9.5–10 pt` body and `~8.5–9.2 pt` tables/code/drills in two-column) rather than shrinking text to cram pages. Create `dayN_textbook.pdf` and `dayN_textbook_adapt.pdf`. Use a LaTeX compiler if available and keep editable source when producing it. ReportLab and MathJax are options for page composition and equations.
4. Render both PDFs page by page. Check the cover, gutters, text size, reading order, figure legibility, and breaks around headings, code, tables, and exercises. Fix large gaps and short spillover pages. Pair a figure with the small block it explains when that saves room at a readable size. Let longer lessons flow onto the following page where needed. Compare the question stems, subparts, options, and figures with the exam pages. Confirm that both student PDFs contain all selected readings and that the worked PYQ solutions are in the review material.
5. Inspect the PDF streams for size. Recompress the cover and color illustrations at their native dimensions where possible. Keep the text and formula streams lossless. Reopen the final copies, check page counts and bookmarks, and report the sizes.
6. Ensure every worked example has a cropped 2×2 teaching panel or precise diagram paired alongside (at left) it (or beneath it in two-column layouts), and blend useful explanatory diagrams directly between solution steps whenever visual intuition clarifies a derivation or trace. Reuse a matching 3×3 cue if it teaches the same point as a second illustration. Keep any figure the textbook passage explicitly refers to.
7. Make sure there is no overflow error between columns.
8. In the two-column student edition, fill the left column to the available page depth before flowing into the right column. Let readings continue across columns and pages. Allow only the space required to keep a heading with the next block or to keep a question, figure, or example intact. Avoid balancing both columns at the end of each reading. Inspect the reading order in the rendered PDF.
9. Use labeled, colored emphasis for specific learning points. Use navy for prerequisite concepts, green for methods and formula selection, and rust for checks and common mistakes. Keep the body text dark and make each point identifiable by its label when printed in grayscale.


New notes:

1. There must be exactly 4 practice question for 1 nano
2. There must be exactly 1 practice qyestion for 1 electro, thermo pyq (ie as much as practice as pyq)

Make sure the Reading has everything needed to answer the questions inc. practice
