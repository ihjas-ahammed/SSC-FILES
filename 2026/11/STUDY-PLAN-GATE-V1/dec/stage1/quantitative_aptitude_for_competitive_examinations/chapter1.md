### Questions Covered Solely by [Quantitative Aptitude for Competitive Examinations (4th Edition) – Chapter 1: Numbers]
*(Using existing dependencies: Chapter 1 of the other 17 indexed GATE DA books (where cross-domain concepts apply; questions solvable with this chapter alone are marked self-contained))*

* **2024:** **Q.3**
* **2025:** *None*
* **2026:** **Q.2**, **Q.9**, **Q.19**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.3
*(Count 4-digit positive integers divisible by 3 using distinct digits from {1, 3, 4, 6, 7}.)*

* **1.2.4 Tests of Divisibility (by 2, 3, 4, 5, 6, 8, 9, 10, 11)** *(Applies Test of Divisibility by 3 (sum of digits divisible by 3) to filter 4-digit subsets of {1, 3, 4, 6, 7}.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.3.1 Distinct Objects and Factorial Permutations** *(Counts 4! permutations for each valid 4-digit subset (4! + 4! = 48).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.4.2 Permutations and Combinations** *(Applies factorial permutation counting.)*

#### 2. GATE DA 2026 – Q.2
*(Find the sum of digits of a three-digit number whose digits have product 70.)*

* **1.1.1 Concept of Numbers, Numerals, and Place Value** *(Uses place-value digit constraints (each digit in 1..9) for a 3-digit integer.)*
* **1.1.4 Even, Odd, Prime, and Composite Numbers** *(Decomposes 70 using prime factors 2, 5, 7 to determine unique digits {2, 5, 7} summing to 14.)*
* *(General Math/CS Dependency)* Basic prime factorization of 70 = 2 * 5 * 7.

#### 3. GATE DA 2026 – Q.9
*(Solve a digit-puzzle with consecutive two-digit integers (PQ)^2 + (RS)^2 = XYP for distinct whole-number digits.)*

* **1.1.1 Concept of Numbers, Numerals, and Place Value** *(Represents two-digit numbers PQ = 10P + Q, RS = 10R + S and three-digit sum XYP via place value.)*
* **1.2.2 Distributive Laws and Squares** *(Expands consecutive squares (PQ)^2 + (PQ+1)^2 to bound candidate numbers.)*
* *(General Math/CS Dependency)* Digit arithmetic and trial checking.

#### 4. GATE DA 2026 – Q.19
*(Find the probability that the product of elements in a random non-empty subset M of {1, 2, ..., 2026} is even.)*

* **1.1.4 Even, Odd, Prime, and Composite Numbers** *(Applies even/odd integer parity: a product of integers is odd iff every chosen integer is odd (so 1013 odd choices exist in 1..2026).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.3.2 Elementary Probability Properties (Properties A–D)** *(Applies complement probability 1 - P(all elements odd).)*
* *(Existing Dependency — John A. Rice (Math Stats) – Ch. 1)* **1.4.2 Permutations and Combinations** *(Counts non-empty subsets (2^2026 - 1 total, 2^1013 - 1 all-odd).)*
