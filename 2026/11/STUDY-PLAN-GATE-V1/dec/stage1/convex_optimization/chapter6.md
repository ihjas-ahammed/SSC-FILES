### Questions Covered Solely by [Convex Optimization – Chapter 6: Approximation and fitting]
*(Using existing dependencies: Boyd & Vandenberghe (Convex Optimization) – Chapters 1–5 + Chapters 1–6 across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** **Q.34**
* **2026:** **Q.55**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.34
*(Compute the least-squares optimal slope w in y = wx for the three 2D points {(-1,1), (2,-5), (3,5)}.)*

* **6.1.1 Basic norm approximation problem** *(Models y = wx fitting over {(x_i, y_i)} as an L2 norm approximation min ||Xw - y||_2.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.8.1 Projection onto One-Dimensional Subspaces (Lines)** *(Solves 1D orthogonal projection w = (x^T y) / (x^T x).)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 3)* **3.1.1 Maximum likelihood and least squares** *(Solves least-squares normal equations.)*

#### 2. GATE DA 2026 – Q.55
*(Compute the total regularized loss (MAE prediction error + L2 penalty) for Linear Ridge Regression on a single instance.)*

* **6.1.1 Basic norm approximation problem** *(Formulates L1-norm (MAE) prediction residual approximation.)*
* **6.3.2 Regularization** *(Combines data residual error with quadratic L2 Tikhonov/Ridge regularization weight * ||w||_2^2.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 3)* **3.1.4 Regularized least squares** *(Evaluates L2 regularized linear regression loss.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.5.5 Loss functions for regression** *(Defines absolute error loss.)*
