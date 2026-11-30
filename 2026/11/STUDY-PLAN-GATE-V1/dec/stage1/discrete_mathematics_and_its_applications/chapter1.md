### Questions Covered Solely by [Discrete Mathematics and Its Applications (7th Edition) – Chapter 1: The Foundations: Logic and Proofs]
*(Using existing dependencies: Chapter 1 of the other 17 indexed GATE DA books (where cross-domain concepts apply; questions solvable with this chapter alone are marked self-contained))*

* **2024:** **Q.29**, **Q.54**
* **2025:** **Q.15**
* **2026:** **Q.5**, **Q.14**, **Q.24**, **Q.38**, **Q.48**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.29
*(Identify propositional formulas over x and y that are tautologies.)*

* **1.1.2 Conditional Statements, Converse, Inverse, Contrapositive, and Biconditionals** *(Applies conditional statement truth definitions p -> q (~p or q).)*
* **1.1.3 Truth Tables, Precedence of Logical Operators, and Bit Operations** *(Evaluates truth tables across compound propositions in x and y.)*
* **1.3.1 Tautologies, Contradictions, and Contingencies** *(Tests tautology status (always true across all 4 truth assignments).)*
* **1.3.2 Logical Equivalences, De Morgan's Laws, and Key Laws of Logic** *(Simplifies implications via logical equivalences.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 1)* No external textbook dependencies required.

#### 2. GATE DA 2024 – Q.54
*(Translate 'All balls are round except balls used in rugby' into equivalent quantified first-order logic sentences.)*

* **1.2.1 Translating English Sentences into Logical Expressions** *(Translates the English exception rule 'All balls are round except balls used in rugby' into logic.)*
* **1.4.1 Predicates, Domains, Universal and Existential Quantifiers** *(Uses universal quantifiers and binary predicates game(ball, rugby), shape(ball, round).)*
* **1.4.3 Logical Equivalences, Negating Quantified Expressions, and Logic Programming** *(Applies contrapositive equivalence between ~game => shape and ~shape => game.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 1)* No external textbook dependencies required.

#### 3. GATE DA 2025 – Q.15
*(Identify logically equivalent propositional statements among implications and disjunctions of p and q.)*

* **1.1.2 Conditional Statements, Converse, Inverse, Contrapositive, and Biconditionals** *(Uses definition of conditional p -> q.)*
* **1.3.2 Logical Equivalences, De Morgan's Laws, and Key Laws of Logic** *(Applies the conditional-disjunction equivalence (p -> q) === (~p v q) to equate S1 and S3.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 1)* No external textbook dependencies required.

#### 4. GATE DA 2026 – Q.5
*(Deduce the truth value of a counterfactual conditional sentence about a movie's commercial success.)*

* **1.1.2 Conditional Statements, Converse, Inverse, Contrapositive, and Biconditionals** *(Interprets counterfactual English conditional 'If his latest movie had been a commercial success, he would have...')*
* **1.2.1 Translating English Sentences into Logical Expressions** *(Translates real-world counterfactual statements into logical implications.)*
* **1.6.1 Valid Arguments and Rules of Inference for Propositional Logic** *(Deduces the valid consequence that his latest movie was not commercially successful.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 1)* No external textbook dependencies required.

#### 5. GATE DA 2026 – Q.14
*(Identify the invalid first-order logic translation ('Each king is a person' using conjunction instead of implication).)*

* **1.4.1 Predicates, Domains, Universal and Existential Quantifiers** *(Uses universal and existential quantifiers to evaluate predicate sentences.)*
* **1.4.3 Logical Equivalences, Negating Quantified Expressions, and Logic Programming** *(Identifies quantifier negation equivalence forall x P(x) <=> ~exists x ~P(x) and spots the classic 'Each A is B' conjunction bug (using & instead of ->).)*
* **1.5.2 Translating Nested Quantifiers and Mathematical Statements** *(Checks two-variable symmetric quantifier statement forall x forall y Classmate(x,y) -> Classmate(y,x).)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 1)* No external textbook dependencies required.

#### 6. GATE DA 2026 – Q.24
*(Identify valid propositional/semantic representations equivalent to logical entailment 'X entails Y'.)*

* **1.1.2 Conditional Statements, Converse, Inverse, Contrapositive, and Biconditionals** *(Distinguishes implication (X -> Y) and English 'if X then Y' from reverse conditional.)*
* **1.3.1 Tautologies, Contradictions, and Contingencies** *(Uses unsatisfiability equivalence: X entails Y iff (X ^ ~Y) is always FALSE.)*
* **1.6.1 Valid Arguments and Rules of Inference for Propositional Logic** *(Connects valid semantic entailment X |= Y to logical tautology of X -> Y.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 1)* No external textbook dependencies required.

#### 7. GATE DA 2026 – Q.38
*(Check equivalent propositional logic formulas for 'A Creative person Succeeds iff also Disciplined'.)*

* **1.1.2 Conditional Statements, Converse, Inverse, Contrapositive, and Biconditionals** *(Models 'if and only if' (biconditional S <=> D) and conditional C -> (S <=> D).)*
* **1.2.1 Translating English Sentences into Logical Expressions** *(Translates 'A Creative person will Succeed iff also Disciplined' into propositional clauses.)*
* **1.3.2 Logical Equivalences, De Morgan's Laws, and Key Laws of Logic** *(Uses truth-table/equivalence rewriting to verify statements (ii) and (iii) while refuting (i).)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 1)* No external textbook dependencies required.

#### 8. GATE DA 2026 – Q.48
*(Identify quantified first-order logic implications over predicate P(x) that are NOT valid.)*

* **1.4.1 Predicates, Domains, Universal and Existential Quantifiers** *(Evaluates domain-nonemptiness validity: forall x P(x) -> exists x P(x) holds, whereas exists -> forall and forall -> exists ~P fail.)*
* **1.4.2 Quantifiers with Restricted Domains and Operator Precedence** *(Constructs small finite-domain counterexamples to disprove invalid quantified formulas.)*
* *(Self-contained in Rosen & Grossman (Discrete Math) – Ch. 1)* No external textbook dependencies required.
