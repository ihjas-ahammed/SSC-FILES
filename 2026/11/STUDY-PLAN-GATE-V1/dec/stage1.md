# Stage 1 — First 15 Covered GATE DA Questions per Domain (with Concept & Problem-Set Page Numbers)

*Selection rule:* Within each of the **8 disciplines** (`Ch. 1–9` in `dec/stage1/`), questions are ordered by earliest chapter unlocked (`Ch. 1 -> Ch. 9`), then chronologically `(Year, Q.Num)`. The **first 15 unique GATE DA questions** per domain are listed (`8 × 15 = 120` domain entries total). All page numbers (`pp. X–Y` / `p. X`) are exact PDF page numbers from `books/*/index_*.md`.

## Domain Quick Index

| # | Domain | Total Unique Available (Ch.1–9) | Listed | Chapters Spanned by First 15 |
| :-: | :--- | :-: | :-: | :--- |
| 1 | **Artificial Intelligence** | 15 | 15 | Ch. 3–8 |
| 2 | **Calculus & Optimization** | 36 | 15 | Ch. 1–4 |
| 3 | **Database Management & Warehousing** | 42 | 15 | Ch. 2–3 |
| 4 | **General Aptitude** | 55 | 15 | Ch. 1 |
| 5 | **Linear Algebra** | 25 | 15 | Ch. 1–6 |
| 6 | **Machine Learning** | 58 | 15 | Ch. 1–2 |
| 7 | **Probability & Statistics** | 42 | 15 | Ch. 1–2 |
| 8 | **Programming, Data Structures & Algorithms** | 28 | 15 | Ch. 1–4 |

---

## 1. Artificial Intelligence
*(First 15 of 15 unique GATE DA questions covered across Chapters 1–9)*

### 1. GATE DA 2024 – Q.23 *(Russell & Norvig (AIMA) – Ch. 3)*
*Determine which combination of two admissible A* heuristics h1 and h2 (|h1 - h2|) remains always admissible.*

* **Concepts & Problem Sets:**
  * **3.5.2 A*search** (`pp. 98–102`) — *Defines A* search f(n) = g(n) + h(n) and optimality under admissible heuristics.* | Problem Set: No print problem sets in 4th ed. PDF scan
  * **3.6 Heuristic Functions** (`pp. 110–117`) — *Defines admissible heuristics (0 <= h(n) <= h*(n)); since h1, h2 <= h*, |h1(n) - h2(n)| <= max(h1, h2) <= h*(n) always holds.* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:**
  * *(General Math/CS Dependency)* Absolute-value inequality properties (high-school algebra).

### 2. GATE DA 2024 – Q.44 *(Russell & Norvig (AIMA) – Ch. 3)*
*Compare the number of states expanded by BFS vs. DFS from start state 1 to goal state 6 with successors n+1, n+2.*

* **Concepts & Problem Sets:**
  * **3.3.2 Search data structures** (`pp. 86–87`) — *Explains frontier (unexpanded list) and reached/visited state tracking to prevent re-expansion.* | Problem Set: No print problem sets in 4th ed. PDF scan
  * **3.4.1 Breadth-first search** (`pp. 89–90`) — *Defines Breadth-First Search (FIFO frontier expansion level by level).* | Problem Set: No print problem sets in 4th ed. PDF scan
  * **3.4.3 Depth-first search and the problem of memory** (`pp. 91–93`) — *Defines Depth-First Search (LIFO frontier expansion, prioritizing smallest index first per the tie-break rule).* | Problem Set: No print problem sets in 4th ed. PDF scan
  * **3.4.6 Comparing uninformed search algorithms** (`p. 97`) — *Contrasts node-expansion counts of BFS vs. DFS until reaching the goal state 6.* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:** *None — self-contained in Russell & Norvig (AIMA) – Ch. 3.*

### 3. GATE DA 2025 – Q.44 *(Russell & Norvig (AIMA) – Ch. 3)*
*Determine the exact node expansion order of A* search on a weighted state graph with heuristic values h.*

* **Concepts & Problem Sets:**
  * **3.3.1 Best-first search** (`p. 86`) — *Uses priority queue ordering on evaluation function f(n) to pick the next node for expansion.* | Problem Set: No print problem sets in 4th ed. PDF scan
  * **3.3.3 Redundant paths** (`pp. 87–88`) — *Tracks lower-cost paths and previously reached states along alternate routes (e.g., S->E->B vs. S->A->B).* | Problem Set: No print problem sets in 4th ed. PDF scan
  * **3.5.2 A*search** (`pp. 98–102`) — *Executes A* graph search using f(n) = g(n) + h(n) step by step from S to goal G.* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:** *None — self-contained in Russell & Norvig (AIMA) – Ch. 3.*

### 4. GATE DA 2026 – Q.13 *(Russell & Norvig (AIMA) – Ch. 3)*
*Identify which search algorithm (A* search) is NOT an uninformed search strategy.*

* **Concepts & Problem Sets:**
  * **3.4 Uninformed Search Strategies** (`pp. 89–97`) — *Enumerates uninformed search strategies including Breadth-First Search (3.4.1), Depth-First Search (3.4.3), and Depth-Limited Search (3.4.4).* | Problem Set: No print problem sets in 4th ed. PDF scan
  * **3.5 Informed (Heuristic) Search Strategies** (`pp. 97–110`) — *Classifies A* search (3.5.2) as an informed (heuristic) search strategy rather than uninformed.* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:** *None — self-contained in Russell & Norvig (AIMA) – Ch. 3.*

### 5. GATE DA 2024 – Q.25 *(Russell & Norvig (AIMA) – Ch. 5)*
*Identify the definitions of alpha (highest value along MAX path) and beta (lowest value along MIN path) in alpha-beta pruning.*

* **Concepts & Problem Sets:**
  * **5.2.3 Alpha–Beta Pruning** (`pp. 165–166`) — *Defines alpha as the value of the best (highest-value) choice found so far along the path for MAX, and beta as the lowest-value choice found so far along the path for MIN.* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:** *None — self-contained in Russell & Norvig (AIMA) – Ch. 5.*

### 6. GATE DA 2025 – Q.43 *(Russell & Norvig (AIMA) – Ch. 5)*
*Determine parameter ranges of x and y for which right children are pruned by alpha-beta pruning in two game trees.*

* **Concepts & Problem Sets:**
  * **5.2.1 The minimax search algorithm** (`pp. 162–164`) — *Evaluates MAX/MIN node backing-up rules in both game trees.* | Problem Set: No print problem sets in 4th ed. PDF scan
  * **5.2.3 Alpha–Beta Pruning** (`pp. 165–166`) — *Applies left-to-right alpha-beta cutoff (`beta <= alpha` at MIN nodes B and E under MAX roots A (`alpha = 2`) and C (`alpha = 5`)) to determine pruning ranges `x <= 2` and `y <= 5`.* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:** *None — self-contained in Russell & Norvig (AIMA) – Ch. 5.*

### 7. GATE DA 2026 – Q.30 *(Russell & Norvig (AIMA) – Ch. 5)*
*Find the optimal first move for MAX at the root of a two-player Minimax game tree.*

* **Concepts & Problem Sets:**
  * **5.2.1 The minimax search algorithm** (`pp. 162–164`) — *Applies bottom-up two-ply Minimax evaluation at MIN nodes (min(8,6,-1)=-1, min(1,5,7)=1, min(-4,-3,-12)=-12) and MAX at root (strategy 2 yields max value 1).* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:** *None — self-contained in Russell & Norvig (AIMA) – Ch. 5.*

### 8. GATE DA 2024 – Q.29 *(Russell & Norvig (AIMA) – Ch. 7)*
*Identify propositional formulas over x and y that are tautologies.*

* **Concepts & Problem Sets:**
  * **7.4.2 Semantics** (`pp. 231–233`) — *Evaluates propositional truth assignments over variables x and y.* | Problem Set: No print problem sets in 4th ed. PDF scan
  * **7.5.1 Inference and proofs** (`pp. 236–238`) — *Uses logical equivalence and tautology verification for implication formulas.* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:** *None — self-contained in Russell & Norvig (AIMA) – Ch. 7.*

### 9. GATE DA 2025 – Q.15 *(Russell & Norvig (AIMA) – Ch. 7)*
*Identify logically equivalent propositional statements among implications and disjunctions of p and q.*

* **Concepts & Problem Sets:**
  * **7.4.2 Semantics** (`pp. 231–233`) — *Uses propositional semantics equivalence of p -> q and ~p v q.* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:** *None — self-contained in Russell & Norvig (AIMA) – Ch. 7.*

### 10. GATE DA 2026 – Q.5 *(Russell & Norvig (AIMA) – Ch. 7)*
*Deduce the truth value of a counterfactual conditional sentence about a movie's commercial success.*

* **Concepts & Problem Sets:**
  * **7.5.1 Inference and proofs** (`pp. 236–238`) — *Deduces validity of negated antecedent from counterfactual implication.* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:**
  * *Rosen & Grossman (Discrete Math) – Ch. 1* · **1.2.1 Translating English Sentences into Logical Expressions** (`pp. 17–18`) — *Translates counterfactual English conditional sentence.* | Problem Set: **Exercises 1.2 (Worked Odd-Numbered Solutions)** (`pp. 17–20, 22 questions`)

### 11. GATE DA 2026 – Q.24 *(Russell & Norvig (AIMA) – Ch. 7)*
*Identify valid propositional/semantic representations equivalent to logical entailment 'X entails Y'.*

* **Concepts & Problem Sets:**
  * **7.3.1 Syntax, Semantics, Models, Entailment & Soundness/Completeness** (`pp. 227–230`) — *Directly defines semantic entailment X |= Y across models.* | Problem Set: No print problem sets in 4th ed. PDF scan
  * **7.5.1 Inference and proofs** (`pp. 236–238`) — *Applies Deduction Theorem and Refutation equivalence: X entails Y <=> (X -> Y) valid <=> (X ^ ~Y) unsatisfiable (FALSE).* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:** *None — self-contained in Russell & Norvig (AIMA) – Ch. 7.*

### 12. GATE DA 2026 – Q.38 *(Russell & Norvig (AIMA) – Ch. 7)*
*Check equivalent propositional logic formulas for 'A Creative person Succeeds iff also Disciplined'.*

* **Concepts & Problem Sets:**
  * **7.4.1 Syntax** (`pp. 230–231`) — *Constructs propositional biconditional and conditional sentences in C, S, D.* | Problem Set: No print problem sets in 4th ed. PDF scan
  * **7.4.2 Semantics** (`pp. 231–233`) — *Tests model truth-table equivalence between C -> (S <=> D) and statements (i)–(iii).* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:** *None — self-contained in Russell & Norvig (AIMA) – Ch. 7.*

### 13. GATE DA 2024 – Q.54 *(Russell & Norvig (AIMA) – Ch. 8)*
*Translate 'All balls are round except balls used in rugby' into equivalent quantified first-order logic sentences.*

* **Concepts & Problem Sets:**
  * **8.2.6 Quantifiers** (`pp. 273–276`) — *Applies universal quantifier equivalence to formalize 'All balls are round except balls used in rugby'.* | Problem Set: No print problem sets in 4th ed. PDF scan
  * **8.3.1 Assertions and queries in first-order logic** (`pp. 278–279`) — *Writes domain assertions using predicates game(ball, rugby) and shape(ball, round).* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:** *None — self-contained in Russell & Norvig (AIMA) – Ch. 8.*

### 14. GATE DA 2026 – Q.14 *(Russell & Norvig (AIMA) – Ch. 8)*
*Identify the invalid first-order logic translation ('Each king is a person' using conjunction instead of implication).*

* **Concepts & Problem Sets:**
  * **8.2.6 Quantifiers** (`pp. 273–276`) — *Enforces quantifier syntax rules: universal statements require implication (forall x IsKing(x) -> IsPerson(x)), NOT conjunction.* | Problem Set: No print problem sets in 4th ed. PDF scan
  * **8.3.2 The kinship domain** (`pp. 279–281`) — *Models relational predicates like Classmate(x, y) and quantifier duality forall x P(x) <=> ~exists x ~P(x).* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:** *None — self-contained in Russell & Norvig (AIMA) – Ch. 8.*

### 15. GATE DA 2026 – Q.48 *(Russell & Norvig (AIMA) – Ch. 8)*
*Identify quantified first-order logic implications over predicate P(x) that are NOT valid.*

* **Concepts & Problem Sets:**
  * **8.2.1 Models for first-order logic** (`pp. 269–270`) — *Tests validity across non-empty FOL domains (forall x P(x) -> exists x P(x) is valid; exists -> forall and forall -> exists ~P fail).* | Problem Set: No print problem sets in 4th ed. PDF scan
  * **8.2.6 Quantifiers** (`pp. 273–276`) — *Evaluates quantifier scope and countermodel construction.* | Problem Set: No print problem sets in 4th ed. PDF scan
* **Dependencies & Pages:** *None — self-contained in Russell & Norvig (AIMA) – Ch. 8.*


---

## 2. Calculus & Optimization
*(First 15 of 36 unique GATE DA questions covered across Chapters 1–9)*

### 1. GATE DA 2025 – Q.7 *(Thomas' Calculus – Ch. 1)*
*Analyze unimodal weight-vs-age monotonicity (increasing until 50, decreasing after) to deduce a1 < 50 < a2 when weights match.*

* **Concepts & Problem Sets:**
  * **1.1.2 Graphs of Functions** (`p. 22`) — *Visualizes weight vs. age as a single-valued graph increasing then decreasing around age 50.* | Problem Set: **Exercises 1.1** (`pp. 30–32, 76 questions`)
  * **1.1.6 Increasing and Decreasing Functions** (`pp. 24–25`) — *Applies strict monotonicity (increasing on [0, 50], decreasing on [50, infty)) to conclude two distinct ages with equal weight must lie on opposite sides: a1 < 50 < a2.* | Problem Set: **Exercises 1.1** (`pp. 30–32, 76 questions`)
* **Dependencies & Pages:** *None — self-contained in Thomas' Calculus – Ch. 1.*

### 2. GATE DA 2024 – Q.4 *(Thomas' Calculus – Ch. 2)*
*Evaluate the infinite sum 2 + 1/2 + 1/3 + 1/4 + 1/8 + 1/9 + 1/16 + 1/27 + ... as two geometric series.*

* **Concepts & Problem Sets:**
  * **2.2.3 The Limit Laws** (`pp. 67–68`) — *Applies sum/linearity of limits to split the series into two convergent sequences of partial sums.* | Problem Set: **Exercises 2.2** (`pp. 72–75, 88 questions`)
  * **2.6.1 Finite Limits as x -> +-infinity** (`pp. 102–104`) — *Evaluates lim_{N->infty} (1/2)^N = 0 and (1/3)^N = 0 for infinite geometric partial sums.* | Problem Set: **Exercises 2.6** (`pp. 112–115, 114 questions`)
* **Dependencies & Pages:**
  * *Rosen & Grossman (Discrete Math) – Ch. 2* · **2.4.1 Arithmetic and Geometric Progressions and Recurrence Sequences** (`pp. 77–79`) — *Provides the finite and infinite geometric progression formulas sum r^k = 1/(1 - r).* | Problem Set: **Exercises 2.4 (Worked Odd-Numbered Solutions)** (`pp. 77–84, 23 questions`)
  * *Rosen & Grossman (Discrete Math) – Ch. 2* · **2.4.3 Closed-Form Sums and Double Summations** (`pp. 82–84`) — *Derives closed-form geometric summation identities.* | Problem Set: **Exercises 2.4 (Worked Odd-Numbered Solutions)** (`pp. 77–84, 23 questions`)

### 3. GATE DA 2024 – Q.47 *(Boyd & Vandenberghe (Convex Optimization) – Ch. 2)*
*Select which parametrized/equation-defined subsets of R^3 form vector subspaces.*

* **Concepts & Problem Sets:**
  * **2.1.2 Affine sets** (`pp. 36–37`) — *Distinguishes affine sets and linear subspaces (subspaces must pass through the origin).* | Problem Set: **Chapter 2 Exercises** (`pp. 75–81, 39 questions`)
  * **2.2.1 Hyperplanes and halfspaces** (`pp. 42–43`) — *Represents linear homogeneous equations as hyperplanes/intersections passing through 0.* | Problem Set: **Chapter 2 Exercises** (`pp. 75–81, 39 questions`)
* **Dependencies & Pages:**
  * *Deisenroth et al. (MML) – Ch. 2* · **2.4.3 Vector Subspaces** (`p. 45`) — *Defines vector subspaces closed under addition and scalar multiplication.* | Problem Set: **Chapter 2 Exercises** (`pp. 70–75, 20 questions`)
  * *Deisenroth et al. (MML) – Ch. 2* · **2.8.1 Affine Subspaces** (`p. 67`) — *Contrasts affine subspaces x0 + U against proper vector subspaces (x0 = 0).* | Problem Set: **Chapter 2 Exercises** (`pp. 70–75, 20 questions`)

