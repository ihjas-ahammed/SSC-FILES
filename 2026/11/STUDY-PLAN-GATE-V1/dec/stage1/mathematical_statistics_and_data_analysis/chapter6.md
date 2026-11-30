### Questions Covered Solely by [Mathematical Statistics and Data Analysis (3rd Edition) – Chapter 6: Distributions Derived from the Normal Distribution]
*(Using existing dependencies: John A. Rice (Math Stats) – Chapters 1–5 + Chapters 1–6 across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** **Q.36**
* **2026:** **Q.28**, **Q.53**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.36
*(Compute Var(Y) = 2 for Y = Z^2 where Z = (X - mu)/sigma ~ N(0, 1) (Chi-square with 1 df).)*

* **6.2.1 Chi-Square, Student's t, and F Distributions** *(Identifies Y = Z^2 as a Chi-square random variable with 1 degree of freedom whose variance is 2*1 = 2.)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 6)* No external textbook dependencies required.

#### 2. GATE DA 2026 – Q.28
*(Compare symmetry and tail probabilities (CDFs G vs H) of Standard Normal N(0,1) and Student's t1 (Cauchy) distributions.)*

* **6.2.1 Chi-Square, Student's t, and F Distributions** *(Compares Student's t_1 distribution (Cauchy) vs. Standard Normal N(0, 1): symmetry at 0 and heavier tails.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 2)* **2.3.7 Student’s t-distribution** *(Identifies t_1 as Cauchy with heavier tails than Gaussian.)*

#### 3. GATE DA 2026 – Q.53
*(Evaluate Chi-square and Exponential sampling distributions for sums/sample variance of n i.i.d. N(0, 1) variables.)*

* **6.2.1 Chi-Square, Student's t, and F Distributions** *(Identifies sum X_i^2 ~ Chi-square(n), X_1^2 + X_n^2 ~ Chi-square(2) = Exp(mean=2), and (sqrt(n) X_bar)^2 ~ Chi-square(1) (disproving Chi-square(2)).)*
* **6.3.1 Joint Distribution of Sample Mean & Sample Variance (Theorem A)** *(Applies Theorem A and Cochran-style normal sampling distribution result: sum_{i=1}^n (X_i - X_bar)^2 ~ Chi-square(n - 1).)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 6)* No external textbook dependencies required.
