# Week 4 review: the record

Built 28 December 2026 from the four Week 4 day reviews, the attempt logs in the database and `task_createday.md` (rules up to 50). Week 4 ended with Day 4; the former Day 5 is Week 5 Day 1. Rules: [make_review_default.md](../week2/make_review_default.md), [create_practice.md](../week3-review/create_practice.md). Address: `/review/gate/`; the Week 3 review moved to `/review/gate-3/`, Week 2 stays at `/review/gate-2/`.

## Files

| File | What it is |
| --- | --- |
| `author/src/*.md` | the prose, with places for the questions (`{{exam ..}}`, `{{practice ..}}`, `{{check ..}}`, `{{q ..}}`) |
| `author/d1.py` … `d4.py`, `repair.py`, `spaced.py`, `checks.py`, `paper.py` | 307 questions as functions: each works out its own key; the twin is the same function with other values |
| `author/engine.py`, `lib.py`, `terms.py` | places of the options, helpers (sorting, matrices, SQL rows, alpha-beta), definitions for the notes |
| `author/write.py` | writes `review_sources/*.md`, `twins.md` and `practice.md`. **Do not edit those three by hand** |
| `author/show.py` | prints one question or one module for reading |
| `questions.py`, `verify_keys.py`, `keys.lock.json` | the second reader; 546 keys compared; a rule for each of the 32 printed GATE questions |
| `make_figs.py` → `diagrams/` | 12 exact figures; other figures and the cue picture come from the day folders |
| `build_review_app.py`, `reader_day.js` | the builder (Week 5 Day 1 reader and the review dialect), output `app/` |
| `test_review_app.js` | the app test: 9 parts for each of 4 screens |

Order: `python3 author/write.py`, `python3 verify_keys.py --lock`, `python3 build_review_app.py`, `node test_review_app.js`.

Storage: local `gate_w4rev_v1`, cloud `gate_week4_review`, cache `w4rev-gate-v1`, shared `gate_sessions` and `gate_timer_run`.

## Scores of the days

| Day | Right | Practice problems to redo |
| --- | --- | --- |
| 1 | 64 / 84 | §2: P3; §3: P1, P4; §4: P1, P3, P4 |
| 2 | 57 / 72 | §1: P1–P4; §3: P1–P3; §4: P1, P3, P4 |
| 3 | 55 / 75 | §1: P4; §2: P4; §3: P1–P3; §4: P1–P4 |
| 4 | 65 / 75 | §1: P1; §2: P3; §3: P3, P4; §4: P1 (after the second try) |

## What the database says (read on 28 December, by GET only)

**1. The checks are right, the problems are not.** First tries on Days 3 and 4:

| Reading | Checks | Practice | GATE question |
| --- | --- | --- | --- |
| 3.1 Leave one out | 12 / 14 | 3 / 4 | right |
| 3.2 Join count | 11 / 13 | 3 / 4 | **wrong** |
| 3.3 Sigmoid slope | 12 / 14 | **1 / 4** | right |
| 3.4 Gram matrix | 10 / 14 | **0 / 4** | right |
| 4.1 Halving | 14 / 14 | 3 / 4 | **wrong** |
| 4.2 Positive solutions | 10 / 14 | 2 / 4 | right |
| 4.3 Alpha-beta | 14 / 14 | 2 / 4 | right |
| 4.4 Best line | 13 / 13 | **1 / 4** | right |

Checks 96 of 110 (87 %), practice 15 of 32 (47 %). Of the eight Day 4 problems that were wrong at first, the hint and the second try repaired three. So each reading of this review has a second object, and three new questions stand after each flagged problem. (Days 1 and 2 were done before the attempt log existed; their flags come from the day reviews.)

**2. The dots are honest, with one dangerous group.** Day 4, first tries: green 39 right and 6 wrong, yellow 20 and 6, red 1 and 1, no dot 11 and 0. The wrong green answers sit in counting solutions (4.2: checks 2, 3 and 12, practice 4) and in 4.4 practice 1. These are wrong beliefs, not gaps. The review names them: *C(n+k−1, k−1) has places for bars*, *exactly one zero is not at least one zero*, *w is not the mean of y/x*.

**3. The Week 3 paper: 66 of 100, no blank** (the Week 2 paper had 77). Sets: S1 11/18, S2 13/18, S3 13/18, S4 11/18, S5 11/18, S6 7/10. Missed: 6, 7, 8, 11, 12, 15, 18, 26, 27, 33, 34, 35, 37, 38, 45, 47, 50, 55, 60, 63, 64, 65, 67, 72, 75, 78, 79, 80, 81, 87, 90, 93, 95, 96.

