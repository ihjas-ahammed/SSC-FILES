# Week 3, Day 4 sources and illustration provenance

Day 4 is a **web day**: the book is the interactive reader in `reader/`, hosted at `/gate/today/` (Day 3 moves to `/gate/week3/day3/`). No textbook PDF was built; build one only on request. The reader carries every change from `../day3/day3_review.md` (the `+createday` items, now in `../../task_createday.md`):

- square corners;
- progress counted by topic;
- the GATE (TCS iON) virtual calculator;
- pins that can be dragged and resized and that fit their content;
- GATE-level MCQ/MSQ/NAT practice with an Evaluate button and worked solutions;
- MSQ checks;
- smooth scrolling, with "done" moving on to the next item;
- a phone layout of its own;
- go-to links for unanswered questions before evaluation, and full wrong cards with solutions after it;
- interactive graphs.

## Local sources

The index lists PDF and printed pages. All ranges here are one-based PDF pages. Paths are relative to `STUDY-PLAN-GATE-V1/`.

### Join, filter, then join again

The GATE question is `PYQ/DA2026.pdf` p. 27 (Q.42, MCQ, key D: zero rows). It is supported by Silberschatz, *Database System Concepts* 4e (`books/database_management_and_warehousing/…Silberschatz…pdf`, printed = PDF − 12 in chapter 3):

| Topic | Section | Pages |
| --- | --- | --- |
| Select, project, composition | §3.2.1 | pp. 101–103 |
| Natural join | §3.2.3.2 | pp. 111–113 |
| Nulls | §3.3.4 | p. 122 |

- Practice 1 is the book's Exercise 3.5(d), as a four-option MCQ.
- Practice 2–4, and every table in the checks and the practice, are original.

### A flat point at the bottom of a cup

The GATE question is `PYQ/DA2024.pdf` p. 11 (Q.15, MCQ, key A: local minimum). It is supported by Thomas' Calculus (`books/calculus_and_optimization/Thomas Calculus…pdf`, printed = PDF − 19):

| Topic | Section | Pages |
| --- | --- | --- |
| Local and absolute extrema, Theorem 2 | §4.1 | pp. 204–206 |
| Mean Value Theorem | | p. 211 |
| First Derivative Test, Corollary 3 | §4.3 | pp. 216–218 |
| Concavity and the Second Derivative Test (Theorem 5); $x^4$, $-x^4$, $x^3$ | §4.4 | pp. 221–222, 225 |

- Exercises 4.4 #17 and #19 (p. 230) are the source of checks 10 and 12.
- Practice 1–4 are original and were solved before they were written down.

### A curve that only bends upward

The GATE question is `PYQ/DA2025.pdf` p. 27 (Q.51, MSQ, key B, C, D). It is supported by two books:

- Thomas, Corollary 3 and the Mean Value Theorem (as above).
- Boyd and Vandenberghe, *Convex Optimization* (printed = PDF − 15):

| Topic | Section | Pages |
| --- | --- | --- |
| Convexity by chords | §3.1.1 | p. 82 |
| First-order condition | §3.1.3 | pp. 84–85 |
| Second-order condition, and Remark 3.1 on $1/x^2$ | §3.1.4 | p. 86 |

- Practice 3 is built on Remark 3.1.
- Practice 1, 2 and 4 are original.

### At least one is one minus none

The GATE question is `PYQ/DA2025.pdf` p. 24 (Q.45, MCQ, key C: $1-(5/6)^{100}$). It is supported by Rice, *Mathematical Statistics and Data Analysis* (printed = PDF − 17):

| Topic | Section | Pages |
| --- | --- | --- |
| Sample space | §1.2 | pp. 19–20 |
| Property A | §1.3 | pp. 21–22 |
| Equally likely outcomes, multiplication principle | §1.4 | pp. 23–25 |
| Independence and the series system | §1.6 | pp. 40–42 |

- Practice 1 is Problem 18 (p. 45), with independent items and an exact integer answer.
- Practice 2–4 are original.

### Answer keys

