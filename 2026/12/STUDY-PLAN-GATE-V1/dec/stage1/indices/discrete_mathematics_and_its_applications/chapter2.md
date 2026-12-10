### Questions Covered Solely by [Discrete Mathematics and Its Applications (7th Edition) – Chapter 2: Basic Structures: Sets, Functions, Sequences, Sums, and Matrices]
*(Using existing dependencies: Rosen & Grossman (Discrete Math) – Chapter 1 + Chapters 1–2 across the other 17 indexed GATE DA books)*

* **2024:** **Q.4**
* **2025:** **Q.4**
* **2026:** **Q.19**, **Q.33**, **Q.35**, **Q.62**

*Borderline: **GATE DA 2024 – Q.26** also uses set operations (`2.1.1`, `2.2.1`) paired with Relational Algebra (`Silberschatz Ch. 3`) in Wave 3.*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.4
*(Evaluate the infinite sum 2 + 1/2 + 1/3 + 1/4 + 1/8 + 1/9 + 1/16 + 1/27 + ... as two geometric series.)*

* **2.4.1 Arithmetic and Geometric Progressions and Recurrence Sequences** *(Identifies two interleaved infinite geometric progressions with common ratios 1/2 and 1/3.)*
* **2.4.3 Closed-Form Sums and Double Summations** *(Sums each closed-form infinite geometric series via a/(1 - r).)*
* *(Existing Dependency — Thomas' Calculus – Ch. 2)* **2.6.1 Finite Limits as x -> +-infinity** *(Confirms convergence r^n -> 0 as n -> infinity.)*

#### 2. GATE DA 2025 – Q.4
*(Determine overlapping set-region values P, Q, R inside a Venn diagram of rectangle (1), triangle (2), and ellipse (3).)*

* **2.1.1 Set Notation, Empty Set, Subsets, and Equality of Sets** *(Represents elements inside overlapping sets (rectangle=1, triangle=2, ellipse=3).)*
* **2.2.1 Union, Intersection, Complement, Difference, and Symmetric Difference** *(Evaluates set intersections across pairs and triples of sets to determine regions P, Q, R.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 2)* **2.2.3 Venn Diagrams and De Morgan's Laws** *(Visualizes 3-set region partitioning via Venn diagrams.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.2.2 Set Operations (Union, Intersection, Complement)** *(Interprets set intersection boundaries.)*

#### 3. GATE DA 2026 – Q.19
*(Find the probability that the product of elements in a random non-empty subset M of {1, 2, ..., 2026} is even.)*

* **2.1.2 Size of a Set, Power Sets, and Cartesian Products** *(Uses Power Set cardinality 2^n - 1 (non-empty subsets) and subsets restricted to the 1013 odd integers in {1, ..., 2026}.)*
* *(Existing Dependency — Dinesh Khattar (Quant) – Ch. 1)* **1.1.4 Even, Odd, Prime, and Composite Numbers** *(Uses odd * odd = odd vs. any even factor yielding an even product.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 2)* **2.4.1 Complement, Subset, and Two-Event Addition Rules (Propositions 4.1–4.3)** *(Applies complement rule 1 - P(all chosen elements are odd).)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 2)* **2.5.1 Uniform Probability Spaces and Combinatorial Examples** *(Computes probability on equally likely non-empty subsets.)*

#### 4. GATE DA 2026 – Q.33
*(Count bijections f: {1,2,3,4} -> {1,2,3,4} satisfying the involution property f(f(n)) = n.)*

* **2.3.2 One-to-One (Injective), Onto (Surjective), and Bijective Functions** *(Characterizes bijective (one-to-one and onto) mappings on S = {1, 2, 3, 4}.)*
* **2.3.3 Inverse Functions, Composition, Floor and Ceiling Functions** *(Applies inverse/composition condition f(f(n)) = n (f = f^{-1}: involutions decompose into fixed points and disjoint 2-cycles).)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.4.1 Binomial Coefficients and Pascal's Identity** *(Counts 0-swap (1), 1-swap C(4,2)=6, and 2-disjoint-swap (3) involutions = 10.)*

#### 5. GATE DA 2026 – Q.35
*(Evaluate the double infinite geometric sum sum_{i=0}^infty sum_{j=1}^infty 2^{-i} 3^{-j}.)*

* **2.4.1 Arithmetic and Geometric Progressions and Recurrence Sequences** *(Evaluates geometric series sum_{i=0}^infty 2^{-i} = 2 and sum_{j=1}^infty 3^{-j} = 1/2.)*
* **2.4.3 Closed-Form Sums and Double Summations** *(Factors the separable double infinite summation into the product of two single infinite sums (= 1).)*
* *(Existing Dependency — Thomas' Calculus – Ch. 2)* **2.6.1 Finite Limits as x -> +-infinity** *(Guarantees infinite tail limits 2^{-N}, 3^{-N} -> 0.)*

#### 6. GATE DA 2026 – Q.62
*(Recover the unbiased sample variance (1/99) sum (x_i - x_bar)^2 from pairwise sum (1/2000) sum_{i,j} (x_i - x_j)^2 = 99 (n=100).)*

* **2.4.3 Closed-Form Sums and Double Summations** *(Applies double-summation algebra to expand sum_{i=1}^n sum_{j=1}^n (x_i - x_j)^2 = 2n sum_{i=1}^n (x_i - x_bar)^2.)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)* **2.3.1 Sample mean, sample median, and sample mode** *(Introduces sample mean x_bar in centering.)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)* **2.3.2 Sample variance and sample standard deviation** *(Relates the result to unbiased sample variance (1/99) sum (x_i - x_bar)^2.)*
