### Questions Covered Solely by [Database System Concepts (4th Edition) – Chapter 6: Integrity and Security]
*(Using existing dependencies: Silberschatz et al. (DBMS) – Chapters 1–5 + Chapters 1–6 across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** **Q.56**
* **2026:** **Q.26**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.56
*(Identify candidate keys and NULL rules from SQL DDL schemas Person and Customer with FOREIGN KEY reference.)*

* **6.1.1 Domain Constraints — Concepts & Examples** *(Enforces NOT NULL domain/primary-key constraints on PRIMARY KEY attributes (rejecting NULL for Person.aadhaar while permitting NULL for Customer.phone).)*
* **6.2.1 Basic Concepts** *(Enforces Referential Integrity on FOREIGN KEY (aadhaar) REFERENCES Person(aadhaar) without turning referencing attribute into a candidate key.)*
* *(Existing Dependency — Silberschatz et al. (DBMS) – Ch. 4)* **4.11.2 Schema Definition in SQL** *(Defines SQL CREATE TABLE constraints.)*
* *(Existing Dependency — Silberschatz et al. (DBMS) – Ch. 3)* **3.1.3 Keys** *(Defines candidate key uniqueness.)*

#### 2. GATE DA 2026 – Q.26
*(Determine which insert/delete operations on referencing relation S and referenced relation R never violate a foreign key constraint.)*

* **6.2.3 Database Modification** *(Applies Database Modification rules under Referential Integrity: inserting into referenced relation r or deleting from referencing relation s NEVER violates foreign key s(E) -> r(A).)*
* *(Existing Dependency — Silberschatz et al. (DBMS) – Ch. 3)* **3.1.3 Keys** *(Defines referencing and referenced relations.)*