The four keys were worked out directly. The official keys were not downloaded. The reader takes them from the GATE answer key lines in `index.md`.

### General rules for the readings

- Each reading teaches every idea its four practice problems need.
- No check uses exam data or names the exam question.
- A **See it** box carries its own copies of the tables it uses.

## Illustration sources

All generated images come from GPT Image through Codex (`codex exec -m gpt-6.1-terra -c model_reasoning_effort="low"`), one job per sheet:

- The prompts are the `textbook-designs/p_*.txt` files.
- The shared style is `textbook-designs/style.txt`: risograph print in ink navy, teal, coral and mustard on off-white, with square corners.
- The run logs are `textbook-designs/log_*.txt`.

No generated image contains text. Every label was added afterwards by `make_assets.py` or set in TikZ. The exact diagrams are written by `make_tikz.py` and compiled by `make_assets.py`.

Every sheet was checked by eye, cell by cell, against its prompt. `teach-B.png` drew dice with more than six pips, so its dice panel was redrawn as cell 3 of `cues-5.png`. I checked that panel close up: every die shows 2 to 6 pips, and none shows a 1.

| Embedded image | Source | Verification |
| --- | --- | --- |
| [Expression tree](assets/setup-tree.png) | TikZ | The nested expression as a tree, innermost join at the bottom. |
| [Extrema on [a, d]](assets/setup-extrema.png) | TikZ | Absolute minimum at the end a, absolute maximum at d, local extrema between. |
| [Sign change](assets/look-sign-change.png) | TikZ | Tangent pieces falling, flat, then rising round a minimum. |
| [Chord and tangent](assets/setup-chord-tangent.png) | TikZ | A chord above a convex graph, the tangent at x₀ = 4.2 below it. |
| [Two dice](assets/setup-two-dice.png) | TikZ | The 6 × 6 grid of outcomes, with the row and column of 1s marked. |
| [Match tags](assets/teach-match-tags.jpg) | `teach-A.png`, top left | Cards pair only where the tags match; the card with an empty tag pairs with nothing. |
| [Cup](assets/teach-cup.jpg) | `teach-A.png`, bottom left | A ball on a flat bar at the bottom of a cup. |
| [Hill](assets/teach-hill.jpg) | `teach-A.png`, bottom right | A ball on a flat bar at the top of a hill. |
| [One bottom](assets/teach-one-bottom.jpg) | `teach-B.png`, top left | One bowl, one lowest point. |
| [No bottom](assets/teach-no-bottom.jpg) | `teach-B.png`, top right | A curve bending up with a ball rolling away left: no lowest point. |
| [Shrink](assets/teach-shrink.jpg) | `teach-B.png`, bottom right | Bars each 5/6 of the one before. |
| [No ones](assets/teach-no-ones.jpg) | `cues-5.png`, cell 3 | Eight dice, none showing a 1. |
| 38 definition cues in `assets/term-cues/` | `cues-1.png` to `cues-5.png` | Each cell checked against its prompt. The alt texts for *and*, *null* and *equally likely* were rewritten to match what was drawn. |

Cue cells, row by row, left to right (the list is `textbook-designs/cue_plan.json`):

| Sheet | Cells |
| --- | --- |
| `cues-1.png` | selection, predicate, and, or, projection, null, common attributes, natural join, empty relation |
| `cues-2.png` | composition, local minimum, local maximum, absolute minimum, critical point, sign change, second derivative, concave up, concave down |
| `cues-3.png` | test fails, strictly increasing, mean value, growing slope, at most once, convex, strictly convex, tangent below, stationary point |
| `cues-4.png` | no minimum, global minimizer, sample space, event, complement, equally likely, multiplication principle, independent, mutually independent |
| `cues-5.png` | at least one, series system, (no ones: a teaching picture) |

## Web identity

The identity comes from three references: the [cover](textbook-designs/cover.png), the [phone layout](textbook-designs/web-phone.png) and the [desktop layout](textbook-designs/web-desktop.png). The reader's theme was written from them:

