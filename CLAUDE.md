# SSC-FILES: working rules for this repo

## Branches: never create one

- Do not create any git branch in this repo. No feature, fix, topic, session, or `claude/*` branches, ever.
- Work on `main` and commit there. Do not run `git checkout -b`, `git switch -c`, `git branch <name>`, or `git worktree add` with a new branch.
- Do not push to a new remote branch. Push `main` only when the user asks.
- If a task seems to need a branch, do the work on `main` and tell the user why no branch was made.

## Why

The repo had one extra branch (`gate-v3-cloud`) that was merged into `main` and deleted. It is now a single-branch repo, and the owner wants it to stay that way.

## Before any git write

- Check the state first: `git status --short -uno` for tracked changes. The full `git status` is very slow here because of large untracked folders.
- Never delete a file, branch, or stash to make a git command pass. Stop and ask instead.
- Do not drop `stash@{0}` (`stellar-map-and-optics-stash`) unless the user asks for it.

## Paused work: GATE V1 Week 5 Day 5 (saved 24 December 2026, renumbered 28 December)

Temporary section. Remove it when Week 5 Day 5 is finished.

**Renumbered on 28 December:** Week 4 ended after Day 4. The day made as Week 4 Day 5 is now Week 5 Day 1, and the old Week 5 Days 1 to 4 are Days 2 to 5. Week 5 may have up to seven days. Days made ahead keep their content; only the next day is brought to the newest rules and hosted.

**What the owner asked:** precreate the next GATE V1 days locally, not hosted ("Keep building next day's and week's just like that"), then on 24 December at 20:18: "End at this day, just finish this day". So finish Week 5 Day 5 and stop; Week 5 Day 6 and later were not asked for any more. Then the owner interrupted and asked to save the state here. No restart is scheduled.

All paths are in `2026/12/STUDY-PLAN-GATE-V1/dec/stage1/`.

**Finished, not hosted:** Week 5 Days 3 and 4 (each has a `task.md`; before hosting, bring the day to the rules of the last review and copy the mechanics of the hosted day). Hosted since 29 December: Week 5 Day 2 at `/gate/today/`, Day 1 at `/gate/week5/day1/`.

**Week 5 Day 5 (`week5/day5/`), theme "Cut it into pieces", plan in its `PLAN.md`:**

- Done: the four readings (`size-of-group.md`, `floor-pieces.md`, `kept-directions.md`, `reach-the-middle.md`; 10, 9, 11 and 10 terms). GATE keys worked out: 2026 Q.51 A, 2025 Q.41 A, 2025 Q.50 A and B, 2025 Q.27 C.
- Done: `verify_keys.py`: 136 keys agree with the code, 136 planted wrong keys all found.
- Done: `make_tikz.py` and four exact figures in `assets/` (`setup-partners`, `setup-piece`, `setup-kept`, `setup-half`), looked at and right.
- Images in `textbook-designs/`: `cues-4`, `cues-5`, `cover`, `web-phone` came out; `cover` and `web-phone` were not looked at yet. Still wrong:
  - `cues-1.png` is a cut-off file (3 KB). Good original: `~/.codex/generated_images/01a2a81c-d4ef-7380-b5eb-52cbb1e90adc/exec-37120f99-b61a-4263-b479-66dc25456775.png`.
  - `cues-3.png` is a sheet of another day. Good original: `~/.codex/generated_images/01a2a81c-d4ba-7012-b3db-f32b73e7241b/exec-90a1deb8-5360-4b2b-acd1-a4bbea656f23.png`.
  - Wrong cells: `floor-function`, `tail`, `piece-probability` (cues-2), `orthonormal-system` (cues-3), `orthogonal-complement` (cues-4), and the panel `teach-shadow` (teach-A, bottom left). The plan was to draw these six exactly in the same ink colours and use them through `REDRAWN` in `make_assets.py`.
- Not done: `build_reader.py`, `reader_day.js`, `test_reader.js`, `shots_phone.js` and `make_assets.py` are still plain copies of Day 4 and name Day 4. They need the Day 5 ids (`w5d5`, `gate_w5d5_v1`, `gate_week5_day5`), labels and definitions of the 40 terms, the linocut theme, the lessons (paper pages 34, 21, 27, 16), the test `CFG`, and the graphs `pairs`, `floor`, `kept`, `steps`.
- Not done: book pages and `index.md`, the build, the tests (phone and desktop), phone screenshots, `task.md`, and the state in `PLAN.md`.

**Helpers** (only on the PC that made them, not in git: `week5/day4/build/helpers/`, the folder keeps its old number): `port53.py` (made the wood inlay day from the plasticine day, old numbers; the model for a `port54.py`), `plant52.py` (planted wrong keys), `tk.py` (compiles the figures), `pool.py` and `qs.py` (unused questions and their text; `qs.py` reads the paper texts from the temp folder).
