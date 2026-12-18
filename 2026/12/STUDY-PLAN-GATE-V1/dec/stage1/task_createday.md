# Create a daily GATE DA reading

This one file covers every week. Day folders are `week<W>/day<N>/`.

**From Week 3, Day 3 the day is a web reader, not a printed textbook.** Prepare the readings, the images and the design by the same procedure as before, so that the web page has the same quality and format the textbooks had; then build and host the page as [The web edition](#the-web-edition-from-week-3-day-3) says. Build the two PDF editions only when the user asks for them. The sections below still say "both PDFs" or "both editions": for a web day read them as the web page at phone width and at desktop width.

Start with [the study-index workflow](week2/dayindex.md), the [Stage 1 list](../stage1.md), and the indexes already published in this week and earlier weeks. Use one day folder for all deliverables.

## Schedule the questions in rounds (Weeks 1–2)

- Days 1–2 work through rank 1 in each discipline, Days 3–4 through rank 2, Days 5–6 through rank 3, and so on. A rank refers to a discipline’s numbered list in the Stage 1 plan. The GATE question number identifies the question in its paper.
- On the odd day of a round, check the next eligible question in all eight disciplines. Choose four distinct disciplines with the strongest real connection in reasoning, subject matter, or chapter depth.
- On the following even day, take the complementary four disciplines from that round. Use the next eligible entry for each. Explain an honest common theme without replacing questions to force a theme.
- Check previous day indexes for the exact year and question number before assigning anything. If a question is cross-listed or already scheduled, skip that occurrence and use the next unscheduled entry in that discipline. Record the reason in the index. Preserve the four-discipline complement on the even day.
- Plan only the requested day. Record selection rationale, exam year and PDF page, concept sections, textbook PDF and printed pages where present, and the relevant exercise numbers in `dayN/index.md`. If producing a per-day source map, put exact paths and page ranges in `dayN/task.md`.

## Balance the courses (Week 3 onwards)

From Week 3, this section replaces the rounds above. The aim is an equal count of **real** questions in every course by the end of Week 3, as far as the counts already reached allow.

**What a real question is.** A question belongs to the course (GATE DA syllabus section) that it tests, not to the textbook used to study it. For example, 2024 Q.34 updates a sample average, so it is Probability & Statistics, even though Week 1 studied it from a data mining book. Put this course in the day index.

### Count after Week 2 (20 questions), and the Week 3 quota

The quota assumes Week 3 has five days of four questions (20 questions). Week 2, Day 5 is counted here (2024 Q.25, 2026 Q.36, 2025 Q.35, 2024 Q.39, as deferred by Day 4).

| Course | Real questions so far | Week 3 quota | Total after Week 3 |
| --- | --- | --- | --- |
| Database Management & Warehousing | 0 / 23 | **8** | 8 |
| Calculus & Optimization | 1 / 13 | **6** | 7 |
| Linear Algebra | 4 / 19 | **3** | 7 |
| Programming, Data Structures & Algorithms | 5 / 31 | **2** | 7 |
| Probability & Statistics | 6 / 34 | **1** | 7 |
| Machine Learning | 7 / 28 | 0 | 7 |
| Artificial Intelligence | 8 / 17 | 0 | 8 |
| General Aptitude | 9 / 30 | 0 | 9 |
| **Total** | **40 / 195** | **20** | **60** |

### Rules

1. Before each day, count the real questions in every `week*/day*/index.md` again. If more days were added after Week 2, Day 4 (beyond Week 2, Day 5), work out the quota again: give each new slot to the course with the lowest count.
2. Choose four questions for the day from the courses that still have quota. A day can take up to two questions from one course. Spread the quota so that no course is left for the last day.
3. Inside a course, take the question that needs the lowest chapter depth first, as the [Stage 1 list](../stage1.md) shows it. Never repeat an exam year and question number.
4. A shared theme is welcome, but do not take a question outside the quota to get one.
5. At the end of Week 3, write the new count table in the last day index.

### Real questions not yet scheduled (courses with a quota)

| Course | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| Database Management & Warehousing | 26, 27, 31, 46, 55 | 16, 17, 33, 46, 56, 57, 62 | 17, 18, 26, 32, 41, 42, 43, 51, 59, 60, 61 |
| Calculus & Optimization | 15, 33, 37, 50, 60 | 14, 24, 49, 51, 59 | 27, 35 |
| Linear Algebra | 13, 35, 61 | 12, 25, 28, 37, 38, 50, 52 | 21, 22, 46, 52, 65 |
| Programming, Data Structures & Algorithms | 14, 16, 21, 28, 30, 32, 38, 40, 41, 45, 51, 52 | 18, 27, 29, 58, 63, 64, 65 | 15, 25, 31, 39, 40, 49, 58 |
| Machine Learning | 17, 18, 19, 20, 22, 42, 43 | 30, 34, 42, 48, 53, 60 | 11, 12, 23, 29, 37, 47, 55, 56 |

## Never follow make-review

This workflow never follows a make-review workflow or its notes (`make_review.md`, `make_review_default.md`). A day's `review.md` holds notes for the review booklet; use it only when the user asks to rebuild that day's textbook from it. Do not copy review guidance, flagged problems, or worked GATE solutions into the day's readings, index, or this file.

## Prepare the four readings

1. Open the local official GATE paper and transcribe the entire question, including all options, code, equations and any figure. Redraw every figure inside the question in the day's design (TikZ or another exact vector redraw, in the day's palette and fonts, with the labels typeset). Never print a crop of the official paper or of a textbook page in either student PDF: the Week 2, Day 2 textbook cut in *Lines that split two classes* broke the look of the page. Compare the redraw with the rendered original (every shape, label position, value, axis, tick and count) before using it, keep the original crop only as a check file, and verify the answer privately for the index.
2. Put every displayed expression of the exam stem (given equations, analogy lines, sets of values) in the formatted **expression box** inside the question panel, one item per line and aligned. Do not run them into the sentence: the Day 2 stem $E[X]=1,\ E[(X-E[X])Z]=-2,\ \dots$ was hard to read as plain text.
3. Read the relevant textbook and supporting pages individually. Extract text by page, use OCR for scanned pages, and compare ambiguous symbols, wording, or formatting against the rendered source. Check a related exercise set for each topic. Where the supplied text lacks suitable exercises, use a short original practice set and identify that choice in the index.
4. Write four self-contained Markdown notes in the day folder. Use topic headings, keep the relevant textbook wording in selected excerpts, and integrate supporting explanations in reading order, write in ASD-STE100 and never mention it, convert each paragraph by paragraph from textbook ocr extract to ASD-STED100 without losing any relevent info for reading. Repair the line breaks and equations, use LaTeX delimiters for math, and preserve code as code. Keep book names, source page numbers, and exercise identifiers in the index or source map, outside the reading notes. Use figures that teach a specific concept.
5. Present each reading as **Previous-year question**, **Reading** and **Practice**, with **Check answers** placed by topic as described below. Keep the GATE worked solution and answer key outside both student PDFs.
6. **Turn worked examples into check questions.** Do not print a solved worked example. Keep its setup (data, figure, code) and split the solution into small objective **check questions**, one step per question: four options or a one-word / one-number answer. Give each check a short answer with one or two lines of reasoning. Use the delayed answer placement below. A figure that shows the solution (a numbered trace, a filled table) goes with the answers; the setup figure stays with the questions.
   - **Keep each check inside its own small section.** A check question must be answerable from the subsection it sits in. If it needs a table, figure or setup, put that setup in the same subsection or repeat it there. Do not send the student back to an earlier section (Week 2, Day 3 checks depended on setups two sections away).
   - **Never answer the GATE question in a check, and never mention it.** A check can use a similar case with different data, but not the same values, options or code as the exam stem. Do not write “the exam question”, “the GATE question” or “the question above” in a check or its answer (Week 2, Day 3, PDSA Checks 3–4 traced the exam program itself).
   - **Change the example often.** One setup (a table, a figure, a story) supports at most three check questions. Give the next group of checks a new setup. Week 2, Day 3 used the commuter example for too many checks.
