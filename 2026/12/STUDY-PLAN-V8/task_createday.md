# Create a daily FYUG Physics textbook

Start with the [study-index workflow](week1/dayindex.md), the [Module 1 maps](phy/), and earlier day indexes. This one file covers every week; day folders are `week<W>/day<N>/`. Keep the readings and source map together in the day folder.

The rules marked *(from GATE week 2)* were taken from `../STUDY-PLAN-GATE-V1/dec/stage1/task_createday.md` on 2026-12-10 and adapted for physics. Where the two files disagree, this file wins: practice counts, full derivations and the two-headings day size stay as written here.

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
- A "special" book (for example `nuclear_module1`) may cover a whole module when the user asks. It is full module notes, not a question-based book: print **every** question in full, with no "Also asked" list. Where two papers use identical wording, print it once with both month-and-year labels. Practice counts still follow the merged groups. Every other rule applies.

## Circuits and two-column layout

Draw every circuit and block diagram with standard symbols (circuitikz/TikZ, see `week1/day2/schematics.py`), copying the textbook's circuit, so a student can reproduce it in the exam. Never use rendered or 3D circuit pictures.

In the two-column edition, wrap text beside and under pictures, set it ragged-right, and keep inline formulas whole.

## Never follow make-review

This workflow never follows the make-review workflow (`week1/createreviewbooklet.md`, `week1/make_review_default.md`) or its notes. A day's `review.md` holds notes for the review booklet; use it only when the user asks to rebuild that day's textbook from it. Do not copy review guidance, flagged problems, or worked PYQ solutions into the day's readings, index, or this file.

## Prepare the readings

1. Open the local university paper under `pyq/phy/` and transcribe the entire question, including all subparts, options, equations, units, and figures. *(From GATE week 2.)* Redraw every figure inside the question in the day's design (TikZ or another exact vector redraw, in the day's palette and fonts, with typeset labels). Never print a crop of an exam paper or a textbook page in either student PDF. Compare the redraw with the rendered original (every shape, label position, value, axis, tick and count) before using it, keep the original crop only as a check file, and verify the answer privately for the index.
2. *(From GATE week 2.)* Put the displayed data of an exam stem (given masses, constants, formulas to be shown, lists of values) in a formatted **expression box** inside the question panel, one item per line and aligned. Keep the sentence wording as printed; do not run the data into the sentence. Example: D 11689 Q.13 lists four masses.
3. Read the relevant textbook and supporting pages individually. Extract text by page, use OCR for scanned pages, and compare ambiguous symbols, wording, or formatting against the rendered source. Check a related exercise set for each topic. Where the supplied text lacks suitable exercises, use a short original practice set and identify that choice in the index.
4. Write self-contained Markdown notes in the day folder. Use topic headings, keep the relevant textbook wording in selected excerpts, and integrate supporting explanations in reading order, use ASD-STE100 style without calling it out in the reading, and convert OCR text paragraph by paragraph without losing relevant information. Repair the line breaks and equations, use LaTeX delimiters for math, and preserve code as code. Keep book names, source page numbers, and exercise identifiers in the index or source map, outside the reading notes. Use figures that teach a specific concept.
5. Label each past-paper question with the **month and year** of its exam (for example "April 2022"), never the paper code, question number or page. Set the label in small muted type at the end of the question, so the question itself stands out. Keep paper codes, question numbers and pages in the index.
6. Present each reading as **Previous-year question**, **Reading** and **Practice**, with **Check answers** placed by topic as described below. Keep the PYQ worked solution and answer key outside both student PDFs.
7. *(From GATE week 2.)* **Turn worked examples into check questions.** Do not print a solved worked example. Keep its setup (data and figure) and split the solution into small objective **check questions**, one step per question: four options or a one-word / one-number answer. Give each check a short answer with one or two lines of reasoning. Use the delayed answer placement below. A figure that shows the solution goes with the answers; the setup figure stays with the questions. Use different values from the PYQs so no check answers a past paper.
   - **Keep each check inside its own small section.** A check question must be answerable from the subsection it sits in. If it needs a table, figure or setup, put that setup in the same subsection or repeat it there.
   - **Never answer the past-paper question in a check, and never mention it.** A check can use a similar case, but not the same values or options as the exam stem. Do not write “the exam question” or “the question above” in a check or its answer.
   - **Change the example often.** One setup (a table, a figure, a story) supports at most three check questions. Give the next group of checks a new setup.
