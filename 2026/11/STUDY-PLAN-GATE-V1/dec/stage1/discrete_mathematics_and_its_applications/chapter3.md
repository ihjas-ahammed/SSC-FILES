### Questions Covered Solely by [Discrete Mathematics and Its Applications (7th Edition) – Chapter 3: Algorithms]
*(Using existing dependencies: Rosen & Grossman (Discrete Math) – Chapters 1–2 + Chapters 1–3 across the other 17 indexed GATE DA books)*

* **2024:** **Q.40**, **Q.45**
* **2025:** **Q.12**, **Q.27**
* **2026:** **Q.31**, **Q.49**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.40
*(Find the recurrence F(n) = F(floor(n/2)) + 1 for worst-case comparisons of binary search on a sorted array of size n.)*

* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Traces recursive/iterative Binary Search interval-halving behavior on a sorted array of size n.)*
* **3.2.2 Big-O Estimates for Polynomials, Combinations, and Products** *(Applies floor representation floor(n/2) matching the subproblem comparison count recurrence F(n) = F(floor(n/2)) + 1.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 2)* **2.3.2 Analyzing divide-and-conquer algorithms** *(Frames divide-and-conquer comparison recurrence.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 3)* **3.2.2 Floors and ceilings** *(Uses floor notation for halved subarray sizes.)*

#### 2. GATE DA 2024 – Q.45
*(Determine which of Bubble Sort, Insertion Sort, and Selection Sort finishes sorting [4, 3, 2, 1, 5] after two passes.)*

* **3.1.3 Sorting (Bubble Sort, Insertion Sort) and Greedy Algorithms** *(Traces step-by-step pass behavior of Bubble Sort and Insertion Sort on [4, 3, 2, 1, 5].)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 2)* **2.1 Insertion sort** *(Covers Insertion Sort outer/inner loop mechanics.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 2)* **Exercises 2.2** *(Covers Selection Sort (Exercise 2.2-2) along with Chapter 2 Problems (2-2 Bubblesort).)*

#### 3. GATE DA 2025 – Q.12
*(Determine asymptotic flop count complexity for performing Gaussian elimination on an n x n upper triangular matrix.)*

* **3.2.1 Big-O Notation and Finding Witnesses** *(Uses Big-O asymptotic notation to express arithmetic operation bounds as a function of n.)*
* **3.3.1 Time Complexity Analysis of Loops and Standard Algorithms** *(Analyzes nested loop counts of Gaussian elimination when entries below the pivot diagonal are already zero.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 2)* **2.2 The Idea of Elimination** *(Traces elimination steps on an upper triangular matrix.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 2)* **2.6.2 The Cost of Elimination** *(Evaluates arithmetic flop complexity of elimination vs. back-substitution.)*

#### 4. GATE DA 2025 – Q.27
*(Identify data structures and orderings for which binary search achieves O(log n) worst-case time.)*

* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Requires both random-access indexing (array, not linked list) and sorted order for Binary Search.)*
* **3.2.1 Big-O Notation and Finding Witnesses** *(Matches O(log n) worst-case runtime bound.)*
* **3.3.1 Time Complexity Analysis of Loops and Standard Algorithms** *(Contrasts O(log n) halving complexity against O(n) sequential search.)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 3)* **3.3.1 The “Big-Oh” Notation** *(States Big-Oh worst-case bounds.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 2)* **Exercises 2.3** *(Covers binary search O(lg n) worst-case argument (Exercise 2.3-5).)*

#### 5. GATE DA 2026 – Q.31
*(Find the maximum comparisons performed by recursive 3-way binary search on 1000 distinct sorted integers when target is absent.)*

* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Computes worst-case comparison count in Binary Search when the search key y is not present in a 1000-element sorted array.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 3)* **3.2.2 Floors and ceilings** *(Uses integer floor/ceiling arithmetic across successive array splits of size 1000.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 3)* **3.2.6 Logarithms** *(Applies base-2 logarithm bounds (floor(log2 1000) + 1 = 10).)*

#### 6. GATE DA 2026 – Q.49
*(Compare comparison and swap counts N1 (Bubble Sort) and N2 (Insertion Sort) on nearly sorted array P = [1, 2, 3, 5, 4].)*

* **3.1.3 Sorting (Bubble Sort, Insertion Sort) and Greedy Algorithms** *(Traces exact passes, comparisons, and swaps of Bubble Sort vs. Insertion Sort on P = [1, 2, 3, 5, 4].)*
* **3.3.1 Time Complexity Analysis of Loops and Standard Algorithms** *(Compares comparison counts N1 vs. N2 across nested passes.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 2)* **2.1 Insertion sort** *(Specifies Insertion Sort exact comparison termination.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 2)* **Chapter 2 Problems** *(Specifies standard nested-loop Bubblesort (Problem 2-2).)*