7. **Lead with an example when a rule is abstract.** If a rule reads as a slogan (Day 2: “count what the projection sends to zero”), show one small concrete case first, then state the rule in one sentence that names what the case showed.
8. **Define every term the moment it is first used**, including everyday-sounding terms that a method depends on. Day 2 used *weighted average* and never said what it is. Give a one-line definition and a one-line numeric example.
9. **Put short derivations in “Just look” boxes.** When a formula comes from a short expansion (variance shortcut, linearity of expectation, the addition law, a sum of a geometric series), show the steps in a small formatted **Just look** box beside the formula: aligned displayed lines, one step per line, a three-to-five-word reason at the right of each line. The box is for reading, not for solving; keep it to six lines or fewer. A Just look box can hold a small figure when the steps are easier to see in a picture (for example, a tree that counts the nodes level by level beside the sum $1+b+b^2+\dots+b^d$). Start every Just look box from the beginning: the first line is the given fact, and each later line follows from the line above by the one step named at its right; never jump to the result. If the idea is a definition and not algebra (Week 3, Day 1: “tables from the rules are in 3NF” was not understood), show it on a small table or picture instead of symbols.
10. Give **exactly four practice problems** for each GATE question, no more and no fewer. Number them 1–4 within each reading. Use a numbered list in the Markdown and preserve the numbering in both PDFs, including when the textbook presents the problems as bullets. Give each practice problem its own setup and all the information it needs. Repeat any required table inside each problem that uses it. Check that the reading teaches every idea each problem needs.
11. Print every program with syntax highlighting in both PDFs (keywords, built-ins, strings, numbers and comments in distinct colours on a pale code panel, monospaced). Keep the code text exactly as printed in the exam.
12. Use colour and weight to guide the eye. Bold each defined term and the key words of a rule, test or step, and colour the bold words (one colour for defined terms, one for methods and results, one for checks and common mistakes). Highlight a phrase of several words when the meaning needs the whole phrase (for example **expands the shallowest node first** or **the same truth value in every row**), not only single words. Keep the body text dark, and make sure each emphasis still reads in grayscale.
13. **Derive and explain every growth rate and formula result.** Do not only state a result such as $O(b^d)$ or $O(b\ell)$. Show where it comes from in a Just look box (count the nodes or steps one level at a time, then add), put a labelled figure beside it, and give one sentence that says why the result has that form (for example, why the frontier of breadth-first search grows as $b^d$ but that of depth-first search grows only as $b\ell$).
14. **Say again what a reused symbol means.** When a symbol or short term from an earlier page or section (for example $b$, the branching factor) comes back, give its meaning again in a few words at that place, so a student who starts reading on that page does not have to search back.
15. **Show each rule working, then check it with a new case.** Under every numbered rule of a procedure and every definition that is a condition (a normal form, a kind of key, a test), give a small **See it** example: the starting data (a piece of a diagram, a table with real rows, a short list) and what the rule makes of it, as a before/after pair or in two to six lines. Print it in full: it is a short demonstration, not a solved textbook example, so rule 6 does not apply to it. The check questions after it use a different example. Week 3, Day 1 gave Rules 3 and 4 of the E-R reduction and the definition of 3NF with no example, and the student said the checks "make it small by ignoring the real examples".
16. **Close a topic of numbered rules with a summary card.** List the rules one line each (name, what it makes, when it applies) at the end of the topic, and repeat the card at the head of Practice, so the student does not have to search back for them before the problems. Give each rule on the card one short example line under it (Week 3, Day 2 review: a card of bare rules was hard to use in the problems).
17. **Teach every drawing convention and every label word before use.** Before a figure, check or practice problem uses a convention (an arrow on the "one" side of a relationship, a double line, a dashed edge, an open or a filled dot) or a word in a label ("hop", "frontier"), say what it means. Week 3, Day 1 drew many-to-one arrows and named "hop changes" without defining them. Also list every symbol of the exam stem (for example $\Pi$, $\cup$, $-$, $\phi$) with its meaning in the reading before its first use.
18. **Say which side to read.** When a property depends on direction or on one side (participation *of* $E$, cardinality *from* $A$ *to* $B$, $P(A\mid B)$ against $P(B\mid A)$), state in the definition which side to look at, name the usual mistake (looking at the other side), and add a check whose picture gives different answers for the two sides. Week 3, Day 1 checks 16–17 were answered the wrong way round.

