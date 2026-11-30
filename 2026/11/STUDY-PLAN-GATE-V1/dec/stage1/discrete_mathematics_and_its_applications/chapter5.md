### Questions Covered Solely by [Discrete Mathematics and Its Applications (7th Edition) – Chapter 5: Induction and Recursion]
*(Using existing dependencies: Rosen & Grossman (Discrete Math) – Chapters 1–4 + Chapters 1–5 across the other 17 indexed GATE DA books)*

* **2024:** **Q.38**, **Q.40**, **Q.41**
* **2025:** **Q.63**
* **2026:** **Q.31**, **Q.39**, **Q.58**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.38
*(Trace a recursive Python tree-counting function count(child_dict, 0) over a dictionary adjacency representation.)*

* **5.4.1 Designing and Tracing Recursive Procedures** *(Traces recursive tree-traversal calls count(child_dict, i) top-down and accumulates subtree node counts.)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 4)* **4.1.4 File Systems** *(Covers recursive dictionary/tree traversal in Python.)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 1)* **1.2.3 Python’s Built-In Classes** *(Covers Python dict keys and list iteration.)*

#### 2. GATE DA 2024 – Q.40
*(Find the recurrence F(n) = F(floor(n/2)) + 1 for worst-case comparisons of binary search on a sorted array of size n.)*

* **5.3.1 Recursively Defined Functions and Fibonacci Numbers** *(Models worst-case comparisons F(n) = F(floor(n/2)) + 1 as a recursive integer function.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Defines Binary Search step count.)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 4)* **4.3.1 Making a good guess** *(Solves recurrence bounds.)*

#### 3. GATE DA 2024 – Q.41
*(Determine what recursive Python function fun(D, s1, s2) does (reverses list D between indices s1 and s2 inclusive).)*

* **5.4.1 Designing and Tracing Recursive Procedures** *(Traces linear tail-recursive two-pointer swapping fun(D, s1+1, s2-1) shrinking [s1, s2].)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 4)* **4.4.1 Linear Recursion** *(Covers recursive array reversal.)*

#### 4. GATE DA 2025 – Q.63
*(Trace the return value of recursive Python function f(15, 10).)*

* **5.4.1 Designing and Tracing Recursive Procedures** *(Evaluates nested recursive arithmetic trace f(15,10) -> 2*f(7,10) -> ... down to base case a==0.)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 4)* **4.4.1 Linear Recursion** *(Traces linear recursion call stack in Python.)*

#### 5. GATE DA 2026 – Q.31
*(Find the maximum comparisons performed by recursive 3-way binary search on 1000 distinct sorted integers when target is absent.)*

* **5.4.1 Designing and Tracing Recursive Procedures** *(Traces maximum recursive calls of binary search down to empty subarray base case on n = 1000.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Covers Binary Search algorithm.)*

#### 6. GATE DA 2026 – Q.39
*(Count total runtime stack activations triggered by recursive Python call mystery(4).)*

* **5.3.1 Recursively Defined Functions and Fibonacci Numbers** *(Counts nodes in Fibonacci-like binary recursion tree mystery(4) (9 activations).)*
* **5.4.1 Designing and Tracing Recursive Procedures** *(Traces recursive push/return activation order.)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 4)* **4.4.2 Binary Recursion** *(Models binary recursion call trees.)*

#### 7. GATE DA 2026 – Q.58
*(Trace integer swap count returned by recursive Python function fun(L, i=0) looping over data=[5,3,4,1,2].)*

* **5.4.1 Designing and Tracing Recursive Procedures** *(Traces recursive single-pass adjacent-swap counter fun(L, i) invoked len(data) times.)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 4)* **4.4.1 Linear Recursion** *(Covers recursive list traversal in Python.)*
