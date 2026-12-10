### Questions Covered Solely by [Introduction to Linear Algebra (4th Edition) – Chapter 4: Orthogonality]
*(Using existing dependencies: Gilbert Strang (Linear Algebra) – Chapters 1–3 + Chapters 1–4 across the other 17 indexed GATE DA books)*

* **2024:** **Q.49**
* **2025:** **Q.25**, **Q.34**, **Q.38**
* **2026:** **Q.11**, **Q.22**, **Q.52**, **Q.65**

*Borderline: **GATE DA 2025 – Q.52** uses orthogonal matrices Q^T Q = I (`4.4.1`) for ||Ax||^2 = ||x||^2 and full rank, while disproving option (C) on eigenvalues awaits **Chapter 6** (`6.1.4`) (already resolved in Wave 4 via **MML Ch. 4.2**).*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.49
*(Analyze nullspace dimension and idempotence (M^2 = M, M^3 = M) for an orthogonal projection matrix M onto U in R^3.)*

* **4.1.2 Orthogonal Complements** *(Identifies nullspace of projection matrix onto U as orthogonal complement U^perp.)*
* **4.2.2 Projection Onto a Subspace** *(Derives projection matrix M = A(A^T A)^{-1} A^T onto subspace U satisfying M^2 = M and M^3 = M.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 3)* **3.6.3 The Big Picture (Fundamental Theorem of Linear Algebra, Part 1)** *(Computes dim N(M) = 3 - dim(U).)*

#### 2. GATE DA 2025 – Q.25
*(Assess statements on uniqueness, orthogonality, and linear independence of orthonormal bases in R^n.)*

* **4.4.1 Orthogonal Vectors and Orthogonal Matrices Q** *(Defines orthogonal matrices Q and orthonormal bases q_1, ..., q_n in R^n (linearly independent but non-unique under rotation/reflection).)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 3)* **3.5.3 A Basis for a Vector Space** *(Distinguishes arbitrary bases from orthonormal bases.)*

#### 3. GATE DA 2025 – Q.34
*(Compute the least-squares optimal slope w in y = wx for the three 2D points {(-1,1), (2,-5), (3,5)}.)*

* **4.2.1 Projection Onto a Line** *(Computes 1D orthogonal projection of y onto x: w = (x^T y) / (x^T x).)*
* **4.3.1 Minimizing the Error** *(Minimizes squared residual error ||Xw - y||^2.)*
* **4.3.3 Fitting a Straight Line** *(Derives normal equation X^T X w = X^T y for line-through-origin fitting.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 3)* **3.1.1 Maximum likelihood and least squares** *(Formulates least-squares objective.)*

#### 4. GATE DA 2025 – Q.38
*(Analyze invertibility, singular values, determinant, and positive definiteness of Gram matrix A_ij = x_i^T x_j for linearly independent vectors.)*

* **4.3.1 Minimizing the Error** *(Identifies Gram matrix A = X^T X of linearly independent columns as symmetric invertible.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 4)* **4.1.1 Determinants, Laplace Expansion & Matrix Trace** *(Verifies nonzero determinant of invertible X^T X.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 4)* **4.5.3 Eigenvalue Decomposition vs. Singular Value Decomposition** *(Shows positive singular values (all non-zero).)*

#### 5. GATE DA 2026 – Q.11
*(Determine the angle between the 1st and 10th principal components produced by PCA.)*

* **4.4.1 Orthogonal Vectors and Orthogonal Matrices Q** *(Uses 90-degree perpendicularity q_1^T q_{10} = 0 of orthonormal principal component vectors.)*
* *(Existing Dependency — Han & Kamber (Data Mining) – Ch. 3)* **3.4.3 Principal Components Analysis** *(Establishes PCA yields mutually orthogonal unit components.)*

#### 6. GATE DA 2026 – Q.22
*(Compute the area of S1 intersect S2 where S1 is the 3D ball x^T x <= 16 and S2 is a 2D subspace of R^3.)*

* **4.4.2 Projections Using Orthogonal Bases: Q Replaces A** *(Represents 2D subspace S2 in orthonormal basis Q so ||Q c||_2^2 = ||c||_2^2 <= 16 (disk of area 16pi).)*
* *(Existing Dependency — Boyd & Vandenberghe (Convex Optimization) – Ch. 2)* **2.2.2 Euclidean balls and ellipsoids** *(Identifies S1 = {x^T x <= 16} as radius-4 Euclidean ball.)*

#### 7. GATE DA 2026 – Q.52
*(Determine symmetry, trace, idempotence, and projection properties of centering matrix M = I_n - (1/n) 1 1^T.)*

* **4.2.2 Projection Onto a Subspace** *(Identifies M = I_n - (1/n) 1 1^T as orthogonal projection matrix onto 1^perp (so M^T = M and M^2 = M).)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 3)* **3.6.4 Matrices of Rank One** *(Decomposes rank-1 projector (1/n) 1 1^T.)*

#### 8. GATE DA 2026 – Q.65
*(Find max_{x^T x = 1} x^T A x for the centering projection matrix A = I_n - (1/n) 1 1^T.)*

* **4.1.2 Orthogonal Complements** *(Decomposes x into span(1) + 1^perp; any unit vector in 1^perp maximizes x^T A x at 1.)*
* **4.2.2 Projection Onto a Subspace** *(Uses projection inequality x^T P x <= ||x||^2 = 1 with equality on range(A) = 1^perp.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 1)* **1.2.2 Lengths and Unit Vectors** *(Uses x^T x = 1 unit norm.)*
