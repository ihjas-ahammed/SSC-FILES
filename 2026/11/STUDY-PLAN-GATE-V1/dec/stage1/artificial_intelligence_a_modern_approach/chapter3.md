### Questions Covered Solely by [Artificial Intelligence: A Modern Approach (4th Edition) – Chapter 3: Solving Problems by Searching]
*(Using existing dependencies: Russell & Norvig (AIMA) – Chapters 1–2 + Chapters 1–3 across the other 17 indexed GATE DA books)*

* **2024:** **Q.23**, **Q.44**
* **2025:** **Q.44**
* **2026:** **Q.13**

*Borderline: **GATE DA 2025 – Q.58** (inferring impossible edges from unweighted shortest paths in a graph) uses shortest-path reasoning compatible with Chapter 3 (`3.4.1`), though formal undirected graph metric properties belong primarily to Graph Theory (CLRS Ch. 22 / Rosen Ch. 10).*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.23
*(Determine which combination of two admissible A* heuristics h1 and h2 (|h1 - h2|) remains always admissible.)*

* **3.5.2 A*search** *(Defines A* search f(n) = g(n) + h(n) and optimality under admissible heuristics.)*
* **3.6 Heuristic Functions** *(Defines admissible heuristics (0 <= h(n) <= h*(n)); since h1, h2 <= h*, |h1(n) - h2(n)| <= max(h1, h2) <= h*(n) always holds.)*
* *(General Math/CS Dependency)* Absolute-value inequality properties (high-school algebra).

#### 2. GATE DA 2024 – Q.44
*(Compare the number of states expanded by BFS vs. DFS from start state 1 to goal state 6 with successors n+1, n+2.)*

* **3.3.2 Search data structures** *(Explains frontier (unexpanded list) and reached/visited state tracking to prevent re-expansion.)*
* **3.4.1 Breadth-first search** *(Defines Breadth-First Search (FIFO frontier expansion level by level).)*
* **3.4.3 Depth-first search and the problem of memory** *(Defines Depth-First Search (LIFO frontier expansion, prioritizing smallest index first per the tie-break rule).)*
* **3.4.6 Comparing uninformed search algorithms** *(Contrasts node-expansion counts of BFS vs. DFS until reaching the goal state 6.)*
* *(Self-contained in Russell & Norvig (AIMA) – Ch. 3)* No external textbook dependencies required.

#### 3. GATE DA 2025 – Q.44
*(Determine the exact node expansion order of A* search on a weighted state graph with heuristic values h.)*

* **3.3.1 Best-first search** *(Uses priority queue ordering on evaluation function f(n) to pick the next node for expansion.)*
* **3.3.3 Redundant paths** *(Tracks lower-cost paths and previously reached states along alternate routes (e.g., S->E->B vs. S->A->B).)*
* **3.5.2 A*search** *(Executes A* graph search using f(n) = g(n) + h(n) step by step from S to goal G.)*
* *(Self-contained in Russell & Norvig (AIMA) – Ch. 3)* No external textbook dependencies required.

#### 4. GATE DA 2026 – Q.13
*(Identify which search algorithm (A* search) is NOT an uninformed search strategy.)*

* **3.4 Uninformed Search Strategies** *(Enumerates uninformed search strategies including Breadth-First Search (3.4.1), Depth-First Search (3.4.3), and Depth-Limited Search (3.4.4).)*
* **3.5 Informed (Heuristic) Search Strategies** *(Classifies A* search (3.5.2) as an informed (heuristic) search strategy rather than uninformed.)*
* *(Self-contained in Russell & Norvig (AIMA) – Ch. 3)* No external textbook dependencies required.
