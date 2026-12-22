# Week 4 · Day 2

**Theme** · Only the allowed choices count

In each of the four questions a set of allowed choices is given first, and the answer changes when that set changes. The highest value of a cubic is at an end of the allowed interval, not at its hump. The unknown key of a list may only take values that leave exactly two wrong pairs. The empty set is not an allowed subset, so it leaves both counts of the probability. Only vectors of length 1 are allowed in the maximum of $x^TAx$.

## Why these questions are together

- **Calculus & Optimization · 2025 Q.49.** $f'(x)=(x+2)(x+5)$ on $[-8,0]$. The candidates are $-8,-5,-2,0$ with the values $\tfrac{239}{6}$, $\tfrac{187}{3}$, $\tfrac{347}{6}$, $\tfrac{133}{2}$. The maximum is $\tfrac{133}{2}$, at the right end, and the slope is smallest at $-\tfrac72$. Answer C, D (Thomas §4.1, §4.4).
- **Programming, Data Structures & Algorithms · 2025 Q.29.** Insertion sort makes one swap for each inversion. The pair 15, 13 is one. $x$ must add exactly one: $x=10$ (11 on its left) or $x=14$ (13 on its right). Answer A, C (CLRS §2.1, Problem 2-4).
- **Probability & Statistics · 2026 Q.19.** The sample space has $2^{2026}-1$ sets. The product is odd for the $2^{1013}-1$ non-empty sets of odd numbers. The rest is $2^{1013}(2^{1013}-1)$. Answer C (Ross §1.4; Rice §1.3).
- **Linear Algebra · 2026 Q.65.** $x^TAx=1-\tfrac1n(\mathbf{1}^Tx)^2$ for a unit vector, so the maximum is 1, reached when the entries add to 0. Answer 1 (Strang §1.2, §4.2, §6.1, §6.4).

The linear algebra reading repairs two Day 1 points on purpose: the trace of the centering matrix is $n-1$ (not the maximum and not $n$), and $M^2=M$ is not $M^2=I$. The PDSA reading continues Day 1's insertion sort.

**Today's choices.** The four slots go to the courses with the lowest real-question counts ([task_createday.md](../../task_createday.md), "Balance the courses", rule 6). After Day 1 five courses were tied at 7: Calculus, Linear Algebra, PDSA, P&S and ML. The tie is broken by the planned Week 3 quota (Calculus 6, Linear Algebra 3, PDSA 2, P&S 1, ML 0), so **ML waits and is due first on Day 3**.

Inside each course the lowest chapter depth in the [Stage 1 list](../../../stage1.md) goes first:

- **Calculus.** #15, 2025 Q.49 (Thomas Ch. 4).
- **PDSA.** #8, 2025 Q.29 (CLRS Ch. 2). The Stage 1 note gives only 10 as the answer. That is wrong: 14 also needs exactly two swaps. The key here is A, C.
- **P&S.** #10, 2026 Q.19 (Ross Ch. 1).
- **Linear Algebra.** #10, 2026 Q.65 (Strang).

**Real-question count after Week 4, Day 2:**

| Course | After Day 1 | After Day 2 |
| --- | :-: | :-: |
| Database Management & Warehousing | 8 | 8 |
| Calculus & Optimization | 7 | 8 |
| Linear Algebra | 7 | 8 |
| Programming, Data Structures & Algorithms | 7 | 8 |
| Probability & Statistics | 7 | 8 |
| Machine Learning | 7 | 7 |
| Artificial Intelligence | 8 | 8 |
| General Aptitude | 9 | 9 |
| **Total** | **60** | **64** |

## Study checklist and page map

Pages are given as PDF page / printed page. The readings themselves name no book: this table and [task.md](task.md) are the only places with sources.