## Checks, answers and practice

- **Keep every item independent.** Give each check and each practice problem its own data, assumptions, diagram and reference table as needed. Repeat a table at each use. No item may need another answer or an earlier question’s setup.
- **Make the options the same length.** Give the four options of a check, and the options you write for a practice item, about the same number of words (within one or two words), and do not make the right answer the longest or the most careful one. Week 3, Day 2 (GATE) had right answers that were longer than the wrong ones, so the length gave the answer away. Write each wrong option as a real mistake a student makes, in the same form as the right one.
- **Ask one thing.** Word each check so it cannot be read two ways. Week 3, Day 1 check 2 (“how many values does one car have for these attributes?”) could be read as “how many values can *model* take over all cars”.
- **Solve every practice part before printing it.** A part that says “change”, “make” or “find one” must be possible with the data given. Week 3, Day 1 (GATE) Linear Algebra Practice 1(d) asked to make a pair orthonormal by changing only the second vector, but the first vector was not a unit vector.
- **Show progress** inside each check box. Print the check number and total for the reading. Beside it, show a small bar and a current / total count for all checks in the book. Compute the counts from the content. Keep the bar cumulative across readings.
- **Delay each topic’s answers by one topic.** For topics A, B and C in a reading, put A’s answers at the end of B, B’s at the end of C, and C’s after Practice. For a single topic, put all its answers after Practice. Label each block with its source topic and preserve check numbers. Skip empty blocks. Keep this order in Markdown and both PDFs.
- **Format practice for scanning.** Highlight the key instruction or datum. Start each labelled subpart (`a)`, `b)`, etc.) on a separate line. Use a relevant diagram when it clarifies a problem. Keep the setup with its parts.
- **Make pictures explain the definition.** Cover the prose and check that a learner can recover the defining relationship, change or constraint from the picture and its labels. Replace decorative or ambiguous cues. Use precise diagrams for values, order and geometry.
- **Use Just look for visual explanations too.** Include emphasis, labelled figures, tables and short explanatory details wherever they make a step clearer. Keep short derivations aligned and annotated. Check the picture, labels and reading order in both editions.

