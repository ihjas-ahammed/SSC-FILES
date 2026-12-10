### Questions Covered Solely by [Mathematical Statistics and Data Analysis (3rd Edition) – Chapter 4: Expected Values]
*(Using existing dependencies: John A. Rice (Math Stats) – Chapters 1–3 + Chapters 1–4 across the other 17 indexed GATE DA books)*

* **2024:** **Q.11**, **Q.36**, **Q.57**, **Q.65**
* **2025:** **Q.10**, **Q.11**, **Q.20**, **Q.36**, **Q.54**, **Q.61**
* **2026:** **Q.44**, **Q.63**

*Borderline: **GATE DA 2024 – Q.59** (E[Y | X = 1.5]) uses conditional expectation (`4.4.1`) paired with polynomial definite integration, which finishes cleanly once **Thomas' Calculus Chapter 5** (`5.4.3`) is reached.*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.11
*(Verify true statements: Poisson mean equals variance, and Standard Normal has mean 0 and variance 1.)*

* **4.1 The Expected Value of a Random Variable** *(Computes Poisson expected value E[X] = lambda.)*
* **4.2 Variance and Standard Deviation** *(Computes Poisson variance Var(X) = lambda (and Standard Normal N(0, 1) mean 0, variance 1).)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 4)* No external textbook dependencies required.

#### 2. GATE DA 2024 – Q.36
*(Find the expected number of fair six-sided die throws until two consecutive even numbers appear.)*

* **4.4.1 Definitions and Examples** *(Solves first-step conditional expectation equation E[N] = 1 + (1/2)E[N] + (1/2)(1 + (1/2)E[N]) for expected throws until two consecutive even faces (= 6).)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 4)* No external textbook dependencies required.

#### 3. GATE DA 2024 – Q.57
*(Solve for exponential rate lambda given 5 E(X) = Var(X).)*

* **4.1 The Expected Value of a Random Variable** *(Uses Exponential mean E[X] = 1/lambda.)*
* **4.2 Variance and Standard Deviation** *(Uses Exponential variance Var(X) = 1/lambda^2 to solve 5/lambda = 1/lambda^2 => lambda = 0.2.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 2)* **2.2.1 The Exponential Density** *(Defines Exponential(lambda) density.)*

#### 4. GATE DA 2024 – Q.65
*(Compute Cov(X, Y) for two fair coin toss indicators X (both heads) and Y (at least one head).)*

* **4.1 The Expected Value of a Random Variable** *(Computes E[X]=1/4, E[Y]=3/4, E[XY]=1/4.)*
* **4.3.1 Covariance & Properties** *(Evaluates Cov(X, Y) = E[XY] - E[X]E[Y] = 1/16 = 0.0625.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.3.1 Axioms of Probability Measures** *(Assigns probabilities over the 4 coin-toss outcomes.)*

#### 5. GATE DA 2025 – Q.10
*(Compute average earnings 1000(X - 0.2) from the 100-shift patient-count frequency bar chart.)*

* **4.1.1 Expectations of Functions of Random Variables** *(Computes expectation E[1000(X - 0.2)] from grouped empirical weights.)*
* **4.1.2 Expectations of Linear Combinations of Random Variables** *(Applies linearity E[aX + b] = a E[X] + b.)*
* *(Existing Dependency — Han & Kamber (Data Mining) – Ch. 2)* **2.2.3 Graphic Displays of Basic Statistical Descriptions of Data** *(Extracts patient frequencies from the bar chart.)*

#### 6. GATE DA 2025 – Q.11
*(Evaluate the Law of Total Expectation identity E[E[X | Y]] = E[X].)*

* **4.4.1 Definitions and Examples** *(Directly states and proves Law of Total Expectation (Iterated Expectation): E[E[X | Y]] = E[X].)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 4)* No external textbook dependencies required.

