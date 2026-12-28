# Create the weekly practice paper (web app edition)

How to write the 100-question practice paper of a weekly review. The paper lives in `practice.md` next to the review sources; `build_review_app.py` reads it into the app's **Practice** tab, where each set is answered like an OMR sheet, evaluated, and then shows every question with its worked solution (open on the wrong and blank ones). There is no printable HTML: the app is the paper.

The Week 3 paper (`week3-review/practice.md`) is the first one written to these rules. Updated 2026-12-28 from the Week 4 paper (`week4-review/author/paper.py`): questions as code, letters that take the guesses, weights from the attempt log.

## The rules

1. **GATE level.** Each question is comparable to the previous-year GATE questions of the day files: the same depth, one idea or a short chain of two, and solvable in about 1.5–3 minutes without long arithmetic. No recall-only items, no trick wording.
2. **Distribution.** 100 questions in six sets: **18 from each day** of the week (four days; with more days, keep 18 each and shrink nothing else), **18 from the week's repair part** (the previous week's paper misses), and **10 spaced** items mixed from the earlier weeks and this one.
3. **Weight the flagged readings.** Inside a day's 18, give more questions to the readings the day review flagged: practice problems marked wrong (`Problems: Q…`), `+review` requests, and missed checks. A reading with several flagged practice problems gets 5 to 7 questions; a clean reading gets about 3. Use the attempt log as well: a reading with many green-dot wrong answers or a twin still wrong counts as flagged. Record the split in the week's `make_review.md`.
4. **Textbook first.** Model the questions on the **practice and example problems of the reference textbook** of each reading (Silberschatz, Han, Thomas, Strang, Boyd, Cormen, Rice …). This has priority over the day's own practice problems: use the textbook item's structure and change the data. Do not name the source in the question or the solution; a close adaptation is recorded in `make_review.md`. The solution shows the result it needs.
5. **Combine to get the best set.** There are more candidate problems than places. Where several problems test the same idea, write one new problem that joins their essence (for example a weak entity set and a multivalued attribute in one E-R count), but keep it at GATE length.
6. **All OMR, four options.** Every question is an MCQ with options (A)–(D) and exactly one right answer: no MSQ or NAT in the paper (they stay in Part A). Turn a NAT idea into an MCQ by offering the right number and the numbers that the usual slips give.
7. **Distractors are real slips.** Each wrong option comes from a named mistake: the converse of an implication, points written for values, a local extreme called global, joining on one shared column instead of all, forgetting one failing case, a shallow copy treated as deep. The solution says which slip gives which option where it helps.
8. **Spread the keys.** In every set, no letter holds more than 40% of the keys. The builder stops when it does (`key_spread`), so let the engine choose the place of the right option (`author/engine.py`, `Spread`). Look at the last paper's letters first: if one letter took the guesses, do not make it the key more often, and put the most tempting slip there in some questions.
9. **Every question is solved.** Each has `Answer:` and a `Solution:` of two to four sentences: the key step, the number, and the slip behind the most tempting wrong option. Work every key by hand before writing it, then write the question as a function in `author/paper.py` that works out each option from the data (rows, code, numbers, enumeration). `author/write.py` prints `practice.md`; the build stops at one difference between the two.
10. **Exact data.** Tables are given in full; figures, if any, are exact TikZ (never generated images). Python is in a fenced block with real indentation.
11. **No repeats.** A paper question must not copy a Part A question, a GATE question of the week, or another paper question; change the data and the angle.

## practice.md format

```
## S1 · Day 1 — <theme> (Q1–18)

1. [MCQ] <stem; the first line>
   <more stem lines, indented three spaces: text, $maths$, **caption** + | table |, ```python fences>
   (A) <option>
   (B) <option>
   (C) <option>
   (D) <option>
   Answer: B
   Solution: <worked solution, one paragraph>
```

- Numbers run 1–100 through the sets; the builder checks the order, the four options, the key letter and the solution.
- A bold line followed by a table is one captioned table; captioned tables in a row sit side by side when they fit and stack on a phone when they do not.
- Code inside a stem keeps its indentation after the three-space prefix.

## Check before building

- 18 / 18 / 18 / 18 / 18 / 10 questions; flagged readings weighted as planned.
- Each set's key letters: counted, none over 40%.
- Every solution read once against its stem (numbers, names, the option letters after any reordering).
- `python3 author/write.py`, then `python3 verify_keys.py --lock`: no difference.
- Build (`python3 build_review_app.py`), then run `test_review_app.js`: it answers every set from the keys in `practice.md`, checks the scores and that every question shows its solution.
