### Questions Covered Solely by [Introduction to Linear Algebra (4th Edition) – Chapter 8: Applications]
*(Using existing dependencies: Gilbert Strang (Linear Algebra) – Chapters 1–7 + Chapters 1–8 across the other 17 indexed GATE DA books)*

* **2024:** **Q.65**
* **2025:** **Q.60**
* **2026:** **Q.11**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.65
*(Compute Cov(X, Y) for two fair coin toss indicators X (both heads) and Y (at least one head).)*

* **8.6.2 Mean and Variance** *(Computes variance and covariance relations for Bernoulli indicator random variables.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.3.1 Axioms of Probability Measures** *(Assigns probabilities over two coin outcomes.)*

#### 2. GATE DA 2025 – Q.60
*(Find the maximum projected variance (1/n) sum (u^T x^{(i)})^2 = lambda_1 = 100 for zero-mean data whose covariance eigenvalues are lambda_i = 100^{2-i}.)*

* **8.6.3 The Covariance Matrix** *(Expresses the sample covariance matrix C = (1/n) X X^T of centered dataset D and relates quadratic form u^T C u to projected variance (1/n) sum (u^T x^{(i)})^2.)*
* **8.6.4 Principal Component Analysis** *(Identifies the first principal component unit vector u maximizing variance as the dominant eigenvector of C, attaining lambda_1 = 100^{2-1} = 100.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 6)* **6.4.3 All Symmetric Matrices are Diagonalizable (Spectral Theorem)** *(Uses orthogonal diagonalization C = Q Lambda Q^T to maximize u^T C u over unit vectors u^T u = 1.)*

#### 3. GATE DA 2026 – Q.11
*(Determine the angle (90 degrees) between the first and tenth principal components from PCA dimensionality reduction (100 to 10).)*

* **8.6.4 Principal Component Analysis** *(Explains Principal Component Analysis orthogonal axes via eigenvectors of covariance matrix -> 90-degree angle between 1st and 10th PCs.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 6)* **6.4.1 Real Eigenvalues and Orthogonal Eigenvectors** *(Uses orthogonal eigenvectors of symmetric covariance matrices.)*
