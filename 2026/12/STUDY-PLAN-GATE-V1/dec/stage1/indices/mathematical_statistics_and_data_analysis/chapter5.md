### Questions Covered Solely by [Mathematical Statistics and Data Analysis (3rd Edition) – Chapter 5: Limit Theorems]
*(Using existing dependencies: John A. Rice (Math Stats) – Chapters 1–4 + Chapters 1–5 across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** **Q.40**
* **2026:** **Q.45**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.40
*(Approximate P(60 <= Y <= 90) for sum Y of 300 i.i.d. Bernoulli(0.25) random variables using the Central Limit Theorem.)*

* **5.3.2 Central Limit Theorem & Normal/Lognormal Approximations** *(Applies the Central Limit Theorem to sum Y = sum_{i=1}^{300} X_i of i.i.d. Bernoulli(0.25) (mu = 75, sigma = sqrt(300*0.25*0.75) = 7.5): P(60 <= Y <= 90) approx Phi(2) - Phi(-2).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 4)* **4.2 Variance and Standard Deviation** *(Supplies Bernoulli variance 0.25 * 0.75.)*

#### 2. GATE DA 2026 – Q.45
*(Evaluate L = lim_{n->infty} sum_{k=0}^n e^{-n} n^k / k! = 0.5 via Central Limit Theorem on Poisson sums.)*

* **5.3.2 Central Limit Theorem & Normal/Lognormal Approximations** *(Recognizes sum_{k=0}^n e^{-n} n^k / k! = P(S_n <= n) where S_n = sum_{i=1}^n X_i with X_i ~ i.i.d. Poisson(1); by CLT (S_n - n)/sqrt(n) -> N(0, 1), yielding Phi(0) = 0.5.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 2)* **2.1.5 The Poisson Distribution** *(Defines Poisson(n) PMF and additivity of independent Poisson(1) variables.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 4)* **4.2 Variance and Standard Deviation** *(Uses Poisson(1) mean 1 and variance 1.)*
