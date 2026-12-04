### Questions Covered Solely by [Thomas' Calculus (14th Edition) – Chapter 5: Integrals]
*(Using existing dependencies: Thomas' Calculus – Chapters 1–4 + Chapters 1–5 across the other 17 indexed GATE DA books)*

* **2024:** **Q.56**, **Q.59**
* **2025:** *None*
* **2026:** *None*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.56
*(Compute P(X >= Y) for independent continuous random variables X ~ Uniform[1, 3] and Y ~ Uniform[2, 4].)*

* **5.3.4 Area Under the Graph of a Nonnegative Function** *(Interprets P(X >= Y) for uniform densities on [1, 3] x [2, 4] as normalized area under y = x bounded by y >= 2.)*
* **5.6.3 Areas Between Curves** *(Computes exact area (1/2) * 1 * 1 = 1/2 between curves y = x and y = 2 on [2, 3].)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 3)* **3.3.1 Joint Density Function & Marginal Densities** *(Sets up uniform joint density f_{X,Y} = 1/4.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 3)* **3.4.1 Factorization of Joint Distributions & Independence** *(Uses independence of X and Y.)*

#### 2. GATE DA 2024 – Q.59
*(Compute conditional expectation E[Y | X = 1.5] from joint PDF f_{X,Y}(x,y) = 2xy on 0 < y < x < 2.)*

* **5.3.3 Properties of Definite Integrals** *(Integrates conditional density polynomial factors cleanly.)*
* **5.4.3 Fundamental Theorem, Part 2 (The Evaluation Theorem)** *(Evaluates definite integrals int_0^{1.5} 2(1.5)y dy and int_0^{1.5} y * f_{Y|X}(y | 1.5) dy via Fundamental Theorem of Calculus Part 2 (= 1.0).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 3)* **3.5.2 The Continuous Case** *(Constructs conditional PDF f_{Y|X}(y | 1.5).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 4)* **4.4.1 Definitions and Examples** *(Defines conditional expectation E[Y | X = 1.5].)*
