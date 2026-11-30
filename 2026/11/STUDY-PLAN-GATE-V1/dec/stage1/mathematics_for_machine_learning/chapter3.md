### Questions Covered Solely by [Mathematics for Machine Learning – Chapter 3: Analytic Geometry]
*(Using existing dependencies: Deisenroth et al. (MML) – Chapters 1–2 + Chapters 1–3 across the other 17 indexed GATE DA books)*

* **2024:** **Q.49**, **Q.63**
* **2025:** **Q.22**, **Q.25**, **Q.34**, **Q.55**
* **2026:** **Q.11**, **Q.21**, **Q.22**, **Q.36**, **Q.52**, **Q.55**, **Q.65**

*Borderline: **GATE DA 2025 – Q.52** (||Ax||^2 = ||x||^2 => A orthogonal via `3.4.1`, full rank via `Ch. 2`, and 2D counterexample rotation matrices via `3.9.1` disproving real eigenvalues +-1) avoids Eigenvalues (`Ch. 4`) algebraically, though option (C) explicitly uses the term 'eigenvalues'.*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.49
*(Analyze nullspace dimension and idempotence (M^2 = M, M^3 = M) for an orthogonal projection matrix M onto U in R^3.)*

* **3.6.1 Orthogonal Complement Subspaces** *(Identifies the nullspace of orthogonal projection onto U as orthogonal complement U^perp.)*
* **3.8.2 Projection onto General Subspaces** *(Constructs general subspace projection P_pi = B(B^T B)^{-1} B^T and establishes idempotence M^2 = M => M^3 = M.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 3)* **3.6.3 The Big Picture (Fundamental Theorem of Linear Algebra, Part 1)** *(Applies rank-nullity dim U + dim U^perp = 3.)*

#### 2. GATE DA 2024 – Q.63
*(Find the smallest odd k for which a k-NN classifier (Euclidean distance) assigns label square to the query point (1, 1).)*

* **3.3.1 Metric Spaces, Lengths & Distances between Vectors** *(Computes Euclidean distances ||x_i - q||_2 from query (1, 1) to the five labeled 2D points.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 2)* **2.5.2 Nearest-neighbour methods** *(Applies k-NN classification voting for k = 1, 3, 5.)*

#### 3. GATE DA 2025 – Q.22
*(Evaluate linear score change f(x_n; w_new, b_new) after update w_new = w_old + y_n x_n, b_new = b_old + y_n for y_n = +1.)*

* **3.1.1 Manhattan, Euclidean & p-Norms** *(Uses non-negativity ||x_n||^2 >= 0 of the Euclidean norm.)*
* **3.2.1 Dot Product** *(Evaluates inner product (w_old + x_n)^T x_n = w_old^T x_n + ||x_n||^2.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 1)* **1.2.1 Dot Products** *(Expands dot products.)*

#### 4. GATE DA 2025 – Q.25
*(Assess statements on uniqueness, orthogonality, and linear independence of orthonormal bases in R^n.)*

* **3.4.1 Angles, Orthogonality & Orthogonal Matrices** *(Relates orthogonality u_i^T u_j = 0 to linear independence.)*
* **3.5.1 Orthonormal Vectors & Orthonormal Bases** *(Defines orthonormal bases in R^n and shows non-uniqueness vs. linear independence.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 3)* **3.5.3 A Basis for a Vector Space** *(Characterizes arbitrary bases of R^n.)*

#### 5. GATE DA 2025 – Q.34
*(Compute the least-squares optimal slope w in y = wx for the three 2D points {(-1,1), (2,-5), (3,5)}.)*

* **3.8.1 Projection onto One-Dimensional Subspaces (Lines)** *(Derives optimal slope w = (x^T y) / (x^T x) directly as orthogonal 1D projection of y onto line span(x).)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 3)* **3.1.1 Maximum likelihood and least squares** *(Formulates least-squares regression without bias term.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 3)* **3.1.2 Geometry of least squares** *(Presents the geometry of least-squares projection.)*

#### 6. GATE DA 2025 – Q.55
*(Show nearest-mean quadratic difference f(x) = ||mu_red - x||^2 - ||mu_green - x||^2 reduces to an affine linear function w^T x + b.)*

* **3.1.1 Manhattan, Euclidean & p-Norms** *(Expands squared Euclidean norms ||mu - x||^2.)*
* **3.2.1 Dot Product** *(Uses dot product expansion to eliminate ||x||^2 in ||mu_red - x||^2 - ||mu_green - x||^2 = w^T x + b.)*
* **3.3.1 Metric Spaces, Lengths & Distances between Vectors** *(Compares squared Euclidean distances from x = 0 to class means.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 1)* **1.2.2 Lengths and Unit Vectors** *(Computes Euclidean vector lengths.)*

#### 7. GATE DA 2026 – Q.11
*(Determine the angle between the 1st and 10th principal components produced by PCA.)*

