### Questions Covered Solely by [Database System Concepts (4th Edition) – Chapter 3: Relational Model]
*(Using existing dependencies: Silberschatz et al. (DBMS) – Chapters 1–2 + Chapters 1–3 across the other 17 indexed GATE DA books)*

* **2024:** **Q.26**
* **2025:** **Q.17**, **Q.62**
* **2026:** **Q.26**, **Q.42**, **Q.59**

*Borderline: **GATE DA 2025 – Q.56** tests candidate keys, primary keys, and foreign keys covered in `3.1.3` (and DDL overview `1.5.1`), though parsing SQL `CREATE TABLE ... PRIMARY KEY / FOREIGN KEY` syntax formally requires **Chapter 4 / Chapter 6**.*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.26
*(Identify the relational algebra expression verifying every Team.name appears in Defender or Forward.)*

* **3.2.1.2 The Project Operation** *(Projects Team, Defender, and Forward onto the 'name' attribute.)*
* **3.2.1.4 The Union Operation** *(Forms the union of Defender and Forward player names.)*
* **3.2.1.5 The Set Difference Operation** *(Uses set difference Pi_name(Team) - (...) = empty set to enforce subset inclusion.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 2)* **2.1.1 Set Notation, Empty Set, Subsets, and Equality of Sets** *(Uses subset inclusion equivalence A subseteq B iff A - B = empty.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 2)* **2.2.1 Union, Intersection, Complement, Difference, and Symmetric Difference** *(Applies union and set-difference definitions.)*

#### 2. GATE DA 2025 – Q.17
*(Interpret a relational algebra expression combining selection, natural join, and projection on Car, Make, Own.)*

* **3.2.1.1 The Select Operation** *(Filters Make with sigma_{maker='ABC'} and Car with sigma_{color='red'}.)*
* **3.2.1.2 The Project Operation** *(Projects final tuples onto attribute 'owner'.)*
* **3.2.1.3 Composition of Relational Operations** *(Composes nested selection, join, and projection operators inside-out.)*
* **3.2.3.2 The Natural-Join Operation** *(Computes natural joins across Make, Car (on model), and Own (on serial) to yield all owners of a red car made by ABC.)*
* *(Self-contained in Silberschatz et al. (DBMS) – Ch. 3)* No external textbook dependencies required.

#### 3. GATE DA 2025 – Q.62
*(Evaluate tuples returned by a relational algebra division query on Loan and Borrower relations.)*

* **3.2.1.2 The Project Operation** *(Projects (Loan join Borrower) onto (branch_name, customer_name) and Loan onto (branch_name).)*
* **3.2.3.2 The Natural-Join Operation** *(Performs natural join between Loan and Borrower on loan_num.)*
* **3.2.3.3 The Division Operation** *(Applies the relational division operator (div) to find customers borrowing at ALL branch names present in Loan (or empty/matching count on table rows).)*
* *(Self-contained in Silberschatz et al. (DBMS) – Ch. 3)* No external textbook dependencies required.

#### 4. GATE DA 2026 – Q.26
*(Determine which insert/delete operations on referencing relation S and referenced relation R never violate a foreign key constraint.)*

* **3.1.3 Keys** *(Defines primary key, referencing relation s, referenced relation r, and foreign key invariants: inserting into r or deleting from s never violates E -> A referential integrity.)*
* *(Self-contained in Silberschatz et al. (DBMS) – Ch. 3)* No external textbook dependencies required.

#### 5. GATE DA 2026 – Q.42
*(Evaluate tuples returned by a composed relational algebra expression joining and filtering X, Y, Z.)*

* **3.2.1.1 The Select Operation** *(Applies disjunctive selection sigma_{Q=Q3 or R=R2} and conjunctive selection sigma_{S>1}.)*
* **3.2.1.2 The Project Operation** *(Projects the resulting joined relation onto {P, R, S}.)*
* **3.2.1.3 Composition of Relational Operations** *(Composes selections, inner natural joins, and outer natural join sequentially.)*
* **3.2.3.2 The Natural-Join Operation** *(Evaluates natural joins X join Y (on P, Q), Y join Z (on P), and the final join on (P, S).)*
* *(Self-contained in Silberschatz et al. (DBMS) – Ch. 3)* No external textbook dependencies required.

#### 6. GATE DA 2026 – Q.59
*(Count tuples returned by a Tuple Relational Calculus expression with existential quantifiers over X and Y.)*

* **3.6.1 Example Queries** *(Traces existential Tuple Relational Calculus queries joining tuple variables t, z in X and m in Y.)*
* **3.6.2 Formal Definition** *(Applies formal TRC satisfaction semantics t in X and (exists z in X ...) and (exists m in Y ...) over small finite relations.)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 1)* **1.4.1 Predicates, Domains, Universal and Existential Quantifiers** *(Interprets existential quantifiers and conjunction truth conditions.)*
