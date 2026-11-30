### Questions Covered Solely by [Introduction to Linear Algebra (4th Edition) – Chapter 6: Eigenvalues and Eigenvectors]
*(Using existing dependencies: Gilbert Strang (Linear Algebra) – Chapters 1–5 + Chapters 1–6 across the other 17 indexed GATE DA books)*

* **2024:** **Q.13**, **Q.35**, **Q.61**
* **2025:** **Q.28**, **Q.37**, **Q.38**, **Q.50**, **Q.52**
* **2026:** **Q.46**, **Q.65**

*Borderline: **GATE DA 2025 – Q.60** (1/n sum (u^T x^{(i)})^2 = lambda_1 = 100) uses Rayleigh quotient maximization (`6.4–6.5`) once covariance eigenvector directions from **Han & Kamber Ch. 3.4.3** are paired with formal PCA derivations (**MML Ch. 10** / **Bishop Ch. 12**).*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.13
*(Classify the eigenvalues of the 2x2 real matrix M = [[2, -1], [3, 1]] (complex conjugate pairs).)*

* **6.1.2 The Equation for the Eigenvalues** *(Solves characteristic polynomial det(M - lambda I) = lambda^2 - 3 lambda + 5 = 0.)*
* **6.1.4 Imaginary Eigenvalues** *(Identifies negative discriminant (9 - 20 < 0) yielding complex conjugate eigenvalues (3 +- i sqrt(11))/2.)*
* *(Self-contained in Gilbert Strang (Linear Algebra) – Ch. 6)* No external textbook dependencies required.

#### 2. GATE DA 2024 – Q.35
*(Compute det(M^2 + 12M) for the 3x3 matrix M via its eigenvalues and trace/determinant properties.)*

* **6.1.2 The Equation for the Eigenvalues** *(Finds eigenvalues of 3x3 M (0 is an eigenvalue -> factor lambda + 12 or direct polynomial) to map lambda_i -> lambda_i^2 + 12 lambda_i.)*
* **6.1.3 Good News, Bad News (Trace and Determinant)** *(Uses det(A) = product of eigenvalues (det(M^2 + 12M) = det(M) det(M + 12I) = 0).)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 5)* **5.1.2 The Properties of the Determinant (Rules 4–10)** *(Applies det(AB) = det(A)det(B).)*

#### 3. GATE DA 2024 – Q.61
*(Compute the sum of singular values sum sigma_i for the 5x5 rank-1 matrix M = u u^T where u = [1,2,3,4,5]^T.)*

* **6.7.2 The Bases and the SVD (A = U Sigma V^T)** *(Computes SVD singular values of rank-1 symmetric PSD matrix M = u u^T: sigma_1 = ||u||_2^2 = 1+4+9+16+25 = 55 and sigma_2..5 = 0.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 3)* **3.6.4 Matrices of Rank One** *(Identifies u u^T as rank-1.)*

#### 4. GATE DA 2025 – Q.28
*(Analyze rank, invertibility, and positive eigenvalues of rank-1 update matrix A = I_n + x x^T (||x|| = 1).)*

* **6.1.1 Eigenvalues and Eigenvectors** *(Determines eigenvalues of A = I_n + x x^T (||x||=1): lambda_1 = 2 along x, lambda_2..n = 1 on x^perp.)*
* **6.5.2 Energy-Based Definition (x^T A x > 0)** *(Shows A is positive definite (x^T A x > 0) so A and A^{-1} have only strictly positive eigenvalues (no negative eigenvalues) and rank n.)*
* *(Self-contained in Gilbert Strang (Linear Algebra) – Ch. 6)* No external textbook dependencies required.

#### 5. GATE DA 2025 – Q.37
*(Analyze invertibility, determinant, trace, and rank(A) = rank(A^2) for matrices satisfying A^3 = A.)*

