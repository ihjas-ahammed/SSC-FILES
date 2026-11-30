### Questions Covered Solely by [A First Course in Probability (10th Edition) – Chapter 2: Axioms of Probability]
*(Using existing dependencies: Sheldon Ross (First Course in Probability) – Chapter 1 + Chapters 1–2 across the other 17 indexed GATE DA books)*

* **2024:** **Q.7**, **Q.12**
* **2025:** **Q.4**
* **2026:** **Q.19**, **Q.20**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.7
*(Find the probability of having 2 girls and 1 boy in a 3-child family with equal 1/2 birth probability.)*

* **2.2.1 Sample Space and Events** *(Defines the 8-outcome sample space {B, G}^3 and the target event {2 girls, 1 boy}.)*
* **2.5.1 Uniform Probability Spaces and Combinatorial Examples** *(Applies equally likely probability model P(E) = |E| / |S| = 3/8.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.4.1 Binomial Coefficients and Pascal's Identity** *(Counts C(3, 2) = 3 favorable sequences.)*

#### 2. GATE DA 2024 – Q.12
*(Compute P(T ∩ S) when tossing three fair coins, where T = (>=2 heads) and S = (>=2 tails).)*

* **2.2.1 Sample Space and Events** *(Defines 3-coin toss sample space and events T (>=2 heads) and S (>=2 tails).)*
* **2.2.2 Set Operations (Union, Intersection, Complement, Mutually Exclusive Events)** *(Verifies T and S are mutually exclusive (T intersect S = empty set).)*
* **2.3.1 Relative Frequency Interpretation and Axioms 1–3** *(Applies Axioms 1–3 to assign zero probability to impossible intersection.)*
* **2.4.1 Complement, Subset, and Two-Event Addition Rules (Propositions 4.1–4.3)** *(Evaluates P(empty) = 0 from Proposition 4.1.)*
* *(Self-contained in Sheldon Ross (First Course in Probability) – Ch. 2)* No external textbook dependencies required.

#### 3. GATE DA 2025 – Q.4
*(Determine overlapping set-region values P, Q, R inside a Venn diagram of rectangle (1), triangle (2), and ellipse (3).)*

* **2.2.3 Venn Diagrams and De Morgan's Laws** *(Uses 3-region Venn diagram set overlap partitioning for rectangle, triangle, and ellipse.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 2)* **2.2.1 Union, Intersection, Complement, Difference, and Symmetric Difference** *(Evaluates set intersections across shapes.)*

#### 4. GATE DA 2026 – Q.19
*(Find the probability that the product of elements in a random non-empty subset M of {1, 2, ..., 2026} is even.)*

* **2.4.1 Complement, Subset, and Two-Event Addition Rules (Propositions 4.1–4.3)** *(Applies complement rule P(even product) = 1 - P(all elements odd).)*
* **2.5.1 Uniform Probability Spaces and Combinatorial Examples** *(Uses equally likely probability across all 2^2026 - 1 non-empty subsets.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.4.2 The Binomial Theorem** *(Counts subsets via binomial subset total 2^n.)*
* *(Existing Dependency — Dinesh Khattar (Quant) – Ch. 1)* **1.1.4 Even, Odd, Prime, and Composite Numbers** *(Uses odd-factor product parity.)*

#### 5. GATE DA 2026 – Q.20
*(Find the probability that a uniform non-negative integer solution to n1+n2+n3+n4=20 has all n_i > 0.)*

* **2.5.1 Uniform Probability Spaces and Combinatorial Examples** *(Assigns uniform probability |E| / |S| over all non-negative integer solutions.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.6.1 Positive Integer Solutions (Proposition 6.1)** *(Counts positive solutions C(19, 3).)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.6.2 Nonnegative Integer Solutions (Proposition 6.2 & Stars-and-Bars)** *(Counts non-negative solutions C(23, 3).)*