### 4. GATE DA 2024 – Q.53 *(Boyd & Vandenberghe (Convex Optimization) – Ch. 2)*
*Determine which of four 2D two-class point datasets (circles vs. squares) are linearly separable by a hyperplane.*

* **Concepts & Problem Sets:**
  * **2.1.4 Convex sets** (`pp. 38–39`) — *Relates convex hulls of point sets in R^2 to establish intersection when points alternate on diagonal corners.* | Problem Set: **Chapter 2 Exercises** (`pp. 75–81, 39 questions`)
  * **2.2.1 Hyperplanes and halfspaces** (`pp. 42–43`) — *Represents a separating classifier line in R^2 as a hyperplane {x : a^T x = b} partitioning R^2 into two open/closed halfspaces.* | Problem Set: **Chapter 2 Exercises** (`pp. 75–81, 39 questions`)
  * **2.5.1 Separating hyperplane theorem** (`pp. 61–64`) — *Applies the separating hyperplane theorem: two finite point sets are linearly separable iff their convex hulls are disjoint.* | Problem Set: **Chapter 2 Exercises** (`pp. 75–81, 39 questions`)
* **Dependencies & Pages:**
  * *(General Math/CS Dependency)* 2D Cartesian geometry for checking collinear/diagonal intersections of convex hulls.

### 5. GATE DA 2025 – Q.32 *(Thomas' Calculus – Ch. 2)*
*Evaluate the limit as t -> +infty of sqrt(t^2 + t) - t by rationalizing.*

* **Concepts & Problem Sets:**
  * **2.2.3 The Limit Laws** (`pp. 67–68`) — *Applies limit laws after algebraic rationalization of sqrt(t^2 + t) - t.* | Problem Set: **Exercises 2.2** (`pp. 72–75, 88 questions`)
  * **2.6.1 Finite Limits as x -> +-infinity** (`pp. 102–104`) — *Evaluates finite limit as t -> +infty by dividing numerator and denominator by t.* | Problem Set: **Exercises 2.6** (`pp. 112–115, 114 questions`)
  * **2.6.2 Limits at Infinity of Rational Functions** (`p. 104`) — *Identifies dominant leading terms inside rational/radical expressions as t -> +infty.* | Problem Set: **Exercises 2.6** (`pp. 112–115, 114 questions`)
* **Dependencies & Pages:**
  * *(General Math/CS Dependency)* Rationalizing conjugates: (sqrt(t^2+t) - t) = t / (sqrt(t^2+t) + t).

### 6. GATE DA 2025 – Q.59 *(Thomas' Calculus – Ch. 2)*
*Compute f(1) - f(0) given the Holder/Lipschitz condition |f(x) - f(y)| <= (x - y)^2 for all x, y in R.*

* **Concepts & Problem Sets:**
  * **2.2.7 The Sandwich Theorem** (`pp. 70–71`) — *Applies the Sandwich Theorem to bound 0 <= |f(1) - f(0)| <= 1/n from the n-subinterval triangle inequality sum.* | Problem Set: **Exercises 2.2** (`pp. 72–75, 88 questions`)
  * **2.6.1 Finite Limits as x -> +-infinity** (`pp. 102–104`) — *Evaluates lim_{n->infty} 1/n = 0 to prove |f(1) - f(0)| = 0 without needing derivatives or MVT.* | Problem Set: **Exercises 2.6** (`pp. 112–115, 114 questions`)
* **Dependencies & Pages:**
  * *(General Math/CS Dependency)* Triangle inequality across an n-partition of [0, 1].

### 7. GATE DA 2024 – Q.37 *(Thomas' Calculus – Ch. 3)*
*Determine parameters a, b, c making a piecewise linear-quadratic function f(x) continuous and differentiable on R.*

* **Concepts & Problem Sets:**
  * **3.2.4 Differentiable on an Interval; One-Sided Derivatives** (`pp. 128–129`) — *Matches left-hand and right-hand derivatives at x = -2 and x = 2 for differentiability.* | Problem Set: **Exercises 3.2** (`pp. 130–134, 70 questions`)
  * **3.2.6 Differentiable Functions Are Continuous** (`p. 130`) — *Enforces continuity at x = -2 and x = 2 as a prerequisite for differentiability.* | Problem Set: **Exercises 3.2** (`pp. 130–134, 70 questions`)
  * **3.3.1 Powers, Multiples, Sums, and Differences** (`pp. 134–137`) — *Differentiates the quadratic polynomial ax^2 + bx + c and linear branches -x, x.* | Problem Set: **Exercises 3.3** (`pp. 140–142, 66 questions`)
* **Dependencies & Pages:**
  * *Thomas' Calculus – Ch. 1* · **1.1.5 Piecewise-Defined Functions** (`pp. 23–24`) — *Defines three-piece domain structure at x < -2, [-2, 2], and x > 2.* | Problem Set: **Exercises 1.1** (`pp. 30–32, 76 questions`)
  * *Thomas' Calculus – Ch. 2* · **2.4.1 Approaching a Limit from One Side** (`pp. 84–85`) — *Computes left and right functional limits at the boundary points x = +-2.* | Problem Set: **Exercises 2.4** (`pp. 89–91, 56 questions`)
  * *Thomas' Calculus – Ch. 2* · **2.5.1 Continuity at a Point** (`pp. 92–94`) — *Sets left limit = right limit = f(+-2) for continuity.* | Problem Set: **Exercises 2.5** (`pp. 100–102, 70 questions`)
  * *Gilbert Strang (Linear Algebra) – Ch. 2* · **2.2 The Idea of Elimination** (`pp. 56–66`) — *Solves the resulting linear system in a, b, c via elimination.* | Problem Set: **Problem Set 2.2** (`pp. 62–66, 32 questions`)

### 8. GATE DA 2025 – Q.24 *(Thomas' Calculus – Ch. 3)*
*Check guaranteed differentiability at c of f+-g, f*g, f/g, and f o g + g o f given f:R->R and g:R->(1,infty) differentiable at c.*

* **Concepts & Problem Sets:**
  * **3.3.1 Powers, Multiples, Sums, and Differences** (`pp. 134–137`) — *Uses Sum and Difference Rules ensuring f + g and f - g are differentiable at c.* | Problem Set: **Exercises 3.3** (`pp. 140–142, 66 questions`)
  * **3.3.2 Products and Quotients** (`pp. 137–139`) — *Uses Product and Quotient Rules; since g: R -> (1, infty), g(c) > 1 != 0, so f*g and f/g are always differentiable at c.* | Problem Set: **Exercises 3.3** (`pp. 140–142, 66 questions`)
  * **3.6.1 Derivative of a Composite Function** (`pp. 160–162`) — *Shows (f o g + g o f) need NOT be differentiable at c because differentiability of f at g(c) and g at f(c) is not guaranteed.* | Problem Set: **Exercises 3.6** (`pp. 164–167, 101 questions`)
* **Dependencies & Pages:**
  * *Thomas' Calculus – Ch. 1* · **1.2.1 Sums, Differences, Products, and Quotients** (`pp. 33–34`) — *Combines functions algebraically via sums, products, and quotients.* | Problem Set: **Exercises 1.2** (`pp. 37–40, 82 questions`)
  * *Thomas' Calculus – Ch. 1* · **1.2.2 Composite Functions** (`pp. 34–35`) — *Defines composite functions f o g and g o f and their evaluation points.* | Problem Set: **Exercises 1.2** (`pp. 37–40, 82 questions`)

### 9. GATE DA 2025 – Q.34 *(Thomas' Calculus – Ch. 3)*
*Compute the least-squares optimal slope w in y = wx for the three 2D points {(-1,1), (2,-5), (3,5)}.*

* **Concepts & Problem Sets:**
  * **3.3.1 Powers, Multiples, Sums, and Differences** (`pp. 134–137`) — *Differentiates the univariate quadratic squared-error objective E(w) = sum (w x_i - y_i)^2 with respect to w.* | Problem Set: **Exercises 3.3** (`pp. 140–142, 66 questions`)
  * **3.6.1 Derivative of a Composite Function** (`pp. 160–162`) — *Applies the Chain Rule to each (w x_i - y_i)^2 term to obtain 2 sum x_i(w x_i - y_i) = 0.* | Problem Set: **Exercises 3.6** (`pp. 164–167, 101 questions`)
* **Dependencies & Pages:**
  * *Christopher Bishop (PRML) – Ch. 3* · **3.1.1 Maximum likelihood and least squares** (`pp. 158–160`) — *Formulates least-squares parameter estimation minimizing sum-of-squares error.* | Problem Set: **Chapter 3 Exercises** (`pp. 191–195, 24 questions`)
  * *Christopher Bishop (PRML) – Ch. 3* · **3.1.2 Geometry of least squares** (`p. 161`) — *Connects the normal equation to orthogonal 1D projection.* | Problem Set: **Chapter 3 Exercises** (`pp. 191–195, 24 questions`)
  * *Deisenroth et al. (MML) – Ch. 3* · **3.8.1 Projection onto One-Dimensional Subspaces (Lines)** (`pp. 88–90`) — *Computes 1D projection w = (x^T y)/(x^T x).* | Problem Set: **Chapter 3 Exercises** (`pp. 102–103, 10 questions`)

### 10. GATE DA 2025 – Q.48 *(Boyd & Vandenberghe (Convex Optimization) – Ch. 3 · Also at Ch.3: Thomas' Calculus Ch.3)*
*Evaluate continuity, differentiability at x = 0, and scaling properties of ReLU(x) = max(0, x).*

* **Concepts & Problem Sets:**
  * **3.1.1 Definition** (`p. 82`) — *Defines convex functions and piecewise-convex max behavior on R.* | Problem Set: **Chapter 3 Exercises** (`pp. 128–141, 60 questions`)
  * **3.2.3 Pointwise maximum and supremum** (`pp. 95–97`) — *Establishes that ReLU(x) = max(0, x), the pointwise maximum of two affine functions, is convex and continuous.* | Problem Set: **Chapter 3 Exercises** (`pp. 128–141, 60 questions`)
* **Dependencies & Pages:**
  * *Thomas' Calculus – Ch. 1* · **1.1.5 Piecewise-Defined Functions** (`pp. 23–24`) — *Expresses ReLU(x) = max(0, x) as a two-branch piecewise function.* | Problem Set: **Exercises 1.1** (`pp. 30–32, 76 questions`)
  * *Thomas' Calculus – Ch. 2* · **2.5.1 Continuity at a Point** (`pp. 92–94`) — *Verifies continuity everywhere including at the junction x = 0.* | Problem Set: **Exercises 2.5** (`pp. 100–102, 70 questions`)
  * *Thomas' Calculus – Ch. 3* · **3.2.5 When Does a Function Not Have a Derivative at a Point?** (`p. 129`) — *Identifies non-differentiability at the corner x = 0 via unequal left (0) and right (1) derivatives (3.2.4).* | Problem Set: **Exercises 3.2** (`pp. 130–134, 70 questions`)

### 11. GATE DA 2025 – Q.51 *(Boyd & Vandenberghe (Convex Optimization) – Ch. 3 · Also at Ch.3: Thomas' Calculus Ch.3)*
*Analyze consequences of strict convexity (f''(x) > 0 everywhere on R) on critical points and extrema.*

* **Concepts & Problem Sets:**
  * **3.1.3 First-order conditions** (`pp. 84–85`) — *Uses first-order condition f(y) > f(x) + f'(x)(y - x) for strictly convex functions to show a stationary point x* with f'(x*) = 0 is the unique global minimum.* | Problem Set: **Chapter 3 Exercises** (`pp. 128–141, 60 questions`)
  * **3.1.4 Second-order conditions** (`p. 86`) — *Applies the second-order condition on R: f''(x) > 0 for all x in R implies strict convexity of f.* | Problem Set: **Chapter 3 Exercises** (`pp. 128–141, 60 questions`)
* **Dependencies & Pages:**
  * *Thomas' Calculus – Ch. 3* · **3.3.3 Second- and Higher-Order Derivatives** (`p. 140`) — *Relates f''(x) > 0 to strictly increasing first derivative f'(x).* | Problem Set: **Exercises 3.3** (`pp. 140–142, 66 questions`)
  * *Thomas' Calculus – Ch. 1* · **1.1.6 Increasing and Decreasing Functions** (`pp. 24–25`) — *Concludes f' is strictly increasing so f'(x) = 0 can occur at most once on R.* | Problem Set: **Exercises 1.1** (`pp. 30–32, 76 questions`)

### 12. GATE DA 2026 – Q.29 *(Thomas' Calculus – Ch. 3)*
*Compute one Stochastic Gradient Descent parameter update w_{i+1} for objective f_w(x) = wx with eta = 0.10.*

* **Concepts & Problem Sets:**
  * **3.3.1 Powers, Multiples, Sums, and Differences** (`pp. 134–137`) — *Differentiates the linear objective f_w(x) = w x with respect to parameter w to obtain gradient x = 10.00.* | Problem Set: **Exercises 3.3** (`pp. 140–142, 66 questions`)
* **Dependencies & Pages:**
  * *Christopher Bishop (PRML) – Ch. 3* · **3.1.3 Sequential learning** (`p. 161`) — *Applies the sequential SGD update w^{(i+1)} = w^{(i)} - eta * dE_i/dw.* | Problem Set: **Chapter 3 Exercises** (`pp. 191–195, 24 questions`)
  * *Boyd & Vandenberghe (Convex Optimization) – Ch. 1* · **1.1.2 Solving optimization problems** (`p. 18`) — *Frames iterative first-order minimization updates.* | Problem Set: **1.1.2 Solving optimization problems** (`p. 18`)

### 13. GATE DA 2024 – Q.15 *(Thomas' Calculus – Ch. 4)*
*Identify the extremum type (local minimum) when twice-differentiable f satisfies f'(x*) = 0 and f''(x*) > 0.*

* **Concepts & Problem Sets:**
  * **4.4.3 Second Derivative Test for Local Extrema** (`pp. 224–228`) — *Directly applies the Second Derivative Test: if f'(x*) = 0 and f''(x*) > 0 for twice-differentiable f, then x* is necessarily a local minimum (without guaranteeing global optimality).* | Problem Set: **Exercises 4.4** (`pp. 229–233, 126 questions`)
* **Dependencies & Pages:**
  * *Thomas' Calculus – Ch. 3* · **3.3.3 Second- and Higher-Order Derivatives** (`p. 140`) — *Computes first and second derivatives.* | Problem Set: **Exercises 3.3** (`pp. 140–142, 66 questions`)

### 14. GATE DA 2024 – Q.50 *(Thomas' Calculus – Ch. 4)*
*Classify local maxima and minima of f(x) = x^4/4 - 2x^3/3 - 3x^2/2 + 1 at critical points x = 0, 3, -1.*

* **Concepts & Problem Sets:**
  * **4.1.1 Local (Relative) Extreme Values** (`pp. 204–205`) — *Defines local maximum and local minimum values of polynomial f(x) = x^4/4 - 2x^3/3 - 3x^2/2 + 1.* | Problem Set: **Exercises 4.1** (`pp. 207–209, 80 questions`)
  * **4.1.2 Finding Extrema** (`pp. 205–206`) — *Finds critical points via f'(x) = x(x^2 - 2x - 3) = x(x - 3)(x + 1) = 0 => x in {-1, 0, 3}.* | Problem Set: **Exercises 4.1** (`pp. 207–209, 80 questions`)
  * **4.3.2 First Derivative Test for Local Extrema** (`pp. 217–219`) — *Confirms sign changes of f' around -1, 0, 3.* | Problem Set: **Exercises 4.3** (`pp. 220–221, 72 questions`)
  * **4.4.3 Second Derivative Test for Local Extrema** (`pp. 224–228`) — *Evaluates f''(x) = 3x^2 - 4x - 3 at x=0 (f''=-3 < 0 => local max), x=3 (f''=12 > 0 => local min), and x=-1 (f''=4 > 0 => local min).* | Problem Set: **Exercises 4.4** (`pp. 229–233, 126 questions`)
* **Dependencies & Pages:**
  * *Thomas' Calculus – Ch. 3* · **3.3.1 Powers, Multiples, Sums, and Differences** (`pp. 134–137`) — *Differentiates polynomial terms.* | Problem Set: **Exercises 3.3** (`pp. 140–142, 66 questions`)

### 15. GATE DA 2025 – Q.49 *(Thomas' Calculus – Ch. 4)*
*Determine global maximum/minimum of cubic f(x) and minimum of f'(x) on the closed interval [-8, 0].*