**4. Guesses go to (A).** Chosen letters: A 34, B 24, C 28, D 14. Keys: 26, 26, 26, 22. Of the 34 wrong answers 15 were (A) and 4 were (D). The keys of the missed questions were D 12, B 9, A 7, C 6: a right answer at (D) is read last and lost most often. The rules in C1 say it: read all four options before you choose.

**5. Week 3 readings that stay weak in practice:** 4.1 Join and filter 1/4, 4.2 Flat point 8/13, 1.4 Orthonormal 11/16, 3.2 Division 5/7, 4.4 At least one 5/7. In the Week 2 repair: B1, B2 and B3 2/4 each, B5 6/10. Twelve twins were still wrong at the last try; they are in C4, the retest list.

**6. Time.** Week 4 days took 156, 124, 136 and 155 minutes. The Week 3 review took 456 minutes in 24 sittings over seven days, most of them 8 to 30 minutes long. So a part of the review is cut into topics that fit into one such sitting, and C1 gives each day one part.

## What was flagged, and where it is answered

| Reading | Flags | In the review |
| --- | --- | --- |
| 1.1 Witness | +review: relational calculus from the start | how to read the formula, ∃ and ∀ with a picture, 2 checks |
| 1.2 Two passes | P3; the other sorting methods of Q.45 were never studied | three sorts on one list, final or only in order, Cormen's two versions written out |
| 1.3 Sign chart | P1, P4; x³ and −x⁴ | one graph with x⁴−4x³, −x⁴ and x³; even and odd powers |
| 1.4 Centering | P1, P3, P4; the options of Q.52 | shadow or mirror, trace and rank, outer products |
| 2.1 Closed interval | P1–P4 | ends as candidates, place or value, one cubic on three intervals |
| 2.2 Inversions | how the start order matters | start lists sorted by their inversions |
| 2.3 Subsets | P1–P3; why 2⁵ counts the empty set | switches, two groups of numbers |
| 2.4 Unit vectors | P1, P3, P4; other matrices than M | the value as an average of the eigenvalues, a graph that turns the vector |
| 3.1 LOOCV | P4; "no idea of LOOCV" | sample, fold, split; a majority vote with 6 samples |
| 3.2 Join count | P4, GATE Q.31 | `SELECT *`, AND before OR, the query in an SQL box |
| 3.3 Sigmoid | P1–P3 | two factors of f″, inner factor, f(−x)=1−f(x) with its picture |
| 3.4 Gram matrix | P1–P4 | X, XᵀX, XXᵀ side by side; null vector; stretch factors |
| 4.1 Halving | P1, GATE Q.31 | the three-way comparison counted once, halving chain |
| 4.2 Positive solutions | P3; three green wrong checks | bars need places, zero or positive |
| 4.3 Alpha-beta | P3, P4 | read or pruned, the condition with an unknown leaf |
| 4.4 Best line | P1; where the intercept comes from | the proof of a and b, a graph of the error |

## Similar GATE questions (checked on the rendered pages)

| Reading | Question | Key |
| --- | --- | --- |
| 1.1 | CS 2007, Q.60, paper p. 14 | (C), by hand |
| 1.2 | CS 2013, Q.6, paper p. 3 | (B), by hand |
| 1.3 | CS 2008, Q.25, paper p. 5 | (B), by hand |
| 1.4 | CS 2018, Q.17, paper p. 8 | 3, by hand |
| 2.1 | EE 2012, Q.27, paper p. 6 | (C), by hand |
| 2.2 | CS 2003, Q.62, paper p. 15 | (D), by hand |
| 2.3 | CS 2006, Q.21, paper p. 6 | (A), by hand |
| 2.4 | DA 2024 sample paper, Q.17, paper p. 9 | (B), by hand |
| 3.1 | DA 2024 sample paper, Q.11, paper p. 5 | (D), by hand |
| 3.2 | CS 2023, Q.61, paper p. 64 | 2, by hand |
| 3.3 | EC 2008, Q.4, paper p. 1 | (A), by hand |
| 3.4 | CS 2006, Q.23, paper p. 6 | (D), by hand |
| 4.1 | CS 2025 Set 2, Q.41, paper p. 31 | (D), by hand |
| 4.2 | CS 2003, Q.34, paper p. 7 | (B), by hand |
| 4.3 | DA 2024 sample paper, Q.31, paper p. 16 | (B), by hand |
| 4.4 | DA 2024 sample paper, Q.12, paper p. 6 | (B), by hand |

