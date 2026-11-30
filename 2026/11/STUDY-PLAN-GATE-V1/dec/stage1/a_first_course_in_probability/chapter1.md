### Questions Covered Solely by [A First Course in Probability (10th Edition) – Chapter 1: Combinatorial Analysis]
*(Using existing dependencies: Chapter 1 of the other 17 indexed GATE DA books (where cross-domain concepts apply; questions solvable with this chapter alone are marked self-contained))*

* **2024:** **Q.3**, **Q.7**
* **2025:** *None*
* **2026:** **Q.19**, **Q.20**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.3
*(Count 4-digit positive integers divisible by 3 using distinct digits from {1, 3, 4, 6, 7}.)*

* **1.2.2 Generalized Basic Principle of Counting** *(Applies generalized counting principle across digit positions without repetition.)*
* **1.3.1 Distinct Objects and Factorial Permutations** *(Computes 4! permutations for each valid 4-digit subset whose digit sum is divisible by 3.)*
* *(Existing Dependency — Dinesh Khattar (Quant) – Ch. 1)* **1.2.4 Tests of Divisibility (by 2, 3, 4, 5, 6, 8, 9, 10, 11)** *(Filters valid 4-digit subsets using the divisibility-by-3 rule.)*

#### 2. GATE DA 2024 – Q.7
*(Find the probability of having 2 girls and 1 boy in a 3-child family with equal 1/2 birth probability.)*

* **1.4.1 Binomial Coefficients and Pascal's Identity** *(Counts C(3, 2) = 3 arrangements of 2 girls and 1 boy among 2^3 = 8 child sequences.)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.3.1 Axioms of Probability Measures** *(Supplies equal-likelihood probability measure over sample space outcomes.)*
* *(General Math/CS Dependency)* Combinatorics alone counts numerator/denominator; probability axioms appear in Ross Ch. 2 (and Rice Ch. 1 in Wave 1).

#### 3. GATE DA 2026 – Q.19
*(Find the probability that the product of elements in a random non-empty subset M of {1, 2, ..., 2026} is even.)*

* **1.4.2 The Binomial Theorem** *(Uses subset-sum / Binomial Theorem identity sum C(n, k) = 2^n to count 2^2026 - 1 non-empty subsets and 2^1013 - 1 odd-only subsets.)*
* *(Existing Dependency — Dinesh Khattar (Quant) – Ch. 1)* **1.1.4 Even, Odd, Prime, and Composite Numbers** *(Determines integer product parity (even iff at least one even factor).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.3.2 Elementary Probability Properties (Properties A–D)** *(Applies complement rule 1 - P(all odd).)*

#### 4. GATE DA 2026 – Q.20
*(Find the probability that a uniform non-negative integer solution to n1+n2+n3+n4=20 has all n_i > 0.)*

* **1.6.1 Positive Integer Solutions (Proposition 6.1)** *(Applies Proposition 6.1 (Stars-and-Bars) to count positive integer solutions to n1+n2+n3+n4=20: C(19, 3).)*
* **1.6.2 Nonnegative Integer Solutions (Proposition 6.2 & Stars-and-Bars)** *(Applies Proposition 6.2 to count non-negative integer solutions: C(23, 3).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.3.1 Axioms of Probability Measures** *(Computes equally likely probability ratio C(19,3) / C(23,3).)*
