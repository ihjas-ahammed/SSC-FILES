# Week 4, Day 3 sources and illustration provenance

Week 4, Day 3 is a **web day**. The book is the interactive reader in `reader/`, hosted at `/gate/today/`, and Day 2 moves to `/gate/week4/day2/`. No textbook PDF was built; build one only on request.

The reader carries every `+createday` item of `../day2/day2_review.md`. They are now web rules 29–35 and rules 9 and 16 of *Prepare the four readings* in `../../task_createday.md`.

## Sources

The index lists the official question, the books and the pages of each reading. The readings name no book.

- The checks, the practice problems and all their twins are original, on the pattern of the four GATE questions.
- `verify_keys.py` works out all 142 keys: 55 checks, 16 problems and their 71 twins. It also works out the four GATE keys. The SQL keys come from running the printed query on the printed tables. The official keys were not downloaded.

## Illustrations

The style is in `textbook-designs/style.txt`: leaded stained glass, a few big flat panes, one amber-rust pane for the thing to look at, and no text in the images.

All sheets were made by GPT Image through Codex (`gpt-6.1-terra`). There is one prompt file per sheet, `textbook-designs/p_*.txt`, with its log in `log_*.txt`:

- `cover.png` (the page shows only its band with the drawing);
- the layout references `web-phone.png` and `web-desktop.png`;
- four 3×3 definition sheets, `cues-1.png` to `cues-4.png`, with 36 terms (`cue_plan.json` gives the order);
- `cues-5.png`: nine cells drawn again, because the first drawings showed the wrong thing or were weak (test set, derivative, foreign key, Gram matrix, linear combination, logit, mean error, the sieves, projection);
- two 2×2 teaching sheets, `teach-A.png` and `teach-B.png`. Three of their cells are not used; exact figures replace them.

`make_assets.py` crops each cell to its drawing and saves `assets/term-cues/*.jpg` and `assets/teach-*.jpg`. `make_tikz.py` draws the seven exact figures `assets/setup-*.pdf`. The two interactive graphs are drawn by `reader_day.js` from their formulas.

`reader/tex-svg.js` is MathJax, copied by the builder. The page loads it only when a note holds a formula.

## Checks

- `test_reader.js` runs twenty parts: phone and desktop, light and dark, and in each the answers (two halves), the tools, the notes, and the new Day 3 parts with two devices that share a stand-in for the cloud. It never reaches the cloud database.
- `shots_phone.js` takes phone screenshots with the real web fonts, and checks widths and field sizes.
