# GATE DA 2024 Linear Algebra Practice Note (Module 1)

## Question 47

### Exact Question

Q.47 Select all choices that are subspaces of $\mathbb{R}^3$.

Note: $\mathbb{R}$ denotes the set of real numbers.

(A) $\left\{ \mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} \in \mathbb{R}^3 : \mathbf{x} = \alpha \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix} + \beta \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}, \alpha, \beta \in \mathbb{R} \right\}$

(B) $\left\{ \mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} \in \mathbb{R}^3 : \mathbf{x} = \alpha^2 \begin{bmatrix} 1 \\ 2 \\ 0 \end{bmatrix} + \beta^2 \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}, \alpha, \beta \in \mathbb{R} \right\}$

(C) $\left\{ \mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} \in \mathbb{R}^3 : 5x_1 + 2x_3 = 0, 4x_1 - 2x_2 + 3x_3 = 0 \right\}$

(D) $\left\{ \mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} \in \mathbb{R}^3 : 5x_1 + 2x_3 + 4 = 0 \right\}$

### Key Idea

A *subspace* of $\mathbb{R}^3$ is a non-empty subset that satisfies two closure rules.
First, the subset contains the sum of any two vectors in it.
Second, the subset contains every real scalar multiple of each vector in it.
As a result, every subspace contains the zero vector $\mathbf{0}$.

### Step-by-Step Solution

1. **Test Choice (A):**
   The *span* of a vector set is the collection of all real linear combinations of those vectors.
   Choice (A) gives the span of $\begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}$ and $\begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}$.
   Set $\alpha = 0$ and $\beta = 0$ to obtain $\mathbf{0}$.
   Add any two vectors in the span to stay inside the span.
   Multiply any vector in the span by a real scalar $c$ to stay inside the span.
   Thus, Choice (A) is a subspace of $\mathbb{R}^3$.

2. **Test Choice (B):**
   For all real $\alpha$ and $\beta$, the terms $\alpha^2 \ge 0$ and $\beta^2 \ge 0$ hold.
   Set $\alpha = 1$ and $\beta = 0$ to obtain the vector $\mathbf{v} = \begin{bmatrix} 1 \\ 2 \\ 0 \end{bmatrix}$.
   Multiply $\mathbf{v}$ by $-1$ to get $-\mathbf{v} = \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix}$.
   Check if $-\mathbf{v}$ belongs to the set:
   $$\alpha^2 \begin{bmatrix} 1 \\ 2 \\ 0 \end{bmatrix} + \beta^2 \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix}$$
   Compare the third row to get $\beta^2 = 0$.
   Compare the first row to get $\alpha^2 = -1$.
   No real number $\alpha$ satisfies $\alpha^2 = -1$.
   Therefore, the set fails scalar multiplication closure.
   Thus, Choice (B) is not a subspace of $\mathbb{R}^3$.

3. **Test Choice (C):**
   A *homogeneous linear system* has the form $\mathbf{A}\mathbf{x} = \mathbf{0}$ for a matrix $\mathbf{A}$.
   The *null space* of $\mathbf{A}$ is the set of all solutions to $\mathbf{A}\mathbf{x} = \mathbf{0}$.
   Choice (C) defines the null space of $\mathbf{A} = \begin{bmatrix} 5 & 0 & 2 \\ 4 & -2 & 3 \end{bmatrix}$.
   Every null space of a matrix satisfies $\mathbf{A}\mathbf{0} = \mathbf{0}$, $\mathbf{A}(\mathbf{u} + \mathbf{v}) = \mathbf{0}$, and $\mathbf{A}(c\mathbf{u}) = \mathbf{0}$.
   Thus, Choice (C) is a subspace of $\mathbb{R}^3$.

4. **Test Choice (D):**
   Substitute the zero vector $\mathbf{x} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}$ into $5x_1 + 2x_3 + 4 = 0$.
   This substitution gives $4 = 0$, which is false.
   The set does not contain $\mathbf{0}$.
   Thus, Choice (D) is not a subspace of $\mathbb{R}^3$.

### Final Answer

**(A), (C)**

### Common Trap

Do not assume that every linear combination expression forms a subspace.
Squared scalars $\alpha^2$ and $\beta^2$ allow only non-negative weights, so negative scalar multiples leave the set.

---

## Question 48

### Exact Question

Q.48 Which of the following statements is/are **TRUE**?

Note: $\mathbb{R}$ denotes the set of real numbers.

(A) There exist $\mathbf{M} \in \mathbb{R}^{3\times 3}, \mathbf{p} \in \mathbb{R}^3$, and $\mathbf{q} \in \mathbb{R}^3$ such that $\mathbf{M}\mathbf{x} = \mathbf{p}$ has a unique solution and $\mathbf{M}\mathbf{x} = \mathbf{q}$ has infinite solutions.

(B) There exist $\mathbf{M} \in \mathbb{R}^{3\times 3}, \mathbf{p} \in \mathbb{R}^3$, and $\mathbf{q} \in \mathbb{R}^3$ such that $\mathbf{M}\mathbf{x} = \mathbf{p}$ has no solutions and $\mathbf{M}\mathbf{x} = \mathbf{q}$ has infinite solutions.

