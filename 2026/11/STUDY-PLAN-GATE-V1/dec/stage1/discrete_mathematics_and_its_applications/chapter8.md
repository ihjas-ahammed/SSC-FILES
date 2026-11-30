### Questions Covered Solely by [Discrete Mathematics and Its Applications (7th Edition) – Chapter 8: Advanced Counting Techniques]
*(Using existing dependencies: Rosen & Grossman (Discrete Math) – Chapters 1–7 + Chapters 1–8 across the other 17 indexed GATE DA books)*

* **2024:** **Q.40**
* **2025:** *None*
* **2026:** **Q.15**, **Q.31**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.40
*(Find the recurrence F(n) = F(floor(n/2)) + 1 for worst-case comparisons of binary search on a sorted array of size n.)*

* **8.3.1 Divide-and-Conquer Recurrence Models** *(Formulates binary search divide-and-conquer recurrence F(n) = F(floor(n/2)) + 1.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Covers Binary Search algorithm.)*

#### 2. GATE DA 2026 – Q.15
*(Identify the recurrence relation T(n) = (1/n) sum_{k=0}^{n-1} [T(k) + T(n-k-1)] + O(n) for expected Quicksort runtime on random input.)*

* **8.1.2 Algorithms, Fibonacci Models, and Dynamic Programming Recurrences** *(Models randomized Quicksort expected runtime recurrence over all pivot split positions k in 0..n-1: T(n) = (1/n) sum [T(k)+T(n-k-1)] + O(n).)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 7)* **7.3.1 RANDOMIZED-PARTITION & RANDOMIZED-QUICKSORT** *(Specifies uniform random first-element pivot partitioning on random arrays.)*

#### 3. GATE DA 2026 – Q.31
*(Find the maximum comparisons performed by recursive 3-way binary search on 1000 distinct sorted integers when target is absent.)*

* **8.3.1 Divide-and-Conquer Recurrence Models** *(Solves divide-and-conquer comparison recurrence count on n = 1000 down to empty subarray (= 10).)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Defines 3-way binary search comparisons.)*
