### Questions Covered Solely by [Artificial Intelligence: A Modern Approach (4th Edition) – Chapter 8: First-Order Logic]
*(Using existing dependencies: Russell & Norvig (AIMA) – Chapters 1–7 + Chapters 1–8 across the other 17 indexed GATE DA books)*

* **2024:** **Q.54**
* **2025:** *None*
* **2026:** **Q.14**, **Q.48**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.54
*(Translate 'All balls are round except balls used in rugby' into equivalent quantified first-order logic sentences.)*

* **8.2.6 Quantifiers** *(Applies universal quantifier equivalence to formalize 'All balls are round except balls used in rugby'.)*
* **8.3.1 Assertions and queries in first-order logic** *(Writes domain assertions using predicates game(ball, rugby) and shape(ball, round).)*
* *(Self-contained in Russell & Norvig (AIMA) – Ch. 8)* No external textbook dependencies required.

#### 2. GATE DA 2026 – Q.14
*(Identify the invalid first-order logic translation ('Each king is a person' using conjunction instead of implication).)*

* **8.2.6 Quantifiers** *(Enforces quantifier syntax rules: universal statements require implication (forall x IsKing(x) -> IsPerson(x)), NOT conjunction.)*
* **8.3.2 The kinship domain** *(Models relational predicates like Classmate(x, y) and quantifier duality forall x P(x) <=> ~exists x ~P(x).)*
* *(Self-contained in Russell & Norvig (AIMA) – Ch. 8)* No external textbook dependencies required.

#### 3. GATE DA 2026 – Q.48
*(Identify quantified first-order logic implications over predicate P(x) that are NOT valid.)*

* **8.2.1 Models for first-order logic** *(Tests validity across non-empty FOL domains (forall x P(x) -> exists x P(x) is valid; exists -> forall and forall -> exists ~P fail).)*
* **8.2.6 Quantifiers** *(Evaluates quantifier scope and countermodel construction.)*
* *(Self-contained in Russell & Norvig (AIMA) – Ch. 8)* No external textbook dependencies required.
