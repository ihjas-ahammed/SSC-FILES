### Questions Covered Solely by [Mathematics for Machine Learning – Chapter 5: Vector Calculus]
*(Using existing dependencies: Deisenroth et al. (MML) – Chapters 1–4 + Chapters 1–5 across the other 17 indexed GATE DA books)*

* **2024:** **Q.15**, **Q.50**
* **2025:** **Q.42**
* **2026:** **Q.27**

*Borderline: **GATE DA 2025 – Q.14** uses `5.1.1` Taylor series of sinh(x) = (e^x - e^{-x})/2 to read off f^{(10)}(0) = 0 directly from odd-power Taylor expansion!*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.15
*(Identify the extremum type (local minimum) when twice-differentiable f satisfies f'(x*) = 0 and f''(x*) > 0.)*

* **5.1.2 Differentiation Rules** *(Applies single-variable first and second derivatives.)*
* **5.7.1 Hessian Matrix & Second-Order Partial Derivatives** *(Relates strictly positive second derivative (1D Hessian > 0) at stationary point f'(x*) = 0 to local minimum.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 4)* **4.4.3 Second Derivative Test for Local Extrema** *(Applies Second Derivative Test for local minimum.)*

#### 2. GATE DA 2024 – Q.50
*(Classify local maxima and minima of f(x) = x^4/4 - 2x^3/3 - 3x^2/2 + 1 at critical points x = 0, 3, -1.)*

* **5.1.2 Differentiation Rules** *(Differentiates polynomial f(x) to locate stationary points x in {-1, 0, 3}.)*
* **5.7.1 Hessian Matrix & Second-Order Partial Derivatives** *(Tests sign of f''(x) at each stationary point.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 4)* **4.4.3 Second Derivative Test for Local Extrema** *(Classifies local maxima and minima.)*

#### 3. GATE DA 2025 – Q.42
*(Compute partial derivatives dy/da and dy/df via backpropagation in a 2-input ReLU neural network.)*

* **5.2.1 Basic Rules of Partial Differentiation** *(Computes partial derivatives of ReLU weighted sums with respect to parameters a and f.)*
* **5.2.2 Chain Rule** *(Applies multivariable chain rule through intermediate ReLU hidden nodes (note lower ReLU has input u*b + v*d = 2 - 3 = -1 < 0, shutting off dy/df = 0!).)*
* **5.6.1 Gradients in a Deep Network** *(Applies reverse-mode backpropagation through the computational graph of the neural network.)*
* *(Self-contained in Deisenroth et al. (MML) – Ch. 5)* No external textbook dependencies required.

#### 4. GATE DA 2026 – Q.27
*(Analyze roots and local max/min of cubic f(x) = x^3 - 3x^2 + 2 on (-1, 3].)*

* **5.1.2 Differentiation Rules** *(Differentiates cubic f(x) = x^3 - 3x^2 + 2.)*
* **5.7.1 Hessian Matrix & Second-Order Partial Derivatives** *(Evaluates second derivative signs at x = 0 and x = 2.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 4)* **4.4.3 Second Derivative Test for Local Extrema** *(Determines local extrema on (-1, 3].)*
