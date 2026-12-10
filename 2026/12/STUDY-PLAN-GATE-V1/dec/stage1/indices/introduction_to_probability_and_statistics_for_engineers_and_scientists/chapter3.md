### Questions Covered Solely by [Introduction to Probability and Statistics for Engineers and Scientists (6th Edition) – Chapter 3: Elements of probability]
*(Using existing dependencies: Sheldon M. Ross (Prob & Stats for Engineers) – Chapters 1–2 + Chapters 1–3 across the other 17 indexed GATE DA books)*

* **2024:** **Q.7**, **Q.12**, **Q.24**, **Q.58**
* **2025:** **Q.4**, **Q.31**, **Q.35**, **Q.45**
* **2026:** **Q.19**, **Q.20**, **Q.57**, **Q.64**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.7
*(Find the probability of having 2 girls and 1 boy in a 3-child family with equal 1/2 birth probability.)*

* **3.2.1 Sample Space, Events & Mutually Exclusive Outcomes** *(Constructs the 8-outcome 3-child sample space.)*
* **3.5.1 Basic principle of counting** *(Uses counting principle over equally likely outcomes to get 3/8.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.4.1 Binomial Coefficients and Pascal's Identity** *(Counts C(3, 2) = 3 arrangements.)*

#### 2. GATE DA 2024 – Q.12
*(Compute P(T ∩ S) when tossing three fair coins, where T = (>=2 heads) and S = (>=2 tails).)*

* **3.2.1 Sample Space, Events & Mutually Exclusive Outcomes** *(Recognizes events T (>=2 heads) and S (>=2 tails) as mutually exclusive.)*
* **3.4.3 Complement & Addition Rules (Proposition 3.4.1)** *(Evaluates P(T intersect S) = P(empty) = 0.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 3)* No external textbook dependencies required.

#### 3. GATE DA 2024 – Q.24
*(Test conditional independence statements from the joint factorization P(U,V,W,X,Y) = P(U)P(V)P(W|U,V)P(X|W)P(Y|W).)*

* **3.6.1 Conditional probability (Overview & Examples)** *(Applies conditional probability factorization rules.)*
* **3.8.1 Definition of Independent Events** *(Tests conditional vs. marginal independence from the given joint probability product.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 3)* **3.5.1 The Discrete Case** *(Verifies conditional factorization via marginal sums.)*

#### 4. GATE DA 2024 – Q.58
*(Compute posterior P(T | S) via Bayes' theorem given P(T^c) = 0.6, P(S | T) = 0.3, and P(S | T^c) = 0.6.)*

* **3.4.3 Complement & Addition Rules (Proposition 3.4.1)** *(Finds P(T) = 1 - P(T^c) = 0.4.)*
* **3.7.1 Law of Total Probability & Bayes’ Formula** *(Applies Law of Total Probability and Bayes' formula to compute P(T | S).)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 3)* No external textbook dependencies required.

#### 5. GATE DA 2025 – Q.4
*(Determine overlapping set-region values P, Q, R inside a Venn diagram of rectangle (1), triangle (2), and ellipse (3).)*

* **3.3.1 Venn Diagrams, Unions, Intersections & Distributive Law** *(Uses algebra of events and Venn diagram partitioning for overlapping sets 1, 2, 3.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 2)* **2.2.1 Union, Intersection, Complement, Difference, and Symmetric Difference** *(Computes exact set intersections.)*

#### 6. GATE DA 2025 – Q.31
*(Compute posterior P(Box-2 | White ball) across three urns using Bayes' formula.)*

* **3.7.1 Law of Total Probability & Bayes’ Formula** *(Applies Law of Total Probability and Bayes' formula across three boxes.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 3)* No external textbook dependencies required.

#### 7. GATE DA 2025 – Q.35
*(Calculate the misclassification probability of a 2-class Bayes classifier given class priors and discrete likelihoods at x.)*

* **3.7.1 Law of Total Probability & Bayes’ Formula** *(Applies Bayes' formula to compute posterior probabilities P(y_i | x).)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.5.1 Minimizing the misclassification rate** *(Chooses minimum-error class and computes misclassification probability.)*

#### 8. GATE DA 2025 – Q.45
*(Compute P(at least one 1) when 100 fair 6-sided dice are rolled independently.)*

* **3.4.3 Complement & Addition Rules (Proposition 3.4.1)** *(Applies complement rule 1 - P(no 1s in 100 rolls).)*
* **3.8.1 Definition of Independent Events** *(Multiplies probabilities of 100 independent die rolls.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 3)* No external textbook dependencies required.

#### 9. GATE DA 2026 – Q.19
*(Find the probability that the product of elements in a random non-empty subset M of {1, 2, ..., 2026} is even.)*

* **3.4.3 Complement & Addition Rules (Proposition 3.4.1)** *(Applies complement rule 1 - P(all chosen numbers odd).)*
* **3.5.1 Basic principle of counting** *(Uses equally likely subset counting over {1, ..., 2026}.)*
* *(Existing Dependency — Dinesh Khattar (Quant) – Ch. 1)* **1.1.4 Even, Odd, Prime, and Composite Numbers** *(Uses odd-factor product parity.)*

#### 10. GATE DA 2026 – Q.20
*(Find the probability that a uniform non-negative integer solution to n1+n2+n3+n4=20 has all n_i > 0.)*

* **3.5.1 Basic principle of counting** *(Applies equally likely ratio over finite solution space.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.6.1 Positive Integer Solutions (Proposition 6.1)** *(Counts C(19, 3) positive solutions.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.6.2 Nonnegative Integer Solutions (Proposition 6.2 & Stars-and-Bars)** *(Counts C(23, 3) non-negative solutions.)*

#### 11. GATE DA 2026 – Q.57
*(Compute posterior disease probability P(D | +) via Bayes' rule given prevalence 0.30, sensitivity 0.80, and false-positive rate 0.10.)*

* **3.7.1 Law of Total Probability & Bayes’ Formula** *(Applies Law of Total Probability and Bayes' formula to medical test specificity/sensitivity.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 3)* No external textbook dependencies required.

#### 12. GATE DA 2026 – Q.64
*(Find the probability that row-2 sum = 3 and col-3 sum = 3 in a 5x5 i.i.d. Bernoulli(0.5) binary matrix.)*

* **3.7.1 Law of Total Probability & Bayes’ Formula** *(Conditions on matrix overlap entry A_{2,3} via Law of Total Probability.)*
* **3.8.1 Definition of Independent Events** *(Uses independence of row-2 and column-3 sums conditional on A_{2,3}.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.4.1 Binomial Coefficients and Pascal's Identity** *(Counts combinations along remaining 4 entries.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 2)* **2.2.1 Matrix Addition and Multiplication** *(Identifies shared entry A_{2,3}.)*
