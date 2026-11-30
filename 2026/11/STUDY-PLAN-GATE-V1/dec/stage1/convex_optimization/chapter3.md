### Questions Covered Solely by [Convex Optimization – Chapter 3: Convex functions]
*(Using existing dependencies: Boyd & Vandenberghe (Convex Optimization) – Chapters 1–2 + Chapters 1–3 across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** **Q.48**, **Q.51**
* **2026:** *None*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.48
*(Evaluate continuity, differentiability at x = 0, and scaling properties of ReLU(x) = max(0, x).)*

* **3.1.1 Definition** *(Defines convex functions and piecewise-convex max behavior on R.)*
* **3.2.3 Pointwise maximum and supremum** *(Establishes that ReLU(x) = max(0, x), the pointwise maximum of two affine functions, is convex and continuous.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 1)* **1.1.5 Piecewise-Defined Functions** *(Expresses ReLU(x) = max(0, x) as a two-branch piecewise function.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 2)* **2.5.1 Continuity at a Point** *(Verifies continuity everywhere including at the junction x = 0.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 3)* **3.2.5 When Does a Function Not Have a Derivative at a Point?** *(Identifies non-differentiability at the corner x = 0 via unequal left (0) and right (1) derivatives (3.2.4).)*

#### 2. GATE DA 2025 – Q.51
*(Analyze consequences of strict convexity (f''(x) > 0 everywhere on R) on critical points and extrema.)*

* **3.1.3 First-order conditions** *(Uses first-order condition f(y) > f(x) + f'(x)(y - x) for strictly convex functions to show a stationary point x* with f'(x*) = 0 is the unique global minimum.)*
* **3.1.4 Second-order conditions** *(Applies the second-order condition on R: f''(x) > 0 for all x in R implies strict convexity of f.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 3)* **3.3.3 Second- and Higher-Order Derivatives** *(Relates f''(x) > 0 to strictly increasing first derivative f'(x).)*
* *(Existing Dependency — Thomas' Calculus – Ch. 1)* **1.1.6 Increasing and Decreasing Functions** *(Concludes f' is strictly increasing so f'(x) = 0 can occur at most once on R.)*
