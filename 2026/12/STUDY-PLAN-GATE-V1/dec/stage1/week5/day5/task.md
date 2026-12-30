# Week 5, Day 5 sources, illustration provenance and the steps that are left

Week 5, Day 5 is a **web day**. The book is the interactive reader in `reader/`. It was started on 24 December 2026 and finished on 30 December, **while Week 5 Day 2 was the hosted day**, so it is not hosted. No textbook PDF was built; build one only on request.

## When Week 5, Day 4 is finished

The days before it must be hosted first (see their `task.md`). Then run these steps in `week5/day5/`:

1. **Write the Day 4 review.** `python3 draft_review.py ../day4 --write` reads the cloud (GET only) and writes `../day4/day4_review.md`. Replace each TODO with the idea that was missed.
2. **Move the `+createday` items** into `../../task_createday.md`, and the general ones into `STUDY-PLAN-V8/task_createday.md` and `STUDY-PLAN-V8/phy-study-4/task_createday.md`.
3. **Adjust this day:** it follows the web rules up to 54 (30 December 2026). Apply the newer ones in `build_reader.py`, `reader_day.js` and the four readings.
4. **Build and check:** `python3 build_reader.py`, then the tests below. Everything that belongs to one day stands in the `CFG` block of `test_reader.js`.
5. **Host:** in `2026/12/deploy-december.sh` set `GATE_TODAY` to `week5/day5`, add `week5/day4` at the end of `GATE_ARCHIVE` and change the two comment lines at the top. Deploy, then check `/gate/today/` and `/gate/week5/day4/`.

The page has its own progress key (`gate_w5d5_v1`) and cloud path (`gate_week5_day5`).

## Sources

The index lists the official question, the books and the pages of each reading. The readings name no book.

- The checks, the practice problems and all their twins are original, on the pattern of the four GATE questions.
- `verify_keys.py` works out all 140 keys: 52 checks, 16 problems and their 68 twins, and the four GATE keys. Queries run in SQLite, probabilities are areas, orthonormal vectors are exact fractions, and searches are run step by step. 136 wrong keys, planted one at a time, were all found.
- 2026 Q.51 and 2025 Q.27 are MSQs with only one right option. `MSQ_ONE` in `build_reader.py` keeps them as MSQs in the page.
- 2026 Q.51: the paper breaks the four queries by clause; here each stands in running text. The two tables stand side by side as in the paper.
- Not used and not given away: 2026 Q.52 (centering matrix), 2025 Q.28 ($I+xx^T$), 2026 Q.39 and 2026 Q.58 (recursion), 2024 Q.41, 2026 Q.34 and 2025 Q.21 (exponential).

## New in the reader: tables of an SQL box (web rule 52)

"Tables" opens the tables of an SQL box: every cell and every name is a field, a cross takes out a row or a column, "+ Row", "+ Column" and "+ Table" add one, an empty cell is null. Run uses these tables. They stay on the device; Reset brings the printed ones back. The code is the block "the tables of an SQL box can be changed" in `reader_day.js`, the button in `setupCode`, and `.tbed` in `build_reader.py`; the test is in the part `mech`. **Week 5 Day 3 also has SQL and is hosted first: copy the block there.**

## Illustrations

The style is in `textbook-designs/style.txt`: linocut print, brick red only for the thing to look at, no text in the images. The sheets were made by GPT Image through Codex, one prompt file per sheet (`p_*.txt`, log in `log_*.txt`):

- `cover.png` (only its band is shown) and the layout reference `web-phone.png`;
- `cues-1.png` to `cues-5.png`, 40 terms. `cues-1.png` was a cut-off file and was made again on 30 December; `cues-3.png` was the sheet of another day and was taken back from its log;
- `teach-A.png`: three of its four pictures are used;
- `cues-exact.png`, drawn by `textbook-designs/make_exact.py`: seven term pictures and `teach-shadow`, which the image model had drawn wrongly (`REDRAWN` in `make_assets.py`).

`make_assets.py` crops each cell. `make_tikz.py` draws the eight exact figures: four for the proofs and four for worked solutions. The four interactive graphs are drawn by `reader_day.js` from their formulas.

## Checks

- `NODE_PATH=~/.cache/review-html/node_modules WORKERS=1 node test_reader.js "file://$PWD/reader/index.html" "$PWD/build/reader-shots" phone-light` (and `phone-dark`, `desktop-light`, `desktop-dark`, side by side): 24 of 24 parts on 30 December 2026. It never reaches the cloud database.
- `shots_phone.js`: phone screenshots with the real web fonts, widths and field sizes: no problems. Since this day it finds Chrome in a cloud session and keeps the cloud blocked behind a proxy.