* **Concepts & Problem Sets:**
  * **4.1.2 Finding Extrema** (`pp. 205–206`) — *Applies Closed Interval Method on [-8, 0]: compares values of cubic f(x) at endpoints x=-8, 0 and interior critical points x=-5, -2 (f'(x) = x^2 + 7x + 10 = 0).* | Problem Set: **Exercises 4.1** (`pp. 207–209, 80 questions`)
  * **4.3.1 Increasing Functions and Decreasing Functions** (`pp. 216–217`) — *Tracks increasing/decreasing intervals of f(x) on [-8, 0].* | Problem Set: **Exercises 4.3** (`pp. 220–221, 72 questions`)
  * **4.4.3 Second Derivative Test for Local Extrema** (`pp. 224–228`) — *Applies Second Derivative / vertex check f''(x) = 2x + 7 = 0 => minimum of f'(x) occurs at x = -7/2.* | Problem Set: **Exercises 4.4** (`pp. 229–233, 126 questions`)
* **Dependencies & Pages:**
  * *Thomas' Calculus – Ch. 3* · **3.3.1 Powers, Multiples, Sums, and Differences** (`pp. 134–137`) — *Differentiates cubic f(x) and f'(x).* | Problem Set: **Exercises 3.3** (`pp. 140–142, 66 questions`)


---

## 3. Database Management & Warehousing
*(First 15 of 42 unique GATE DA questions covered across Chapters 1–9)*

### 1. GATE DA 2024 – Q.34 *(Han & Kamber (Data Mining) – Ch. 2)*
*Find the updated sample mean of 50 points with mean 40 after adding one new data point of value 142.*

* **Concepts & Problem Sets:**
  * **2.2.1 Measuring the Central Tendency: Mean, Median, and Mode** (`pp. 67–69`) — *Applies the arithmetic sample mean definition x_bar = (sum x_i) / N to update the average from 50 points to 51 points.* | Problem Set: **2.6 Exercises** (`pp. 101–103, 8 questions`)
* **Dependencies & Pages:**
  * *Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2* · **2.3.1 Sample mean, sample median, and sample mode** (`pp. 34–38`) — *Defines sample mean and algebraic update from cumulative sums.* | Problem Set: **Chapter 2 Problems** (`pp. 67–76, 40 questions`)
  * *Christopher Bishop (PRML) – Ch. 2* · **2.3.5 Sequential estimation** (`pp. 112–114`) — *Shows sequential/incremental mean updating when a new observation arrives.* | Problem Set: **Chapter 2 Exercises** (`pp. 145–154, 61 questions`)

### 2. GATE DA 2024 – Q.63 *(Han & Kamber (Data Mining) – Ch. 2)*
*Find the smallest odd k for which a k-NN classifier (Euclidean distance) assigns label square to the query point (1, 1).*

* **Concepts & Problem Sets:**
  * **2.4.4 Dissimilarity of Numeric Data: Minkowski Distance** (`pp. 94–96`) — *Computes Euclidean distance (Minkowski h = 2) between query point (1, 1) and the five 2D training points.* | Problem Set: **2.6 Exercises** (`pp. 101–103, 8 questions`)
* **Dependencies & Pages:**
  * *Christopher Bishop (PRML) – Ch. 2* · **2.5.2 Nearest-neighbour methods** (`pp. 142–144`) — *Applies k-nearest-neighbour majority voting across increasing odd values of k.* | Problem Set: **Chapter 2 Exercises** (`pp. 145–154, 61 questions`)

### 3. GATE DA 2025 – Q.10 *(Han & Kamber (Data Mining) – Ch. 2)*
*Compute average earnings 1000(X - 0.2) from the 100-shift patient-count frequency bar chart.*

* **Concepts & Problem Sets:**
  * **2.2.1 Measuring the Central Tendency: Mean, Median, and Mode** (`pp. 67–69`) — *Computes weighted sample mean of patients per shift from grouped counts.* | Problem Set: **2.6 Exercises** (`pp. 101–103, 8 questions`)
  * **2.2.3 Graphic Displays of Basic Statistical Descriptions of Data** (`pp. 73–78`) — *Reads frequencies (20, 40, 30, 10) directly from the bar histogram over 100 shifts.* | Problem Set: **2.6 Exercises** (`pp. 101–103, 8 questions`)
* **Dependencies & Pages:**
  * *Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2* · **2.2.1 Frequency tables and graphs** (`pp. 27–28`) — *Constructs frequency tables from grouped count charts.* | Problem Set: **Chapter 2 Problems** (`pp. 67–76, 40 questions`)
  * *Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2* · **2.3.1 Sample mean, sample median, and sample mode** (`pp. 34–38`) — *Evaluates sample mean using frequency weights.* | Problem Set: **Chapter 2 Problems** (`pp. 67–76, 40 questions`)
  * *(General Math/CS Dependency)* Linearity of expectation / affine rescaling 1000(X - 0.2).

### 4. GATE DA 2026 – Q.7 *(Han & Kamber (Data Mining) – Ch. 2)*
*Count distinct multisets of 5 integers in 0..20 having mean 12, median 18, and unique mode 20.*

* **Concepts & Problem Sets:**
  * **2.2.1 Measuring the Central Tendency: Mean, Median, and Mode** (`pp. 67–69`) — *Uses definitions of arithmetic mean (12), middle-value median (18), and unique mode (20) to bound and enumerate valid 5-integer multisets in [0, 20].* | Problem Set: **2.6 Exercises** (`pp. 101–103, 8 questions`)
* **Dependencies & Pages:**
  * *Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2* · **2.3.1 Sample mean, sample median, and sample mode** (`pp. 34–38`) — *Characterizes ordered sample median and unique sample mode constraints.* | Problem Set: **Chapter 2 Problems** (`pp. 67–76, 40 questions`)
  * *(General Math/CS Dependency)* Integer partition enumeration.

### 5. GATE DA 2026 – Q.36 *(Han & Kamber (Data Mining) – Ch. 2)*
*Find the first pair of 3D points merged under Manhattan distance in hierarchical agglomerative clustering.*

* **Concepts & Problem Sets:**
  * **2.4.4 Dissimilarity of Numeric Data: Minkowski Distance** (`pp. 94–96`) — *Defines and computes Manhattan distance (Minkowski h = 1: sum |x_ik - x_jk|) across all pairs of {P1, P2, P3, P4} to identify the closest first-merge pair.* | Problem Set: **2.6 Exercises** (`pp. 101–103, 8 questions`)
* **Dependencies & Pages:**
  * *Han & Kamber (Data Mining) – Ch. 1* · **1.4.4 Cluster Analysis** (`pp. 41–42`) — *Introduces clustering as grouping points by minimum pairwise dissimilarity.* | Problem Set: **1.9 Exercises** (`pp. 56–57, 10 questions`)

### 6. GATE DA 2026 – Q.61 *(Silberschatz et al. (DBMS) – Ch. 2)*
*Find the minimum number of 3NF tables obtained by reducing a 2-entity ER diagram with a multivalued attribute and M:N total relationship.*

* **Concepts & Problem Sets:**
  * **2.2.1 Mapping Cardinalities** (`pp. 46–47`) — *Handles M:N mapping cardinality between E1 and E2 requiring a separate relationship table.* | Problem Set: **Exercises** (`pp. 85–90, 27 questions`)
  * **2.2.2 Participation Constraints** (`pp. 47–48`) — *Interprets total participation of both E1 and E2 in M:N relationship R12 (cannot merge R12 into either entity table).* | Problem Set: **Exercises** (`pp. 85–90, 27 questions`)
  * **2.9.1 Tabular Representation of Strong Entity Sets** (`pp. 76–77`) — *Maps strong entity sets E1 and E2 to one relation each with primary keys A11 and A21.* | Problem Set: **Exercises** (`pp. 85–90, 27 questions`)
  * **2.9.3 Tabular Representation of Relationship Sets** (`pp. 77–79`) — *Creates a dedicated table for many-to-many relationship R12(A11, A21).* | Problem Set: **Exercises** (`pp. 85–90, 27 questions`)
  * **2.9.5 Multivalued Attributes** (`pp. 79–80`) — *Separates multivalued attribute A22 of E2 into its own relation E2_A22(A21, A22), giving 4 total relations.* | Problem Set: **Exercises** (`pp. 85–90, 27 questions`)
* **Dependencies & Pages:**
  * *(General Math/CS Dependency)* Given no extra functional dependencies exist, every generated table's key preserves 3NF.

### 7. GATE DA 2026 – Q.62 *(Han & Kamber (Data Mining) – Ch. 2)*
*Recover the unbiased sample variance (1/99) sum (x_i - x_bar)^2 from pairwise sum (1/2000) sum_{i,j} (x_i - x_j)^2 = 99 (n=100).*

* **Concepts & Problem Sets:**
  * **2.2.1 Measuring the Central Tendency: Mean, Median, and Mode** (`pp. 67–69`) — *Uses sample mean x_bar in centering pairwise differences (x_i - x_j)^2.* | Problem Set: **2.6 Exercises** (`pp. 101–103, 8 questions`)
  * **2.2.2 Measuring the Dispersion of Data: Range, Quartiles, Variance, Standard Deviation, and Interquartile Range** (`pp. 70–73`) — *Defines sample variance s^2 = (1/(n-1)) sum (x_i - x_bar)^2 and relates it to pairwise dispersion.* | Problem Set: **2.6 Exercises** (`pp. 101–103, 8 questions`)
* **Dependencies & Pages:**
  * *Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2* · **2.3.2 Sample variance and sample standard deviation** (`pp. 39–40`) — *Formulates unbiased sample variance with denominator n - 1 = 99.* | Problem Set: **Chapter 2 Problems** (`pp. 67–76, 40 questions`)
  * *Rosen & Grossman (Discrete Math) – Ch. 2* · **2.4.3 Closed-Form Sums and Double Summations** (`pp. 82–84`) — *Manipulates double summation sum_{i,j} (x_i - x_j)^2 = 2n sum (x_i - x_bar)^2.* | Problem Set: **Exercises 2.4 (Worked Odd-Numbered Solutions)** (`pp. 77–84, 23 questions`)

### 8. GATE DA 2024 – Q.26 *(Silberschatz et al. (DBMS) – Ch. 3)*
*Identify the relational algebra expression verifying every Team.name appears in Defender or Forward.*

* **Concepts & Problem Sets:**
  * **3.2.1.2 The Project Operation** (`p. 102`) — *Projects Team, Defender, and Forward onto the 'name' attribute.* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
  * **3.2.1.4 The Union Operation** (`pp. 103–104`) — *Forms the union of Defender and Forward player names.* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
  * **3.2.1.5 The Set Difference Operation** (`p. 104`) — *Uses set difference Pi_name(Team) - (...) = empty set to enforce subset inclusion.* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
* **Dependencies & Pages:**
  * *Rosen & Grossman (Discrete Math) – Ch. 2* · **2.1.1 Set Notation, Empty Set, Subsets, and Equality of Sets** (`pp. 59–60`) — *Uses subset inclusion equivalence A subseteq B iff A - B = empty.* | Problem Set: **Exercises 2.1 (Worked Odd-Numbered Solutions)** (`pp. 59–62, 24 questions`)
  * *Rosen & Grossman (Discrete Math) – Ch. 2* · **2.2.1 Union, Intersection, Complement, Difference, and Symmetric Difference** (`pp. 62–64`) — *Applies union and set-difference definitions.* | Problem Set: **Exercises 2.2 (Worked Odd-Numbered Solutions)** (`pp. 62–68, 33 questions`)

### 9. GATE DA 2024 – Q.27 *(Han & Kamber (Data Mining) – Ch. 3)*
*Compute the z-score normalized value of income ₹106,000 given mean ₹96,000 and standard deviation ₹21,000.*

* **Concepts & Problem Sets:**
  * **3.5.2 Data Transformation by Normalization** (`pp. 135–137`) — *Directly applies the z-score normalization formula v' = (v - mean) / std_dev to income 106,000.* | Problem Set: **3.7 Exercises** (`pp. 143–145, 14 questions`)
* **Dependencies & Pages:**
  * *Han & Kamber (Data Mining) – Ch. 2* · **2.2.1 Measuring the Central Tendency: Mean, Median, and Mode** (`pp. 67–69`) — *Defines attribute mean (96,000).* | Problem Set: **2.6 Exercises** (`pp. 101–103, 8 questions`)
  * *Han & Kamber (Data Mining) – Ch. 2* · **2.2.2 Measuring the Dispersion of Data: Range, Quartiles, Variance, Standard Deviation, and Interquartile Range** (`pp. 70–73`) — *Defines attribute standard deviation (21,000).* | Problem Set: **2.6 Exercises** (`pp. 101–103, 8 questions`)
  * *Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2* · **2.3.2 Sample variance and sample standard deviation** (`pp. 39–40`) — *Covers sample standard deviation scaling.* | Problem Set: **Chapter 2 Problems** (`pp. 67–76, 40 questions`)

### 10. GATE DA 2025 – Q.17 *(Silberschatz et al. (DBMS) – Ch. 3)*
*Interpret a relational algebra expression combining selection, natural join, and projection on Car, Make, Own.*

* **Concepts & Problem Sets:**
  * **3.2.1.1 The Select Operation** (`pp. 101–102`) — *Filters Make with sigma_{maker='ABC'} and Car with sigma_{color='red'}.* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
  * **3.2.1.2 The Project Operation** (`p. 102`) — *Projects final tuples onto attribute 'owner'.* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
  * **3.2.1.3 Composition of Relational Operations** (`pp. 102–103`) — *Composes nested selection, join, and projection operators inside-out.* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
  * **3.2.3.2 The Natural-Join Operation** (`pp. 111–113`) — *Computes natural joins across Make, Car (on model), and Own (on serial) to yield all owners of a red car made by ABC.* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
* **Dependencies & Pages:** *None — self-contained in Silberschatz et al. (DBMS) – Ch. 3.*

### 11. GATE DA 2025 – Q.62 *(Silberschatz et al. (DBMS) – Ch. 3)*
*Evaluate tuples returned by a relational algebra division query on Loan and Borrower relations.*

* **Concepts & Problem Sets:**
  * **3.2.1.2 The Project Operation** (`p. 102`) — *Projects (Loan join Borrower) onto (branch_name, customer_name) and Loan onto (branch_name).* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
  * **3.2.3.2 The Natural-Join Operation** (`pp. 111–113`) — *Performs natural join between Loan and Borrower on loan_num.* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
  * **3.2.3.3 The Division Operation** (`pp. 113–115`) — *Applies the relational division operator (div) to find customers borrowing at ALL branch names present in Loan (or empty/matching count on table rows).* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
* **Dependencies & Pages:** *None — self-contained in Silberschatz et al. (DBMS) – Ch. 3.*

### 12. GATE DA 2026 – Q.11 *(Han & Kamber (Data Mining) – Ch. 3)*
*Determine the angle between the 1st and 10th principal components produced by PCA.*

* **Concepts & Problem Sets:**
  * **3.4.3 Principal Components Analysis** (`pp. 124–125`) — *Explicitly states that PCA computes orthonormal vectors pointing perpendicular (orthogonal) to one another, fixing the angle between the 1st and 10th principal components at 90 degrees.* | Problem Set: **3.7 Exercises** (`pp. 143–145, 14 questions`)
* **Dependencies & Pages:**
  * *Deisenroth et al. (MML) – Ch. 3* · **3.4.1 Angles, Orthogonality & Orthogonal Matrices** (`pp. 82–83`) — *Defines orthogonality via zero inner product (cos theta = 0 -> theta = 90 degrees).* | Problem Set: **Chapter 3 Exercises** (`pp. 102–103, 10 questions`)
  * *Deisenroth et al. (MML) – Ch. 3* · **3.5.1 Orthonormal Vectors & Orthonormal Bases** (`p. 84`) — *Characterizes mutually orthogonal unit basis vectors.* | Problem Set: **Chapter 3 Exercises** (`pp. 102–103, 10 questions`)

### 13. GATE DA 2026 – Q.26 *(Silberschatz et al. (DBMS) – Ch. 3)*
*Determine which insert/delete operations on referencing relation S and referenced relation R never violate a foreign key constraint.*

* **Concepts & Problem Sets:**
  * **3.1.3 Keys** (`pp. 97–99`) — *Defines primary key, referencing relation s, referenced relation r, and foreign key invariants: inserting into r or deleting from s never violates E -> A referential integrity.* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
* **Dependencies & Pages:** *None — self-contained in Silberschatz et al. (DBMS) – Ch. 3.*

### 14. GATE DA 2026 – Q.42 *(Silberschatz et al. (DBMS) – Ch. 3)*
*Evaluate tuples returned by a composed relational algebra expression joining and filtering X, Y, Z.*

* **Concepts & Problem Sets:**
  * **3.2.1.1 The Select Operation** (`pp. 101–102`) — *Applies disjunctive selection sigma_{Q=Q3 or R=R2} and conjunctive selection sigma_{S>1}.* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
  * **3.2.1.2 The Project Operation** (`p. 102`) — *Projects the resulting joined relation onto {P, R, S}.* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
  * **3.2.1.3 Composition of Relational Operations** (`pp. 102–103`) — *Composes selections, inner natural joins, and outer natural join sequentially.* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
  * **3.2.3.2 The Natural-Join Operation** (`pp. 111–113`) — *Evaluates natural joins X join Y (on P, Q), Y join Z (on P), and the final join on (P, S).* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
* **Dependencies & Pages:** *None — self-contained in Silberschatz et al. (DBMS) – Ch. 3.*

### 15. GATE DA 2026 – Q.59 *(Silberschatz et al. (DBMS) – Ch. 3)*
*Count tuples returned by a Tuple Relational Calculus expression with existential quantifiers over X and Y.*

* **Concepts & Problem Sets:**
  * **3.6.1 Example Queries** (`pp. 130–132`) — *Traces existential Tuple Relational Calculus queries joining tuple variables t, z in X and m in Y.* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
  * **3.6.2 Formal Definition** (`pp. 132–133`) — *Applies formal TRC satisfaction semantics t in X and (exists z in X ...) and (exists m in Y ...) over small finite relations.* | Problem Set: **Exercises** (`pp. 139–143, 19 questions`)
* **Dependencies & Pages:**
  * *Rosen & Grossman (Discrete Math) – Ch. 1* · **1.4.1 Predicates, Domains, Universal and Existential Quantifiers** (`pp. 26–28`) — *Interprets existential quantifiers and conjunction truth conditions.* | Problem Set: **Exercises 1.4 (Worked Odd-Numbered Solutions)** (`pp. 26–32, 31 questions`)


---

## 4. General Aptitude
*(First 15 of 55 unique GATE DA questions covered across Chapters 1–9)*

### 1. GATE DA 2024 – Q.1 *(R.S. Aggarwal (Reasoning) – Ch. 1 · Also at Ch.1: Norman Lewis (Word Power) Ch.1)*
*Verbal intensity analogy: [sick -> infirm -> moribund] :: [silly -> ___ -> daft].*

* **Concepts & Problem Sets:**
  * **1.1.1 Introduction & 14 Analogy Relationship Categories (Instrument–Measurement, Quantity–Unit, Group, Young, Class, Tool, Worker, Antonyms/Synonyms)** (`pp. 22–26`) — *Identifies word analogy category (synonym/degree-of-intensity progression).* | Problem Set: **1.2 Type 1: Completing the Analogous Pair (Exercises 1A–1C)** (`pp. 26–43`); **Exercise 1A** (`pp. 27–33, 75 questions`); **Exercise 1B** (`pp. 34–38, 60 questions`)
  * **1.2.1 Illustrative Examples & Concept** (`pp. 26–27`) — *Completes the analogous pair [sick -> infirm -> moribund] :: [silly -> vain -> daft].* | Problem Set: **1.2 Type 1: Completing the Analogous Pair (Exercises 1A–1C)** (`pp. 26–43`); **Exercise 1A** (`pp. 27–33, 75 questions`); **Exercise 1B** (`pp. 34–38, 60 questions`)
* **Dependencies & Pages:**
  * *Norman Lewis (Word Power) – Ch. 1* · **1.2.1 Part 1: Same–Opposite–Different (Timed 3-Min)** (`pp. 34–35`) — *Distinguishes word-meaning similarity and synonym nuance.* | Problem Set: **1.2.1 Part 1: Same–Opposite–Different (Timed 3-Min)** (`pp. 34–35`)

### 2. GATE DA 2024 – Q.3 *(Dinesh Khattar (Quant) – Ch. 1)*
*Count 4-digit positive integers divisible by 3 using distinct digits from {1, 3, 4, 6, 7}.*

* **Concepts & Problem Sets:**
  * **1.2.4 Tests of Divisibility (by 2, 3, 4, 5, 6, 8, 9, 10, 11)** (`p. 24`) — *Applies Test of Divisibility by 3 (sum of digits divisible by 3) to filter 4-digit subsets of {1, 3, 4, 6, 7}.* | Problem Set: **1.4 Exercises, Answer Keys & Explanatory Answers** (`pp. 26–47`); **Exercise-1** (`pp. 26–29, 73 questions`); **Exercise-2 (Based on Memory)** (`pp. 29–36, 94 questions`)
* **Dependencies & Pages:**
  * *Sheldon Ross (First Course in Probability) – Ch. 1* · **1.3.1 Distinct Objects and Factorial Permutations** (`p. 20`) — *Counts 4! permutations for each valid 4-digit subset (4! + 4! = 48).* | Problem Set: **Chapter 1 Problems** (`pp. 31–34, 33 questions`); **Chapter 1 Theoretical Exercises** (`pp. 35–37, 19 questions`); **Chapter 1 Self-Test Problems and Exercises** (`pp. 38–39, 21 questions`)
  * *John A. Rice (Math Stats) – Ch. 1* · **1.4.2 Permutations and Combinations** (`pp. 26–32`) — *Applies factorial permutation counting.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)

