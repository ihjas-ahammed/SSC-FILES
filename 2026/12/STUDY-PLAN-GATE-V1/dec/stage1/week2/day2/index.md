# Week 2 · Day 2

**Theme** · What a summary keeps

This is the seventh study session and the first half of the fourth scheduling round. Every question reduces an object to a short summary: a line keeps only a side, a projection keeps only the part in a subspace, three averages keep only $a$ and $b$, and a mean, a median and a mode keep only a few facts about five numbers.

## Why these questions are together

- **Calculus & Optimization · 2024 Q.53.** A separating line keeps only the side of each point. Convex hulls show when no line can do this.
- **Linear Algebra · 2024 Q.49.** A projection keeps the part of a vector in $U$ and sends $U^{\perp}$ to zero. That gives $M^2=M$ and $\dim N(M)=3-\dim U$.
- **Machine Learning · 2025 Q.20.** The mean, the variance and the covariance with $Z$ keep $b$, $a^2$ and $a$. Only the covariance keeps the sign of $a$.
- **Database Management & Warehousing · 2026 Q.7.** A mean, a median and a single mode fix a sum, a middle slot and a repeated value. Counting the sorted lists that fit is the answer.

Round 4 skips candidates that were already used under another discipline. Linear Algebra #4 (2024 Q.47) was taught on Week 2, Day 1 as Calculus, so Linear Algebra takes #5. Machine Learning #4 (2025 Q.10) was taught on Week 1, Day 5 as DBMS, so Machine Learning takes #5. Probability & Statistics #4 (2024 Q.58) and #5 (2024 Q.65) were taught as Machine Learning on Week 1, Days 1 and 5, so P&S moves to #6. General Aptitude #4 was used, so GA moves to #5.

**Deferred to Day 3:** AI 2026 Q.13 (uninformed search), GA 2025 Q.1 (word analogy), P&S 2025 Q.4 (Venn regions of $P$, $Q$, $R$), PDSA 2026 Q.50 (closures, outer and inner variables).

## Study checklist and page map

| Reading | Official paper | Textbook concept pages, PDF / printed | Related exercises |
| --- | --- | --- | --- |
| [Lines that split two classes](separating-lines.md) | 2024 Q.53, p. 35 | Boyd & Vandenberghe §§2.1.4, 2.2.1, 2.5.1, pp. 38–39, 42–43, 61–64 / 23–24, 27–28, 46–49. Bishop §4 intro and §4.1.1, pp. 196, 198 / 179, 181 | Boyd Ex. 2.4–2.7, p. 75 / 60, and Ex. 2.21–2.23, p. 78 / 63. The four practice items are original drills. |
| [What a projection keeps](projections.md) | 2024 Q.49, p. 32 | Strang §3.2, pp. 143–147 / 132–136; §3.6, pp. 198–199 / 187–188; §4.2, pp. 217–222 / 206–211. Deisenroth et al. §3.6, pp. 85–86 / 79–80, Def. 3.10, p. 88 / 82 | Strang Problem Set 4.2, pp. 225–228, especially Problems 21–26. Deisenroth et al. Ch. 3 exercises, pp. 102–103. |
| [Finding a and b from three averages](moments.md) | 2025 Q.20, p. 13 | Bishop §1.2.2, pp. 37–38 / 19–20 (Eqs. 1.33–1.41), §1.2.4, p. 42 / 24 (Eq. 1.46). Deisenroth et al. §§6.4.1, 6.4.3–6.4.4, pp. 193–194, 198–200 / 187–188, 192–194 (Eqs. 6.44, 6.46–6.52) | Bishop Ex. 1.5–1.6, pp. 76–77. The four practice items are original drills. |
| [Five numbers from three summaries](centre-measures.md) | 2026 Q.7, p. 4 | Han et al. §2.2.1, pp. 67–69 / 45–47 (Examples 2.6–2.8). Ross, *Probability and Statistics for Engineers*, §2.3.1, pp. 36–37 / 21–22 | Han Ex. 2.2, p. 102 / 80. Ross Ch. 2 Problems, pp. 67–76, especially 10–11 on p. 70 / 55. |

Each reading ends with exactly four practice problems.

## GATE answer key

- **2024 Q.53 · A and D.** In (i) and (iv), one line puts every circle on one side and every square on the other. In (ii), a circle lies inside the hull of the squares. In (iii), the circle segment and the square segment cross, so the two hulls share a point. [Official 2024 key](https://gate2025.iitr.ac.in/doc/download/2024/DAFinalAnswerKey.pdf#page=2)
- **2024 Q.49 · B, C and D.** $\dim N(M)=3-\dim U$, so a 2-dimensional $U$ gives a 1-dimensional nullspace and a 1-dimensional $U$ gives a 2-dimensional one (A is false). A projection satisfies $M^2=M$, and then $M^3=M^2M=M$. [Official 2024 key](https://gate2025.iitr.ac.in/doc/download/2024/DAFinalAnswerKey.pdf#page=2)
- **2025 Q.20 · A.** $E[X]=b=1$. $E[(X-E[X])Z]=\operatorname{cov}[X,Z]=a=-2$. Check: $\operatorname{var}[X]=a^2=4$. [Official 2025 key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1)
- **2026 Q.7 · B.** The sum is $5\times12=60$ and slot 3 holds 18. The single mode 20 must sit above the median, so $x_4=x_5=20$; three copies would need slot 3. Then $x_1+x_2=60-18-40=2$ with $x_1<x_2$, since $x_1=x_2=1$ would tie with 20. Only $(0,2)$ fits, so the one multiset is $\{0,2,18,20,20\}$. [Official 2026 key](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=1)

## Definition image sheets

[Sheet 1](textbook-designs/cues-1.png) · [Sheet 2](textbook-designs/cues-2.png) · [Sheet 3](textbook-designs/cues-3.png) · [Sheet 4](textbook-designs/cues-4.png) · [Sheet 5](textbook-designs/cues-5.png) · [Sheet 6](textbook-designs/cues-6.png)

## Editions

- [Single-column textbook](day2_textbook.pdf)
- [Two-column textbook](day2_textbook_adapt.pdf)
- [Sources and illustration provenance](task.md)
