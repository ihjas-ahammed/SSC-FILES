### Questions Covered Solely by [Discrete Mathematics and Its Applications (7th Edition) – Chapter 7: Discrete Probability]
*(Using existing dependencies: Rosen & Grossman (Discrete Math) – Chapters 1–6 + Chapters 1–7 across the other 17 indexed GATE DA books)*

* **2024:** **Q.7**, **Q.12**, **Q.58**, **Q.65**
* **2025:** **Q.10**, **Q.31**, **Q.35**, **Q.45**, **Q.54**, **Q.61**
* **2026:** **Q.19**, **Q.20**, **Q.57**, **Q.64**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.7
*(Find the probability of having 2 girls and 1 boy in a 3-child family with equal 1/2 birth probability.)*

* **7.1.1 Finite Probability and Equally Likely Outcomes (Laplace's Definition)** *(Computes equally likely probability 3/8 for 2 girls and 1 boy in a 3-child family.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 7)* No external textbook dependencies required.

#### 2. GATE DA 2024 – Q.12
*(Compute P(T ∩ S) when tossing three fair coins, where T = (>=2 heads) and S = (>=2 tails).)*

* **7.2.1 Assigning Probabilities and Axioms of Discrete Probability** *(Applies discrete probability axioms to disjoint events T intersect S = empty => P = 0.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 7)* No external textbook dependencies required.

#### 3. GATE DA 2024 – Q.58
*(Compute posterior P(T | S) via Bayes' theorem given P(T^c) = 0.6, P(S | T) = 0.3, and P(S | T^c) = 0.6.)*

* **7.1.2 Probabilities of Complementary Events and Unions of Events** *(Computes P(T) = 1 - P(T^c) = 0.4.)*
* **7.3.1 Bayes' Theorem and Generalized Bayes' Theorem** *(Applies Bayes' theorem to evaluate posterior P(T | S).)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 7)* No external textbook dependencies required.

#### 4. GATE DA 2024 – Q.65
*(Compute Cov(X, Y) for two fair coin toss indicators X (both heads) and Y (at least one head).)*

* **7.4.1 Random Variables and Expected Values** *(Computes discrete expectations E[X], E[Y], and E[XY].)*
* **7.4.3 Geometric Distribution, Independent Random Variables, Variance, and Chebyshev's Inequality** *(Computes covariance E[XY] - E[X]E[Y] = 0.0625.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 7)* No external textbook dependencies required.

#### 5. GATE DA 2025 – Q.10
*(Compute average earnings 1000(X - 0.2) from the 100-shift patient-count frequency bar chart.)*

* **7.4.1 Random Variables and Expected Values** *(Computes empirical expected value E[X] and E[1000(X - 0.2)] across 100 shifts.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 7)* No external textbook dependencies required.

#### 6. GATE DA 2025 – Q.31
*(Compute posterior P(Box-2 | White ball) across three urns using Bayes' formula.)*

* **7.3.1 Bayes' Theorem and Generalized Bayes' Theorem** *(Applies Generalized Bayes' theorem over the three boxes.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 7)* No external textbook dependencies required.

#### 7. GATE DA 2025 – Q.35
*(Calculate the misclassification probability of a 2-class Bayes classifier given class priors and discrete likelihoods at x.)*

* **7.3.1 Bayes' Theorem and Generalized Bayes' Theorem** *(Computes class posterior probabilities via Bayes' theorem.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.5.1 Minimizing the misclassification rate** *(Selects optimal decision class and evaluates misclassification error.)*

#### 8. GATE DA 2025 – Q.45
*(Compute P(at least one 1) when 100 fair 6-sided dice are rolled independently.)*

* **7.1.2 Probabilities of Complementary Events and Unions of Events** *(Applies complement rule 1 - P(no 1s).)*
* **7.2.2 Conditional Probability and Independence (Pairwise and Mutual)** *(Multiplies 100 independent dice probabilities (5/6)^100.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 7)* No external textbook dependencies required.

#### 9. GATE DA 2025 – Q.54
*(Evaluate expectation E[p_hat] and variance trend of the sample proportion p_hat = (1/n) sum X_i for i.i.d. Bernoulli(p).)*

* **7.2.3 Bernoulli Trials, Binomial Distribution, and Probabilistic Algorithms** *(Models Bernoulli(p) trials.)*
* **7.4.2 Linearity of Expectations and Indicator Random Variables** *(Computes E[p_hat] = p via linearity of expectation.)*
* **7.4.3 Geometric Distribution, Independent Random Variables, Variance, and Chebyshev's Inequality** *(Uses independence to obtain Var(p_hat) = p(1 - p)/n decreasing in n.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 7)* No external textbook dependencies required.

#### 10. GATE DA 2025 – Q.61
*(Find E[S_100], the expected number of black balls drawn in 100 independent draws with replacement from 5 white and 10 black balls.)*

* **7.4.2 Linearity of Expectations and Indicator Random Variables** *(Computes Binomial expected black balls E[S_100] = 100 * (10/15) via indicator linearity.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 7)* No external textbook dependencies required.

#### 11. GATE DA 2026 – Q.19
*(Find the probability that the product of elements in a random non-empty subset M of {1, 2, ..., 2026} is even.)*

* **7.1.1 Finite Probability and Equally Likely Outcomes (Laplace's Definition)** *(Computes probability on finite uniform non-empty subsets of {1, ..., 2026}.)*
* **7.1.2 Probabilities of Complementary Events and Unions of Events** *(Uses complement 1 - P(all elements odd).)*
* *(Existing Dependency — Dinesh Khattar (Quant) – Ch. 1)* **1.1.4 Even, Odd, Prime, and Composite Numbers** *(Uses odd/even product parity.)*

#### 12. GATE DA 2026 – Q.20
*(Find the probability that a uniform non-negative integer solution to n1+n2+n3+n4=20 has all n_i > 0.)*

* **7.1.1 Finite Probability and Equally Likely Outcomes (Laplace's Definition)** *(Computes uniform probability C(19, 3) / C(23, 3) over discrete integer solutions.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 6)* **6.5.1 Permutations and Combinations with Repetition (Stars and Bars)** *(Counts Stars-and-Bars solutions.)*

#### 13. GATE DA 2026 – Q.57
*(Compute posterior disease probability P(D | +) via Bayes' rule given prevalence 0.30, sensitivity 0.80, and false-positive rate 0.10.)*

* **7.3.2 Medical Diagnostic Testing Applications** *(Applies Medical Diagnostic Testing Bayes' theorem formula P(D | +) from prevalence, sensitivity, and false-positive rate.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 7)* No external textbook dependencies required.

#### 14. GATE DA 2026 – Q.64
*(Find the probability that row-2 sum = 3 and col-3 sum = 3 in a 5x5 i.i.d. Bernoulli(0.5) binary matrix.)*

* **7.2.2 Conditional Probability and Independence (Pairwise and Mutual)** *(Applies conditional independence given shared cell A_{2,3}.)*
* **7.2.3 Bernoulli Trials, Binomial Distribution, and Probabilistic Algorithms** *(Uses Binomial(4, 0.5) counts along remaining 4 row and 4 column entries.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 7)* No external textbook dependencies required.
