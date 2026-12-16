# Make the weekly GATE DA review book

This file holds the rules for the weekly review book only. For every general teaching, figure, layout and tooling rule, follow the current [create-day file](../task_createday.md): exam stems transcribed in full, figures redrawn and never printed as official or textbook crops, defined terms in bold at first use, Just look boxes, check questions with a progress bar, delayed answers, 3×3 cue sheets and 2×2 teaching sheets made through Codex, Python and C with syntax colours, and the two A4 editions. Where this file and the create-day file disagree on a review matter, this file wins.

Updated 2026-12-15 from the Week 2 review (`../week2-review/make_review.md`). Before starting, read [speed.md](../week2-review/speed.md): the build order, the reusable scripts and the traps that cost time.

## Read before writing

1. Read every day of the target week: each day's `review.md`, `index.md`, reading notes and source map. Create the week-specific `make_review.md` in the review folder (for example `week2-review/`). In it, record each request for more explanation, each problem flagged for review, and any special vocabulary, figure or exercise instruction. Resolve "all" to the whole practice set of that reading.
2. Read the previous week's test evaluation if there is one (`week<W>_test_report.html`, `week<W>_question_explorer.html`). List every wrong and every blank question by reading, with the idea it missed. These lists drive Part B.
3. Keep the days and their readings in the original order. Reuse the verified GATE stems, figures and original practice questions. Keep the practice identifiers (P1, P2, …) so the review references still match.

## Part A · One section per reading

Give each reading these blocks, in this order.

1. **Previous-year question.** The full stem, all options and any figure (a TikZ redraw, checked against the rendered paper).
2. **Theorems and rules used.** State each one before the solution uses it. Prove a theorem when the proof helps understanding; a short proof may sit in a Just look box.
3. **Worked solution.** Build it from those theorems, step by step, in numbered steps. Put a figure, trace table or Just look box between steps where it helps.
4. **Similar GATE question.** One genuine question from another paper (GATE DA 2024–2026, the DA 2024 sample paper, or a GATE CS paper). Record its paper, year, question number and PDF page. Transcribe it in full; label a condensed version as a restatement. Put its answer at the back.
5. **More explanation** (only where `review.md` asks for it). Start with definitions, statements and prerequisites, each defined term with its 3×3 cue and a check question. Then give **four fully worked examples**, from a direct use to a case that tests an important distinction. Each worked example carries a figure: a crop of a 2×2 teaching sheet or an exact diagram.
6. **Practice, solved.** Reprint every original practice problem with a worked solution, then **one new similar problem** to try. A problem flagged in `review.md` gets **four** new problems; the first is its similar problem. Each new problem carries all its data. Write sub-parts a), b) on separate lines.

## Part B · Repair from the previous week's test

1. One section per weak area found in the evaluation (group readings that lost marks for the same reason). Open with **What slipped**: the result and the missed idea, in one or two sentences. Do not reprint the test questions; list their numbers to redo.
2. Re-teach from scratch: definitions with cues and checks, the rules used, **four worked examples**, and four practice items with answers at the back.
3. Close with short repair cards for readings that lost one or two marks: the rule, one worked example and two practice items each. Add a pacing card if the test shows unanswered questions at the end.

## Part C · Spaced practice

1. A dated return schedule with growing gaps (for example +1, +3, +7, +14 and +28 days from the build date), each with a task and a time.
2. A mixed recall set with one item per reading of this week, shuffled. A keep-alive set with one item per topic that scored well in the previous test. Answers at the back.
3. A retest of only the wrong and blank items of the previous test, on its own date, timed.

## Answers and navigation

1. Collect every check answer, new-problem answer and similar-GATE answer in an **Answers** part at the back, grouped by section, in comfortable type (`~8.5–9 pt`). Never print an answer next to its question.
2. Number the checks through the whole book; each check box shows its place in the section and a progress bar for the book.
3. Give both editions a contents page and PDF bookmarks by part, day and reading.

## Build

1. Write the content as Markdown in `review_sources/` (one file per day, plus the repair, spaced and front files) and build both editions from it with a script (`build_review.py`): `week<W>_review.pdf` (single column, `~10.5–11 pt` body, cues 40–45 mm) and `week<W>_review_adapt.pdf` (two columns, `~9.5–10 pt` body, cues 32–36 mm, left column filled first). Keep the `.tex` beside the PDFs.
2. Make the GPT Image assets through Codex as the create-day file describes: a cover, two layout references, the 3×3 cue sheets and the 2×2 teaching sheets. If Codex is unavailable, write every prompt to `image-prompts.txt` in the review folder and build with placeholder boxes in place of the missing images; the builder must print a box with the alt text for any missing file, so the book builds before the art exists.
3. Draw exact figures (exam graphs, trees, Venn diagrams, coin rows, plots) in TikZ with a script (`make_figs.py`). Never trust a generated image for counts, labels or geometry: check every generated panel and regenerate a wrong one in a fix-up sheet.
4. Render both editions and inspect them: headings left alone at a page or column foot, half-empty pages, overfull lines, cue next to its definition, options on their own line. Fix and rebuild. Report page counts and sizes.

# Solution format

First of all write down the theorems used and create the solutions from those theorems step by step, and prove the theorem if it is important for understanding
