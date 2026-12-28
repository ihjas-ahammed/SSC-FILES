# Make the weekly GATE DA review (web app edition)

This file holds the rules for the weekly review only. For every general teaching, figure, layout and tooling rule, follow the current [create-day file](../task_createday.md) (web edition): exam stems transcribed exactly as in the paper, figures redrawn and never printed as official or textbook crops, defined terms in bold at first use, Just look boxes, MSQ-capable checks with delayed answers, GATE-level practice with Evaluate, square corners, the GATE calculator, pins, notes and the timer. Where this file and the create-day file disagree on a review matter, this file wins.

Updated 2026-12-28 from the Week 4 review (`../week4-review/`): questions written as code, the database analysis, and rules 36 to 50 of the create-day file (see "The newest web rules in a review", items 8 to 16). Updated 2026-12-22: twins, code-checked keys, the attempt log and the new Just look layout (see "The newest web rules in a review"). Updated 2026-12-21 from the Week 3 review (`../week3-review/make_review.md`), which moved the review from two A4 PDF editions to an interactive app. Start from the newest review folder (`week4-review/`): copy its builder, `author/`, checker and test. Before starting, read [speed.md](../week2-review/speed.md) (build order, traps) and [create_practice.md](../week3-review/create_practice.md) (the 100-question paper). A PDF edition is made only on request.

## Where it lives

