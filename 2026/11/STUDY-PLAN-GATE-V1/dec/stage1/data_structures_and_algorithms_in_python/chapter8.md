### Questions Covered Solely by [Data Structures and Algorithms in Python – Chapter 8: Trees]
*(Using existing dependencies: Goodrich et al. (DSA in Python) – Chapters 1–7 + Chapters 1–8 across the other 17 indexed GATE DA books)*

* **2024:** **Q.28**, **Q.38**, **Q.52**
* **2025:** *None*
* **2026:** **Q.25**

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.28
*(Determine which pairs of traversals (Preorder/Inorder/Postorder) uniquely reconstruct a full binary tree.)*

* **8.2.2 Properties of Binary Trees** *(Uses full (proper) binary tree structure where every internal node has 0 or 2 children.)*
* **8.4.1 Preorder and Postorder Traversals of General Trees** *(Applies Preorder and Postorder traversals (for a full binary tree, Preorder + Postorder ALSO uniquely reconstructs the tree!).)*
* **8.4.3 Inorder Traversal of a Binary Tree** *(Applies Inorder traversal; Inorder + Preorder and Inorder + Postorder reconstruct any binary tree.)*
* **8.4.5 Applications of Tree Traversals** *(Synthesizes tree reconstruction from pairs of traversal sequences.)*
* *(Self-contained in Goodrich et al. (DSA in Python) – Ch. 8)* No external textbook dependencies required.

#### 2. GATE DA 2024 – Q.38
*(Trace recursive dictionary tree-traversal Python code to compute the number of nodes returned by count(child_dict, 0).)*

* **8.1.1 Tree Definitions and Properties** *(Models child_dict as a general rooted tree hierarchy.)*
* **8.4.4 Implementing Tree Traversals in Python** *(Traces recursive postorder-like traversal count(child_dict, 0) summing subtree sizes (= 9 nodes total).)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 4)* **4.1.4 File Systems** *(Uses recursive tree traversal.)*
* *(Existing Dependency — Goodrich et al. (DSA in Python) – Ch. 1)* **1.2.3 Python’s Built-In Classes** *(Uses Python dict lookups.)*

#### 3. GATE DA 2024 – Q.52
*(Verify structural inequalities relating height H, internal nodes I, leaves L, and total nodes N in a rooted binary tree.)*

* **8.2.2 Properties of Binary Trees** *(Applies Properties of Binary Trees over height H, internal nodes I, leaf nodes L, and total nodes N: H + 1 <= N <= 2^{H+1} - 1 and L <= I + 1 hold for every rooted binary tree.)*
* *(Self-contained in Goodrich et al. (DSA in Python) – Ch. 8)* No external textbook dependencies required.

#### 4. GATE DA 2026 – Q.25
*(Reconstruct a binary tree from Pre-order [P,Q,S,E,R,F,G] and In-order [S,Q,E,P,F,R,G] traversals to verify structure and Post-order.)*

* **8.4.1 Preorder and Postorder Traversals of General Trees** *(Identifies root from Preorder first node P and traces Postorder.)*
* **8.4.3 Inorder Traversal of a Binary Tree** *(Uses Inorder sequence [S, Q, E, P, F, R, G] to partition left ({S,Q,E}) and right ({F,R,G}) subtrees recursively.)*
* *(Self-contained in Goodrich et al. (DSA in Python) – Ch. 8)* No external textbook dependencies required.