### 3. GATE DA 2024 – Q.29 *(Rosen & Grossman (Discrete Math) – Ch. 1)*
*Identify propositional formulas over x and y that are tautologies.*

* **Concepts & Problem Sets:**
  * **1.1.2 Conditional Statements, Converse, Inverse, Contrapositive, and Biconditionals** (`pp. 12–13`) — *Applies conditional statement truth definitions p -> q (~p or q).* | Problem Set: **Exercises 1.1 (Worked Odd-Numbered Solutions)** (`pp. 10–17, 25 questions`)
  * **1.1.3 Truth Tables, Precedence of Logical Operators, and Bit Operations** (`pp. 13–16`) — *Evaluates truth tables across compound propositions in x and y.* | Problem Set: **Exercises 1.1 (Worked Odd-Numbered Solutions)** (`pp. 10–17, 25 questions`)
  * **1.3.1 Tautologies, Contradictions, and Contingencies** (`pp. 20–21`) — *Tests tautology status (always true across all 4 truth assignments).* | Problem Set: **Exercises 1.3 (Worked Odd-Numbered Solutions)** (`pp. 20–25, 33 questions`)
  * **1.3.2 Logical Equivalences, De Morgan's Laws, and Key Laws of Logic** (`pp. 21–23`) — *Simplifies implications via logical equivalences.* | Problem Set: **Exercises 1.3 (Worked Odd-Numbered Solutions)** (`pp. 20–25, 33 questions`)
* **Dependencies & Pages:** *None — self-contained in Rosen & Grossman (Discrete Math) – Ch. 1.*

### 4. GATE DA 2024 – Q.54 *(Rosen & Grossman (Discrete Math) – Ch. 1)*
*Translate 'All balls are round except balls used in rugby' into equivalent quantified first-order logic sentences.*

* **Concepts & Problem Sets:**
  * **1.2.1 Translating English Sentences into Logical Expressions** (`pp. 17–18`) — *Translates the English exception rule 'All balls are round except balls used in rugby' into logic.* | Problem Set: **Exercises 1.2 (Worked Odd-Numbered Solutions)** (`pp. 17–20, 22 questions`)
  * **1.4.1 Predicates, Domains, Universal and Existential Quantifiers** (`pp. 26–28`) — *Uses universal quantifiers and binary predicates game(ball, rugby), shape(ball, round).* | Problem Set: **Exercises 1.4 (Worked Odd-Numbered Solutions)** (`pp. 26–32, 31 questions`)
  * **1.4.3 Logical Equivalences, Negating Quantified Expressions, and Logic Programming** (`pp. 30–32`) — *Applies contrapositive equivalence between ~game => shape and ~shape => game.* | Problem Set: **Exercises 1.4 (Worked Odd-Numbered Solutions)** (`pp. 26–32, 31 questions`)
* **Dependencies & Pages:** *None — self-contained in Rosen & Grossman (Discrete Math) – Ch. 1.*

### 5. GATE DA 2025 – Q.1 *(R.S. Aggarwal (Reasoning) – Ch. 1 · Also at Ch.1: Norman Lewis (Word Power) Ch.1)*
*Verbal synonym analogy: Courage : Bravery :: Yearning : ___.*

* **Concepts & Problem Sets:**
  * **1.1.1 Introduction & 14 Analogy Relationship Categories (Instrument–Measurement, Quantity–Unit, Group, Young, Class, Tool, Worker, Antonyms/Synonyms)** (`pp. 22–26`) — *Recognizes synonym relationship category in verbal analogies.* | Problem Set: **1.2 Type 1: Completing the Analogous Pair (Exercises 1A–1C)** (`pp. 26–43`); **Exercise 1A** (`pp. 27–33, 75 questions`); **Exercise 1B** (`pp. 34–38, 60 questions`)
  * **1.2.1 Illustrative Examples & Concept** (`pp. 26–27`) — *Completes Courage : Bravery :: Yearning : Longing.* | Problem Set: **1.2 Type 1: Completing the Analogous Pair (Exercises 1A–1C)** (`pp. 26–43`); **Exercise 1A** (`pp. 27–33, 75 questions`); **Exercise 1B** (`pp. 34–38, 60 questions`)
* **Dependencies & Pages:**
  * *Norman Lewis (Word Power) – Ch. 1* · **1.3.1 Part 1: P-Prefix Synonym Recall** (`pp. 38–39`) — *Applies synonym recall to match Yearning = Longing.* | Problem Set: **1.3.1 Part 1: P-Prefix Synonym Recall** (`pp. 38–39`); **1.3.2 Part 2: S-Prefix Antonym Recall** (`pp. 39–41`)

### 6. GATE DA 2025 – Q.15 *(Rosen & Grossman (Discrete Math) – Ch. 1)*
*Identify logically equivalent propositional statements among implications and disjunctions of p and q.*

* **Concepts & Problem Sets:**
  * **1.1.2 Conditional Statements, Converse, Inverse, Contrapositive, and Biconditionals** (`pp. 12–13`) — *Uses definition of conditional p -> q.* | Problem Set: **Exercises 1.1 (Worked Odd-Numbered Solutions)** (`pp. 10–17, 25 questions`)
  * **1.3.2 Logical Equivalences, De Morgan's Laws, and Key Laws of Logic** (`pp. 21–23`) — *Applies the conditional-disjunction equivalence (p -> q) === (~p v q) to equate S1 and S3.* | Problem Set: **Exercises 1.3 (Worked Odd-Numbered Solutions)** (`pp. 20–25, 33 questions`)
* **Dependencies & Pages:** *None — self-contained in Rosen & Grossman (Discrete Math) – Ch. 1.*

### 7. GATE DA 2026 – Q.1 *(R.S. Aggarwal (Reasoning) – Ch. 1 · Also at Ch.1: Norman Lewis (Word Power) Ch.1)*
*Verbal antonym analogy: Verbosity : Brevity :: Insolence : ___.*

* **Concepts & Problem Sets:**
  * **1.1.1 Introduction & 14 Analogy Relationship Categories (Instrument–Measurement, Quantity–Unit, Group, Young, Class, Tool, Worker, Antonyms/Synonyms)** (`pp. 22–26`) — *Recognizes antonym relationship category in verbal analogies.* | Problem Set: **1.2 Type 1: Completing the Analogous Pair (Exercises 1A–1C)** (`pp. 26–43`); **Exercise 1A** (`pp. 27–33, 75 questions`); **Exercise 1B** (`pp. 34–38, 60 questions`)
  * **1.2.1 Illustrative Examples & Concept** (`pp. 26–27`) — *Completes Verbosity : Brevity :: Insolence : Respect.* | Problem Set: **1.2 Type 1: Completing the Analogous Pair (Exercises 1A–1C)** (`pp. 26–43`); **Exercise 1A** (`pp. 27–33, 75 questions`); **Exercise 1B** (`pp. 34–38, 60 questions`)
* **Dependencies & Pages:**
  * *Norman Lewis (Word Power) – Ch. 1* · **1.3.2 Part 2: S-Prefix Antonym Recall** (`pp. 39–41`) — *Applies antonym recall to pair Insolence with Respect.* | Problem Set: **1.3.1 Part 1: P-Prefix Synonym Recall** (`pp. 38–39`); **1.3.2 Part 2: S-Prefix Antonym Recall** (`pp. 39–41`)

### 8. GATE DA 2026 – Q.2 *(Dinesh Khattar (Quant) – Ch. 1)*
*Find the sum of digits of a three-digit number whose digits have product 70.*

* **Concepts & Problem Sets:**
  * **1.1.1 Concept of Numbers, Numerals, and Place Value** (`p. 20`) — *Uses place-value digit constraints (each digit in 1..9) for a 3-digit integer.* | Problem Set: **1.4 Exercises, Answer Keys & Explanatory Answers** (`pp. 26–47`); **Exercise-1** (`pp. 26–29, 73 questions`); **Exercise-2 (Based on Memory)** (`pp. 29–36, 94 questions`)
  * **1.1.4 Even, Odd, Prime, and Composite Numbers** (`p. 21`) — *Decomposes 70 using prime factors 2, 5, 7 to determine unique digits {2, 5, 7} summing to 14.* | Problem Set: **1.4 Exercises, Answer Keys & Explanatory Answers** (`pp. 26–47`); **Exercise-1** (`pp. 26–29, 73 questions`); **Exercise-2 (Based on Memory)** (`pp. 29–36, 94 questions`)
* **Dependencies & Pages:**
  * *(General Math/CS Dependency)* Basic prime factorization of 70 = 2 * 5 * 7.

### 9. GATE DA 2026 – Q.5 *(Rosen & Grossman (Discrete Math) – Ch. 1)*
*Deduce the truth value of a counterfactual conditional sentence about a movie's commercial success.*

* **Concepts & Problem Sets:**
  * **1.1.2 Conditional Statements, Converse, Inverse, Contrapositive, and Biconditionals** (`pp. 12–13`) — *Interprets counterfactual English conditional 'If his latest movie had been a commercial success, he would have...'* | Problem Set: **Exercises 1.1 (Worked Odd-Numbered Solutions)** (`pp. 10–17, 25 questions`)
  * **1.2.1 Translating English Sentences into Logical Expressions** (`pp. 17–18`) — *Translates real-world counterfactual statements into logical implications.* | Problem Set: **Exercises 1.2 (Worked Odd-Numbered Solutions)** (`pp. 17–20, 22 questions`)
  * **1.6.1 Valid Arguments and Rules of Inference for Propositional Logic** (`pp. 41–43`) — *Deduces the valid consequence that his latest movie was not commercially successful.* | Problem Set: **Exercises 1.6 (Worked Odd-Numbered Solutions)** (`pp. 41–45, 18 questions`)
* **Dependencies & Pages:** *None — self-contained in Rosen & Grossman (Discrete Math) – Ch. 1.*

### 10. GATE DA 2026 – Q.9 *(Dinesh Khattar (Quant) – Ch. 1)*
*Solve a digit-puzzle with consecutive two-digit integers (PQ)^2 + (RS)^2 = XYP for distinct whole-number digits.*

* **Concepts & Problem Sets:**
  * **1.1.1 Concept of Numbers, Numerals, and Place Value** (`p. 20`) — *Represents two-digit numbers PQ = 10P + Q, RS = 10R + S and three-digit sum XYP via place value.* | Problem Set: **1.4 Exercises, Answer Keys & Explanatory Answers** (`pp. 26–47`); **Exercise-1** (`pp. 26–29, 73 questions`); **Exercise-2 (Based on Memory)** (`pp. 29–36, 94 questions`)
  * **1.2.2 Distributive Laws and Squares** (`p. 23`) — *Expands consecutive squares (PQ)^2 + (PQ+1)^2 to bound candidate numbers.* | Problem Set: **1.4 Exercises, Answer Keys & Explanatory Answers** (`pp. 26–47`); **Exercise-1** (`pp. 26–29, 73 questions`); **Exercise-2 (Based on Memory)** (`pp. 29–36, 94 questions`)
* **Dependencies & Pages:**
  * *(General Math/CS Dependency)* Digit arithmetic and trial checking.

### 11. GATE DA 2026 – Q.14 *(Rosen & Grossman (Discrete Math) – Ch. 1)*
*Identify the invalid first-order logic translation ('Each king is a person' using conjunction instead of implication).*

