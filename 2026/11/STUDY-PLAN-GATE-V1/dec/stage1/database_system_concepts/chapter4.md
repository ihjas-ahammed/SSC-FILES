### Questions Covered Solely by [Database System Concepts (4th Edition) – Chapter 4: SQL]
*(Using existing dependencies: Silberschatz et al. (DBMS) – Chapters 1–3 + Chapters 1–4 across the other 17 indexed GATE DA books)*

* **2024:** **Q.31**
* **2025:** **Q.33**, **Q.46**, **Q.56**
* **2026:** **Q.51**, **Q.60**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.31
*(Count rows returned by an SQL join query across Raider and Team tables with City='Jaipur' and RaidPoints > 200.)*

* **4.2.1 The select Clause** *(Evaluates SELECT * output columns from Cartesian join.)*
* **4.2.2 The where Clause** *(Filters rows using WHERE Raider.ID = Team.ID AND City='Jaipur' AND RaidPoints > 200.)*
* **4.2.3 The from Clause** *(Evaluates comma-separated FROM Raider, Team join across tables.)*
* *(Self-contained in Silberschatz et al. (DBMS) – Ch. 4)* No external textbook dependencies required.

#### 2. GATE DA 2025 – Q.33
*(Evaluate tuples returned by a nested SQL subquery comparing Loan amounts against MAX(amount) in 'SR Nagar'.)*

* **4.2.2 The where Clause** *(Evaluates outer WHERE L1.amount > (...) filtering across tuples of Loan.)*
* **4.4.1 Aggregate Functions — Concepts & Examples** *(Computes MAX(L2.amount) over 'SR Nagar' branch rows (= 65,000).)*
* **4.6.2 Set Comparison** *(Evaluates nested subquery returning scalar maximum compared against L1.amount.)*
* *(Self-contained in Silberschatz et al. (DBMS) – Ch. 4)* No external textbook dependencies required.

#### 3. GATE DA 2025 – Q.46
*(Count tuples returned by SQL SELECT D1, D2, sum(val) FROM Facts GROUP BY CUBE (D1, D2) (3x2 cardinalities -> 12).)*

* **4.4.1 Aggregate Functions — Concepts & Examples** *(Applies aggregate sum(val) over groups defined by GROUP BY.)*
* **4.10.2 Join Types and Conditions** *(Evaluates grouping extensions over dimensions D1 and D2.)*
* *(Existing Dependency — Han & Kamber (Data Mining) – Ch. 4)* **4.2.1 Data Cube: A Multidimensional Data Model** *(Defines CUBE(D1, D2) generating all (3+1)*(2+1) = 12 sub-aggregate tuples.)*

#### 4. GATE DA 2025 – Q.56
*(Identify candidate keys and NULL rules from SQL DDL schemas Person and Customer with FOREIGN KEY reference.)*

* **4.5.1 Null Values — Concepts & Examples** *(Applies SQL NULL semantics: non-key attributes (phone) without NOT NULL accept NULL, whereas PRIMARY KEY attributes cannot.)*
* **4.11.2 Schema Definition in SQL** *(Parses CREATE TABLE DDL syntax declaring PRIMARY KEY (aadhaar in Person, email in Customer) and FOREIGN KEY references.)*
* *(Existing Dependency — Silberschatz et al. (DBMS) – Ch. 3)* **3.1.3 Keys** *(Distinguishes candidate keys vs. foreign keys (aadhaar in Customer can repeat and is not unique/candidate key).)*

#### 5. GATE DA 2026 – Q.51
*(Select correct SQL queries computing TeamSize per employee via self-join or derived-table GROUP BY COUNT(TeamID).)*

* **4.2.2 The where Clause** *(Matches Employee.TeamID = B.TeamID in outer query.)*
* **4.4.1 Aggregate Functions — Concepts & Examples** *(Computes COUNT(TeamID) per TeamID group via GROUP BY.)*
* **4.8.1 Derived Relations** *(Evaluates derived relation (subquery in FROM clause) computing TeamSize per TeamID while rejecting ungrouped/wrongly grouped options.)*
* *(Self-contained in Silberschatz et al. (DBMS) – Ch. 4)* No external textbook dependencies required.

#### 6. GATE DA 2026 – Q.60
*(Count rows returned by a doubly-nested correlated SQL query over Account balances.)*

* **4.2.5 Tuple Variables** *(Binds distinct tuple variables Account AS A, AS B, AS C in outer and inner queries.)*
* **4.4.1 Aggregate Functions — Concepts & Examples** *(Evaluates correlated COUNT(*) aggregates for B and C relative to A.Balance.)*
* **4.6.2 Set Comparison** *(Tests inequality between the two correlated scalar subqueries row by row on Account balances {5000, 5000, 10000, 15000, 18000}.)*
* *(Self-contained in Silberschatz et al. (DBMS) – Ch. 4)* No external textbook dependencies required.