8. *(From GATE week 2.)* **Lead with an example when a rule is abstract.** If a rule reads as a slogan ("the force saturates", "odd $A$ means half-integral spin"), show one small concrete case first, then state the rule in one sentence that names what the case showed.
9. *(From GATE week 2.)* **Define every term the moment it is first used**, including everyday-sounding terms a method depends on (range, cross-section, eigenvalue, abundance, latent heat, binomial series). Give a one-line definition and a one-line numeric example.
10. *(From GATE week 2.)* **Put short derivations in "Just look" boxes.** When a formula comes from a short expansion (a squared bracket, a unit conversion, $\hat P^2=1$, $\vec\ell\cdot\vec s$), show the steps in a small **Just look** box next to the formula: aligned displayed lines, one step per line, a three-to-five-word reason at the right of each line, six lines or fewer. Longer derivations stay in the text as full displayed algebra (see "Teach from scratch"). Start every Just look box from the beginning: the first line is the given fact, and each later line follows from the line above by the one step named at its right; never jump to the result. If the idea is a definition and not algebra (GATE Week 3, Day 1: a 3NF box that only listed symbols was not understood), show it on a small table or picture instead of symbols.
11. Number the practice problems consecutively within each reading, starting at 1. Use a numbered list in the Markdown and preserve the numbering in both PDFs. Give each practice problem its own setup and all the information it needs. Repeat any required table inside each problem that uses it. Check that the reading teaches every idea each problem needs.
12. For Electronics II, check the relevant Electronics I dependencies before drafting. Teach the circuit laws, transistor action, current relations, bias assumptions, device limits, and component behavior needed by that day's questions. Put the dependency where it is first used and cite its local source in the source map.
13. *(From GATE week 2.)* Use colour and weight to guide the eye. Bold each defined term and the key words of a rule, test or step, and colour the bold words: one colour for defined terms, one for methods and results, one for checks and common mistakes. Highlight a phrase of several words when the meaning needs the whole phrase, not only single words. Keep the body text dark, and make sure each emphasis still reads in grayscale.
14. **Derive and explain every formula result.** Do not only state a result. Show where it comes from, put a labelled figure beside it, and give one sentence that says why the result has that form.
15. **Say again what a reused symbol means.** When a symbol or short term from an earlier page or section comes back, give its meaning again in a few words at that place.
16. *(From GATE week 3.)* **Show each rule working, then check it with a new case.** Under every numbered rule of a procedure and every definition that is a condition (a Kirchhoff rule, a bias condition for a transistor, a selection rule, the test for an exact differential), give a small **See it** example: the starting data and what the rule makes of it, as a before/after pair or in two to six lines. Print it in full: it is a short demonstration, not a solved textbook example, so rule 7 does not apply to it. The check questions after it use a different example. In GATE Week 3, Day 1 the student said rules taught with checks alone "make it small by ignoring the real examples".
17. *(From GATE week 3.)* **Close a topic of numbered rules with a summary card.** List the rules one line each (name, what it gives, when it applies) at the end of the topic, and repeat the card at the head of Practice, so the student does not have to search back for them before the problems. *(From GATE Week 3, Day 2.)* Give each rule on the card one short example line under it: a card of bare rules is hard to use in the problems.
18. *(From GATE week 3.)* **Teach every drawing convention and every label word before use.** Before a figure, check or practice problem uses a convention (the arrow for conventional current, a ground symbol, a dashed line for a quasi-static path, an open or a filled dot on a graph) or a word in a label, say what it means. Also list every symbol of the exam stem (for example $\Delta$, $\oint$, $\mathrm{d}\!\!{}^{-}Q$, $\langle\,\rangle$) with its meaning in the reading before its first use.
19. *(From GATE week 3.)* **Say which side to read.** When a quantity depends on direction or on one side (work done *on* the gas or *by* the gas, the potential of $A$ *relative to* $B$, current *into* or *out of* a node), state in the definition which side to look at, name the usual mistake (taking the other side), and add a check whose picture gives different answers for the two sides.

## Checks, answers and practice