* **Concepts & Problem Sets:**
  * **1.4.1 Predicates, Domains, Universal and Existential Quantifiers** (`pp. 26–28`) — *Uses universal and existential quantifiers to evaluate predicate sentences.* | Problem Set: **Exercises 1.4 (Worked Odd-Numbered Solutions)** (`pp. 26–32, 31 questions`)
  * **1.4.3 Logical Equivalences, Negating Quantified Expressions, and Logic Programming** (`pp. 30–32`) — *Identifies quantifier negation equivalence forall x P(x) <=> ~exists x ~P(x) and spots the classic 'Each A is B' conjunction bug (using & instead of ->).* | Problem Set: **Exercises 1.4 (Worked Odd-Numbered Solutions)** (`pp. 26–32, 31 questions`)
  * **1.5.2 Translating Nested Quantifiers and Mathematical Statements** (`pp. 35–38`) — *Checks two-variable symmetric quantifier statement forall x forall y Classmate(x,y) -> Classmate(y,x).* | Problem Set: **Exercises 1.5 (Worked Odd-Numbered Solutions)** (`pp. 32–41, 26 questions`)
* **Dependencies & Pages:** *None — self-contained in Rosen & Grossman (Discrete Math) – Ch. 1.*

### 12. GATE DA 2026 – Q.19 *(Dinesh Khattar (Quant) – Ch. 1)*
*Find the probability that the product of elements in a random non-empty subset M of {1, 2, ..., 2026} is even.*

* **Concepts & Problem Sets:**
  * **1.1.4 Even, Odd, Prime, and Composite Numbers** (`p. 21`) — *Applies even/odd integer parity: a product of integers is odd iff every chosen integer is odd (so 1013 odd choices exist in 1..2026).* | Problem Set: **1.4 Exercises, Answer Keys & Explanatory Answers** (`pp. 26–47`); **Exercise-1** (`pp. 26–29, 73 questions`); **Exercise-2 (Based on Memory)** (`pp. 29–36, 94 questions`)
* **Dependencies & Pages:**
  * *John A. Rice (Math Stats) – Ch. 1* · **1.3.2 Elementary Probability Properties (Properties A–D)** (`pp. 21–22`) — *Applies complement probability 1 - P(all elements odd).* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
  * *John A. Rice (Math Stats) – Ch. 1* · **1.4.2 Permutations and Combinations** (`pp. 26–32`) — *Counts non-empty subsets (2^2026 - 1 total, 2^1013 - 1 all-odd).* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)

### 13. GATE DA 2026 – Q.24 *(Rosen & Grossman (Discrete Math) – Ch. 1)*
*Identify valid propositional/semantic representations equivalent to logical entailment 'X entails Y'.*

* **Concepts & Problem Sets:**
  * **1.1.2 Conditional Statements, Converse, Inverse, Contrapositive, and Biconditionals** (`pp. 12–13`) — *Distinguishes implication (X -> Y) and English 'if X then Y' from reverse conditional.* | Problem Set: **Exercises 1.1 (Worked Odd-Numbered Solutions)** (`pp. 10–17, 25 questions`)
  * **1.3.1 Tautologies, Contradictions, and Contingencies** (`pp. 20–21`) — *Uses unsatisfiability equivalence: X entails Y iff (X ^ ~Y) is always FALSE.* | Problem Set: **Exercises 1.3 (Worked Odd-Numbered Solutions)** (`pp. 20–25, 33 questions`)
  * **1.6.1 Valid Arguments and Rules of Inference for Propositional Logic** (`pp. 41–43`) — *Connects valid semantic entailment X |= Y to logical tautology of X -> Y.* | Problem Set: **Exercises 1.6 (Worked Odd-Numbered Solutions)** (`pp. 41–45, 18 questions`)
* **Dependencies & Pages:** *None — self-contained in Rosen & Grossman (Discrete Math) – Ch. 1.*

### 14. GATE DA 2026 – Q.38 *(Rosen & Grossman (Discrete Math) – Ch. 1)*
*Check equivalent propositional logic formulas for 'A Creative person Succeeds iff also Disciplined'.*

* **Concepts & Problem Sets:**
  * **1.1.2 Conditional Statements, Converse, Inverse, Contrapositive, and Biconditionals** (`pp. 12–13`) — *Models 'if and only if' (biconditional S <=> D) and conditional C -> (S <=> D).* | Problem Set: **Exercises 1.1 (Worked Odd-Numbered Solutions)** (`pp. 10–17, 25 questions`)
  * **1.2.1 Translating English Sentences into Logical Expressions** (`pp. 17–18`) — *Translates 'A Creative person will Succeed iff also Disciplined' into propositional clauses.* | Problem Set: **Exercises 1.2 (Worked Odd-Numbered Solutions)** (`pp. 17–20, 22 questions`)
  * **1.3.2 Logical Equivalences, De Morgan's Laws, and Key Laws of Logic** (`pp. 21–23`) — *Uses truth-table/equivalence rewriting to verify statements (ii) and (iii) while refuting (i).* | Problem Set: **Exercises 1.3 (Worked Odd-Numbered Solutions)** (`pp. 20–25, 33 questions`)
* **Dependencies & Pages:** *None — self-contained in Rosen & Grossman (Discrete Math) – Ch. 1.*

### 15. GATE DA 2026 – Q.48 *(Rosen & Grossman (Discrete Math) – Ch. 1)*
*Identify quantified first-order logic implications over predicate P(x) that are NOT valid.*

* **Concepts & Problem Sets:**
  * **1.4.1 Predicates, Domains, Universal and Existential Quantifiers** (`pp. 26–28`) — *Evaluates domain-nonemptiness validity: forall x P(x) -> exists x P(x) holds, whereas exists -> forall and forall -> exists ~P fail.* | Problem Set: **Exercises 1.4 (Worked Odd-Numbered Solutions)** (`pp. 26–32, 31 questions`)
  * **1.4.2 Quantifiers with Restricted Domains and Operator Precedence** (`pp. 28–29`) — *Constructs small finite-domain counterexamples to disprove invalid quantified formulas.* | Problem Set: **Exercises 1.4 (Worked Odd-Numbered Solutions)** (`pp. 26–32, 31 questions`)
* **Dependencies & Pages:** *None — self-contained in Rosen & Grossman (Discrete Math) – Ch. 1.*


---

## 5. Linear Algebra
*(First 15 of 25 unique GATE DA questions covered across Chapters 1–9)*

### 1. GATE DA 2025 – Q.22 *(Gilbert Strang (Linear Algebra) – Ch. 1)*
*Evaluate linear score change f(x_n; w_new, b_new) after update w_new = w_old + y_n x_n, b_new = b_old + y_n for y_n = +1.*

* **Concepts & Problem Sets:**
  * **1.2.1 Dot Products** (`p. 22`) — *Computes vector dot product (w_old + x_n)^T x_n = w_old^T x_n + x_n^T x_n.* | Problem Set: **Problem Set 1.2** (`pp. 30–32, 32 questions`)
  * **1.2.2 Lengths and Unit Vectors** (`pp. 23–24`) — *Uses non-negativity of squared vector length ||x_n||^2 = x_n^T x_n >= 0 so score strictly increases by ||x_n||^2 + 1 > 0.* | Problem Set: **Problem Set 1.2** (`pp. 30–32, 32 questions`)
* **Dependencies & Pages:** *None — self-contained in Gilbert Strang (Linear Algebra) – Ch. 1.*

### 2. GATE DA 2025 – Q.55 *(Gilbert Strang (Linear Algebra) – Ch. 1)*
*Show nearest-mean quadratic difference f(x) = ||mu_red - x||^2 - ||mu_green - x||^2 reduces to an affine linear function w^T x + b.*

* **Concepts & Problem Sets:**
  * **1.2.1 Dot Products** (`p. 22`) — *Expands squared Euclidean differences via dot products ||mu - x||^2 = ||mu||^2 - 2 mu^T x + ||x||^2.* | Problem Set: **Problem Set 1.2** (`pp. 30–32, 32 questions`)
  * **1.2.2 Lengths and Unit Vectors** (`pp. 23–24`) — *Cancels ||x||^2 terms to show f(x) = ||mu_red - x||^2 - ||mu_green - x||^2 simplifies to linear w^T x + b and tests x = 0.* | Problem Set: **Problem Set 1.2** (`pp. 30–32, 32 questions`)
* **Dependencies & Pages:** *None — self-contained in Gilbert Strang (Linear Algebra) – Ch. 1.*

### 3. GATE DA 2024 – Q.48 *(Gilbert Strang (Linear Algebra) – Ch. 2)*
*Evaluate existence of matrices M in R^{m x n} and vectors p, q admitting unique, infinite, or no solutions to Mx = p and Mx = q.*

* **Concepts & Problem Sets:**
  * **2.1.3 The Matrix Form of the Equations** (`p. 47`) — *Represents systems Mx = p and Mx = q in matrix-vector form across rectangular shapes 3x3, 2x3, 3x2.* | Problem Set: **Problem Set 2.1** (`pp. 51–55, 35 questions`)
  * **2.2.2 Breakdown of Elimination** (`pp. 57–58`) — *Analyzes pivot structure and elimination breakdown (zero rows in echelon form).* | Problem Set: **Problem Set 2.2** (`pp. 62–66, 32 questions`)
  * **2.5.4 Singular versus Invertible** (`p. 97`) — *Links square nonsingular/invertible M to unique solutions for ALL right-hand sides.* | Problem Set: **Problem Set 2.5** (`pp. 100–105, 46 questions`)
* **Dependencies & Pages:**
  * *Deisenroth et al. (MML) – Ch. 2* · **2.3.1 Particular and General Solution** (`p. 33`) — *Combines particular and homogeneous solutions for linear systems.* | Problem Set: **Chapter 2 Exercises** (`pp. 70–75, 20 questions`)
  * *Deisenroth et al. (MML) – Ch. 2* · **2.6.2 Rank** (`p. 53`) — *Uses column/row rank inequalities to rule out impossible shape-solution pairs.* | Problem Set: **Chapter 2 Exercises** (`pp. 70–75, 20 questions`)

### 4. GATE DA 2024 – Q.47 *(Gilbert Strang (Linear Algebra) – Ch. 3)*
*Select which parametrized/equation-defined subsets of R^3 form vector subspaces.*

* **Concepts & Problem Sets:**
  * **3.1.2 Subspaces** (`pp. 132–133`) — *Checks closure under addition and scalar multiplication (including containing the zero vector) for R^3 subsets.* | Problem Set: **Problem Set 3.1** (`pp. 138–142, 32 questions`)
  * **3.2.1 Definition of Nullspace and Pivot/Free Variables** (`pp. 143–147`) — *Identifies homogeneous linear equation systems (5x1+2x3=0, 4x1-2x2+3x3=0) as nullspaces, hence subspaces.* | Problem Set: **Problem Set 3.2** (`pp. 151–154, 37 questions`)
* **Dependencies & Pages:**
  * *Deisenroth et al. (MML) – Ch. 2* · **2.4.3 Vector Subspaces** (`p. 45`) — *Verifies vector subspace criteria.* | Problem Set: **Chapter 2 Exercises** (`pp. 70–75, 20 questions`)
  * *Deisenroth et al. (MML) – Ch. 2* · **2.8.1 Affine Subspaces** (`p. 67`) — *Distinguishes affine hyperplanes (5x1+2x3+4=0) from linear subspaces.* | Problem Set: **Chapter 2 Exercises** (`pp. 70–75, 20 questions`)

### 5. GATE DA 2024 – Q.49 *(Gilbert Strang (Linear Algebra) – Ch. 3)*
*Analyze nullspace dimension and idempotence (M^2 = M, M^3 = M) for an orthogonal projection matrix M onto U in R^3.*

* **Concepts & Problem Sets:**
  * **3.2.1 Definition of Nullspace and Pivot/Free Variables** (`pp. 143–147`) — *Analyzes nullspace dimension of projection matrix M onto subspace U.* | Problem Set: **Problem Set 3.2** (`pp. 151–154, 37 questions`)
  * **3.6.3 The Big Picture (Fundamental Theorem of Linear Algebra, Part 1)** (`pp. 198–199`) — *Applies rank-nullity dim(C(M)) + dim(N(M)) = 3 (dim U = 2 => dim N(M) = 1).* | Problem Set: **Problem Set 3.6** (`pp. 201–205, 32 questions`)
* **Dependencies & Pages:**
  * *Deisenroth et al. (MML) – Ch. 3* · **3.6.1 Orthogonal Complement Subspaces** (`p. 85`) — *Identifies nullspace of projection onto U as orthogonal complement U^perp.* | Problem Set: **Chapter 3 Exercises** (`pp. 102–103, 10 questions`)
  * *Deisenroth et al. (MML) – Ch. 3* · **3.8.2 Projection onto General Subspaces** (`pp. 91–94`) — *Derives P = B(B^T B)^{-1} B^T and idempotence M^2 = M => M^3 = M.* | Problem Set: **Chapter 3 Exercises** (`pp. 102–103, 10 questions`)

### 6. GATE DA 2025 – Q.13 *(Gilbert Strang (Linear Algebra) – Ch. 3)*
*Determine solution count of Bx = 0 where B = A^3 - 2A^2 + A and every row sum of A is 1.*

* **Concepts & Problem Sets:**
  * **3.2.1 Definition of Nullspace and Pivot/Free Variables** (`pp. 143–147`) — *Shows nonzero vector 1 = [1,...,1]^T satisfies B*1 = (A^3 - 2A^2 + A)1 = 0, placing 1 in N(B).* | Problem Set: **Problem Set 3.2** (`pp. 151–154, 37 questions`)
  * **3.4.2 The Complete Solution (x = x_p + x_n)** (`pp. 169–170`) — *Concludes any scalar multiple c*1 is a solution, yielding infinitely many solutions to Bx = 0.* | Problem Set: **Problem Set 3.4** (`pp. 174–178, 36 questions`)
* **Dependencies & Pages:**
  * *Gilbert Strang (Linear Algebra) – Ch. 2* · **2.4.1 Addition, Scalar Multiplication, and Rows/Columns of AB** (`pp. 78–79`) — *Uses A*1 = 1 from row sums equal to 1 and matrix powers A^2, A^3.* | Problem Set: **Problem Set 2.4** (`pp. 86–91, 37 questions`)

### 7. GATE DA 2025 – Q.25 *(Gilbert Strang (Linear Algebra) – Ch. 3)*
*Assess statements on uniqueness, orthogonality, and linear independence of orthonormal bases in R^n.*

* **Concepts & Problem Sets:**
  * **3.5.1 Linear Independence** (`pp. 179–181`) — *Checks linear independence properties of vectors in R^n.* | Problem Set: **Problem Set 3.5** (`pp. 189–194, 46 questions`)
  * **3.5.3 A Basis for a Vector Space** (`pp. 183–184`) — *Confirms basis non-uniqueness in R^n (infinitely many orthonormal bases) while distinguishing linearly independent from orthonormal vectors.* | Problem Set: **Problem Set 3.5** (`pp. 189–194, 46 questions`)
* **Dependencies & Pages:**
  * *Deisenroth et al. (MML) – Ch. 3* · **3.4.1 Angles, Orthogonality & Orthogonal Matrices** (`pp. 82–83`) — *Uses orthogonality (u_i^T u_j = 0) to prove linear independence.* | Problem Set: **Chapter 3 Exercises** (`pp. 102–103, 10 questions`)
  * *Deisenroth et al. (MML) – Ch. 3* · **3.5.1 Orthonormal Vectors & Orthonormal Bases** (`p. 84`) — *Defines orthonormal bases in R^n.* | Problem Set: **Chapter 3 Exercises** (`pp. 102–103, 10 questions`)

### 8. GATE DA 2026 – Q.22 *(Gilbert Strang (Linear Algebra) – Ch. 3)*
*Compute the area of S1 intersect S2 where S1 is the 3D ball x^T x <= 16 and S2 is a 2D subspace of R^3.*

* **Concepts & Problem Sets:**
  * **3.1.2 Subspaces** (`pp. 132–133`) — *Recognizes 2D subspace S2 as a plane passing through the origin of R^3.* | Problem Set: **Problem Set 3.1** (`pp. 138–142, 32 questions`)
  * **3.5.4 Dimension of a Vector Space** (`p. 185`) — *Uses dim(S2) = 2 to parameterize points in S2 by two coordinates.* | Problem Set: **Problem Set 3.5** (`pp. 189–194, 46 questions`)
* **Dependencies & Pages:**
  * *Boyd & Vandenberghe (Convex Optimization) – Ch. 2* · **2.2.2 Euclidean balls and ellipsoids** (`p. 44`) — *Models S1 = {x in R^3 : x^T x <= 16} as a Euclidean ball of radius 4.* | Problem Set: **Chapter 2 Exercises** (`pp. 75–81, 39 questions`)
  * *Boyd & Vandenberghe (Convex Optimization) – Ch. 2* · **2.3.1 Intersection** (`p. 51`) — *Takes geometric intersection S1 intersect S2.* | Problem Set: **Chapter 2 Exercises** (`pp. 75–81, 39 questions`)
  * *Deisenroth et al. (MML) – Ch. 3* · **3.5.1 Orthonormal Vectors & Orthonormal Bases** (`p. 84`) — *Represents S2 with an orthonormal basis so ||x||^2 = c1^2 + c2^2 <= 16, a radius-4 disk of area 16pi.* | Problem Set: **Chapter 3 Exercises** (`pp. 102–103, 10 questions`)

