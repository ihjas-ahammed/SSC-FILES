### Questions Covered Solely by [Introduction to Algorithms (3rd Edition) – Chapter 3: Growth of Functions]
*(Using existing dependencies: Cormen et al. (CLRS) – Chapters 1–2 + Chapters 1–3 across the other 17 indexed GATE DA books)*

* **2024:** **Q.40**
* **2025:** **Q.12**, **Q.27**
* **2026:** **Q.4**, **Q.31**, **Q.49**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.40
*(Find the recurrence F(n) = F(floor(n/2)) + 1 for worst-case comparisons of binary search on a sorted array of size n.)*

* **3.2.2 Floors and ceilings** *(Uses floor notation floor(n/2) to write the exact worst-case comparison recurrence F(n) = F(floor(n/2)) + 1.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 2)* **2.3.2 Analyzing divide-and-conquer algorithms** *(Derives binary search divide-and-conquer recurrence.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Covers Binary Search algorithm.)*

#### 2. GATE DA 2025 – Q.12
*(Determine asymptotic flop count complexity for performing Gaussian elimination on an n x n upper triangular matrix.)*

* **3.1.1 Asymptotic notation, functions, and running times** *(Expresses arithmetic operations in Gaussian elimination on an upper triangular matrix using Big-O notation.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 2)* **2.6.2 The Cost of Elimination** *(Determines exact operation counts of elimination and back-substitution.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.3.1 Time Complexity Analysis of Loops and Standard Algorithms** *(Analyzes nested loop worst-case complexity.)*

#### 3. GATE DA 2025 – Q.27
*(Identify data structures and orderings for which binary search achieves O(log n) worst-case time.)*

* **3.1.1 Asymptotic notation, functions, and running times** *(Applies O(log n) worst-case complexity characterization.)*
* **3.2.6 Logarithms** *(Relates binary search halving depth to lg n.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 2)* **2.3.2 Analyzing divide-and-conquer algorithms** *(Gives binary search Theta(lg n) runtime on sorted arrays (Exercise 2.3-5).)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Specifies array random-access requirement.)*

#### 4. GATE DA 2026 – Q.4
*(Compare x = n^{log10(m)} and y = m^{log10(n)} for distinct positive real numbers m > n.)*

* **3.2.6 Logarithms** *(Applies logarithmic change-of-base identity a^{log_b c} = c^{log_b a} to show n^{log10(m)} = m^{log10(n)} => x = y.)*
* *(Existing Dependency — Thomas' Calculus – Ch. 1)* **1.1.1 Functions; Domain and Range** *(Verifies domain constraints m > n > 0.)*

#### 5. GATE DA 2026 – Q.31
*(Find the maximum comparisons performed by recursive 3-way binary search on 1000 distinct sorted integers when target is absent.)*

* **3.2.2 Floors and ceilings** *(Tracks exact floor/ceiling subarray sizes floor((hi - lo)/2) over n = 1000.)*
* **3.2.6 Logarithms** *(Computes lg(1000) depth bound (= 10 worst-case comparisons).)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 2)* **2.3.1 The divide-and-conquer approach** *(Provides recursive binary search (Exercise 2.3-5).)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Details binary search comparison steps.)*

#### 6. GATE DA 2026 – Q.49
*(Compare comparison and swap counts N1 (Bubble Sort) and N2 (Insertion Sort) on nearly sorted array P = [1, 2, 3, 5, 4].)*

* **3.1.1 Asymptotic notation, functions, and running times** *(Evaluates exact comparison bounds rather than asymptotic equivalence when comparing Theta(n^2) passes on n = 5.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 2)* **2.1 Insertion sort** *(Counts exact Insertion Sort comparisons on [1, 2, 3, 5, 4].)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.1.3 Sorting (Bubble Sort, Insertion Sort) and Greedy Algorithms** *(Compares Bubble Sort vs. Insertion Sort operation counts.)*
