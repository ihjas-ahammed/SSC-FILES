### Questions Covered Solely by [A First Course in Probability (10th Edition) – Chapter 3: Conditional Probability and Independence]
*(Using existing dependencies: Sheldon Ross (First Course in Probability) – Chapters 1–2 + Chapters 1–3 across the other 17 indexed GATE DA books)*

* **2024:** **Q.24**, **Q.58**
* **2025:** **Q.31**, **Q.35**, **Q.45**
* **2026:** **Q.57**, **Q.64**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.24
*(Test conditional independence statements from the joint factorization P(U,V,W,X,Y) = P(U)P(V)P(W|U,V)P(X|W)P(Y|W).)*

* **3.2.2 Multiplication Rule** *(Matches joint product factorization against sequential multiplication rules.)*
* **3.5.2 Conditional Independence and Laplace's Rule of Succession** *(Evaluates conditional independence P(A, B | W) = P(A | W)P(B | W) directly from the given factorization; detects that U, V depend on each other given child W.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 3)* **3.5.1 The Discrete Case** *(Marginalizes discrete joint PMFs to verify conditional distributions.)*

#### 2. GATE DA 2024 – Q.58
*(Compute posterior P(T | S) via Bayes' theorem given P(T^c) = 0.6, P(S | T) = 0.3, and P(S | T^c) = 0.6.)*

* **3.3.1 Conditioning by Partitioning and Law of Total Probability** *(Applies Law of Total Probability P(S) = P(S|T)P(T) + P(S|T^c)P(T^c).)*
* **3.3.2 Bayes's Formula and Odds (Proposition 3.1)** *(Computes posterior P(T | S) via Bayes's formula.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 2)* **2.4.1 Complement, Subset, and Two-Event Addition Rules (Propositions 4.1–4.3)** *(Computes P(T) = 1 - P(T^c) = 0.4.)*

#### 3. GATE DA 2025 – Q.31
*(Compute posterior P(Box-2 | White ball) across three urns using Bayes' formula.)*

* **3.3.1 Conditioning by Partitioning and Law of Total Probability** *(Computes marginal probability of drawing a white ball across Boxes 1, 2, 3.)*
* **3.3.2 Bayes's Formula and Odds (Proposition 3.1)** *(Computes posterior P(Box-2 | White) via Bayes's formula.)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 3)* No external textbook dependencies required.

#### 4. GATE DA 2025 – Q.35
*(Calculate the misclassification probability of a 2-class Bayes classifier given class priors and discrete likelihoods at x.)*

* **3.3.1 Conditioning by Partitioning and Law of Total Probability** *(Computes evidence P(x) = P(y1)P(x|y1) + P(y2)P(x|y2).)*
* **3.3.2 Bayes's Formula and Odds (Proposition 3.1)** *(Computes posterior class probabilities P(y1|x) and P(y2|x).)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.5.1 Minimizing the misclassification rate** *(Selects optimal decision class maximizing posterior and computes Bayes error probability.)*

#### 5. GATE DA 2025 – Q.45
*(Compute P(at least one 1) when 100 fair 6-sided dice are rolled independently.)*

* **3.4.1 Pairwise vs. Mutual Independence (Proposition 4.1)** *(Uses mutual independence of 100 dice throws so P(all 100 dice in {2..6}) = (5/6)^100.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 2)* **2.4.1 Complement, Subset, and Two-Event Addition Rules (Propositions 4.1–4.3)** *(Takes complement 1 - (5/6)^100.)*

#### 6. GATE DA 2026 – Q.57
*(Compute posterior disease probability P(D | +) via Bayes' rule given prevalence 0.30, sensitivity 0.80, and false-positive rate 0.10.)*

* **3.3.1 Conditioning by Partitioning and Law of Total Probability** *(Computes overall positive-test probability P(+) = P(+|D)P(D) + P(+|D^c)P(D^c).)*
* **3.3.2 Bayes's Formula and Odds (Proposition 3.1)** *(Applies Bayes's formula for disease posterior P(D | +).)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 3)* No external textbook dependencies required.

#### 7. GATE DA 2026 – Q.64
*(Find the probability that row-2 sum = 3 and col-3 sum = 3 in a 5x5 i.i.d. Bernoulli(0.5) binary matrix.)*

* **3.3.1 Conditioning by Partitioning and Law of Total Probability** *(Conditions on shared entry A_{2,3} in {0, 1} via Law of Total Probability.)*
* **3.4.1 Pairwise vs. Mutual Independence (Proposition 4.1)** *(Uses conditional independence of remaining row-2 and column-3 entries given A_{2,3}.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.4.1 Binomial Coefficients and Pascal's Identity** *(Counts C(4, k) arrangements of 1s among the remaining 4 row and 4 column entries.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 2)* **2.2.1 Matrix Addition and Multiplication** *(Identifies shared pivot entry A_{2,3} of 5x5 matrix.)*
