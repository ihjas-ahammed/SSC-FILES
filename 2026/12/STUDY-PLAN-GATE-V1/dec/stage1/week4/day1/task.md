# Week 4, Day 1 sources and illustration provenance

Week 4, Day 1 is a **web day**. The book is the interactive reader in `reader/`, hosted at `/gate/today/`, and Week 3, Day 4 moves to `/gate/week3/day4/`. No textbook PDF was built; build one only on request.

The reader carries every change from `../../week3/day4/day4_review.md`. Those `+createday` items are now in `../../task_createday.md`, web rules 9, 10 and 14–17:

- the GATE question is laid out as in the paper: no extra space, and the tables side by side, also on a phone;
- on desktop, a column switch (centre, left, right) and a side view that scrolls on its own, with docked pins and a notes box;
- notes tagged **Createday** or **Review**, saved to the cloud, with a notes strip at the top of the phone screen for Reading topics, and a button that copies the notes as a `day1_review.md` draft;
- pins named after what they hold;
- interactive graphs that can be pinned, with no sliders, buttons or instruction text;
- the calculator without instructions;
- NAT questions whose answer is a list, which print their format and accept every equivalent form (spaces, order where the order does not matter, `-2` or `−2`, `4.0` for `4`);
- a study timer in the top bar, with its sessions in Settings ▸ Sessions as a calendar day view;
- check keys spread over (a)–(d); the builder stops if one letter holds more than 40% of a reading's keys.

## Local sources

The index lists PDF and printed pages. All ranges here are one-based PDF pages. Paths are relative to `STUDY-PLAN-GATE-V1/`.

### Keep a row when a witness exists

The GATE question is `PYQ/DA2026.pdf` p. 38 (Q.59, NAT, key 2). It is supported by two books.

Silberschatz, *Database System Concepts* 4e (printed = PDF − 12):

| Topic | Section | Pages |
| --- | --- | --- |
| Tuple relational calculus, $\{t\mid P(t)\}$, $t[A]$, $t\in r$ | §3.6 | p. 130 |
| Example queries: $\exists$ with two tuple variables (Figure 3.37), $\neg\exists$, $\forall$ and $\Rightarrow$ | §3.6.1 | pp. 130–133 |
| Formal definition: atoms, free and bound variables, equivalences | §3.6.2 | pp. 133–134 |

Rosen, *Discrete Mathematics*, §1.4 (quantifiers), pp. 26–28, was read for the "long or" picture of $\exists$.

- Practice 1 is the Perryridge query of §3.6.1 on small data (Adams has two witnesses and is counted once).
- Practice 2–4, and every table in the checks, are original.

### What each pass settles

The GATE question is `PYQ/DA2024.pdf` p. 28 (Q.45, MCQ, key B). It is supported by two books.

Cormen et al., *Introduction to Algorithms* 3e (printed = PDF − 21):

| Topic | Section | Pages |
| --- | --- | --- |
| The sorting problem, INSERTION-SORT, Figure 2.2, loop invariant | §2.1 | pp. 37–44 |
| Selection sort | Exercise 2.2-2 | p. 50 |
| Bubblesort, which runs right to left | Problem 2-2 | p. 61 |

Goodrich et al., *Data Structures and Algorithms in Python* (printed = PDF − 22):

| Topic | Section | Pages |
| --- | --- | --- |
| `insertion_sort` in Python | §5.5.2 | pp. 236–237 |
| Selection sort | §9.4.1 | p. 408 |

- The bubble and selection sort code is written in the same style as Goodrich.
- Practice 1 uses the list of CLRS Exercise 2.1-1, p. 43.
- Practice 2–4 are original. Every trace was run by hand and checked with the Python code of the reading.

### Test every flat point on its own

The GATE question is `PYQ/DA2024.pdf` p. 32 (Q.50, MSQ, key A, B). It is supported by Thomas' Calculus (printed = PDF − 19):

| Topic | Section | Pages |
| --- | --- | --- |
| Local extrema, Theorem 2, critical points, $x^3$ | §4.1 | pp. 204–206 |
| First Derivative Test | §4.3 | pp. 216–218 |
| Concavity and the Second Derivative Test, $x^4$ | §4.4 | pp. 221–225 |

- Exercises 4.3 #3 and #5 (p. 220) are the model for checks 10 and 11.
- Week 3, Day 4 ("A flat point at the bottom of a cup") taught the Second Derivative Test. This reading starts from the sign of $f'$, as the Day 4 review asked.
- Practice 1–4 are original and were solved before they were written down.

### Subtract the mean, twice changes nothing

The GATE question is `PYQ/DA2026.pdf` p. 35 (Q.52, MSQ, key A, D). It is supported by Strang, *Introduction to Linear Algebra* 4e (printed = PDF − 11):

| Topic | Section | Pages |
| --- | --- | --- |
| Transpose rules, symmetric matrices | §2.7 | p. 118 |
| Projection onto a line, $P^2=P$, $P^T=P$, $I-P$ | §4.2 | pp. 217–219 |
| Trace = sum of eigenvalues | §6.1 | p. 300 |

- Problem Set 4.2 (pp. 225–228) is the model for Practice 1.
- Practice 2–4 are original.

### Answer keys

The four keys were worked out directly, and the official keys were not downloaded. The reader takes the keys from the GATE answer key lines in `index.md`.

## Illustrations

The style is in `textbook-designs/style.txt`: a hand-tinted copperplate engraving, like a natural-history plate. It has charcoal hatching with oxblood, verdigris and champagne-gold watercolour tints on pale grey-green paper, with no text in the images.

All sheets were made by GPT Image through Codex (`gpt-6.1-terra`). There is one prompt file per sheet, `textbook-designs/p_*.txt`, with its log in `log_*.txt`:

- `cover.png`;
- the layout references `web-phone.png` and `web-desktop.png`;
- five 3×3 definition sheets, `cues-1.png` to `cues-5.png`, with 43 terms (`cue_plan.json` gives the order);
- two 2×2 teaching sheets, `teach-A.png` and `teach-B.png`.

The prompts follow the create-day rule for clean crops: plain gutters about 6% of the sheet wide, and every scene at least 10% inside its cell. `make_assets.py` finds the gutters on each sheet, crops each cell to its drawing, and saves the crops in `assets/term-cues/` and `assets/teach-*.jpg`.

The TikZ figure `assets/setup-centering.pdf` is drawn exactly by `make_tikz.py`. The teaching sheet's centering panel was not used, because its short bars were tinted the wrong way.
