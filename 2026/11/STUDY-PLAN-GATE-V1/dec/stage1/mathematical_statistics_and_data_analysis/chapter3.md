### Questions Covered Solely by [Mathematical Statistics and Data Analysis (3rd Edition) – Chapter 3: Joint Distributions]
*(Using existing dependencies: John A. Rice (Math Stats) – Chapters 1–2 + Chapters 1–3 across the other 17 indexed GATE DA books)*

* **2024:** **Q.24**, **Q.56**
* **2025:** *None*
* **2026:** *None*

*Borderline: **GATE DA 2024 – Q.59** (E[Y | X=1.5]) uses continuous conditional density (`3.5.2`), while integrating y * f_{Y|X}(y|1.5) requires Conditional Expectation (**Chapter 4**) and Definite Integration (**Thomas Ch. 5**).*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.24
*(Test conditional independence statements from the joint factorization P(U,V,W,X,Y) = P(U)P(V)P(W|U,V)P(X|W)P(Y|W).)*

* **3.2.1 Joint Frequency Function & Marginal Frequency Functions** *(Computes marginal PMFs by summing out unobserved discrete variables in P(U,V,W,X,Y).)*
* **3.4.1 Factorization of Joint Distributions & Independence** *(Tests factorization criteria for independence.)*
* **3.5.1 The Discrete Case** *(Evaluates discrete conditional probabilities given W to verify U, V are dependent given W while X, Y are conditionally independent.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 3)* **3.5.2 Conditional Independence and Laplace's Rule of Succession** *(Applies conditional independence definitions.)*

#### 2. GATE DA 2024 – Q.56
*(Compute P(X >= Y) for independent continuous random variables X ~ Uniform[1, 3] and Y ~ Uniform[2, 4].)*

* **3.3.1 Joint Density Function & Marginal Densities** *(Models joint PDF f_{X,Y}(x,y) = 1/4 over the square [1, 3] x [2, 4].)*
* **3.4.1 Factorization of Joint Distributions & Independence** *(Multiplies uniform marginals f_X * f_Y using independence of X and Y.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 2)* **2.2 Continuous Random Variables** *(Defines Uniform density on an interval.)*
* *(General Math/CS Dependency)* Elementary geometry: area of triangle {2 <= y <= x <= 3} is 1/2 out of total area 4 => P = 1/8 = 0.125.
