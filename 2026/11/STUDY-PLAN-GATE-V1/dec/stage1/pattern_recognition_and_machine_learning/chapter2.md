### Questions Covered Solely by [Pattern Recognition and Machine Learning – Chapter 2: Probability Distributions]
*(Using existing dependencies: Christopher Bishop (PRML) – Chapter 1 + Chapters 1–2 across the other 17 indexed GATE DA books)*

* **2024:** **Q.34**, **Q.63**
* **2025:** **Q.54**, **Q.61**
* **2026:** **Q.28**, **Q.64**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.34
*(Find the updated sample mean of 50 points with mean 40 after adding one new data point of value 142.)*

* **2.3.5 Sequential estimation** *(Applies incremental sequential sample-mean update (or cumulative sum re-averaging) when the 51st observation (142) arrives.)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)* **2.3.1 Sample mean, sample median, and sample mode** *(Defines arithmetic sample mean.)*

#### 2. GATE DA 2024 – Q.63
*(Find the smallest odd k for which a k-NN classifier (Euclidean distance) assigns label square to the query point (1, 1).)*

* **2.5.2 Nearest-neighbour methods** *(Applies k-nearest-neighbour classification voting around (1, 1) to find the minimum odd k assigning label square.)*
* *(Existing Dependency — Han & Kamber (Data Mining) – Ch. 2)* **2.4.4 Dissimilarity of Numeric Data: Minkowski Distance** *(Computes Euclidean distance between 2D points.)*

#### 3. GATE DA 2025 – Q.54
*(Evaluate expectation E[p_hat] and variance trend of the sample proportion p_hat = (1/n) sum X_i for i.i.d. Bernoulli(p).)*

* **2.1 Binary Variables** *(Defines Bernoulli(mu) mean E[x]=mu, variance var[x]=mu(1-mu), and uses Exercise 1.10 to compute mean p and decreasing variance p(1-p)/n of sample proportion.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 1)* **1.2.2 Expectations and covariances** *(Uses linearity of expectation and quadratic variance scaling var[X/n] = var[X]/n^2.)*

#### 4. GATE DA 2025 – Q.61
*(Find E[S_100], the expected number of black balls drawn in 100 independent draws with replacement from 5 white and 10 black balls.)*

* **2.1 Binary Variables** *(Derives Binomial distribution Bin(m | N, mu) with mean E[m] = N*mu for N = 100 independent draws with mu = 10/15.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 2)* **2.1.2 The Binomial Distribution** *(Models i.i.d. sampling with replacement as Binomial(100, 2/3).)*

#### 5. GATE DA 2026 – Q.28
*(Compare symmetry and tail probabilities (CDFs G vs H) of Standard Normal N(0,1) and Student's t1 (Cauchy) distributions.)*

* **2.3.7 Student’s t-distribution** *(Identifies nu = 1 Student's t-distribution as Cauchy, symmetric around 0 with strictly heavier/longer tails than Gaussian N(0, 1).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 2)* **2.2.3 The Normal Distribution** *(Uses Standard Normal CDF symmetry G(0) = 0.5 and tail decay.)*

#### 6. GATE DA 2026 – Q.64
*(Find the probability that row-2 sum = 3 and col-3 sum = 3 in a 5x5 i.i.d. Bernoulli(0.5) binary matrix.)*

* **2.1 Binary Variables** *(Models independent binary entries as Bernoulli(0.5) variables and row/column sums as Binomial counts.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.5.2 Law of Total Probability & Bayes' Rule** *(Conditions via Law of Total Probability on shared matrix entry A_{2,3}.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 2)* **2.1.2 The Binomial Distribution** *(Computes Binomial probabilities over remaining 4 independent row and 4 column entries.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 2)* **2.2.1 Matrix Addition and Multiplication** *(Identifies matrix row/column intersection.)*