### 9. GATE DA 2026 – Q.52 *(Gilbert Strang (Linear Algebra) – Ch. 3)*
*Determine symmetry, trace, idempotence, and projection properties of centering matrix M = I_n - (1/n) 1 1^T.*

* **Concepts & Problem Sets:**
  * **3.6.4 Matrices of Rank One** (`p. 200`) — *Decomposes (1/n) 1 1^T as a symmetric rank-1 projection matrix onto span(1).* | Problem Set: **Problem Set 3.6** (`pp. 201–205, 32 questions`)
* **Dependencies & Pages:**
  * *Gilbert Strang (Linear Algebra) – Ch. 2* · **2.7.1 The Transpose of a Matrix** (`p. 118`) — *Uses transpose symmetry ((1 1^T)^T = 1 1^T => M^T = M).* | Problem Set: **Problem Set 2.7** (`pp. 126–130, 40 questions`)
  * *Deisenroth et al. (MML) – Ch. 3* · **3.6.1 Orthogonal Complement Subspaces** (`p. 85`) — *Identifies M as orthogonal complement projection onto span(1)^perp.* | Problem Set: **Chapter 3 Exercises** (`pp. 102–103, 10 questions`)
  * *Deisenroth et al. (MML) – Ch. 3* · **3.8.2 Projection onto General Subspaces** (`pp. 91–94`) — *Proves M^2 = M (so M is a projection matrix, while Trace(M) = n - 1 != n and M^2 != I_n).* | Problem Set: **Chapter 3 Exercises** (`pp. 102–103, 10 questions`)

### 10. GATE DA 2026 – Q.65 *(Gilbert Strang (Linear Algebra) – Ch. 3)*
*Find max_{x^T x = 1} x^T A x for the centering projection matrix A = I_n - (1/n) 1 1^T.*

* **Concepts & Problem Sets:**
  * **3.6.4 Matrices of Rank One** (`p. 200`) — *Uses rank-1 structure (1/n) 1 1^T inside A = I_n - (1/n) 1 1^T.* | Problem Set: **Problem Set 3.6** (`pp. 201–205, 32 questions`)
* **Dependencies & Pages:**
  * *Gilbert Strang (Linear Algebra) – Ch. 1* · **1.2.1 Dot Products** (`p. 22`) — *Computes x^T A x = x^T x - (1/n)(1^T x)^2 via dot products.* | Problem Set: **Problem Set 1.2** (`pp. 30–32, 32 questions`)
  * *Deisenroth et al. (MML) – Ch. 3* · **3.4.1 Angles, Orthogonality & Orthogonal Matrices** (`pp. 82–83`) — *Chooses a unit vector x perpendicular to 1 (1^T x = 0) so max x^T A x = 1.* | Problem Set: **Chapter 3 Exercises** (`pp. 102–103, 10 questions`)

### 11. GATE DA 2025 – Q.34 *(Gilbert Strang (Linear Algebra) – Ch. 4)*
*Compute the least-squares optimal slope w in y = wx for the three 2D points {(-1,1), (2,-5), (3,5)}.*

* **Concepts & Problem Sets:**
  * **4.2.1 Projection Onto a Line** (`pp. 217–219`) — *Computes 1D orthogonal projection of y onto x: w = (x^T y) / (x^T x).* | Problem Set: **Problem Set 4.2** (`pp. 225–228, 34 questions`)
  * **4.3.1 Minimizing the Error** (`pp. 229–230`) — *Minimizes squared residual error ||Xw - y||^2.* | Problem Set: **Problem Set 4.3** (`pp. 237–240, 29 questions`)
  * **4.3.3 Fitting a Straight Line** (`pp. 232–233`) — *Derives normal equation X^T X w = X^T y for line-through-origin fitting.* | Problem Set: **Problem Set 4.3** (`pp. 237–240, 29 questions`)
* **Dependencies & Pages:**
  * *Christopher Bishop (PRML) – Ch. 3* · **3.1.1 Maximum likelihood and least squares** (`pp. 158–160`) — *Formulates least-squares objective.* | Problem Set: **Chapter 3 Exercises** (`pp. 191–195, 24 questions`)

### 12. GATE DA 2025 – Q.38 *(Gilbert Strang (Linear Algebra) – Ch. 4)*
*Analyze invertibility, singular values, determinant, and positive definiteness of Gram matrix A_ij = x_i^T x_j for linearly independent vectors.*

* **Concepts & Problem Sets:**
  * **4.3.1 Minimizing the Error** (`pp. 229–230`) — *Identifies Gram matrix A = X^T X of linearly independent columns as symmetric invertible.* | Problem Set: **Problem Set 4.3** (`pp. 237–240, 29 questions`)
* **Dependencies & Pages:**
  * *Deisenroth et al. (MML) – Ch. 4* · **4.1.1 Determinants, Laplace Expansion & Matrix Trace** (`pp. 105–110`) — *Verifies nonzero determinant of invertible X^T X.* | Problem Set: **Chapter 4 Exercises** (`pp. 143–144, 12 questions`)
  * *Deisenroth et al. (MML) – Ch. 4* · **4.5.3 Eigenvalue Decomposition vs. Singular Value Decomposition** (`pp. 132–134`) — *Shows positive singular values (all non-zero).* | Problem Set: **Chapter 4 Exercises** (`pp. 143–144, 12 questions`)

### 13. GATE DA 2026 – Q.11 *(Gilbert Strang (Linear Algebra) – Ch. 4)*
*Determine the angle between the 1st and 10th principal components produced by PCA.*

* **Concepts & Problem Sets:**
  * **4.4.1 Orthogonal Vectors and Orthogonal Matrices Q** (`pp. 241–242`) — *Uses 90-degree perpendicularity q_1^T q_{10} = 0 of orthonormal principal component vectors.* | Problem Set: **Problem Set 4.4** (`pp. 250–254, 37 questions`)
* **Dependencies & Pages:**
  * *Han & Kamber (Data Mining) – Ch. 3* · **3.4.3 Principal Components Analysis** (`pp. 124–125`) — *Establishes PCA yields mutually orthogonal unit components.* | Problem Set: **3.7 Exercises** (`pp. 143–145, 14 questions`)

### 14. GATE DA 2025 – Q.37 *(Gilbert Strang (Linear Algebra) – Ch. 5)*
*Analyze invertibility, determinant, trace, and rank(A) = rank(A^2) for matrices satisfying A^3 = A.*

* **Concepts & Problem Sets:**
  * **5.1.1 Rules 1–3 for Determinants** (`p. 255`) — *Uses det(I) = 1 != 0 to disprove 'Determinant of A is 0' for A^3 = A (counterexample A = I).* | Problem Set: **Problem Set 5.1** (`pp. 262–265, 34 questions`)
* **Dependencies & Pages:**
  * *Gilbert Strang (Linear Algebra) – Ch. 3* · **3.3.2 The Pivot Columns and Special Solutions** (`p. 157`) — *Proves rank(A) = rank(A^2) from A^3 = A.* | Problem Set: **Problem Set 3.3** (`pp. 162–165, 28 questions`)

### 15. GATE DA 2024 – Q.13 *(Gilbert Strang (Linear Algebra) – Ch. 6)*
*Classify the eigenvalues of the 2x2 real matrix M = [[2, -1], [3, 1]] (complex conjugate pairs).*

* **Concepts & Problem Sets:**
  * **6.1.2 The Equation for the Eigenvalues** (`pp. 297–298`) — *Solves characteristic polynomial det(M - lambda I) = lambda^2 - 3 lambda + 5 = 0.* | Problem Set: **Problem Set 6.1** (`pp. 304–308, 37 questions`)
  * **6.1.4 Imaginary Eigenvalues** (`p. 300`) — *Identifies negative discriminant (9 - 20 < 0) yielding complex conjugate eigenvalues (3 +- i sqrt(11))/2.* | Problem Set: **Problem Set 6.1** (`pp. 304–308, 37 questions`)
* **Dependencies & Pages:** *None — self-contained in Gilbert Strang (Linear Algebra) – Ch. 6.*


---

## 6. Machine Learning
*(First 15 of 58 unique GATE DA questions covered across Chapters 1–9)*

### 1. GATE DA 2024 – Q.58 *(Christopher Bishop (PRML) – Ch. 1)*
*Compute posterior P(T | S) via Bayes' theorem given P(T^c) = 0.6, P(S | T) = 0.3, and P(S | T^c) = 0.6.*

* **Concepts & Problem Sets:**
  * **1.2.3 Bayesian probabilities** (`pp. 39–41`) — *Applies sum rule and Bayes' theorem to invert conditional probabilities P(S|T) and P(S|T^c) into P(T|S).* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)
* **Dependencies & Pages:**
  * *John A. Rice (Math Stats) – Ch. 1* · **1.5.2 Law of Total Probability & Bayes' Rule** (`pp. 35–39`) — *Computes Law of Total Probability denominator P(S).* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)

### 2. GATE DA 2024 – Q.62 *(Christopher Bishop (PRML) – Ch. 1)*
*Compute InformationGain(C, Pitch) wrt Winner (Target) from the 10-match cricket dataset in Table C.*

* **Concepts & Problem Sets:**
  * **1.6 Information Theory** (`pp. 66–75`) — *Defines Shannon discrete entropy H(x) = -sum p(x) log2 p(x).* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)
  * **1.6.1 Relative entropy and mutual information** (`pp. 73–75`) — *Uses conditional entropy and mutual information H(Target) - H(Target | Pitch) = InformationGain(C, Pitch).* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)
* **Dependencies & Pages:**
  * *(General Math/CS Dependency)* Base-2 logarithm arithmetic (and in Wave 3, Mitchell Ch. 3.4.1 explicitly frames this calculation for ID3 decision trees).

### 3. GATE DA 2024 – Q.65 *(Christopher Bishop (PRML) – Ch. 1)*
*Compute Cov(X, Y) for two fair coin toss indicators X (both heads) and Y (at least one head).*

* **Concepts & Problem Sets:**
  * **1.2.2 Expectations and covariances** (`pp. 37–38`) — *Applies expectation E[X], E[Y], E[XY], and covariance formula cov[X, Y] = E[XY] - E[X]E[Y].* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)
* **Dependencies & Pages:**
  * *John A. Rice (Math Stats) – Ch. 1* · **1.3.1 Axioms of Probability Measures** (`p. 21`) — *Assigns probabilities 1/4, 3/4 over the 4 fair-coin outcomes.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)

### 4. GATE DA 2025 – Q.10 *(Christopher Bishop (PRML) – Ch. 1)*
*Compute average earnings 1000(X - 0.2) from the 100-shift patient-count frequency bar chart.*

* **Concepts & Problem Sets:**
  * **1.2.2 Expectations and covariances** (`pp. 37–38`) — *Computes expectation of a discrete empirical distribution E[X] = sum p_k x_k and affine transform E[1000(X - 0.2)].* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)
* **Dependencies & Pages:**
  * *(General Math/CS Dependency)* Histogram frequency counts (20, 40, 30, 10 over 100 shifts).

### 5. GATE DA 2025 – Q.20 *(Christopher Bishop (PRML) – Ch. 1)*
*Solve for constants a, b in X = aZ + b (Z ~ N(0,1)) using E[X] = 1, Cov(X, Z) = -2, and Var(X) = 4.*

* **Concepts & Problem Sets:**
  * **1.2.2 Expectations and covariances** (`pp. 37–38`) — *Uses linearity of expectation, var[aZ + b] = a^2 var[Z], and cov[aZ + b, Z] = a var[Z] to determine a = -2, b = 1.* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)
  * **1.2.4 The Gaussian distribution** (`pp. 42–45`) — *Uses mean 0 and variance 1 of the standard normal Z ~ N(0, 1).* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)
* **Dependencies & Pages:** *None — self-contained in Christopher Bishop (PRML) – Ch. 1.*

### 6. GATE DA 2025 – Q.31 *(Christopher Bishop (PRML) – Ch. 1)*
*Compute posterior P(Box-2 | White ball) across three urns using Bayes' formula.*

* **Concepts & Problem Sets:**
  * **1.2.3 Bayesian probabilities** (`pp. 39–41`) — *Applies Bayes' rule across three prior box probabilities and white-ball likelihoods to compute P(Box-2 | White).* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)
* **Dependencies & Pages:**
  * *John A. Rice (Math Stats) – Ch. 1* · **1.5.2 Law of Total Probability & Bayes' Rule** (`pp. 35–39`) — *Applies Law of Total Probability over partition Box 1–3.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)

### 7. GATE DA 2025 – Q.35 *(Christopher Bishop (PRML) – Ch. 1)*
*Calculate the misclassification probability of a 2-class Bayes classifier given class priors and discrete likelihoods at x.*

* **Concepts & Problem Sets:**
  * **1.2.3 Bayesian probabilities** (`pp. 39–41`) — *Computes unnormalized posterior scores P(y_i) P(x | y_i) via Bayes' rule.* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)
  * **1.5.1 Minimizing the misclassification rate** (`pp. 57–58`) — *Minimizes misclassification rate by assigning x to the larger posterior class and computing P(error) as the minor posterior term.* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)
* **Dependencies & Pages:**
  * *John A. Rice (Math Stats) – Ch. 1* · **1.5.2 Law of Total Probability & Bayes' Rule** (`pp. 35–39`) — *Normalizes posterior probability by marginal P(x).* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)

### 8. GATE DA 2026 – Q.12 *(Christopher Bishop (PRML) – Ch. 1)*
*Compute the number of validation splits created by Leave-One-Out Cross-Validation (LOOCV) on 900 training points (from 1000 total).*

* **Concepts & Problem Sets:**
  * **1.3.1 Validation Sets & Cross-Validation** (`p. 50`) — *Explicitly defines S-fold cross-validation and the extreme case S = N known as Leave-One-Out Cross-Validation (yielding 900 splits on the 900 training samples).* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)
* **Dependencies & Pages:** *None — self-contained in Christopher Bishop (PRML) – Ch. 1.*

### 9. GATE DA 2026 – Q.57 *(Christopher Bishop (PRML) – Ch. 1)*
*Compute posterior disease probability P(D | +) via Bayes' rule given prevalence 0.30, sensitivity 0.80, and false-positive rate 0.10.*

* **Concepts & Problem Sets:**
  * **1.2.3 Bayesian probabilities** (`pp. 39–41`) — *Uses Bayes' theorem to compute clinical posterior P(D | +) from prior prevalence 0.30, true-positive 0.80, and false-positive 0.10.* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)
* **Dependencies & Pages:**
  * *John A. Rice (Math Stats) – Ch. 1* · **1.5.2 Law of Total Probability & Bayes' Rule** (`pp. 35–39`) — *Applies Law of Total Probability for P(+).* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)

### 10. GATE DA 2024 – Q.34 *(Christopher Bishop (PRML) – Ch. 2)*
*Find the updated sample mean of 50 points with mean 40 after adding one new data point of value 142.*

* **Concepts & Problem Sets:**
  * **2.3.5 Sequential estimation** (`pp. 112–114`) — *Applies incremental sequential sample-mean update (or cumulative sum re-averaging) when the 51st observation (142) arrives.* | Problem Set: **Chapter 2 Exercises** (`pp. 145–154, 61 questions`)
* **Dependencies & Pages:**
  * *Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2* · **2.3.1 Sample mean, sample median, and sample mode** (`pp. 34–38`) — *Defines arithmetic sample mean.* | Problem Set: **Chapter 2 Problems** (`pp. 67–76, 40 questions`)

### 11. GATE DA 2024 – Q.47 *(Deisenroth et al. (MML) – Ch. 2)*
*Select which parametrized/equation-defined subsets of R^3 form vector subspaces.*

* **Concepts & Problem Sets:**
  * **2.4.3 Vector Subspaces** (`p. 45`) — *Applies vector subspace axioms (zero vector inclusion, closure under linear combinations).* | Problem Set: **Chapter 2 Exercises** (`pp. 70–75, 20 questions`)
  * **2.8.1 Affine Subspaces** (`p. 67`) — *Distinguishes linear subspaces (homogeneous equations passing through origin) from affine offsets (5x1 + 2x3 + 4 = 0).* | Problem Set: **Chapter 2 Exercises** (`pp. 70–75, 20 questions`)