- **Keep every item independent.** Give each check and each practice problem its own data, assumptions, diagram and reference table as needed. Repeat a table at each use. No item may need another answer or an earlier question’s setup.
- *(From GATE Week 3, Day 2.)* **Make the options the same length.** Give the four options of a check, and the options you write for a practice item, about the same number of words (within one or two words), and do not make the right answer the longest or the most careful one. GATE Week 3, Day 2 had right answers that were longer than the wrong ones, so the length gave the answer away. Write each wrong option as a real mistake a student makes, in the same form as the right one.
- *(From GATE Week 3, Day 4.)* **Spread the right option over every position.** Put the right option of the checks and of every self-check MCQ about equally often at (a), (b), (c) and (d); never let one letter hold more than about a third of the keys of a reading, and avoid runs of the same letter. GATE Week 3, Day 4 had 62 of its 65 check keys at (a), so a student could score by position. The web builder counts the key letters per reading and stops when one letter holds more than 40 percent of them.
- **Ask one thing.** Word each check so it cannot be read two ways. GATE Week 3, Day 1 check 2 (“how many values does one car have for these attributes?”) could be read two ways.
- **Solve every practice part before printing it.** A part that says “change”, “make” or “find one” must be possible with the data given. Week 3, Day 1 (GATE) Linear Algebra Practice 1(d) asked to make a pair orthonormal by changing only the second vector, but the first vector was not a unit vector.
- **No progress in a textbook.** In both PDF editions print only the check number ("Check 3"). Do not print a reading total, a progress bar or a book-wide current / total count beside a check (user, 2026-12-20).
- **Delay each topic’s answers by one topic.** For topics A, B and C in a reading, put A’s answers at the end of B, B’s at the end of C, and C’s after Practice. For a single topic, put all its answers after Practice. Label each block with its source topic and preserve check numbers. Skip empty blocks. Keep this order in Markdown and both PDFs.
- **Format practice for scanning.** Highlight the key instruction or datum. Start each labelled subpart (`a)`, `b)`, etc.) on a separate line. Use a relevant diagram when it clarifies a problem. Keep the setup with its parts.
- **Make pictures explain the definition.** Cover the prose and check that a learner can recover the defining relationship, change or constraint from the picture and its labels. Replace decorative or ambiguous cues. Use precise diagrams for values, order and geometry.
- **Use Just look for visual explanations too.** Include emphasis, labelled figures, tables and short explanatory details wherever they make a step clearer. Keep short derivations aligned and annotated. Check the picture, labels and reading order in both editions.

## Illustrate the bolded definitions

After drafting the notes, list every bolded term with a definition in the readings. Include bolded synonyms. Use bolded exam instructions and step names as ordinary text emphasis.

1. Create a set of 3×3 image sheets in reading order, with one cell per term. Give every cell a pictorial representation that shows the meaning through objects, diagrams, or visual relationships. A text-only example, equation, or symbol rendered into an image file does not satisfy this step. Use precise drawn diagrams for notation, counts, or geometry that require exact placement. Leave unused cells blank on the final sheet.
2. Leave clear gutters. Review every populated cell before saving the sheets; count balls, arrows and parts. If a cell relies on words or notation to explain the term, redraw it as a concrete visual example before cropping. Crop each approved visual into its own image, give it descriptive alternative text, and keep the crop with the definition in the Markdown and display it on the left side of that definition in both PDF editions.
3. *(From GATE week 2.)* Show each cue at the size of a teaching figure, never as a thumbnail: about 40–45 mm wide in the single-column edition and 32–36 mm wide in the two-column edition. Use bold, saturated objects with few details so the picture reads at that size.
4. *(From GATE week 2.)* **One cue per form.** When a concept has more than one form or case, give each form its own cue and its own short definition line. Examples: even–even, odd-$A$ and odd–odd nuclei; prolate and oblate; $j=\ell+\tfrac12$ and $j=\ell-\tfrac12$; even and odd parity.
5. *(From GATE week 2.)* **Give every cue a check question.** Put one small objective check question directly under each definition, in the same block as its cue, so the student uses the term at once. Number checks continuously within the reading. Use the delayed answers below.
6. Match the bolded term list against the crops. Render both editions and check that each cue is readable at print size and stays on the same page and in the same column as its definition. Adjust the layout around the cues to prevent short spillover pages.

## Figures are GPT Image sheets with typeset labels (lessons from Day 1)

