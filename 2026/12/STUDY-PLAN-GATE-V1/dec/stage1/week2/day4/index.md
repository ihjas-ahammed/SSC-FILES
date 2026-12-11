# Week 2 · Day 4

**Theme** · Rewrite it until the answer shows

This is the ninth study session and the first half of the fifth scheduling round. In every question the given form hides the answer, and one equal rewrite shows it: a conjugate turns $\infty-\infty$ into a quotient, the all-ones vector turns $B$ into a number times $\mathbf 1$, a truth table turns symbols into columns, and Bayes' theorem turns $P(\text{white}\mid\text{box})$ into $P(\text{box}\mid\text{white})$.

## Why these questions are together

- **Calculus & Optimization · 2025 Q.32.** $\sqrt{t^{2}+t}-t$ has the indeterminate form $\infty-\infty$. Multiplying by the conjugate rewrites it as $\dfrac{1}{\sqrt{1+1/t}+1}$, and then the limit laws apply.
- **Linear Algebra · 2025 Q.13.** "Each row sums to 1" is the rewrite $A\mathbf 1=\mathbf 1$. Then $B\mathbf 1=(1-2+1)\mathbf 1=0$, so $B$ has a nonzero vector in its nullspace.
- **General Aptitude · 2025 Q.15.** Two formulas are logically equivalent when their truth-table columns agree in every row. The table of equivalences rewrites a conditional as an or.
- **Machine Learning · 2025 Q.31.** The boxes give $P(\text{white}\mid\text{box})$. The law of total probability and Bayes' theorem rewrite this as $P(\text{box}\mid\text{white})$.

The four questions all sit at chapter depth 1–3 and need no code. Each is a short chain of exact equal steps, so they share one way of reading: write the given thing in a second, equal form that the known rules can finish.

**Round 5 candidates and choices.** The next eligible entry in each discipline was checked against every earlier index. AI #5 (2024 Q.25), Calculus #5 (2025 Q.32), DBMS #5 (2026 Q.36), LA #6 (2025 Q.13), ML #6 (2025 Q.31) and PDSA #5 (2024 Q.39) are unscheduled. Linear Algebra #4 (2024 Q.47) was taught on Week 2, Day 1 as Calculus and #5 (2024 Q.49) on Week 2, Day 2, so LA takes #6. Machine Learning #4 (2025 Q.10) was taught on Week 1, Day 5 as DBMS and #5 (2025 Q.20) on Week 2, Day 2, so ML takes #6. General Aptitude #2 (2024 Q.3) was taught on Week 1, Day 2 as Probability & Statistics, and #1, #3, #4 and #5 are used, so GA takes #6 (2025 Q.15). Probability & Statistics #4 (2024 Q.58) and #5 (2024 Q.65) were taught as ML on Week 1, and #6 (2025 Q.4) on Week 2, Day 3; its #7 is 2025 Q.31, the same question that ML takes today, so P&S must take #8 (2025 Q.35) on Day 5.

**Deferred to Day 5:** AI 2024 Q.25 (alpha and beta in alpha-beta pruning), DBMS 2026 Q.36 (first merge under Manhattan distance), P&S 2025 Q.35 (Bayes classifier error, the next unscheduled P&S entry), PDSA 2024 Q.39 (trace of `computeS`). Those four share "keep the best so far / compare and choose", so they make an honest second half.

## Study checklist and page map

