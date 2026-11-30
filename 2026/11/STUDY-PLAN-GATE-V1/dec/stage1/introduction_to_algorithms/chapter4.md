### Questions Covered Solely by [Introduction to Algorithms (3rd Edition) – Chapter 4: Divide-and-Conquer]
*(Using existing dependencies: Cormen et al. (CLRS) – Chapters 1–3 + Chapters 1–4 across the other 17 indexed GATE DA books)*

* **2024:** **Q.40**
* **2025:** *None*
* **2026:** **Q.31**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.40
*(Find the recurrence F(n) = F(floor(n/2)) + 1 for worst-case comparisons of binary search on a sorted array of size n.)*

* **4.3.1 Making a good guess** *(Verifies recurrence F(n) = F(floor(n/2)) + 1 for halving divide-and-conquer binary search.)*
* **4.4.1 Recursion-Tree Construction & Summation Analysis** *(Builds unary recursion tree of depth floor(lg n) + 1.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 2)* **2.3.2 Analyzing divide-and-conquer algorithms** *(Sets up binary search comparison recurrence (Exercise 2.3-5).)*

#### 2. GATE DA 2026 – Q.31
*(Find the maximum comparisons performed by recursive 3-way binary search on 1000 distinct sorted integers when target is absent.)*

* **4.4.1 Recursion-Tree Construction & Summation Analysis** *(Counts levels in binary search recursion tree for n = 1000 down to empty subarray.)*
* **4.5.1 The master theorem** *(Connects T(n) = T(floor(n/2)) + 1 to logarithmic Theta(lg n) depth (~10 worst-case comparisons).)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 3)* **3.2.2 Floors and ceilings** *(Tracks exact floor subarray lengths.)*
