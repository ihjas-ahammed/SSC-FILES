### Questions Covered Solely by [Data Structures and Algorithms in Python – Chapter 1: Python Primer]
*(Using existing dependencies: Chapter 1 of the other 17 indexed GATE DA books (where cross-domain concepts apply; questions solvable with this chapter alone are marked self-contained))*

* **2024:** *None*
* **2025:** **Q.23**, **Q.47**
* **2026:** **Q.16**, **Q.50**

*Borderline: **GATE DA 2024 – Q.39** uses loops and array indexing (`1.4.1`, `1.4.2`) alongside pseudocode conventions (`CLRS Ch. 2.1.1`) in Wave 2; **2024 Q.38, Q.41**, **2025 Q.63**, and **2026 Q.39, Q.58** use Python Recursion (**Chapter 4**).*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.23
*(Select the Python list method that mutates A=[1,2,3] using B=[4,5,6] to yield A=[1,2,3,4,5,6].)*

* **1.2.3 Python’s Built-In Classes** *(Distinguishes Python list mutation methods: A.extend(B) appends each element of B into A rather than appending B as a nested sublist.)*
* *(Self-contained in Goodrich et al. (DSA in Python) – Ch. 1)* No external textbook dependencies required.

#### 2. GATE DA 2025 – Q.47
*(Trace a Python while loop applying set difference (-) and union (|) operators on sets A, B, C.)*

* **1.2.3 Python’s Built-In Classes** *(Uses Python set literals and membership testing ('in').)*
* **1.3.1 Compound Expressions and Operator Precedence** *(Evaluates set difference (-) and set union (|) operators and tuple assignment.)*
* **1.4.1 Conditionals** *(Traces nested if-conditionals inside the loop.)*
* **1.4.2 Loops** *(Executes the while loop until termination.)*
* *(General Math/CS Dependency)* Basic set union/difference meaning (formalized mathematically in Rosen Ch. 2.2.1 at Wave 2).

#### 3. GATE DA 2026 – Q.16
*(Determine printed output of a Python function using a mutable default argument lst=[] across three calls.)*

* **1.2.3 Python’s Built-In Classes** *(Understands mutable Python list object references.)*
* **1.5.1 Information Passing** *(Identifies the Python mutable default-argument behavior: lst=[] is evaluated once at def time and shared across omitted-argument calls.)*
* *(Self-contained in Goodrich et al. (DSA in Python) – Ch. 1)* No external textbook dependencies required.

#### 4. GATE DA 2026 – Q.50
*(Trace Python nested closure functions outer() and inner(val) with separate list x instances across f1 and f2.)*

* **1.2.3 Python’s Built-In Classes** *(Tracks mutable list aliasing per created closure instance.)*
* **1.5.1 Information Passing** *(Distinguishes separate function calls f1 = outer() and f2 = outer() creating independent objects.)*
* **1.10.1 Name Resolution, LEGB Scopes & Namespaces** *(Applies Python LEGB scope resolution: each returned closure inner captures its own enclosing list x.)*
* *(Self-contained in Goodrich et al. (DSA in Python) – Ch. 1)* No external textbook dependencies required.
