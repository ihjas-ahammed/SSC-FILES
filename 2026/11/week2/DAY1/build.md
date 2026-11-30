# Week 2 · Day 1: build the special study page

## Goal

Use the topics in `sources/` to make one special study webpage. Make it by copying the
SSC-V7 page in `prototype/` and changing it for these topics. Keep the SSC-V7 look and
structure (header, progress ring, Learn / IDE / Bookmarks tabs, module → section → topic
folds, done ticks, cloud sync). Replace the content. Add better study tools for each topic
(see "Study tools" below). Then publish the finished page with the deploy script.

## Inputs

| Path | What it is |
|---|---|
| `sources/Number System _ Divisibility Rules pp 1-7.pdf` | General Aptitude: number classes, fast multiplication, squares, division, 15 divisibility tests, short-cut methods, Exercise 1 |
| `sources/H.C.F. and L.C.M. of Numbers pp 16-26.pdf` | General Aptitude: HCF/LCM methods, decimals and fractions, product rule, 11 short-cut problem types, Exercise 1 (pp 16 is the end of the Numbers chapter) |
| `sources/chapter-2-er-model.pdf` | Databases: Silberschatz–Korth–Sudarshan 4th ed. Ch. 2 §2.1–2.3.1 (entities, attributes, relationship sets, mapping cardinality, participation, keys) |
| `sources/linear-algebra-notes.pdf` | Linear Algebra study notes (Strang): §1.2–1.3, §2.4–2.7, §3.4, §3.6, §4.1–4.2, §5.1–5.2 |
| `prototype/` | Full copy of `CURRENT/SSC-V7` (`cp3.html` = the page, `make_cp3.py` = how it was assembled) |

`CURRENT` is a symlink to `2026/11`, so `CURRENT/SSC-V7` and `2026/11/SSC-V7` are the same folder.

## Steps

1. Read the four sources. Write the content only from them (definitions, methods,
   illustrations and exercises), in short plain sentences.
2. Build the page with a script, not by hand-editing the 300 KB file:
   `python3 prototype/make_day1.py` reads `prototype/cp3.html`, keeps its CSS, engine and
   runtime, and swaps in:
   - title, brand, masthead and storage keys (so progress does not mix with cp3),
   - the content block (`STATIONS`, `MODULES`, end-of-section quizzes) from `prototype/day1_content.js`,
   - the derivations (`window.DERIVS`) for the animated derivation player,
   - the new study-tool widgets (below) and their CSS.
   Output: `prototype/day1.html`. Do not change `cp3.html`.
3. One module per topic, plus one review module:
   - Module I: Number System & Divisibility Rules
   - Module II: H.C.F. and L.C.M.
   - Module III: ER Model (Databases)
   - Module IV: Linear Algebra
   - Module V: Mixed review and spacing plan (all topics)
4. Check the page in a browser (desktop and phone width): every module opens, every widget
   works, MathJax renders, no console errors, and every answer key is correct (check the
   arithmetic with a script).
5. Publish (see "Publish").

## Study tools (from research on how to study each topic)

Evidence used (Dunlosky et al. 2013, *Improving Students' Learning With Effective Learning
Techniques*; worked-example research by Sweller, Renkl; ER-teaching papers):
- Practice testing (retrieval) and distributed practice (spacing) are the two techniques
  rated "high utility". Every section ends with a self-test, and the page gives a review plan.
- Interleaving (mixed problem types) helps most in maths, after the first blocked practice,
  because the learner must first decide *which method* a problem needs. Module V mixes all topics.
- Worked examples help novices most when the learner explains each step (self-explanation),
  and when the steps fade out. The animated derivations stop at "your move" checkpoints.
- ER modelling: students mix up cardinality and participation, and misread which side a
  constraint belongs to. Separate the notation from the story, and test a diagram against
  sample rows of data.

Per topic:

| Topic | Tools |
|---|---|
| Number System & Divisibility | Timed speed drill (endless random questions: divisibility by 2–12, ×99, ×11, ×25, squares ending in 5, remainders); divisibility checker that shows each rule worked on any number; prime test stepper (√n rule); flashcards for the 15 tests; OMR from Exercise 1 |
| H.C.F. and L.C.M. | Euclid division-ladder stepper for any two numbers; "which formula?" classifier for the 11 problem types (interleaved); timed HCF/LCM drill; fraction/decimal HCF-LCM worked examples; animated derivation of HCF × LCM = product |
| ER Model | Notation match (shape → meaning); scenario → cardinality / participation sorter; key lab (pick attributes of the `customer` table and test superkey / candidate key against the rows); attribute-type sorter; flashcards; model answers |
| Linear Algebra | Runnable NumPy cells (Pyodide) to check every hand calculation; animated derivations (angle formula from the law of cosines, A = LU for a 3×3, det of 2×2 by elimination); 2×2/3×3 elimination stepper; four-subspaces dimension calculator; flashcards; OMR |
| All | Leitner flashcards (spaced repetition), review plan for Day 2 / Day 4 / Day 8 (1-3-7 spacing) with ticks, mixed interleaved test, bookmarks for weak questions |

## Publish

The deploy script is `CURRENT/deploy-november.sh` (`2026/11/deploy-november.sh`). From this
folder it is `../../deploy-november.sh` (one level more than `../`, because `DAY1` is inside `week2`).

It deploys to Firebase project `flow-research-26` and needs the `ihjas.two@gmail.com` login.
It ships the GATE V2 and V3 pages too, so every run also redeploys them from the working tree.

1. The script ships `week2/DAY1/prototype/day1.html` as `/week2-day1/index.html`
   (the "Week 2 Day 1" block in the script).
2. Dry run: `../../deploy-november.sh --prepare <scratch dir>` and check the staged files.
3. Deploy: `../../deploy-november.sh`. Live link: https://flow-research-26.web.app/week2-day1/
