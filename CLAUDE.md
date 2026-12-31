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

## GATE V1 days made ahead (30 December 2026)

- In `2026/12/STUDY-PLAN-GATE-V1/dec/stage1/week5/`. Hosted: Day 2 at `/gate/today/`, Day 1 at `/gate/week5/day1/`. Finished, not hosted: Days 3 to 7; each has a `task.md` with the steps for hosting. The next draft is Week 6 Day 1 (AI, Machine Learning, Probability and Aptitude stand at 12 questions, the other four courses at 13). The owner asked on 30 December for more drafts, without hosting.
- **Never update a draft** until it is the next day to be hosted or the user asks for it (31 December). Day 3 was brought to rules 55 and 56 on 31 December and is ready but **not hosted yet** (steps in its `task.md`). Day 4 still has the older mechanics. Days 5, 6 and 7 follow the web rules up to 54, and the SQL box of Day 5 has the table editor of rule 52: copy that to Day 3 first.
