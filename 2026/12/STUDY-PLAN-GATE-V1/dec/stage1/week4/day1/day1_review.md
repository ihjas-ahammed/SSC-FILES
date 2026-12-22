# Week 4, Day 1 review

Written from the reader's cloud data (`gate_week4_day1/universal.json`, `gate_week4_day1/notes` and `gate_sessions`, read on 22 December 2026). The notes are copied as they were typed. All four sections were marked done on 21 December (1 at 16:47, 2 at 20:07, 3 at 22:37, 4 at 23:20). Every question was answered: **64 right of 84**. The reader showed 63, because the printed key of Section 2, Check 13 was wrong (see below).

| Section | GATE | Checks | Practice | Total | Timer |
| --- | :-: | :-: | :-: | :-: | :-: |
| 1. Keep a row when a witness exists | ✓ | 12 / 16 | 4 / 4 | 17 / 21 | 37 min |
| 2. What each pass settles | ✓ | 15 / 16 | 3 / 4 | 19 / 21 | 64 min |
| 3. Test every flat point on its own | ✗ | 13 / 16 | 2 / 4 | 15 / 21 | 37 min |
| 4. Subtract the mean, twice changes nothing | ✓ | 11 / 16 | 1 / 4 | 13 / 21 | 17 min |

The timer total is 2 h 34 min in six sessions.

# 1. Keep a row when a witness exists

+review: As for gate question, I never studied relational calculus, so only Reading could help.

+createday: Save scroll postion (sub-section) along with notes in backend so analysis is better
+createday: In most checks with a table, they used written version, it would've been faster if they had used real tables instead.
+createday: The notes are better writable if newest shown at top (actually give a sort by function)
+createday: Now that we have timer + progress, save progress-time data and show a graph with l;inear prediction for finish in settings
+createday: When pinned, allow placing objects that are small enough in horizontal with wrap.

Database: the GATE question and all four practice problems right. Four checks wrong, on **what counts as a witness**:

- Check 11 (same colour as some row of $Part$): chose 1; key 3. A row is its own witness, so every row passes.
- Check 12 (same colour, **different** $pid$): chose 0; key 2. K1 and K3 are witnesses for each other.
- Check 14 (S3 has no $Mark$ row): chose "true, every row is checked"; key "false, S3 has no witness".
- Check 15 (MSQ, $Team$ goals 4, 9, 7): chose (a) only; key (a), (b). Missed that 9 is a witness for $goals>8$.

Problems: none

# 2. What each pass settles

+review: Q45, 2024. We have no idea of other two search algorithms, so reading is required
+review: Here Cormen's version (problem 2-2) was mentioned but never showed what was it, we must consider the fact that I never see main textbook while using this..
+review: C13's answer is [1,2,9,6] and its C but answeer key had b, make sure this kinda things never happen again

+createday: Next time, I'll only say 'create next day', you will write day1_review, by taking data from firebase and update task_createday and then auto-build next day
+createday: Make every runnable script, editable and also resettable
+createday: Its actually annoying to mention authors, this affects authenticity of our text and so never mention actual book others ever again,

Database: GATE right. **Check 13 was marked wrong by a wrong key.** One pass of selection sort turns [6, 2, 9, 1] into [1, 2, 9, 6], option (c), as chosen; the key said (b). The key is corrected in `two-passes.md`. Two real misses:

- Check 4 ([2, 1, 3], which key is in its final position): chose 2; key 3. The final position is read from the sorted list [1, 2, 3].
- Practice 3 (MSQ, [2, 6, 3, 1, 5], two passes): chose A, B; key A, B, D. Rejected (C) correctly, but did not use that result: selection sort gives [1, 2, 3, 6, 5], so none of the three lists is sorted.

Problems: Q3

# 3. Test every flat point on its own

+review: Q50 was good, I believe I did it

+createday: We don't need source book theorem count,.  eqn no, they dont matter, so everytime reintroduce its better..
+createday: Make it possible I can tap on terms and then add them with their dfinition to the notes part and also double click and edit defintion my way also reset if wanted
+createday: When writing Answer firmta, make it breif, validate with order in cases that need order abd give format like a,b instead of actual numbers which doubts like real answer

Database: the GATE question, three checks and two practice problems wrong. The common idea is **read the sign on both sides of every root, and list every root**:

- GATE 2024 Q.50 (MSQ): chose A, B, C; key A, B. At $x=-1$ the sign of $f'$ goes $-\to+$, a local minimum, so (C) is false. The note says this one felt right, so it needs a second look.
- Check 13 ($x^{3}$ concave up): chose "no $x$ at all"; key $x>0$, from $f''=6x>0$.
- Check 14 ($-x^{4}$ at 0): chose "not an extreme, test fails"; key "local maximum". $f''=0$ decides nothing; the sign of $f'$ goes $+\to-$.
- Check 16 ($f'=x^{2}(x-3)$): chose both 0 and 3; key only 3. The square $x^{2}$ keeps its sign at 0.
- Practice 1 (MSQ): chose A only; key A, C, D. Missed the two local minima at $-1$ and $2$.
- Practice 4 (NAT, all local minima): entered `0`; key `0,4`. Found one root and stopped.

Problems: Q1, Q4

# 4. Subtract the mean, twice changes nothing

+review: Q52, 2026.. Even though I know all the terms, the options confuse me a bit so I'm gonna read first..

+createday: To fix mistakes from now on, add an idnetical question with diff. value, example for check questions and problems and make sure they are only revealed once their former was answered wrong

Database: GATE right, but five checks and three practice problems wrong, in the shortest session. Two ideas cause most of it:

- **The trace of the centering matrix is $n-1$, not $n$.** Check 14: chose 5, key 4. Practice 4: entered 18 $(=6+6+6)$, key 15 $(=5+5+5)$. Practice 1: left out (B), $\mathrm{tr}(P)=1$.
- **$P^2=P$ (idempotent) against $A^2=I$ (involution).** Check 10: also chose the swap matrix, whose square is $I$. Practice 3 ($H=I-2uu^T$): chose D ($H^T\ne H$); key B ($H^2=I$).
- Check 6 (MSQ): chose "M has an inverse" and missed "the entries of $Mx$ add to 0". $M\mathbf{1}=0$, so $M$ has no inverse.
- Check 8 ($uv^T$ symmetric): chose $u^Tv=0$; key $v=u$.
- Check 16 ($P\ne I$): chose $\mathrm{tr}(P)=n$; key "no inverse".

Problems: Q1, Q3, Q4

# Whole day (from the database)

- **Every wrong key costs trust.** Check 13 of Section 2 had the right words ("[1, 2, 9, 6]") beside the wrong letter. No step compared the two. From Day 2 the builder works every key out by code and stops on a mismatch.
- **MSQ is the weakest format.** 7 of the 20 real misses are MSQs with a right option left out (Section 1 Check 15; Section 2 Practice 3; Section 3 Practice 1; Section 4 Check 6 and Practice 1) or a wrong one added (GATE Q.50, Section 4 Checks 6 and 10).
- **Day 2 repairs two of these.** Its Linear Algebra question uses the same centering matrix, and its Calculus question asks for every critical point again.
