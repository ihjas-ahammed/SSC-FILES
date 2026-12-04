### Questions Covered Solely by [Pattern Recognition and Machine Learning – Chapter 3: Linear Models for Regression]
*(Using existing dependencies: Christopher Bishop (PRML) – Chapters 1–2 + Chapters 1–3 across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** **Q.34**
* **2026:** **Q.29**, **Q.37**, **Q.55**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.34
*(Compute the least-squares optimal slope w in y = wx for the three 2D points {(-1,1), (2,-5), (3,5)}.)*

* **3.1.1 Maximum likelihood and least squares** *(Formulates least-squares parameter fitting minimizing sum-of-squares error over training pairs.)*
* **3.1.2 Geometry of least squares** *(Relates optimal w to normal equations / orthogonal projection.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.8.1 Projection onto One-Dimensional Subspaces (Lines)** *(Evaluates 1D projection slope w = (x^T y) / (x^T x).)*
* *(Existing Dependency — Thomas' Calculus – Ch. 3)* **3.3.1 Powers, Multiples, Sums, and Differences** *(Sets dE/dw = 0 via derivative power/chain rules.)*

#### 2. GATE DA 2026 – Q.29
*(Compute one Stochastic Gradient Descent parameter update w_{i+1} for objective f_w(x) = wx with eta = 0.10.)*

* **3.1.3 Sequential learning** *(Applies sequential stochastic gradient descent update w^{(i+1)} = w^{(i)} - eta * dE_i/dw.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 3)* **3.3.1 Powers, Multiples, Sums, and Differences** *(Computes derivative of objective w*x with respect to w.)*

#### 3. GATE DA 2026 – Q.37
*(Identify the true bias-variance tradeoff statement regarding L2 regularization in Ridge Regression.)*

* **3.1.4 Regularized least squares** *(Defines Ridge Regression using an L2 weight-decay regularizer.)*
* **3.2.1 Bias-Squared, Variance & Regularization Tradeoff** *(Explains the regularization tradeoff: adding L2 shrinkage typically increases bias while reducing estimator variance.)*
* *(Self-contained in Christopher Bishop (PRML) – Ch. 3)* No external textbook dependencies required.

#### 4. GATE DA 2026 – Q.55
*(Compute the total regularized loss (MAE prediction error + L2 penalty) for Linear Ridge Regression on a single instance.)*

* **3.1.4 Regularized least squares** *(Combines data-fit error with quadratic L2 penalty weight * ||w||_2^2 in Ridge Regression.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.5.5 Loss functions for regression** *(Computes absolute error loss |y_true - y_pred| (MAE).)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.2.1 Dot Product** *(Evaluates y_pred = w^T x and ||w||_2^2 = w^T w.)*
