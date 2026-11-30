### Questions Covered Solely by [Introduction to Linear Algebra (4th Edition) – Chapter 5: Determinants]
*(Using existing dependencies: Gilbert Strang (Linear Algebra) – Chapters 1–4 + Chapters 1–5 across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** **Q.37**, **Q.38**
* **2026:** *None*

*Borderline: **GATE DA 2024 – Q.35** (det(M^2 + 12M)) can be computed directly via cofactor/row reduction (`5.1`, `5.2.3`) after squaring M and computing M^2 + 12M explicitly (or faster via **Chapter 6** eigenvalues / **MML Ch. 4**).*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.37
*(Analyze invertibility, determinant, trace, and rank(A) = rank(A^2) for matrices satisfying A^3 = A.)*

* **5.1.1 Rules 1–3 for Determinants** *(Uses det(I) = 1 != 0 to disprove 'Determinant of A is 0' for A^3 = A (counterexample A = I).)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 3)* **3.3.2 The Pivot Columns and Special Solutions** *(Proves rank(A) = rank(A^2) from A^3 = A.)*

#### 2. GATE DA 2025 – Q.38
*(Analyze invertibility, singular values, determinant, and positive definiteness of Gram matrix A_ij = x_i^T x_j for linearly independent vectors.)*

* **5.1.2 The Properties of the Determinant (Rules 4–10)** *(Uses invertibility => det(A) != 0 for positive-definite Gram matrix A = X^T X.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 4)* **4.3.1 Minimizing the Error** *(Proves X^T X is invertible for independent columns.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 4)* **4.5.3 Eigenvalue Decomposition vs. Singular Value Decomposition** *(Confirms positive singular values.)*
