# Week 1 — Day 5

**Theme** · Events, conditions, and weighted summaries

**Selected set** · Four disciplines from the third round, chosen after reading the eight eligible exam questions.

## Why these questions are together

- **Probability & Statistics · 2024 Q.12** asks whether two count conditions can describe the same outcome.
- **Machine Learning · 2024 Q.65** uses the probability of an intersection to compute the covariance of two indicators.
- **Database Management & Warehousing · 2025 Q.10** weights each observation value by the frequency of its group. This is the data-table counterpart of weighting by probability when computing an expectation.
- **General Aptitude · 2024 Q.54** uses logical conditions to divide a domain into a rule group and an exception group. It follows the propositional logic reading from Day 4.

Probability, covariance, and grouped means all start by identifying the relevant outcomes or observations. The logic item makes the conditions defining those groups explicit. General Aptitude advances to rank 4 because Day 2 used its rank-2 question, 2024 Q.3, under Probability & Statistics and Day 4 used its rank-3 question, 2024 Q.29. [Day 2 index](../day2/index.md) · [Day 4 index](../day4/index.md)

The other four disciplines form the complement for this round. AI 2025 Q.44 traces a priority queue in A* search. Calculus 2024 Q.47 and Linear Algebra 2024 Q.48 concern vector subspaces and systems of linear equations. Programming 2026 Q.16 traces a mutable default argument across calls. Those problems depend on search, linear structure, or execution state.

## Study checklist and page map

| Discipline | Exam page | Concepts and prerequisites | Practice pages and selected items |
| --- | --- | --- | --- |
| Probability & Statistics | 2024 Q.12, PDF p. 9 | Rice §§1.2–1.3, PDF pp. 19–23 (printed pp. 2–6), sample spaces, set operations and the probability of an empty event. §1.6, PDF p. 40 (printed p. 23), independence. | Rice §1.8 Problems, PDF pp. 43–51 (printed pp. 26–34). The first drill adapts Problem 2 on p. 44. The count and independence drills are original. |
| Machine Learning | 2024 Q.65, PDF p. 41 | Bishop §§1.2 and 1.2.2, PDF pp. 30–32, 37–38 (printed pp. 12–14, 19–20). Discrete expectation, Eq. (1.33), and covariance, Eq. (1.41). Rice §§1.2–1.3, PDF pp. 19–23 (printed pp. 2–6), supplies equally likely outcomes and intersections. | Bishop Ch. 1 Exercises, PDF pp. 76–84 (printed pp. 58–66), especially 1.5–1.6 on pp. 76–77. Rice §1.8 Problem 1 on p. 43 supports the outcome-table method. The indicator drills are original. |
| Database Management & Warehousing | 2025 Q.10, PDF p. 9 | Han et al. §§2.2.1 and 2.2.3, PDF pp. 67–69, 73–78 (printed pp. 45–47, 51–56), weighted mean and frequency plots. Ross §§2.2.1 and 2.3.1, PDF pp. 27–28, 34–38 (printed pp. 12–13, 19–23), frequency tables, affine rescaling and the orchestra example on p. 36. | Han et al. §2.6, PDF pp. 101–103 (printed pp. 79–81), especially Exercise 2.2(a). Ross Ch. 2 Problems, PDF pp. 67–76 (printed pp. 52–61). The first drill adapts Problem 5 on p. 67. |
| General Aptitude | 2024 Q.54, PDF p. 36 | Rosen and Grossman §§1.1–1.2, PDF pp. 12–13, 17–18 (printed pp. 3–4, 8–9), conditionals, contrapositives and translation. §1.4, PDF pp. 26–32 (printed pp. 17–23), predicates, domains, quantifiers and scope. | Rosen and Grossman §1.2 Exercises 1 and 3 on PDF p. 17 and §1.4 Exercises 7, 21 and 33 on PDF pp. 26, 28–29. The paired-exception exercise is original. |

The supplied Rosen volume is Grossman’s student solutions guide. [Exact source paths, extraction ranges, and figure provenance](task.md)

## Question-by-question study guide

### 1. Probability & Statistics · GATE DA 2024 Q.12

**A, $0$.** Two heads and two tails would require at least four tosses. No outcome of three tosses can belong to both events. [Read Events that can occur together](mathematical_statistics_and_data_analysis_ch1_2024_q12.md)

### 2. Machine Learning · GATE DA 2024 Q.65

**$1/16=0.0625$.** The means are $1/4$ and $3/4$. Their product indicator is one on the both-heads outcome alone, so its expectation is $1/4$. The resulting covariance is $1/4-(1/4)(3/4)$. The official accepted range is **0.062–0.063**. [Read Indicators and covariance](pattern_recognition_and_machine_learning_ch1_2024_q65.md)

### 3. Database Management & Warehousing · GATE DA 2025 Q.10

**A, ₹6,100.** The chart gives a total of $5(20)+6(40)+7(30)+8(10)=630$ patients across 100 shifts. The average earnings are $1000(6.3-0.2)$. [Read From frequencies to an average](data_mining_concepts_and_techniques_ch2_2025_q10.md)

### 4. General Aptitude · GATE DA 2024 Q.54

**A and C.** The accepted options encode the reading in which rugby balls are non-round. Sentence 3 provides that condition. Sentences 1 and 2 are contrapositives of each other and provide the complementary rule. Sentence 4 is the contrapositive of sentence 3, so choice D repeats the exception condition. If “except” merely exempted rugby balls from the main rule, the assertion would leave their shape unspecified. [Read Quantifiers, implications, and exceptions](discrete_mathematics_and_its_applications_ch1_2024_q54.md)

[GATE 2024 final answer key](https://gate2024.iisc.ac.in/wp-content/uploads/2024/DAFinalAnswerKey.pdf) · [GATE 2025 DA answer key](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1)

## Definition image sheets

The 24 visual cues are placed beside their definitions in both editions. [Sheet 1](assets/term-cues/sheet-01.png) · [Sheet 2](assets/term-cues/sheet-02.png) · [Sheet 3](assets/term-cues/sheet-03.png)

## Textbook editions

- [Single-column PDF](day5_textbook.pdf)
- [Two-column PDF](day5_textbook_adapt.pdf)
- [Cover](textbook-designs/cover.jpg) · [Single-column design](textbook-designs/interior-single.png) · [Two-column design](textbook-designs/interior-two-column.png) · [Teaching figure sheet](textbook-designs/figure-sheet.png)

[Continue to Week 2, Day 1](../../week2/day1/index.md)
