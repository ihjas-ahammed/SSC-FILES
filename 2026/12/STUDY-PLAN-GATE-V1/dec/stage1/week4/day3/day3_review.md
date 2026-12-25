# Week 4, Day 3 review

Written from the reader's cloud data (`gate_week4_day3` and `gate_sessions`, read on 25 December 2026 at 23:08). The notes are copied as they were typed. **55 right of 75.** 

| Section | GATE | Checks | Practice | Total | Done |
| --- | :-: | :-: | :-: | :-: | :-: |
| 1. One split for each training sample | ✓ | 12 / 14 | 3 / 4 | 16 / 19 | 24 December, 11:04 |
| 2. A row stays only when every condition is true | ✗ | 11 / 13 | 3 / 4 | 14 / 18 | 25 December, 09:52 |
| 3. The slope needs only the height | ✓ | 12 / 14 | 1 / 4 | 14 / 19 | 25 December, 12:05 |
| 4. Independent vectors make an invertible matrix | ✓ | 10 / 14 | 0 / 4 | 11 / 19 | 25 December, 15:53 |

The timer total is 2 h 17 min in 6 sessions.

# 1. One split for each training sample

+createday: Still the just look part looks different from normal textbook proofs, try to fix that (maybe copy how proofs are made in thomus calculus)  (at: Leave one out)
+createday: Add an option to write a note just below any statement/problem (except check questions) (then add to review notes)  (at: Practice)
+createday: when answer is wrong, for first try, give a hint (dont show answer yet) only show solution if answer is wrong twice (along with backup question)  (at: Practice)

+review: Q12, 2026 I have no idea of LOOCV, so we will have to read..  (at: What each sample is for)

Database: 16 of 19 right. The common idea is **one sample trains in every split but one, and only the samples of LOOCV decide the number of splits**:

- Check 8 / 14: chose b; key a.. One fixed sample trains in 4 of the 5 splits; it validates in only 1.
- Check 12 / 14 · MSQ: chose bc; key ac.. 240 samples take part, so 240 splits of 239; the classes and the vector length change nothing.
- Practice 4 · MCQ: chose A; key C.. Each left-out sample makes its own class the smaller one, so every split is wrong: accuracy 0.

Problems: Q4

# 2. A row stays only when every condition is true

+createday: Introduce an SQL compiler just like python to set-up hands on experience  (at: First every pair, then the conditions)
+createday: The Just Look part also must use it's own examples, the reuse there makes no senece and the three volumn style makes it hard to underdtand  by reading  (at: Count the rows that stay)

+review: Q31, 2024, it was easy based on our prior knowledge of SQL  (at: Tables, rows and keys)

Database: 14 of 18 right. The common idea is **count pairs, then keep by the conditions; `SELECT *` keeps both ID columns, and AND is done before OR**:

- GATE question · Q.31, 2024: entered 1; key 3.. Apply every condition of the query to every pair; three rows stay.
- Check 6 / 13: chose a; key d.. `SELECT *` keeps every column of both tables, so ID stands twice: 4 + 3 = 7.
- Check 7 / 13: chose b; key c.. The join on a foreign key gives one row per referencing row: 9.
- Practice 4 · MCQ: chose B; key D.. AND comes before OR, so the OR part keeps pairs whose IDs differ: 4 rows.

Problems: Q4

# 3. The slope needs only the height

+createday: Next to every question, add three dots (red, yellow and green) just to know my confidence and if its green i dont get to change my answer.  (at: Practice)
+createday: There is a small issue of auto-scroll up on some mouse clicks, debug that  (at: Practice)

+review: Q33, 2024.. It just needed substitution and rearrange  (at: Slopes of functions made of two steps)

Database: 14 of 19 right. The common idea is **the chain rule: outer slope at the inner height, times the inner slope; a second derivative is the chain rule once more**:

- Check 6 / 14: chose b; key c.. $(2x+1)^3$ needs the outer slope $3u^2=27$ times the inner slope 2.
- Check 7 / 14: chose c; key d.. $1/(x+1)$ has slope $-1/u^2$ at $u=2$, not at $u=x$.
- Practice 1 · NAT: entered 0.57; key 0.084.. $f''=f(1-f)(1-2f)$.
- Practice 2 · NAT: entered 0.32; key 0.64.. $g=2f(2x)-1$ gives two factors of 2: $g'=4f(1-f)$.
- Practice 3 · MSQ: chose BD; key ABD.. $f(-x)=1-f(x)$ is also true: the curve has a half-turn symmetry.

Problems: Q1, Q2, Q3

# 4. Independent vectors make an invertible matrix

+createday: Here' stretch factors are also a new term, they should have been explained  (at: Every way to say "invertible")

+review: Q38, 2025..Singular value is a new ter. also the $z^TAz$ part  (at: Independent or dependent)

Database: 11 of 19 right. The common idea is **dependent vectors make the Gram matrix singular: dependence is a combination that gives zero, not only a multiple**:

- Check 2 / 14: chose b; key d.. Independent means neither is a multiple of the other, and no zero vector.
- Check 8 / 14: chose a; key c.. The null space holds the vectors the matrix sends to zero: $(2,-1)$.
- Check 10 / 14: chose d; key a.. $\det(X^TX)=(\det X)^2=4$.
- Check 14 / 14: chose c; key d.. Three vectors in $\mathbb{R}^2$ are dependent, so the determinant is 0.
- Practice 1 · NAT: entered 0; key 3.. Build $X^TX$ from dot products; its determinant is 3 even though $X$ is not square.
- Practice 2 · NAT: entered 0; key 2.. Not invertible exactly when $x_3$ is a combination of $x_1,x_2$: $a=2$.
- Practice 3 · MSQ: chose BD; key ABD.. Dependence gives a zero eigenvalue and zero determinant, $z^TAz=\lVert Xz\rVert^2$ is never negative, diagonals are positive.
- Practice 4 · MCQ: chose D; key B.. Full column rank makes $X^TX$ (3×3) invertible; $XX^T$ (5×5) is not.

Problems: Q1, Q2, Q3, Q4

# Whole day (from the database)

- **Terms kept by the student:** Cross-validation error, Fold, Gram matrix, Half-turn symmetry, K-fold cross-validation, Leave-one-out cross-validation, Logit, Positive definite, Projection, Sample, Sigmoid, Singular value, Tangent line, Validation set.
- **Wrong first, right later:** w4d3-1-18t (section 1), w4d3-1-8t (section 1), w4d3-2-17t (section 2), w4d3-3-17t (section 3), w4d3-4-18t (section 4).
- **For the next day:** practice was 8 of 16 against 45 of 55 checks. Misses were in carrying a rule to a new object, so each Day 4 practice problem gets a hint on the first wrong try and a second try before the solution opens. New words and symbols are explained where they stand. The review items (LOOCV, the SQL question, the two-step slope, singular value and $z^TAz$) stay for the review book.
