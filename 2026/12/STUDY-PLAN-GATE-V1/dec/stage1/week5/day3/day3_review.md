# Week 5, Day 3 review

Written from the reader's cloud data (`gate_week5_day3` and `gate_sessions`, read on 2 January 2027 at 11:42). The notes are copied as they were typed. **57 right of 72.** 

| Section | GATE | Checks | Practice | Total | Done |
| --- | :-: | :-: | :-: | :-: | :-: |
| 1. Every row asks its own question | ✓ | 12 / 13 | 2 / 4 | 15 / 18 | 31 December, 19:38 |
| 2. Zoom in until only the first power is left | ✓ | 9 / 13 | 4 / 4 | 14 / 18 | 1 January, 17:33 |
| 3. A matrix that keeps every length | ✓ | 10 / 13 | 2 / 4 | 13 / 18 | 1 January, 19:13 |
| 4. Down to the stop, then back up | ✓ | 10 / 13 | 4 / 4 | 15 / 18 | 2 January, 11:10 |

The timer total is 2 h 5 min in 4 sessions.

# 1. Every row asks its own question

Database: 15 of 18 right. The idea that was missed: read what the inner query compares with. Its `WHERE` line decides between the own group and the whole table, and `COUNT(DISTINCT …)` counts values, not rows.

- Check 11 / 13: chose c; key d. The inner query has no club in it, so the runner is compared with all runners: the largest value of the table.
- Practice 2 · NAT: entered 0; key 2. Attempts: 3, 0. The different values are 9, 7, 5. Only 7 has exactly one larger value, and two rows hold it.
- Practice 3 · MSQ: chose AB; key ABD. Attempts: AD, AB. A, B and D say the same in three ways: nobody in the team has more, the pay is the maximum of the team, 0 people have more.

Problems: Q2, Q3

# 2. Zoom in until only the first power is left

+review: I think we missed some serious proof here  (at: Split the logarithm, then use small models)

Database: 14 of 18 right. The idea that was missed: look at the form first. Then give each piece its small model and keep its sign and its square.

- Check 4 / 13: chose a; key c. The bottom goes to 1, so there is no 0/0 form: put 0 in and get 3. The slope rule is not allowed here.
- Check 7 / 13: chose c; key b. ln(cos 2x) has the model −(2x)²/2 = −2x². The 2 inside is squared.
- Check 12 / 13: chose a; key b. The base goes to 1 and the exponent has no bound, so take the logarithm: 2, and back to e².
- Check 13 / 13: chose b; key c. The limit is a − 2, so a = 7. The 2 was taken away in place of added.

Problems: none

# 3. A matrix that keeps every length

+review: it's been a while with matrices so I might need the reading  (at: )

Database: 13 of 18 right. The idea that was missed: orthogonal means two things, columns of length 1 and right angles between them. Then the matrix drops out of every length.

- Check 4 / 13: chose a; key c. Length 1 of both columns is not enough: without the right angle the length of (1, 1) changes.
- Check 8 / 13 · MSQ: chose b; key ab. The swap matrix in (a) has perpendicular columns of length 1 too.
- Check 12 / 13: chose c; key a. The sum of the eigenvalues is the trace: 2 cos 60° = 1.
- Practice 3 · NAT: entered 75; key 35. Attempts: 65, 75. Q drops out. The square of a sum holds the product twice: 9 + 2·5 + 16.
- Practice 4 · MCQ: chose A; key D. Attempts: B, A. Column 1 has 4 choices, and column 2 has 2 for each of them: 4·2.

Problems: Q3, Q4

# 4. Down to the stop, then back up

+createday: Here python code was given as text without syntax highlighting????  (at: A function that calls itself)
+createday: Instead of writing a python runnable at end, try to create a line by line quest for a certaiun program given algorithm/other info, just based on similar pyq or textbook examples  (at: Find out what it computes)

Database: 15 of 18 right. The idea that was missed: follow the inputs down to the stop and write each one; the number of calls is not the value.

- Check 2 / 13: chose a; key d. g(0) is the stopping case itself. From −1 the inputs go away from 0.
- Check 8 / 13 · MSQ: chose abcd; key abd. The stopping case of m gives back 0, not b.
- Check 11 / 13: chose d; key b. Two calls in each call: 1 + 2 + 4 + 8 = 15. The 4 chosen is the number of levels.

Problems: none

# Whole day (from the database)

- **Terms kept by the student:** Call chain, Call stack, Call tree, Closed form, Correlated subquery, Determinant, EXISTS test, Full rank, Group size, Halving call, Inner count, Inverse, Larger count, Length-preserving matrix, Lower half test, NOT EXISTS test, Orthogonal matrix, Permutation matrix, Power comparison, Reflection matrix, Rotation matrix, Slope rule, Small model, Stopping case, Test product, Trace table, Unit-size eigenvalue, Waiting work, Whole-number division.
- **Wrong first, right later:** w5d3-1-11t (section 1), Practice 4 · MCQ (section 1), w5d3-2-13t (section 2), Practice 2 · NAT (section 2), GATE question · Q.52, 2025 (section 3), w5d3-3-16t (section 3), w5d3-3-4t (section 3), Practice 1 · NAT (section 4).
- For the next day: give each Just look box a full proof with no step left out (the "serious proof" note), and add one for the ridge formula, which stood there without any. The two +createday notes became rules 57 and 58 of `task_createday.md`.
