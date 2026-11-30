### Questions Covered Solely by [Convex Optimization – Chapter 8: Geometric problems]
*(Using existing dependencies: Boyd & Vandenberghe (Convex Optimization) – Chapters 1–7 + Chapters 1–8 across the other 17 indexed GATE DA books)*

* **2024:** **Q.17**, **Q.49**, **Q.53**
* **2025:** **Q.53**
* **2026:** **Q.52**, **Q.65**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.17
*(Identify a valid set of support vectors for a hard-margin linear SVM trained on 6 labeled 2D points.)*

* **8.6.1 Linear discrimination** *(Formulates linear discrimination / maximum-margin separating hyperplane between separable positive and negative 2D point classes (support vectors satisfy y_i(w^T x_i + b) = 1).)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 7)* **7.1 Maximum Margin Classifiers** *(Determines exact active support vectors defining the maximum-margin boundary.)*

#### 2. GATE DA 2024 – Q.49
*(Analyze nullspace dimension and idempotence (M^2 = M, M^3 = M) for an orthogonal projection matrix M onto U in R^3.)*

* **8.1.1 Projecting a point on a convex set** *(Characterizes orthogonal projection onto a convex subspace U as a symmetric idempotent linear operator.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 4)* **4.2.2 Projection Onto a Subspace** *(Computes projection matrix nullspace and M^2 = M = M^3.)*

#### 3. GATE DA 2024 – Q.53
*(Determine which of four 2D two-class point datasets (circles vs. squares) are linearly separable by a hyperplane.)*

* **8.6.1 Linear discrimination** *(Tests feasibility of strictly separating finite point sets by an affine hyperplane a^T x + b.)*
* *(Existing Dependency — Boyd & Vandenberghe (Convex Optimization) – Ch. 2)* **2.5.1 Separating hyperplane theorem** *(Applies separating hyperplane criteria to the four 2D point configurations.)*

#### 4. GATE DA 2025 – Q.53
*(Determine hard-margin SVM hyperplane w, b, number of support vectors, and margin on four 2D points.)*

* **8.6.1 Linear discrimination** *(Solves the minimum-norm separating hyperplane (hard-margin linear SVM) between {(2,0),(0,2),(2,2)} and {(0,0)}.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 7)* **7.1 Maximum Margin Classifiers** *(Computes exact w, b, margin sqrt(2), and active support vectors.)*

#### 5. GATE DA 2026 – Q.52
*(Determine symmetry, trace, idempotence, and projection properties of centering matrix M = I_n - (1/n) 1 1^T.)*

* **8.1.1 Projecting a point on a convex set** *(Characterizes centering matrix M = I_n - (1/n) 1 1^T as Euclidean projection onto 1^perp.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.8.2 Projection onto General Subspaces** *(Verifies symmetry, projection idempotence M^2 = M, and trace n - 1.)*

#### 6. GATE DA 2026 – Q.65
*(Find max_{x^T x = 1} x^T A x for the centering projection matrix A = I_n - (1/n) 1 1^T.)*

* **8.1.1 Projecting a point on a convex set** *(Uses projection onto 1^perp to maximize x^T A x = ||Pi_{1^perp}(x)||^2 <= 1 over unit vectors ||x|| = 1.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.4.1 Angles, Orthogonality & Orthogonal Matrices** *(Achieves maximum 1 for unit vectors orthogonal to 1.)*
