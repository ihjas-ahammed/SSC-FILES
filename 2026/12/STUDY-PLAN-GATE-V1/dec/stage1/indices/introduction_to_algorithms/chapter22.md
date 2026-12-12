### Questions Covered Solely by [Introduction to Algorithms (3rd Edition) – Chapter 22: Elementary Graph Algorithms]
*(Using existing dependencies: Cormen et al. (CLRS) – Chapters 1–21 + Chapters 1–22 across the other 17 indexed GATE DA books)*

* **2024:** **Q.14**
* **2025:** **Q.58**, **Q.65**
* **2026:** **Q.40**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.14
*(Undirected DFS, with d[u] the shortest-path distance from s: an edge (u, v) with d[u] < d[v] first explored from u to v becomes a tree edge.)*

* **22.3 Depth-first search** *(Defines the DFS process and the discovery and finish times of vertices.)*
* **22.3.2 Classification of edges** *(Tree, back, forward and cross edges, which determines the type of edge explored.)*

#### 2. GATE DA 2025 – Q.58
*(Given shortest-path subgraphs in an unweighted undirected graph, which edges can be inferred to be absent.)*

* **22.2.2 Shortest paths** *(Breadth-first search gives shortest-path distances in an unweighted graph, which constrain which edges can exist.)*

#### 3. GATE DA 2025 – Q.65
*(DFS from vertex 0 on edges i to i+1 and i+2 (i < j), adjacency lists in decreasing order: count the vertices discovered after vertex 50.)*

* **22.3 Depth-first search** *(DFS visits vertices from the start vertex and records discovery order.)*
* **22.3.1 Properties of depth-first search** *(Parenthesis theorem and discovery-order properties that determine which vertices are reached first.)*

#### 4. GATE DA 2026 – Q.40
*(G may contain cycles and G^R reverses every edge: which reachability statement between DFS on G and BFS on G^R always holds (u reached from v in G implies v reached from u in G^R).)*

* **22.2.2 Shortest paths** *(BFS from a source discovers exactly the vertices reachable from it.)*
* **22.3.1 Properties of depth-first search** *(DFS from a vertex reaches the vertices connected to it by directed paths.)*
* **22.5 Strongly connected components** *(Defines the transpose graph, in which every path is reversed.)*
