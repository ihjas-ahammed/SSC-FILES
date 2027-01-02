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

- In `2026/12/STUDY-PLAN-GATE-V1/dec/stage1/week5/`. Hosted: Day 4 at `/gate/today/`, Days 1 to 3 at `/gate/week5/day<N>/`. Finished, not hosted: Days 5 to 7; each has a `task.md` with the steps for hosting. The next draft is Week 6 Day 1 (AI, Machine Learning, Probability and Aptitude stand at 12 questions, the other four courses at 13). The owner asked on 30 December for more drafts, without hosting.
- **Never update a draft** until it is the next day to be hosted or the user asks for it (31 December). Day 4 was brought to rules 55 to 57 and hosted on 2 January 2027 (rule 58, the line-by-line quest, waits for a day whose question has Python code). Days 5, 6 and 7 follow the web rules up to 54, and the SQL boxes of Days 3 and 5 have the table editor of rule 52.
