### Questions Covered Solely by [Data Structures and Algorithms in Python – Chapter 6: Stacks, Queues, and Deques]
*(Using existing dependencies: Goodrich et al. (DSA in Python) – Chapters 1–5 + Chapters 1–6 across the other 17 indexed GATE DA books)*

* **2024:** **Q.16**, **Q.32**
* **2025:** **Q.64**
* **2026:** **Q.39**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.16
*(Match FIFO -> Queues, Lookup Operation -> Hash Tables, and LIFO -> Stacks.)*

* **6.1.1 The Stack Abstract Data Type** *(Defines Stack ADT as Last-In First-Out (LIFO).)*
* **6.2.1 The Queue Abstract Data Type** *(Defines Queue ADT as First-In First-Out (FIFO).)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 4)* **4.5.1 Hashing Functions and Collision Resolution** *(Matches Hash Tables to key Lookup Operations.)*

#### 2. GATE DA 2024 – Q.32
*(Trace insertFirst, insertLast, removeFirst, and removeLast operations on an initially empty deque D.)*

* **6.3.1 The Deque Abstract Data Type** *(Defines exact Double-Ended Queue (Deque) operations insertFirst, insertLast, removeFirst, removeLast.)*
* **6.3.2 Implementing a Deque with a Circular Array** *(Traces deque contents sequentially across 7 operations to determine final value assigned to variable a (= 28).)*
* *(Self-contained in Goodrich et al. (DSA in Python) – Ch. 6)* No external textbook dependencies required.

#### 3. GATE DA 2025 – Q.64
*(Trace a while loop executing Push and Pop operations on a Stack S to compute the output sum.)*

* **6.1.1 The Stack Abstract Data Type** *(Traces Stack S Push and Pop LIFO execution across while loop flag phases (pushing 0..8, then popping and summing specific elements = 20).)*
* *(Self-contained in Goodrich et al. (DSA in Python) – Ch. 6)* No external textbook dependencies required.

#### 4. GATE DA 2026 – Q.39
*(Count total runtime stack activations triggered by recursive Python call mystery(4).)*

* **6.1.1 The Stack Abstract Data Type** *(Uses LIFO stack activation-frame execution model to verify total function calls (9) of mystery(4).)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 4)* **4.2.1 Recursion Traces & Asymptotic Analysis** *(Traces binary recursion call tree of mystery(4).)*
