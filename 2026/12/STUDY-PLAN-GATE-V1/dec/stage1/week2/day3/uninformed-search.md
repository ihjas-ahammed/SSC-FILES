# What a search knows about the goal

## Previous-year question

Which of the following algorithms is **NOT** an example of uninformed search?

- (A) Breadth First Search
- (B) Depth First Search
- (C) A* Search
- (D) Depth-limited Search

## Reading

### Describe a search problem

A search problem has an initial state, a set of actions, a cost for each action and a goal test. An action moves the agent from one state to the next. The **path cost** of a route is the sum of its action costs. A search algorithm takes a search problem as input. It returns a solution, or an indication of failure.

![A route of three stepping stones whose step lengths add up to one total.](assets/term-cues/path-cost.jpg)

A **state** is one situation of the problem. In a route problem on a map, each city is a state. The agent starts in the initial state, for example Arad. The goal test tells whether a state is a goal, for example Bucharest.

![Separate city discs on a board, with one marker in one disc.](assets/term-cues/state.jpg)

A **search tree** records the routes that the algorithm has tried. Each node in the search tree corresponds to a state, and the edges correspond to actions. The root of the tree corresponds to the initial state. A node also keeps its parent node and its path cost $g(n)$. Follow the parent links back from a goal node to get the solution.

![A tree of dots grows down from one root dot.](assets/term-cues/search-tree.jpg)

### Choose, test, expand

To ==expand== a node, apply every action of its state and make one child node for each result. The **frontier** is the set of nodes that the algorithm has reached but has not expanded yet. It separates the expanded states from the states that the search has not reached.

![A band of bright dots at the edge of a darker inner region.](assets/term-cues/frontier.jpg)

![A grid of states: expanded squares inside, a ring of frontier squares, and squares that the search has not reached outside.](assets/teach-frontier.jpg)

The frontier is the boundary of the search. Every algorithm in this reading repeats one step on it:

1. ==Choose== a node from the frontier and remove it.
2. ==Test== it. If its state is a goal, return it.
3. ==Expand== it and add its children to the frontier.

The algorithms differ only in the rule that chooses the node. Best-first search chooses the node with the smallest value of an evaluation function $f(n)$. A different $f$ gives a different algorithm.

### Uninformed and informed search

An **uninformed search** algorithm is given no clue about how close a state is to the goal. It uses only the problem definition: the states, the actions, the action costs and the goal test. An agent in Arad with no knowledge of the map cannot tell whether Zerind or Sibiu is the better first step.

![A small figure at a fork of three identical paths with no signs.](assets/term-cues/uninformed-search.jpg)

A **heuristic function** $h(n)$ gives an estimate: $h(n)$ is the estimated cost of the cheapest path from the state at node $n$ to a goal state. In route problems, the straight-line distance on the map to the goal is a heuristic. The problem definition does not supply these numbers. They come from extra knowledge about the domain.

![A signpost whose height shows the distance to a flag.](assets/term-cues/heuristic-function.jpg)

An **informed search** algorithm uses domain-specific hints about the location of goals. The hints come in the form of $h(n)$. Greedy best-first search uses $f(n)=h(n)$. It expands the node that appears to be closest to the goal.

![A small figure at a fork follows the shortest signpost toward a flag.](assets/term-cues/informed-search.jpg)

==Test for the group.== Look at the rule that chooses the next node. If the rule uses $h(n)$, or any other estimate of the distance to the goal, the search is informed. If the rule uses only the depth, the order of arrival or the path cost $g(n)$, the search is uninformed.

### Breadth-first search

**Breadth-first search** expands the root node first. Then it expands all the successors of the root node, then their successors, and so on. It finishes each depth before it starts the next depth.

![Rings of dots light up level by level from the top of a tree.](assets/term-cues/breadth-first-search.jpg)

The frontier is a **FIFO queue** (first in, first out). It first removes the node that it received first. New nodes go to the back of the queue, so shallow nodes come out before deep nodes.

![Tokens enter a tube at the back and leave at the front in the same order.](assets/term-cues/fifo-queue.jpg)

Let $b$ be the branching factor, the number of successors of a node. Let $d$ be the depth of the shallowest goal. Breadth-first search is complete: it finds a goal if one exists, when $b$ is finite. It finds a solution with the fewest actions, so it is cost-optimal when all actions have the same cost. It keeps all generated nodes, and time and memory both grow as $O(b^{d})$.

