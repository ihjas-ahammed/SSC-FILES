### Questions Covered Solely by [Introduction to Probability and Statistics for Engineers and Scientists (6th Edition) – Chapter 5: Special random variables]
*(Using existing dependencies: Sheldon M. Ross (Prob & Stats for Engineers) – Chapters 1–4 + Chapters 1–5 across the other 17 indexed GATE DA books)*

* **2024:** **Q.11**, **Q.56**, **Q.57**
* **2025:** **Q.21**, **Q.36**, **Q.41**, **Q.61**
* **2026:** **Q.28**, **Q.34**, **Q.64**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.11
*(Verify true statements: Poisson mean equals variance, and Standard Normal has mean 0 and variance 1.)*

* **5.2 The Poisson random variable** *(Identifies Poisson random variable mean = variance = lambda.)*
* **5.5.1 Normal random variables (Overview & Examples)** *(Confirms Standard Normal random variable has mean 0 and variance 1.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 5)* No external textbook dependencies required.

#### 2. GATE DA 2024 – Q.56
*(Compute P(X >= Y) for independent continuous random variables X ~ Uniform[1, 3] and Y ~ Uniform[2, 4].)*

* **5.4.1 Uniform Density, CDF & Mean/Variance** *(Defines Uniform densities on [1, 3] and [2, 4] for independent X, Y.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 3)* **3.4.1 Factorization of Joint Distributions & Independence** *(Combines independent Uniform densities into joint PDF 1/4.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 5)* **5.6.3 Areas Between Curves** *(Computes triangle intersection area (= 1/8 = 0.125).)*

#### 3. GATE DA 2024 – Q.57
*(Solve for exponential rate lambda given 5 E(X) = Var(X).)*

* **5.6 Exponential random variables** *(Applies Exponential(lambda) mean 1/lambda and variance 1/lambda^2 to solve 5 E[X] = Var(X) => lambda = 0.2.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 5)* No external textbook dependencies required.

#### 4. GATE DA 2025 – Q.21
*(Find exponential rate lambda given P(X >= 2) = 0.25 and E[X] = 1/lambda.)*

* **5.6 Exponential random variables** *(Solves Exponential survival P(X >= 2) = e^{-2 lambda} = 0.25 with E[X]=1/lambda to get lambda = ln 2.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 5)* No external textbook dependencies required.

#### 5. GATE DA 2025 – Q.36
*(Compute Var(Y) = 2 for Y = Z^2 where Z = (X - mu)/sigma ~ N(0, 1) (Chi-square with 1 df).)*

* **5.8.1 The chi-square distribution** *(Identifies Y = Z^2 (Z ~ N(0,1)) as a Chi-square(1) distribution whose variance is 2n = 2 * 1 = 2.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 5)* No external textbook dependencies required.

#### 6. GATE DA 2025 – Q.41
*(Find geometric parameter q in P(floor(X) = l) = q^l(1-q) when X ~ Exponential with mean 1/ln(10).)*

* **5.6 Exponential random variables** *(Evaluates Exponential interval probability P(l <= X < l+1) = (e^{-lambda})^l (1 - e^{-lambda}) with lambda = ln 10 => q = 0.1.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 2)* **2.3.3 Inverse Functions, Composition, Floor and Ceiling Functions** *(Uses floor characterization l <= X < l + 1.)*

#### 7. GATE DA 2025 – Q.61
*(Find E[S_100], the expected number of black balls drawn in 100 independent draws with replacement from 5 white and 10 black balls.)*

* **5.1 The Bernoulli and binomial random variables** *(Models black ball count as Binomial(100, 10/15) and computes E[S_100] = np = 66.7.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 5)* No external textbook dependencies required.

#### 8. GATE DA 2026 – Q.28
*(Compare symmetry and tail probabilities (CDFs G vs H) of Standard Normal N(0,1) and Student's t1 (Cauchy) distributions.)*

* **5.5.1 Normal random variables (Overview & Examples)** *(Uses Standard Normal N(0, 1) CDF symmetry G(0) = 0.5 and thin Gaussian tails.)*
* **5.8.2 The t-distribution** *(Identifies Student's t1 (Cauchy) symmetric distribution with heavier tails than Normal: H(c) < G(c) for c > 0.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 5)* No external textbook dependencies required.

#### 9. GATE DA 2026 – Q.34
*(Compute P(X > 10 | X > 5) for an Exponential(lambda) random variable given P(X > 5) = 0.35.)*

* **5.6 Exponential random variables** *(Applies Exponential Memoryless Property P(X > 10 | X > 5) = P(X > 5) = 0.35.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 5)* No external textbook dependencies required.

#### 10. GATE DA 2026 – Q.64
*(Find the probability that row-2 sum = 3 and col-3 sum = 3 in a 5x5 i.i.d. Bernoulli(0.5) binary matrix.)*

* **5.1 The Bernoulli and binomial random variables** *(Computes Binomial(4, 0.5) row/column sum probabilities conditioned on matrix overlap entry A_{2,3}.)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 3)* **3.7.1 Law of Total Probability & Bayes’ Formula** *(Applies Law of Total Probability over A_{2,3} in {0, 1}.)*
