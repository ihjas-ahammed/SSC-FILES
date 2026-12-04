### Questions Covered Solely by [Pattern Recognition and Machine Learning – Chapter 9: Mixture Models and EM]
*(Using existing dependencies: Christopher Bishop (PRML) – Chapters 1–8 + Chapters 1–9 across the other 17 indexed GATE DA books)*

* **2024:** **Q.19**
* **2025:** *None*
* **2026:** *None*

*Borderline: **GATE DA 2026 – Q.23** matches Clustering -> K-Medoid (**Han & Kamber Ch. 10**), Sampling -> MCMC (**Bishop Ch. 11**), Classification -> Naive Bayes (**Ch. 4.2** / **Mitchell Ch. 6**), and Feature Extraction -> LDA.*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.19
*(Use Euclidean distance k-means cluster convexity to find which candidate point necessarily belongs to cluster 3 containing (1,1)^T and (-1,1)^T.)*

* **9.1 K-means Clustering** *(Applies Euclidean k-means Voronoi assignment: every cluster C_k is convex (all points closer to mu_k than other centroids), so midpoint (0, 1)^T of cluster-3 members (1, 1)^T and (-1, 1)^T must also lie in cluster 3.)*
* *(Existing Dependency — Boyd & Vandenberghe (Convex Optimization) – Ch. 2)* **2.1.4 Convex sets** *(Uses convexity of halfspace intersections forming Voronoi cells.)*