* **6.1.1 Eigenvalues and Eigenvectors** *(Examines eigenvalues in {0, 1, -1} satisfying lambda^3 = lambda alongside A = 0, I counterexamples.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 3)* **3.3.2 The Pivot Columns and Special Solutions** *(Verifies rank(A) = rank(A^2).)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 5)* **5.1.1 Rules 1–3 for Determinants** *(Uses det(I) = 1 != 0.)*

#### 6. GATE DA 2025 – Q.38
*(Analyze invertibility, singular values, determinant, and positive definiteness of Gram matrix A_ij = x_i^T x_j for linearly independent vectors.)*

* **6.5.1 Tests for Positive Definiteness** *(Establishes Gram matrix A = X^T X is strictly positive definite when columns of X are linearly independent.)*
* **6.7.2 The Bases and the SVD (A = U Sigma V^T)** *(Uses sigma_i(X^T X) = sigma_i(X)^2 > 0 so 0 is not a singular value and A is invertible with det(A) > 0.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 5)* **5.1.2 The Properties of the Determinant (Rules 4–10)** *(Uses det(A) > 0.)*

#### 7. GATE DA 2025 – Q.50
*(Determine eigenvalues, singular values, determinant, and rank/invertibility of projection A = sum_{i=1}^5 x_i x_i^T in R^{10}.)*

* **6.4.1 Real Eigenvalues and Orthogonal Eigenvectors** *(Establishes symmetric rank-5 matrix A = sum_{i=1}^5 x_i x_i^T has real orthogonal eigenvectors with eigenvalues {1 (x5), 0 (x5)}.)*
* **6.7.2 The Bases and the SVD (A = U Sigma V^T)** *(Uses symmetric PSD equivalence: singular values sigma_i = |lambda_i| = lambda_i in {0, 1}, while rank 5 < 10 implies det(A) = 0 and non-invertible.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 5)* **5.1.2 The Properties of the Determinant (Rules 4–10)** *(Concludes det(A) = 0 from zero eigenvalues / rank deficiency.)*

#### 8. GATE DA 2025 – Q.52
*(Analyze orthogonality, full rank, and complex eigenvalues of norm-preserving matrices satisfying ||Ax||^2 = ||x||^2.)*

* **6.1.4 Imaginary Eigenvalues** *(Uses 2D rotation matrices satisfying ||Ax|| = ||x|| that possess complex eigenvalues e^{+- i theta} to falsify 'eigenvalues are +-1'.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 4)* **4.4.1 Orthogonal Vectors and Orthogonal Matrices Q** *(Proves ||Ax||^2 = ||x||^2 <=> A^T A = I (orthogonal and full rank).)*

#### 9. GATE DA 2026 – Q.46
*(Find all t in [-pi, pi] satisfying gamma_1 + gamma_2 + gamma_3 = 1 + sqrt(2) for the 3x3 rotation matrix eigenvalues.)*

* **6.1.3 Good News, Bad News (Trace and Determinant)** *(Applies Trace(M) = sum of eigenvalues: gamma_1 + gamma_2 + gamma_3 = 1 + 2 cos(t) = 1 + sqrt(2) => t in {pi/4, -pi/4}.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 1)* **1.3.4 Trigonometric Identities** *(Solves cos(t) = sqrt(2)/2 on [-pi, pi].)*

#### 10. GATE DA 2026 – Q.65
*(Find max_{x^T x = 1} x^T A x for the centering projection matrix A = I_n - (1/n) 1 1^T.)*

* **6.4.1 Real Eigenvalues and Orthogonal Eigenvectors** *(Identifies symmetric matrix A = I_n - (1/n) 1 1^T has eigenvalues {1 (x(n-1)), 0 (x1)}.)*
* **6.5.2 Energy-Based Definition (x^T A x > 0)** *(Applies Rayleigh quotient bound max_{||x||=1} x^T A x = lambda_max = 1.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 4)* **4.2.2 Projection Onto a Subspace** *(Interprets A as orthogonal projection matrix.)*
