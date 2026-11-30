### Questions Covered Solely by [Database System Concepts (4th Edition) – Chapter 7: Relational-Database Design]
*(Using existing dependencies: Silberschatz et al. (DBMS) – Chapters 1–6 + Chapters 1–7 across the other 17 indexed GATE DA books)*

* **2024:** **Q.46**
* **2025:** **Q.16**, **Q.57**
* **2026:** **Q.17**, **Q.61**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.46
*(Derive valid functional dependencies from {U->V, U->W, WX->Y, WX->Z, V->X} on R(U,V,W,X,Y,Z).)*

* **7.3.2 Closure of a Set of Functional Dependencies** *(Applies Armstrong's axioms (transitivity, augmentation, decomposition) to test derivable FDs.)*
* **7.3.3 Closure of Attribute Sets** *(Computes attribute closures (VW)^+ = {V,W,X,Y,Z} and (WX)^+ = {W,X,Y,Z} to identify derived FDs VW->YZ, WX->YZ, VW->Y.)*
* *(Self-contained in Silberschatz et al. (DBMS) – Ch. 7)* No external textbook dependencies required.

#### 2. GATE DA 2025 – Q.16
*(Identify which relational operator (Join) must execute more frequently when decomposition is not dependency-preserving.)*

* **7.5.2 Dependency Preservation** *(Defines dependency preservation of a relational decomposition.)*
* **7.6.3 Dependency Preservation** *(Explains that non-dependency-preserving decompositions force expensive Join operations to validate cross-table FDs on updates.)*
* *(Existing Dependency — Silberschatz et al. (DBMS) – Ch. 3)* **3.2.3.2 The Natural-Join Operation** *(Identifies Join as the relational operator reconstructing original relation attributes.)*

#### 3. GATE DA 2025 – Q.57
*(Find all candidate keys and check BCNF status of relation R(ABCDEFG) with FDs {A->BCEF, E->DG, BC->A}.)*

* **7.3.3 Closure of Attribute Sets** *(Computes attribute closures A^+ = ABCDEFG and (BC)^+ = ABCDEFG to confirm candidate keys {A, BC} (E^+ = DEG is not a superkey).)*
* **7.6.1 Definition** *(Checks BCNF violation: E -> DG violates BCNF since E is not a superkey of R.)*
* *(Self-contained in Silberschatz et al. (DBMS) – Ch. 7)* No external textbook dependencies required.

#### 4. GATE DA 2026 – Q.17
*(Find all candidate keys (AD, ED, CD) of R(A,B,C,D,E) under F = {A->BC, CD->E, E->A}.)*

* **7.3.3 Closure of Attribute Sets** *(Computes attribute closures (AD)^+ = ABCDE, (ED)^+ = ABCDE, and (CD)^+ = ABCDE under F={A->BC, CD->E, E->A} to find all three candidate keys AD, ED, and CD.)*
* *(Self-contained in Silberschatz et al. (DBMS) – Ch. 7)* No external textbook dependencies required.

#### 5. GATE DA 2026 – Q.61
*(Find the minimum number of 3NF tables obtained by reducing a 2-entity ER diagram with a multivalued attribute and M:N total relationship.)*

* **7.7.1 Definition** *(Verifies that all tables produced by ER-to-table reduction are in Third Normal Form (3NF) when no extra functional dependencies exist.)*
* **7.10.1 E-R Model and Normalization** *(Connects E-R schema translation directly to normalized 3NF relations.)*
* *(Existing Dependency — Silberschatz et al. (DBMS) – Ch. 2)* **2.9.1 Tabular Representation of Strong Entity Sets** *(Maps strong entities E1, E2, M:N relationship R12, and multivalued attribute A22 to 4 tables.)*