| Reading | Official paper | Textbook concept pages |
| --- | --- | --- |
| [Check the two ends as well](closed-interval.md) | 2025 Q.49, p. 27 | Thomas, *Calculus*: §4.1, pp. 203–207 / 184–188 (extremes and the domain, critical points, extremes on a closed interval); §4.4, pp. 221–226 / 202–207 (concavity, inflection) |
| [Each swap undoes one wrong pair](inversions.md) | 2025 Q.29, p. 16 | Cormen et al., *Introduction to Algorithms* 3e: §2.1, pp. 37–40 / 16–19 (insertion sort); Problem 2-4, pp. 62–63 / 41–42 (inversions) |
| [Count the sets that fail](subsets.md) | 2026 Q.19, p. 13 | Ross, *A First Course in Probability*: §1.4, Example 4e ($2^n$ subsets, $2^n-1$ non-empty). Rice, *Mathematical Statistics and Data Analysis*: §1.3, pp. 21–23 / 4–6 (complement, equally likely results) |
| [The most a unit vector can keep](unit-vectors.md) | 2026 Q.65, p. 39 | Strang, *Introduction to Linear Algebra* 4e: §1.2, pp. 22–23 / 11–12 (dot product, length, unit vector); §4.2, pp. 217–218 / 206–207 (projection); §6.1, p. 299 / 288 (trace); §6.4, p. 349 / 338 (symmetric matrices, $x^TAx/x^Tx$) |

Each reading has 13 checks and ends with exactly four GATE-level practice problems: 52 checks (6 of them MSQ) and 16 problems in all. Every check and every problem has a **twin** with new values. The reader shows a twin only when the original was answered wrong or left out. All 136 keys, twins included, are worked out by [verify_keys.py](verify_keys.py), and the builder stops when a printed key differs.

**Week 4, Day 2 is a web day.** The book is the interactive reader at `/gate/today/`, and Day 1 moved to `/gate/week4/day1/`.

## GATE answer key

- **2025 Q.49 · C, D.** $f'(x)=x^2+7x+10=(x+2)(x+5)$, and both roots are inside $[-8,0]$. **Candidates:**

  $f(-8)=\tfrac{239}{6}\approx39.8$, $f(-5)=\tfrac{187}{3}\approx62.3$, $f(-2)=\tfrac{347}{6}\approx57.8$, $f(0)=\tfrac{133}{2}=66.5$.

  The largest value is $\tfrac{133}{2}$, at the end $x=0$: (C) is true and (A) is false. The point $x=-5$ is only a local maximum. The smallest value is at the end $x=-8$: (B) is false. **Slope:** $f''(x)=2x+7=0$ at $x=-\tfrac72$, inside the interval, and $f'$ is a parabola that opens upward: (D) is true.
- **2025 Q.29 · A, C.** The number of swaps is the number of inversions. The pair 15, 13 is one inversion for every $x$, so $x$ must be in exactly one more.
  - $x=10$: 11 stands on its left and is larger. One more, total 2.
  - $x=12$: in order with all other keys. Total 1.
  - $x=14$: 13 stands on its right and is smaller. One more, total 2.
  - $x=16$: 15 and 13 stand on its right and are smaller. Two more, total 3.
- **2026 Q.19 · C.** $S$ has 1013 odd and 1013 even numbers. **All results:** $2^{2026}-1$ non-empty subsets. **Fail:** the product is odd when all elements are odd: $2^{1013}-1$ non-empty subsets. **Event:** $(2^{2026}-1)-(2^{1013}-1)=2^{2026}-2^{1013}=2^{1013}(2^{1013}-1)$. Divide by $2^{2026}-1$. (A) divides by $2^{2026}$, which counts the empty set.
- **2026 Q.65 · 1.** $x^TAx=x^Tx-\tfrac1n(\mathbf{1}^Tx)^2=1-\tfrac1n(\mathbf{1}^Tx)^2$ for a unit vector. The square is never negative, so the value is at most 1. It is 1 when the entries of $x$ add to 0, for example at $x=\tfrac{1}{\sqrt2}(1,-1,0,\dots,0)^T$ (for $n\ge2$). In other words, $A$ is a projection matrix, and its largest eigenvalue is **1**.

The keys were worked out directly; check them against the official keys from the GATE sites.

## Definition image sheets

[Sheet 1](textbook-designs/cues-1.png) · [Sheet 2](textbook-designs/cues-2.png) · [Sheet 3](textbook-designs/cues-3.png) · [Sheet 4](textbook-designs/cues-4.png) · [Four cells drawn again](textbook-designs/cues-5.png)

## Editions

- Web reader: `reader/index.html`, hosted at `/gate/today/` (built by `build_reader.py`).
- [Sources and illustration provenance](task.md)
