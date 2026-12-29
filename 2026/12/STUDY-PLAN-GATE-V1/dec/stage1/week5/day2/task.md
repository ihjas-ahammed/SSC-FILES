# Week 5, Day 2 sources, illustration provenance and the steps that are left

Week 5, Day 2 is a **web day**. The book is the interactive reader in `reader/`. It was made on 24 December 2026, **while Week 4 Day 3 was still open**, so it is not hosted. No textbook PDF was built; build one only on request.

## Hosted on 29 December 2026

Brought to the newest rules that day from the Day 1 review (`../day1/day1_review.md`) and hosted at `/gate/today/`: the mechanics of Day 1 (hint and second try, confidence dots, number fields that calculate), rules 51 to 54, four Just look boxes as proofs with their own numbers, a hint for every problem, one solution figure in each reading, and no Python box (no question used Python). Rule 52 has nothing to do here: the day has no SQL.

**Next day:** write this day's review with `python3 draft_review.py ../day2 --write` (run it in `week5/day3/`), move the Createday notes, bring `../day3` up to date from this folder, then set `GATE_TODAY` to `week5/day3` and add `week5/day2` to `GATE_ARCHIVE` in `2026/12/deploy-december.sh`.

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

`make_assets.py` crops each cell. `make_tikz.py` draws the nine exact figures (the GATE tree, four `setup-`, four `sol-`). The four interactive graphs are drawn by `reader_day.js` from their formulas.

## Checks

- `CHROME=/opt/pw-browsers/chromium WORKERS=2 NODE_PATH=~/.cache/review-html/node_modules node test_reader.js "file://$PWD/reader/index.html" "$PWD/build/reader-shots" phone` (and `desktop`): 24 of 24 parts on 29 December 2026. It never reaches the cloud database.
- `shots_phone.js`: phone screenshots with the real web fonts, widths and field sizes: no problems.
