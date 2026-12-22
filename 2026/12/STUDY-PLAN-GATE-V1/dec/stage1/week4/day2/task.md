# Week 4, Day 2 sources and illustration provenance

Week 4, Day 2 is a **web day**. The book is the interactive reader in `reader/`, hosted at `/gate/today/`, and Day 1 moves to `/gate/week4/day1/`. No textbook PDF was built; build one only on request.

The reader carries every `+createday` item of `../day1/day1_review.md`. They are now web rules 18–28 in `../../task_createday.md`.

## Sources

The index lists the official question, the books and the pages of each reading. The readings name no book.

- The checks, the practice problems and all their twins are original, on the pattern of the four GATE questions.
- `verify_keys.py` works out all 136 keys from the option texts: 52 checks, 16 problems and their 68 twins. It also works out the four GATE keys. The official keys were not downloaded.

## Illustrations

The style is in `textbook-designs/style.txt`: an isometric technical drawing with thin prussian outlines, flat cerulean and sand tints, one copper accent, and no text in the images.

All sheets were made by GPT Image through Codex (`gpt-6.1-terra`). There is one prompt file per sheet, `textbook-designs/p_*.txt`, with its log in `log_*.txt`:

- `cover.png`;
- the layout references `web-phone.png` and `web-desktop.png`;
- four 3×3 definition sheets, `cues-1.png` to `cues-4.png`, with 36 terms (`cue_plan.json` gives the order);
- `cues-5.png`: four cells drawn again, because the first drawings showed the wrong thing (second derivative, insertion step, inversion count, nearly sorted list);
- two 2×2 teaching sheets, `teach-A.png` and `teach-B.png`. `teach-B.png` was run twice: the first file was a copy of `teach-A.png` from the job beside it.

`make_assets.py` crops each cell to its drawing and saves `assets/term-cues/*.jpg` and `assets/teach-*.jpg`. `make_tikz.py` draws the exact figures `assets/setup-gaps.pdf` and `assets/setup-circle.pdf`. The two interactive graphs are drawn by `reader_day.js` from their formulas.

## Checks

- `test_reader.js` runs eight parts at the same time: phone and desktop, light and dark, answers and tools. It never reaches the cloud database.
- `shots_phone.js` takes phone screenshots with the real web fonts, and checks widths and field sizes.
