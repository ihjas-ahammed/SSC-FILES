# Task: Build Day 1 Reading & Practice Files (`dec/stage1/week1/day1/`)

Workspace root: `/home/ihjas/Documents/GitHub/SSC-FILES/CURRENT/STUDY-PLAN-GATE-V1`

Source index: `dec/stage1/week1/day1/index.md`

---

## Objective

Read the listed PDF pages **page by page** for each of the 4 Day 1 questions in `dec/stage1/week1/day1/index.md`, extract the material, repair PDF text/OCR extraction artifacts (broken equations, split lines, garbled mathematical symbols like `ƒ`, `Ú`, `…`, subscripts/superscripts, fractions), and write 4 clean self-contained reading markdown files inside `dec/stage1/week1/day1/`:

1. `dec/stage1/week1/day1/thomas_calculus_ch1_2025_q7.md`
2. `dec/stage1/week1/day1/introduction_to_linear_algebra_ch1_2025_q22.md`
3. `dec/stage1/week1/day1/data_mining_concepts_and_techniques_ch2_2024_q34.md`
4. `dec/stage1/week1/day1/pattern_recognition_and_machine_learning_ch1_2024_q58.md`

### Filtering & Formatting Rules
* **Include:**
  * The exact GATE DA PYQ statement (`PYQ/DA2024.pdf` or `PYQ/DA2025.pdf`).
  * Only the concept explanations, definitions, theorems, formulas, and worked examples on those pages needed to solve and deeply understand that question.
  * Relevant supporting sections and examples, including those found in the post-draft review. Integrate them under topic headings before their first use.
  * Only the **relevant practice questions** from the matching Problem Set / Exercises pages that test the target concept(s).
* **Remove:**
  * Unrelated sections or side topics appearing on the same PDF page (e.g., trig/exponential/even-odd/piecewise examples if not relevant to monotonicity in `Thomas 1.1`, or unrelated attribute-type/mode-median-only theory unless needed as contrast).
  * Irrelevant practice exercises from the problem set pages.
  * Headers, footers, page-break artifacts, and broken equation formatting (convert all math cleanly into LaTeX `$...$` / `$$...$$`).
* This markdown output is the **direct study material to read**, so accuracy of equations, signs, intervals, and examples matters.

---

## Exact Source Files & PDF Page Ranges to Read (1-Indexed PDF Pages)

### 1. `thomas_calculus_ch1_2025_q7.md` *(GATE DA 2025 Q.7)*
* **PYQ Source:** `PYQ/DA2025.pdf` (`PDF p. 6` — Q.7)
* **Primary Textbook:** `books/calculus_and_optimization/Thomas Calculus (Joel R. Hass, Christopher D. Heil etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf`
  * **1.1.2 Graphs of Functions:** `PDF p. 22` *(Book p. 3)*
  * **1.1.6 Increasing and Decreasing Functions:** `PDF pp. 24–25` *(Book pp. 5–6)*
  * **Exercises 1.1:** `PDF pp. 30–32` *(Book pp. 11–13; target Exercises 37–46 on `PDF p. 31` / Book p. 12 and any relevant function-graph reading problems)*
* **Background reading:** See the added source pages in [the Day 1 index](index.md#background-reading-added-after-the-first-build).

---

### 2. `introduction_to_linear_algebra_ch1_2025_q22.md` *(GATE DA 2025 Q.22)*
* **PYQ Source:** `PYQ/DA2025.pdf` (`PDF p. 14` — Q.22)
* **Primary Textbook:** `books/linear_algebra/Introduction to Linear Algebra, 4th edition (Gilbert Strang) (z-library.sk, 1lib.sk, z-lib.sk).pdf`
  * **1.2.1 Dot Products & 1.2.2 Lengths and Unit Vectors:** `PDF pp. 22–24` *(Book pp. 11–13; read sequentially — also inspect `pp. 25–29` only if worked examples continue directly on dot product/length positivity)*
  * **Problem Set 1.2:** `PDF pp. 30–32` *(Book pp. 19–21; keep only dot-product, length-squared, and inner-product sign/inequality problems)*
* **Background reading:** See the added source pages in [the Day 1 index](index.md#background-reading-added-after-the-first-build).

---

### 3. `data_mining_concepts_and_techniques_ch2_2024_q34.md` *(GATE DA 2024 Q.34)*
* **PYQ Source:** `PYQ/DA2024.pdf` (`PDF p. 21` — Q.34)
* **Primary Textbook:** `books/database_management_and_warehousing/Data Mining (Jiawei Han etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf`
  * **2.2.1 Measuring the Central Tendency: Mean, Median, and Mode:** `PDF pp. 67–69` *(Book pp. 45–47; focus on arithmetic mean and extreme-value impact)*
  * **2.6 Exercises:** `PDF pp. 101–103` *(Book pp. 79–81; focus on Exercise 2.2 on `PDF p. 102` and any mean-related questions)*
* **Dependencies to Extract & Merge:**
  * *Ross (Prob & Stats for Engineers):* `books/probability_and_statistics/Introduction to Probability and Statistics for Engineers and Scientists, Sixth Edition (Sheldon M. Ross) (z-library.sk, 1lib.sk, z-lib.sk).pdf`
    * **2.3.1 Sample mean, sample median, and sample mode:** `PDF pp. 34–38` *(Book pp. 19–23; mean formulas/properties only)*
    * **Chapter 2 Problems:** `PDF pp. 67–76` *(Book pp. 52–61; keep only sample-mean problems)*
  * *Bishop (PRML):* `books/machine_learning/Pattern Recognition and Machine Learning (Christopher M. Bishop) (z-library.sk, 1lib.sk, z-lib.sk)(1).pdf`
    * **2.3.5 Sequential estimation:** `PDF pp. 112–114` *(Book pp. 94–96; especially Eq. (2.126) sequential mean update)*
    * **Chapter 2 Exercises:** `PDF pp. 145–154` *(Book pp. 127–136; keep only sequential-estimation / sample-mean exercises)*

---

### 4. `pattern_recognition_and_machine_learning_ch1_2024_q58.md` *(GATE DA 2024 Q.58)*
* **PYQ Source:** `PYQ/DA2024.pdf` (`PDF p. 38` — Q.58)
* **Primary Textbook:** `books/machine_learning/Pattern Recognition and Machine Learning (Christopher M. Bishop) (z-library.sk, 1lib.sk, z-lib.sk)(1).pdf`
  * **1.2.3 Bayesian probabilities** *(and recap of sum/product rules in 1.2 if needed)*: `PDF pp. 39–41` *(Book pp. 21–23; check `pp. 30–38` only if sum/product rule formulas are referenced)*
  * **Chapter 1 Exercises:** `PDF pp. 76–84` *(Book pp. 58–66; keep only discrete probability / Bayes' theorem / sum-and-product-rule exercises)*
* **Dependencies to Extract & Merge:**
  * *John A. Rice (Math Stats):* `books/probability_and_statistics/Mathematical Statistics and Data Analysis 3ed (Duxbury Advanced) (John A. Rice) (z-library.sk, 1lib.sk, z-lib.sk).pdf`
    * **1.5.2 Law of Total Probability & Bayes' Rule:** `PDF pp. 35–39` *(Book pp. 18–22)*
    * **1.8 Problems:** `PDF pp. 43–51` *(Book pp. 26–34; keep only Total Probability & Bayes' Rule problems)*
