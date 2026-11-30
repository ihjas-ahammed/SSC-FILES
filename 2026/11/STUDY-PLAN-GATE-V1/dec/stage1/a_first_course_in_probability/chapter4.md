### Questions Covered Solely by [A First Course in Probability (10th Edition) – Chapter 4: Random Variables]
*(Using existing dependencies: Sheldon Ross (First Course in Probability) – Chapters 1–3 + Chapters 1–4 across the other 17 indexed GATE DA books)*

* **2024:** **Q.11**
* **2025:** **Q.10**, **Q.54**, **Q.61**
* **2026:** **Q.44**, **Q.54**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.11
*(Verify true statements: Poisson mean equals variance, and Standard Normal has mean 0 and variance 1.)*

* **4.7.1 Poisson Limit of Binomial and Computing the Poisson Distribution Function** *(Establishes E[X] = Var(X) = lambda for a Poisson random variable.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.2.4 The Gaussian distribution** *(Confirms Standard Normal N(0, 1) has mean 0 and variance 1.)*

#### 2. GATE DA 2025 – Q.10
*(Compute average earnings 1000(X - 0.2) from the 100-shift patient-count frequency bar chart.)*

* **4.3.1 Expectation as Weighted Average / Center of Gravity** *(Computes weighted expected value E[X] across empirical patient-count frequencies.)*
* **4.4.1 Law of the Unconscious Statistician (Proposition 4.1 & Corollary 4.1)** *(Computes E[1000(X - 0.2)] via expectation of linear transformation.)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 4)* No external textbook dependencies required.

#### 3. GATE DA 2025 – Q.54
*(Evaluate expectation E[p_hat] and variance trend of the sample proportion p_hat = (1/n) sum X_i for i.i.d. Bernoulli(p).)*

* **4.6.1 Properties of Binomial Random Variables** *(Uses Bernoulli mean p and variance p(1-p).)*
* **4.9.1 Linearity of Expectation via Indicator Variables (Proposition 9.1 & Corollary 9.2)** *(Computes E[p_hat] = p via linearity and Var(p_hat) = p(1-p)/n decreasing in n.)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 4)* No external textbook dependencies required.

#### 4. GATE DA 2025 – Q.61
*(Find E[S_100], the expected number of black balls drawn in 100 independent draws with replacement from 5 white and 10 black balls.)*

* **4.6.1 Properties of Binomial Random Variables** *(Computes Binomial expectation E[S_100] = 100 * (10/15) = 66.7.)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 4)* No external textbook dependencies required.

#### 5. GATE DA 2026 – Q.44
*(Compute Var((2X - 1)Y) = 100 where X ~ Bernoulli(0.3) and Y ~ N(0, 100) are independent.)*

* **4.5.1 Variance, Standard Deviation, and Var(aX + b)** *(Applies variance properties Var(g(X) Y) = E[g(X)^2 Y^2] - (E[g(X)Y])^2.)*
* **4.6.1 Properties of Binomial Random Variables** *(Evaluates Bernoulli(0.3) second moment E[(2X-1)^2] = 1 (since (2X-1)^2 = 1 identically!).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 4)* **4.2 Variance and Standard Deviation** *(Uses independence factorization E[U^2 V^2] = E[U^2]E[V^2] and Y ~ N(0, 100).)*

#### 6. GATE DA 2026 – Q.54
*(Select valid properties (non-decreasing, jump discontinuity, right-continuity) of a discrete random variable's CDF F(x).)*

* **4.1.2 Cumulative Distribution Function (CDF)** *(Defines cumulative distribution function F(x) = P(X <= x).)*
* **4.2.1 Probability Mass Function (PMF) and Relationship to CDF** *(Shows discrete PMF point masses create jump discontinuities in F(x).)*
* **4.10.1 Monotonicity, Limits, Right-Continuity, and Jump Probabilities** *(Applies CDF axioms: non-decreasing and right-continuous (ruling out 'always positive' and 'left-continuous').)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 4)* No external textbook dependencies required.
