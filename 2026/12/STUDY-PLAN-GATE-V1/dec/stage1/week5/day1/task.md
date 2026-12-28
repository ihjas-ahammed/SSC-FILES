# Week 5, Day 1 sources, illustration provenance and the steps that are left

Week 5, Day 1 is a **web day**. The book is the interactive reader in `reader/`. It was made ahead on 24 December 2026 as Week 4, Day 5. Week 4 ended after Day 4, so it became Week 5, Day 1 on 28 December, and it was brought to the newest rules then. No textbook PDF was built; build one only on request.

**What changed on 28 December** (rules 36 to 50 of [task_createday.md](../../task_createday.md)): five Just look boxes are proofs, three of them with a graph to drag; every practice problem has a hint, steps on their own lines and, in each reading, one solution figure; the Python boxes are gone and one SQL box runs in the page; number fields calculate after `=`; confidence dots, the scroll stop, fixed dots, notes with maths.

The page has its own progress key (`gate_w5d1_v2`) and cloud path (`gate_week5_day1_v2`). A test page once wrote "page opened" to `gate_week5_day1`, so that path is not used.

**Next day:** when this day is finished, write its review with `python3 draft_review.py ../day1 --write` (run it in `week5/day2/`, with `TZ=Asia/Kolkata` on a machine with another clock), move the Createday notes, bring `../day2` to the newest rules (copy the mechanics of this folder), then set `GATE_TODAY` to `week5/day2` and add `week5/day1` to `GATE_ARCHIVE` in `2026/12/deploy-december.sh`.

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

`make_assets.py` crops each cell. `make_tikz.py` draws the nine exact figures (five `setup-`, four `sol-`). The six interactive graphs are drawn by `reader_day.js` from their formulas.

## Checks

- `WORKERS=6 NODE_PATH=~/.cache/review-html/node_modules node test_reader.js` (about two minutes; `CHROME=` names another browser): 24 of 24 parts on 28 December 2026. It never reaches the cloud database. The SQL engine is `sql.js` 1.13.0 (`npm i sql.js@1.13.0` in `~/.cache/review-html`).
- `shots_phone.js`: phone screenshots with the real web fonts, widths and field sizes.
