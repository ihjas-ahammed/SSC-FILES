# Week 5, Day 4 sources, illustration provenance and the steps that are left

Week 5, Day 4 is a **web day**. The book is the interactive reader in `reader/`. It was made on 24 December 2026, **while Week 4 Day 3 was still open**, so it is not hosted. No textbook PDF was built; build one only on request.

## When Week 5, Day 3 is finished

The days before it must be hosted first (see their `task.md`). Then run these steps in `week5/day4/`:

1. **Write the Day 3 review.** `python3 draft_review.py ../day3 --write` reads the cloud (GET only) and writes `../day3/day3_review.md`. Replace each TODO with the idea that was missed.
2. **Move the `+createday` items** into `../../task_createday.md`, and the general ones into `STUDY-PLAN-V8/task_createday.md` and `STUDY-PLAN-V8/phy-study-4/task_createday.md`.
3. **Adjust this day:** apply the new rules in `build_reader.py`, `reader_day.js` and the four readings.
4. **Build and check:** `python3 build_reader.py`, then the tests below. Everything that belongs to one day stands in the `CFG` block of `test_reader.js`.
5. **Host:** in `2026/12/deploy-december.sh` set `GATE_TODAY` to `week5/day4`, add `week5/day3` at the end of `GATE_ARCHIVE` and change the two comment lines at the top. Deploy, then check `/gate/today/` and `/gate/week5/day3/`.

The page has its own progress key (`gate_w5d4_v1`) and cloud path (`gate_week5_day4`).

## Brought up to date on 2 January 2027, hosted

The Day 3 review is written (`../day3/day3_review.md`), its two Createday notes are rules 57 and 58, and this day follows the rules up to 57: the engine of Day 3 with this day's readings, colours and graphs, hints, one solution figure in each reading, typeset maths in the graphs, no Python box. Each Just look box is a full proof with its own numbers, and the ridge formula has one too (the review asked for more proof). Rule 58, the line-by-line quest, does not apply: no question of this day has program code.

**Hosted** on 2 January 2027 at `/gate/today/`; Day 3 moved to `/gate/week5/day3/`. The browser test passed 24 of 24 parts on the built page and again on the live page, and this day's cloud path was still empty.

## Sources

The index lists the official question, the books and the pages of each reading. The readings name no book.

- The checks, the practice problems and all their twins are original, on the pattern of the four GATE questions.
- `verify_keys.py` works out all 140 keys: 52 checks, 16 problems and their 68 twins, and the four GATE keys. Data and losses are worked out from the printed numbers with exact fractions, every logic sentence is tested in all its worlds, and the power equations are solved. 136 wrong keys, planted one at a time, were all found.
- 2025 Q.9: the book map names Khattar Ch. 2; in the edition used here surds and indices are in Ch. 4, from p. 86.
- 2026 Q.37 (ridge: bias and variance), 2026 Q.38 and 2026 Q.4 are not used and not given away. 2026 Q.23 and 2024 Q.18 wait for a later chapter.

## Illustrations

The style is in `textbook-designs/style.txt`: cloisonné enamel, saffron only for the thing to look at, no text in the images. All sheets were made by GPT Image through Codex (`gpt-6.1-terra`), one prompt file per sheet (`p_*.txt`, log in `log_*.txt`):

- `cover.png` (only its band is shown) and the layout reference `web-phone.png`;
- `cues-1.png` to `cues-5.png`, 45 terms (`cue_plan.json` gives the order). `cues-fix.png` has two cells drawn again: the balance of the mean and the square on the vector (`REDRAWN` in `make_assets.py`);
- `teach-A.png`: three of its four pictures are used. Its first cell joined only neighbours, not every two points, so that picture is drawn exactly instead (`setup-threads`).

`make_assets.py` crops each cell. `make_tikz.py` draws the nine exact figures (five in the topics, four in the solutions). The four interactive graphs are drawn by `reader_day.js` from their formulas.

## Checks

- `WORKERS=3 NODE_PATH=~/.cache/review-html/node_modules node test_reader.js "file://$PWD/reader/index.html" "$PWD/build/reader-shots" phone` (and `desktop`; side by side about three minutes): 20 of 20 parts on 24 December 2026. It never reaches the cloud database.
- `shots_phone.js`: phone screenshots with the real web fonts, widths and field sizes: no problems.