## Illustrate the bolded definitions

After drafting the notes, list every bolded term with a definition in the readings. Include bolded synonyms. Use bolded exam instructions and labels such as “Worked example” as ordinary text emphasis.

1. Create a set of 3×3 GPT Image sheets in reading order, with one cell per term. Claude generates them through Codex, in parallel with the 2×2 teaching sheets. Give every cell a pictorial representation that shows the meaning through objects, diagrams, or visual relationships. Ask for no text, letters or numerals in the image; typeset any label over the crop. A text-only example, equation, or symbol rendered into an image file does not satisfy this step. Use precise drawn diagrams for notation, counts, or geometry that require exact placement. Leave unused cells blank on the final sheet.
2. Leave clear gutters. Review every populated cell before saving the sheets. If a cell relies entirely on words or notation to explain the term, redraw it as a concrete visual example before cropping. Crop each approved visual into its own image and give it descriptive alternative text. Keep the crop with the definition in the Markdown and display it on the left side of that definition in both PDF editions.
3. Show each cue at the same size as the teaching figures, never as a thumbnail: about 40–45 mm wide in the single-column edition and 32–36 mm wide in the two-column edition. The Week 2, Day 1 cues at 20–24 mm were too small to read. Use bold, saturated objects with few details so the picture reads at that size.
4. **One cue per form.** When a concept has more than one form or case, give each form its own cue and its own short definition line. Day 2 taught the median with one cue although odd and even counts work differently. Examples: median (odd count, even count), best-first search ($f=g$, $f=h$, $f=g+h$), a depth limit that stops above the goal and one that reaches it, a list made inside a call and one shared at the top level.
5. **Give every cue a check question.** Put one small objective check question directly under each definition, in the same block as its cue, so the student uses the term at once. Number checks continuously within the reading. Use the progress bar and delayed answers below.
6. Match the bolded term list against the crops. Check each crop against its definition and verify that the picture itself communicates the example or relationship. Render both editions and check that each cue is readable at print size and stays on the same page and in the same column as its definition. Adjust the layout around the cues to prevent short spillover pages.

## Generate the images with Codex (when you are Claude)

Claude has no built-in image model. When Claude builds the day, it makes every GPT Image asset through the Codex CLI's built-in image tool: the 2×2 teaching sheets, the 3×3 definition-cue sheets, the cover, and the two layout references.

