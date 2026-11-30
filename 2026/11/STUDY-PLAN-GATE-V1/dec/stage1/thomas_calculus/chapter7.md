### Questions Covered Solely by [Thomas' Calculus (14th Edition) – Chapter 7: Transcendental Functions]
*(Using existing dependencies: Thomas' Calculus – Chapters 1–6 + Chapters 1–7 across the other 17 indexed GATE DA books)*

* **2024:** **Q.33**, **Q.40**, **Q.60**
* **2025:** **Q.14**, **Q.21**, **Q.27**, **Q.41**
* **2026:** **Q.4**, **Q.31**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.33
*(Compute the derivative f'(x) of sigmoid f(x) = 1 / (1 + e^{-x}) at the point where f(x) = 0.4.)*

* **7.3.2 The Derivative and Integral of ex** *(Applies d/dx(e^{-x}) = -e^{-x} alongside Quotient/Chain Rules to differentiate sigmoid f(x) = 1/(1 + e^{-x}), giving f'(x) = f(x)(1 - f(x)) = 0.4 * 0.6 = 0.24.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 3)* **3.6.1 Derivative of a Composite Function** *(Applies Chain Rule to (1 + e^{-x})^{-1}.)*

#### 2. GATE DA 2024 – Q.40
*(Find the recurrence F(n) = F(floor(n/2)) + 1 for worst-case comparisons of binary search on a sorted array of size n.)*

* **7.8.3 Sequential vs. Binary Search** *(Compares binary search logarithmic growth O(lg n) from halving n -> floor(n/2).)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 2)* **2.3.2 Analyzing divide-and-conquer algorithms** *(Sets up exact recurrence F(n) = F(floor(n/2)) + 1.)*

#### 3. GATE DA 2024 – Q.60
*(Evaluate lim_{x -> 0} ln((x^2 + 1) cos x) / x^2 using L'Hopital's Rule and transcendental derivatives.)*

* **7.2.2 The Derivative of y = ln x** *(Differentiates ln(u) via u'/u.)*
* **7.5.1 Indeterminate Form 0/0** *(Applies L'Hopital's Rule twice to 0/0 indeterminate form lim_{x->0} ln((x^2 + 1) cos x) / x^2 (= 1/2).)*
* *(Existing Dependency — Thomas' Calculus – Ch. 3)* **3.5.2 Derivative of the Cosine Function** *(Differentiates cos x and x^2 + 1.)*

#### 4. GATE DA 2025 – Q.14
*(Compute the 10th derivative f^{(10)}(0) of f(x) = (e^x - e^{-x}) / 2 = sinh(x).)*

* **7.3.2 The Derivative and Integral of ex** *(Differentiates e^x and e^{-x} recursively.)*
* **7.7.1 Definitions and Identities** *(Recognizes (e^x - e^{-x})/2 as sinh(x).)*
* **7.7.2 Derivatives and Integrals of Hyperbolic Functions** *(Applies d/dx(sinh x) = cosh x and d/dx(cosh x) = sinh x => 10th derivative at 0 is sinh(0) = 0.)*
* *(Self-contained in Thomas' Calculus – Ch. 7)* No external textbook dependencies required.

#### 5. GATE DA 2025 – Q.21
*(Find exponential rate lambda given P(X >= 2) = 0.25 and E[X] = 1/lambda.)*

* **7.2.3 Properties of Logarithms** *(Applies natural logarithm properties to solve e^{-2 lambda} = 0.25 => lambda = ln(2).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 2)* **2.2.1 The Exponential Density** *(Supplies Exponential survival CDF P(X >= 2) = e^{-2 lambda}.)*

#### 6. GATE DA 2025 – Q.27
*(Identify data structures and orderings for which binary search achieves O(log n) worst-case time.)*

* **7.8.3 Sequential vs. Binary Search** *(Establishes Theta(log n) worst-case complexity for binary search on sorted arrays.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Requires array random access and sorted order.)*

#### 7. GATE DA 2025 – Q.41
*(Find geometric parameter q in P(floor(X) = l) = q^l(1-q) when X ~ Exponential with mean 1/ln(10).)*

* **7.3.3 Laws of Exponents** *(Evaluates e^{-l * ln 10} = (1/10)^l = 0.1^l via exponential-logarithm inverse identities.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 2)* **2.2.1 The Exponential Density** *(Computes Exponential interval probabilities P(l <= X < l+1).)*

#### 8. GATE DA 2026 – Q.4
*(Compare x = n^{log10(m)} and y = m^{log10(n)} for distinct positive real numbers m > n.)*

* **7.3.7 Logarithms with Base a** *(Uses base-10 logarithm identities a^{log10 b} = 10^{log10(a) log10(b)} = b^{log10 a} to prove x = y.)*
* *(Self-contained in Thomas' Calculus – Ch. 7)* No external textbook dependencies required.

#### 9. GATE DA 2026 – Q.31
*(Find the maximum comparisons performed by recursive 3-way binary search on 1000 distinct sorted integers when target is absent.)*

* **7.8.3 Sequential vs. Binary Search** *(Analyzes worst-case logarithmic comparisons floor(log2 1000) + 1 = 10 in binary search.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Traces midpoint comparisons when y is absent.)*
