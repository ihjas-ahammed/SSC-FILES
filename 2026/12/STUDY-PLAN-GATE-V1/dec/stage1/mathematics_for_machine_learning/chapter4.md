### Questions Covered Solely by [Mathematics for Machine Learning – Chapter 4: Matrix Decompositions]
*(Using existing dependencies: Deisenroth et al. (MML) – Chapters 1–3 + Chapters 1–4 across the other 17 indexed GATE DA books)*

* **2024:** **Q.13**, **Q.35**, **Q.61**
* **2025:** **Q.28**, **Q.37**, **Q.38**, **Q.50**, **Q.52**
* **2026:** **Q.46**, **Q.65**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.13
*(Classify the eigenvalues of the 2x2 real matrix M = [[2, -1], [3, 1]] (complex conjugate pairs).)*

* **4.2.1 Characteristic Polynomial, Eigenvalues, Eigenvectors & Symmetric Matrices** *(Computes characteristic polynomial det(M - lambda I) = lambda^2 - 3 lambda + 5 = 0 yielding complex conjugate eigenvalues.)*
* *(Self-contained in Deisenroth et al. (MML) – Ch. 4)* No external textbook dependencies required.

#### 2. GATE DA 2024 – Q.35
*(Compute det(M^2 + 12M) for the 3x3 matrix M via its eigenvalues and trace/determinant properties.)*

* **4.1.1 Determinants, Laplace Expansion & Matrix Trace** *(Uses det(AB) = det(A) det(B) and eigenvalue product formula for det(M^2 + 12M).)*
* **4.2.1 Characteristic Polynomial, Eigenvalues, Eigenvectors & Symmetric Matrices** *(Uses eigenvalues of M (0 is an eigenvalue -> lambda^2 + 12 lambda has 0 eigenvalue -> det = 0).)*
* *(Self-contained in Deisenroth et al. (MML) – Ch. 4)* No external textbook dependencies required.

#### 3. GATE DA 2024 – Q.61
*(Compute the sum of singular values sum sigma_i for the 5x5 rank-1 matrix M = u u^T where u = [1,2,3,4,5]^T.)*

* **4.5.2 Construction of the SVD** *(Constructs SVD of rank-1 outer product M = u u^T.)*
* **4.5.3 Eigenvalue Decomposition vs. Singular Value Decomposition** *(Relates singular values of symmetric PSD M = u u^T to eigenvalues: sigma_1 = ||u||^2 = 55, sigma_2..5 = 0.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 3)* **3.6.4 Matrices of Rank One** *(Identifies rank-1 matrix u u^T.)*

#### 4. GATE DA 2025 – Q.28
*(Analyze rank, invertibility, and positive eigenvalues of rank-1 update matrix A = I_n + x x^T (||x|| = 1).)*

* **4.1.1 Determinants, Laplace Expansion & Matrix Trace** *(Confirms A = I_n + x x^T has full rank n and nonzero determinant.)*
* **4.2.1 Characteristic Polynomial, Eigenvalues, Eigenvectors & Symmetric Matrices** *(Finds eigenvalues lambda_1 = 1 + x^T x = 2 (eigenvector x) and lambda_{2..n} = 1 (on x^perp), so A^{-1} has positive eigenvalues {1/2, 1}.)*
* **4.4.1 Diagonalizability & Spectral Decomposition** *(Uses spectral symmetry of I_n + x x^T.)*
* *(Self-contained in Deisenroth et al. (MML) – Ch. 4)* No external textbook dependencies required.

#### 5. GATE DA 2025 – Q.37
*(Analyze invertibility, determinant, trace, and rank(A) = rank(A^2) for matrices satisfying A^3 = A.)*

* **4.1.1 Determinants, Laplace Expansion & Matrix Trace** *(Checks det(I) = 1 != 0 counterexample alongside Trace(0) = 0 for A^3 = A.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 2)* **2.6.2 Rank** *(Proves rank(A) = rank(A^2) from A^3 = A.)*

