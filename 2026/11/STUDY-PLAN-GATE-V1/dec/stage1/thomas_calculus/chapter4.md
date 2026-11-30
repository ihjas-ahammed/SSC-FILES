### Questions Covered Solely by [Thomas' Calculus (14th Edition) – Chapter 4: Applications of Derivatives]
*(Using existing dependencies: Thomas' Calculus – Chapters 1–3 + Chapters 1–4 across the other 17 indexed GATE DA books)*

* **2024:** **Q.15**, **Q.50**
* **2025:** **Q.49**, **Q.51**, **Q.59**
* **2026:** **Q.27**

*Borderline: **GATE DA 2025 – Q.14** (f^{(10)}(0) for (e^x - e^{-x})/2) remains borderline until exponential derivatives in **Chapter 7**.*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.15
*(Identify the extremum type (local minimum) when twice-differentiable f satisfies f'(x*) = 0 and f''(x*) > 0.)*

* **4.4.3 Second Derivative Test for Local Extrema** *(Directly applies the Second Derivative Test: if f'(x*) = 0 and f''(x*) > 0 for twice-differentiable f, then x* is necessarily a local minimum (without guaranteeing global optimality).)*
* *(Existing Dependency — Thomas' Calculus – Ch. 3)* **3.3.3 Second- and Higher-Order Derivatives** *(Computes first and second derivatives.)*

#### 2. GATE DA 2024 – Q.50
*(Classify local maxima and minima of f(x) = x^4/4 - 2x^3/3 - 3x^2/2 + 1 at critical points x = 0, 3, -1.)*

* **4.1.1 Local (Relative) Extreme Values** *(Defines local maximum and local minimum values of polynomial f(x) = x^4/4 - 2x^3/3 - 3x^2/2 + 1.)*
* **4.1.2 Finding Extrema** *(Finds critical points via f'(x) = x(x^2 - 2x - 3) = x(x - 3)(x + 1) = 0 => x in {-1, 0, 3}.)*
* **4.3.2 First Derivative Test for Local Extrema** *(Confirms sign changes of f' around -1, 0, 3.)*
* **4.4.3 Second Derivative Test for Local Extrema** *(Evaluates f''(x) = 3x^2 - 4x - 3 at x=0 (f''=-3 < 0 => local max), x=3 (f''=12 > 0 => local min), and x=-1 (f''=4 > 0 => local min).)*
* *(Existing Dependency — Thomas' Calculus – Ch. 3)* **3.3.1 Powers, Multiples, Sums, and Differences** *(Differentiates polynomial terms.)*

#### 3. GATE DA 2025 – Q.49
*(Determine global maximum/minimum of cubic f(x) and minimum of f'(x) on the closed interval [-8, 0].)*

* **4.1.2 Finding Extrema** *(Applies Closed Interval Method on [-8, 0]: compares values of cubic f(x) at endpoints x=-8, 0 and interior critical points x=-5, -2 (f'(x) = x^2 + 7x + 10 = 0).)*
* **4.3.1 Increasing Functions and Decreasing Functions** *(Tracks increasing/decreasing intervals of f(x) on [-8, 0].)*
* **4.4.3 Second Derivative Test for Local Extrema** *(Applies Second Derivative / vertex check f''(x) = 2x + 7 = 0 => minimum of f'(x) occurs at x = -7/2.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 3)* **3.3.1 Powers, Multiples, Sums, and Differences** *(Differentiates cubic f(x) and f'(x).)*

#### 4. GATE DA 2025 – Q.51
*(Analyze consequences of strict convexity (f''(x) > 0 everywhere on R) on critical points and extrema.)*

* **4.2.2 The Mean Value Theorem** *(Uses Mean Value Theorem / Rolle's Theorem consequences for strictly monotone f'.)*
* **4.3.1 Increasing Functions and Decreasing Functions** *(Uses f''(x) > 0 => f'(x) is strictly increasing across R.)*
* **4.4.1 Concavity** *(Connects f''(x) > 0 to strictly upward concavity.)*
* **4.4.3 Second Derivative Test for Local Extrema** *(Shows any critical point f'(x) = 0 is a unique local and global minimum.)*
* *(Existing Dependency — Boyd & Vandenberghe (Convex Optimization) – Ch. 3)* **3.1.3 First-order conditions** *(Applies strict convexity first-order inequality.)*
* *(Existing Dependency — Boyd & Vandenberghe (Convex Optimization) – Ch. 3)* **3.1.4 Second-order conditions** *(Connects f'' > 0 to strict convexity.)*

#### 5. GATE DA 2025 – Q.59
*(Compute f(1) - f(0) given |f(x) - f(y)| <= (x - y)^2 using derivative/MVT or limit arguments.)*

* **4.2.4 Mathematical Consequences** *(Uses MVT Corollary 1: since |f(x)-f(y)|<= (x-y)^2 implies f'(x) = 0 for all x in R, f must be constant on R, so f(1) - f(0) = 0.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 3)* **3.1.2 Rates of Change: Derivative at a Point** *(Computes f'(x) = 0 from difference quotient limit.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 2)* **2.2.7 The Sandwich Theorem** *(Bounds difference quotient via Sandwich Theorem.)*

#### 6. GATE DA 2026 – Q.27
*(Analyze roots and local max/min of cubic f(x) = x^3 - 3x^2 + 2 on (-1, 3].)*

* **4.1.1 Local (Relative) Extreme Values** *(Evaluates local extrema at critical points x=0 (local max) and x=2 (local min) on (-1, 3].)*
* **4.3.2 First Derivative Test for Local Extrema** *(Uses First Derivative Test (f'(x) = 3x(x - 2)) to check signs on (-1, 0), (0, 2), and (2, 3].)*
* **4.4.3 Second Derivative Test for Local Extrema** *(Confirms concavity and extrema at 0 and 2 using f''(x) = 6x - 6 (and checks root f(1) = 0 plus sign changes).)*
* *(Existing Dependency — Thomas' Calculus – Ch. 2)* **2.5.4 Intermediate Value Theorem for Continuous Functions** *(Uses Intermediate Value Theorem on (-1, 0] to count roots of cubic.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 3)* **3.3.1 Powers, Multiples, Sums, and Differences** *(Differentiates x^3 - 3x^2 + 2.)*
