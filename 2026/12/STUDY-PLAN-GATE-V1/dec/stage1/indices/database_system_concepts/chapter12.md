### Questions Covered Solely by [Database System Concepts (4th Edition) – Chapter 12: Indexing and Hashing]
*(Using existing dependencies: Silberschatz et al. (DBMS) – Chapters 1–11 + Chapters 1–12 across the other 17 indexed GATE DA books)*

* **2024:** **Q.55**
* **2025:** *None*
* **2026:** **Q.32**, **Q.41**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2026 – Q.32
*(Node size 4096 bytes, node pointer 10 bytes, search key 11 bytes, data record pointer 12 bytes: maximum number of node pointers in a B+-tree non-leaf node (195).)*

* **12.3.1 Structure of a B+-Tree** *(A non-leaf node with n pointers holds n-1 keys, so 10n + 11(n-1) <= 4096.)*

#### 2. GATE DA 2026 – Q.41
*(B+-tree with at most 2 keys per leaf and 3 pointers per non-leaf node: find the key value(s) in the root after inserting 3.)*

* **12.3.3 Updates on B+-Trees** *(Insertion and deletion rules, including splits and merges, that determine the resulting keys.)*

#### 3. GATE DA 2024 – Q.55
*(Which indexing options (B+-tree, hash, or a mix) speed up a three-table SQL query with a range condition on CustomerRating, an equality on Genre.Name and two join equalities.)*

* **12.3.2 Queries on B+-Trees** *(A B+-tree serves both equality lookups and range conditions such as CustomerRating > 3.4.)*
* **12.5.2 Hash Indices** *(A hash index serves the equality lookup on Genre.Name but not a range condition.)*
* **12.7 ComparisonofOrderedIndexingandHashing** *(Decides between hashing and ordered indices by query type: equality versus range.)*
* **12.9 Multiple-Key Access** *(Using several indices together for a query with more than one condition.)*
* *(Existing Dependency — Silberschatz et al. (DBMS) – Ch. 4)* **4.2.2 The where Clause** *(Separates the range, equality and join conditions of the query.)*
