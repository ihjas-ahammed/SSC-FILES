### Questions Covered Solely by [Introduction to Probability and Statistics for Engineers and Scientists (6th Edition) – Chapter 6: Distributions of sampling statistics]
*(Using existing dependencies: Sheldon M. Ross (Prob & Stats for Engineers) – Chapters 1–5 + Chapters 1–6 across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** **Q.40**
* **2026:** **Q.45**, **Q.53**, **Q.62**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.40
*(Approximate P(60 <= Y <= 90) for sum Y of 300 i.i.d. Bernoulli(0.25) random variables using the Central Limit Theorem.)*

* **6.3.1 Approximate distribution of the sample mean** *(Applies Central Limit Theorem to Binomial sum Y = sum_{i=1}^{300} X_i (mean 75, std dev 7.5): P(60 <= Y <= 90) = Phi(2) - Phi(-2).)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 5)* **5.1 The Bernoulli and binomial random variables** *(Supplies Bernoulli(0.25) mean and variance.)*

#### 2. GATE DA 2026 – Q.45
*(Evaluate L = lim_{n->infty} sum_{k=0}^n e^{-n} n^k / k! = 0.5 via Central Limit Theorem on Poisson sums.)*

* **6.3.1 Approximate distribution of the sample mean** *(Rewrites sum_{k=0}^n e^{-n} n^k / k! as P(Poisson(n) <= n), which equals P(sum_{i=1}^n X_i <= n) for i.i.d. Poisson(1) and converges by CLT to Phi(0) = 0.5.)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 5)* **5.2 The Poisson random variable** *(Uses Poisson(n) additivity as sum of n i.i.d. Poisson(1) variables (mean 1, var 1).)*

#### 3. GATE DA 2026 – Q.53
*(Evaluate Chi-square and Exponential sampling distributions for sums/sample variance of n i.i.d. N(0, 1) variables.)*

* **6.5.1 Distribution of the sample mean** *(Uses independence and normal sampling distribution of X_bar.)*
* **6.5.2 Joint distribution of X and S2** *(Establishes sum_{i=1}^n (X_i - X_bar)^2 ~ Chi-square(n - 1), sum X_i^2 ~ Chi-square(n), X_1^2 + X_n^2 ~ Chi-square(2) = Exp(mean=2), while (sqrt(n) X_bar)^2 ~ Chi-square(1).)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 5)* **5.8.1 The chi-square distribution** *(Relates sums of squared N(0, 1) variables to Chi-square distributions.)*

#### 4. GATE DA 2026 – Q.62
*(Recover the unbiased sample variance (1/99) sum (x_i - x_bar)^2 from pairwise sum (1/2000) sum_{i,j} (x_i - x_j)^2 = 99 (n=100).)*

* **6.4.1 Sample Variance S^2 & Unbiasedness** *(Identifies sample variance S^2 = (1/99) sum (x_i - x_bar)^2 with divisor n - 1 = 99.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 2)* **2.4.3 Closed-Form Sums and Double Summations** *(Expands double sum sum_{i,j} (x_i - x_j)^2 = 2n sum (x_i - x_bar)^2.)*
