### Questions Covered Solely by [Mathematical Statistics and Data Analysis (3rd Edition) – Chapter 1: Probability]
*(Using existing dependencies: Chapter 1 of the other 17 indexed GATE DA books (where cross-domain concepts apply; questions solvable with this chapter alone are marked self-contained))*

* **2024:** **Q.3**, **Q.7**, **Q.12**, **Q.58**, **Q.65**
* **2025:** **Q.4**, **Q.31**, **Q.35**, **Q.45**
* **2026:** **Q.19**, **Q.20**, **Q.57**, **Q.64**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.3
*(Count 4-digit positive integers divisible by 3 using distinct digits from {1, 3, 4, 6, 7}.)*

* **1.4.1 The Multiplication Principle** *(Applies Multiplication Principle across 4 non-repeated digit positions.)*
* **1.4.2 Permutations and Combinations** *(Computes 4! permutations for each valid digit set.)*
* *(Existing Dependency — Dinesh Khattar (Quant) – Ch. 1)* **1.2.4 Tests of Divisibility (by 2, 3, 4, 5, 6, 8, 9, 10, 11)** *(Uses divisibility-by-3 digit-sum test.)*

#### 2. GATE DA 2024 – Q.7
*(Find the probability of having 2 girls and 1 boy in a 3-child family with equal 1/2 birth probability.)*

* **1.2.1 Sample Space and Events** *(Enumerates 8 equally likely child-gender outcomes.)*
* **1.3.1 Axioms of Probability Measures** *(Computes uniform probability P(E) = 3/8.)*
* **1.4.2 Permutations and Combinations** *(Counts C(3, 2) = 3 favorable combinations.)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 1)* No external textbook dependencies required.

#### 3. GATE DA 2024 – Q.12
*(Compute P(T ∩ S) when tossing three fair coins, where T = (>=2 heads) and S = (>=2 tails).)*

* **1.2.1 Sample Space and Events** *(Defines sample space of three fair coin flips.)*
* **1.2.2 Set Operations (Union, Intersection, Complement)** *(Recognizes T (>=2H) and S (>=2T) are disjoint (empty intersection).)*
* **1.3.1 Axioms of Probability Measures** *(Applies probability measure axioms.)*
* **1.3.2 Elementary Probability Properties (Properties A–D)** *(Yields P(empty) = 0.)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 1)* No external textbook dependencies required.

#### 4. GATE DA 2024 – Q.58
*(Compute posterior P(T | S) via Bayes' theorem given P(T^c) = 0.6, P(S | T) = 0.3, and P(S | T^c) = 0.6.)*

* **1.3.2 Elementary Probability Properties (Properties A–D)** *(Computes complement P(T) = 1 - 0.6 = 0.4.)*
* **1.5.2 Law of Total Probability & Bayes' Rule** *(Computes P(T | S) via Law of Total Probability and Bayes' Rule.)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 1)* No external textbook dependencies required.

#### 5. GATE DA 2024 – Q.65
*(Compute Cov(X, Y) for two fair coin toss indicators X (both heads) and Y (at least one head).)*

* **1.2.1 Sample Space and Events** *(Lists the 4 equally likely outcomes {HH, HT, TH, TT}.)*
* **1.3.1 Axioms of Probability Measures** *(Assigns probabilities P(X=1) = 1/4, P(Y=1) = 3/4, P(XY=1) = 1/4.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.2.2 Expectations and covariances** *(Applies Cov(X, Y) = E[XY] - E[X]E[Y].)*

#### 6. GATE DA 2025 – Q.4
*(Determine overlapping set-region values P, Q, R inside a Venn diagram of rectangle (1), triangle (2), and ellipse (3).)*

* **1.2.2 Set Operations (Union, Intersection, Complement)** *(Applies set intersection rules across overlapping Venn shapes.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.1.1 Counting Theory and Combinatorial Analysis** *(Provides basic counting.)*
* *(General Math/CS Dependency)* Elementary Venn geometry (Wave 2 Rosen Ch. 2.2.1 formalizes set algebra).

#### 7. GATE DA 2025 – Q.31
*(Compute posterior P(Box-2 | White ball) across three urns using Bayes' formula.)*

* **1.5.2 Law of Total Probability & Bayes' Rule** *(Applies Law of Total Probability and Bayes' Rule over the three urns.)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 1)* No external textbook dependencies required.

#### 8. GATE DA 2025 – Q.35
*(Calculate the misclassification probability of a 2-class Bayes classifier given class priors and discrete likelihoods at x.)*

* **1.5.2 Law of Total Probability & Bayes' Rule** *(Applies Bayes' Rule to evaluate posterior class probabilities.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.5.1 Minimizing the misclassification rate** *(Assigns class minimizing Bayes misclassification error.)*

#### 9. GATE DA 2025 – Q.45
*(Compute P(at least one 1) when 100 fair 6-sided dice are rolled independently.)*

* **1.3.2 Elementary Probability Properties (Properties A–D)** *(Uses complement rule 1 - P(no 1s).)*
* **1.6.1 Independent Events** *(Multiplies 100 independent dice-roll probabilities (5/6)^100.)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 1)* No external textbook dependencies required.

#### 10. GATE DA 2026 – Q.19
*(Find the probability that the product of elements in a random non-empty subset M of {1, 2, ..., 2026} is even.)*

* **1.3.2 Elementary Probability Properties (Properties A–D)** *(Uses complement probability 1 - P(all elements odd).)*
* **1.4.2 Permutations and Combinations** *(Counts non-empty subsets 2^2026 - 1 and odd subsets 2^1013 - 1.)*
* *(Existing Dependency — Dinesh Khattar (Quant) – Ch. 1)* **1.1.4 Even, Odd, Prime, and Composite Numbers** *(Uses odd/even product parity.)*

#### 11. GATE DA 2026 – Q.20
*(Find the probability that a uniform non-negative integer solution to n1+n2+n3+n4=20 has all n_i > 0.)*

* **1.3.1 Axioms of Probability Measures** *(Forms equally likely probability ratio C(19, 3) / C(23, 3).)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.6.1 Positive Integer Solutions (Proposition 6.1)** *(Counts positive integer solutions via Stars-and-Bars.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.6.2 Nonnegative Integer Solutions (Proposition 6.2 & Stars-and-Bars)** *(Counts non-negative integer solutions via Stars-and-Bars.)*

#### 12. GATE DA 2026 – Q.57
*(Compute posterior disease probability P(D | +) via Bayes' rule given prevalence 0.30, sensitivity 0.80, and false-positive rate 0.10.)*

* **1.5.2 Law of Total Probability & Bayes' Rule** *(Computes disease posterior P(D | +) via Law of Total Probability and Bayes' Rule.)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 1)* No external textbook dependencies required.

#### 13. GATE DA 2026 – Q.64
*(Find the probability that row-2 sum = 3 and col-3 sum = 3 in a 5x5 i.i.d. Bernoulli(0.5) binary matrix.)*

* **1.4.2 Permutations and Combinations** *(Counts C(4, k) combinations for row/col binary entries.)*
* **1.5.2 Law of Total Probability & Bayes' Rule** *(Conditions on A_{2,3} via Law of Total Probability.)*
* **1.6.1 Independent Events** *(Applies conditional independence between row 2 and column 3 entries given A_{2,3}.)*
* *(Self-contained in John A. Rice (Math Stats) – Ch. 1)* No external textbook dependencies required.
