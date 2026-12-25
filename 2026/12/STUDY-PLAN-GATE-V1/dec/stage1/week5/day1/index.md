# Week 5 · Day 1

**Theme** · Which total do you divide by, which side do you look from?

A positive test is divided by all positive people, not by the sick ones. Recall divides by the row, precision by the column. A move is worth its worst reply, not its best one. A digit product is read backwards, from the product to its primes.

## Why these questions are together

- **Probability & Statistics · 2026 Q.57.** $0.24/(0.24+0.07)$. Answer 0.77 (Ross §3.3).
- **Machine Learning · 2026 Q.47.** The confusion matrix 14, 6, 2, 8. Answer A, B.
- **Artificial Intelligence · 2026 Q.30.** Row minima −1, 1, −12. Answer 2 (Russell & Norvig §5.2).
- **General Aptitude · 2026 Q.2.** $70=2\cdot5\cdot7$. Answer B (Khattar Ch. 1).

The probability reading continues Week 2 Day 4 (reason back from the ball to the box): here the group sizes decide. The game reading continues Week 4 Day 4 (minimax values and cuts): here the question asks for the move, not for the value.

**Today's choices.** After Week 4 Day 5 the four courses P&S, Machine Learning, Artificial Intelligence and General Aptitude are at 9 and the other four at 10, so these four take one slot each ([task_createday.md](../../task_createday.md), "Balance the courses", rule 6).

**Real-question count after Week 5, Day 1:** all eight courses 10, total 80.

## Study checklist and page map

The readings name no book: this table and task.md are the only places with sources.

| Reading | Official paper | Textbook concept pages |
| --- | --- | --- |
| [A positive test is not yet the disease](positive-test.md) | 2026 Q.57, p. 37 | Ross, *A First Course in Probability*: §3.3, pp. 78–85 (Bayes' formula) |
| [Divide by the row or by the column](row-or-column.md) | 2026 Q.47, p. 31 | Han, Kamber, Pei, *Data Mining: Concepts and Techniques*: §8.5.1, pp. 364–369 (confusion matrix, accuracy, recall, precision, F score). Géron, *Hands-on Machine Learning*: Ch. 3, pp. 90–97 (the decision threshold) |
| [The best move is the one with the least bad reply](worst-reply.md) | 2026 Q.30, p. 20 | Russell, Norvig, *Artificial Intelligence*: §5.2, pp. 161–167 (optimal decisions in games) |
| [Which digits hide in the product](digit-product.md) | 2026 Q.2, p. 1 | Khattar, *Quantitative Aptitude*: Ch. 1, pp. 1–35 (prime factors, digits) |

Each reading has 13 checks (one MSQ) and exactly four practice problems, and all of them have a twin: 52 checks, 16 problems, 140 keys with the GATE keys.

## GATE answer key

- **2026 Q.57 · 0.77.** **Sick and positive:** $0.3\cdot0.8=0.24$. **Healthy and positive:** $0.7\cdot0.1=0.07$. **Divide:** $0.24/0.31\approx0.774$.
- **2026 Q.47 · A, B.** **Correct cells:** X $20-6=14$, Y $10-2=8$. **(A)** $22/30=11/15$: true. **(B)** X: $14/16=0.875$; Y: $8/14\approx0.57$: true. **(C)** X: $14/20=0.7$; Y: $8/10=0.8$: false. **(D)** false.
- **2026 Q.30 · 2.** **Row minima:** $\min(8,6,-1)=-1$, $\min(1,5,7)=1$, $\min(-4,-3,-12)=-12$. The largest is 1, in row 2. The question asks for the strategy 2, not for the value 1.
- **2026 Q.2 · B.** $70=2\cdot5\cdot7$, and no two of these primes can join in one digit. The digits are 2, 5, 7 with the sum 14.

The keys were worked out directly; check them against the official keys from the GATE sites.