1. Write one prompt file per sheet in `textbook-designs/` (for example `p_A.txt`, `p_K1.txt`). Begin each prompt with “Use your built-in image generation tool to create ONE … sheet and save it exactly as `<absolute path>`. Reply with only the saved path.” Then give the style, the grid, the gutters, and the content of each cell in reading order.
2. Run one background job per sheet, all in parallel: `codex exec -m gpt-6.1-terra -c model_reasoning_effort="low" --skip-git-repo-check -s workspace-write -C <output folder> - < textbook-designs/p_A.txt`. Always pass `-m` and `-c` on the command itself: they change only that run. Never edit `~/.codex/config.toml` to switch the model, because other Codex sessions read it. If a job does not save to the requested path, copy the newest PNG for that session from `~/.codex/generated_images/`.
3. Look at every sheet before cropping. Regenerate a wrong panel in a fix-up sheet instead of editing pixels. Crop with an inset so no gutter line or neighbouring panel shows. Record the prompt file, the sheet, and the cell of every crop in the source map.
4. If Codex is unavailable, write every prompt, sheet by sheet, to `image-prompts.txt` in the output folder so another session can make the sheets, and build both editions now with placeholder boxes (the alt text and the prompt id) wherever an image is missing. Drop the returned sheets into `textbook-designs/`, crop and rebuild.
5. A Codex run can leave empty `.agents`, `.aws`, `.codex` and `.git` folders in its `-C` folder. Remove them with `rmdir`, which refuses to delete anything that is not empty.

## Teach from scratch, in this order

- Introduce each term on the page where it first appears, before any equation or code that uses it. Show the labelled diagram and explain what changes, then give the rule or equation, then the check questions, then the practice.
- Show every derivation itself, not a list of steps: write the set-up, each equation as a displayed equation, the algebra line by line, and the result, then give the shortcut. Name each step in bold. Number the equations that later lines use. Never replace the algebra with a sentence that says it can be done. Short expansions of six lines or fewer may go in a Just look box instead.
- Define every symbol, with its units where it has them, before use. State the sign convention and any approximations.
- Show why a result holds, not only that it holds.

Map each cue, example and full-width figure to a sheet cell or an exact drawing in the source map. Check that every referenced asset resolves before compiling.

## Review the reading after drafting

Apply general teaching feedback from earlier day reviews to the newly scheduled questions. Leave topic-specific follow-ups, flagged problem numbers, and solution reviews for the separate review textbook. Place a labelled figure beside each complex concept that depends on a graph, geometry, or changing state, and tie its labels to a check-question example.

1. Read the completed day straight through from each GATE stem to the last practice item. Mark any term, symbol, figure label, algorithm step, or piece of notation that the reading uses before teaching it. Check the additions themselves for further unexplained terms.
2. Reopen the supplied textbooks, including earlier sections and other listed supporting books. Bring in the shortest relevant definition or example, preserving textbook wording where it reads clearly. Introduce it in the main reading before its first explanatory use. Keep the exam wording, options, code and equations as printed. Put source page references and figure provenance in the day index or source map.
3. For an algorithm, explain what problem it solves, what information it keeps, and how it takes a step before introducing a specific property. For example, before admissibility, introduce states, path cost, frontier, expansion, best-first selection, and the A* score. For a formula, define each symbol and what it measures. For a figure, explain the terms it labels.
4. Confirm that someone starting with the day’s notes can follow each explanation and attempt each exercise. Add a brief plain-language bridge when the supplied pages lack a standalone definition. Explain the name of an unfamiliar term when it helps clarify its meaning. Use check-question examples for difficult concepts and ask what changes when a key parameter varies. Fold the material into topic headings. Rebuild both editions after any additions.
5. Work through each GATE question, each check question and each practice problem using only its stated data and the reading. Check the required definitions, assumptions, rearrangements, interpretation of results, and every option. Add missing information to the reading before the learner needs it. Match every numbered check to exactly one answer in its topic’s block. Verify the total across all blocks in each reading.

## Design and build

