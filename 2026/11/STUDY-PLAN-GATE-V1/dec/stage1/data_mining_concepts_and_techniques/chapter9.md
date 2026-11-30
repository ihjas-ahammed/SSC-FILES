### Questions Covered Solely by [Data Mining: Concepts and Techniques (3rd Edition) – Chapter 9: Classification: Advanced Methods]
*(Using existing dependencies: Han & Kamber (Data Mining) – Chapters 1–8 + Chapters 1–9 across the other 17 indexed GATE DA books)*

* **2024:** **Q.17**, **Q.43**, **Q.63**, **Q.64**
* **2025:** **Q.42**, **Q.53**
* **2026:** **Q.56**

*Borderline: **GATE DA 2024 – Q.24** uses conditional independence from a BN factorization (`9.1.1`), already resolved algebraically in Stage 1 via **Rice Ch. 3** and reinforced by D-separation in **Bishop Ch. 8**.*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.17
*(Identify a valid set of support vectors for a hard-margin linear SVM trained on 6 labeled 2D points.)*

* **9.3.1 The Case When the Data Are Linearly Separable** *(Defines linearly separable SVM hyperplanes and identifies support vectors lying on the margin boundaries.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 7)* **7.1 Maximum Margin Classifiers** *(Solves exact hard-margin support vector set for the 6 2D points.)*

#### 2. GATE DA 2024 – Q.43
*(Find equivalent weights p, q, r making a two-layer ReLU neural network compute the same output as Figure 1 for positive inputs.)*

* **9.2.1 A Multilayer Feed-Forward Neural Network** *(Traces forward layer weights in a multilayer feed-forward network matching the two ReLU architectures.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 5)* **5.1 Feed-forward Network Functions** *(Evaluates piecewise-linear ReLU activations on positive inputs.)*

#### 3. GATE DA 2024 – Q.63
*(Find the smallest odd k for which a k-NN classifier (Euclidean distance) assigns label square to the query point (1, 1).)*

* **9.5.1 k-Nearest-Neighbor Classifiers** *(Applies k-Nearest-Neighbor distance ranking around (1, 1) to find minimum odd k yielding class square.)*
* *(Existing Dependency — Han & Kamber (Data Mining) – Ch. 2)* **2.4.4 Dissimilarity of Numeric Data: Minkowski Distance** *(Computes 2D Euclidean distances.)*

#### 4. GATE DA 2024 – Q.64
*(Compute joint probability P(U=1, V=1, W=1, Z=1) from the 4-node Bernoulli Bayesian Network and its CPTs.)*

* **9.1.1 Concepts and Mechanisms** *(Interprets directed Bayesian Belief Network DAG and CPT factorization to evaluate P(U=1, V=1, W=1, Z=1).)*
* *(Self-contained in Han & Kamber (Data Mining) – Ch. 9)* No external textbook dependencies required.

#### 5. GATE DA 2025 – Q.42
*(Compute partial derivatives dy/da and dy/df via backpropagation in a 2-input ReLU neural network.)*

* **9.2.3 Backpropagation** *(Applies error backpropagation gradients backward from output y to parameters a and f.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 5)* **5.2.2 Chain Rule** *(Applies multivariable chain rule across active/inactive ReLU units.)*

#### 6. GATE DA 2025 – Q.53
*(Determine hard-margin SVM hyperplane w, b, number of support vectors, and margin on four 2D points.)*

* **9.3.1 The Case When the Data Are Linearly Separable** *(Solves linearly separable SVM boundary w, b, margin sqrt(2), and support vector count = 3.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 7)* **7.1 Maximum Margin Classifiers** *(Computes exact KKT margin parameters.)*

#### 7. GATE DA 2026 – Q.56
*(Count total learnable weight parameters in a fully-connected 30-4-3-1 MLP with no biases.)*

* **9.2.1 A Multilayer Feed-Forward Neural Network** *(Counts learnable network connection weights across 30 -> 4 -> 3 -> 1 topology (= 135).)*
* *(Self-contained in Han & Kamber (Data Mining) – Ch. 9)* No external textbook dependencies required.
