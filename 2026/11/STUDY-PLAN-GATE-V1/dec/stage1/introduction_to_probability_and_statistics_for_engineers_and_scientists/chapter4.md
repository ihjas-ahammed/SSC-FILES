### Questions Covered Solely by [Introduction to Probability and Statistics for Engineers and Scientists (6th Edition) – Chapter 4: Random variables and expectation]
*(Using existing dependencies: Sheldon M. Ross (Prob & Stats for Engineers) – Chapters 1–3 + Chapters 1–4 across the other 17 indexed GATE DA books)*

* **2024:** **Q.24**, **Q.36**, **Q.65**
* **2025:** **Q.10**, **Q.11**, **Q.20**, **Q.54**
* **2026:** **Q.44**, **Q.54**, **Q.63**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.24
*(Test conditional independence statements from the joint factorization P(U,V,W,X,Y) = P(U)P(V)P(W|U,V)P(X|W)P(Y|W).)*

* **4.3.1 Independent random variables** *(Tests independence factorization over discrete variables.)*
* **4.3.2 Conditional distributions** *(Evaluates conditional PMFs P(A, B | W) to spot collider dependence of U, V given W.)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 3)* **3.8.1 Definition of Independent Events** *(Applies independence definition.)*

#### 2. GATE DA 2024 – Q.36
*(Find the expected number of fair six-sided die throws until two consecutive even numbers appear.)*

* **4.3.2 Conditional distributions** *(Applies conditional expectation / first-step conditioning across consecutive even die outcomes.)*
* **4.4.1 Expectation (Overview & Examples)** *(Sets up E[N] recurrence by conditioning on the first throw and second throw (= 6).)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 4)* No external textbook dependencies required.

#### 3. GATE DA 2024 – Q.65
*(Compute Cov(X, Y) for two fair coin toss indicators X (both heads) and Y (at least one head).)*

* **4.7.1 Covariance Definition & Properties** *(Computes Cov(X, Y) = E[XY] - E[X]E[Y] = 1/4 - (1/4)(3/4) = 0.0625.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 4)* No external textbook dependencies required.

#### 4. GATE DA 2025 – Q.10
*(Compute average earnings 1000(X - 0.2) from the 100-shift patient-count frequency bar chart.)*

* **4.4.1 Expectation (Overview & Examples)** *(Computes discrete expectation E[X].)*
* **4.5.1 Expected value of sums of random variables** *(Applies linearity E[1000(X - 0.2)] = 1000(E[X] - 0.2).)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)* **2.2.1 Frequency tables and graphs** *(Reads grouped bar-chart frequencies.)*

#### 5. GATE DA 2025 – Q.11
*(Evaluate the Law of Total Expectation identity E[E[X | Y]] = E[X].)*

* **4.3.2 Conditional distributions** *(Defines conditional distribution and conditional expectation E[X | Y].)*
* **4.4.1 Expectation (Overview & Examples)** *(Applies Law of Total Expectation (Adam's Law): E[E[X | Y]] = E[X].)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 4)* No external textbook dependencies required.

#### 6. GATE DA 2025 – Q.20
*(Solve for constants a, b in X = aZ + b (Z ~ N(0,1)) using E[X] = 1, Cov(X, Z) = -2, and Var(X) = 4.)*

* **4.5.1 Expected value of sums of random variables** *(Uses E[aZ + b] = b = 1.)*
* **4.6.1 Definition & Properties of Variance** *(Uses Var(aZ + b) = a^2 Var(Z) = 4.)*
* **4.7.1 Covariance Definition & Properties** *(Uses Cov(aZ + b, Z) = a Var(Z) = -2 => a = -2, b = 1.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.2.4 The Gaussian distribution** *(Uses E[Z]=0, Var(Z)=1 for Z ~ N(0, 1).)*

#### 7. GATE DA 2025 – Q.54
*(Evaluate expectation E[p_hat] and variance trend of the sample proportion p_hat = (1/n) sum X_i for i.i.d. Bernoulli(p).)*

* **4.5.1 Expected value of sums of random variables** *(Uses linearity E[p_hat] = E[(1/n) sum X_i] = p.)*
* **4.7.2 Covariance of Sums & Variance of Linear Combinations** *(Evaluates variance of normalized independent sum Var(p_hat) = p(1-p)/n decreasing as n grows.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 4)* No external textbook dependencies required.

#### 8. GATE DA 2026 – Q.44
*(Compute Var((2X - 1)Y) = 100 where X ~ Bernoulli(0.3) and Y ~ N(0, 100) are independent.)*

* **4.6.1 Definition & Properties of Variance** *(Evaluates Var((2X - 1)Y) = E[(2X - 1)^2 Y^2] - (E[(2X - 1)Y])^2.)*
* **4.7.1 Covariance Definition & Properties** *(Applies independence E[(2X-1)Y] = E[2X-1]E[Y] = 0 and E[(2X-1)^2] = 1, giving Var = 1 * 100 = 100.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 2)* **2.2.3 The Normal Distribution** *(Uses E[Y]=0, Var(Y)=E[Y^2]=100 for Y ~ N(0, 100).)*

#### 9. GATE DA 2026 – Q.54
*(Select valid properties (non-decreasing, jump discontinuity, right-continuity) of a discrete random variable's CDF F(x).)*

* **4.1.1 Random Variables & Distribution Functions** *(Defines distribution function F(x) for discrete random variables.)*
* **4.2.1 Discrete (PMF) & Continuous (PDF) Random Variables** *(Identifies jump discontinuities at PMF support points and non-decreasing, right-continuous CDF behavior.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 4)* No external textbook dependencies required.

#### 10. GATE DA 2026 – Q.63
*(Find correlation(X, Y) = 0 where X ~ Uniform(-1, 1) and Y | X=x ~ Uniform(x^2 - 0.1, x^2 + 0.1).)*

* **4.3.2 Conditional distributions** *(Sets up conditional Uniform distribution Y | X=x ~ U(x^2-0.1, x^2+0.1).)*
* **4.7.1 Covariance Definition & Properties** *(Computes Cov(X, Y) = E[X E[Y|X]] - E[X]E[Y] = E[X^3] - 0 = 0 => correlation = 0.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 4)* No external textbook dependencies required.
