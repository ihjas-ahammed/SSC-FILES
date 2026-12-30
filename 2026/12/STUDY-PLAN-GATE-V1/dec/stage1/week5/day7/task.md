# Week 5, Day 7 sources, illustration provenance and the steps that are left

Week 5, Day 7 is a **web day**. The book is the interactive reader in `reader/`. It was made on 30 December 2026, **while Week 5 Day 2 was the hosted day**, so it is not hosted. No textbook PDF was built; build one only on request.

## When Week 5, Day 6 is finished

The days before it must be hosted first (see their `task.md`). Then run these steps in `week5/day7/`:

1. **Write the Day 6 review.** `python3 draft_review.py ../day6 --write` reads the cloud (GET only) and writes `../day6/day6_review.md`. Replace each TODO with the idea that was missed.
2. **Move the `+createday` items** into `../../task_createday.md`, and the general ones into `STUDY-PLAN-V8/task_createday.md` and `STUDY-PLAN-V8/phy-study-4/task_createday.md`.
3. **Adjust this day:** it follows the web rules up to 54 (30 December 2026). Apply the newer ones in `build_reader.py`, `reader_day.js` and the four readings.
4. **Build and check:** `python3 build_reader.py`, then the tests below. Everything that belongs to one day stands in the `CFG` block of `test_reader.js`.
5. **Host:** in `2026/12/deploy-december.sh` set `GATE_TODAY` to `week5/day7`, add `week5/day6` at the end of `GATE_ARCHIVE` and change the two comment lines at the top. Deploy, then check `/gate/today/` and `/gate/week5/day6/`.

The page has its own progress key (`gate_w5d7_v1`) and cloud path (`gate_week5_day7`).

## Sources

The index lists the official question, the books and the pages of each reading. The readings name no book.

- The checks, the practice problems and all their twins are original, on the pattern of the four GATE questions.
- `verify_keys.py` works out all 140 keys: 52 checks, 16 problems and their 68 twins, and the four GATE keys. Tables are created in SQLite and rows are tried, derivatives come from exact power series, matrices are multiplied, and the programs of the reading are run with a counter. 136 wrong keys, planted one at a time, were all found.
- SQLite alone allows null in a primary key that is not `INTEGER`; the checker adds `NOT NULL` there, as the SQL standard asks.
- Not used and not given away: 2026 Q.45, Q.35, Q.58 and Q.46, 2025 Q.28, Q.16 and Q.57, 2024 Q.41.
- No code box today, so `CFG.code` is null in `test_reader.js`.

## Illustrations

The style is in `textbook-designs/style.txt`: soft chalk pastel, tangerine only for the thing to look at, no text in the images. The sheets were made by GPT Image through Codex, one prompt file per sheet (`p_*.txt`, log in `log_*.txt`):

- `cover.png` (only its band is shown) and the layout reference `web-phone.png`;
- `cues-1.png` to `cues-5.png`, 40 terms; `rotation-matrix` and `full-turn` are mirrored in `make_assets.py`, because a positive angle turns against the clock;
- `teach-A.png`: three of its four pictures are used;
- `cues-exact.png`, drawn by `textbook-designs/make_exact.py`: the wheel with exactly six arrows (the image model drew eight).

`make_assets.py` crops each cell. `make_tikz.py` draws the eight exact figures: four for the proofs and four for worked solutions. The four interactive graphs are drawn by `reader_day.js` from their formulas.

## Checks

- `NODE_PATH=~/.cache/review-html/node_modules WORKERS=1 node test_reader.js "file://$PWD/reader/index.html" "$PWD/build/reader-shots" phone-light` (and `phone-dark`, `desktop-light`, `desktop-dark`, side by side): 24 of 24 parts ok on 30 December 2026. It never reaches the cloud database.
- `shots_phone.js`: phone screenshots with the real web fonts, widths and field sizes: no problems.
