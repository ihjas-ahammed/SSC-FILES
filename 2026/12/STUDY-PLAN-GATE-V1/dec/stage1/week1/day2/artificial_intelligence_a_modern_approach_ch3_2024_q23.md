# Day 2 · Artificial Intelligence · GATE DA 2024 Q.23

## Previous-year question

Let $h_1$ and $h_2$ be two admissible heuristics used in $A^*$ search.

Which ONE of the following expressions is always an admissible heuristic?

- (A) $h_1+h_2$
- (B) $h_1\times h_2$
- (C) $h_1/h_2,\ (h_2\ne0)$
- (D) $\lvert h_1-h_2\rvert$

## Reading

### Search problems, paths, and the frontier

A **state** is a possible situation in the search problem, such as the current city on a map. The **initial state** is where the search starts, and a **goal state** satisfies the task. A **path** follows a sequence of actions between states. The **path cost** is the sum of the corresponding action costs. An optimal solution has the lowest path cost among all solutions.

A search algorithm takes a search problem as input and returns a solution, or an indication of failure. A search **node** records a state reached by a particular path. To **expand** a node is to consider its available actions and generate the nodes reached by taking them. The **frontier** is the set of nodes that have been reached but not yet expanded. **Best-first search** chooses the frontier node with the lowest value of an evaluation function, which assigns a score to each node.

### A* search

The most common informed search algorithm is $A^*$ search (pronounced “A-star search”), a best-first search that uses the evaluation function

$$
f(n)=g(n)+h(n).
$$

Here $g(n)$ is the path cost from the start to $n$, and $h(n)$ is the estimated cost of the cheapest path from $n$ to a goal. The function $h$ is the **heuristic**. It makes the search informed by estimating what is still ahead. The true minimum remaining cost is written $h^*(n)$.

Starting with the initial node on the frontier, select the node with the lowest $f$ value. If that node is a goal, return its path. Otherwise expand it, score the resulting candidates, and repeat. For example, a node with $g=2$ and $h=5$ has $f=7$, while one with $g=4$ and $h=1$ has $f=5$. With only these two candidates, $A^*$ selects the second.

An admissible heuristic is one that never overestimates the cost to reach a goal. An admissible heuristic is therefore optimistic. For the usual nonnegative cost estimates, the admissibility check at every state from which the goal can be reached is

$$
0\le h(n)\le h^*(n).
$$

![A path from S to A to G with edge costs 2 and 3](assets/search-path.png)

**Example.** Suppose the displayed path is the only route to the goal. From $A$ the remaining cost is $3$. An estimate $h(A)=2$ is admissible at that node and gives $f(A)=2+2=4$. The estimate $h(A)=4$ would overestimate the remaining cost.

### Comparing bounds

The absolute value $|u|$ is the distance of $u$ from zero. In particular, $|a-b|$ is the distance between $a$ and $b$ on the number line. The arithmetic mean of two numbers is their sum divided by two.

If a collection of admissible heuristics is available for a problem and none of them is clearly better than the others, their **pointwise maximum** can combine their information by taking the largest available estimate at the node being scored. For a fixed node, every estimate is bounded above by the same true remaining cost, so their maximum has the same upper bound.

$$
\max\{h_1(n),\ldots,h_k(n)\}\le h^*(n).
$$

When testing a rule that is claimed to hold **always**, the condition needs to hold at every node and for every pair of admissible estimates. A single valid numerical counterexample disproves an always claim. In a **sliding-tile puzzle**, one move slides an adjacent tile into a blank square. A tile is **misplaced** if it is outside its assigned goal square. The **Manhattan distance** to its goal is the number of row steps plus the number of column steps needed to get there. Every misplaced tile must move at least once, and every move changes one tile’s row or column position by one step. These facts give two **lower bounds**, estimates that do not exceed the number of moves still needed.

## Practice

- For the path shown above, calculate $h^*$ at $S$, $A$, and $G$. Decide if the estimates $h(S)=4$, $h(A)=1$, and $h(G)=0$ are admissible.
- At a state with $h^*=7$, two estimates are $2$ and $6$. Calculate their minimum and maximum. Compare both bounds with the true cost.
- Prove that the arithmetic mean of two nonnegative admissible heuristics is admissible. State what happens at a goal.
- Explain why the number of misplaced tiles is a lower bound when each move can move only one tile.
