# Week 4 review: what to repair

Notes for the Week 4 review, started on 25 December 2026. The review itself is not built yet: Days 4 and 5 are still to be done. Rules: [make_review_default.md](../week2/make_review_default.md) and [create_practice.md](../week3-review/create_practice.md). Full flags and every missed item are in the day reviews: [Day 1](../week4/day1/day1_review.md), [Day 2](../week4/day2/day2_review.md), [Day 3](../week4/day3/day3_review.md).

## Scores so far

| Day | Right | Practice problems to redo |
| --- | --- | --- |
| 1 | 64 / 84 | §2: P3; §3: P1, P4; §4: P1, P3, P4 |
| 2 | 57 / 72 | §1: P1–P4; §3: P1–P3; §4: P1, P3, P4 |
| 3 | 55 / 75 | §1: P4; §2: P4; §3: P1–P3; §4: P1–P4 |

## From the Day 3 review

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