Hand-coded SVG/matplotlib figures look like code and were rejected. Teaching figures such as physical scenes come from GPT Image 2×2 sheets. Circuits, block diagrams and any graph or diagram a student must draw in the exam are the exception: draw them exactly in TikZ/pgfplots.

1. Batch the figures into 2×2 sheets, four per sheet, grouped by reading. Ask for premium 3D clay-render, studio-lit physical-object scenes with no frames, wide gutters, and **no text, letters, numerals or labels**.
2. Describe each picture's geometry exactly: which curve is steeper, which way each arrow points, what is open or closed, how many balls of each colour. Look at every panel before use. Regenerate in a fix-up sheet when a panel is wrong. Do not fix errors by editing the picture.
3. Never let the image model write labels or equations. Put every label and formula in `figlabels.py` as LaTeX, positioned by x/y fractions of the inset-cropped panel. The builder overlays them with TikZ. Check coordinates against a 0.1-step grid preview of each panel.
4. Turn every paragraph that defines a bolded term into a one-line `@ cue name | paragraph`, followed by its `@ check | question` line, and map the cue to a cell of a 3×3 definition-cue sheet in `figlabels.PANELS`. Map each `@ cue`, `@ example`, and `@ wide` name to a sheet panel or an exact drawing. Reuse a panel for a repeated concept with a different label set.
5. *(From GATE week 2.)* Use the content of a relevant book figure, never its cut: redraw it in the day's design (exact vector redraw for anything with values, or a GPT Image panel for a picture). Record whether each asset is a verified redraw or an original teaching illustration.

## Generate the images with Codex (when you are Claude)

*(From GATE week 2.)* Claude has no built-in image model. It makes every GPT Image asset (2×2 sheets, 3×3 cue sheets, cover, layout references) through the Codex CLI's built-in image tool.

1. Write one prompt file per sheet in `textbook-designs/` (for example `p_A.txt`, `p_K1.txt`). Begin each prompt with "Use your built-in image generation tool to create ONE … sheet and save it exactly as `<absolute path>`. Reply with only the saved path." Then give the style, the grid, the gutters, and the content of each cell in reading order.
2. Run one background job per sheet, all in parallel: `codex exec -m gpt-6.1-terra -c model_reasoning_effort="low" --skip-git-repo-check -s workspace-write -C <output folder> - < textbook-designs/p_A.txt`. Always pass `-m` and `-c` on the command itself: they change only that run. Never edit `~/.codex/config.toml` to switch the model, because other Codex sessions read it. If a job does not save to the requested path, copy the newest PNG for that session from `~/.codex/generated_images/`.
3. *(From GATE Week 3, Day 4.)* **Write each prompt so the cells crop cleanly.** Ask for a square sheet in an exact equal grid, every cell on the same plain background, wide plain gutters of empty paper (about 6 percent of the sheet) with no lines, frames or shadows in them, and each subject drawn wholly inside its cell with a clear margin of about 10 percent; nothing may cross a gutter or touch a cell edge. Find the gutters on the sheet itself (rows and columns of near-background pixels), not by fixed fractions, crop each cell to its picture's bounding box plus a small margin, and look at every crop at full size.
4. Look at every sheet before cropping. Regenerate a wrong panel in a fix-up sheet instead of editing pixels. Crop so no gutter line or neighbouring panel shows and no part of the picture is cut. Record the prompt file, the sheet, and the cell of every crop in the source map.
5. If Codex is unavailable, write every prompt, sheet by sheet, to `image-prompts.txt` in the output folder so another session can make the sheets, and build both editions now with placeholder boxes (the alt text and the prompt id) wherever an image is missing. Drop the returned sheets into `textbook-designs/`, crop and rebuild.
6. A Codex run can leave empty `.agents`, `.aws`, `.codex` and `.git` folders in its `-C` folder. Remove them with `rmdir`, which refuses to delete anything that is not empty.

## Teach from scratch, in this order

Apply to every cluster, not only the ones a review names.

- Introduce each term on the page where it first appears, before any equation that uses it. Show the labelled diagram and explain what changes, then give the equation, then the check questions, then the practice.
- Show every derivation itself, not a list of steps: write the set-up, each boundary or loop equation as a displayed equation, the algebra line by line, and the result, then give the shortcut. Name each step in bold. Number the equations that later lines use. Never replace the algebra with a sentence that says it can be done. Short expansions of six lines or fewer may go in a Just look box instead.
- Define every current, voltage, gain, and symbol with units before use.
- Show why a boundary condition holds, not only that it holds.
- Put a note when the full derivation may not be examinable and ask the teacher.

