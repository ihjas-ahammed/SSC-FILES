# Build the next weekly review faster

What the Week 2 review build (2026-12-15) taught. Read this before starting the Week 3 review. The rules themselves are in [make_review_default.md](../week2/make_review_default.md); this file is about speed and the traps that cost time.

## 1. Order of work

Start the slow, independent jobs first, then write while they run.

1. **First 15 minutes:** read the day `review.md` files and the test report, list the terms that need cues and the worked examples that need panels, and write every Codex prompt (`textbook-designs/p_*.txt`). Launch all Codex jobs in the background in one go: cover, two layout references, every 3×3 cue sheet, every 2×2 teaching sheet.
2. **While Codex runs:** write `review_sources/*.md`, then `make_figs.py`.
3. **When sheets arrive:** look at each one, launch a single fix-up sheet for all wrong panels together, and run `make_crops.py`.
4. **Then build:** copy `build_review.py`, `make_crops.py` and `make_figs.py` from `week2-review/` and change only `ORDER`, `TITLE`, `SUBTITLE` and the figure list. Do not write a new builder.
5. **Last:** inspect the pages, write `make_review.md`, and update the instruction files.

In Week 2 the builder was written last, and its LaTeX bugs were fixed one compile at a time. Copying the working builder removes that whole loop.

## 2. Reuse these files as they are

| File | What it does | Change for a new week |
| --- | --- | --- |
| `build_review.py` | Markdown dialect → LaTeX → both editions; answers moved to the back; check numbering and progress bars; placeholder for a missing image | `ORDER`, `TITLE`, `SUBTITLE`, output names in `EDITIONS` |
| `make_crops.py` | cuts `cues-N.png` 3×3 and `teach-X.png` 2×2 into `cues/` and `teach/` (JPG, 900 px, quality 86, inset 3.5 % / 4 %) | nothing |
| `build_review_html.py` + `tex2svg.js` + `test_review_html.js` | the same sources → `review_material.html` (phone edition) and its headless test | `BRAND`, `KICKER`, and the masthead text in `TEMPLATE` |
| `make_figs.py` | TikZ figures → `diagrams/*.pdf`; `python3 make_figs.py name1 name2` rebuilds only those | the `F[...]` entries |
| `review_sources/front.md` | how-to-use page | the part table |
| `review_sources/spaced.md` | schedule + recall sets | dates and items |

The source dialect is documented in the header of `build_review.py`. Write `:::ans` straight after its question; the builder moves it to the back.

## 3. Codex

- Command: `codex exec -m gpt-6.1-terra -c model_reasoning_effort="low" --skip-git-repo-check -s workspace-write -C <dir> - < p_NAME.txt`, one background job per sheet, all at once.
- A job can print "Argument list too long" or leave a 0-byte file and still save the PNG a little later. Check the file before you regenerate. If it never saves, copy the newest PNG from `~/.codex/generated_images/`.
- Codex leaves empty `.agents .aws .codex .git` folders in the `-C` folder. Remove them with `rmdir`; never use `rm -rf`, which asks for permission and stalls the build.
- **Never ask Codex for counts, framings or exact symbols.** All three Week 2 failures were of this kind: a seesaw that tilted when it should balance, coin rows framing the wrong row, and a plus sign drawn where a cross was asked for. Draw anything with a count, a label, a grid or geometry in TikZ from the start (coin rows, trees, Venn counts, graphs, number lines). Use Codex only for metaphors (boxes and tags, jars, sieves, bridges, balloons).
- Leave the fix-up sheet's unused cells blank and ask for all bad panels on one sheet.

## 4. TikZ figures

- Compile with **xelatex**. LuaLaTeX fails here: `luatex85.sty` is missing.
- Use `\documentclass[border=3pt]{standalone}`, not the `tikz` class option, so one picture makes one page.
- With a stretched axis (`x=0.17cm`), `circle (0.2)` draws an ellipse. Give radii and marker offsets in **mm**.
- Exam figures: read the positions from the rendered paper page (`pdftoppm -r 100 -f P -l P`), not from memory. Copy a verified redraw from an earlier day's `assets/` when the question repeats (Week 2 reused `week2/day3/assets/exam-q4.pdf`).
- Check all figures at once with a contact sheet: `pdftoppm -r 70 -png -singlefile` each PDF, then `magick montage ... -tile 4x3`.

## 5. Similar GATE questions

