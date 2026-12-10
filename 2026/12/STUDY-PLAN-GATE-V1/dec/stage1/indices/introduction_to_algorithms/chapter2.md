### Questions Covered Solely by [Introduction to Algorithms (3rd Edition) – Chapter 2: Getting Started]
*(Using existing dependencies: Cormen et al. (CLRS) – Chapter 1 + Chapters 1–2 across the other 17 indexed GATE DA books)*

* **2024:** **Q.39**, **Q.40**, **Q.45**
* **2025:** **Q.29**
* **2026:** **Q.31**, **Q.49**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.39
*(Trace an iterative array pseudocode loop computeS(X) on X = [6, 3, 5, 4, 10] to find the returned array.)*

* **2.1.1 Pseudocode conventions** *(Traces 1-indexed array pseudocode conventions (for i <- 2 to length(X), if/end if) on X = [6, 3, 5, 4, 10].)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 1)* **1.4.2 Loops** *(Supports sequential loop execution and array updates.)*

#### 2. GATE DA 2024 – Q.40
*(Find the recurrence F(n) = F(floor(n/2)) + 1 for worst-case comparisons of binary search on a sorted array of size n.)*

* **2.3.1 The divide-and-conquer approach** *(Applies divide-and-conquer binary search reduction halving array length from n to floor(n/2).)*
* **2.3.2 Analyzing divide-and-conquer algorithms** *(Formulates comparison recurrence F(n) = F(floor(n/2)) + 1 (reinforced by Exercise 2.3-5 Binary Search).)*
* *(General Math/CS Dependency)* Floor function arithmetic (Rosen Ch. 3.1.2 & CLRS Ch. 3.2.2 appear in Wave 3).

#### 3. GATE DA 2024 – Q.45
*(Determine which of Bubble Sort, Insertion Sort, and Selection Sort finishes sorting [4, 3, 2, 1, 5] after two passes.)*

* **2.1 Insertion sort** *(Traces outer-loop passes of Insertion Sort on [4, 3, 2, 1, 5].)*
* **2.2.1 Analysis of insertion sort** *(Analyzes inner-loop element shifts/swaps in Selection Sort (Exercise 2.2-2) and Bubblesort (Problem 2-2).)*
* *(Self-contained in Cormen et al. (CLRS) – Ch. 2)* No external textbook dependencies required.

#### 4. GATE DA 2025 – Q.29
*(Find all possible values of x in [1,3,5,7,9,11,x,15,13] so Insertion Sort performs exactly two swaps.)*

* **2.1 Insertion sort** *(Traces Insertion Sort shifts/swaps on [1,3,5,7,9,11,x,15,13] to force exactly 2 swaps (1 already for 13<15, so x must cause 1 swap -> x = 10).)*
* *(Self-contained in Cormen et al. (CLRS) – Ch. 2)* No external textbook dependencies required.

#### 5. GATE DA 2026 – Q.31
*(Find the maximum comparisons performed by recursive 3-way binary search on 1000 distinct sorted integers when target is absent.)*

* **2.3.1 The divide-and-conquer approach** *(Traces recursive divide-and-conquer binary search (Exercise 2.3-5) on 1000 distinct sorted integers.)*
* **2.3.2 Analyzing divide-and-conquer algorithms** *(Tracks halving counts ceiling/floor down to base case 0 elements when y is absent (= 10 comparisons).)*
* *(General Math/CS Dependency)* Base-2 logarithm ceil/floor bounds (formalized in CLRS Ch. 3.2.2 & 3.2.6 at Wave 3).

#### 6. GATE DA 2026 – Q.49
*(Compare comparison and swap counts N1 (Bubble Sort) and N2 (Insertion Sort) on nearly sorted array P = [1, 2, 3, 5, 4].)*

* **2.1 Insertion sort** *(Traces Insertion Sort on P = [1, 2, 3, 5, 4] to count N2 = 4 comparisons and 1 swap.)*
* **2.2.1 Analysis of insertion sort** *(Compares standard nested-loop Bubblesort (Problem 2-2: N1 = 10 comparisons) vs. Insertion Sort.)*
* *(Self-contained in Cormen et al. (CLRS) – Ch. 2)* No external textbook dependencies required.
