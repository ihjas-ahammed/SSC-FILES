### Questions Covered Solely by [Pattern Recognition and Machine Learning – Chapter 8: Graphical Models]
*(Using existing dependencies: Christopher Bishop (PRML) – Chapters 1–7 + Chapters 1–8 across the other 17 indexed GATE DA books)*

* **2024:** **Q.24**, **Q.64**
* **2025:** *None*
* **2026:** *None*

*Borderline: **GATE DA 2025 – Q.26** tests exact variable elimination inference (`8.4.4–8.4.6`) alongside approximate Gibbs & Rejection sampling (**Bishop Ch. 11** / **AIMA Ch. 13**).*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.24
*(Test conditional independence statements from the joint factorization P(U,V,W,X,Y) = P(U)P(V)P(W|U,V)P(X|W)P(Y|W).)*

* **8.1 Bayesian Networks** *(Maps factorization P(U)P(V)P(W|U,V)P(X|W)P(Y|W) to Bayesian Network DAG.)*
* **8.2.1 Three example graphs** *(Analyzes Head-to-Head (collider) node U -> W <- V: unblocking path when W is observed makes U and V conditionally dependent.)*
* **8.2.2 D-separation** *(Applies D-separation rules across all node triples conditioned on W.)*
* *(Self-contained in Christopher Bishop (PRML) – Ch. 8)* No external textbook dependencies required.

#### 2. GATE DA 2024 – Q.64
*(Compute joint probability P(U=1, V=1, W=1, Z=1) from the 4-node Bernoulli Bayesian Network and its CPTs.)*

* **8.1 Bayesian Networks** *(Computes joint distribution P(U,V,W,Z) = P(U)P(V|U)P(W|U)P(Z|V,W) directly from directed graph structure.)*
* **8.1.3 Discrete variables** *(Reads discrete Bernoulli CPT rows for U=1, V=1, W=1, Z=1.)*
* *(Self-contained in Christopher Bishop (PRML) – Ch. 8)* No external textbook dependencies required.
