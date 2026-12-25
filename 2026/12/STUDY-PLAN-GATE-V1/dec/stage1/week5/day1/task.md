# Week 5, Day 1 sources, illustration provenance and the steps that are left

Week 5, Day 1 is a **web day**. The book is the interactive reader in `reader/`. It was made on 24 December 2026, **while Week 4 Day 3 was still open**, so it is not hosted. No textbook PDF was built; build one only on request.

## When Week 4 is finished

Week 4 Day 4 and Day 5 must be hosted first (see their `task.md`), and the Week 4 review comes before this day if the user wants one. Then run these steps in `week5/day1/`:

1. **Write the Day 5 review.** `python3 draft_review.py ../../week4/day5 --write` reads the cloud (GET only) and writes `../../week4/day5/day5_review.md`. Replace each TODO with the idea that was missed.
2. **Move the `+createday` items** into `../../task_createday.md`, and the general ones into `STUDY-PLAN-V8/task_createday.md` and `STUDY-PLAN-V8/phy-study-4/task_createday.md`.
3. **Adjust this day:** apply the new rules of the Week 4 reviews in `build_reader.py`, `reader_day.js` and the four readings.
4. **Build and check:** `python3 build_reader.py`, then the tests below. Everything that belongs to one day stands in the `CFG` block of `test_reader.js`.
5. **Host:** in `2026/12/deploy-december.sh` set `GATE_TODAY` to `week5/day1`, add `week4/day5` at the end of `GATE_ARCHIVE` and change the two comment lines at the top. Deploy, then check `/gate/today/` and `/gate/week4/day5/`.

The page has its own progress key (`gate_w5d1_v1`) and cloud path (`gate_week5_day1`).

## Sources

The index lists the official question, the books and the pages of each reading. The readings name no book.

- The checks, the practice problems and all their twins are original, on the pattern of the four GATE questions.
- `verify_keys.py` works out all 140 keys: 52 checks, 16 problems and their 68 twins, and the four GATE keys. Tests are counted with exact fractions, the games are played out, and the digit questions go through all three-digit numbers. 136 wrong keys, planted one at a time, were all found.
- **2026 Q.47:** the summary in `map_2026.md` describes another question (a posterior probability). The stem here is copied from the official paper, p. 31.

## Illustrations

The style is in `textbook-designs/style.txt`: plasticine relief, tomato red only for the thing to look at, no text in the images. All sheets were made by GPT Image through Codex (`gpt-6.1-terra`), one prompt file per sheet (`p_*.txt`, log in `log_*.txt`):

- `cover.png` (only its band is shown) and the layout reference `web-phone.png`;
- `cues-1.png` to `cues-4.png`, 36 terms (`cue_plan.json` gives the order). `cues-4.png` came out in four rows instead of three; `REDRAWN` and `joined()` in `make_assets.py` take its cells from there;
- `teach-A.png`: four teaching pictures. Its first run left an empty file, so `run_images.sh` now asks for a file that is not empty.

`make_assets.py` crops each cell. `make_tikz.py` draws the five exact figures. The four interactive graphs are drawn by `reader_day.js` from their formulas.

## Checks

- `WORKERS=3 NODE_PATH=~/.cache/review-html/node_modules node test_reader.js "file://$PWD/reader/index.html" "$PWD/build/reader-shots" phone` (and `desktop`; side by side about two minutes): 20 of 20 parts on 24 December 2026. It never reaches the cloud database.
- `shots_phone.js`: phone screenshots with the real web fonts, widths and field sizes: no problems.
