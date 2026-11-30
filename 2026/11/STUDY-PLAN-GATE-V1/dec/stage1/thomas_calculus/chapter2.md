### Questions Covered Solely by [Thomas' Calculus (14th Edition) – Chapter 2: Limits and Continuity]
*(Using existing dependencies: Thomas' Calculus – Chapter 1 + Chapters 1–2 across the other 17 indexed GATE DA books)*

* **2024:** **Q.4**
* **2025:** **Q.32**, **Q.59**
* **2026:** *None*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.4
*(Evaluate the infinite sum 2 + 1/2 + 1/3 + 1/4 + 1/8 + 1/9 + 1/16 + 1/27 + ... as two geometric series.)*

* **2.2.3 The Limit Laws** *(Applies sum/linearity of limits to split the series into two convergent sequences of partial sums.)*
* **2.6.1 Finite Limits as x -> +-infinity** *(Evaluates lim_{N->infty} (1/2)^N = 0 and (1/3)^N = 0 for infinite geometric partial sums.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 2)* **2.4.1 Arithmetic and Geometric Progressions and Recurrence Sequences** *(Provides the finite and infinite geometric progression formulas sum r^k = 1/(1 - r).)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 2)* **2.4.3 Closed-Form Sums and Double Summations** *(Derives closed-form geometric summation identities.)*

#### 2. GATE DA 2025 – Q.32
*(Evaluate the limit as t -> +infty of sqrt(t^2 + t) - t by rationalizing.)*

* **2.2.3 The Limit Laws** *(Applies limit laws after algebraic rationalization of sqrt(t^2 + t) - t.)*
* **2.6.1 Finite Limits as x -> +-infinity** *(Evaluates finite limit as t -> +infty by dividing numerator and denominator by t.)*
* **2.6.2 Limits at Infinity of Rational Functions** *(Identifies dominant leading terms inside rational/radical expressions as t -> +infty.)*
* *(General Math/CS Dependency)* Rationalizing conjugates: (sqrt(t^2+t) - t) = t / (sqrt(t^2+t) + t).

#### 3. GATE DA 2025 – Q.59
*(Compute f(1) - f(0) given the Holder/Lipschitz condition |f(x) - f(y)| <= (x - y)^2 for all x, y in R.)*

* **2.2.7 The Sandwich Theorem** *(Applies the Sandwich Theorem to bound 0 <= |f(1) - f(0)| <= 1/n from the n-subinterval triangle inequality sum.)*
* **2.6.1 Finite Limits as x -> +-infinity** *(Evaluates lim_{n->infty} 1/n = 0 to prove |f(1) - f(0)| = 0 without needing derivatives or MVT.)*
* *(General Math/CS Dependency)* Triangle inequality across an n-partition of [0, 1].