* **Dependencies & Pages:**
  * *Boyd & Vandenberghe (Convex Optimization) – Ch. 2* · **2.1.2 Affine sets** (`pp. 36–37`) — *Identifies affine sets vs. subspaces passing through 0.* | Problem Set: **Chapter 2 Exercises** (`pp. 75–81, 39 questions`)

### 12. GATE DA 2024 – Q.48 *(Deisenroth et al. (MML) – Ch. 2)*
*Evaluate existence of matrices M in R^{m x n} and vectors p, q admitting unique, infinite, or no solutions to Mx = p and Mx = q.*

* **Concepts & Problem Sets:**
  * **2.3.1 Particular and General Solution** (`p. 33`) — *Relates particular and general solutions across rectangular systems Mx = p and Mx = q.* | Problem Set: **Chapter 2 Exercises** (`pp. 70–75, 20 questions`)
  * **2.6.2 Rank** (`p. 53`) — *Uses rank bounds (r <= min(m, n)) to test when unique vs. infinite vs. inconsistent systems can coexist.* | Problem Set: **Chapter 2 Exercises** (`pp. 70–75, 20 questions`)
  * **2.7.3 Image and Kernel** (`pp. 64–66`) — *Uses Image and Kernel dimensions: uniqueness for Mx = p implies ker(M) = {0}, ruling out infinite solutions for Mx = q.* | Problem Set: **Chapter 2 Exercises** (`pp. 70–75, 20 questions`)
* **Dependencies & Pages:**
  * *Gilbert Strang (Linear Algebra) – Ch. 2* · **2.2.2 Breakdown of Elimination** (`pp. 57–58`) — *Analyzes row reduction pivot counts.* | Problem Set: **Problem Set 2.2** (`pp. 62–66, 32 questions`)

### 13. GATE DA 2024 – Q.63 *(Christopher Bishop (PRML) – Ch. 2)*
*Find the smallest odd k for which a k-NN classifier (Euclidean distance) assigns label square to the query point (1, 1).*

* **Concepts & Problem Sets:**
  * **2.5.2 Nearest-neighbour methods** (`pp. 142–144`) — *Applies k-nearest-neighbour classification voting around (1, 1) to find the minimum odd k assigning label square.* | Problem Set: **Chapter 2 Exercises** (`pp. 145–154, 61 questions`)
* **Dependencies & Pages:**
  * *Han & Kamber (Data Mining) – Ch. 2* · **2.4.4 Dissimilarity of Numeric Data: Minkowski Distance** (`pp. 94–96`) — *Computes Euclidean distance between 2D points.* | Problem Set: **2.6 Exercises** (`pp. 101–103, 8 questions`)

### 14. GATE DA 2025 – Q.54 *(Christopher Bishop (PRML) – Ch. 2)*
*Evaluate expectation E[p_hat] and variance trend of the sample proportion p_hat = (1/n) sum X_i for i.i.d. Bernoulli(p).*

* **Concepts & Problem Sets:**
  * **2.1 Binary Variables** (`pp. 86–91`) — *Defines Bernoulli(mu) mean E[x]=mu, variance var[x]=mu(1-mu), and uses Exercise 1.10 to compute mean p and decreasing variance p(1-p)/n of sample proportion.* | Problem Set: **Chapter 2 Exercises** (`pp. 145–154, 61 questions`)
* **Dependencies & Pages:**
  * *Christopher Bishop (PRML) – Ch. 1* · **1.2.2 Expectations and covariances** (`pp. 37–38`) — *Uses linearity of expectation and quadratic variance scaling var[X/n] = var[X]/n^2.* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)

### 15. GATE DA 2025 – Q.61 *(Christopher Bishop (PRML) – Ch. 2)*
*Find E[S_100], the expected number of black balls drawn in 100 independent draws with replacement from 5 white and 10 black balls.*

* **Concepts & Problem Sets:**
  * **2.1 Binary Variables** (`pp. 86–91`) — *Derives Binomial distribution Bin(m | N, mu) with mean E[m] = N*mu for N = 100 independent draws with mu = 10/15.* | Problem Set: **Chapter 2 Exercises** (`pp. 145–154, 61 questions`)
* **Dependencies & Pages:**
  * *John A. Rice (Math Stats) – Ch. 2* · **2.1.2 The Binomial Distribution** (`pp. 55–56`) — *Models i.i.d. sampling with replacement as Binomial(100, 2/3).* | Problem Set: **2.5 Problems** (`pp. 81–87, 72 questions`)


---

## 7. Probability & Statistics
*(First 15 of 42 unique GATE DA questions covered across Chapters 1–9)*

### 1. GATE DA 2024 – Q.3 *(Sheldon Ross (First Course in Probability) – Ch. 1 · Also at Ch.1: John A. Rice (Math Stats) Ch.1)*
*Count 4-digit positive integers divisible by 3 using distinct digits from {1, 3, 4, 6, 7}.*

* **Concepts & Problem Sets:**
  * **1.2.2 Generalized Basic Principle of Counting** (`pp. 18–19`) — *Applies generalized counting principle across digit positions without repetition.* | Problem Set: **Chapter 1 Problems** (`pp. 31–34, 33 questions`); **Chapter 1 Theoretical Exercises** (`pp. 35–37, 19 questions`); **Chapter 1 Self-Test Problems and Exercises** (`pp. 38–39, 21 questions`)
  * **1.3.1 Distinct Objects and Factorial Permutations** (`p. 20`) — *Computes 4! permutations for each valid 4-digit subset whose digit sum is divisible by 3.* | Problem Set: **Chapter 1 Problems** (`pp. 31–34, 33 questions`); **Chapter 1 Theoretical Exercises** (`pp. 35–37, 19 questions`); **Chapter 1 Self-Test Problems and Exercises** (`pp. 38–39, 21 questions`)
* **Dependencies & Pages:**
  * *Dinesh Khattar (Quant) – Ch. 1* · **1.2.4 Tests of Divisibility (by 2, 3, 4, 5, 6, 8, 9, 10, 11)** (`p. 24`) — *Filters valid 4-digit subsets using the divisibility-by-3 rule.* | Problem Set: **1.4 Exercises, Answer Keys & Explanatory Answers** (`pp. 26–47`); **Exercise-1** (`pp. 26–29, 73 questions`); **Exercise-2 (Based on Memory)** (`pp. 29–36, 94 questions`)

### 2. GATE DA 2024 – Q.7 *(Sheldon Ross (First Course in Probability) – Ch. 1 · Also at Ch.1: John A. Rice (Math Stats) Ch.1)*
*Find the probability of having 2 girls and 1 boy in a 3-child family with equal 1/2 birth probability.*

* **Concepts & Problem Sets:**
  * **1.4.1 Binomial Coefficients and Pascal's Identity** (`pp. 22–23`) — *Counts C(3, 2) = 3 arrangements of 2 girls and 1 boy among 2^3 = 8 child sequences.* | Problem Set: **Chapter 1 Problems** (`pp. 31–34, 33 questions`); **Chapter 1 Theoretical Exercises** (`pp. 35–37, 19 questions`); **Chapter 1 Self-Test Problems and Exercises** (`pp. 38–39, 21 questions`)
* **Dependencies & Pages:**
  * *John A. Rice (Math Stats) – Ch. 1* · **1.3.1 Axioms of Probability Measures** (`p. 21`) — *Supplies equal-likelihood probability measure over sample space outcomes.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
  * *(General Math/CS Dependency)* Combinatorics alone counts numerator/denominator; probability axioms appear in Ross Ch. 2 (and Rice Ch. 1 in Wave 1).

### 3. GATE DA 2024 – Q.12 *(John A. Rice (Math Stats) – Ch. 1)*
*Compute P(T ∩ S) when tossing three fair coins, where T = (>=2 heads) and S = (>=2 tails).*

* **Concepts & Problem Sets:**
  * **1.2.1 Sample Space and Events** (`p. 19`) — *Defines sample space of three fair coin flips.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
  * **1.2.2 Set Operations (Union, Intersection, Complement)** (`p. 20`) — *Recognizes T (>=2H) and S (>=2T) are disjoint (empty intersection).* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
  * **1.3.1 Axioms of Probability Measures** (`p. 21`) — *Applies probability measure axioms.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
  * **1.3.2 Elementary Probability Properties (Properties A–D)** (`pp. 21–22`) — *Yields P(empty) = 0.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
* **Dependencies & Pages:** *None — self-contained in John A. Rice (Math Stats) – Ch. 1.*

### 4. GATE DA 2024 – Q.58 *(John A. Rice (Math Stats) – Ch. 1)*
*Compute posterior P(T | S) via Bayes' theorem given P(T^c) = 0.6, P(S | T) = 0.3, and P(S | T^c) = 0.6.*

* **Concepts & Problem Sets:**
  * **1.3.2 Elementary Probability Properties (Properties A–D)** (`pp. 21–22`) — *Computes complement P(T) = 1 - 0.6 = 0.4.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
  * **1.5.2 Law of Total Probability & Bayes' Rule** (`pp. 35–39`) — *Computes P(T | S) via Law of Total Probability and Bayes' Rule.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
* **Dependencies & Pages:** *None — self-contained in John A. Rice (Math Stats) – Ch. 1.*

### 5. GATE DA 2024 – Q.65 *(John A. Rice (Math Stats) – Ch. 1)*
*Compute Cov(X, Y) for two fair coin toss indicators X (both heads) and Y (at least one head).*

* **Concepts & Problem Sets:**
  * **1.2.1 Sample Space and Events** (`p. 19`) — *Lists the 4 equally likely outcomes {HH, HT, TH, TT}.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
  * **1.3.1 Axioms of Probability Measures** (`p. 21`) — *Assigns probabilities P(X=1) = 1/4, P(Y=1) = 3/4, P(XY=1) = 1/4.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
* **Dependencies & Pages:**
  * *Christopher Bishop (PRML) – Ch. 1* · **1.2.2 Expectations and covariances** (`pp. 37–38`) — *Applies Cov(X, Y) = E[XY] - E[X]E[Y].* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)

### 6. GATE DA 2025 – Q.4 *(John A. Rice (Math Stats) – Ch. 1)*
*Determine overlapping set-region values P, Q, R inside a Venn diagram of rectangle (1), triangle (2), and ellipse (3).*

* **Concepts & Problem Sets:**
  * **1.2.2 Set Operations (Union, Intersection, Complement)** (`p. 20`) — *Applies set intersection rules across overlapping Venn shapes.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
* **Dependencies & Pages:**
  * *Sheldon Ross (First Course in Probability) – Ch. 1* · **1.1.1 Counting Theory and Combinatorial Analysis** (`p. 17`) — *Provides basic counting.* | Problem Set: **Chapter 1 Problems** (`pp. 31–34, 33 questions`); **Chapter 1 Theoretical Exercises** (`pp. 35–37, 19 questions`); **Chapter 1 Self-Test Problems and Exercises** (`pp. 38–39, 21 questions`)
  * *(General Math/CS Dependency)* Elementary Venn geometry (Wave 2 Rosen Ch. 2.2.1 formalizes set algebra).

### 7. GATE DA 2025 – Q.31 *(John A. Rice (Math Stats) – Ch. 1)*
*Compute posterior P(Box-2 | White ball) across three urns using Bayes' formula.*

* **Concepts & Problem Sets:**
  * **1.5.2 Law of Total Probability & Bayes' Rule** (`pp. 35–39`) — *Applies Law of Total Probability and Bayes' Rule over the three urns.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
* **Dependencies & Pages:** *None — self-contained in John A. Rice (Math Stats) – Ch. 1.*

### 8. GATE DA 2025 – Q.35 *(John A. Rice (Math Stats) – Ch. 1)*
*Calculate the misclassification probability of a 2-class Bayes classifier given class priors and discrete likelihoods at x.*

* **Concepts & Problem Sets:**
  * **1.5.2 Law of Total Probability & Bayes' Rule** (`pp. 35–39`) — *Applies Bayes' Rule to evaluate posterior class probabilities.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
* **Dependencies & Pages:**
  * *Christopher Bishop (PRML) – Ch. 1* · **1.5.1 Minimizing the misclassification rate** (`pp. 57–58`) — *Assigns class minimizing Bayes misclassification error.* | Problem Set: **Chapter 1 Exercises** (`pp. 76–84, 41 questions`)

### 9. GATE DA 2025 – Q.45 *(John A. Rice (Math Stats) – Ch. 1)*
*Compute P(at least one 1) when 100 fair 6-sided dice are rolled independently.*

* **Concepts & Problem Sets:**
  * **1.3.2 Elementary Probability Properties (Properties A–D)** (`pp. 21–22`) — *Uses complement rule 1 - P(no 1s).* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
  * **1.6.1 Independent Events** (`p. 40`) — *Multiplies 100 independent dice-roll probabilities (5/6)^100.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
* **Dependencies & Pages:** *None — self-contained in John A. Rice (Math Stats) – Ch. 1.*

### 10. GATE DA 2026 – Q.19 *(Sheldon Ross (First Course in Probability) – Ch. 1 · Also at Ch.1: John A. Rice (Math Stats) Ch.1)*
*Find the probability that the product of elements in a random non-empty subset M of {1, 2, ..., 2026} is even.*

* **Concepts & Problem Sets:**
  * **1.4.2 The Binomial Theorem** (`pp. 23–24`) — *Uses subset-sum / Binomial Theorem identity sum C(n, k) = 2^n to count 2^2026 - 1 non-empty subsets and 2^1013 - 1 odd-only subsets.* | Problem Set: **Chapter 1 Problems** (`pp. 31–34, 33 questions`); **Chapter 1 Theoretical Exercises** (`pp. 35–37, 19 questions`); **Chapter 1 Self-Test Problems and Exercises** (`pp. 38–39, 21 questions`)
* **Dependencies & Pages:**
  * *Dinesh Khattar (Quant) – Ch. 1* · **1.1.4 Even, Odd, Prime, and Composite Numbers** (`p. 21`) — *Determines integer product parity (even iff at least one even factor).* | Problem Set: **1.4 Exercises, Answer Keys & Explanatory Answers** (`pp. 26–47`); **Exercise-1** (`pp. 26–29, 73 questions`); **Exercise-2 (Based on Memory)** (`pp. 29–36, 94 questions`)
  * *John A. Rice (Math Stats) – Ch. 1* · **1.3.2 Elementary Probability Properties (Properties A–D)** (`pp. 21–22`) — *Applies complement rule 1 - P(all odd).* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)

### 11. GATE DA 2026 – Q.20 *(Sheldon Ross (First Course in Probability) – Ch. 1 · Also at Ch.1: John A. Rice (Math Stats) Ch.1)*
*Find the probability that a uniform non-negative integer solution to n1+n2+n3+n4=20 has all n_i > 0.*

* **Concepts & Problem Sets:**
  * **1.6.1 Positive Integer Solutions (Proposition 6.1)** (`p. 27`) — *Applies Proposition 6.1 (Stars-and-Bars) to count positive integer solutions to n1+n2+n3+n4=20: C(19, 3).* | Problem Set: **Chapter 1 Problems** (`pp. 31–34, 33 questions`); **Chapter 1 Theoretical Exercises** (`pp. 35–37, 19 questions`); **Chapter 1 Self-Test Problems and Exercises** (`pp. 38–39, 21 questions`)
  * **1.6.2 Nonnegative Integer Solutions (Proposition 6.2 & Stars-and-Bars)** (`pp. 28–29`) — *Applies Proposition 6.2 to count non-negative integer solutions: C(23, 3).* | Problem Set: **Chapter 1 Problems** (`pp. 31–34, 33 questions`); **Chapter 1 Theoretical Exercises** (`pp. 35–37, 19 questions`); **Chapter 1 Self-Test Problems and Exercises** (`pp. 38–39, 21 questions`)
* **Dependencies & Pages:**
  * *John A. Rice (Math Stats) – Ch. 1* · **1.3.1 Axioms of Probability Measures** (`p. 21`) — *Computes equally likely probability ratio C(19,3) / C(23,3).* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)

### 12. GATE DA 2026 – Q.57 *(John A. Rice (Math Stats) – Ch. 1)*
*Compute posterior disease probability P(D | +) via Bayes' rule given prevalence 0.30, sensitivity 0.80, and false-positive rate 0.10.*

* **Concepts & Problem Sets:**
  * **1.5.2 Law of Total Probability & Bayes' Rule** (`pp. 35–39`) — *Computes disease posterior P(D | +) via Law of Total Probability and Bayes' Rule.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
* **Dependencies & Pages:** *None — self-contained in John A. Rice (Math Stats) – Ch. 1.*

### 13. GATE DA 2026 – Q.64 *(John A. Rice (Math Stats) – Ch. 1)*
*Find the probability that row-2 sum = 3 and col-3 sum = 3 in a 5x5 i.i.d. Bernoulli(0.5) binary matrix.*

