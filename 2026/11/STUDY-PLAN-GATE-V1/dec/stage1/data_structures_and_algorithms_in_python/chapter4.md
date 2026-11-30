### Questions Covered Solely by [Data Structures and Algorithms in Python – Chapter 4: Recursion]
*(Using existing dependencies: Goodrich et al. (DSA in Python) – Chapters 1–3 + Chapters 1–4 across the other 17 indexed GATE DA books)*

* **2024:** **Q.38**, **Q.40**, **Q.41**
* **2025:** **Q.63**
* **2026:** **Q.31**, **Q.39**, **Q.58**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.38
*(Trace a recursive Python tree-counting function count(child_dict, 0) over a dictionary adjacency representation.)*

* **4.1.4 File Systems** *(Models tree-like recursive dictionary traversal count(child_dict, i) summing 1 + recursive counts of children (leaf returns 1).)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 1)* **1.2.3 Python’s Built-In Classes** *(Uses Python dict keys() lookup and list iteration.)*

#### 2. GATE DA 2024 – Q.40
*(Find the recurrence F(n) = F(floor(n/2)) + 1 for worst-case comparisons of binary search on a sorted array of size n.)*

* **4.1.3 Binary Search** *(Models recursive Binary Search interval halving producing recurrence F(n) = F(floor(n/2)) + 1.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 3)* **3.1.2 Searching Algorithms: Linear Search and Binary Search** *(Formulates Binary Search comparison count.)*

#### 3. GATE DA 2024 – Q.41
*(Determine what recursive Python function fun(D, s1, s2) does (reverses list D between indices s1 and s2 inclusive).)*

* **4.4.1 Linear Recursion** *(Applies Linear Recursion reversing list slice D[s1..s2] via two-index inward swap D[s1], D[s2] = D[s2], D[s1] while s1 < s2.)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 1)* **1.9.3 Packing and Unpacking of Sequences** *(Uses Python tuple unpacking for simultaneous element swap.)*

#### 4. GATE DA 2025 – Q.63
*(Trace the return value of recursive Python function f(15, 10).)*

* **4.4.1 Linear Recursion** *(Traces linear recursion arithmetic return f(15, 10) -> 2*f(7, 10) -> ... down to base case a == 0.)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 1)* **1.4.1 Conditionals** *(Evaluates conditional base case and parity branch a%2==1.)*

#### 5. GATE DA 2026 – Q.31
*(Find the maximum comparisons performed by recursive 3-way binary search on 1000 distinct sorted integers when target is absent.)*

* **4.1.3 Binary Search** *(Traces recursive binary search depth and worst-case comparison count on 1000 sorted elements when y is absent (= 10).)*
* *(Existing Dependency — Cormen et al. (CLRS) – Ch. 3)* **3.2.6 Logarithms** *(Applies log2(1000) ceiling/floor depth.)*

#### 6. GATE DA 2026 – Q.39
*(Count total runtime stack activations triggered by recursive Python call mystery(4).)*

* **4.2.1 Recursion Traces & Asymptotic Analysis** *(Constructs the recursion trace tree for mystery(4) to count all 9 function invocations.)*
* **4.4.2 Binary Recursion** *(Identifies Fibonacci-style Binary Recursion calling mystery(n-1) + mystery(n-2).)*
* *(Self-contained in Goodrich et al. (DSA in Python) – Ch. 4)* No external textbook dependencies required.

#### 7. GATE DA 2026 – Q.58
*(Trace integer swap count returned by recursive Python function fun(L, i=0) looping over data=[5,3,4,1,2].)*

* **4.4.1 Linear Recursion** *(Traces linear tail-like recursion fun(L, i) performing adjacent swaps and returning swap count per pass over data=[5,3,4,1,2].)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 1)* **1.4.2 Loops** *(Executes outer loop calling fun(data) len(data) = 5 times.)*