## Week 3 repair (Part B) and the paper split

| Section | Topic |
| --- | --- |
| B1 | Sets, selections and joins |
| B2 | Attributes and foreign keys |
| B3 | Slopes, corners and flat points |
| B4 | Halving, iterative deepening, aliases |
| B5 | Negate a sentence |
| B6 | Tall matrices and careful counts |

| Set | Questions for each reading |
| --- | --- |
| S1 Day 1 | witness 3, passes 4, signs 5, centering 6 |
| S2 Day 2 | interval 6, inversions 3, subsets 4, unit vectors 5 |
| S3 Day 3 | LOOCV 3, joins 3, sigmoid 5, Gram matrix 7 |
| S4 Day 4 | halving 4, positive solutions 4, alpha-beta 6, best line 4 |
| S5 Repair | sets and joins 4, attributes and foreign keys 2, calculus 4, recurrences, aliases and search 3, logic 2, matrices and counts 3 |
| S6 Spaced | 10 from earlier weeks |

## Decisions

- **Three new questions for a flagged problem, not four.** Each now has a twin, a hint and a second try.
- **Questions as code.** The first draft of the checker found a worked solution in 1.4 whose letters did not belong to the printed options. Such a slip stops the build now.
- **No new generated images.** Exact figures only, and the cue picture of Day 1.
- **No Python box.** No GATE question of the week is a Python question; 3.2 has an SQL box.

## Plan from the Day 3 review (25 December)

On Day 3 the checks were 45 of 55 right, but the practice problems only 8 of 16. The rules were known on their own example and were lost on a new object. So the review gives each idea below two new objects, one of them in a GATE-level problem.

| Idea to repair | What went wrong | What the review shows |
| --- | --- | --- |
| Leave-one-out splits | A sample trains in every split but one; only the samples of LOOCV count as splits; a majority classifier can score 0 | A split table with every sample marked "trains" or "validates"; a 6-sample majority example |
| `SELECT *` and join conditions | ID stands twice; one row per referencing row; AND before OR (GATE Q.31 was wrong) | All pairs of two small tables, then one condition at a time; one query with AND and OR |
| Chain rule, second derivative | Outer slope at the inner height, times the inner slope; $f''=f(1-f)(1-2f)$; two factors of 2 in $2f(2x)-1$; $f(-x)=1-f(x)$ | A two-step slope table; the sigmoid with its half-turn drawn |
| Independence, null space | Neither vector a multiple of the other, and no zero vector; the null space goes to zero | Four pairs sorted by a picture; one null vector checked line by line |
| Gram matrix | $\det(X^TX)=(\det X)^2$; three vectors in $\mathbb{R}^2$ give 0; $X^TX$ invertible for full column rank, $XX^T$ not (§4 practice 0 of 4) | $X$, $X^TX$ and $XX^T$ with their sizes side by side; a 3×2 and a 5×3 case |

## Asked for by the student (`+review`)

- **LOOCV** (Q12, 2026): "I have no idea of LOOCV". Teach it from the start: sample, fold, split.
- **SQL join** (Q31, 2024): easy from prior SQL knowledge. Keep it short, but GATE Q.31 was still graded wrong, so keep one full count.
- **Two-step slope** (Q33, 2024): needs only substitution and rearranging. Show the two lines of algebra.
- **Singular value and $z^TAz$** (Q38, 2025): both are new. Define each with a picture and a numeric example before use. Explain "stretch factors" too.

## Term notes kept on Day 3

Cross-validation error, Fold, Gram matrix, Half-turn symmetry, K-fold cross-validation, Leave-one-out cross-validation, Logit, Positive definite, Projection, Sample, Sigmoid, Singular value, Tangent line, Validation set. These go to the review's cue cards first.

## Carried over from Days 1 and 2

- Never studied: relational calculus, the other search algorithms of Q.45 (2024). Explain from the start.
- Never send the student to a book: bring Cormen's version of an algorithm (problem 2-2) in full.
- Read first: Q.52 (2026), Q.19 (2026). Unclear: why $2^5$ counts the empty set; eigenvalues as values of $x^TAx$ on the unit sphere; using another matrix than $M$.
