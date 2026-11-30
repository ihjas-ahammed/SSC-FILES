### Questions Covered Solely by [Introduction to Linear Algebra (4th Edition) – Chapter 3: Vector Spaces and Subspaces]
*(Using existing dependencies: Gilbert Strang (Linear Algebra) – Chapters 1–2 + Chapters 1–3 across the other 17 indexed GATE DA books)*

* **2024:** **Q.47**, **Q.48**, **Q.49**
* **2025:** **Q.13**, **Q.25**
* **2026:** **Q.22**, **Q.52**, **Q.65**

*Borderline: **GATE DA 2025 – Q.37** (options on A^3=A: rank(A)=rank(A^2), A invertible, trace, det(A)=0) and **GATE DA 2025 – Q.38** (Gram matrix A_ij = x_i^T x_j: invertible, z^T A z = 0, singular value, det) can be largely resolved using Chapters 2–3 (`2.7.4`, `3.3`, `3.5`), but strictly also reference Determinants (**Chapter 5**) and Singular Values (**Chapter 6**).*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA 2024 – Q.47
*(Select which parametrized/equation-defined subsets of R^3 form vector subspaces.)*

* **3.1.2 Subspaces** *(Checks closure under addition and scalar multiplication (including containing the zero vector) for R^3 subsets.)*
* **3.2.1 Definition of Nullspace and Pivot/Free Variables** *(Identifies homogeneous linear equation systems (5x1+2x3=0, 4x1-2x2+3x3=0) as nullspaces, hence subspaces.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 2)* **2.4.3 Vector Subspaces** *(Verifies vector subspace criteria.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 2)* **2.8.1 Affine Subspaces** *(Distinguishes affine hyperplanes (5x1+2x3+4=0) from linear subspaces.)*

#### 2. GATE DA 2024 – Q.48
*(Evaluate existence of matrices M in R^{m x n} and vectors p, q admitting unique, infinite, or no solutions to Mx = p and Mx = q.)*

* **3.3.2 The Pivot Columns and Special Solutions** *(Determines pivot vs. free variables across 3x3, 2x3, and 3x2 matrices.)*
* **3.4.2 The Complete Solution (x = x_p + x_n)** *(Uses x = x_p + x_n: uniqueness iff nullspace N(M) = {0} (full column rank), which is identical across all p and q.)*
* **3.6.3 The Big Picture (Fundamental Theorem of Linear Algebra, Part 1)** *(Applies Fundamental Theorem Part 1: rank r <= min(m, n) determines solvability and free variables n - r.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 2)* **2.2.2 Breakdown of Elimination** *(Analyzes echelon breakdown.)*

#### 3. GATE DA 2024 – Q.49
*(Analyze nullspace dimension and idempotence (M^2 = M, M^3 = M) for an orthogonal projection matrix M onto U in R^3.)*

* **3.2.1 Definition of Nullspace and Pivot/Free Variables** *(Analyzes nullspace dimension of projection matrix M onto subspace U.)*
* **3.6.3 The Big Picture (Fundamental Theorem of Linear Algebra, Part 1)** *(Applies rank-nullity dim(C(M)) + dim(N(M)) = 3 (dim U = 2 => dim N(M) = 1).)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.6.1 Orthogonal Complement Subspaces** *(Identifies nullspace of projection onto U as orthogonal complement U^perp.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.8.2 Projection onto General Subspaces** *(Derives P = B(B^T B)^{-1} B^T and idempotence M^2 = M => M^3 = M.)*

#### 4. GATE DA 2025 – Q.13
*(Determine solution count of Bx = 0 where B = A^3 - 2A^2 + A and every row sum of A is 1.)*

* **3.2.1 Definition of Nullspace and Pivot/Free Variables** *(Shows nonzero vector 1 = [1,...,1]^T satisfies B*1 = (A^3 - 2A^2 + A)1 = 0, placing 1 in N(B).)*
* **3.4.2 The Complete Solution (x = x_p + x_n)** *(Concludes any scalar multiple c*1 is a solution, yielding infinitely many solutions to Bx = 0.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 2)* **2.4.1 Addition, Scalar Multiplication, and Rows/Columns of AB** *(Uses A*1 = 1 from row sums equal to 1 and matrix powers A^2, A^3.)*

#### 5. GATE DA 2025 – Q.25
*(Assess statements on uniqueness, orthogonality, and linear independence of orthonormal bases in R^n.)*

* **3.5.1 Linear Independence** *(Checks linear independence properties of vectors in R^n.)*
* **3.5.3 A Basis for a Vector Space** *(Confirms basis non-uniqueness in R^n (infinitely many orthonormal bases) while distinguishing linearly independent from orthonormal vectors.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.4.1 Angles, Orthogonality & Orthogonal Matrices** *(Uses orthogonality (u_i^T u_j = 0) to prove linear independence.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.5.1 Orthonormal Vectors & Orthonormal Bases** *(Defines orthonormal bases in R^n.)*

#### 6. GATE DA 2026 – Q.22
*(Compute the area of S1 intersect S2 where S1 is the 3D ball x^T x <= 16 and S2 is a 2D subspace of R^3.)*

* **3.1.2 Subspaces** *(Recognizes 2D subspace S2 as a plane passing through the origin of R^3.)*
* **3.5.4 Dimension of a Vector Space** *(Uses dim(S2) = 2 to parameterize points in S2 by two coordinates.)*
* *(Existing Dependency — Boyd & Vandenberghe (Convex Optimization) – Ch. 2)* **2.2.2 Euclidean balls and ellipsoids** *(Models S1 = {x in R^3 : x^T x <= 16} as a Euclidean ball of radius 4.)*
* *(Existing Dependency — Boyd & Vandenberghe (Convex Optimization) – Ch. 2)* **2.3.1 Intersection** *(Takes geometric intersection S1 intersect S2.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.5.1 Orthonormal Vectors & Orthonormal Bases** *(Represents S2 with an orthonormal basis so ||x||^2 = c1^2 + c2^2 <= 16, a radius-4 disk of area 16pi.)*

#### 7. GATE DA 2026 – Q.52
*(Determine symmetry, trace, idempotence, and projection properties of centering matrix M = I_n - (1/n) 1 1^T.)*

* **3.6.4 Matrices of Rank One** *(Decomposes (1/n) 1 1^T as a symmetric rank-1 projection matrix onto span(1).)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 2)* **2.7.1 The Transpose of a Matrix** *(Uses transpose symmetry ((1 1^T)^T = 1 1^T => M^T = M).)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.6.1 Orthogonal Complement Subspaces** *(Identifies M as orthogonal complement projection onto span(1)^perp.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.8.2 Projection onto General Subspaces** *(Proves M^2 = M (so M is a projection matrix, while Trace(M) = n - 1 != n and M^2 != I_n).)*

#### 8. GATE DA 2026 – Q.65
*(Find max_{x^T x = 1} x^T A x for the centering projection matrix A = I_n - (1/n) 1 1^T.)*

* **3.6.4 Matrices of Rank One** *(Uses rank-1 structure (1/n) 1 1^T inside A = I_n - (1/n) 1 1^T.)*
* *(Existing Dependency — Gilbert Strang (Linear Algebra) – Ch. 1)* **1.2.1 Dot Products** *(Computes x^T A x = x^T x - (1/n)(1^T x)^2 via dot products.)*
* *(Existing Dependency — Deisenroth et al. (MML) – Ch. 3)* **3.4.1 Angles, Orthogonality & Orthogonal Matrices** *(Chooses a unit vector x perpendicular to 1 (1^T x = 0) so max x^T A x = 1.)*
