### Questions Covered Solely by [Discrete Mathematics and Its Applications (7th Edition) – Chapter 4: Number Theory and Cryptography]
*(Using existing dependencies: Rosen & Grossman (Discrete Math) – Chapters 1–3 + Chapters 1–4 across the other 17 indexed GATE DA books)*

* **2024:** **Q.3**
* **2025:** *None*
* **2026:** **Q.2**, **Q.9**, **Q.21**

*Borderline: **GATE DA 2024 – Q.16** matches Lookup Operation -> Hash Tables via `4.5.1`, and finishes cleanly in Wave 6 once FIFO Queues & LIFO Stacks arrive in **Goodrich Ch. 6**.*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.3
*(Count 4-digit positive integers divisible by 3 using distinct digits from {1, 3, 4, 6, 7}.)*

* **4.1.1 Divisibility Properties and the Division Algorithm** *(Uses base-10 divisibility by 3 congruence property on digit sums.)*
* *(Existing Dependency — Dinesh Khattar (Quant) – Ch. 1)* **1.2.4 Tests of Divisibility (by 2, 3, 4, 5, 6, 8, 9, 10, 11)** *(Filters 4-digit subsets divisible by 3.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 1)* **1.3.1 Distinct Objects and Factorial Permutations** *(Counts 4! permutations per valid subset.)*

#### 2. GATE DA 2026 – Q.2
*(Find the sum of digits of a three-digit number whose digits have product 70.)*

* **4.3.1 Prime Numbers, Fundamental Theorem of Arithmetic, and Distribution of Primes** *(Applies Fundamental Theorem of Arithmetic (unique prime factorization 70 = 2 * 5 * 7) to identify the three digits.)*
* *(Existing Dependency — Dinesh Khattar (Quant) – Ch. 2)* **2.1.2 Methods of Finding H.C.F. (Prime Factorization and Division)** *(Constrains digits to single-digit integers 1..9.)*

#### 3. GATE DA 2026 – Q.9
*(Solve a digit-puzzle with consecutive two-digit integers (PQ)^2 + (RS)^2 = XYP for distinct whole-number digits.)*

* **4.1.2 Congruences and Congruence Classes Modulo m** *(Uses congruences modulo 10 to determine last digits Q^2 + (Q+1)^2 === P (mod 10) for consecutive squares.)*
* *(Existing Dependency — Dinesh Khattar (Quant) – Ch. 3)* **3.1.1 Definition of Square and Perfect Square Properties** *(Analyzes perfect-square last-digit constraints.)*

#### 4. GATE DA 2026 – Q.21
*(Evaluate M^2026 where M is a 2x2 planar rotation matrix by angle theta = 2pi/5.)*

* **4.1.2 Congruences and Congruence Classes Modulo m** *(Applies modular reduction 2026 === 1 (mod 5) to simplify rotation power M^{2026} = M^1.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.9.1 Rotations in R2** *(Establishes M^5 = I2 for rotation angle 2pi/5.)*