- **Page and bands:** a cool off-white page; an ink-navy title band and open section heads, with a teal underline; a coral kicker; mustard progress segments, one per topic.
- **Boxes:**
  - Check questions have a coral rule.
  - The GATE question sits in a pale teal panel.
  - **See it** is teal and **Just look** is pale mustard.
  - The **Rules card** has a navy frame.
- **Type:** Space Grotesk headings, a Literata body and JetBrains Mono labels.
- **Corners:** square everywhere. The only round shape is the dot of a single-choice option.
- **Logo** (`reader/icon.svg`): a navy square with a teal cup, a coral ball on a mustard flat bar, and a die face with no 1.

## The reader's mechanics

The mechanics live in `reader_day.js`, which is inserted into the shared review script.

- **Evaluation, per topic.**
  - Before you evaluate, a list of unanswered questions has a go-to link for each one; the GATE question is included.
  - After you evaluate, each wrong question is shown in full: the stem, the options marked *your choice* and *right answer*, and the answer or worked solution, with no go-to link.
  - The Practice topic is evaluated like a check topic; its worked solutions open after evaluation.
- **Progress** counts the 20 topics. A topic counts once it is evaluated, passed with "✓ Done · next", or its section is marked done.
- **Scrolling.**
  - Opening a section or topic closes the others and scrolls smoothly to it.
  - "Mark section done" closes the section, opens the next and scrolls there.
- **Pins:** a long press pins a figure, table, cue or equation. A pin fits its content: wide content is zoomed down rather than given a scroll bar. Drag a pin by its bar, resize it from its corner, and press ⤢ to fit it again.
- **Calculator:** the GATE layout, keys and order of input:
  - One-number keys come after the number: `30 sin`.
  - Two-number keys come between the numbers: `2 xʸ 10 =`, `8 ʸ√x 3 =`, `8 logᵧx 2 =`, `7 mod 3 =`, `1.5 Exp 3 =`.
  - The other keys: Deg/Rad, memory keys MC MR MS M+ M−, ← and C.
  - On a desktop it can be dragged; on a phone it sits above the bottom bar.
  - "Use in answer" copies the result into a NAT box.
  - The display has no text field, so no keyboard opens on a phone.
- **Graphs:**
  - `cubic`: y = x³ − 3x, with a tangent and f′ and f″ read out.
  - `convex`: eˣ, x², eˣ + x² and x⁴, with a tangent that stays below.
  - `dice`: P(at least one 1) and (5/6)ⁿ for n = 1 to 100.

## Rebuild and test

From this folder:

1. `python3 make_assets.py` crops the sheets, adds labels, writes the TikZ sources through `make_tikz.py`, and compiles the diagrams. It needs Pillow, PyMuPDF and XeLaTeX.
2. `python3 build_reader.py` writes `reader/index.html` with its manifest, service worker and icons. It stops if:
   - a formula does not render;
   - the checks are not numbered 1 to n;
   - a practice problem has no type, options, key or solution;
   - a reading does not have exactly four practice problems.
3. `NODE_PATH=~/.cache/review-html/node_modules node test_reader.js [url]` runs the reader at 390×844 and 1366×900, in light and dark, and checks:
   - **Questions:** every check and practice question is answered with its key, except one wrong check, one blank check and one half-right practice MSQ, all on purpose. The test also checks the unanswered list and its go-to link, the scores, the wrong cards, the GATE evaluation, and that progress reaches 100% and drops to 95% when one topic is cleared.
   - **Layout:** square corners, phone body text of 14–16 px, maths in every widget, and no sideways scrolling.
   - **Navigation and pins:** "Mark section done" moves on to the next section. A pinned table has no scroll bar, can be dragged and can be resized.
   - **Calculator** (11 sums, memory, Rad) and the graphs.

   Screenshots go to `build/reader-shots/`.
4. Deploy with `../../../../../deploy-december.sh`. It reads `GATE_TODAY` (week3/day4) and `GATE_ARCHIVE` (week3/day2 week3/day3).
