### Questions Covered Solely by [Discrete Mathematics and Its Applications (7th Edition) – Chapter 9: Relations]
*(Using existing dependencies: Rosen & Grossman (Discrete Math) – Chapters 1–8 + Chapters 1–9 across the other 17 indexed GATE DA books)*

* **2024:** **Q.26**, **Q.51**
* **2025:** **Q.17**
* **2026:** **Q.42**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.26
*(Identify the relational algebra expression verifying every Team.name appears in Defender or Forward.)*

* **9.2.3 Operations on n-ary Relations: Selection, Projection, and Join** *(Applies projection and set operations over n-ary database relations Team, Defender, Forward.)*
* *(Existing Dependency — Silberschatz et al. (DBMS) – Ch. 3)* **3.2.1.5 The Set Difference Operation** *(Forms relational algebra set difference = empty set.)*

#### 2. GATE DA 2024 – Q.51
*(Identify valid topological sort orderings of the 6-vertex directed acyclic graph P, R, Q, S, V, U, T.)*

* **9.6.1 Partial Orders, Posets, Comparability, and Lexicographic Order** *(Interprets directed acyclic graph edges as strict partial order precedence constraints.)*
* **9.6.3 Lattices and Topological Sorting** *(Applies Topological Sorting algorithm on the 6-vertex DAG to test valid linear vertex orderings (selecting PQRSUT/PQRSVUT/etc. respecting P->Q, R->Q, Q->S, Q->V, S->U, V->T).)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 9)* No external textbook dependencies required.

#### 3. GATE DA 2025 – Q.17
*(Interpret a relational algebra expression combining selection, natural join, and projection on Car, Make, Own.)*

* **9.2.3 Operations on n-ary Relations: Selection, Projection, and Join** *(Evaluates Selection, Projection, and Join operations over n-ary relations Make, Car, Own.)*
* *(Existing Dependency — Silberschatz et al. (DBMS) – Ch. 3)* **3.2.3.2 The Natural-Join Operation** *(Applies natural join composition rules.)*

#### 4. GATE DA 2026 – Q.42
*(Evaluate tuples returned by a composed relational algebra expression joining and filtering X, Y, Z.)*

* **9.2.3 Operations on n-ary Relations: Selection, Projection, and Join** *(Evaluates Selection, Projection, and Join over X, Y, Z relations.)*
* *(Existing Dependency — Silberschatz et al. (DBMS) – Ch. 3)* **3.2.3.2 The Natural-Join Operation** *(Applies multi-table natural join rules.)*
