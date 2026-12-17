# Week 3 · Day 2

**Theme** · One step at a time

Each of the four questions is answered by doing one small step, then the next. A z-score shifts a value by the mean and then scales it by the standard deviation. A relational-algebra expression filters, joins and projects, working out from the innermost parentheses. A piecewise function is made smooth one seam at a time: first the values must meet, then the slopes. Binary search makes one comparison and keeps one half, so its count grows by one each time the size doubles.

## Why these questions are together

- **Database Management & Warehousing · 2024 Q.27.** The z-score of ₹106000 is $(106000-96000)/21000\approx0.476$. The minimum and the maximum in the question are not used: they belong to min-max normalization. The reading teaches the mean and the standard deviation first, then all three normalization methods of Han and Kamber §3.5.2, so the student can tell which numbers each method needs.
- **Database Management & Warehousing · 2025 Q.17.** $\pi_{owner}(Own\bowtie(\sigma_{color=\text{“red”}}(Car\bowtie\sigma_{maker=\text{“ABC”}}Make)))$ is read from the inside out: ABC models, then red cars of those models, then their owners. The reading teaches select, project, Cartesian product and natural join, then a rules card for reading a chain.
- **Calculus & Optimization · 2024 Q.37.** At each seam the values must meet (continuity) and the one-sided derivatives must agree (differentiability). The two seams give four equations: $4a-2b+c=2$, $4a+2b+c=2$, $-4a+b=-1$, $4a+b=1$, so $a=\tfrac14$, $b=0$, $c=1$.
- **Programming, Data Structures & Algorithms · 2024 Q.40.** One comparison with the middle entry, then one search of at most $\lfloor n/2\rfloor$ entries: $F(n)=F(\lfloor n/2\rfloor)+1$.

All four are "do one step, then repeat on what is left": shift then scale, the inner operation then the outer one, the left seam then the right seam, one comparison then the half that is left.

**Week 3 quota and today's choices.** The Week 3 plan in [Day 1](../day1/index.md) gives Day 2 two DBMS questions, one Calculus question and one PDSA question. Inside each course the lowest chapter depth in the [Stage 1 list](../../../stage1.md) goes first:

- **DBMS (2 today).** Day 1 took #6 (2026 Q.61) and #8 (2024 Q.26). The next entries in list order are #9, 2024 Q.27 (Han and Kamber Ch. 3), and #10, 2025 Q.17 (Silberschatz Ch. 3).
- **Calculus (1 today).** Day 1 took #6, the last Ch. 2 entry. #7, 2024 Q.37 (Thomas Ch. 3), is the first Ch. 3 entry.
- **PDSA (1 today).** #6, 2024 Q.40 (Cormen Ch. 2), is the first unscheduled PDSA entry.

**Real-question count after Day 2:**

| Course | Before Week 3 | After Day 1 | After Day 2 | Week 3 quota left |
| --- | :-: | :-: | :-: | :-: |
| Database Management & Warehousing | 0 | 2 | 4 | 4 |
| Calculus & Optimization | 1 | 2 | 3 | 4 |
| Linear Algebra | 4 | 5 | 5 | 2 |
| Programming, Data Structures & Algorithms | 5 | 5 | 6 | 1 |
| Probability & Statistics | 6 | 6 | 6 | 1 |
| Machine Learning | 7 | 7 | 7 | 0 |
| Artificial Intelligence | 8 | 8 | 8 | 0 |
| General Aptitude | 9 | 9 | 9 | 0 |
| **Total** | **40** | **44** | **48** | **12** |

## Study checklist and page map

Pages are PDF / printed.

