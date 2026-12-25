# Week 4, Day 2 review

Written from the reader's cloud data (`gate_week4_day2/universal.json`, `gate_week4_day2/notes`, `gate_week4_day2/progress` and `gate_sessions`, read on 22 December 2026 at 20:02). The notes are copied as they were typed. All four sections were marked done on 22 December (1 at 10:27, 2 at 11:51, 3 at 16:07, 4 at 20:00). Every question was answered: **57 right of 72**. Every twin that opened was answered right in the end.

| Section | GATE | Checks | Practice | Total | Timer |
| --- | :-: | :-: | :-: | :-: | :-: |
| 1. Check the two ends as well | ✗ | 12 / 13 | 0 / 4 | 12 / 18 | 49 min |
| 2. Each swap undoes one wrong pair | ✓ | 12 / 13 | 4 / 4 | 17 / 18 | 12 min |
| 3. Count the sets that fail | ✓ | 11 / 13 | 1 / 4 | 13 / 18 | 23 min |
| 4. The most a unit vector can keep | ✓ | 13 / 13 | 1 / 4 | 15 / 18 | 41 min |

The timer total is 2 h 4 min in six sessions. The Week 3 review took 1 h 16 min more on the same day.

# 1. Check the two ends as well

+createday: Log every retries of user so we can use as intel for review
+createday: Support latex math with live edit+render for TERM notes and also add option to hide the current subsecton text from notes in UI also make rthe reste the defintion btton as a small icon next to close button in notes also align the left tag "TERM/XCREATEDAY" at top, below the notes so space is not lost

Database: the GATE question, one check and all four practice problems wrong. The common idea is **the two ends are candidates too, and a candidate must be inside the interval**:

- GATE 2025 Q.49 (MSQ): chose A, B, D; key C, D. The largest value is at the end $x=0$ (66.5), not at the hump $x=-5$ (62.3), and the smallest is at the end $x=-8$.
- Check 4 (least value of $x^2$ on $[1,4]$): chose $x=0$; key $x=1$. The point 0 is not in the interval.
- Practice 1 (MSQ): chose A only; key A, D.
- Practice 2 (NAT): entered 5; key 9, reached at the end $x=3$.
- Practice 3 (MCQ): chose A (only $x=1$); key C ($x=1$ and the end $x=4$).
- Practice 4 (NAT, in order): entered `-1,3`; key `6,3`. It gave the critical points instead of the values asked for.

Problems: Q1, Q2, Q3, Q4

# 2. Each swap undoes one wrong pair

+createday: Enable syntax highlighting in editor just like the preview
+createday: Only give rules cards if it is must because i have been ignoring it for a while..

Database: GATE and all four practice problems right. One check wrong:

- Check 10 (MSQ): chose a, b, c; key a, c. The number of swaps depends on the starting order, so (b) is false.

Problems: none

# 3. Count the sets that fail

+review: Q19, 2026: Direct answer takes more time, so I will read first..
+review: P3 has A true, idk why since 2^5 includes empty??

Database: GATE right, two checks and three practice problems wrong. The common idea is **say exactly which sets are counted, and whether the empty set is one of them**:

- Check 8 (non-empty sets of three odd numbers): chose (a); key (c), $2^3-1=7$.
- Check 12 (MSQ): chose a, b, c; key a, b, d. Dividing by 32 counts the empty set.
- Practice 1 (MCQ): chose C; key A.
- Practice 2 (NAT): entered 250; key 240.
- Practice 3 (MSQ): chose B; key A, B. This is the question in the note. When one element (6) must be in the set, the other five are free: $2^5$ choices. The "empty" choice for the other five gives the set $\{6\}$, which is not empty. So nothing is taken away.

Problems: Q1, Q2, Q3

# 4. The most a unit vector can keep

+createday: Sync today's time across devices!

+review: Q65, 2026: I think this one can be answered!
+review: I didnt get afterv they said, every eigen value is a vaue of $x^TAx$ on the unit sphere
+review: (Practice 1) I didnt get the idea of how to use another matrix rather than M
+review: The just look on the no unit vector beats the largerst eignevlaue didnt explain enough, from now  on make sure all ust looks are coloerful and detailed even with images if needed, also example

Database: GATE and all 13 checks right, three practice problems wrong. The idea that did not carry over is **the largest $x^TAx$ is the largest eigenvalue, for any symmetric matrix**:

- Practice 1 (NAT, $B=2I_4+\mathbf{1}\mathbf{1}^T$): entered 1; key 6. The answer 1 belongs to $M$ only. Here $B\mathbf{1}=6\cdot\mathbf{1}$.
- Practice 3 (MSQ): chose A, D; key A, C. $\mathbf{1}$ is the direction that centering destroys, so it gives the minimum.
- Practice 4 (MCQ, $A=\begin{bmatrix}4&1\\1&4\end{bmatrix}$): chose A (4); key D (5), reached at $\tfrac{1}{\sqrt2}(1,1)^T$.

Problems: Q1, Q3, Q4

# Whole day (from the database)

- **Checks 48 of 52, practice 6 of 16.** The checks repeat the example that stands above them; the practice changes the setting. In Sections 1, 3 and 4 the idea stayed tied to the first example. Day 3 therefore works one example of each idea with a second, different object before the practice starts.
- **Retries were lost.** The reader kept only the last answer to a question, so the first wrong choices of retried topics cannot be read. From Day 3 every attempt is logged.
- **MSQ is still the weakest format.** 6 of the 15 misses are MSQs: a right option left out (Section 1 Practice 1; Section 3 Practice 3) or a wrong one added (the others).
- **Terms kept by the student** (12): Endpoint, Candidate list, Vertex, Inflection point, Sorted prefix, Insertion step, Inversion, Inversion count, Reversed list, Parity of a product, Eigenvector, Eigenvalue. Four were rewritten in the student's own words. The line for *Vertex* now reads "It is either maxima or minima", which holds only for a parabola.
