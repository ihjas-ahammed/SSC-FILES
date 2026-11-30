### Questions Covered Solely by [Discrete Mathematics and Its Applications (7th Edition) – Chapter 6: Counting]
*(Using existing dependencies: Rosen & Grossman (Discrete Math) – Chapters 1–5 + Chapters 1–6 across the other 17 indexed GATE DA books)*

* **2024:** **Q.3**, **Q.7**
* **2025:** *None*
* **2026:** **Q.19**, **Q.20**, **Q.33**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.3
*(Count 4-digit positive integers divisible by 3 using distinct digits from {1, 3, 4, 6, 7}.)*

* **6.3.1 r-Permutations and P(n, r)** *(Applies r-permutations P(4, 4) = 4! to each valid 4-digit subset divisible by 3.)*
* **6.1.1 The Product Rule and The Sum Rule** *(Applies Sum Rule across the two valid digit subsets (excluding 3 or 6): 24 + 24 = 48.)*
* *(Existing Dependency — Dinesh Khattar (Quant) – Ch. 1)* **1.2.4 Tests of Divisibility (by 2, 3, 4, 5, 6, 8, 9, 10, 11)** *(Uses divisibility rule by 3.)*

#### 2. GATE DA 2024 – Q.7
*(Find the probability of having 2 girls and 1 boy in a 3-child family with equal 1/2 birth probability.)*

* **6.3.2 r-Combinations and C(n, r)** *(Counts C(3, 2) = 3 gender combinations among 2^3 = 8 child sequences.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 2)* **2.5.1 Uniform Probability Spaces and Combinatorial Examples** *(Converts combinatorial ratio 3/8 to probability.)*

#### 3. GATE DA 2026 – Q.19
*(Find the probability that the product of elements in a random non-empty subset M of {1, 2, ..., 2026} is even.)*

* **6.1.1 The Product Rule and The Sum Rule** *(Counts subsets of odd integers (2^1013 - 1) vs. all non-empty subsets (2^2026 - 1).)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 2)* **2.5.1 Uniform Probability Spaces and Combinatorial Examples** *(Applies uniform subset probability.)*

#### 4. GATE DA 2026 – Q.20
*(Find the probability that a uniform non-negative integer solution to n1+n2+n3+n4=20 has all n_i > 0.)*

* **6.5.1 Permutations and Combinations with Repetition (Stars and Bars)** *(Applies Stars-and-Bars formula C(n + r - 1, r - 1) directly for both non-negative C(23, 3) and positive C(19, 3) solutions to n1+n2+n3+n4=20.)*
* *(Existing Dependency — Sheldon Ross (First Course in Probability) – Ch. 2)* **2.5.1 Uniform Probability Spaces and Combinatorial Examples** *(Computes uniform probability C(19, 3) / C(23, 3).)*

#### 5. GATE DA 2026 – Q.33
*(Count bijections f: {1,2,3,4} -> {1,2,3,4} satisfying the involution property f(f(n)) = n.)*

* **6.1.1 The Product Rule and The Sum Rule** *(Applies Sum & Product Rules across fixed-point/transposition cycle cases of involutions on {1,2,3,4}.)*
* **6.3.2 r-Combinations and C(n, r)** *(Counts 1-transposition C(4,2)=6 and 2-disjoint-transposition (1/2)C(4,2)C(2,2)=3 bijections (+ identity = 10).)*
* *(Existing Dependency — Rosen & Grossman (Discrete Math) – Ch. 2)* **2.3.2 One-to-One (Injective), Onto (Surjective), and Bijective Functions** *(Defines bijective functions satisfying f(f(n)) = n.)*