Uniform-cost search (Dijkstra's algorithm) is best-first search with $f(n)=g(n)$, the path cost from the root. It uses action costs, but it has no estimate of the cost that remains. So it is also uninformed.

### Depth-first and depth-limited search

**Depth-first search** always expands the deepest node in the frontier first. It goes down one branch until it reaches a node with no successors. Then it backs up to the deepest node that still has an unexpanded successor.

![One plunging line runs from the root to the bottom of a tree.](assets/term-cues/depth-first-search.jpg)

Its frontier is a **stack**, also called a LIFO queue (last in, first out). It first removes the node that it received last.

![Plates go on top of a pile and come off from the top.](assets/term-cues/stack.jpg)

Depth-first search is not cost-optimal: it returns the first solution that it finds. In an infinite state space it can go down an infinite path, so it is incomplete. Its advantage is memory. It keeps only one path and the unexpanded siblings on that path, $O(bm)$ nodes, where $m$ is the maximum depth.

**Depth-limited search** is depth-first search with a depth limit $\ell$. It treats all nodes at depth $\ell$ as if they had no successors. Time grows as $O(b^{\ell})$ and memory as $O(b\ell)$. If $\ell$ is smaller than the depth of every goal, the search cannot reach a goal. Iterative deepening runs depth-limited search with $\ell=0,1,2,\dots$ until it finds a goal.

![A tree of dots with a fence across it; the dots below the fence are grey.](assets/term-cues/depth-limited-search.jpg)

### Worked example: three orders on one tree

![Three copies of one tree, numbered in the order of breadth-first, depth-first and depth-limited expansion.](assets/worked-orders.png)

The root is $S$. $S$ has the children $A$ and $B$. $A$ has the children $C$ and $D$. $B$ has the children $E$ and $G$. The goal is $G$. Each algorithm makes the children from left to right. The list gives the order in which each algorithm takes nodes from the frontier.

| Algorithm | Frontier rule | Order of removal | Finds $G$? |
| --- | --- | --- | --- |
| Breadth-first | FIFO queue | $S, A, B, C, D, E, G$ | yes, at step 7 |
| Depth-first | stack | $S, A, C, D, B, E, G$ | yes, at step 7 |
| Depth-limited, $\ell=1$ | stack, no children below depth 1 | $S, A, B$ | no |
| Depth-limited, $\ell=2$ | stack, no children below depth 2 | $S, A, C, D, B, E, G$ | yes |

Breadth-first search finishes depth 1 ($A$, $B$) before depth 2. Depth-first search finishes the subtree of $A$ before it goes to $B$. With $\ell=1$, the search never makes the children of $A$ and $B$, so it never sees $G$. A larger limit gives the depth-first order. No rule in this table uses an estimate of the distance to $G$. All three searches are uninformed.

### Worked example: put A* in its group

![At the same fork, one traveller has no signs and one traveller reads signposts toward a flag.](assets/teach-informed.jpg)

**A\* search** is best-first search with the evaluation function

$$f(n)=g(n)+h(n),$$

where $g(n)$ is the path cost from the initial state to $n$ and $h(n)$ is the estimated cost from $n$ to a goal. So $f(n)$ is the estimated cost of the best path that continues from $n$ to a goal.

![A route made of a solid walked part and a dotted estimated part to a flag.](assets/term-cues/a-star-search.jpg)

==Example.== The frontier holds $A$ with $g=2$, $h=6$ and $B$ with $g=4$, $h=1$. $A$ arrived first.

- Breadth-first search takes $A$, because $A$ arrived first.
- Uniform-cost search takes $A$, because $g(A)=2<4=g(B)$.
- A* takes $B$, because $f(B)=4+1=5<8=2+6=f(A)$.

Only A* uses the estimate $h$, and the estimate changes its choice. So A* is informed. Breadth-first, depth-first and depth-limited search are uninformed.

| Algorithm | Rule that chooses the node | Uses $h(n)$? | Group |
| --- | --- | --- | --- |
| Breadth-first | earliest arrival (FIFO) | no | uninformed |
| Depth-first | latest arrival (stack) | no | uninformed |
| Depth-limited | latest arrival, depth at most $\ell$ | no | uninformed |
| Uniform-cost | smallest $g(n)$ | no | uninformed |
| Greedy best-first | smallest $h(n)$ | yes | informed |
| A* | smallest $g(n)+h(n)$ | yes | informed |

!!Check.!! The use of action costs does not make a search informed. Uniform-cost search uses $g(n)$ and is uninformed. Only an estimate of the cost that remains to the goal makes a search informed.

## Practice

1. A tree has the root $R$. $R$ has the children $P$ and $Q$. $P$ has the children $T$ and $U$. $Q$ has the children $V$ and $W$. The goal is $W$, and children are made from left to right. Write the order in which breadth-first search removes nodes from its FIFO queue. Write the contents of the queue after each removal.
2. Use the tree of Problem 1. Write the order in which depth-first search removes nodes from its stack. Then run depth-limited search with $\ell=1$. Which of the two runs finds $W$?
3. For each algorithm, write the rule that chooses the next node and state whether the algorithm is informed or uninformed: (a) uniform-cost search, (b) greedy best-first search, (c) iterative deepening search, (d) A* search.
4. A frontier holds three nodes. They arrived in the order $X$, $Y$, $Z$. Their values are $X$: $g=3$, $h=4$; $Y$: $g=5$, $h=1$; $Z$: $g=2$, $h=7$. Which node does each algorithm remove next: (a) breadth-first search, (b) depth-first search, (c) uniform-cost search, (d) A* search?
