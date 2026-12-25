# Week 4, Day 5 sources, illustration provenance and the steps that are left

Week 4, Day 5 is a **web day**. The book is the interactive reader in `reader/`. It was made on 24 December 2026, **before Day 3 was finished**, so it is not hosted. No textbook PDF was built; build one only on request.

## When Day 4 is finished

Day 4 must be hosted first (see `../day4/task.md`). Then run these steps in `week4/day5/`:

1. **Write the Day 4 review.** `python3 draft_review.py ../day4 --write` reads the cloud (GET only) and writes `../day4/day4_review.md`. Replace each TODO with the idea that was missed.
2. **Move the `+createday` items** into `../../task_createday.md`, and the general ones into `STUDY-PLAN-V8/task_createday.md` and `STUDY-PLAN-V8/phy-study-4/task_createday.md`.
3. **Adjust Day 5:** apply the new rules of the Day 3 and Day 4 reviews in `build_reader.py`, `reader_day.js` and the four readings. Change the lines of `index.md` that say the day was made early.
4. **Build and check:** `python3 build_reader.py`, then the tests below. Everything that belongs to one day stands in the `CFG` block of `test_reader.js`.
5. **Host:** in `2026/12/deploy-december.sh` set `GATE_TODAY` to `week4/day5`, add `week4/day4` at the end of `GATE_ARCHIVE` and change the two comment lines at the top. Deploy, then check `/gate/today/` and `/gate/week4/day4/`.

The page has its own progress key (`gate_w4d5_v1`) and cloud path (`gate_week4_day5`).

## Sources

The index lists the official question, the books and the pages of each reading. The readings name no book.

- The checks, the practice problems and all their twins are original, on the pattern of the four GATE questions.
- `verify_keys.py` works out all 140 keys: 54 checks, 16 problems and their 70 twins, and the four GATE keys. The queries run in SQLite on the printed tables, the functions are evaluated on their intervals, the systems are solved with a counter, and both sorts are run. 140 wrong keys, planted one at a time, were all found.
- The official keys were not found on the web. **2025 Q.12:** elimination alone needs no operation on an upper triangular matrix; (B) is the order of the back substitution. **2026 Q.49:** (A) is wrong because insertion sort makes 5 comparisons; (B), (C), (D) hold with and without an early stop.

## Illustrations

The style is in `textbook-designs/style.txt`: blue-and-white glazed tile, saffron only for the thing to look at, no text in the images. All sheets were made by GPT Image through Codex (`gpt-6.1-terra`), one prompt file per sheet (`p_*.txt`, log in `log_*.txt`):

- `cover.png` (only its band is shown) and the layout reference `web-phone.png`;
- `cues-1.png` to `cues-4.png`, 36 terms (`cue_plan.json` gives the order). `cues-1.png` came out covered with flower ornament and is not used; `cues-5.png` holds the same nine terms, drawn plain;
- `cues-6.png`: five terms and three teaching pictures drawn again, because the first ones showed the wrong thing;
- `teach-A.png` and `teach-B.png`. Five of their cells are not used.

`make_assets.py` crops each cell. `make_tikz.py` draws the five exact figures. The three interactive graphs are drawn by `reader_day.js` from their formulas.

## Checks

- `WORKERS=3 NODE_PATH=~/.cache/review-html/node_modules node test_reader.js "file://$PWD/reader/index.html" "$PWD/build/reader-shots" phone` (and `desktop`; side by side about two minutes): 20 of 20 parts on 24 December 2026. It never reaches the cloud database.
- `shots_phone.js`: phone screenshots with the real web fonts, widths and field sizes.
