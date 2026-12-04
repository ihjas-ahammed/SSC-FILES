### Questions Covered Solely by [Machine Learning – Chapter 4: Artificial Neural Networks]
*(Using existing dependencies: Tom Mitchell (Machine Learning) – Chapters 1–3 + Chapters 1–4 across the other 17 indexed GATE DA books)*

* **2024:** **Q.43**
* **2025:** **Q.22**, **Q.42**
* **2026:** **Q.56**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.43
*(Find equivalent weights p, q, r in a compressed ReLU neural network matching a 2-hidden-layer ReLU network.)*

* **4.2.1 ALVINN & Layered Units** *(Computes linear weighted sums across layered network connections with non-negative ReLU activations (all inputs x_1,x_2,x_3 > 0 keep all ReLU gates active and linear).)*
* **4.5.1 A Differentiable Threshold Unit** *(Propagates layer-by-layer activations in a two-hidden-layer feedforward network to match equivalent single-neuron weights p, q, r.)*
* *(Self-contained in Tom Mitchell (Machine Learning) – Ch. 4)* No external textbook dependencies required.

#### 2. GATE DA 2025 – Q.22
*(Evaluate linear score change f(x_n; w_new, b_new) after Perceptron update w_new = w_old + y_n x_n, b_new = b_old + y_n.)*

* **4.4.2 The Perceptron Training Rule** *(Applies the Perceptron Training Rule update w_new = w_old + y_n x_n and b_new = b_old + y_n.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 1)* **1.2.1 Dot Products** *(Evaluates f(x_n; w_new, b_new) - f(x_n; w_old, b_old) = ||x_n||^2 + 1 > 0.)*

#### 3. GATE DA 2025 – Q.42
*(Compute partial derivatives dy/da and dy/df via backpropagation in a 2-input ReLU neural network.)*

* **4.5.3 Derivation of the BACKPROPAGATION Rule** *(Applies error backpropagation / chain rule backward from output y through ReLU gates to compute exact partial derivatives dy/da and dy/df.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 3)* **3.6.1 Derivative of a Composite Function** *(Applies derivative chain rule across active positive ReLU branches.)*

#### 4. GATE DA 2026 – Q.56
*(Count total learnable weight parameters in a fully-connected 30-4-3-1 MLP with no biases.)*

* **4.2.1 ALVINN & Layered Units** *(Counts directed edge weights between adjacent fully-connected layers (30 -> 4 -> 3 -> 1) with no bias terms: 30*4 + 4*3 + 3*1 = 135.)*
* *(Self-contained in Tom Mitchell (Machine Learning) – Ch. 4)* No external textbook dependencies required.
