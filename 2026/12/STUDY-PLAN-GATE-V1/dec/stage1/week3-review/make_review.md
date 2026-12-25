# Week 3 review: the record

Built 21 December 2026, brought up to the newest `task_createday.md` (web rules 18–35) on 22 December 2026, from the four Week 3 day reviews, the latest `task_createday.md` (web edition) and the Week 2 practice-paper results. Rules: [make_review_default.md](../week2/make_review_default.md), [create_practice.md](create_practice.md). Live at `/review/gate/`; the Week 2 review moved to `/review/gate-2/` (and stays at `/week/review/`).

## Files

| File | What it is |
| --- | --- |
| `review_sources/w3d1.md` … `w3d4.md` | Part A, one section per reading (16) |
| `review_sources/w2-repair.md` | Part B, Week 2 paper repair (B1–B5) |
| `review_sources/spaced.md` | Part C, schedule, sets S1 and S2, retest list |
| `practice.md` | the 100-question paper (Practice tab) |
| `twins.md` | 145 twins: every check and practice question of Days 2–4, Part B and Part C, and the 10 Day 1 questions that were wrong |
| `questions.py` | reads every keyed question, twin and paper question as data (ids as in the page) |
| `verify_keys.py`, `keys.lock.json` | works out all 449 keys by code; the lock holds the wording each rule was written for |
| `make_figs.py` → `diagrams/` | exact TikZ figures (15) |
| `build_review_app.py`, `reader_day.js` | the builder (Week 4 Day 3 reader + review dialect), output `app/` (with `tex-svg.js` for the formulas in notes) |
| `test_review_app.js` | the app test (screenshots in `build/app-shots/`) |

Storage: local `gate_w3rev_v1`, cloud `gate_week3_review` (`universal`, `attempts`, `notes`, `progress`), shared `gate_sessions` and `gate_timer_run`, cache `w3rev-gate-v2`.

## What the day reviews asked, and where it is answered

| Reading | Flags in the day review | In the review |
| --- | --- | --- |
| 1.1 E-R to tables | P1(c) wrong; checks 16, 17, 23, 25, 34 missed | Rules 1–4 + 3NF, cues, 3 checks; P1 + 4 new; paper Q1–6 |
| 1.2 Cover check | none | 1 new per problem; paper Q7–9 |
| 1.3 Squeeze | none | 1 new per problem; paper Q10–12 |
| 1.4 Orthonormal | P1–P4 all wrong (turned pair, eq. (2)) | Just look proofs, turned-frames figure, cues, checks; 4 new each; paper Q13–18 |
| 2.1 z-score | +review: deviations sum to zero | Just look proofs (sum 0; z has mean 0, sd 1), fig-deviations, 2 checks |
| 2.2 Select, join | P1 wrong | P1 + 4 new (Silberschatz 3.5 style); paper Q23–27 |
| 2.3 Seams | +review: examples of left and right derivatives | 4 worked one-sided examples, fig-corner, fig-smooth-seam, 2 checks |
| 2.4 Halving | none | 1 new per problem |
| 3.1 Foreign keys | none | 1 new per problem; paper Q37–40 |
| 3.2 Division | +review: real-world divisor/quotient, tables beside each step; P4 wrong | scout-badge example with tables repeated, formula step by step, 2 checks; P4 + 4 new; paper Q41–46 |
| 3.3 Combine, differentiate | none | 1 new per problem |
| 3.4 Ball and plane | none | 1 new per problem |
| 4.1 Join, filter | none (app requests only) | 1 new per problem |
| 4.2 Flat point | P1, P2, P4 wrong (local vs global, points vs values) | local/global and point/value explanation, fig-local-global, fig-points-values, 3 checks; 4 new each; paper Q58–63 |
| 4.3 Bend up | +review: (1), (2) unproved; chord and global minimizer; $x^4$ with $f''=0$; GATE wrong; checks 4, 7, 11, 12; P3 wrong | Just look proofs of (2) and (1), chord argument + fig-two-min, $x^4$ strip + fig-x4, "at most one" strip + fig-exp-nomin, 4 checks; P3 + 4 new; paper Q64–69 |
| 4.4 At least one | check 11 (same number, two forms); P4 wrong (two failing cases) | two-forms strip, failing-cases cue, 2 checks; P4 + 4 new |

## Similar GATE questions (checked on the rendered pages)