* **3.4.1 Angles, Orthogonality & Orthogonal Matrices** *(Computes angle theta = 90 degrees between mutually orthogonal unit vectors via inner product = 0.)*
* **3.5.1 Orthonormal Vectors & Orthonormal Bases** *(Uses orthonormal basis orthogonality of principal axes.)*
* *(Existing Dependency — Han & Kamber (Data Mining) – Ch. 3)* **3.4.3 Principal Components Analysis** *(Establishes that PCA constructs mutually orthogonal unit principal components.)*

#### 8. GATE DA 2026 – Q.21
*(Evaluate M^2026 where M is a 2x2 planar rotation matrix by angle theta = 2pi/5.)*

* **3.9.1 Rotations in R2** *(Identifies M as a counterclockwise 2D rotation matrix by theta = 2pi/5, so M^k rotates by k*theta and M^5 = I2.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 1)* **1.3.3 Periodicity and Graphs of the Trigonometric Functions** *(Uses 2pi periodicity of cosine and sine.)*
* *(Existing Dependency — Dinesh Khattar (Quant) – Ch. 1)* **1.2.3 Division Algorithm (Dividend, Divisor, Quotient, Remainder)** *(Reduces 2026 = 5 * 405 + 1 via division algorithm so M^{2026} = M^1 = M.)*

#### 9. GATE DA 2026 – Q.22
*(Compute the area of S1 intersect S2 where S1 is the 3D ball x^T x <= 16 and S2 is a 2D subspace of R^3.)*

* **3.1.1 Manhattan, Euclidean & p-Norms** *(Uses Euclidean ball norm x^T x = ||x||_2^2 <= 16 (radius 4).)*
* **3.3.1 Metric Spaces, Lengths & Distances between Vectors** *(Interprets squared length x^T x in R^3.)*
* **3.5.1 Orthonormal Vectors & Orthonormal Bases** *(Selects an orthonormal basis {u1, u2} for the 2D subspace S2 so ||c1 u1 + c2 u2||^2 = c1^2 + c2^2 <= 16 (area 16pi).)*
* *(Existing Dependency — Boyd & Vandenberghe (Convex Optimization) – Ch. 2)* **2.2.2 Euclidean balls and ellipsoids** *(Identifies S1 as a 3D Euclidean ball.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 3)* **3.5.4 Dimension of a Vector Space** *(Uses dimension 2 of subspace S2.)*

#### 10. GATE DA 2026 – Q.36
*(Find the first pair of 3D points merged under Manhattan distance in hierarchical agglomerative clustering.)*

* **3.1.1 Manhattan, Euclidean & p-Norms** *(Defines Manhattan (L1) norm ||u||_1 = sum |u_k|.)*
* **3.3.1 Metric Spaces, Lengths & Distances between Vectors** *(Computes pairwise Manhattan distances d_1(Pi, Pj) among the four 3D points to identify the closest first-merge pair.)*
* *(Existing Dependency — Han & Kamber (Data Mining) – Ch. 2)* **2.4.4 Dissimilarity of Numeric Data: Minkowski Distance** *(Applies L1 Minkowski dissimilarity in data clustering.)*

#### 11. GATE DA 2026 – Q.52
*(Determine symmetry, trace, idempotence, and projection properties of centering matrix M = I_n - (1/n) 1 1^T.)*

* **3.6.1 Orthogonal Complement Subspaces** *(Interprets I_n - (1/n) 1 1^T as projection onto the orthogonal complement span(1)^perp.)*
* **3.8.2 Projection onto General Subspaces** *(Establishes M^2 = M (projection matrix) and symmetry M^T = M (while Trace(M) = n - 1).)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 3)* **3.6.4 Matrices of Rank One** *(Models (1/n) 1 1^T as a rank-1 matrix.)*

#### 12. GATE DA 2026 – Q.55
*(Compute the total regularized loss (MAE prediction error + L2 penalty) for Linear Ridge Regression on a single instance.)*

* **3.1.1 Manhattan, Euclidean & p-Norms** *(Evaluates L2 norm squared ||w||_2^2 for the Ridge regularization penalty.)*
* **3.2.1 Dot Product** *(Evaluates inner product w^T x to compute y_pred.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 3)* **3.1.4 Regularized least squares** *(Combines prediction loss with quadratic weight-decay regularizer.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.5.5 Loss functions for regression** *(Applies absolute error (MAE) loss function |y_true - y_pred|.)*

#### 13. GATE DA 2026 – Q.65
*(Find max_{x^T x = 1} x^T A x for the centering projection matrix A = I_n - (1/n) 1 1^T.)*

* **3.2.1 Dot Product** *(Expands x^T A x = x^T x - (1/n)(1^T x)^2 using dot products.)*
* **3.4.1 Angles, Orthogonality & Orthogonal Matrices** *(Uses orthogonality 1^T x = 0 to maximize x^T A x over ||x|| = 1 (reaching 1).)*
* **3.6.1 Orthogonal Complement Subspaces** *(Recognizes A as projection onto orthogonal complement span(1)^perp.)*
* **3.8.2 Projection onto General Subspaces** *(Relates quadratic form x^T P x <= ||x||^2 = 1 for orthogonal projection matrix A.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 1)* **1.2.2 Lengths and Unit Vectors** *(Uses unit-vector constraint x^T x = 1.)*
