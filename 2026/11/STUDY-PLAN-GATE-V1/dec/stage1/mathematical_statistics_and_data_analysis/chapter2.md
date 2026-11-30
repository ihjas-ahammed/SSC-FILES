### Questions Covered Solely by [Mathematical Statistics and Data Analysis (3rd Edition) – Chapter 2: Random Variables]
*(Using existing dependencies: John A. Rice (Math Stats) – Chapter 1 + Chapters 1–2 across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** **Q.19**, **Q.20**, **Q.21**, **Q.39**, **Q.41**, **Q.61**
* **2026:** **Q.28**, **Q.34**, **Q.54**, **Q.64**

*Borderline: **GATE DA 2025 – Q.36** (variance of Chi-square(1) = Z^2) defines Chi-square density in `2.3.2`, while its variance Var(Y)=2 requires **Chapter 4** (Expectation/Moments) or **Chapter 6** (`6.2`).*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.19
*(Find parameter t from a piecewise continuous CDF F_X(x) given that the median of X is 3.)*

* **2.2 Continuous Random Variables** *(Defines continuous CDF F_X(x) and p=1/2 quantile (median): sets F_X(3) = (3 - t)/(4 - t) = 0.5.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 1)* **1.1.5 Piecewise-Defined Functions** *(Evaluates piecewise-defined branch on [t, 4].)*

#### 2. GATE DA 2025 – Q.20
*(Solve for constants a, b in X = aZ + b (Z ~ N(0,1)) using E[X] = 1, Cov(X, Z) = -2, and Var(X) = 4.)*

* **2.2.3 The Normal Distribution** *(Uses Standard Normal N(0, 1) distribution Z.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.2.2 Expectations and covariances** *(Solves linear expectation, covariance, and variance equations for a, b.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.2.4 The Gaussian distribution** *(Uses Gaussian N(0, 1) properties.)*

#### 3. GATE DA 2025 – Q.21
*(Find exponential rate lambda given P(X >= 2) = 0.25 and E[X] = 1/lambda.)*

* **2.2.1 The Exponential Density** *(Applies Exponential survival CDF P(X >= 2) = e^{-2*lambda} = 0.25 with given mean 1/lambda to solve lambda = ln(2).)*
* *(General Math/CS Dependency)* Natural logarithm algebra: -2*lambda = ln(1/4) => lambda = ln(2).

#### 4. GATE DA 2025 – Q.39
*(Compute P(X^2 <= 0.25) from the continuous CDF F_X(x) = (x+1)^2 / 4 on [-1, 1].)*

* **2.2 Continuous Random Variables** *(Computes interval probability P(-0.5 <= X <= 0.5) = F_X(0.5) - F_X(-0.5) directly from CDF.)*
* **2.3.1 Distribution of g(X) for Monotone & General Transformations** *(Transforms inequality event {X^2 <= 0.25} into {-0.5 <= X <= 0.5}.)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 2)* No external textbook dependencies required.

#### 5. GATE DA 2025 – Q.41
*(Find geometric parameter q in P(floor(X) = l) = q^l(1-q) when X ~ Exponential with mean 1/ln(10).)*

* **2.2.1 The Exponential Density** *(Uses Exponential survival probability P(l <= X < l+1) = e^{-l*lambda} - e^{-(l+1)*lambda} with lambda = ln(10), and matches geometric law with q = 0.1.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 2)* **2.3.3 Inverse Functions, Composition, Floor and Ceiling Functions** *(Interprets floor(X) = l <=> l <= X < l + 1.)*

#### 6. GATE DA 2025 – Q.61
*(Find E[S_100], the expected number of black balls drawn in 100 independent draws with replacement from 5 white and 10 black balls.)*

* **2.1.2 The Binomial Distribution** *(Models black-ball count in 100 independent draws with replacement as Binomial(100, 10/15).)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 2)* **2.1 Binary Variables** *(Supplies Binomial mean E[m] = N*mu.)*

#### 7. GATE DA 2026 – Q.28
*(Compare symmetry and tail probabilities (CDFs G vs H) of Standard Normal N(0,1) and Student's t1 (Cauchy) distributions.)*

* **2.2 Continuous Random Variables** *(Compares symmetry of CDFs at 0 (F(0) = 0.5) and tail probabilities F(-c) vs 1 - F(c).)*
* **2.2.3 The Normal Distribution** *(Uses Standard Normal PDF symmetry and rapid tail decay.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 2)* **2.3.7 Student’s t-distribution** *(Identifies Cauchy t1 distribution as symmetric with heavier tails than Gaussian N(0, 1).)*

#### 8. GATE DA 2026 – Q.34
*(Compute P(X > 10 | X > 5) for an Exponential(lambda) random variable given P(X > 5) = 0.35.)*

* **2.2.1 The Exponential Density** *(Applies the explicitly derived Exponential Memoryless Property P(X > 5 + 5 | X > 5) = P(X > 5) = 0.35.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.5.1 Definition of Conditional Probability & Multiplication Rule** *(Uses conditional probability definition P(A | B) = P(A intersect B) / P(B).)*

#### 9. GATE DA 2026 – Q.54
*(Select valid properties (non-decreasing, jump discontinuity, right-continuity) of a discrete random variable's CDF F(x).)*

* **2.1 Discrete Random Variables** *(Links discrete PMF point masses to jump discontinuities in F(x).)*
* **2.2 Continuous Random Variables** *(Applies core CDF axioms: F(x) is non-decreasing and right-continuous (so left-continuous is false and F(x) can be 0).)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 2)* No external textbook dependencies required.

#### 10. GATE DA 2026 – Q.64
*(Find the probability that row-2 sum = 3 and col-3 sum = 3 in a 5x5 i.i.d. Bernoulli(0.5) binary matrix.)*

* **2.1.2 The Binomial Distribution** *(Uses Binomial(4, 0.5) probabilities conditional on A_{2,3} in {0, 1}.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.5.2 Law of Total Probability & Bayes' Rule** *(Applies Law of Total Probability over A_{2,3}.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.6.1 Independent Events** *(Applies conditional independence.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 2)* **2.2.1 Matrix Addition and Multiplication** *(Identifies shared matrix cell A_{2,3}.)*