- Extract all papers once at the start: `for f in ../../../PYQ/CS/*.pdf ../../../PYQ/DA*.pdf; do pdftotext -layout "$f" <scratchpad>/pyqtxt/$(basename "$f").txt; done`, then `grep -il` by keyword. The PYQ folder is `STUDY-PLAN-GATE-V1/PYQ/`.
- The DA 2024 sample paper (`PYQ/DA2024_SAMPLE.pdf`) is the best source for DA-style twins. It has **no answer key**: solve each one by hand and give the reason in the answer.
- **Verify the page number** with `pdftotext -f N -l N` before writing it. Four Day 4 page numbers were wrong at first.

## 6. Test evaluation → Part B

- `week<W>_test_report.html` gives counts per reading; `week<W>_question_explorer.html` gives each question, your answer and the key. Make one table of wrong and blank items by reading first. Then group the readings by the idea they missed: one Part B section per idea, not per reading.
- Readings that lost only one or two marks go on short cards (rule, one example, two practice). This kept Part B to 8 sections.

## 7. LaTeX traps already fixed in `build_review.py`

Keep these fixes if you edit the builder:

| Symptom | Cause | Fix in place |
| --- | --- | --- |
| `Command \newbox already defined` | tcolorbox named `newbox` (also `checkbox`, `\tab`) | names `trynewbox`, `qcheckbox`, `\daytab` |
| `\tikz@deactivatthings` error in a list | TikZ macro used inside an enumitem label | `\DeclareRobustCommand` for `\stepnum`, `\progress`, `\circmark`, `\sqmark`, `\flagbadge` |
| `Illegal unit of measure` | `\dimexpr(1-0.34)\linewidth` | compute `1 - w` in Python |
| image not found | xelatex runs in `build/` | absolute image paths |
| empty half-columns in the two-column edition | `\needspace` measures the page, not the column, inside multicols | soft break `\vskip 0pt plus N \penalty-150 \vskip 0pt plus -N` in the adapt edition |
| cover title "Week2Review" | spaces lost in the TikZ node | `\hspace{0.3em}` between words |
| 20 pt overfull in solution boxes | side figure started on the title line | `\par\noindent` before the minipages |
| check options run on after the question | paragraph lines joined | a line starting `(a)` becomes its own line, options separated by `\quad` |
| 82 pages, many half empty | `\clearpage` before every section | `\needspace{0.28\textheight}` instead (82 → 74 pages) |

## 8. Inspection that finds problems fast

1. Whole book at once: `pdftoppm -r 32 -png book.pdf p`, then `magick montage p-*.png -tile 12x4 -geometry +2+2`. Look for half-empty pages, a heading alone at a column or page foot, and a box title alone at a page foot.
2. Zoom only the suspect pages: `pdftoppm -r 75 -f N -l N`.
3. Count problems in the logs: `grep -c Overfull build/*.log`.
4. Run each check on the single-column edition first, then on the two-column one; most fixes carry over.

## 9. Do not

- Do not wait for the art before the first build: a missing image builds as a placeholder box, so build early and often.
- Do not crop official papers or textbooks; redraw.
- Do not wait on a Codex job; there is always source text to write.

## 10. Web app edition (Week 3 review on)

1. **Start from the latest day reader.** Copy its `build_*.py`, `reader_day.js` and test into the review folder; point the builder at `review_sources/` and `practice.md`, and give it the week's storage names. The Week 3 builder (`week3-review/build_review_app.py`) is the template.
2. **Build after the first day file.** One file builds in seconds and prints every GATE key it reads; a wrong key or a TeX error shows at once.
3. **Write the keys while writing the question,** and re-derive every count (join rows, quotient tuples, IDS removals, digit counts) before moving on. The builder's key-spread check stops on a lopsided part; reorder options then.
4. **Test one mode first.** `ONLY=phone-light node test_review_app.js` takes about 4 minutes for six parts and the full paper; the other three modes together take another 10. Run them in the background.
5. **Traps already fixed:** a section without a `###` topic has no topic to finish (progress stops below 100%); the practice parser stripped code indentation (now kept after the three-space prefix); paper tables became cards on a phone (now real tables that stack).
6. **Hosting:** the new review takes `/review/gate/`; the previous one moves to `/review/gate-<n>/` with its own manifest scope and cache prefix. Stage with `deploy-december.sh --prepare DIR` and check both before deploying.