| Reading | Official paper | Textbook concept pages, PDF / printed | Related exercises |
| --- | --- | --- | --- |
| [Rewrite the difference, then let t grow](root-limits.md) | 2025 Q.32, p. 17 | Thomas, *Calculus*, §2.2, pp. 64–70 / 45–51 (informal limit, Example 1 table, Theorem 1 limit laws, Example 7 cancel a common factor, Examples 8–9 the calculator trap and the conjugate). §2.6, pp. 103–105 / 84–86 (limits at $\pm\infty$, Theorem 12, Example 3 divide by the highest power, horizontal asymptotes) | Thomas Exercises 2.6, "Finding Limits of Differences When $x\to\pm\infty$", Exercises 84–90, p. 114 / 95. Practice 1–3 are Exercises 84, 88 and 89. Practice 4 is original. |
| [Test the all-ones vector](all-ones.md) | 2025 Q.13, p. 10 | Strang, *Introduction to Linear Algebra* 4e, §2.1 Problem Set (row way of $Ax$, all-ones vectors), p. 54 / 43; §2.4, pp. 78–80 / 67–69 (matrix products, associative law, powers); §2.5 Worked Example 2.5 A, p. 98 / 87 (rows that add to zero give $x=(1,1,1)$, no inverse); §3.2, pp. 143–145 / 132–134 (nullspace, special solutions); §3.4, pp. 168–170 / 157–159 (complete solution $x_p+x_n$) | Strang Problem Set 2.1, Problem 31 (magic matrix times $(1,1,1)$), p. 54 / 43, is Practice 1. Practice 2 follows Worked Example 2.5 A. Practices 3 and 4 are original. |
| [Same truth value in every row](equivalence.md) | 2025 Q.15, p. 11 | Rosen and Grossman, *Student's Solutions Guide* to Rosen 7e, §1.1, pp. 10–13 / 1–4 (propositions, negation, conjunction, inclusive or, the false case of a conditional, "only if", converse, contrapositive, inverse, $2^{n}$ rows); §1.3, pp. 20–22 / 11–13 (equivalence by identical columns, De Morgan's laws in English, chains of equivalences with Table 7, $\neg(p\to q)\equiv p\wedge\neg q$ on p. 37 / 28) | §1.3 Exercise 7 (Practice 1) and Exercise 13 (Practice 2), pp. 21–22 / 12–13. §1.1 Exercise 27 (Practice 3), p. 13 / 4. Practice 4 is an original drill in the exam format with different statements. |
| [Reason back from the ball to the box](bayes-boxes.md) | 2025 Q.31, p. 17 | Bishop, *Pattern Recognition and Machine Learning*, §1.2, pp. 30–35 / 12–17 (fruit-box example, joint and conditional probability, sum and product rules, Bayes' theorem, prior and posterior). Rice, *Mathematical Statistics and Data Analysis* 3e, §1.5, pp. 33–39 / 16–22 (conditional probability, multiplication law, law of total probability, Bayes' rule, the polygraph example) | Bishop Exercise 1.3, p. 76 / 58 (Practice 1). Rice §1.8 Problems 46, 59 and 61, pp. 47–49 / 30–32 (Practice 2, 3 and 4). |

Each reading ends with exactly four practice problems. Before them, a **Check answers** block answers the numbered check questions (Calculus 19, Linear Algebra 23, General Aptitude 22, Machine Learning 30). The checks use their own setups and data; none of them uses the exam data or names the exam question.

## GATE answer key

- **2025 Q.32 · 0.5.** $\sqrt{t^{2}+t}-t=\dfrac{t}{\sqrt{t^{2}+t}+t}=\dfrac{1}{\sqrt{1+1/t}+1}\to\dfrac12$ for $t>0$. [Official 2025 key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1)
- **2025 Q.13 · C.** Row sums of 1 mean $A\mathbf 1=\mathbf 1$, so $A^{2}\mathbf 1=A^{3}\mathbf 1=\mathbf 1$ and $B\mathbf 1=\mathbf 1-2\mathbf 1+\mathbf 1=0$. The nonzero vector $\mathbf 1$ is in $N(B)$, so every $c\mathbf 1$ solves $Bx=0$. ($Bx=0$ always has $x=0$, so A is false; a nonzero solution rules out B and D.) [Official 2025 key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1)
- **2025 Q.15 · A.** $p\rightarrow q$ and $\neg p\vee q$ are both false only in the row $p=\text{T}$, $q=\text{F}$. $S_2$ is true only in the row (F, T), and $S_4$ is false only in the row (T, T), so B, C and D fail. [Official 2025 key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1)
- **2025 Q.31 · 0.25.** $P(W)=\tfrac12\cdot\tfrac13+\tfrac16\cdot\tfrac23+\tfrac13\cdot\tfrac12=\tfrac16+\tfrac19+\tfrac16=\tfrac49$. $P(\text{Box-2}\mid W)=\dfrac{1/9}{4/9}=\tfrac14=0.25$. [Official 2025 key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1)

## Definition image sheets

[Sheet 1](textbook-designs/cues-1.png) · [Sheet 2](textbook-designs/cues-2.png) · [Sheet 3](textbook-designs/cues-3.png) · [Sheet 4](textbook-designs/cues-4.png) · [Sheet 5](textbook-designs/cues-5.png) · [Sheet 6](textbook-designs/cues-6.png) · [Sheet 7](textbook-designs/cues-7.png)

## Editions

- [Single-column textbook](day4_textbook.pdf)
- [Two-column textbook](day4_textbook_adapt.pdf)
- [Sources and illustration provenance](task.md)
