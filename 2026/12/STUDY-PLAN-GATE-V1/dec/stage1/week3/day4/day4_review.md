# Week 3, Day 4 review

Notes from the study session, with the answers saved in the reader's cloud state (`gate_week3_day4/universal.json`, read on 21 December 2026). Sections were marked done on 19 December (1 at 19:51, 2 at 20:17) and 21 December (3 at 10:43, 4 at 14:36). Every question of the day was answered: **74 right of 85**.

| Section | GATE | Checks | Practice | Total |
| --- | :-: | :-: | :-: | :-: |
| 1. Join, filter, then join again | ✓ | 18 / 18 | 4 / 4 | 23 / 23 |
| 2. A flat point at the bottom of a cup | ✓ | 16 / 16 | 1 / 4 | 18 / 21 |
| 3. A curve that only bends upward | ✗ | 11 / 15 | 3 / 4 | 14 / 20 |
| 4. At least one is one minus none | ✓ | 15 / 16 | 3 / 4 | 19 / 21 |

# 1. Join, filter, then join again

+createday: Reimplement gate questions as exact with no extra space, like we had all tabls shown one by one below even in mobile view which was hard, they must be same format as the question was defined

+createday: In desktop, include a feature to change alignment of the m center to left or right and create a sidee view (scrollable separately) where I can pin the extra items since and also I get to write my own note in as either 'Createday or Review' and also auto save it to db, by end we use that to make review.md without me typing like this.. and on mobile view, make it use a (1/8)th horizontal scroll at  screentop to write this createday notes only for the Read part and pin items as they are currently done, normal

+createday: Also give titles to pinned itmes rather than saying Pinned table, pinned image, they could be identified better.

Database: all 23 right (GATE D, 18 checks, Practice 1–4).

Problems: none

# 2. A flat point at the bottom of a cup

+createday: Remove instructions from calculator
+createday: Make sure images gen prompts are good enough so that cuts are accurate
+createday: Make interactive graph also pinnable and remove all sldier type with instructions from it, it should be just an interactive graph only
+createday: When a string is the answer (eg: 1,2) give the format and give correct evaluate function so that all possibilities are accepted

Database: GATE and all 16 checks right. Three practice problems wrong, all on **local against global** and on **what the question asks for**:

- Practice 1 (MSQ, $f=4x^{3}-x^{4}$): chose A, C; key A, C, D. Missed (D): $f$ rises up to $x=3$ and falls after it, so the local maximum at 3 is also the global maximum.
- Practice 2 (NAT, $f=x^{4}-2x^{2}$, sum of the local minimum **values**): entered `1,-1`, the **points** $x=\pm1$; key $-2$ $(=f(1)+f(-1))$.
- Practice 4 (MCQ, $f=x^{3}-12x+1$ at $x=2$): chose B (global minimum); key A. A cubic goes to $-\infty$, so the local minimum at 2 is not global ($f(-5)=-64<-15$).

Problems: Q1, Q2, Q4

# 3. A curve that only bends upward

+review: (1) and (2) were never proved using J.L
+review: I didn't get the part when they told about a cord in global minimizer
+review: I don't know why x^4 has min even tough f'' is zero

Database: the GATE question, four checks and one practice problem were wrong. The common idea is **"at most one" against "exactly one"**, and whether a minimum must exist:

- GATE 2025 Q.51 (MSQ): chose A, C; key B, C, D. (A) fails for $e^{x}$ (no minimum); (B) and (D) follow from $f'$ strictly increasing, so $f'=0$ at most once.
- Check 4: chose "exactly one" for the zeros of a strictly increasing $g$; key "zero or one" ($e^{x}$ never reaches 0).
- Check 7: chose $e^{x}$ as convex but not strictly convex; key $3x+1$ (only a line has chords lying on the graph).
- Check 11: chose "none" for the global minimizers of $(x^{2}-1)^{2}$; key "two" ($x=\pm1$, value 0).
- Check 12: chose "$h$ has no minimizer" (it follows from check 11); key "$h''(0)<0$, so $f''>0$ fails".
- Practice 3 (MSQ, $1/x^{2}$ on $x\ne0$): chose A, B; key A, C. (B) is false because the domain is not one interval (Boyd, Remark 3.1); (C) is true: the values approach 0 but never reach it.

Problems: Q3

# 4. At least one is one minus none

+createday: Introduce a floating timer at navbar (just like calculator), I can start and stop and my start and stop will be saved and can be viewed in settings (i.e my session times) like in day view of Google calander

Database: GATE right, two items wrong:

- Check 11 (MSQ, ten coins all tails): chose (a) only; key (a), (b). $\left(\tfrac12\right)^{10}$ and $\tfrac{1}{2^{10}}$ are the same number, so both count.
- Practice 4 (MCQ, fifty coins, at least one head **and** at least one tail): chose B $(1-2^{-50})$; key A $(1-2^{-49})$. The event fails in **two** cases (all heads, all tails), each $2^{-50}$.

Problems: Q4

# Whole day (from the database)

+createday: The right answers of the checks sit almost always at the same letter, and the reader does not shuffle the options. Day 4: 62 of 65 check keys are (a) (Section 1: 15 of 18). Day 3: 40 of 78 are (b); Day 2: 55 of 91 are (b). Practice keys lean to A. So a check score partly measures the position, not the idea. Spread the right option evenly over (a)–(d) and make the builder stop when one letter holds too many keys.
