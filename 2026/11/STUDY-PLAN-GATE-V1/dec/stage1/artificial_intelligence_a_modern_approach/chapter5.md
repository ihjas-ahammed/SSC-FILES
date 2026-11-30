### Questions Covered Solely by [Artificial Intelligence: A Modern Approach (4th Edition) – Chapter 5: Adversarial Search and Games]
*(Using existing dependencies: Russell & Norvig (AIMA) – Chapters 1–4 + Chapters 1–5 across the other 17 indexed GATE DA books)*

* **2024:** **Q.25**
* **2025:** **Q.43**
* **2026:** **Q.30**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.25
*(Identify the definitions of alpha (highest value along MAX path) and beta (lowest value along MIN path) in alpha-beta pruning.)*

* **5.2.3 Alpha–Beta Pruning** *(Defines alpha as the value of the best (highest-value) choice found so far along the path for MAX, and beta as the lowest-value choice found so far along the path for MIN.)*
* *(Self-contained in Russell & Norvig (AIMA) – Ch. 5)* No external textbook dependencies required.

#### 2. GATE DA 2025 – Q.43
*(Determine parameter ranges of x and y for which right children are pruned by alpha-beta pruning in two game trees.)*

* **5.2.1 The minimax search algorithm** *(Evaluates MAX/MIN node backing-up rules in both game trees.)*
* **5.2.3 Alpha–Beta Pruning** *(Applies left-to-right alpha-beta cutoff (`beta <= alpha` at MIN nodes B and E under MAX roots A (`alpha = 2`) and C (`alpha = 5`)) to determine pruning ranges `x <= 2` and `y <= 5`.)*
* *(Self-contained in Russell & Norvig (AIMA) – Ch. 5)* No external textbook dependencies required.

#### 3. GATE DA 2026 – Q.30
*(Find the optimal first move for MAX at the root of a two-player Minimax game tree.)*

* **5.2.1 The minimax search algorithm** *(Applies bottom-up two-ply Minimax evaluation at MIN nodes (min(8,6,-1)=-1, min(1,5,7)=1, min(-4,-3,-12)=-12) and MAX at root (strategy 2 yields max value 1).)*
* *(Self-contained in Russell & Norvig (AIMA) – Ch. 5)* No external textbook dependencies required.