## Review the reading after drafting

Apply general teaching feedback from earlier day reviews to the newly scheduled questions. Leave topic-specific follow-ups, flagged problem numbers, and solution reviews for the separate review textbook. Place a labelled figure beside each complex concept that depends on a graph, geometry, or changing state, and tie its labels to a check-question example.

1. Read the completed day straight through from each PYQ stem to the last practice item. Mark any term, symbol, figure label, step, or piece of notation that the reading uses before teaching it. Check the additions themselves for further unexplained terms.
2. Reopen the supplied textbooks, including earlier sections and other listed supporting books. Bring in the shortest relevant definition or example, preserving textbook wording where it reads clearly. Introduce it in the main reading before its first explanatory use. Keep the exam wording, subparts, options, units, and equations as printed. Put source page references and figure provenance in the day index or source map.
3. Define each symbol and its units before using a formula. State the sign convention and any approximations. For a circuit, graph, or apparatus, identify the parts and explain what the labels represent.
4. Work through each previous-year question, each check question and each practice problem using only its stated data and the reading. Check the required definitions, conventions, assumptions, formula rearrangements, unit conversions, interpretation of results, and each subpart. Add missing information to the reading before the learner needs it. Keep PYQ answer checks outside the student PDFs.

## Design and build

1. Use **GPT Image for a fresh cover and original interior design every new day**. The visual identity should change in palette, typography, or composition. Generate one single-column and one two-column layout reference for the same day. Use that day's cover for both editions. Save final references in `textbook-designs/`.
2. Read the draft and identify places where the learner needs to see a spatial arrangement, a process, or a physical constraint. Generate those views in a **2×2 GPT Image teaching sheet** with generous centre gutters. Crop the checked panels and place each beside the passage it explains. Use exact diagrams where scale, symbols, or circuit connections matter. Record the prompt, panel placement, and figure provenance.
3. Reproduce the reference designs in typeset pages using the verified Markdown as content. Use comfortable, readable typography across both editions (`~10.5–11 pt` body and `~9–10 pt` tables in single-column; `~9.5–10 pt` body and `~8.5–9.2 pt` tables in two-column) rather than shrinking text to cram pages. Create `dayN_textbook.pdf` and `dayN_textbook_adapt.pdf` with XeLaTeX and keep the editable source.
4. Render both PDFs page by page. Check the cover, the expression boxes, the Just look boxes, the check questions beside their cues, the delayed Check answers blocks (no progress bar beside any check) and the final answers after Practice, gutters, text size, reading order, figure legibility, and breaks around headings, tables, and exercises. Fix large gaps and short spillover pages. Compare the question stems, subparts, and figures with the exam pages. Confirm that both PDFs contain all selected readings, no solved worked example, no exam or textbook crop, and no PYQ worked solution.
5. Inspect the PDF streams for size. Recompress the cover and color illustrations at their native dimensions where possible. Keep the text and formula streams lossless. Reopen the final copies, check page counts and bookmarks, and report the sizes.
6. Ensure every check-question example has a cropped 2×2 teaching panel or precise diagram beside it (at left in single-column, beside or above it in two-column), and place explanatory diagrams between check questions when visual intuition clarifies a derivation. Reuse a matching 3×3 cue if it teaches the same point. Keep any figure the textbook passage explicitly refers to.
7. Make sure there is no overflow error between columns.
8. In the two-column student edition, fill the left column to the available page depth before flowing into the right column. Let readings continue across columns and pages. Allow only the space required to keep a heading with the next block or to keep a question, figure, or example intact. Avoid balancing both columns at the end of each reading. Inspect the reading order in the rendered PDF.
9. Use labeled, colored emphasis for specific learning points. Use navy for prerequisite concepts, green for methods and formula selection, and rust for checks and common mistakes. Keep the body text dark and make each point identifiable by its label when printed in grayscale.

## Counts

1. Exactly 4 practice questions for each merged Nanoscience question.
2. Exactly 1 practice question for each merged Electronics II, Thermodynamics or Nuclear question.
3. One check question for every cue, and at least one for every example. Match every numbered check to exactly one answer in its topic’s block. Verify the total across all blocks in each reading.

