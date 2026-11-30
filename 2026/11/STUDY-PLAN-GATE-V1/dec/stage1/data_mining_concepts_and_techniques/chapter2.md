### Questions Covered Solely by [Data Mining: Concepts and Techniques (3rd Edition) – Chapter 2: Getting to Know Your Data]
*(Using existing dependencies: Han & Kamber (Data Mining) – Chapter 1 + Chapters 1–2 across the other 17 indexed GATE DA books)*

* **2024:** **Q.34**, **Q.63**
* **2025:** **Q.10**
* **2026:** **Q.7**, **Q.36**, **Q.62**

*Borderline: **GATE DA 2024 – Q.27** uses mean and standard deviation (`2.2.1`, `2.2.2`), while the explicit z-score formula unlocks in **Chapter 3** (`3.5.2`).*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.34
*(Find the updated sample mean of 50 points with mean 40 after adding one new data point of value 142.)*

* **2.2.1 Measuring the Central Tendency: Mean, Median, and Mode** *(Applies the arithmetic sample mean definition x_bar = (sum x_i) / N to update the average from 50 points to 51 points.)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)* **2.3.1 Sample mean, sample median, and sample mode** *(Defines sample mean and algebraic update from cumulative sums.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 2)* **2.3.5 Sequential estimation** *(Shows sequential/incremental mean updating when a new observation arrives.)*

#### 2. GATE DA 2024 – Q.63
*(Find the smallest odd k for which a k-NN classifier (Euclidean distance) assigns label square to the query point (1, 1).)*

* **2.4.4 Dissimilarity of Numeric Data: Minkowski Distance** *(Computes Euclidean distance (Minkowski h = 2) between query point (1, 1) and the five 2D training points.)*
* *(Existing Dependency — Christopher Bishop (PRML) – Ch. 2)* **2.5.2 Nearest-neighbour methods** *(Applies k-nearest-neighbour majority voting across increasing odd values of k.)*

#### 3. GATE DA 2025 – Q.10
*(Compute average earnings 1000(X - 0.2) from the 100-shift patient-count frequency bar chart.)*

* **2.2.1 Measuring the Central Tendency: Mean, Median, and Mode** *(Computes weighted sample mean of patients per shift from grouped counts.)*
* **2.2.3 Graphic Displays of Basic Statistical Descriptions of Data** *(Reads frequencies (20, 40, 30, 10) directly from the bar histogram over 100 shifts.)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)* **2.2.1 Frequency tables and graphs** *(Constructs frequency tables from grouped count charts.)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)* **2.3.1 Sample mean, sample median, and sample mode** *(Evaluates sample mean using frequency weights.)*
* *(General Math/CS Dependency)* Linearity of expectation / affine rescaling 1000(X - 0.2).

#### 4. GATE DA 2026 – Q.7
*(Count distinct multisets of 5 integers in 0..20 having mean 12, median 18, and unique mode 20.)*

* **2.2.1 Measuring the Central Tendency: Mean, Median, and Mode** *(Uses definitions of arithmetic mean (12), middle-value median (18), and unique mode (20) to bound and enumerate valid 5-integer multisets in [0, 20].)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)* **2.3.1 Sample mean, sample median, and sample mode** *(Characterizes ordered sample median and unique sample mode constraints.)*
* *(General Math/CS Dependency)* Integer partition enumeration.

#### 5. GATE DA 2026 – Q.36
*(Find the first pair of 3D points merged under Manhattan distance in hierarchical agglomerative clustering.)*

* **2.4.4 Dissimilarity of Numeric Data: Minkowski Distance** *(Defines and computes Manhattan distance (Minkowski h = 1: sum |x_ik - x_jk|) across all pairs of {P1, P2, P3, P4} to identify the closest first-merge pair.)*
* *(Existing Dependency — Han & Kamber (Data Mining) – Ch. 1)* **1.4.4 Cluster Analysis** *(Introduces clustering as grouping points by minimum pairwise dissimilarity.)*

#### 6. GATE DA 2026 – Q.62
*(Recover the unbiased sample variance (1/99) sum (x_i - x_bar)^2 from pairwise sum (1/2000) sum_{i,j} (x_i - x_j)^2 = 99 (n=100).)*

* **2.2.1 Measuring the Central Tendency: Mean, Median, and Mode** *(Uses sample mean x_bar in centering pairwise differences (x_i - x_j)^2.)*
* **2.2.2 Measuring the Dispersion of Data: Range, Quartiles, Variance, Standard Deviation, and Interquartile Range** *(Defines sample variance s^2 = (1/(n-1)) sum (x_i - x_bar)^2 and relates it to pairwise dispersion.)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)* **2.3.2 Sample variance and sample standard deviation** *(Formulates unbiased sample variance with denominator n - 1 = 99.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 2)* **2.4.3 Closed-Form Sums and Double Summations** *(Manipulates double summation sum_{i,j} (x_i - x_j)^2 = 2n sum (x_i - x_bar)^2.)*
