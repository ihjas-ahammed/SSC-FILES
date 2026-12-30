# Week 5 · Day 7

**Theme** · Again and again.

Many rows can point to the same row, but a key value never comes again. Some derivatives come back after two steps. A turn comes back after a full round. And a function can call itself again and again until it reaches the floor. Each time you count how often something may come again.

## Why these questions are together

- **Database Management · 2025 Q.56.** A pointer may repeat and may be null; a primary key may not. Answer B, C (Silberschatz §2.3, §3.1 and §4.11).
- **Calculus & Optimization · 2025 Q.14.** Ten steps, and two steps change nothing. Answer A (Thomas §7.7).
- **Linear Algebra · 2026 Q.21.** 2026 turns, and full rounds do not count. Answer B (Strang §4.4 and §6.1).
- **Programming & Data Structures · 2026 Q.39.** One call, plus all calls inside it. Answer C (Goodrich §4.1, §4.3 and §4.4).

**Today's choices.** After Week 5 Day 6 all eight courses are at 12. These four go to 13, and the other four are first on the next day ([task_createday.md](../../task_createday.md), "Balance the courses").

**Real-question count after Week 5, Day 7:** Database, Calculus, Linear Algebra and Programming 13, the other four courses 12, total 100.

## Study checklist and page map

The readings name no book: this table and task.md are the only places with sources.

| Reading | Official paper | Textbook concept pages (PDF pages / printed pages) |
| --- | --- | --- |
| [A key value never comes twice](never-twice.md) | 2025 Q.56, p. 30 | Silberschatz, Korth, Sudarshan, *Database System Concepts* 4e: §2.3, pp. 48–49 / 35–36 (superkey, candidate key, primary key); §3.1.3, pp. 97–99 / 85–87 (keys of a relation, foreign key); §4.11, pp. 179–181 / 169–171 (`not null`, `unique`, primary key); §6.2, pp. 235–239 / 227–231 (referential integrity, delete rules, null in a foreign key) |
| [Take the derivative again and again](every-step.md) | 2025 Q.14, p. 11 | Thomas, *Calculus*: §7.7, pp. 447–448 / 428–429 (hyperbolic functions and their derivatives); §10.8, pp. 641–643 / 622–624 ($f^{(n)}(a)=n!\,a_n$, power series of $e^x$) |
| [The matrix that only turns](round-and-round.md) | 2026 Q.21, p. 14 | Strang, *Introduction to Linear Algebra* 4e: §4.4, pp. 242–243 / 231–232 (rotation, $Q^T=Q^{-1}$, lengths stay); §6.1, p. 300 / 289 (powers of the rotation by 90°) |
| [Count every call](calls-in-calls.md) | 2026 Q.39, p. 24 | Goodrich, Tamassia, Goldwasser, *Data Structures and Algorithms in Python*: §4.1.1, pp. 172–173 / 150–151 (recursion trace, activation records); §4.3, p. 188 / 166 (calls of the Fibonacci recursion); §4.3.1, p. 190 / 168 (recursive depth); §4.4.2, p. 196 / 174 (binary recursion) |

Each reading has 13 checks and exactly four practice problems, and all of them have a twin: 52 checks, 16 problems, 140 keys with the GATE keys.

## GATE answer key

- **2025 Q.56 · B, C.** **(A)** `aadhaar` in `Customer` is a foreign key only: two customers can have the same value, and it can be null. No key: false. **(B)** Nothing forbids null in `phone`: true. **(C)** It is the primary key of `Person`, so it is a candidate key: true. **(D)** A primary key is never null: false.
- **2025 Q.14 · A.** **Two steps:** $f'(x)=\frac{e^x+e^{-x}}2$ and $f''(x)=f(x)$. **Ten steps:** $f^{(10)}=f$. **At 0:** $f(0)=\frac{1-1}2=0$.
- **2026 Q.21 · B.** **Order:** five turns by $\frac{2\pi}5$ make a full turn, so $M^5=I_2$. **Remainder:** $2026=405\cdot5+1$. **Result:** $M^{2026}=M$.
- **2026 Q.39 · C.** **Rule:** $C(n)=1+C(n-1)+C(n-2)$, and $C(0)=C(-1)=1$. **Table:** $C(1)=3$, $C(2)=5$, $C(3)=9$. **Result:** $C(4)=1+9+5=15$.

The keys were worked out directly, and they agree with the official answer keys of 2025 and 2026 (`2026/11/STUDY-PLAN-GATE-V3/keys/`).