#### 6. GATE DA 2025 – Q.38
*(Analyze invertibility, singular values, determinant, and positive definiteness of Gram matrix A_ij = x_i^T x_j for linearly independent vectors.)*

* **4.1.1 Determinants, Laplace Expansion & Matrix Trace** *(Proves det(X^T X) > 0 for Gram matrix of linearly independent vectors.)*
* **4.2.1 Characteristic Polynomial, Eigenvalues, Eigenvectors & Symmetric Matrices** *(Establishes positive eigenvalues and positive definiteness z^T A z = ||Xz||^2 > 0.)*
* **4.5.3 Eigenvalue Decomposition vs. Singular Value Decomposition** *(Shows 0 is not a singular value of invertible X^T X.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.2.3 Symmetric, Positive Definite Matrices** *(Uses positive-definite symmetric inner product matrix X^T X.)*

#### 7. GATE DA 2025 – Q.50
*(Determine eigenvalues, singular values, determinant, and rank/invertibility of projection A = sum_{i=1}^5 x_i x_i^T in R^{10}.)*

* **4.1.1 Determinants, Laplace Expansion & Matrix Trace** *(Evaluates det(A) = 0 from rank 5 < 10.)*
* **4.2.1 Characteristic Polynomial, Eigenvalues, Eigenvectors & Symmetric Matrices** *(Computes eigenvalues {1 (x5), 0 (x5)} of orthonormal outer-product sum A = sum_{i=1}^5 x_i x_i^T.)*
* **4.5.3 Eigenvalue Decomposition vs. Singular Value Decomposition** *(Identifies symmetric PSD matrix singular values coincide with eigenvalues in {0, 1}.)*
* *(Self-contained in Deisenroth et al. (MML) – Ch. 4)* No external textbook dependencies required.

#### 8. GATE DA 2025 – Q.52
*(Analyze orthogonality, full rank, and complex eigenvalues of norm-preserving matrices satisfying ||Ax||^2 = ||x||^2.)*

* **4.2.1 Characteristic Polynomial, Eigenvalues, Eigenvectors & Symmetric Matrices** *(Uses 2D rotation matrices preserving norms ||Ax|| = ||x|| that possess complex non-real eigenvalues to disprove 'eigenvalues are +-1'.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.4.1 Angles, Orthogonality & Orthogonal Matrices** *(Proves A must be orthogonal and full rank.)*

#### 9. GATE DA 2026 – Q.46
*(Find all t in [-pi, pi] satisfying gamma_1 + gamma_2 + gamma_3 = 1 + sqrt(2) for the 3x3 rotation matrix eigenvalues.)*

* **4.1.1 Determinants, Laplace Expansion & Matrix Trace** *(Applies matrix trace = 1 + 2 cos(t) equal to sum of eigenvalues gamma_1 + gamma_2 + gamma_3 = 1 + sqrt(2).)*
* **4.2.1 Characteristic Polynomial, Eigenvalues, Eigenvectors & Symmetric Matrices** *(Relates eigenvalues to Trace(A) via characteristic polynomial.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 1)* **1.3.4 Trigonometric Identities** *(Solves cos(t) = sqrt(2)/2 on [-pi, pi].)*

#### 10. GATE DA 2026 – Q.65
*(Find max_{x^T x = 1} x^T A x for the centering projection matrix A = I_n - (1/n) 1 1^T.)*

* **4.2.1 Characteristic Polynomial, Eigenvalues, Eigenvectors & Symmetric Matrices** *(Determines eigenvalues {1 (x(n-1)), 0 (x1)} of centering matrix A = I_n - (1/n) 1 1^T.)*
* **4.4.1 Diagonalizability & Spectral Decomposition** *(Applies orthogonal diagonalization to evaluate max_{||x||=1} x^T A x = lambda_max = 1.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.8.2 Projection onto General Subspaces** *(Identifies A as orthogonal projection onto 1^perp.)*
