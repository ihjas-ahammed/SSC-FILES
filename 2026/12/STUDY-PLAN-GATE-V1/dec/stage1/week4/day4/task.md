# Week 4, Day 4 sources, illustration provenance and the steps that are left

Week 4, Day 4 is a **web day**. The book is the interactive reader in `reader/`. It was made on 24 December 2026, **before Day 3 was finished**, so it is not hosted yet and it does not hold the Day 3 review. No textbook PDF was built; build one only on request.

## When Day 3 is finished

Run these steps in `week4/day4/`. The readings, pictures, keys and tests are ready, so only the review has to go in.

1. **Write the Day 3 review.** `python3 draft_review.py ../day3 --write` reads the cloud (GET only) and writes `../day3/day3_review.md` with the scores, every wrong or blank item, the attempts and the typed notes. Replace each TODO with the idea that was missed.
2. **Move the `+createday` items** into `../../task_createday.md`, and the general ones into `STUDY-PLAN-V8/task_createday.md` and `STUDY-PLAN-V8/phy-study-4/task_createday.md`.
3. **Adjust Day 4:** apply the new rules in `build_reader.py` and `reader_day.js`, and in the four readings where an idea of Day 3 needs a repair. Add one sentence about the repair to `index.md`, and change its two lines that say the day was made early.
4. **Build and check:** `python3 build_reader.py` (it stops when a printed key is wrong), then the tests below. Everything that belongs to one day stands in the `CFG` block at the top of `test_reader.js`.
5. **Host:** in `2026/12/deploy-december.sh` set `GATE_TODAY` to `week4/day4`, add `week4/day3` at the end of `GATE_ARCHIVE` and change the two comment lines at the top that name them. Deploy, then check `/gate/today/` and `/gate/week4/day3/`.

The page has its own progress key (`gate_w4d4_v1`) and cloud path (`gate_week4_day4`), so nothing of Day 3 is touched.

## Sources

The index lists the official question, the books and the pages of each reading. The readings name no book.

- The checks, the practice problems and all their twins are original, on the pattern of the four GATE questions.
- `verify_keys.py` works out all 142 keys: 55 checks, 16 problems and their 71 twins, and the four GATE keys. Binary search and alpha-beta are run, the solutions of an equation are listed one by one, and the best slope is checked against a slightly smaller and a slightly larger one. 142 wrong keys, planted one at a time, were all found. The official keys were not downloaded.
- **2025 Q.43:** the note in the Stage 1 list ("y ≤ 5") is wrong. The key is (C).

## Illustrations

The style is in `textbook-designs/style.txt`: sewn felt, a few big pieces, raspberry for the thing to look at, and no text in the images.

All sheets were made by GPT Image through Codex (`gpt-6.1-terra`). There is one prompt file per sheet, `textbook-designs/p_*.txt`, with its log in `log_*.txt`:

- `cover.png` (the page shows only its band with the drawing) and the layout reference `web-phone.png`. `web-desktop.png` was not saved completely and is not used;
- four 3×3 definition sheets, `cues-1.png` to `cues-4.png`, with 36 terms (`cue_plan.json` gives the order);
- `cues-5.png` and `cues-6.png`: six pictures drawn again, because the first ones showed the wrong thing (residual sticks, the turning line, mean, balance, linear search, search range). In `cues-5.png` one stick was made longer and two balls were moved, so that the picture is exact; `cues-5-raw.png` is the sheet before that;
- two 2×2 teaching sheets, `teach-A.png` and `teach-B.png`. Three of their cells are not used.

`make_assets.py` crops each cell to its drawing. `make_tikz.py` draws the eleven exact figures: the two trees of the GATE question as printed, and ten `assets/setup-*.pdf`. The two interactive graphs are drawn by `reader_day.js` from their formulas.

`reader/tex-svg.js` is MathJax, copied by the builder. The page loads it only when a note holds a formula.

## Checks

- `test_reader.js` runs twenty parts: phone and desktop, light and dark, and in each the answers (two halves), the tools, the notes, and two devices that share a stand-in for the cloud. It never reaches the cloud database. Run one group with a word, for example `node test_reader.js <url> <outdir> phone`; `WORKERS` sets the browsers of a group.
- `shots_phone.js` takes phone screenshots with the real web fonts, and checks widths and field sizes.
