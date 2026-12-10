### Questions Covered Solely by [Mathematics for Machine Learning – Chapter 2: Linear Algebra]
*(Using existing dependencies: Deisenroth et al. (MML) – Chapter 1 + Chapters 1–2 across the other 17 indexed GATE DA books)*

* **2024:** **Q.47**, **Q.48**
* **2025:** *None*
* **2026:** **Q.64**

*Borderline: **GATE DA 2025 – Q.12** (elimination complexity on upper triangular matrix via `2.3.2`, `2.3.4`) formally outputs Big-O notation from Wave 3 (**CLRS / Goodrich / Rosen Ch. 3**); **GATE DA 2025 – Q.37** and **Q.38** fit Chapter 2 (`2.6.2`, `2.7.3`), except one MSQ option in each mentions Determinants / Singular Values (**Chapter 4**).*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.47
*(Select which parametrized/equation-defined subsets of R^3 form vector subspaces.)*

* **2.4.3 Vector Subspaces** *(Applies vector subspace axioms (zero vector inclusion, closure under linear combinations).)*
* **2.8.1 Affine Subspaces** *(Distinguishes linear subspaces (homogeneous equations passing through origin) from affine offsets (5x1 + 2x3 + 4 = 0).)*
* *(Existing Dependency — Boyd & Vandenberghe (Convex Optimization) – Ch. 2)* **2.1.2 Affine sets** *(Identifies affine sets vs. subspaces passing through 0.)*

#### 2. GATE DA 2024 – Q.48
*(Evaluate existence of matrices M in R^{m x n} and vectors p, q admitting unique, infinite, or no solutions to Mx = p and Mx = q.)*

* **2.3.1 Particular and General Solution** *(Relates particular and general solutions across rectangular systems Mx = p and Mx = q.)*
* **2.6.2 Rank** *(Uses rank bounds (r <= min(m, n)) to test when unique vs. infinite vs. inconsistent systems can coexist.)*
* **2.7.3 Image and Kernel** *(Uses Image and Kernel dimensions: uniqueness for Mx = p implies ker(M) = {0}, ruling out infinite solutions for Mx = q.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 2)* **2.2.2 Breakdown of Elimination** *(Analyzes row reduction pivot counts.)*

#### 3. GATE DA 2026 – Q.64
*(Find the probability that row-2 sum = 3 and col-3 sum = 3 in a 5x5 i.i.d. Bernoulli(0.5) binary matrix.)*

* **2.2.1 Matrix Addition and Multiplication** *(Indexes entries A_{2,j} and A_{i,3} of a 5x5 matrix sharing common pivot element A_{2,3}.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.5.2 Law of Total Probability & Bayes' Rule** *(Uses Law of Total Probability conditioning on shared entry A_{2,3} in {0, 1}.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 2)* **2.1.2 The Binomial Distribution** *(Evaluates Binomial(4, 0.5) counts along the remaining 4 row and column entries.)*
