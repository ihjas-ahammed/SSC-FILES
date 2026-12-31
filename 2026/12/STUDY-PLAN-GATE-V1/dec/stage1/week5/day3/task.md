# Week 5, Day 3 sources, illustration provenance and the steps that are left

Week 5, Day 3 is a **web day**. The book is the interactive reader in `reader/`. It was made on 24 December 2026, **while Week 4 Day 3 was still open**, so it is not hosted. No textbook PDF was built; build one only on request.

## When Week 5, Day 2 is finished

The days before it must be hosted first (see their `task.md`). Then run these steps in `week5/day3/`:

1. **Write the Day 2 review.** `python3 draft_review.py ../day2 --write` reads the cloud (GET only) and writes `../day2/day2_review.md`. Replace each TODO with the idea that was missed.
2. **Move the `+createday` items** into `../../task_createday.md`, and the general ones into `STUDY-PLAN-V8/task_createday.md` and `STUDY-PLAN-V8/phy-study-4/task_createday.md`.
3. **Adjust this day:** apply the new rules in `build_reader.py`, `reader_day.js` and the four readings.
4. **Build and check:** `python3 build_reader.py`, then the tests below. Everything that belongs to one day stands in the `CFG` block of `test_reader.js`.
5. **Host:** in `2026/12/deploy-december.sh` set `GATE_TODAY` to `week5/day3`, add `week5/day2` at the end of `GATE_ARCHIVE` and change the two comment lines at the top. Deploy, then check `/gate/today/` and `/gate/week5/day2/`.

The page has its own progress key (`gate_w5d3_v1`) and cloud path (`gate_week5_day3`).

## Brought up to date on 31 December 2026, not yet hosted

The Day 2 review is written (`../day2/day2_review.md`), its two Createday notes are rules 55 and 56, and this day follows the rules up to 56: the engine of Day 5 with this day's readings, colours and graphs, hints, proof boxes, one solution figure in each reading, an SQL box at the end of the database reading, Python only in the last reading. The browser test passed 24 of 24 parts, and this day's cloud path was still empty.

**Left to do, only hosting:** in `2026/12/deploy-december.sh` set `GATE_TODAY` to `week5/day3`, add `week5/day2` at the end of `GATE_ARCHIVE`, change the two comment lines at the top, deploy (ihjas.two account), and check `/gate/today/` and `/gate/week5/day2/`.

## Sources

The index lists the official question, the books and the pages of each reading. The readings name no book.

- The checks, the practice problems and all their twins are original, on the pattern of the four GATE questions.
- `verify_keys.py` works out all 140 keys: 52 checks, 16 problems and their 68 twins, and the four GATE keys. Queries run in SQLite, the printed limits are read and solved with SymPy, matrices are tested with exact fractions, and the printed functions are run with their calls counted. 136 wrong keys, planted one at a time, were all found.
- **SymPy** is needed for the build. It lies in `~/.cache/review-html/py`; if the folder is gone: `python3 -m pip install --target ~/.cache/review-html/py sympy`.
- **2024 Q.60:** `map_2024.md` names Thomas §4.5; in the edition used here l'Hôpital's rule is §7.5.
- 2026 Q.45 (another limit of this kind), 2026 Q.39, 2026 Q.58 and 2024 Q.41 (recursion) and 2025 Q.56 (EXISTS and NULL) are not used and not given away.

## Illustrations

The style is in `textbook-designs/style.txt`: wood inlay, turquoise only for the thing to look at, no text in the images. All sheets were made by GPT Image through Codex (`gpt-6.1-terra`), one prompt file per sheet (`p_*.txt`, log in `log_*.txt`):

- `cover.png` (only its band is shown) and the layout reference `web-phone.png`;
- `cues-1.png` to `cues-5.png`, 40 terms (`cue_plan.json` gives the order; the fifth sheet has 2 by 2 cells). The dial of the rotation matrix was drawn with the clock, so `make_assets.py` mirrors it (`MIRRORED`);
- `teach-A.png`: four teaching pictures.

`make_assets.py` crops each cell. `make_tikz.py` draws the four exact figures. The four interactive graphs are drawn by `reader_day.js` from their formulas.

## Checks

- `WORKERS=3 NODE_PATH=~/.cache/review-html/node_modules node test_reader.js "file://$PWD/reader/index.html" "$PWD/build/reader-shots" phone` (and `desktop`; side by side about three minutes): 20 of 20 parts on 24 December 2026. It never reaches the cloud database.
- `shots_phone.js`: phone screenshots with the real web fonts, widths and field sizes: no problems.
