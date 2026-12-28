# Week 4, Day 4 review

Written from the reader's cloud data (`gate_week4_day4` and `gate_sessions`, read on 28 December 2026 at 08:50). The notes are copied as they were typed. **65 right of 75.** 

| Section | GATE | Checks | Practice | Total | Done |
| --- | :-: | :-: | :-: | :-: | :-: |
| 1. Each look halves what is left | ✗ | 14 / 14 | 3 / 4 | 17 / 19 | 26 December, 10:44 |
| 2. Give one to each first | ✓ | 10 / 14 | 3 / 4 | 14 / 19 | 26 December, 15:24 |
| 3. Skip what cannot change the answer | ✓ | 14 / 14 | 2 / 4 | 17 / 19 | 27 December, 11:08 |
| 4. One slope for all points | ✓ | 13 / 13 | 3 / 4 | 17 / 18 | 27 December, 15:35 |

The timer total is 2 h 34 min in 10 sessions.

# 1. Each look halves what is left

+createday: If the selected question didn't use python, it is not necessary to give a python code at end.  (at: Practice)
+createday: In numericals include a feature that i can write = (like in excel to perform calculations with same features)  (at: Practice)
+createday: Fix that the note written right below problems dont have latex support  (at: GATE answer key)

+review: binary search can have lg(1024) comparisons and this one do three checks so, $lg(1024)\times3 = 10\times3 = 30$  (at: )
+review: A miss is a comparison with the result "less" or "greater". After a miss the middle element is ruled out as well. So the two sides together have one key less than the range. Here an example is not provided  (at: What is left after a miss)

Database: 17 of 19 right. The common idea is **count looks, not outcomes: one look at the middle is one comparison, whatever it says**:

- GATE question · Q.31, 2026: entered 30; key 10. The method was right up to $\lg 1024=10$. The question says that one comparison tells less, equal or greater, so nothing is multiplied by 3.
- Practice 1 · NAT: entered 14; key 17. Attempts: 16, 14. Two halves are searched: 10 looks for the first and 7 for the second, together 17.

Problems: Q1

# 2. Give one to each first

+createday: Restrict scrolling without giving feedback  (at: What counts as a solution)
+createday: Fix that it's auto scrolling up when I make a choice on the backup question!  (at: What counts as a solution)
+createday: Make it impossible to set feedback color aftre final evaluation  (at: Practice)

+review: I partially forgot the non-negative integres eqn..  (at: )
+review: I wrote 9 chose 2 as 28 instead  (at: Practice)

Database: 14 of 19 right. The common idea is **stars and bars: write the count of non-negative solutions first, then give one unit to each**:

- Check 2 / 14 · MSQ: chose b; key bd. One of two right statements was left out; every option must be tested.
- Check 3 / 14: chose b; key d. $x_1$ can be 0, 1, 2, 3 or 4: the 0 was not counted.
- Check 4 / 14: chose b; key a. Of the 6 solutions only $(0,5)$ and $(5,0)$ contain a zero: $4/6$.
- Check 12 / 14: chose d; key a. Only $x_1\ge2$ takes units out first; 5 are left, so $\binom72=21$. The 10 treats fewer units as free.
- Practice 3 · MSQ: chose ACD; key ABD. Attempts: AD, ACD. In (C) $x_1=0$ leaves $x_2$ from 0 to 10: 11 solutions, not 10. In (B) 36 of 66 is more than half.

Problems: Q3

# 3. Skip what cannot change the answer

+createday: Make the note just below problems. their input be expanding instead of fixed scrollable.  (at: The bound that decides)
+createday: The solutions can have good diagrams and format just like "Just look"  (at: Practice)

+review: We had poor knowledge on min-max and alpha, beta pruning so reading is required.  (at: )
+review: So it's like, I have 10 and its alpha, now we know that the first child of Min is 7, and so if there is a lesser child min would take that and it will offcourse be less than alpha (i.e 10) and therefore root still have 10, and if its 12, min choose 7 which is still less so root is still 10.  (at: The bound that decides)
+review: I thought they asked how many nodes are pruned, instead of read.  (at: Practice)

Database: 17 of 19 right. The common idea is **read what is asked: leaves that are read, not leaves that are pruned, and test each cut against the bound**:

- Practice 3 · MSQ: chose ABD; key BD. Attempts: AB, ABD. The root is a MIN node, so $\beta=7$; 5 does not reach 7, and (A) has no cut.
- Practice 4 · NAT: entered 15; key 8. Attempts: 20, 15. The question asks how many leaves are read: $5+3$. The pruned ones were counted (own note).

Problems: Q3, Q4

# 4. One slope for all points

+createday: Graphs in just look can also be intractive  (at: What pulls on the slope)

+review: The intercept version didn't get proof in just look..!  (at: What pulls on the slope)

Database: 17 of 18 right. The common idea is **divide the sum of the products by the sum of the squares**:

- Practice 1 · NAT: entered 2.5; key 1.5. Attempts: 2.5, 2.5. $\sum xy=15$ and $\sum x^2=10$ give 1.5. Write one column for $xy$ and one for $x^2$, with the signs.

Problems: Q1

# Whole day (from the database)

- **Terms kept by the student:** Alpha, Beta, Comparison tree, Least-squares slope, Linear model, MAX node, MIN node, Minimax value, Normal equation, Positive solution, Pruning, Residual, Slack variable, Squared error, Subtree, Sum of squared errors, Utility.
- **Wrong first, right later:** Practice 4 · NAT (section 2), Practice 2 · NAT (section 4), Practice 3 · MSQ (section 4).
- **Confidence dots (first day with them):** green 39 right, 7 wrong; yellow 22 right, 7 wrong; red 1 right, 2 wrong; no dot 12 right, 2 wrong. The sure and wrong ones are the most useful to repeat: Q.31, checks 2, 3, 12 and Practice 4 of section 2, and Practice 1 of section 4 (twice).
- **For the next day:** the nine Createday notes are rules 42 to 50 of `task_createday.md`, and Week 5, Day 1 has all of them. Practice rose from 8 of 16 (Day 3) to 11 of 16. The misses are careful reading (what is counted) and arithmetic, so the number fields calculate now. The review items (three-way comparison, an example for what is left after a miss, the non-negative count, reading $\alpha$ and $\beta$, the proof of the intercept version) go to the Week 4 review.
- **Week 4 ends here.** The day that was made as Week 4, Day 5 is now Week 5, Day 1.
