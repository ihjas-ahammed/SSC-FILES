### Questions Covered Solely by [Data Mining: Concepts and Techniques (3rd Edition) – Chapter 3: Data Preprocessing]
*(Using existing dependencies: Han & Kamber (Data Mining) – Chapters 1–2 + Chapters 1–3 across the other 17 indexed GATE DA books)*

* **2024:** **Q.27**
* **2025:** *None*
* **2026:** **Q.11**

*Borderline: **GATE DA 2024 – Q.18** connects PCA as dimensionality reduction (`3.4.3`), though Naive Bayes and Logistic Regression belong to later ML chapters (**Mitchell Ch. 6** & **Bishop Ch. 4**).*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.27
*(Compute the z-score normalized value of income ₹106,000 given mean ₹96,000 and standard deviation ₹21,000.)*

* **3.5.2 Data Transformation by Normalization** *(Directly applies the z-score normalization formula v' = (v - mean) / std_dev to income 106,000.)*
* *(Existing Dependency — Han & Kamber (Data Mining) – Ch. 2)* **2.2.1 Measuring the Central Tendency: Mean, Median, and Mode** *(Defines attribute mean (96,000).)*
* *(Existing Dependency — Han & Kamber (Data Mining) – Ch. 2)* **2.2.2 Measuring the Dispersion of Data: Range, Quartiles, Variance, Standard Deviation, and Interquartile Range** *(Defines attribute standard deviation (21,000).)*
* *(Existing Dependency — Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)* **2.3.2 Sample variance and sample standard deviation** *(Covers sample standard deviation scaling.)*

#### 2. GATE DA 2026 – Q.11
*(Determine the angle between the 1st and 10th principal components produced by PCA.)*

* **3.4.3 Principal Components Analysis** *(Explicitly states that PCA computes orthonormal vectors pointing perpendicular (orthogonal) to one another, fixing the angle between the 1st and 10th principal components at 90 degrees.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.4.1 Angles, Orthogonality & Orthogonal Matrices** *(Defines orthogonality via zero inner product (cos theta = 0 -> theta = 90 degrees).)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.5.1 Orthonormal Vectors & Orthonormal Bases** *(Characterizes mutually orthogonal unit basis vectors.)*
