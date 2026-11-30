### Questions Covered Solely by [Mathematics for Machine Learning – Chapter 9: Linear Regression]
*(Using existing dependencies: Deisenroth et al. (MML) – Chapters 1–8 + Chapters 1–9 across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** **Q.34**
* **2026:** **Q.37**, **Q.55**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.34
*(Compute the least-squares optimal slope w in y = wx for the three 2D points {(-1,1), (2,-5), (3,5)}.)*

* **9.2.1 Maximum Likelihood Estimation** *(Solves ordinary least-squares parameter w = (x^T x)^{-1} x^T y for y = wx on {(-1,1), (2,-5), (3,5)}.)*
* **9.4.1 Geometric Projection Interpretation of Least Squares** *(Interprets least squares geometrically as orthogonal projection onto x.)*
* *(Self-contained in Deisenroth et al. (MML) – Ch. 9)* No external textbook dependencies required.

#### 2. GATE DA 2026 – Q.37
*(Identify the true bias-variance tradeoff statement regarding L2 regularization in Ridge Regression.)*

* **9.2.4 MAP Estimation as Regularization** *(Frames Ridge Regression as MAP estimation with Gaussian prior introducing L2 shrinkage (increasing bias while lowering variance).)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 3)* **3.2.1 Bias-Squared, Variance & Regularization Tradeoff** *(Confirms bias-variance tradeoff.)*

#### 3. GATE DA 2026 – Q.55
*(Compute the total regularized loss (MAE prediction error + L2 penalty) for Linear Ridge Regression on a single instance.)*

* **9.2.4 MAP Estimation as Regularization** *(Combines data-fit error (MAE) and quadratic L2 weight penalty.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 8)* **8.2.2 Loss Function for Training** *(Applies MAE prediction error |y_true - y_pred|.)*
