### Questions Covered Solely by [Mathematics for Machine Learning – Chapter 8: When Models Meet Data]
*(Using existing dependencies: Deisenroth et al. (MML) – Chapters 1–7 + Chapters 1–8 across the other 17 indexed GATE DA books)*

* **2024:** **Q.24**, **Q.64**
* **2025:** *None*
* **2026:** **Q.12**, **Q.37**, **Q.55**

*Borderline: **GATE DA 2025 – Q.26** evaluates Variable Elimination exact inference vs. Gibbs/Rejection sampling (`8.4.3`), completed in **Bishop Ch. 11** / **AIMA Ch. 13**.*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.24
*(Test conditional independence statements from the joint factorization P(U,V,W,X,Y) = P(U)P(V)P(W|U,V)P(X|W)P(Y|W).)*

* **8.5.1 Graph Semantics** *(Reads directed graphical model factorization P(U,V,W,X,Y) = P(U)P(V)P(W|U,V)P(X|W)P(Y|W).)*
* **8.5.2 Conditional Independence and d-Separation** *(Applies d-Separation to the graph: v-structure (collider) U -> W <- V means U and V become DEPENDENT when conditioned on W, whereas X perp Y | W, Y perp V | W, and X perp U | W hold.)*
* *(Self-contained in Deisenroth et al. (MML) – Ch. 8)* No external textbook dependencies required.

#### 2. GATE DA 2024 – Q.64
*(Compute joint probability P(U=1, V=1, W=1, Z=1) from the 4-node Bernoulli Bayesian Network and its CPTs.)*

* **8.5.1 Graph Semantics** *(Uses Bayesian network DAG factorization P(U, V, W, Z) = P(U) P(V|U) P(W|U) P(Z|V, W) to compute exact joint probability from CPT entries.)*
* *(Self-contained in Deisenroth et al. (MML) – Ch. 8)* No external textbook dependencies required.

#### 3. GATE DA 2026 – Q.12
*(Compute the number of validation splits created by Leave-One-Out Cross-Validation (LOOCV) on 900 training points (from 1000 total).)*

* **8.2.4 Cross-Validation to Assess the Generalization Performance** *(Describes cross-validation holdout/LOOCV splits over the 900 training instances (yielding 900 validation splits).)*
* *(Self-contained in Deisenroth et al. (MML) – Ch. 8)* No external textbook dependencies required.

#### 4. GATE DA 2026 – Q.37
*(Identify the true bias-variance tradeoff statement regarding L2 regularization in Ridge Regression.)*

* **8.2.3 Regularization to Reduce Overfitting** *(Explains L2 weight regularization reducing variance at the cost of increased bias.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 3)* **3.2.1 Bias-Squared, Variance & Regularization Tradeoff** *(Details bias-variance decomposition tradeoff under regularization.)*

#### 5. GATE DA 2026 – Q.55
*(Compute the total regularized loss (MAE prediction error + L2 penalty) for Linear Ridge Regression on a single instance.)*

* **8.2.2 Loss Function for Training** *(Defines MAE residual loss function |y_true - y_pred|.)*
* **8.2.3 Regularization to Reduce Overfitting** *(Adds quadratic L2 regularization penalty lambda * ||w||_2^2.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.1.1 Manhattan, Euclidean & p-Norms** *(Computes L2 norm squared ||w||_2^2 = 25.)*
