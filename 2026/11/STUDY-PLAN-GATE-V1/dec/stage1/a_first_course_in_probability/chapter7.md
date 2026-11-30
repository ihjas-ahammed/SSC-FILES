### Questions Covered Solely by [A First Course in Probability (10th Edition) – Chapter 7: Properties of Expectation]
*(Using existing dependencies: Sheldon Ross (First Course in Probability) – Chapters 1–6 + Chapters 1–7 across the other 17 indexed GATE DA books)*

* **2024:** **Q.24**, **Q.36**, **Q.59**, **Q.65**
* **2025:** **Q.11**, **Q.20**, **Q.36**, **Q.54**, **Q.61**
* **2026:** **Q.44**, **Q.63**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.24
*(Test conditional independence statements from the joint factorization P(U,V,W,X,Y) = P(U)P(V)P(W|U,V)P(X|W)P(Y|W).)*

* **7.5.1 Definitions** *(Uses conditional distributions and factorization given W.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 3)* **3.5.2 Conditional Independence and Laplace's Rule of Succession** *(Tests conditional independence.)*

#### 2. GATE DA 2024 – Q.36
*(Find the expected number of independent fair six-sided die throws until two consecutive even outcomes appear.)*

* **7.5.2 Computing Expectations by Conditioning (Law of Total Expectation)** *(Solves first-step Conditional Expectation equation E[N] = 1 + (1/2)E[N] + (1/2)(1 + (1/2)E[N]) = 6 for two consecutive even die throws.)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 7)* No external textbook dependencies required.

#### 3. GATE DA 2024 – Q.59
*(Compute conditional expectation E[Y | X = 1.5] from the joint PDF f_{X,Y}(x, y) = 2xy on 0 < y < x < 2.)*

* **7.5.1 Definitions** *(Evaluates continuous conditional expectation E[Y | X=1.5] = int_0^{1.5} y f_{Y|X}(y|1.5) dy = 1.0.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 6)* **6.5.1 Conditional PDF f_{X|Y}(x|y) and Bivariate Normal** *(Derives conditional density f_{Y|X}(y | 1.5).)*
* *(Existing Dependency — Thomas' Calculus – Ch. 5)* **5.4.3 Fundamental Theorem, Part 2 (The Evaluation Theorem)** *(Evaluates definite integral.)*

#### 4. GATE DA 2024 – Q.65
*(Compute Cov(X, Y) for two fair coin toss indicators X (both heads) and Y (at least one head).)*

* **7.4.1 Covariance and Variance of Sums (Propositions 4.1–4.2)** *(Computes Cov(X, Y) = E[XY] - E[X]E[Y] = 1/4 - (1/4)(3/4) = 0.0625.)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 7)* No external textbook dependencies required.

#### 5. GATE DA 2025 – Q.11
*(Evaluate the Law of Iterated Expectations identity E[E[X | Y]] = E[X].)*

* **7.5.2 Computing Expectations by Conditioning (Law of Total Expectation)** *(Directly applies the Law of Total Expectation (Adam's Law): E[E[X | Y]] = E[X].)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 7)* No external textbook dependencies required.

#### 6. GATE DA 2025 – Q.20
*(Solve for constants a, b in X = aZ + b (Z ~ N(0,1)) using E[X] = 1, Cov(X, Z) = -2, and Var(X) = 4.)*

* **7.4.1 Covariance and Variance of Sums (Propositions 4.1–4.2)** *(Uses Cov(aZ + b, Z) = a Var(Z) = -2 along with E[X]=b=1, Var(X)=a^2=4.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 5)* **5.4.1 Standard Normal Distribution Phi(x) and Properties** *(Uses Standard Normal Z ~ N(0, 1).)*

#### 7. GATE DA 2025 – Q.36
*(Compute Var(Z^2) where Z = (X - mu)/sigma is Standard Normal N(0, 1).)*

* **7.7.1 Moment Generating Functions for Discrete and Continuous RVs** *(Extracts 4th moment E[Z^4] = 3 via Standard Normal MGF e^{t^2/2} to get Var(Z^2) = 3 - 1 = 2.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 5)* **5.4.1 Standard Normal Distribution Phi(x) and Properties** *(Uses Z ~ N(0, 1).)*

#### 8. GATE DA 2025 – Q.54
*(Evaluate expectation E[p_hat] and variance trend of the sample proportion p_hat = (1/n) sum X_i for i.i.d. Bernoulli(p).)*

* **7.2.1 Indicator Random Variables and Applications** *(Uses indicator linearity E[p_hat] = p.)*
* **7.4.1 Covariance and Variance of Sums (Propositions 4.1–4.2)** *(Computes variance of independent sum Var(p_hat) = p(1 - p)/n decreasing with n.)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 7)* No external textbook dependencies required.

#### 9. GATE DA 2025 – Q.61
*(Find E[S_100], the expected number of black balls drawn in 100 independent draws with replacement from 5 white and 10 black balls.)*

* **7.2.1 Indicator Random Variables and Applications** *(Computes Binomial expectation E[S_100] = 100 * (10/15) via indicator random variables.)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 7)* No external textbook dependencies required.

#### 10. GATE DA 2026 – Q.44
*(Compute Var((2X - 1)Y) = 100 where X ~ Bernoulli(0.3) and Y ~ N(0, 100) are independent.)*

* **7.4.1 Covariance and Variance of Sums (Propositions 4.1–4.2)** *(Applies independence E[(2X-1)^2 Y^2] = E[(2X-1)^2]E[Y^2] = 1 * 100 = 100.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 4)* **4.6.1 Properties of Binomial Random Variables** *(Evaluates Bernoulli(0.3) second moment.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 5)* **5.4.1 Standard Normal Distribution Phi(x) and Properties** *(Uses Y ~ N(0, 100).)*

#### 11. GATE DA 2026 – Q.63
*(Compute Correlation(X, Y) = 0 where X ~ Uniform(-1, 1) and Y | X=x ~ Uniform(x^2 - 0.1, x^2 + 0.1).)*

* **7.4.2 Correlation Coefficient and Cauchy–Schwarz Inequality** *(Computes correlation(X, Y) = Cov(X, Y) / (sigma_X sigma_Y).)*
* **7.5.2 Computing Expectations by Conditioning (Law of Total Expectation)** *(Uses Law of Total Expectation E[XY] = E[X E[Y|X]] = E[X^3] = 0 and E[Y] = E[X^2] = 1/3, giving Cov(X, Y) = 0 => corr = 0.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 5)* **5.3.1 Uniform Density on (alpha, beta)** *(Integrates odd polynomial X^3 over symmetric Uniform(-1, 1).)*
