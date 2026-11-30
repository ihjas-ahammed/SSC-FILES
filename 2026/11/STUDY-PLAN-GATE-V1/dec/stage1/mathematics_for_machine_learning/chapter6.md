### Questions Covered Solely by [Mathematics for Machine Learning – Chapter 6: Probability and Distributions]
*(Using existing dependencies: Deisenroth et al. (MML) – Chapters 1–5 + Chapters 1–6 across the other 17 indexed GATE DA books)*

* **2024:** **Q.11**, **Q.24**, **Q.58**, **Q.65**
* **2025:** **Q.20**, **Q.31**, **Q.35**, **Q.54**
* **2026:** **Q.44**, **Q.57**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.11
*(Verify true statements: Poisson mean equals variance, and Standard Normal has mean 0 and variance 1.)*

* **6.2.1 Discrete Probabilities** *(Defines Poisson PMF (lambda^k e^{-lambda}/k!).)*
* **6.4.1 Means and Covariances** *(States mean and variance of standard discrete/continuous distributions (Poisson mean=var=lambda; Standard Normal mean 0, var 1).)*
* **6.5 Gaussian Distribution** *(Defines Univariate Standard Normal N(0, 1).)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 4)* **4.7.1 Poisson Limit of Binomial and Computing the Poisson Distribution Function** *(Derives Poisson E[X] = Var(X) = lambda.)*

#### 2. GATE DA 2024 – Q.24
*(Test conditional independence statements from the joint factorization P(U,V,W,X,Y) = P(U)P(V)P(W|U,V)P(X|W)P(Y|W).)*

* **6.3.1 Sum Rule, Product Rule & Bayes’ Theorem** *(Applies Product Rule to joint probability factorization P(U,V,W,X,Y).)*
* **6.4.5 Statistical Independence** *(Tests conditional independence relations directly from factored joint PMFs.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 3)* **3.5.2 Conditional Independence and Laplace's Rule of Succession** *(Evaluates conditional independence.)*

#### 3. GATE DA 2024 – Q.58
*(Compute posterior P(T | S) via Bayes' theorem given P(T^c) = 0.6, P(S | T) = 0.3, and P(S | T^c) = 0.6.)*

* **6.3.1 Sum Rule, Product Rule & Bayes’ Theorem** *(Applies Sum Rule and Bayes' Theorem to invert P(S | T) and P(S | T^c) into P(T | S).)*
* *(Self-contained in Deisenroth et al. (MML) – Ch. 6)* No external textbook dependencies required.

#### 4. GATE DA 2024 – Q.65
*(Compute Cov(X, Y) for two fair coin toss indicators X (both heads) and Y (at least one head).)*

* **6.4.1 Means and Covariances** *(Computes expectation E[X], E[Y], and Cov(X, Y) = E[XY] - E[X]E[Y] for coin indicators.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.3.1 Axioms of Probability Measures** *(Computes coin toss probabilities.)*

#### 5. GATE DA 2025 – Q.20
*(Solve for constants a, b in X = aZ + b (Z ~ N(0,1)) using E[X] = 1, Cov(X, Z) = -2, and Var(X) = 4.)*

* **6.4.1 Means and Covariances** *(Applies E[aZ+b], Cov(aZ+b, Z), and Var(aZ+b) identities.)*
* **6.5.3 Sums and Linear Transformations** *(Uses affine transformation law of Normal distribution X = aZ + b.)*
* *(Self-contained in Deisenroth et al. (MML) – Ch. 6)* No external textbook dependencies required.

#### 6. GATE DA 2025 – Q.31
*(Compute posterior P(Box-2 | White ball) across three urns using Bayes' formula.)*

* **6.3.1 Sum Rule, Product Rule & Bayes’ Theorem** *(Applies Sum Rule and Bayes' Theorem across the three boxes.)*
* *(Self-contained in Deisenroth et al. (MML) – Ch. 6)* No external textbook dependencies required.

#### 7. GATE DA 2025 – Q.35
*(Calculate the misclassification probability of a 2-class Bayes classifier given class priors and discrete likelihoods at x.)*

* **6.3.1 Sum Rule, Product Rule & Bayes’ Theorem** *(Applies Bayes' Theorem for class posterior error computation.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.5.1 Minimizing the misclassification rate** *(Minimizes Bayes misclassification error.)*

#### 8. GATE DA 2025 – Q.54
*(Evaluate expectation E[p_hat] and variance trend of the sample proportion p_hat = (1/n) sum X_i for i.i.d. Bernoulli(p).)*

* **6.4.2 Empirical Means and Covariances** *(Evaluates unbiased sample proportion expectation E[p_hat] = p and variance p(1-p)/n decreasing in n.)*
* **6.4.4 Sums and Transformations of Random Variables** *(Scales variance of sum of i.i.d. Bernoulli(p) variables by 1/n^2.)*
* *(Self-contained in Deisenroth et al. (MML) – Ch. 6)* No external textbook dependencies required.

#### 9. GATE DA 2026 – Q.44
*(Compute Var((2X - 1)Y) = 100 where X ~ Bernoulli(0.3) and Y ~ N(0, 100) are independent.)*

* **6.4.3 Three Expressions for the Variance** *(Uses Var(W) = E[W^2] - (E[W])^2.)*
* **6.4.5 Statistical Independence** *(Applies independence of X and Y: E[(2X-1)^2 Y^2] = E[(2X-1)^2] E[Y^2] = 1 * 100 = 100.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 4)* **4.2 Variance and Standard Deviation** *(Computes second moments of Bernoulli and Normal variables.)*

#### 10. GATE DA 2026 – Q.57
*(Compute posterior disease probability P(D | +) via Bayes' rule given prevalence 0.30, sensitivity 0.80, and false-positive rate 0.10.)*

* **6.3.1 Sum Rule, Product Rule & Bayes’ Theorem** *(Computes posterior clinical disease probability P(D | +) via Sum Rule and Bayes' Theorem.)*
* *(Self-contained in Deisenroth et al. (MML) – Ch. 6)* No external textbook dependencies required.
