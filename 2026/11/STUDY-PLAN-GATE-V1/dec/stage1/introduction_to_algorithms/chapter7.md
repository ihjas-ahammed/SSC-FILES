### Questions Covered Solely by [Introduction to Algorithms (3rd Edition) – Chapter 7: Quicksort]
*(Using existing dependencies: Cormen et al. (CLRS) – Chapters 1–6 + Chapters 1–7 across the other 17 indexed GATE DA books)*

* **2024:** **Q.30**
* **2025:** *None*
* **2026:** **Q.15**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.30
*(Find the minimum number of swaps performed by in-place Quicksort (last element pivot) on sorted array [60, 70, 80, 90, 100].)*

* **7.1.1 Partitioning the array** *(Traces in-place PARTITION using the last element as pivot on already-sorted [60, 70, 80, 90, 100]: analyzes swap counts when every element <= pivot in Lomuto self-swap vs. distinct-element exchange partitioning.)*
* *(Self-contained in Cormen et al. (CLRS) – Ch. 7)* No external textbook dependencies required.

#### 2. GATE DA 2026 – Q.15
*(Identify the recurrence relation T(n) = (1/n) sum_{k=0}^{n-1} [T(k) + T(n-k-1)] + O(n) for expected Quicksort runtime on random input.)*

* **7.2.4 Intuition for the average case** *(Relates subarray split balance to recursive cost.)*
* **7.3.1 RANDOMIZED-PARTITION & RANDOMIZED-QUICKSORT** *(Models uniform random pivot choice (equivalent to random input ordering with first-element pivot).)*
* **7.4.2 Expected running time** *(Formulates exact average-case recurrence T(n) = (1/n) sum_{k=0}^{n-1} [T(k) + T(n - k - 1)] + O(n).)*
* *(Self-contained in Cormen et al. (CLRS) – Ch. 7)* No external textbook dependencies required.
