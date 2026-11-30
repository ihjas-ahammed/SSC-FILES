### Questions Covered Solely by [Pattern Recognition and Machine Learning – Chapter 4: Linear Models for Classification]
*(Using existing dependencies: Christopher Bishop (PRML) – Chapters 1–3 + Chapters 1–4 across the other 17 indexed GATE DA books)*

* **2024:** **Q.18**, **Q.20**, **Q.22**, **Q.53**
* **2025:** **Q.22**, **Q.55**
* **2026:** *None*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.18
*(Match PCA -> Dimensionality Reduction, Naive Bayes -> Generative Model, and Logistic Regression -> Discriminative Model.)*

* **4.2 Probabilistic Generative Models** *(Classifies Naive Bayes (discrete/Gaussian conditional generative modeling) as a Generative Model.)*
* **4.3.2 Logistic regression** *(Classifies Logistic Regression (direct posterior sigmoid discrimination) as a Discriminative Model.)*
* *(Existing Dependency — Han & Kamber (Data Mining) – Ch. 3)* **3.4.3 Principal Components Analysis** *(Classifies PCA as Dimensionality Reduction.)*

#### 2. GATE DA 2024 – Q.20
*(Count the number of learnable parameters (2K + 1) in a two-class Naive Bayes classifier with K binary features.)*

* **4.2.3 Discrete features** *(Shows Naive Bayes independence reduces binary K-feature likelihood parameters from 2^K - 1 per class to K independent Bernoulli parameters per class + 1 class prior = 2K + 1.)*
* *(Self-contained in Christopher Bishop (PRML) – Ch. 4)* No external textbook dependencies required.

#### 3. GATE DA 2024 – Q.22
*(Identify the generalized eigenvalue equation S_W^{-1} S_B u* = lambda u* maximizing Fisher's linear discriminant J(u).)*

* **4.1.4 Fisher’s linear discriminant** *(Maximizes Fisher criterion J(u) = (u^T S_B u)/(u^T S_W u) wrt u, deriving the generalized eigenvalue equation S_W^{-1} S_B u* = lambda u*.)*
* *(Self-contained in Christopher Bishop (PRML) – Ch. 4)* No external textbook dependencies required.

#### 4. GATE DA 2024 – Q.53
*(Determine which of four 2D two-class point datasets (circles vs. squares) are linearly separable by a hyperplane.)*

* **4.1.1 Two classes** *(Formulates two-class linear discriminant y(x) = w^T x + w0 separating points by linear decision boundary.)*
* **4.1.7 The perceptron algorithm** *(Links linear separability to existence of separating hyperplane between circle and square points.)*
* *(Existing Dependency — Boyd & Vandenberghe (Convex Optimization) – Ch. 2)* **2.5.1 Separating hyperplane theorem** *(Uses Separating Hyperplane Theorem across the four 2D grids.)*

#### 5. GATE DA 2025 – Q.22
*(Evaluate linear score change f(x_n; w_new, b_new) after Perceptron update w_new = w_old + y_n x_n, b_new = b_old + y_n.)*

* **4.1.7 The perceptron algorithm** *(Applies the Perceptron weight update rule w_new = w_old + y_n x_n and b_new = b_old + y_n when sign(f) != y_n.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 1)* **1.2.1 Dot Products** *(Computes inner product shift ||x_n||^2 + 1 > 0.)*

#### 6. GATE DA 2025 – Q.55
*(Show nearest-mean quadratic difference f(x) = ||mu_red - x||^2 - ||mu_green - x||^2 reduces to an affine linear discriminant w^T x + b.)*

* **4.1.1 Two classes** *(Reduces squared Euclidean distance difference to linear discriminant w^T x + b with decision boundary at 0.)*
* **4.1.2 Multiple classes** *(Interprets prototype nearest-mean decision regions bounded by hyperplanes.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.2.1 Dot Product** *(Expands dot products eliminating ||x||^2.)*
