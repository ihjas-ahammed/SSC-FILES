### Questions Covered Solely by [Machine Learning – Chapter 6: Bayesian Learning]
*(Using existing dependencies: Tom Mitchell (Machine Learning) – Chapters 1–5 + Chapters 1–6 across the other 17 indexed GATE DA books)*

* **2024:** **Q.18**, **Q.20**, **Q.58**
* **2025:** **Q.31**, **Q.35**
* **2026:** **Q.57**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.18
*(Match PCA -> Dimensionality Reduction, Naive Bayes -> Generative Model, and Logistic Regression -> Discriminative Model.)*

* **6.9 Naive Bayes Classifier** *(Classifies Naive Bayes as a generative probabilistic model computing P(y) prod P(x_i | y).)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 4)* **4.3.2 Logistic regression** *(Classifies Logistic Regression as a discriminative model.)*
* *(Existing Dependency — Han & Kamber (Data Mining) – Ch. 3)* **3.4.3 Principal Components Analysis** *(Classifies PCA as Dimensionality Reduction.)*

#### 2. GATE DA 2024 – Q.20
*(Count the number of learnable parameters (2K + 1) in a two-class Naive Bayes classifier with K binary features.)*

* **6.9 Naive Bayes Classifier** *(Counts parameters required for a two-class Naive Bayes classifier with K binary features: 1 prior P(Y=1) + K class-conditional probabilities for each of the 2 classes = 2K + 1.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 4)* **4.2.3 Discrete features** *(Derives parameter count reduction from 2^K to linear K per class under discrete conditional independence.)*

#### 3. GATE DA 2024 – Q.58
*(Compute posterior P(T | S) via Bayes' theorem given P(T^c) = 0.6, P(S | T) = 0.3, and P(S | T^c) = 0.6.)*

* **6.2.1 An Example** *(Applies Bayes' theorem to invert conditional probabilities into P(T | S).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.5.2 Law of Total Probability & Bayes' Rule** *(Computes Law of Total Probability denominator P(S).)*

#### 4. GATE DA 2025 – Q.31
*(Compute posterior P(Box-2 | White ball) across three urns using Bayes' formula.)*

* **6.2.1 An Example** *(Applies Bayes' theorem over discrete hypotheses Box-1, Box-2, Box-3.)*
* *(Self-contained in Tom Mitchell (Machine Learning) – Ch. 6)* No external textbook dependencies required.

#### 5. GATE DA 2025 – Q.35
*(Calculate the misclassification probability of a 2-class Bayes classifier given class priors and discrete likelihoods at x.)*

* **6.9 Naive Bayes Classifier** *(Computes Naive Bayes posterior comparison P(y1)P(x|y1) vs P(y2)P(x|y2) for a single feature x.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.5.1 Minimizing the misclassification rate** *(Selects optimal MAP class and sums remaining posterior for misclassification probability.)*

#### 6. GATE DA 2026 – Q.57
*(Compute posterior disease probability P(D | +) via Bayes' rule given prevalence 0.30, sensitivity 0.80, and false-positive rate 0.10.)*

* **6.2.1 An Example** *(Applies Bayes' theorem to clinical disease diagnosis P(D | +).)*
* *(Self-contained in Tom Mitchell (Machine Learning) – Ch. 6)* No external textbook dependencies required.
