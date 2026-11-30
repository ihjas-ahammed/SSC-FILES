### Questions Covered Solely by [Thomas' Calculus (14th Edition) – Chapter 3: Derivatives]
*(Using existing dependencies: Thomas' Calculus – Chapters 1–2 + Chapters 1–3 across the other 17 indexed GATE DA books)*

* **2024:** **Q.37**
* **2025:** **Q.24**, **Q.34**, **Q.48**, **Q.51**
* **2026:** **Q.29**

*Borderline: **GATE DA 2025 – Q.14** (f(x) = (e^x - e^{-x})/2; find f^{(10)}(0) = 0) follows immediately via odd-function differentiation symmetry (`1.1.7`, `3.3.3`, `3.6.1`), assuming differentiability of e^x from late-transcendental **Chapter 7**.*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.37
*(Determine parameters a, b, c making a piecewise linear-quadratic function f(x) continuous and differentiable on R.)*

* **3.2.4 Differentiable on an Interval; One-Sided Derivatives** *(Matches left-hand and right-hand derivatives at x = -2 and x = 2 for differentiability.)*
* **3.2.6 Differentiable Functions Are Continuous** *(Enforces continuity at x = -2 and x = 2 as a prerequisite for differentiability.)*
* **3.3.1 Powers, Multiples, Sums, and Differences** *(Differentiates the quadratic polynomial ax^2 + bx + c and linear branches -x, x.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 1)* **1.1.5 Piecewise-Defined Functions** *(Defines three-piece domain structure at x < -2, [-2, 2], and x > 2.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 2)* **2.4.1 Approaching a Limit from One Side** *(Computes left and right functional limits at the boundary points x = +-2.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 2)* **2.5.1 Continuity at a Point** *(Sets left limit = right limit = f(+-2) for continuity.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 2)* **2.2 The Idea of Elimination** *(Solves the resulting linear system in a, b, c via elimination.)*

#### 2. GATE DA 2025 – Q.24
*(Check guaranteed differentiability at c of f+-g, f*g, f/g, and f o g + g o f given f:R->R and g:R->(1,infty) differentiable at c.)*

* **3.3.1 Powers, Multiples, Sums, and Differences** *(Uses Sum and Difference Rules ensuring f + g and f - g are differentiable at c.)*
* **3.3.2 Products and Quotients** *(Uses Product and Quotient Rules; since g: R -> (1, infty), g(c) > 1 != 0, so f*g and f/g are always differentiable at c.)*
* **3.6.1 Derivative of a Composite Function** *(Shows (f o g + g o f) need NOT be differentiable at c because differentiability of f at g(c) and g at f(c) is not guaranteed.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 1)* **1.2.1 Sums, Differences, Products, and Quotients** *(Combines functions algebraically via sums, products, and quotients.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 1)* **1.2.2 Composite Functions** *(Defines composite functions f o g and g o f and their evaluation points.)*

#### 3. GATE DA 2025 – Q.34
*(Compute the least-squares optimal slope w in y = wx for the three 2D points {(-1,1), (2,-5), (3,5)}.)*

* **3.3.1 Powers, Multiples, Sums, and Differences** *(Differentiates the univariate quadratic squared-error objective E(w) = sum (w x_i - y_i)^2 with respect to w.)*
* **3.6.1 Derivative of a Composite Function** *(Applies the Chain Rule to each (w x_i - y_i)^2 term to obtain 2 sum x_i(w x_i - y_i) = 0.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 3)* **3.1.1 Maximum likelihood and least squares** *(Formulates least-squares parameter estimation minimizing sum-of-squares error.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 3)* **3.1.2 Geometry of least squares** *(Connects the normal equation to orthogonal 1D projection.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.8.1 Projection onto One-Dimensional Subspaces (Lines)** *(Computes 1D projection w = (x^T y)/(x^T x).)*

#### 4. GATE DA 2025 – Q.48
*(Evaluate continuity, differentiability at x = 0, and scaling properties of ReLU(x) = max(0, x).)*

* **3.2.4 Differentiable on an Interval; One-Sided Derivatives** *(Evaluates one-sided derivatives of ReLU(x) at x = 0: f'_-(0) = 0 != f'_+(0) = 1.)*
* **3.2.5 When Does a Function Not Have a Derivative at a Point?** *(Concludes ReLU has a corner and is not differentiable at x = 0.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 1)* **1.1.5 Piecewise-Defined Functions** *(Writes max(0, x) as a piecewise function (0 for x <= 0, x for x > 0).)*
* *(Existing Dependency — Thomas' Calculus – Ch. 2)* **2.5.1 Continuity at a Point** *(Verifies continuity of ReLU across R including x = 0.)*
* *(Existing Dependency — Boyd & Vandenberghe (Convex Optimization) – Ch. 3)* **3.2.3 Pointwise maximum and supremum** *(Classifies ReLU as the pointwise maximum of affine functions.)*

#### 5. GATE DA 2025 – Q.51
*(Analyze consequences of strict convexity (f''(x) > 0 everywhere on R) on critical points and extrema.)*

* **3.3.3 Second- and Higher-Order Derivatives** *(Interprets f''(x) > 0 everywhere as strict monotonicity of f'(x).)*
* *(Existing Dependency — Boyd & Vandenberghe (Convex Optimization) – Ch. 3)* **3.1.3 First-order conditions** *(Applies strict convexity first-order inequality f(y) > f(x) + f'(x)(y - x).)*
* *(Existing Dependency — Boyd & Vandenberghe (Convex Optimization) – Ch. 3)* **3.1.4 Second-order conditions** *(Identifies f''(x) > 0 for all x as sufficient for strict convexity on R.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 1)* **1.1.6 Increasing and Decreasing Functions** *(Concludes f'(x) = 0 has at most one solution because f' is strictly increasing.)*

#### 6. GATE DA 2026 – Q.29
*(Compute one Stochastic Gradient Descent parameter update w_{i+1} for objective f_w(x) = wx with eta = 0.10.)*

* **3.3.1 Powers, Multiples, Sums, and Differences** *(Differentiates the linear objective f_w(x) = w x with respect to parameter w to obtain gradient x = 10.00.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 3)* **3.1.3 Sequential learning** *(Applies the sequential SGD update w^{(i+1)} = w^{(i)} - eta * dE_i/dw.)*
* *(Existing Dependency — Boyd & Vandenberghe (Convex Optimization) – Ch. 1)* **1.1.2 Solving optimization problems** *(Frames iterative first-order minimization updates.)*