1. Use **GPT Image for a fresh cover and original interior design every new day**. The visual identity should change in palette, typography, or composition. Generate one single-column and one two-column layout reference for the same day. On a web day, generate the phone and desktop layout references of [The web edition](#the-web-edition-from-week-3-day-3) instead. Use that day’s cover for both editions. Save final references in `textbook-designs/`. Claude makes these through Codex, as described in [Generate the images with Codex](#generate-the-images-with-codex-when-you-are-claude).
2. Use the content of relevant book figures when they exist, but never their cut: redraw a book figure in the day's design (exact vector redraw for anything with values, or a GPT Image panel for a picture). Use GPT Image in **2×2 sheets** for sets of teaching figures, with generous centre gutters for cropping. Describe the geometry exactly in the prompt (which way each arrow points, what is open or closed, how many of each object) and ask for no text in the image. Put every label and formula on the crop with LaTeX, positioned by x/y fractions of the inset-cropped panel, and check the positions on a 0.1-step grid preview. Draw any graph or diagram that a student must produce in the exam exactly in TikZ/pgfplots, not with the image model. Crop and embed the checked panels at the check-question examples in both editions. Save the prompts and figure provenance. A single exam figure can be regenerated on its own. Compare the result with the official paper or the teaching example, including labels, values, axes, scales, ticks, arrows, coordinates, marker styles and counts. Regenerate teaching panels with material errors. If a generated exam figure differs in any material detail, use a precise redraw or the source crop. Record whether each asset is a verified redraw of an official or textbook figure, or an original teaching illustration. Official and textbook crops serve only as check files, never as printed figures.
3. Reproduce the reference designs in typeset pages using the verified Markdown as content. Preserve readable equations, monospaced code, and correctly scaled figures. Use comfortable, readable typography across both editions (e.g., `~10.5–11 pt` body and `~9–10 pt` tables/code/drills in single-column; `~9.5–10 pt` body and `~8.5–9.2 pt` tables/code/drills in two-column) rather than shrinking text to cram pages. Create `dayN_textbook.pdf` and `dayN_textbook_adapt.pdf`. Use a LaTeX compiler if available and keep editable source when producing it. The Day 1 fallback used ReportLab for page composition and MathJax for LaTeX equations.
4. Render both PDFs page by page. Check the cover, the expression boxes, the Just look boxes, the check questions beside their cues, the delayed Check answers blocks, the progress bars and the final answers after Practice, gutters, text size, reading order, figure legibility, and breaks around headings, code, tables, and exercises. Fix large gaps and short spillover pages. Pair a figure with the small block it explains when that saves room at a readable size. Let longer lessons flow onto the following page where needed. Compare the four stems, options and figures with the exam pages, and confirm the PDFs contain all four readings, no solved worked example, no official or textbook crop, and no GATE worked-solution section.
5. Inspect the PDF streams for size. Recompress the cover and color illustrations at their native dimensions where possible. Keep the text and formula streams lossless. Reopen the final copies, check page counts and bookmarks, and report the sizes.
6. Ensure every check-question example has a cropped 2×2 teaching panel or precise diagram paired alongside (at left) it (or beneath it in two-column layouts), and blend useful explanatory diagrams directly between check questions whenever visual intuition clarifies a derivation or trace. Reuse a matching 3×3 cue if it teaches the same point as a second illustration. Keep any figure the textbook passage explicitly refers to.
7. Make sure there is no overflow error between columns.
8. In the two-column edition, wrap text beside and under pictures, set it ragged-right, and keep inline formulas whole. Fill the left column to the page depth before flowing into the right column, and do not balance the columns at the end of each reading. Inspect the reading order in the rendered PDF.

## The web edition (from Week 3, Day 3)

The day is published as an interactive web reader at `/gate/today/`. It replaces the two PDFs as the student's book; the readings, checks, cues, figures and practice are made exactly as above.

### Design: a new identity every day, from generated layout references

1. Make the day's design with GPT Image through Codex, as for the books: `textbook-designs/style.txt` (the illustration style and palette, used in every image prompt), `cover.png`, and two web layout references instead of the single- and two-column pages: `web-phone.png` (a portrait phone screen: top bar with the logo and a progress line, title band, collapsible section and topic heads, question panel, cue card, check card, See it, Just look, rules card with examples, evaluate button, bottom navigation) and `web-desktop.png` (a centred reading column, small cue pictures, tables only as wide as their content, a pinned figure in the margin, the wrong-answer list under the evaluate button). Change the palette, the type and the panel shapes from the previous day.
2. Reproduce the references in the reader's theme (`THEME_CSS` in `build_reader.py`): page, panel and rule colours for light and dark, the fonts, and one look each for the question panel, check, cue, See it, Just look, rules card, practice and answer panels. Every panel must read in both themes.
3. Give the day its own logo: a new `icon.svg` in the day's palette with a motif from the day's theme, and the PNG and maskable icons made from it. Use it in the top bar, the manifest and the home-screen icon.

### Build

1. Copy `build_reader.py` and `test_reader.js` from the previous day and change the day settings at the top: `LESSONS` (file, course, GATE question, paper page), `BRAND`, `STORE_KEY`, `CLOUD_PATH`, the service-worker version and the theme. The reader reads the four Markdown readings and `index.md` through the Week 2 review renderer (`week2-review/build_review_html.py`); change that shared renderer only by patching it from the day's builder, so `/review/gate/` does not change.
2. The page holds **only the four readings**: no introduction or "how to" block before them and no plan, page-map or editions section after them (Day 2 review). The index keeps that material.
3. Each reading is one section. Its topics (`###`) are accordions: **opening a topic closes the other topics of that section, and opening a section closes the other sections.**
4. **Evaluate each topic, not each section.** Answers are chosen while reading and graded together by an **Evaluate** button at the end of each topic. The GATE question is graded by its own Evaluate button in the last topic (*GATE answer key*), which then opens the worked solution. **Under the button, after evaluation, list every wrong or blank question of that topic again** (the question, the student's choice and the right answer, each with a link back to the question), so the student does not scroll up to find them.
5. **Maths must render in every widget and in every theme**: question panels, options, checks, answers, cue cards, See it, Just look, rules cards, tables, practice, the wrong-answer list and pinned items. Maths is rendered to SVG at build time; the test fails on any raw TeX, any `texerr`, any formula with no size, or any formula whose colour matches its background in light or dark (Week 3, Day 2 had widgets where the maths did not show).
6. **Long-press to pin.** A long press (or right click on desktop) on a figure, a cue picture, a table or a displayed equation pins a copy to a small floating panel that stays on screen while the student scrolls; a tap on the pin enlarges it, × removes it, and up to three pins stack. This replaces scrolling up to a setup table or graph.
7. **Calculator: a Casio fx-100 style scientific calculator.** Keys: SHIFT, ( ), x², √, xʸ, x⁻¹, log, ln, eˣ, 10ˣ, sin / cos / tan and their inverses (degrees or radians), π, e, n!, nPr, nCr, fraction to decimal, Ans, DEL, AC, =, and a two-line display (expression and result). On a phone the display is never a text field that takes focus, so the soft keyboard does not open when the calculator is open; on desktop the physical keyboard types into it.
8. **Size for desktop too.** Cue pictures are at most about 180 px wide on desktop and 38 percent of the card on a phone; teaching figures and diagrams at most about 520 px wide; tables only as wide as their content (Week 3, Day 2 pictures and tables were too big on desktop).
9. Rules cards show the example line under each rule.

### Test and host

1. `test_reader.js` opens the page in headless Chrome at phone size (390 × 844) and desktop size (1366 × 900), in light and dark. It answers every question with its key, evaluates each topic, checks the score and the wrong-answer list (leave one check blank on purpose), checks the maths rules above, the accordion closing, a long-press pin, the calculator (no focused text field on the phone) and that the page never scrolls sideways; it fails on any console error and saves screenshots. Look at the screenshots before hosting.
2. Hosting: `2026/12/deploy-december.sh`. **The new day goes to `/gate/today/`, and the previous day is hosted again at `/gate/week<W>/day<N>/`** (for example Week 3, Day 2 at `/gate/week3/day2/`). Set `GATE_TODAY` to the new day folder and add the previous day folder to the archive list in the script. Each day keeps its own storage key, cloud path, logo and service-worker scope, so the archived page keeps the student's progress.
3. After deploying, open both live links and run `test_reader.js` against `/gate/today/`.

## Solution format

For the GATE answer key in the index and any written solution (always outside the student PDFs), first name the theorems or rules used, then build the solution from them step by step. Prove a theorem when it is important for understanding.

## Keep the create-day files in step

There are three create-day files: this one, [FYUG Semester VI](../../../STUDY-PLAN-V8/task_createday.md) and [FYUG Semester IV](../../../STUDY-PLAN-V8/phy-study-4/task_createday.md). When you improve a rule here and it is a general teaching, figure, layout or tooling rule, add it to the other two in the same change, adapted to their courses, and tell the user which files changed. Also check the other two for an improvement that this file lacks. Leave course-specific rules (question scheduling, day size, practice counts, course quotas) where they are.
