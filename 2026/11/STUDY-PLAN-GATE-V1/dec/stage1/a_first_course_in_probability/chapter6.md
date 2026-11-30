### Questions Covered Solely by [A First Course in Probability (10th Edition) – Chapter 6: Jointly Distributed Random Variables]
*(Using existing dependencies: Sheldon Ross (First Course in Probability) – Chapters 1–5 + Chapters 1–6 across the other 17 indexed GATE DA books)*

* **2024:** **Q.24**, **Q.56**, **Q.59**
* **2025:** **Q.40**
* **2026:** **Q.44**, **Q.63**, **Q.64**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.24
*(Test conditional independence statements from the joint factorization P(U,V,W,X,Y) = P(U)P(V)P(W|U,V)P(X|W)P(Y|W).)*

* **6.1.1 Joint CDF, Joint PMF, and Marginal Distributions** *(Computes marginal PMFs from joint factorization P(U,V,W,X,Y).)*
* **6.2.1 Factorization of Joint CDF/PMF/PDF and Buffon's Needle** *(Tests independence factorization criteria.)*
* **6.4.1 Conditional PMF and Conditional Expectation** *(Evaluates conditional PMFs given W to distinguish conditional independence vs. collider dependence.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 3)* **3.5.2 Conditional Independence and Laplace's Rule of Succession** *(Applies conditional independence definitions.)*

#### 2. GATE DA 2024 – Q.56
*(Compute P(X >= Y) for independent continuous random variables X ~ Uniform[1, 3] and Y ~ Uniform[2, 4].)*

* **6.1.2 Jointly Continuous Random Variables and Joint PDF** *(Sets up joint PDF f_{X,Y} = 1/4 on [1, 3] x [2, 4].)*
* **6.2.1 Factorization of Joint CDF/PMF/PDF and Buffon's Needle** *(Factors joint PDF into marginal Uniform densities using independence.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 5)* **5.6.3 Areas Between Curves** *(Integrates/computes area over triangular region {2 <= y <= x <= 3} (= 1/8 = 0.125).)*

#### 3. GATE DA 2024 – Q.59
*(Compute conditional expectation E[Y | X = 1.5] from joint PDF f_{X,Y}(x,y) = 2xy on 0 < y < x < 2.)*

* **6.5.1 Conditional PDF f_{X|Y}(x|y) and Bivariate Normal** *(Derives continuous conditional density f_{Y|X}(y | 1.5) = f(1.5, y) / f_X(1.5) = 2y / 2.25 on (0, 1.5), enabling E[Y | X = 1.5] = 1.0.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 5)* **5.4.3 Fundamental Theorem, Part 2 (The Evaluation Theorem)** *(Evaluates definite integrals over [0, 1.5].)*

#### 4. GATE DA 2025 – Q.40
*(Approximate P(60 <= Y <= 90) for sum Y of 300 i.i.d. Bernoulli(0.25) random variables using the Central Limit Theorem.)*

* **6.3.4 Poisson and Binomial Random Variables** *(Identifies sum Y = sum_{i=1}^{300} X_i of independent Bernoulli(0.25) trials as Binomial(300, 0.25).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 5)* **5.3.2 Central Limit Theorem & Normal/Lognormal Approximations** *(Applies Central Limit Theorem normal approximation P(60 <= Y <= 90) = Phi(2) - Phi(-2).)*

#### 5. GATE DA 2026 – Q.44
*(Compute Var((2X - 1)Y) = 100 where X ~ Bernoulli(0.3) and Y ~ N(0, 100) are independent.)*

* **6.2.1 Factorization of Joint CDF/PMF/PDF and Buffon's Needle** *(Uses independence of X and Y to factor joint probability and second moments E[(2X-1)^2 Y^2].)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 4)* **4.2 Variance and Standard Deviation** *(Evaluates variance of (2X-1)Y.)*

#### 6. GATE DA 2026 – Q.63
*(Find correlation(X, Y) = 0 where X ~ Uniform(-1, 1) and Y | X=x ~ Uniform(x^2 - 0.1, x^2 + 0.1).)*

* **6.5.1 Conditional PDF f_{X|Y}(x|y) and Bivariate Normal** *(Sets up joint/conditional uniform density f_{Y|X}(y | x) on [x^2 - 0.1, x^2 + 0.1] and uses symmetry on [-1, 1] to find E[X E[Y|X]] = 0.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 4)* **4.3.2 Correlation Coefficient & Cauchy–Schwarz Inequality** *(Computes correlation(X, Y) = Cov(X,Y) / (sigma_X sigma_Y) = 0.)*

#### 7. GATE DA 2026 – Q.64
*(Find the probability that row-2 sum = 3 and col-3 sum = 3 in a 5x5 i.i.d. Bernoulli(0.5) binary matrix.)*

* **6.4.1 Conditional PMF and Conditional Expectation** *(Computes conditional probabilities of row-2 and column-3 binomial sums given shared entry A_{2,3}.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 3)* **3.3.1 Conditioning by Partitioning and Law of Total Probability** *(Applies Law of Total Probability over A_{2,3} in {0, 1}.)*
