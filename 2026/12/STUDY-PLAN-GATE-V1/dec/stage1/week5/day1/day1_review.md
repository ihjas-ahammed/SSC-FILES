# Week 5, Day 1 review

Written from the reader's cloud data (`gate_week5_day1_v2` and `gate_sessions`, read on 29 December 2026 at 07:58). The notes are copied as they were typed. **58 right of 74.** 

| Section | GATE | Checks | Practice | Total | Done |
| --- | :-: | :-: | :-: | :-: | :-: |
| 1. First the inner number, then the rows | ✓ | 13 / 13 | 4 / 4 | 18 / 18 | 28 December, 18:11 |
| 2. An end that is not there | ✗ | 7 / 13 | 3 / 4 | 10 / 18 | 28 December, 19:40 |
| 3. The zeros are there already | ✓ | 13 / 14 | 3 / 4 | 17 / 19 | 28 December, 23:26 |
| 4. How often a sort looks | ✓ | 9 / 14 | 3 / 4 | 13 / 19 | 29 December, 00:13 |

The timer total is 2 h 13 min in 4 sessions.

# 1. First the inner number, then the rows

+createday: Setup an auto pin, in case mentioned table or diagram is scrolled down (but only do it once, dont force it)  (at: One number from many rows)
+createday: In SQL editor, make it possible I can edit and create tables using current interface  (at: Compare every row with the number)
+createday: when retrying dont need to ask for confidence dot  (at: Practice)

+review: I did it with my previous programming knowledge  (at: )

Database: 18 of 18 right. 

Problems: none

# 2. An end that is not there

+createday: Use latex with intractive graphs too  (at: How many roots in an interval)

+review: It's pure algebra, I guess!  (at: )

Database: 10 of 18 right. The idea that was missed: which points the interval really holds. An end that is missing gives no value, and a point outside the interval is not a candidate and not a root.

- GATE question · Q.27, 2026: chose ABD; key BD. A root that the interval does not hold was taken.
- Check 3 / 13: chose b; key a. At a missing end there is no value, so there is no minimum.
- Check 6 / 13: chose a; key d. A critical point must lie inside (1, 6]: 1 does not.
- Check 7 / 13: chose b; key c. -3 is missing, so it is not on the list.
- Check 8 / 13: chose d; key b. The edge value 10 is larger than every value that is taken, so there is no maximum.
- Check 9 / 13: chose d; key a. The value -4 is really taken at 5, though the edge value is -4 too.
- Check 12 / 13: chose c; key a. Only the sign changes inside [-2, 5] count.
- Practice 2 · NAT: entered 30; key 31. Attempts: 16, 30. The integers from -15 to 15 are 31: both ends of the range count.

Problems: Q2

# 3. The zeros are there already

+review: I never locked it that way before!  (at: )

Database: 17 of 19 right. The idea that was missed: which operations the question counts, and for how many unknowns.

- Check 9 / 14: chose c; key a. A 4 by 4 system needs 3 + 2 + 1 = 6 multiplications; the divisions are not asked.
- Practice 1 · NAT: entered 1226; key 1275. Attempts: 1225, 1226. Multiplications and divisions together are 1 + 2 + ... + 50 = 1275.

Problems: Q1

# 4. How often a sort looks

Database: 13 of 19 right. The idea that was missed: insertion sort also makes the comparison that stops an insertion, so every new key costs at least one comparison.

- Check 8 / 14: chose a; key c. The key moves past two keys and then makes one more comparison, which stops it.
- Check 10 / 14: chose a; key b. A sorted array of 8 keys costs 7 comparisons, one for each inserted key.
- Check 11 / 14: chose b; key c. The stopping comparisons of the first keys were left out.
- Check 12 / 14: chose b; key a. A reversed array costs 1 + 2 + 3 + 4 = 10.
- Check 14 / 14: chose b; key d. 18 keys cost one comparison each, and the last key costs two: 20.
- Practice 2 · NAT: entered 6; key 9. Attempts: 7, 6. Three passes make 4 + 3 + 2 = 9 comparisons.

Problems: Q2

# Whole day (from the database)

- **Terms kept by the student:** Aggregate function, Bubble pass, Early stop, Monotone piece, Multiplier, Null value, Operation count, Order of growth, Row count, Scalar subquery, Stopping comparison, Subquery, Table alias.
- **Wrong first, right later:** Practice 1 · NAT (section 1), Practice 4 · MCQ (section 1), Practice 1 · MSQ (section 2), w5d1-2-7t (section 2), w5d1-4-14t (section 4).
- For the next day: state which ends and which operations count, and give a check where the answer changes when they do. The three +createday notes of section 1 and the one of section 2 became rules 51 to 54 of `task_createday.md`.