Make sure the Reading has everything needed to answer the questions, including the checks and the practice.

## The web edition (from Thermodynamics Module 1, 2026-12-20)

A book can also be published as an interactive web reader on flow-research-26 (first: `week1/thermodynamics_module1/web/`, hosted at `/physics/thermodynamics/module-1/`). Build it by the GATE file's [web edition rules](../STUDY-PLAN-GATE-V1/dec/stage1/task_createday.md#the-web-edition-from-week-3-day-3) (square corners, a new design from `web-phone.png` and `web-desktop.png`, own logo, one reading per section, topics as accordions, Evaluate per topic, unanswered list before and full wrong cards after, topic progress, maths in every widget, pins, calculator, phone layout, headless test, deploy and test live), with these FYUG rules (user, 2026-12-20):

1. **Checks are MCQs.** Every check question gets four options (two for a yes/no check) in a web-only `web/quiz.md`; the explanation is the check's line in Check answers. Options follow the same-length rule.
2. **Practice is asked as written, not as an MCQ.** Each practice problem appears exactly as in the book with an answer box (saved on the device). At the end of Practice an **Evaluate** button opens two to five short **self-check MCQs** under each problem, which test the steps and the result of a correct answer. A second Evaluate grades them, lists the wrong ones in full and opens the **model answer** of every problem. Nothing of this shows before the first Evaluate. Write the self-checks and model answers in `web/quiz.md` and check every number.
3. **Past-paper questions are printed in full, ungraded,** with their month-and-year label, as in the book. Their answers stay in the index.
4. Render the book's own figures with their typeset labels (`web/make_figures.py` uses the book builder's crops, labels and TikZ drawings), so the web figures match the PDF.
5. Add the page to `2026/12/deploy-december.sh` with its manifest, service worker and icons, and no-cache headers for `sw.js` and the manifest. Give it its own storage key, cloud path and service-worker scope.
6. **Phone and cloud checks** (Thermodynamics Module 1 review, 2026-12-20: the page showed every topic finished and zoomed in on a phone). (a) The test must never reach the real cloud database: block it at DNS level (`--host-resolver-rules=MAP *.firebaseio.com 127.0.0.1`), because the page's last keepalive save on close is not caught by request routing and wrote the test's answers into the shared state; after a test, read the page's cloud path and confirm it is still empty. If test data ever reaches it, move the page to new storage and cloud keys. (b) Every text field is at least 16 px on a phone (iPhone browsers zoom into a smaller one) and taps use `touch-action: manipulation` (no double-tap zoom). (c) Tapping a picture opens a sharp copy (about 800–1400 px, loaded only when tapped), not the small embedded thumbnail. (d) Check the phone screenshots with the real web fonts loaded, not with fonts blocked: a font with a large x-height makes the page read as zoomed in, and a 390 px viewport that grows with its content hides sideways overflow from a `scrollWidth - innerWidth` check, so measure every element against 390 px.

7. *(From GATE Week 3, Day 4.)* The GATE web rules now also give: pins titled by the item they hold, interactive graphs with no sliders or instruction text (and pinnable), a calculator with no hint text, the past-paper question laid out exactly as in the paper with no extra space, a desktop layout switch with a side view for pins and Createday / Review notes saved to the cloud (a notes strip at the top on a phone), and a study timer with a calendar day view of the sessions. Build them in an FYUG reader too. When the user gives the notes for a finished day, write the day review from them and from the page's cloud state (scores, wrong and blank items, saved notes), as the GATE file's *Write the day review* says.

## Solution format

For any written solution (kept outside the student PDFs), first write down the theorems used, then build the solution from them step by step. Prove a theorem when it is important for understanding.

## Keep the create-day files in step

There are three create-day files: this one, [GATE DA](../STUDY-PLAN-GATE-V1/dec/stage1/task_createday.md) and [Semester IV](phy-study-4/task_createday.md). When you improve a rule here and it is a general teaching, figure, layout or tooling rule, add it to the other two in the same change, adapted to their courses, and tell the user which files changed. Also check the other two for an improvement that this file lacks. Leave course-specific rules (question scheduling, day size, practice counts, course quotas) where they are.