| Reading | Official paper | Textbook concept pages | Related exercises |
| --- | --- | --- | --- |
| [How many spreads above the mean?](z-score.md) | 2024 Q.27, p. 17 | Han, Kamber and Pei, *Data Mining* 3e, §2.2.1, pp. 67–69 / 45–47 (mean); §2.2.2, pp. 70–73 / 48–51 (range, variance, standard deviation); §3.5.2, pp. 135–137 / 113–115 (min-max, z-score and decimal-scaling normalization) | Han Exercises 3.6 and 3.7, p. 143 / 121. Practice 1 uses 3.6 (a), (b), (d); Practice 2 uses 3.7. Practice 3 and 4 are original. |
| [Filter, join, then keep the columns you need](select-join.md) | 2025 Q.17, p. 12 | Silberschatz, Korth and Sudarshan, *Database System Concepts* 4e, §3.2.1, pp. 101–104 / 89–92 (select, project, composition, Cartesian product); §3.2.3, pp. 111–113 / 99–101 (natural join) | Silberschatz Exercise 3.5 (a)–(c), p. 140 / 128 (Practice 1). Practice 2–4 are original. |
| [Match the value and the slope at every seam](seams.md) | 2024 Q.37, p. 22 | Thomas, *Calculus*, §1.1, pp. 23–24 / 4–5 (piecewise-defined functions); §2.4, pp. 84–85 / 65–66 (one-sided limits); §2.5, pp. 92–93 / 73–74 (continuity at a point, jump); §3.2, pp. 128–130 / 109–111 (one-sided derivatives, a corner, differentiable implies continuous) | Thomas Exercises 2.5, p. 101 / 82 (Practice 1); Exercises 3.2, p. 132 / 113 (Practice 2). Practice 3 and 4 are original. |
| [Halve what is left, count one comparison](halving.md) | 2024 Q.40, p. 25 | Goodrich, Tamassia and Goldwasser, *Data Structures and Algorithms in Python*, §4.1.3, pp. 177–178 / 155–156 (binary search, the code); §4.2, p. 184 / 162 (O(log n) for binary search). Cormen et al., *Introduction to Algorithms* 3e, §2.3.1–2.3.2, pp. 51–56 / 30–35 (divide and conquer, recurrences); §3.2, p. 75 / 54 (floors and ceilings) | Cormen Exercise 2.3-5, p. 60 / 39 (binary search pseudocode, worst case; Practice 1). Practice 2–4 are original. |

Each reading ends with exactly four practice problems. The check questions are numbered within each reading (z-score 19, relational algebra 25, seams 24, binary search 23; 91 in the book). The answers of each topic are printed at the end of the next topic, and those of the last topic after Practice. No check uses the exam data or names the exam question.

**New boxes on Day 2** (from the [Day 1 review](../day1/day1_review.md)): **See it** boxes show one worked example beside its table or graph, **Rules card** boxes sum up the numbered rules of a reading, and each one-thing check comes right after the definition it tests.

**Where to find each reading in the PDFs** (printed page numbers equal PDF page numbers; the cover is page 1):

| Reading | Single column: start · Practice | Two column: start · Practice |
| --- | --- | --- |
| How many spreads above the mean? | p. 2 · p. 8 | p. 2 · p. 5 |
| Filter, join, then keep the columns you need | p. 9 · p. 16 | p. 6 · p. 10 |
| Match the value and the slope at every seam | p. 17 · p. 25 | p. 11 · p. 16 |
| Halve what is left, count one comparison | p. 26 · p. 33 | p. 16 · p. 20 |

## GATE answer key

- **2024 Q.27 · B (0.476).** $(106000-96000)/21000=0.476$. [Official 2024 key](https://gate2025.iitr.ac.in/doc/download/2024/DAFinalAnswerKey.pdf#page=2)
- **2025 Q.17 · C.** $\sigma_{maker=\text{“ABC”}}Make$ keeps the ABC models; joining with *Car* on *model* and keeping $color=\text{“red”}$ gives the red cars made by ABC; joining with *Own* on *serial* and projecting *owner* gives the owners of a red car made by ABC. [Official 2025 key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1)
- **2024 Q.37 · A ($a=\tfrac14$, $b=0$, $c=1$).** Values at $-2$ and $2$: $4a\mp2b+c=2$; slopes: $-4a+b=-1$ and $4a+b=1$. [Official 2024 key](https://gate2025.iitr.ac.in/doc/download/2024/DAFinalAnswerKey.pdf#page=2)
- **2024 Q.40 · A.** $F(n)=F(\lfloor n/2\rfloor)+1$: one comparison, then at most $\lfloor n/2\rfloor$ candidates. [Official 2024 key](https://gate2025.iitr.ac.in/doc/download/2024/DAFinalAnswerKey.pdf#page=2)

As on Day 1, the 2024 and 2025 keys were checked by direct working. Check them against the linked keys.

## Definition image sheets

[Sheet 1](textbook-designs/cues-1.png) · [Sheet 2](textbook-designs/cues-2.png) · [Sheet 3](textbook-designs/cues-3.png) · [Sheet 4](textbook-designs/cues-4.png) · [Sheet 5](textbook-designs/cues-5.png)

## Editions

- [Single-column textbook](day2_textbook.pdf) (34 pages)
- [Two-column textbook](day2_textbook_adapt.pdf) (20 pages)
- [Sources and illustration provenance](task.md)
