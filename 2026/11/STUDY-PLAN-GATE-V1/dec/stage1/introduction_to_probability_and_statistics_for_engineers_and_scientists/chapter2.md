### Questions Covered Solely by [Introduction to Probability and Statistics for Engineers and Scientists (6th Edition) – Chapter 2: Descriptive statistics]
*(Using existing dependencies: Sheldon M. Ross (Prob & Stats for Engineers) – Chapter 1 + Chapters 1–2 across the other 17 indexed GATE DA books)*

* **2024:** **Q.34**
* **2025:** **Q.10**
* **2026:** **Q.7**, **Q.62**

*Borderline: **GATE DA 2024 – Q.27** uses sample mean (`2.3.1`) and sample standard deviation (`2.3.2`, plus standardized values in `2.5`), though formal z-score feature normalization unlocks in **Han & Kamber Ch. 3 (`3.5.2`)** at Wave 3.*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.34
*(Find the updated sample mean of 50 points with mean 40 after adding one new data point of value 142.)*

* **2.3.1 Sample mean, sample median, and sample mode** *(Computes updated sample mean (50*40 + 142) / 51 = 42 from sample mean definition.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)* No external textbook dependencies required.

#### 2. GATE DA 2025 – Q.10
*(Compute average earnings 1000(X - 0.2) from the 100-shift patient-count frequency bar chart.)*

* **2.2.1 Frequency tables and graphs** *(Extracts grouped frequencies (20, 40, 30, 10) from the patient bar graph.)*
* **2.3.1 Sample mean, sample median, and sample mode** *(Computes sample average earnings 1000(x_bar - 0.2).)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)* No external textbook dependencies required.

#### 3. GATE DA 2026 – Q.7
*(Count distinct multisets of 5 integers in 0..20 having mean 12, median 18, and unique mode 20.)*

* **2.3.1 Sample mean, sample median, and sample mode** *(Simultaneously enforces sample mean = 12 (sum = 60), sample median = 18 (middle value), and unique sample mode = 20 on 5 integers in 0..20.)*
* *(Self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)* No external textbook dependencies required.

#### 4. GATE DA 2026 – Q.62
*(Recover the unbiased sample variance (1/99) sum (x_i - x_bar)^2 from pairwise sum (1/2000) sum_{i,j} (x_i - x_j)^2 = 99 (n=100).)*

* **2.3.1 Sample mean, sample median, and sample mode** *(Uses sample mean x_bar in centering identity.)*
* **2.3.2 Sample variance and sample standard deviation** *(Identifies (1/99) sum_{i=1}^{100} (x_i - x_bar)^2 as the unbiased sample variance s^2.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 2)* **2.4.3 Closed-Form Sums and Double Summations** *(Expands double summation sum_{i,j}(x_i - x_j)^2 = 2n sum (x_i - x_bar)^2.)*
