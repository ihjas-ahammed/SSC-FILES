### Questions Covered Solely by [A First Course in Probability (10th Edition) – Chapter 5: Continuous Random Variables]
*(Using existing dependencies: Sheldon Ross (First Course in Probability) – Chapters 1–4 + Chapters 1–5 across the other 17 indexed GATE DA books)*

* **2024:** **Q.11**, **Q.57**
* **2025:** **Q.19**, **Q.20**, **Q.21**, **Q.39**, **Q.41**
* **2026:** **Q.28**, **Q.34**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.11
*(Verify true statements: Poisson mean equals variance, and Standard Normal has mean 0 and variance 1.)*

* **5.4.1 Standard Normal Distribution Phi(x) and Properties** *(Confirms Standard Normal N(0, 1) has mean 0 and variance 1.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 4)* **4.7.1 Poisson Limit of Binomial and Computing the Poisson Distribution Function** *(Confirms Poisson mean = variance = lambda.)*

#### 2. GATE DA 2024 – Q.57
*(Solve for exponential rate lambda given 5 E(X) = Var(X).)*

* **5.5.1 Memoryless Property and Distribution** *(Uses Exponential(lambda) mean E[X] = 1/lambda and variance Var(X) = 1/lambda^2 to solve 5/lambda = 1/lambda^2 => lambda = 0.2.)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 5)* No external textbook dependencies required.

#### 3. GATE DA 2025 – Q.19
*(Find parameter t from a piecewise continuous CDF F_X(x) given that the median of X is 3.)*

* **5.1.1 Probability Density Function (PDF) and CDF** *(Applies continuous CDF F_X(3) = 0.5 at the median to solve for t = 2.)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 5)* No external textbook dependencies required.

#### 4. GATE DA 2025 – Q.20
*(Solve for constants a, b in X = aZ + b (Z ~ N(0,1)) using E[X] = 1, Cov(X, Z) = -2, and Var(X) = 4.)*

* **5.4.1 Standard Normal Distribution Phi(x) and Properties** *(Uses Z ~ N(0, 1) (E[Z]=0, Var(Z)=1) inside linear transform X = aZ + b.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.2.2 Expectations and covariances** *(Uses E[X]=b, Var(X)=a^2, and Cov(X,Z)=a to obtain a=-2, b=1.)*

#### 5. GATE DA 2025 – Q.21
*(Find exponential rate lambda given P(X >= 2) = 0.25 and E[X] = 1/lambda.)*

* **5.5.1 Memoryless Property and Distribution** *(Applies Exponential survival CDF P(X >= 2) = e^{-2 lambda} = 0.25 => lambda = ln 2.)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 5)* No external textbook dependencies required.

#### 6. GATE DA 2025 – Q.39
*(Compute P(X^2 <= 0.25) from the continuous CDF F_X(x) = (x+1)^2 / 4 on [-1, 1].)*

* **5.1.1 Probability Density Function (PDF) and CDF** *(Computes P(X^2 <= 0.25) = F_X(0.5) - F_X(-0.5) directly from continuous CDF.)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 5)* No external textbook dependencies required.

#### 7. GATE DA 2025 – Q.41
*(Find geometric parameter q in P(floor(X) = l) = q^l(1-q) when X ~ Exponential with mean 1/ln(10).)*

* **5.5.1 Memoryless Property and Distribution** *(Uses Exponential survival P(l <= X < l+1) = e^{-l*lambda}(1 - e^{-lambda}) with lambda = ln 10 => q = 0.1.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 2)* **2.3.3 Inverse Functions, Composition, Floor and Ceiling Functions** *(Applies floor equivalence floor(X) = l <=> l <= X < l+1.)*

#### 8. GATE DA 2026 – Q.28
*(Compare symmetry and tail probabilities (CDFs G vs H) of Standard Normal N(0,1) and Student's t1 (Cauchy) distributions.)*

* **5.4.1 Standard Normal Distribution Phi(x) and Properties** *(Uses symmetry G(0) = 0.5 and rapid tail decay of Standard Normal CDF G.)*
* **5.6.3 The Cauchy Distribution** *(Identifies Student's t1 as the Cauchy distribution, symmetric around 0 with strictly heavier tails than Gaussian.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 2)* **2.3.7 Student’s t-distribution** *(Compares Cauchy t1 and Normal tails.)*

#### 9. GATE DA 2026 – Q.34
*(Compute P(X > 10 | X > 5) for an Exponential(lambda) random variable given P(X > 5) = 0.35.)*

* **5.5.1 Memoryless Property and Distribution** *(Directly applies the Exponential Memoryless Property P(X > 10 | X > 5) = P(X > 5) = 0.35.)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 5)* No external textbook dependencies required.