#### 7. GATE DA 2025 – Q.20
*(Solve for constants a, b in X = aZ + b (Z ~ N(0,1)) using E[X] = 1, Cov(X, Z) = -2, and Var(X) = 4.)*

* **4.1.2 Expectations of Linear Combinations of Random Variables** *(Uses E[aZ + b] = b = 1.)*
* **4.2 Variance and Standard Deviation** *(Uses Var(aZ + b) = a^2 Var(Z) = 4.)*
* **4.3.1 Covariance & Properties** *(Uses Cov(aZ + b, Z) = a Var(Z) = -2 => a = -2, b = 1.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 2)* **2.2.3 The Normal Distribution** *(Uses Z ~ N(0, 1) mean 0 and variance 1.)*

#### 8. GATE DA 2025 – Q.36
*(Compute Var(Y) = 2 for Y = Z^2 where Z = (X - mu)/sigma ~ N(0, 1) (Chi-square with 1 df).)*

* **4.2 Variance and Standard Deviation** *(Computes Var(Z^2) = E[Z^4] - (E[Z^2])^2.)*
* **4.5.1 Moment-Generating Function (MGF) & Moments** *(Extracts fourth moment E[Z^4] = 3 from Standard Normal MGF e^{t^2/2} (or Gamma/Chi-square MGF) to obtain Var(Z^2) = 3 - 1 = 2.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 2)* **2.3.2 Chi-Square Density & Simulation / Pseudorandom Numbers** *(Identifies Z^2 as a Chi-square(1) random variable.)*

#### 9. GATE DA 2025 – Q.54
*(Evaluate expectation E[p_hat] and variance trend of the sample proportion p_hat = (1/n) sum X_i for i.i.d. Bernoulli(p).)*

* **4.1.2 Expectations of Linear Combinations of Random Variables** *(Computes E[p_hat] = p via linearity over i.i.d. Bernoulli(p).)*
* **4.2 Variance and Standard Deviation** *(Computes Var(p_hat) = p(1 - p) / n, strictly decreasing with n.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 2)* **2.1.1 Bernoulli Random Variables** *(Defines Bernoulli(p) variables.)*

#### 10. GATE DA 2025 – Q.61
*(Find E[S_100], the expected number of black balls drawn in 100 independent draws with replacement from 5 white and 10 black balls.)*

* **4.1.2 Expectations of Linear Combinations of Random Variables** *(Computes Binomial expectation E[S_100] = sum_{i=1}^{100} E[I_i] = 100 * (10/15) = 66.7 via indicator linearity.)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 4)* No external textbook dependencies required.

#### 11. GATE DA 2026 – Q.44
*(Compute Var((2X - 1)Y) = 100 where X ~ Bernoulli(0.3) and Y ~ N(0, 100) are independent.)*

* **4.2 Variance and Standard Deviation** *(Computes Var((2X - 1)Y) = E[(2X - 1)^2 Y^2] - (E[(2X - 1)Y])^2.)*
* **4.3.1 Covariance & Properties** *(Uses independence of X and Y to factor expectations: (2X - 1)^2 = 1 identically since X in {0, 1}, so Var = 1 * Var(Y) = 100.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 2)* **2.2.3 The Normal Distribution** *(Uses E[Y]=0 and E[Y^2]=100 for Y ~ N(0, 100).)*

#### 12. GATE DA 2026 – Q.63
*(Find correlation(X, Y) = 0 where X ~ Uniform(-1, 1) and Y | X=x ~ Uniform(x^2 - 0.1, x^2 + 0.1).)*

* **4.3.2 Correlation Coefficient & Cauchy–Schwarz Inequality** *(Computes correlation(X, Y) = Cov(X, Y) / (sigma_X sigma_Y).)*
* **4.4.1 Definitions and Examples** *(Uses Law of Total Expectation E[X Y] = E[X E[Y | X]] = E[X^3] = 0 and E[X] = 0 on Uniform(-1, 1) => correlation = 0.)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 4)* No external textbook dependencies required.
