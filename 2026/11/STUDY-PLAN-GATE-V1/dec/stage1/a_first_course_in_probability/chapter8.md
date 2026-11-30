### Questions Covered Solely by [A First Course in Probability (10th Edition) – Chapter 8: Limit Theorems]
*(Using existing dependencies: Sheldon Ross (First Course in Probability) – Chapters 1–7 + Chapters 1–8 across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** **Q.40**
* **2026:** **Q.45**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.40
*(Approximate P(60 <= Y <= 90) for sum Y of 300 i.i.d. Bernoulli(0.25) random variables using the Central Limit Theorem.)*

* **8.3.1 Standard CLT for i.i.d. Random Variables (Theorem 3.1 & Lemma 3.1)** *(Applies Standard Central Limit Theorem to Binomial sum Y = sum_{i=1}^{300} X_i (mean 75, std dev 7.5): P(60 <= Y <= 90) approx Phi(2) - Phi(-2).)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 4)* **4.6.1 Properties of Binomial Random Variables** *(Uses Bernoulli mean 0.25 and variance 0.1875.)*

#### 2. GATE DA 2026 – Q.45
*(Evaluate L = lim_{n->infty} sum_{k=0}^n e^{-n} n^k / k! = 0.5 via Central Limit Theorem on Poisson sums.)*

* **8.3.1 Standard CLT for i.i.d. Random Variables (Theorem 3.1 & Lemma 3.1)** *(Uses CLT convergence of standardized Poisson(n) = sum_{i=1}^n Poisson(1) to N(0, 1), giving lim P(S_n <= n) = Phi(0) = 0.5.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 6)* **6.3.4 Poisson and Binomial Random Variables** *(Identifies Poisson(n) as sum of n i.i.d. Poisson(1) RVs.)*
