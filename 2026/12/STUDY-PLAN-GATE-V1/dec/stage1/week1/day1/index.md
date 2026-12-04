# Week 1 — Day 1 (`dec/stage1/week1/day1/index.md`)

**Theme:** *Foundational Quantitative & Data-Science Reasoning (`Ch. 1–2`)*

**Selected Set:** **4 first questions** from **4 closely related disciplines** — chosen after inspecting all 8 domain `#1` entries in `dec/stage1.md` and `PYQ/DA2024.pdf` / `PYQ/DA2025.pdf`.

---

## Why These 4 Questions Were Selected Together

Comparing the `#1` entry across all 8 disciplines:
* **Selected 4 (Tight Quantitative / Mathematical & Statistical Ch. 1–2 Quartet):**
  1. **Calculus & Optimization** — **GATE DA 2025 Q.7** *(Thomas' Calculus Ch. 1)*: Unimodal monotonicity order inequality ($a_1 < 50 < a_2$).
  2. **Linear Algebra** — **GATE DA 2025 Q.22** *(Gilbert Strang Ch. 1)*: Strict score increase $f(x_n; w_{\text{new}}, b_{\text{new}}) > f(x_n; w_{\text{old}}, b_{\text{old}})$ via dot product & $\|x_n\|^2 \ge 0$ in a linear classifier.
  3. **Database Management & Warehousing** — **GATE DA 2024 Q.34** *(Han & Kamber Ch. 2 + Ross / Bishop PRML Ch. 2)*: Sequential/arithmetic sample-mean update when adding a new observation.
  4. **Machine Learning** — **GATE DA 2024 Q.58** *(Bishop PRML Ch. 1 + Rice Ch. 1)*: Bayesian posterior inversion $P(T \mid S)$ via Sum Rule & Bayes' Theorem.
* **Why these 4 form a cohesive Day 1 block:** All 4 lie strictly in **Chapter 1–2** foundations, require zero code syntax (`Programming Q.23`), zero English vocabulary matching (`General Aptitude Q.1`), zero multi-step combinatorial enumeration (`Prob & Stats Q.3`), and directly cross-reinforce core Data Science math (monotonicity, linear dot-product classifiers, sample-mean updates, and Bayes' rule — with `Q.34` and `Q.58` both referencing *Bishop PRML* and *Prob & Stats*).

---

## Day 1 Study Checklist & Page Map

*(All `PDF pp.` match `books/*/index_*.md`; `Book pp.` are the printed page numbers on those PDF pages.)*

| # | Discipline | GATE PYQ | Primary Source (Book & Ch.) | Concept Pages to Study | Practice / Problem Set Pages |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | Calculus & Optimization | **2025 Q.7** | *Thomas' Calculus* — Ch. 1 | `PDF pp. 22, 24–25` *(Book pp. 3, 5–6)* | **Exercises 1.1** — `PDF pp. 30–32` *(Book pp. 11–13; esp. #37–46 on p. 31)* |
| 2 | Linear Algebra | **2025 Q.22** | *Gilbert Strang* — Ch. 1 | `PDF pp. 22–24` *(Book pp. 11–13)* | **Problem Set 1.2** — `PDF pp. 30–32` *(Book pp. 19–21; 32 questions)* |
| 3 | DBMS & Warehousing | **2024 Q.34** | *Han & Kamber* — Ch. 2 *(+ Ross Eng Ch. 2, PRML Ch. 2)* | `PDF pp. 67–69` *(Book pp. 45–47)* + deps below | **2.6 Exercises** — `PDF pp. 101–103` *(Book pp. 79–81; #2.2 on p. 102)* |
| 4 | Machine Learning | **2024 Q.58** | *Bishop (PRML)* — Ch. 1 *(+ Rice Ch. 1)* | `PDF pp. 39–41` *(Book pp. 21–23)* + dep below | **Chapter 1 Exercises** — `PDF pp. 76–84` *(Book pp. 58–66; 41 questions)* |

---

## Question-by-Question Study Guide

### 1. GATE DA 2025 – Q.7 *(Calculus & Optimization)*
* **Problem:** Weight as a function of age is identical for two brothers ($a_1 < a_2$), monotonically increasing until age 50 and monotonically decreasing after 50. Determine the true relation when they attain the same weight *(Answer: $a_1 < 50 < a_2$)*.
* **Primary Source Pages to Study (*Thomas' Calculus — Chapter 1: Functions*):**
  * **1.1.2 Graphs of Functions** — `PDF p. 22` *(Book p. 3)*: Cartesian graph interpretation $(x, f(x))$ and single-valued height behavior.
  * **1.1.6 Increasing and Decreasing Functions** — `PDF pp. 24–25` *(Book pp. 5–6)*: Definition of strictly increasing vs. strictly decreasing functions on an interval $I$ ($x_1 < x_2 \implies f(x_1) < f(x_2)$ or $f(x_1) > f(x_2)$), forcing distinct equal-value inputs $a_1 < a_2$ to straddle the peak at $50$.
* **Problem Set Pages:**
  * **Exercises 1.1** — `PDF pp. 30–32` *(Book pp. 11–13, 76 questions)*; focus on **Exercises 37–46 ("Increasing and Decreasing Functions")** on `PDF p. 31` *(Book p. 12)*.
* **Background reading:** Thomas §1.1 and Appendix A.1 cover the notation and graph vocabulary. See the source table below.

---

### 2. GATE DA 2025 – Q.22 *(Linear Algebra)*
* **Problem:** For linear classifier $f(x; w, b) = w^\top x + b$, update rule $w_{\text{new}} = w_{\text{old}} + y_n x_n$, $b_{\text{new}} = b_{\text{old}} + y_n$ on a misclassified sample $(x_n, +1)$ with $f(x_n; w_{\text{old}}, b_{\text{old}}) < 0$: compare $f(x_n; w_{\text{new}}, b_{\text{new}})$ vs. $f(x_n; w_{\text{old}}, b_{\text{old}})$ *(Answer: strictly greater)*.
* **Primary Source Pages to Study (*Gilbert Strang — Introduction to Linear Algebra, Chapter 1: Introduction to Vectors*):**
  * **1.2.1 Dot Products** — `PDF p. 22` *(Book p. 11)*: Inner/dot product computation $v \cdot w = \sum v_i w_i$ and linearity $(w_{\text{old}} + x_n)^\top x_n = w_{\text{old}}^\top x_n + x_n^\top x_n$.
  * **1.2.2 Lengths and Unit Vectors** — `PDF pp. 23–24` *(Book pp. 12–13)*: Self dot product $v \cdot v = \|v\|^2 \ge 0$, proving $f(x_n; w_{\text{new}}, b_{\text{new}}) - f(x_n; w_{\text{old}}, b_{\text{old}}) = \|x_n\|^2 + 1 \ge 1 > 0$.
* **Problem Set Pages:**
  * **Problem Set 1.2** — `PDF pp. 30–32` *(Book pp. 19–21, 32 questions)*; start with dot-product and length computations `#1–6` on `PDF p. 30` *(Book p. 19)*.
* **Background reading:** Strang introduces vectors and Bishop supplies the classifier and update terminology. See the source table below.

---

### 3. GATE DA 2024 – Q.34 *(Database Management & Warehousing)*
* **Problem:** The sample average of $50$ data points is $40$. Find the updated sample average after including a new data point with value $142$ *(Answer: $(50 \times 40 + 142)/51 = 42$)*.
* **Primary Source Pages to Study (*Han & Kamber — Data Mining: Concepts and Techniques, Chapter 2: Getting to Know Your Data*):**
  * **2.2.1 Measuring the Central Tendency: Mean, Median, and Mode** — `PDF pp. 67–69` *(Book pp. 45–47)*: Arithmetic sample mean $\bar{x} = \frac{1}{N}\sum_{i=1}^N x_i$, sum recovery $\sum x_i = N \bar{x}$, and mean sensitivity to extreme values ($142$).
  * **Problem Set:** **2.6 Exercises** — `PDF pp. 101–103` *(Book pp. 79–81, 8 questions)*; see **Exercise 2.2** on `PDF p. 102` *(Book p. 80)* for central-tendency computation.
* **Dependency Source Pages to Study:**
  * *Sheldon M. Ross (Prob & Stats for Engineers) — Ch. 2:* **2.3.1 Sample mean, sample median, and sample mode** — `PDF pp. 34–38` *(Book pp. 19–23)*: Algebraic sample mean definition & cumulative sum updates; **Chapter 2 Problems** — `PDF pp. 67–76` *(Book pp. 52–61, 40 questions)*.
  * *Christopher Bishop (PRML) — Ch. 2:* **2.3.5 Sequential estimation** — `PDF pp. 112–114` *(Book pp. 94–96)*: Direct online mean update **Eq. (2.126)** on `PDF p. 113` *(Book p. 95)*: $\mu_{\text{ML}}^{(N)} = \mu_{\text{ML}}^{(N-1)} + \frac{1}{N}(x_N - \mu_{\text{ML}}^{(N-1)}) = 40 + \frac{142-40}{51} = 42$; **Chapter 2 Exercises** — `PDF pp. 145–154` *(Book pp. 127–136, 61 questions)*.

---

### 4. GATE DA 2024 – Q.58 *(Machine Learning)*
* **Problem:** Given $P(T^c) = 0.6$, $P(S \mid T) = 0.3$, and $P(S \mid T^c) = 0.6$, compute $P(T \mid S)$ *(Answer: $\frac{0.4 \times 0.3}{0.4 \times 0.3 + 0.6 \times 0.6} = 0.25$)*.
* **Primary Source Pages to Study (*Christopher Bishop — PRML, Chapter 1: Introduction*):**
  * **1.2.3 Bayesian probabilities** — `PDF pp. 39–41` *(Book pp. 21–23)*: Sum rule, product rule, and Bayes' theorem phrasing posterior $\propto$ likelihood $\times$ prior.
  * **Problem Set:** **Chapter 1 Exercises** — `PDF pp. 76–84` *(Book pp. 58–66, 41 questions)*.
* **Dependency Source Pages to Study:**
  * *John A. Rice (Math Stats) — Ch. 1:* **1.5.2 Law of Total Probability & Bayes' Rule** — `PDF pp. 35–39` *(Book pp. 18–22)*: Formal partition denominator $P(S) = P(S \mid T)P(T) + P(S \mid T^c)P(T^c)$ and **Example C** (`PDF p. 35`); **1.8 Problems** — `PDF pp. 43–51` *(Book pp. 26–34, 80 questions)*.

## Background reading added after the first build

| Question | Foundation | Source pages |
| --- | --- | --- |
| Calculus | Input, output, domain, range, interval notation, and absolute value | Thomas, §1.1, PDF pp. 20–24 (printed pp. 1–5), and Appendix A.1, PDF pp. 1070–1072. |
| Linear algebra | Real vector coordinates, transpose, class labels, score, bias, decision boundary, and the two-class update | Strang, §§1.1–1.2, PDF pp. 13–14, 22–27 (printed pp. 2–3, 11–16). Bishop, Chapter 4 introduction and §4.1.7, PDF pp. 196–197, 209–210 (printed pp. 179–180, 192–193). The sign convention at zero follows the exam. |
| Data mining | Median, mode, skew, Gaussian parameters, likelihood, and the sample mean as a maximum-likelihood estimate | Han, §2.2.1, PDF pp. 68–69 (printed 46–47). Bishop, §1.2.4 and §§2.3.4–2.3.5, PDF pp. 42–45, 111–113 (printed pp. 24–27, 93–95). |
| Machine learning | Sample space, events, set operations, complements, conditioning, and marginal versus joint probability | Rice, §§1.2 and 1.5.1, PDF pp. 19–20, 33–34 (printed pp. 2–3, 16–17). Bishop, §1.2, PDF pp. 30–32 (printed pp. 12–14). |
