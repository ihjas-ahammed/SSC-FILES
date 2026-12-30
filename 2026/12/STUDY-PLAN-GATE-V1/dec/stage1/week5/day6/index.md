# Week 5 · Day 6

**Theme** · On both sides.

The median has half of the probability on each side. A model can miss on two sides: it can be off on average, or change too much. "If and only if" is an arrow from each side. Two neighbour numbers stand on both sides of a ten. Each time you look at one side alone first, and then at both together.

## Why these questions are together

- **Probability & Statistics · 2025 Q.19.** $F(3)=\frac12$ on a straight climb. Answer A (Ross §4.10, §5.2 and §5.3).
- **Machine Learning · 2026 Q.37.** A price on the weights: a little more bias, much less variance. Answer D (Bishop §3.1.4 and §3.2).
- **Artificial Intelligence · 2026 Q.38.** "But not otherwise" is the second arrow, and it holds for creative people only. Answer B (Russell and Norvig §7.4).
- **General Aptitude · 2026 Q.9.** Two neighbours with different tens digits. Answer C (Khattar Ch. 1).

The probability reading is the first one about a continuous variable given by its CDF; Day 5 used areas below a density. The machine learning reading continues the price on the weights (2026 Q.55), now with the reason for it. The AI reading continues entailment (2026 Q.24).

**Today's choices.** After Week 5 Day 5 these four courses are at 11 and the other four at 12, so they are taken today ([task_createday.md](../../task_createday.md), "Balance the courses", rule 6). In General Aptitude 2026 Q.5 is left out today, because it is a conditional sentence like the AI question, and 2026 Q.1, because two word pairs were used already.

**Real-question count after Week 5, Day 6:** all eight courses 12, total 96.

## Study checklist and page map

The readings name no book: this table and task.md are the only places with sources.

| Reading | Official paper | Textbook concept pages (PDF pages) |
| --- | --- | --- |
| [The median has half on each side](half-each-side.md) | 2025 Q.19, p. 13 | Ross, *A First Course in Probability*: §4.10, pp. 175–177 (properties of the CDF); §5.2, pp. 194–202 (density, mean); §5.3, pp. 203–206 (uniform variable); p. 239 (median, theoretical exercise) |
| [Accept a small lean to stop the wobble](lean-and-wobble.md) | 2026 Q.37, p. 23 | Bishop, *Pattern Recognition and Machine Learning*: §1.3, p. 50 (validation set); §3.1.4, pp. 162–164 (price on the weights); §3.2, pp. 165–170 (bias and variance) |
| [If and only if goes both ways](both-ways.md) | 2026 Q.38, p. 23 | Russell, Norvig, *Artificial Intelligence*: §7.4, pp. 230–232 (connectives, truth tables); §7.5, pp. 235–237 (equivalent formulas) |
| [Two neighbours and their squares](two-neighbours.md) | 2026 Q.9, p. 6 | Khattar, *Quantitative Aptitude*: Ch. 1, pp. 20–31 (place value, consecutive numbers, unit's digit) |

Each reading has 13 checks and exactly four practice problems, and all of them have a twin: 52 checks, 16 problems, 140 keys with the GATE keys.

## GATE answer key

- **2025 Q.19 · A.** **Median:** $F(3)=\frac12$, and 3 lies on the climb. **Solve:** $\frac{3-t}{4-t}=\frac12$ gives $6-2t=4-t$, so $t=2$. **Check:** the climb goes from 2 to 4, and 3 is its midpoint.
- **2026 Q.37 · D.** **(A)** The price helps against overfitting: the model works well for the **training** data, but poorly for the **test** data. The statement has it the wrong way round: false. **(B)** The price is on the sum of the squares, $\lambda\sum w_j^2$. The $L_1$ norm belongs to the lasso: false. **(C)** A square does not see the sign, so negative weights are not treated in a special way: false. **(D)** Smaller weights move the mean prediction a little away from the truth, but the predictions change less from one training set to the next: true.
- **2026 Q.38 · B.** The sentence speaks about creative people only: for them, success and discipline go together, so it is $C\Rightarrow(S\Leftrightarrow D)$. **(i)** It says that every disciplined person is creative and succeeds. A disciplined person who is not creative ($C=0$, $D=1$) makes it false, but the sentence allows this person: not the same. **(ii)** This is the sentence itself. **(iii)** The part $(D\Rightarrow S)\lor\lnot S$ is true in every row, so the formula only says $C$: not the same.
- **2026 Q.9 · C.** **Limits:** $n^2+(n+1)^2\le999$ gives $n\le21$, and $n\ge10$. **Different tens digits:** $P\ne R$, so the pair crosses a ten: 19 and 20. **Check:** $19^2+20^2=361+400=761$. The last digit must be $P$. With $PQ=19$ and $RS=20$ this is 1, as wanted, and 1, 9, 2, 0, 7, 6 are all different. So $Y=6$.

The keys were worked out directly, and they agree with the official answer keys of 2025 and 2026 (`2026/11/STUDY-PLAN-GATE-V3/keys/`).