(C) There exist $\mathbf{M} \in \mathbb{R}^{2\times 3}, \mathbf{p} \in \mathbb{R}^2$, and $\mathbf{q} \in \mathbb{R}^2$ such that $\mathbf{M}\mathbf{x} = \mathbf{p}$ has a unique solution and $\mathbf{M}\mathbf{x} = \mathbf{q}$ has infinite solutions.

(D) There exist $\mathbf{M} \in \mathbb{R}^{3\times 2}, \mathbf{p} \in \mathbb{R}^3$, and $\mathbf{q} \in \mathbb{R}^3$ such that $\mathbf{M}\mathbf{x} = \mathbf{p}$ has a unique solution and $\mathbf{M}\mathbf{x} = \mathbf{q}$ has no solutions.

### Key Idea

The *column space* of $\mathbf{M}$ is the span of the columns of $\mathbf{M}$.
A linear system $\mathbf{M}\mathbf{x} = \mathbf{b}$ is *consistent* if and only if $\mathbf{b}$ lies in the column space of $\mathbf{M}$.
The *null space* of $\mathbf{M}$ is the solution set of $\mathbf{M}\mathbf{x} = \mathbf{0}$.
Every consistent system $\mathbf{M}\mathbf{x} = \mathbf{b}$ has a unique solution if the null space contains only $\mathbf{0}$.
Every consistent system $\mathbf{M}\mathbf{x} = \mathbf{b}$ has infinite solutions if the null space contains a non-zero vector.

### Step-by-Step Solution

1. **Test Choice (A):**
   Here, $\mathbf{M} \in \mathbb{R}^{3 \times 3}$.
   For $\mathbf{M}\mathbf{x} = \mathbf{p}$ to have a unique solution, the null space of $\mathbf{M}$ must equal $\{\mathbf{0}\}$.
   For $\mathbf{M}\mathbf{x} = \mathbf{q}$ to have infinite solutions, the null space of $\mathbf{M}$ must contain non-zero vectors.
   A single matrix $\mathbf{M}$ cannot have two different null spaces.
   Thus, Choice (A) is false.

2. **Test Choice (B):**
   Here, $\mathbf{M} \in \mathbb{R}^{3 \times 3}$.
   Choose the following matrix and vectors:
   $$\mathbf{M} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{bmatrix}, \quad \mathbf{p} = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}, \quad \mathbf{q} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}$$
   The vector $\mathbf{p}$ does not lie in the column space of $\mathbf{M}$.
   So $\mathbf{M}\mathbf{x} = \mathbf{p}$ has no solutions.
   The vector $\mathbf{q}$ lies in the column space of $\mathbf{M}$.
   Also, the null space of $\mathbf{M}$ contains $\begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix} \neq \mathbf{0}$.
   So $\mathbf{M}\mathbf{x} = \mathbf{q}$ has infinite solutions.
   Thus, Choice (B) is true.

3. **Test Choice (C):**
   Here, $\mathbf{M} \in \mathbb{R}^{2 \times 3}$.
   A matrix with $2$ rows and $3$ columns always has a non-zero vector in its null space.
   Therefore, $\mathbf{M}\mathbf{x} = \mathbf{p}$ never has a unique solution.
   Also, one matrix cannot give both unique and infinite solutions.
   Thus, Choice (C) is false.

4. **Test Choice (D):**
   Here, $\mathbf{M} \in \mathbb{R}^{3 \times 2}$.
   Choose the following matrix and vectors:
   $$\mathbf{M} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 0 & 0 \end{bmatrix}, \quad \mathbf{p} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}, \quad \mathbf{q} = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}$$
   The null space of $\mathbf{M}$ contains only $\mathbf{0}$.
   The vector $\mathbf{p}$ lies in the column space of $\mathbf{M}$, so $\mathbf{M}\mathbf{x} = \mathbf{p}$ has the unique solution $\mathbf{x} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$.
   The vector $\mathbf{q}$ does not lie in the column space of $\mathbf{M}$, so $\mathbf{M}\mathbf{x} = \mathbf{q}$ has no solutions.
   Thus, Choice (D) is true.

### Final Answer

**(B), (D)**

### Common Trap

Do not confuse consistency with uniqueness when you analyze $\mathbf{M}\mathbf{x} = \mathbf{b}$.
The vector $\mathbf{b}$ controls whether a solution exists, while the null space of $\mathbf{M}$ controls uniqueness.

---

## Summary

- Question 47 tests the closure rules and zero-vector rule for subspaces of $\mathbb{R}^3$.
- It checks if you spot non-negative coefficients and non-zero constants that fail subspace properties.
- Question 48 tests how the column space and null space govern linear systems $\mathbf{M}\mathbf{x} = \mathbf{b}$.
- It verifies that one matrix cannot yield both a unique solution and infinite solutions.
- Together, these problems test core vector space and matrix equation fundamentals in Module 1.
