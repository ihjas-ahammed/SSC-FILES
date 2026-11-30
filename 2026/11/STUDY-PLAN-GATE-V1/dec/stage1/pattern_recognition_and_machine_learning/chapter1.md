### Questions Covered Solely by [Pattern Recognition and Machine Learning – Chapter 1: Introduction]
*(Using existing dependencies: Chapter 1 of the other 17 indexed GATE DA books (where cross-domain concepts apply; questions solvable with this chapter alone are marked self-contained))*

* **2024:** **Q.58**, **Q.62**, **Q.65**
* **2025:** **Q.10**, **Q.20**, **Q.31**, **Q.35**
* **2026:** **Q.12**, **Q.57**

*Borderline: **GATE DA 2024 – Q.18** maps to `1.5.4` (Generative vs. Discriminative taxonomy), though Naive Bayes and Logistic Regression specifics belong to **Chapter 4** / **Mitchell Ch. 6** and PCA to **Chapter 12** / **Han & Kamber Ch. 3**.*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.58
*(Compute posterior P(T | S) via Bayes' theorem given P(T^c) = 0.6, P(S | T) = 0.3, and P(S | T^c) = 0.6.)*

* **1.2.3 Bayesian probabilities** *(Applies sum rule and Bayes' theorem to invert conditional probabilities P(S|T) and P(S|T^c) into P(T|S).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.5.2 Law of Total Probability & Bayes' Rule** *(Computes Law of Total Probability denominator P(S).)*

#### 2. GATE DA 2024 – Q.62
*(Compute InformationGain(C, Pitch) wrt Winner (Target) from the 10-match cricket dataset in Table C.)*

* **1.6 Information Theory** *(Defines Shannon discrete entropy H(x) = -sum p(x) log2 p(x).)*
* **1.6.1 Relative entropy and mutual information** *(Uses conditional entropy and mutual information H(Target) - H(Target | Pitch) = InformationGain(C, Pitch).)*
* *(General Math/CS Dependency)* Base-2 logarithm arithmetic (and in Wave 3, Mitchell Ch. 3.4.1 explicitly frames this calculation for ID3 decision trees).

#### 3. GATE DA 2024 – Q.65
*(Compute Cov(X, Y) for two fair coin toss indicators X (both heads) and Y (at least one head).)*

* **1.2.2 Expectations and covariances** *(Applies expectation E[X], E[Y], E[XY], and covariance formula cov[X, Y] = E[XY] - E[X]E[Y].)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.3.1 Axioms of Probability Measures** *(Assigns probabilities 1/4, 3/4 over the 4 fair-coin outcomes.)*

#### 4. GATE DA 2025 – Q.10
*(Compute average earnings 1000(X - 0.2) from the 100-shift patient-count frequency bar chart.)*

* **1.2.2 Expectations and covariances** *(Computes expectation of a discrete empirical distribution E[X] = sum p_k x_k and affine transform E[1000(X - 0.2)].)*
* *(General Math/CS Dependency)* Histogram frequency counts (20, 40, 30, 10 over 100 shifts).

#### 5. GATE DA 2025 – Q.20
*(Solve for constants a, b in X = aZ + b (Z ~ N(0,1)) using E[X] = 1, Cov(X, Z) = -2, and Var(X) = 4.)*

* **1.2.2 Expectations and covariances** *(Uses linearity of expectation, var[aZ + b] = a^2 var[Z], and cov[aZ + b, Z] = a var[Z] to determine a = -2, b = 1.)*
* **1.2.4 The Gaussian distribution** *(Uses mean 0 and variance 1 of the standard normal Z ~ N(0, 1).)*
* *(Self-contained in Christopher Bishop (PRML) – Ch. 1)* No external textbook dependencies required.

#### 6. GATE DA 2025 – Q.31
*(Compute posterior P(Box-2 | White ball) across three urns using Bayes' formula.)*

* **1.2.3 Bayesian probabilities** *(Applies Bayes' rule across three prior box probabilities and white-ball likelihoods to compute P(Box-2 | White).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.5.2 Law of Total Probability & Bayes' Rule** *(Applies Law of Total Probability over partition Box 1–3.)*

#### 7. GATE DA 2025 – Q.35
*(Calculate the misclassification probability of a 2-class Bayes classifier given class priors and discrete likelihoods at x.)*

* **1.2.3 Bayesian probabilities** *(Computes unnormalized posterior scores P(y_i) P(x | y_i) via Bayes' rule.)*
* **1.5.1 Minimizing the misclassification rate** *(Minimizes misclassification rate by assigning x to the larger posterior class and computing P(error) as the minor posterior term.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.5.2 Law of Total Probability & Bayes' Rule** *(Normalizes posterior probability by marginal P(x).)*

#### 8. GATE DA 2026 – Q.12
*(Compute the number of validation splits created by Leave-One-Out Cross-Validation (LOOCV) on 900 training points (from 1000 total).)*

* **1.3.1 Validation Sets & Cross-Validation** *(Explicitly defines S-fold cross-validation and the extreme case S = N known as Leave-One-Out Cross-Validation (yielding 900 splits on the 900 training samples).)*
* *(Self-contained in Christopher Bishop (PRML) – Ch. 1)* No external textbook dependencies required.

#### 9. GATE DA 2026 – Q.57
*(Compute posterior disease probability P(D | +) via Bayes' rule given prevalence 0.30, sensitivity 0.80, and false-positive rate 0.10.)*

* **1.2.3 Bayesian probabilities** *(Uses Bayes' theorem to compute clinical posterior P(D | +) from prior prevalence 0.30, true-positive 0.80, and false-positive 0.10.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.5.2 Law of Total Probability & Bayes' Rule** *(Applies Law of Total Probability for P(+).)*
