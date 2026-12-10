### Questions Covered Solely by [Database System Concepts (4th Edition) – Chapter 2: Entity-Relationship Model]
*(Using existing dependencies: Silberschatz et al. (DBMS) – Chapter 1 + Chapters 1–2 across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** *None*
* **2026:** **Q.61**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2026 – Q.61
*(Find the minimum number of 3NF tables obtained by reducing a 2-entity ER diagram with a multivalued attribute and M:N total relationship.)*

* **2.2.1 Mapping Cardinalities** *(Handles M:N mapping cardinality between E1 and E2 requiring a separate relationship table.)*
* **2.2.2 Participation Constraints** *(Interprets total participation of both E1 and E2 in M:N relationship R12 (cannot merge R12 into either entity table).)*
* **2.9.1 Tabular Representation of Strong Entity Sets** *(Maps strong entity sets E1 and E2 to one relation each with primary keys A11 and A21.)*
* **2.9.3 Tabular Representation of Relationship Sets** *(Creates a dedicated table for many-to-many relationship R12(A11, A21).)*
* **2.9.5 Multivalued Attributes** *(Separates multivalued attribute A22 of E2 into its own relation E2_A22(A21, A22), giving 4 total relations.)*
* *(General Math/CS Dependency)* Given no extra functional dependencies exist, every generated table's key preserves 3NF.