* **Concepts & Problem Sets:**
  * **1.4.2 Permutations and Combinations** (`pp. 26–32`) — *Counts C(4, k) combinations for row/col binary entries.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
  * **1.5.2 Law of Total Probability & Bayes' Rule** (`pp. 35–39`) — *Conditions on A_{2,3} via Law of Total Probability.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
  * **1.6.1 Independent Events** (`p. 40`) — *Applies conditional independence between row 2 and column 3 entries given A_{2,3}.* | Problem Set: **1.8 Problems** (`pp. 43–51, 80 questions`)
* **Dependencies & Pages:** *None — self-contained in John A. Rice (Math Stats) – Ch. 1.*

### 14. GATE DA 2024 – Q.34 *(Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)*
*Find the updated sample mean of 50 points with mean 40 after adding one new data point of value 142.*

* **Concepts & Problem Sets:**
  * **2.3.1 Sample mean, sample median, and sample mode** (`pp. 34–38`) — *Computes updated sample mean (50*40 + 142) / 51 = 42 from sample mean definition.* | Problem Set: **Chapter 2 Problems** (`pp. 67–76, 40 questions`)
* **Dependencies & Pages:** *None — self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2.*

### 15. GATE DA 2025 – Q.10 *(Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2)*
*Compute average earnings 1000(X - 0.2) from the 100-shift patient-count frequency bar chart.*

* **Concepts & Problem Sets:**
  * **2.2.1 Frequency tables and graphs** (`pp. 27–28`) — *Extracts grouped frequencies (20, 40, 30, 10) from the patient bar graph.* | Problem Set: **Chapter 2 Problems** (`pp. 67–76, 40 questions`)
  * **2.3.1 Sample mean, sample median, and sample mode** (`pp. 34–38`) — *Computes sample average earnings 1000(x_bar - 0.2).* | Problem Set: **Chapter 2 Problems** (`pp. 67–76, 40 questions`)
* **Dependencies & Pages:** *None — self-contained in Sheldon M. Ross (Prob & Stats for Engineers) – Ch. 2.*


---

## 8. Programming, Data Structures & Algorithms
*(First 15 of 28 unique GATE DA questions covered across Chapters 1–9)*

### 1. GATE DA 2025 – Q.23 *(Goodrich et al. (DSA in Python) – Ch. 1)*
*Select the Python list method that mutates A=[1,2,3] using B=[4,5,6] to yield A=[1,2,3,4,5,6].*

* **Concepts & Problem Sets:**
  * **1.2.3 Python’s Built-In Classes** (`pp. 29–33`) — *Distinguishes Python list mutation methods: A.extend(B) appends each element of B into A rather than appending B as a nested sublist.* | Problem Set: **1.12 Exercises** (`pp. 73–77, 36 questions`)
* **Dependencies & Pages:** *None — self-contained in Goodrich et al. (DSA in Python) – Ch. 1.*

### 2. GATE DA 2025 – Q.47 *(Goodrich et al. (DSA in Python) – Ch. 1)*
*Trace a Python while loop applying set difference (-) and union (|) operators on sets A, B, C.*

* **Concepts & Problem Sets:**
  * **1.2.3 Python’s Built-In Classes** (`pp. 29–33`) — *Uses Python set literals and membership testing ('in').* | Problem Set: **1.12 Exercises** (`pp. 73–77, 36 questions`)
  * **1.3.1 Compound Expressions and Operator Precedence** (`p. 39`) — *Evaluates set difference (-) and set union (|) operators and tuple assignment.* | Problem Set: **1.12 Exercises** (`pp. 73–77, 36 questions`)
  * **1.4.1 Conditionals** (`pp. 40–41`) — *Traces nested if-conditionals inside the loop.* | Problem Set: **1.12 Exercises** (`pp. 73–77, 36 questions`)
  * **1.4.2 Loops** (`pp. 42–44`) — *Executes the while loop until termination.* | Problem Set: **1.12 Exercises** (`pp. 73–77, 36 questions`)
* **Dependencies & Pages:**
  * *(General Math/CS Dependency)* Basic set union/difference meaning (formalized mathematically in Rosen Ch. 2.2.1 at Wave 2).

### 3. GATE DA 2026 – Q.16 *(Goodrich et al. (DSA in Python) – Ch. 1)*
*Determine printed output of a Python function using a mutable default argument lst=[] across three calls.*

* **Concepts & Problem Sets:**
  * **1.2.3 Python’s Built-In Classes** (`pp. 29–33`) — *Understands mutable Python list object references.* | Problem Set: **1.12 Exercises** (`pp. 73–77, 36 questions`)
  * **1.5.1 Information Passing** (`pp. 46–49`) — *Identifies the Python mutable default-argument behavior: lst=[] is evaluated once at def time and shared across omitted-argument calls.* | Problem Set: **1.12 Exercises** (`pp. 73–77, 36 questions`)
* **Dependencies & Pages:** *None — self-contained in Goodrich et al. (DSA in Python) – Ch. 1.*

### 4. GATE DA 2026 – Q.50 *(Goodrich et al. (DSA in Python) – Ch. 1)*
*Trace Python nested closure functions outer() and inner(val) with separate list x instances across f1 and f2.*

* **Concepts & Problem Sets:**
  * **1.2.3 Python’s Built-In Classes** (`pp. 29–33`) — *Tracks mutable list aliasing per created closure instance.* | Problem Set: **1.12 Exercises** (`pp. 73–77, 36 questions`)
  * **1.5.1 Information Passing** (`pp. 46–49`) — *Distinguishes separate function calls f1 = outer() and f2 = outer() creating independent objects.* | Problem Set: **1.12 Exercises** (`pp. 73–77, 36 questions`)
  * **1.10.1 Name Resolution, LEGB Scopes & Namespaces** (`pp. 68–69`) — *Applies Python LEGB scope resolution: each returned closure inner captures its own enclosing list x.* | Problem Set: **1.12 Exercises** (`pp. 73–77, 36 questions`)
* **Dependencies & Pages:** *None — self-contained in Goodrich et al. (DSA in Python) – Ch. 1.*

### 5. GATE DA 2024 – Q.39 *(Cormen et al. (CLRS) – Ch. 2)*
*Trace an iterative array pseudocode loop computeS(X) on X = [6, 3, 5, 4, 10] to find the returned array.*

* **Concepts & Problem Sets:**
  * **2.1.1 Pseudocode conventions** (`pp. 41–43`) — *Traces 1-indexed array pseudocode conventions (for i <- 2 to length(X), if/end if) on X = [6, 3, 5, 4, 10].* | Problem Set: **Exercises 2.1** (`pp. 43–44, 4 questions`)
* **Dependencies & Pages:**
  * *Goodrich et al. (DSA in Python) – Ch. 1* · **1.4.2 Loops** (`pp. 42–44`) — *Supports sequential loop execution and array updates.* | Problem Set: **1.12 Exercises** (`pp. 73–77, 36 questions`)

### 6. GATE DA 2024 – Q.40 *(Cormen et al. (CLRS) – Ch. 2)*
*Find the recurrence F(n) = F(floor(n/2)) + 1 for worst-case comparisons of binary search on a sorted array of size n.*

* **Concepts & Problem Sets:**
  * **2.3.1 The divide-and-conquer approach** (`pp. 51–55`) — *Applies divide-and-conquer binary search reduction halving array length from n to floor(n/2).* | Problem Set: **Exercises 2.3** (`pp. 58–60, 7 questions`)
  * **2.3.2 Analyzing divide-and-conquer algorithms** (`pp. 55–56`) — *Formulates comparison recurrence F(n) = F(floor(n/2)) + 1 (reinforced by Exercise 2.3-5 Binary Search).* | Problem Set: **Exercises 2.3** (`pp. 58–60, 7 questions`)
* **Dependencies & Pages:**
  * *(General Math/CS Dependency)* Floor function arithmetic (Rosen Ch. 3.1.2 & CLRS Ch. 3.2.2 appear in Wave 3).

### 7. GATE DA 2024 – Q.45 *(Cormen et al. (CLRS) – Ch. 2)*
*Determine which of Bubble Sort, Insertion Sort, and Selection Sort finishes sorting [4, 3, 2, 1, 5] after two passes.*

* **Concepts & Problem Sets:**
  * **2.1 Insertion sort** (`pp. 37–44`) — *Traces outer-loop passes of Insertion Sort on [4, 3, 2, 1, 5].* | Problem Set: **Exercises 2.1** (`pp. 43–44, 4 questions`)
  * **2.2.1 Analysis of insertion sort** (`pp. 45–48`) — *Analyzes inner-loop element shifts/swaps in Selection Sort (Exercise 2.2-2) and Bubblesort (Problem 2-2).* | Problem Set: **Exercises 2.2** (`p. 50, 4 questions`)
* **Dependencies & Pages:** *None — self-contained in Cormen et al. (CLRS) – Ch. 2.*

### 8. GATE DA 2025 – Q.29 *(Cormen et al. (CLRS) – Ch. 2)*
*Find all possible values of x in [1,3,5,7,9,11,x,15,13] so Insertion Sort performs exactly two swaps.*

* **Concepts & Problem Sets:**
  * **2.1 Insertion sort** (`pp. 37–44`) — *Traces Insertion Sort shifts/swaps on [1,3,5,7,9,11,x,15,13] to force exactly 2 swaps (1 already for 13<15, so x must cause 1 swap -> x = 10).* | Problem Set: **Exercises 2.1** (`pp. 43–44, 4 questions`)
* **Dependencies & Pages:** *None — self-contained in Cormen et al. (CLRS) – Ch. 2.*

### 9. GATE DA 2026 – Q.31 *(Cormen et al. (CLRS) – Ch. 2)*
*Find the maximum comparisons performed by recursive 3-way binary search on 1000 distinct sorted integers when target is absent.*

* **Concepts & Problem Sets:**
  * **2.3.1 The divide-and-conquer approach** (`pp. 51–55`) — *Traces recursive divide-and-conquer binary search (Exercise 2.3-5) on 1000 distinct sorted integers.* | Problem Set: **Exercises 2.3** (`pp. 58–60, 7 questions`)
  * **2.3.2 Analyzing divide-and-conquer algorithms** (`pp. 55–56`) — *Tracks halving counts ceiling/floor down to base case 0 elements when y is absent (= 10 comparisons).* | Problem Set: **Exercises 2.3** (`pp. 58–60, 7 questions`)
* **Dependencies & Pages:**
  * *(General Math/CS Dependency)* Base-2 logarithm ceil/floor bounds (formalized in CLRS Ch. 3.2.2 & 3.2.6 at Wave 3).

### 10. GATE DA 2026 – Q.49 *(Cormen et al. (CLRS) – Ch. 2)*
*Compare comparison and swap counts N1 (Bubble Sort) and N2 (Insertion Sort) on nearly sorted array P = [1, 2, 3, 5, 4].*

* **Concepts & Problem Sets:**
  * **2.1 Insertion sort** (`pp. 37–44`) — *Traces Insertion Sort on P = [1, 2, 3, 5, 4] to count N2 = 4 comparisons and 1 swap.* | Problem Set: **Exercises 2.1** (`pp. 43–44, 4 questions`)
  * **2.2.1 Analysis of insertion sort** (`pp. 45–48`) — *Compares standard nested-loop Bubblesort (Problem 2-2: N1 = 10 comparisons) vs. Insertion Sort.* | Problem Set: **Exercises 2.2** (`p. 50, 4 questions`)
* **Dependencies & Pages:** *None — self-contained in Cormen et al. (CLRS) – Ch. 2.*

### 11. GATE DA 2025 – Q.12 *(Goodrich et al. (DSA in Python) – Ch. 3 · Also at Ch.3: Cormen et al. (CLRS) Ch.3)*
*Determine asymptotic flop count complexity for performing Gaussian elimination on an n x n upper triangular matrix.*

* **Concepts & Problem Sets:**
  * **3.3.1 The “Big-Oh” Notation** (`pp. 145–149`) — *Expresses operation count bounds using Big-Oh notation.* | Problem Set: **3.5 Exercises** (`pp. 163–169, 58 questions`)
  * **3.3.3 Examples of Algorithm Analysis** (`pp. 152–158`) — *Analyzes loop-count scaling O(n^2) for back-substitution vs. zero elimination swaps on an upper triangular matrix.* | Problem Set: **3.5 Exercises** (`pp. 163–169, 58 questions`)
* **Dependencies & Pages:**
  * *Gilbert Strang (Linear Algebra) – Ch. 2* · **2.6.2 The Cost of Elimination** (`pp. 109–111`) — *Identifies operations required on an upper triangular matrix.* | Problem Set: **Problem Set 2.6** (`pp. 113–117, 26 questions`)

### 12. GATE DA 2025 – Q.27 *(Goodrich et al. (DSA in Python) – Ch. 3 · Also at Ch.3: Cormen et al. (CLRS) Ch.3)*
*Identify data structures and orderings for which binary search achieves O(log n) worst-case time.*

* **Concepts & Problem Sets:**
  * **3.3.1 The “Big-Oh” Notation** (`pp. 145–149`) — *Identifies O(log n) worst-case running-time bound.* | Problem Set: **3.5 Exercises** (`pp. 163–169, 58 questions`)
  * **3.3.3 Examples of Algorithm Analysis** (`pp. 152–158`) — *Explains why logarithmic halving requires O(1) array random access plus sorted order (failing on unsorted inputs or linked lists).* | Problem Set: **3.5 Exercises** (`pp. 163–169, 58 questions`)
* **Dependencies & Pages:**
  * *Rosen & Grossman (Discrete Math) – Ch. 3* · **3.1.2 Searching Algorithms: Linear Search and Binary Search** (`pp. 99–101`) — *Specifies Binary Search algorithm preconditions.* | Problem Set: **Exercises 3.1 (Worked Odd-Numbered Solutions)** (`pp. 97–106, 33 questions`)
  * *Cormen et al. (CLRS) – Ch. 2* · **Exercises 2.3** (`pp. 58–60`) — *Establishes Theta(lg n) runtime for sorted arrays (Exercise 2.3-5).* | Problem Set: **Chapter 2 Problems** (`pp. 60–63, 4 questions`)

### 13. GATE DA 2026 – Q.4 *(Cormen et al. (CLRS) – Ch. 3)*
*Compare x = n^{log10(m)} and y = m^{log10(n)} for distinct positive real numbers m > n.*

* **Concepts & Problem Sets:**
  * **3.2.6 Logarithms** (`pp. 77–78`) — *Applies logarithmic change-of-base identity a^{log_b c} = c^{log_b a} to show n^{log10(m)} = m^{log10(n)} => x = y.* | Problem Set: **Exercises 3.2** (`p. 81, 8 questions`)
* **Dependencies & Pages:**
  * *Thomas' Calculus – Ch. 1* · **1.1.1 Functions; Domain and Range** (`pp. 20–21`) — *Verifies domain constraints m > n > 0.* | Problem Set: **Exercises 1.1** (`pp. 30–32, 76 questions`)

### 14. GATE DA 2024 – Q.38 *(Goodrich et al. (DSA in Python) – Ch. 4)*
*Trace a recursive Python tree-counting function count(child_dict, 0) over a dictionary adjacency representation.*

* **Concepts & Problem Sets:**
  * **4.1.4 File Systems** (`pp. 179–182`) — *Models tree-like recursive dictionary traversal count(child_dict, i) summing 1 + recursive counts of children (leaf returns 1).* | Problem Set: **4.7 Exercises** (`pp. 202–204, 27 questions`)
* **Dependencies & Pages:**
  * *Goodrich et al. (DSA in Python) – Ch. 1* · **1.2.3 Python’s Built-In Classes** (`pp. 29–33`) — *Uses Python dict keys() lookup and list iteration.* | Problem Set: **1.12 Exercises** (`pp. 73–77, 36 questions`)

### 15. GATE DA 2024 – Q.41 *(Goodrich et al. (DSA in Python) – Ch. 4)*
*Determine what recursive Python function fun(D, s1, s2) does (reverses list D between indices s1 and s2 inclusive).*

* **Concepts & Problem Sets:**
  * **4.4.1 Linear Recursion** (`pp. 191–195`) — *Applies Linear Recursion reversing list slice D[s1..s2] via two-index inward swap D[s1], D[s2] = D[s2], D[s1] while s1 < s2.* | Problem Set: **4.7 Exercises** (`pp. 202–204, 27 questions`)
* **Dependencies & Pages:**
  * *Goodrich et al. (DSA in Python) – Ch. 1* · **1.9.3 Packing and Unpacking of Sequences** (`pp. 66–67`) — *Uses Python tuple unpacking for simultaneous element swap.* | Problem Set: **1.12 Exercises** (`pp. 73–77, 36 questions`)
