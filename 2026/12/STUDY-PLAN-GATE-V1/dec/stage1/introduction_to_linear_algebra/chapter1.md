### Questions Covered Solely by [Introduction to Linear Algebra (4th Edition) – Chapter 1: Introduction to Vectors]
*(Using existing dependencies: Chapter 1 of the other 17 indexed GATE DA books (where cross-domain concepts apply; questions solvable with this chapter alone are marked self-contained))*

* **2024:** *None*
* **2025:** **Q.22**, **Q.55**
* **2026:** *None*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2025 – Q.22
*(Evaluate linear score change f(x_n; w_new, b_new) after update w_new = w_old + y_n x_n, b_new = b_old + y_n for y_n = +1.)*

* **1.2.1 Dot Products** *(Computes vector dot product (w_old + x_n)^T x_n = w_old^T x_n + x_n^T x_n.)*
* **1.2.2 Lengths and Unit Vectors** *(Uses non-negativity of squared vector length ||x_n||^2 = x_n^T x_n >= 0 so score strictly increases by ||x_n||^2 + 1 > 0.)*
* *(Self-contained in Gilbert Strang (Linear Algebra) – Ch. 1)* No external textbook dependencies required.

#### 2. GATE DA 2025 – Q.55
*(Show nearest-mean quadratic difference f(x) = ||mu_red - x||^2 - ||mu_green - x||^2 reduces to an affine linear function w^T x + b.)*

* **1.2.1 Dot Products** *(Expands squared Euclidean differences via dot products ||mu - x||^2 = ||mu||^2 - 2 mu^T x + ||x||^2.)*
* **1.2.2 Lengths and Unit Vectors** *(Cancels ||x||^2 terms to show f(x) = ||mu_red - x||^2 - ||mu_green - x||^2 simplifies to linear w^T x + b and tests x = 0.)*
* *(Self-contained in Gilbert Strang (Linear Algebra) – Ch. 1)* No external textbook dependencies required.