1. The review is an installable web app at **`/review/gate/`** (Firebase project `flow-research-26`, `2026/12/deploy-december.sh`). When a new week's review goes up, the previous one moves to **`/review/gate-<W-1>/`** with its own manifest scope and service-worker cache prefix, so neither clears the other's cache. Record the move in the deploy script's header.
2. Storage names the week: local key `gate_w<W>rev_v1`, cloud path `gate_week<W>_review`, cache prefix `w<W>rev-gate-`. The new worker deletes the old `/review/gate/` caches.
3. The app is built from Markdown: `review_sources/` (one file per day, plus `w<W-1>-repair.md` and `spaced.md`), `twins.md` and `practice.md`. Since Week 4 these files are **written by `author/write.py`** from the prose in `author/src/*.md` and the question functions in `author/*.py`; edit only `author/`. The page is built by `build_review_app.py` (the latest day reader's builder with the review dialect of `week2-review/build_review.py`). Exact figures come from `make_figs.py` (TikZ).

## Read before writing

Read the attempt log of each day too (`<cloud path>/attempts`, read only): it holds every graded answer, retries included.

1. Read every day of the target week: each day's `day<N>_review.md`, `index.md` and readings. Create the week's `make_review.md` in the review folder. Record each `+review` request, each flagged practice problem (`Problems: Q…`), each missed check and GATE answer, and each `+createday` request that changes the app.
2. Read the previous week's **practice-paper** results from the previous review's cloud state (`gate_week<W-1>_review`, `prac.full`; read only, never write). List every wrong and blank item with the idea it missed. These lists drive Part B and the retest.
3. **Analyse the database** (all by GET, nothing is ever written) and put the result into `make_review.md`. The four tables that change what the review holds:
   - *First tries by reading*: checks, GATE question and practice, right of all. A reading below 70 % on practice gets a longer part 3 and more paper questions, also when its checks were fine.
   - *Dots against results*: right and wrong for green, yellow, red and no dot. A **wrong answer with a green dot** is a wrong belief, not a gap: name the belief in the prose and test it with one check.
   - *Twins and second tries*: a twin that is still wrong after its solution was read goes into Part B or the retest list. A right second try after the hint needs no repair.
   - *Letters on the paper*: how often each letter was chosen against how often it was the key. If one letter takes the guesses (Week 3: 15 of 34 wrong answers were (A)), keep the keys spread and put the tempting slip on that letter, so a guess is seen.
   Look at time as well (`gate_sessions`): the minutes of each session say how long a part may be.
4. Keep the days and readings in order. Reuse the verified GATE stems, keys and practice problems (P1–P4).

## Part A · One section per reading

Each reading is one section (`## d.r · title {disc=… | q=GATE DA year · Q.n}`) with these topics (`###`), in order:

1. **The question, the rules, the solution.** The GATE question first (`:::exam`, so the topic's Evaluate grades it), exactly as in the paper: full stem, options, tables with their captions (side by side when they fit, one above the other on a phone), display maths. Then the theorems and rules used (`:::theorem`), proved where it helps (`:::look`), then the worked solution in numbered steps ending `Answer **(X)**.`
2. **Similar GATE question.** One genuine question from another paper (DA 2024–2026, the DA 2024 sample paper, or a GATE CS paper), checked on the rendered page: paper, year, question number, page. Its key and a short solution follow (`:::try` + `:::ans`). Say when a key was worked by hand.
3. **More explanation** (only where the day review asks for it). Answer the exact request: the proof as a Just look when a proof was missing, real-world examples when a concept stayed abstract, tables repeated beside each step when they were far away. Use the day's term-cue crops (`:::cue`), exact TikZ figures for graphs and geometry, `:::see` step strips, and two or three checks whose keys spread over (a)–(d).
4. **Practice, solved.** Reprint each original practice problem (`:::prob` + `:::sol`). After each, new **GATE-level** questions with options or a NAT box and a worked solution (`:::pq MCQ|MSQ|NAT`): **one** for a problem done right, **three** for a flagged problem. (It was four before Week 4. Each question now also has a twin, a hint and a second try, so three give more practice than four did.) The label says what it belongs to: `New · like P3`. New questions carry all their data and name the slip behind the tempting wrong option.

## Part B · Repair from the previous week's practice paper

1. Group the wrong and blank items by the idea they missed; one section per group (`B1 …`). Open with a table of sections, items and slips, and with **What slipped** in each section. Do not reprint the paper's questions; name their numbers to redo.
2. Each section: the rules (`:::theorem`), one worked example on a missed item (`:::example`, with a trace table where it helps), then four new GATE-level questions.
3. Close with short repairs for one-off slips: the rule and two questions each.

## Part C · Spaced practice

1. A dated return schedule from the build date with growing gaps (+1, +3, +7, +14, +28 days), each with a task and a time, including the practice-paper sets.
2. Set S1: one recall question per reading of the week, shuffled. Set S2: keep-alive questions on earlier topics that scored well. All graded (`:::pq`).
3. A retest list of the previous paper's wrong and blank items, by set, with the repair section to read first, done in the previous week's app (`/review/gate-<W-1>/`).

## The practice paper

100 MCQ in six sets (18 per day, 18 repair, 10 spaced) in `practice.md`, written to [create_practice.md](../week3-review/create_practice.md): GATE level, flagged readings weighted, textbook problems first, all four-option OMR, keys spread, a worked solution per question shown after Evaluate.

## The newest web rules in a review

The review takes the web rules of the current create-day file as they stand on the build day. For a review they mean:

1. **Twins** in `twins.md` (`@id`, stem, options, `= key`, `> ` explanation): the same question with new values for every check and every practice question of all parts. The builder stops when a twin has no home.
2. **Keys by code.** `questions.py` reads every keyed question; `verify_keys.py` has one rule for each question, twin and paper question and runs before the build. Only word questions may be judged by hand, and the output names them. A changed wording stops the build until its rule was looked at (`--lock`).
3. **Just look boxes**: steps `<->` picture `<#>` a line with numbers and a closing sentence; one colour for one quantity (`\qa{..}`, `[[a:..]]`), the same colours in the figure.
4. **No sources in the text** (books, theorem numbers, section numbers); the builder checks it. The paper, year and question number of a GATE question stay.
5. **Terms**: each term that is used in the week has a definition in `TERMS_` of the builder, so a tap puts it into the notes.
6. **Reader mechanics** come from the newest day's `reader_day.js`; list the review's own changes in its header. The attempt log also takes the practice paper.
7. **An update of a live review never moves a question.** Ids are positions; progress is saved under them. Add twins, notes and explanations, but no new original question before an old one. Test the new page with a copy of the old saved state.
8. **Questions are code.** One function makes a question from its values and works out the truth of each option from the data (rows, enumeration, exact fractions). The twin is the same function with other values. The engine picks the place of the right option, so the keys spread by themselves. `verify_keys.py` makes everything again, compares it with the printed files and with what the page reads, and holds one rule for each printed GATE question.
9. **A hint and a second try** for every practice question of Parts A, B and C (`:::hint` right after `:::ans`). The hint names the method, never the answer. Checks have no hint.
10. **Dots**: three on every question; no scrolling past an answer without one; fixed after the final evaluation.
11. **Number fields calculate** after `=`. A list answer says its format in the stem (`Answer format: a,b`), and `ordered` stands in front of the key when the order counts.
12. **Notes** under a box and under each problem draw their maths and grow with the text.
13. **Worked solutions** stand in steps with a bold label each and end with `Answer **(X)**.`; the GATE solution has its figure in the Just look box above it.
14. **Every Just look box is a proof** with a picture or a graph that can be dragged, at least two colours, and an example with its own numbers. The test counts them.
15. **SQL runs in the page** when the GATE question is an SQL question; its box shows the tables. Python stands in a review only when the question used Python.
16. **Two objects for each idea.** Checks right and problems wrong means the idea was learnt on one example. Each flagged idea is shown on an object that the day did not use, and one of its new questions uses a third one.

## Rules every part follows

1. **Every topic is finished in the app.** A topic with questions closes with Evaluate; a reading-only topic with its "next" button. Every section has at least one `###` topic.
2. **Spread the keys.** No answer letter holds more than 40% of the single-answer keys of a part or a paper set, and MSQ keys do not all contain (A). The builder stops otherwise.
3. **Exact figures only.** Graphs, geometry, trees and tables are TikZ or real tables. Reuse the day's cue crops; make new generated images only on request.
4. **No raw maths.** Every formula renders (the builder stops on a TeX error).

## Build and test

1. `python3 make_figs.py`, `python3 author/write.py`, `python3 verify_keys.py --lock`, then `python3 build_review_app.py` (it prints every GATE key it reads; check them against the day index).
2. Run `test_review_app.js` at phone and desktop size, light and dark. It runs in parts at the same time, about a minute each (`GROUP=phone-light` or `GROUP=/mech` runs one group, `WORKERS=4` sets the browsers). It answers every question of every topic, once wrong on purpose so that every wrong-answer card and twin is seen, evaluates, checks scores, twins, the attempt log, notes, the shared timer, progress saved by an older version, maths, sideways scrolling, topic progress reaching 100%, the six practice sets and their solutions, square corners and 16px text fields. Firebase is mapped to 127.0.0.1 and answered by local routes: a test never writes the live cloud database. Look at the screenshots.
3. Stage with `deploy-december.sh --prepare DIR`, check both review paths, deploy, and open the live `/review/gate/` and `/review/gate-<W-1>/`.

# Solution format

First write down the theorems used, then build the solution from them step by step, and prove a theorem when the proof matters for understanding.
