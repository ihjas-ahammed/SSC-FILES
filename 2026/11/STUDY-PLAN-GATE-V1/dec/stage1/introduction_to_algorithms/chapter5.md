### Questions Covered Solely by [Introduction to Algorithms (3rd Edition) – Chapter 5: Probabilistic Analysis and Randomized Algorithms]
*(Using existing dependencies: Cormen et al. (CLRS) – Chapters 1–4 + Chapters 1–5 across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** **Q.54**, **Q.61**
* **2026:** *None*

*Borderline: **GATE DA 2026 – Q.15** (expected randomized Quicksort recurrence) requires the full Quicksort partitioning framework in **Chapter 7** (`7.3`), even though probabilistic expectation enters via **Chapter 5**.*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.54
*(Evaluate expectation E[p_hat] and variance trend of the sample proportion p_hat = (1/n) sum X_i for i.i.d. Bernoulli(p).)*

* **5.2.1 Analysis of the hiring problem using indicator random variables** *(Uses Indicator Random Variables X_i ~ Bernoulli(p) to evaluate linearity E[p_hat] = p and variance behavior.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 4)* **4.9.1 Linearity of Expectation via Indicator Variables (Proposition 9.1 & Corollary 9.2)** *(Applies indicator expectation & variance summation.)*

#### 2. GATE DA 2025 – Q.61
*(Find E[S_100], the expected number of black balls drawn in 100 independent draws with replacement from 5 white and 10 black balls.)*

* **5.2.1 Analysis of the hiring problem using indicator random variables** *(Models black-ball draws as 100 indicator random variables X_i with E[X_i] = 10/15 => E[S_100] = 66.7.)*
* *(Self-contained in Cormen et al. (CLRS) – Ch. 5)* No external textbook dependencies required.
