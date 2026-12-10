### Questions Covered Solely by [Data Structures and Algorithms in Python – Chapter 3: Algorithm Analysis]
*(Using existing dependencies: Goodrich et al. (DSA in Python) – Chapters 1–2 + Chapters 1–3 across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** **Q.12**, **Q.27**
* **2026:** **Q.31**, **Q.49**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.12
*(Determine asymptotic flop count complexity for performing Gaussian elimination on an n x n upper triangular matrix.)*

* **3.3.1 The “Big-Oh” Notation** *(Expresses operation count bounds using Big-Oh notation.)*
* **3.3.3 Examples of Algorithm Analysis** *(Analyzes loop-count scaling O(n^2) for back-substitution vs. zero elimination swaps on an upper triangular matrix.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 2)* **2.6.2 The Cost of Elimination** *(Identifies operations required on an upper triangular matrix.)*

#### 2. GATE DA 2025 – Q.27
*(Identify data structures and orderings for which binary search achieves O(log n) worst-case time.)*

* **3.3.1 The “Big-Oh” Notation** *(Identifies O(log n) worst-case running-time bound.)*
* **3.3.3 Examples of Algorithm Analysis** *(Explains why logarithmic halving requires O(1) array random access plus sorted order (failing on unsorted inputs or linked lists).)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Specifies Binary Search algorithm preconditions.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 2)* **Exercises 2.3** *(Establishes Theta(lg n) runtime for sorted arrays (Exercise 2.3-5).)*

#### 3. GATE DA 2026 – Q.31
*(Find the maximum comparisons performed by recursive 3-way binary search on 1000 distinct sorted integers when target is absent.)*

* **3.2.1 Comparing Growth Rates** *(Compares logarithmic growth rates log2(n) on n = 1000.)*
* **3.3.3 Examples of Algorithm Analysis** *(Models binary search step reduction n -> floor(n/2) down to empty subarray.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Specifies binary search midpoint comparisons.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 3)* **3.2.2 Floors and ceilings** *(Applies floor arithmetic on successive subarray lengths.)*

#### 4. GATE DA 2026 – Q.49
*(Compare comparison and swap counts N1 (Bubble Sort) and N2 (Insertion Sort) on nearly sorted array P = [1, 2, 3, 5, 4].)*

* **3.3.1 The “Big-Oh” Notation** *(Analyzes exact nested-loop comparisons rather than only worst-case Big-Oh.)*
* **3.3.3 Examples of Algorithm Analysis** *(Compares comparisons/swaps of Bubble Sort vs. early-terminating inner loop of Insertion Sort on [1, 2, 3, 5, 4].)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 2)* **2.1 Insertion sort** *(Provides Insertion Sort loop structure.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.1.3 Sorting (Bubble Sort, Insertion Sort) and Greedy Algorithms** *(Provides standard Bubble Sort and Insertion Sort pseudocode.)*