| Reading | Paper · question · page | Key |
| --- | --- | --- |
| 1.1 | CS 2005 Q.75 p. 16 | (B) 3 |
| 1.2 | CS 2014 Set 3 Q.30 p. 59 | (D) |
| 1.3 | CS 2026 (CS1) Q.32 p. 23 | 3 |
| 1.4 | DA 2024 sample Q.18 p. 9 | (A), by hand |
| 2.1 | DA 2024 sample Q.4 p. 2 | (B) 12.12, by hand |
| 2.2 | CS 2026 (CS1) Q.43 p. 32 | (B) |
| 2.3 | CS 2024 Set 1 Q.11 p. 8 | (D) $\{-1,0,1\}$ |
| 2.4 | DA 2024 sample Q.23 p. 12 | (D), by hand |
| 3.1 | CS 2005 Q.76 p. 16 | (C) (option 3) |
| 3.2 | CS 2007 Q.59 p. 13 | (B) |
| 3.3 | CS 2026 (CS1) Q.46 p. 35 | (A), (C), (D), by hand |
| 3.4 | CS 2007 Q.27 p. 5 | (A) |
| 4.1 | CS 2012 Q.50 p. 14 | (A) 7 |
| 4.2 | CS 2023 Q.28 (printed p. 19) | (B), (D) |
| 4.3 | DA 2024 sample Q.35 p. 19 | (B), by hand |
| 4.4 | DA 2024 sample Q.7 p. 4 | (B) 1/3, by hand |

## Week 2 practice paper (cloud `gate_week2_review`, read only)

77 right, 20 wrong, 3 blank: set 1 12/18, set 2 17/18, set 3 14/18, set 4 16/18 (1 blank), set 5 13/18 (2 blank), set 6 5/10.

| Part B section | Items |
| --- | --- |
| B1 Python lists | Q14, Q15, Q16, Q17 |
| B2 Search | Q2, Q39, Q40 |
| B3 Logic, quantifiers | Q66, Q78, Q79 |
| B4 Vectors, systems | Q10, Q19, Q84, Q91, Q99 |
| B5 Short repairs | Q44, Q48, Q95, Q97, Q98 |

## Practice paper split

| Set | Readings (questions) |
| --- | --- |
| S1 Day 1 | E-R 6, cover 3, squeeze 3, orthonormal 6 |
| S2 Day 2 | z-score 4, select-join 5, seams 5, halving 4 |
| S3 Day 3 | foreign keys 4, division 6, combine 4, ball 4 |
| S4 Day 4 | join 3, flat point 6, bend up 6, at least one 3 |
| S5 Repair | Python 4, search 3, logic 3, vectors 5, short 3 |
| S6 Spaced | Bayes, projection, limit, mean/median/mode, entropy, logic, A*, k-NN, rank, binomial |

## Update of 22 December 2026 (Day 1 and set S1 were already done)

- **Saved progress stays valid.** Question ids come from the position in the section, so no original question was added, removed or moved. A twin has the id `<original>t` and takes no number.
- **Twins** stand in the wrong-answer card of their original and are graded on their own. Day 1 has twins only for the ten questions that were wrong.
- **Keys.** `verify_keys.py` runs before each build. Its result for all printed keys: no difference. Five word analogies are judged by hand and named in its output. After a change of a question, look at its rule, then run `python3 verify_keys.py --lock`.
- **Attempt log.** Answers graded before the log existed get one entry each (`seed-<question>`, paper: `p-<n>-<time>`), so the next review can read Day 1 as well.
- **Forecast** starts at the topics that were done when the measuring began (the point `base`).
- **Code inside a question** has Run and Edit only after the question was graded; the wrong-answer card holds its own copy.
- **Just look boxes** (7) in the new layout: steps and picture, a line with numbers, a closing sentence, one colour for one quantity. New figures: fig-subset, fig-dot-picks, fig-turned, fig-zshift, fig-tangent-below, fig-chord-mid.
- **No sources in the text**: book names, theorem and section numbers were removed; the results stand in the text.

## Decisions

- **No new generated images.** The day folders already hold the term-cue crops; the review reuses them. Every graph and geometric figure is exact TikZ (`make_figs.py`), because the flagged ideas (local vs global, points vs values, the chord argument) depend on exact positions.
- **The GATE question opens the first topic,** so the topic's Evaluate grades it, as in the day reader.
- **Paper tables on a phone** stay tables (no card layout) and stack when they do not fit side by side.
- **Reading-only topics** (rules, worked example, schedule) are completed with the topic's "next" button; C1 and C4 got a `###` topic so they count.
