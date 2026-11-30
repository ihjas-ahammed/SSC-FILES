### Questions Covered Solely by [Pattern Recognition and Machine Learning – Chapter 5: Neural Networks]
*(Using existing dependencies: Christopher Bishop (PRML) – Chapters 1–4 + Chapters 1–5 across the other 17 indexed GATE DA books)*

* **2024:** **Q.43**
* **2025:** **Q.42**
* **2026:** **Q.56**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.43
*(Find equivalent weights p, q, r in a compressed ReLU neural network matching a 2-hidden-layer ReLU network.)*

* **5.1 Feed-forward Network Functions** *(Evaluates layered feed-forward ReLU neural network mappings with zero biases (w_2 * ReLU(w_1 x)) on positive inputs x_1,x_2,x_3 > 0 to solve equivalent weights p, q, r.)*
* *(Self-contained in Christopher Bishop (PRML) – Ch. 5)* No external textbook dependencies required.

#### 2. GATE DA 2025 – Q.42
*(Compute partial derivatives dy/da and dy/df via backpropagation in a 2-input ReLU neural network.)*

* **5.1 Feed-forward Network Functions** *(Constructs forward activations in the 3-ReLU feed-forward graph (identifying inactive second-layer gate with negative input -1).)*
* **5.3.1 Evaluation of error-function derivatives** *(Applies error backpropagation (chain rule) to compute exact parameter derivatives dy/da and dy/df.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 5)* **5.2.2 Chain Rule** *(Applies multivariable Chain Rule across ReLU activation branches.)*

#### 3. GATE DA 2026 – Q.56
*(Count total learnable weight parameters in a fully-connected 30-4-3-1 MLP with no biases.)*

* **5.1 Feed-forward Network Functions** *(Counts learnable weight matrices across adjacent fully-connected layers (30x4 + 4x3 + 3x1 = 135) with no bias parameters.)*
* *(Self-contained in Christopher Bishop (PRML) – Ch. 5)* No external textbook dependencies required.
