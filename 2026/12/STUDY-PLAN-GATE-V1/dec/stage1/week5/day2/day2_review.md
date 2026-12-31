# Week 5, Day 2 review

Written from the reader's cloud data (`gate_week5_day2` and `gate_sessions`, read on 31 December 2026 at 15:18). The notes are copied as they were typed. **61 right of 72.** 

| Section | GATE | Checks | Practice | Total | Done |
| --- | :-: | :-: | :-: | :-: | :-: |
| 1. A positive test is not yet the disease | ✓ | 13 / 13 | 2 / 4 | 16 / 18 | 29 December, 18:23 |
| 2. Divide by the row or by the column | ✓ | 10 / 13 | 3 / 4 | 14 / 18 | 29 December, 19:57 |
| 3. The best move is the one with the least bad reply | ✓ | 11 / 13 | 4 / 4 | 16 / 18 | 31 December, 14:27 |
| 4. Which digits hide in the product | ✓ | 12 / 13 | 2 / 4 | 15 / 18 | 31 December, 14:56 |

The timer total is 2 h 24 min in 3 sessions.

# 1. A positive test is not yet the disease

+createday: Most graphs are actually just hard to use, because their writings are unclear, make them short enough and write why that intractive graph is there in simple words  (at: The base rate decides)

Database: 16 of 18 right. The idea that was missed: a positive test is read from the group named by the result: all people with that result go below the line.

- Practice 2 · NAT: entered 0.3; key 0.06. Attempts: 0.7, 0.3. Divide by all negative people: 40 of 700.
- Practice 3 · MSQ: chose AD; key ACD. Statement C was missed: P(+) counts the positive sick and the positive healthy, 248 of 2000.

Problems: Q2, Q3

# 2. Divide by the row or by the column

+review: Finally something new!  (at: )

Database: 14 of 18 right. The idea that was missed: precision looks down a column (what was called), recall along a row (what is true).

- Check 9 / 13: chose b; key a. A program that says B only when sure calls fewer items B, so the precision rises and the recall cannot.
- Check 10 / 13: chose b; key c. F1 is 2PR / (P + R) = 0.72, not the product 0.54.
- Check 13 / 13: chose b; key a. The precision of Y divides by column Y: 6 / 12. The 0.6 chosen is the recall.
- Practice 3 · NAT: entered 0.85; key 0.90. Attempts: 0.67, 0.85. First the row of spam (45 found), then the column (60 called spam): 20 mistakes of 200.

Problems: Q3

# 3. The best move is the one with the least bad reply

+createday: Even after evaluation being correct, show answer for questions with least confidence  (at: Another opponent, another first player)

+review: Here and original tree would've helped  (at: The question asks for a move)

Database: 16 of 18 right. The idea that was missed: a strategy is the move itself, not the value it gets; the worst reply is named by its number, not by its result.

- Check 1 / 13: chose c; key b. The best strategy is move 2; 7 is its value, 3 is not the best.
- Check 3 / 13: chose a; key c. The smallest result -2 is given by reply 2.

Problems: none

# 4. Which digits hide in the product

Database: 15 of 18 right. The idea that was missed: a count of three-digit numbers or a digit sum needs every split of the product first.

- Check 11 / 13: chose a; key b. 1 is possible as the leading digit: 149.
- Practice 2 · NAT: entered 11; key 12. Attempts: 9, 11. 2,3,5 and 1,5,6 give 6 + 6 = 12 numbers.
- Practice 4 · NAT: entered 13; key 15. Attempts: 14, 13. The split 1,6,8 was missed: the sum is 15.

Problems: Q2, Q4

# Whole day (from the database)

- **Terms kept by the student:** Base rate, Best strategy, Confusion matrix, Correct cell, Count table, Decision threshold, Digit split, Dominated move, F1 score, Guaranteed value, Line of best play, Macro average, Majority baseline, Move table, Positive predictive value, Random opponent, Recall, Sensitivity, Specificity, Strategy, Total positive share, Updated base rate, Value of the game, Worst reply.
- **Wrong first, right later:** w5d2-1-15t (section 1), w5d2-2-9t (section 2), Practice 3 · MSQ (section 3), w5d2-4-15t (section 4).
- For the next day: say which group or which line of the table goes below the fraction, and ask for the move or reply by name. The two +createday notes became rules 55 and 56 of `task_createday.md`.
