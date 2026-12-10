# What a search knows about the goal

## Previous-year question

Which of the following algorithms is **NOT** an example of uninformed search?

- (A) Breadth First Search
- (B) Depth First Search
- (C) A* Search
- (D) Depth-limited Search

## Reading

### Describe a search problem

A search problem has an initial state, a set of actions, a cost for each action and a goal test. An action moves the agent from one state to the next. A search algorithm takes a search problem as input. It returns a solution, or an indication of failure.

A **state** is one situation of the problem. In a route problem on a map, each city is a state. The agent starts in the initial state, for example Arad. The goal test tells whether a state is a goal, for example Bucharest.

![Separate city discs on a board, with one marker in one disc.](assets/term-cues/state.jpg)

> [check 1]
> In a route problem on a map, which item is a state?
> (a) the road from Arad to Sibiu  (b) the city Sibiu  (c) the length of a road  (d) the whole map

The **path cost** of a route is the sum of its action costs. Three roads of lengths 75, 71 and 151 give a path cost of $75+71+151=297$.

![A route of three stepping stones whose step lengths add up to one total.](assets/term-cues/path-cost.jpg)

> [check 2]
> A route uses four actions with costs 2, 5, 1 and 4. What is its path cost?
> (a) 4  (b) 5  (c) 12  (d) 40

A **search tree** records the routes that the algorithm has tried. Each node in the search tree corresponds to a state, and the edges correspond to actions. The root of the tree corresponds to the initial state. A node also keeps its parent node and its path cost $g(n)$. Follow the parent links back from a goal node to get the solution.

![A tree of dots grows down from one root dot.](assets/term-cues/search-tree.jpg)

> [check 3]
> A goal node has the parent $B$, and $B$ has the parent $S$, the root. Which route is the solution?
> (a) $S \to B \to$ goal  (b) goal $\to B \to S$  (c) $B \to S$  (d) $S \to$ goal

### Choose, test, expand

To ==expand== a node, apply every action of its state and make one child node for each result. The **frontier** is the set of nodes that the algorithm has reached but has not expanded yet. It separates the expanded states from the states that the search has not reached.

![A band of bright dots at the edge of a darker inner region.](assets/term-cues/frontier.jpg)

> [check 4]
> The search has expanded $S$ only. $S$ has the children $A$ and $B$. What is the frontier?
> (a) $\{S\}$  (b) $\{A, B\}$  (c) $\{S, A, B\}$  (d) empty

![A grid of states: expanded squares inside, a ring of frontier squares, and squares that the search has not reached outside.](assets/teach-frontier.jpg)

The frontier is the boundary of the search. Every algorithm in this reading repeats one step on it:

1. ==Choose== a node from the frontier and remove it.
2. ==Test== it. If its state is a goal, return it.
3. ==Expand== it and add its children to the frontier.

The algorithms differ only in the rule that chooses the node.

### Uninformed and informed search

An **uninformed search** algorithm is given no clue about how close a state is to the goal. It uses only the problem definition: the states, the actions, the action costs and the goal test. An agent in Arad with no knowledge of the map cannot tell whether Zerind or Sibiu is the better first step.

![A small figure at a fork of three identical paths with no signs.](assets/term-cues/uninformed-search.jpg)

> [check 5]
> Which information can an uninformed search use?
> (a) the straight-line distance to the goal  (b) the action costs  (c) a guess of the remaining cost  (d) a map of the goal area

A **heuristic function** $h(n)$ gives an estimate: $h(n)$ is the estimated cost of the cheapest path from the state at node $n$ to a goal state. In route problems, the straight-line distance on the map to the goal is a heuristic. The problem definition does not supply these numbers. They come from extra knowledge about the domain.

![A signpost whose height shows the distance to a flag.](assets/term-cues/heuristic-function.jpg)

> [check 6]
> The straight-line distance from Sibiu to Bucharest is 253. What is $h(\text{Sibiu})$?
> (a) 0  (b) 253  (c) the road length already driven  (d) unknown to every algorithm

An **informed search** algorithm uses domain-specific hints about the location of goals. The hints come in the form of $h(n)$.

![A small figure at a fork follows the shortest signpost toward a flag.](assets/term-cues/informed-search.jpg)

> [check 7]
> A search chooses the frontier node with the smallest $h(n)$. Which group is it in?
> (a) informed  (b) uninformed

==Test for the group.== Look at the rule that chooses the next node. If the rule uses $h(n)$, or any other estimate of the distance to the goal, the search is informed. If the rule uses only the depth, the order of arrival or the path cost $g(n)$, the search is uninformed.

### Best-first search: one rule, three forms

**Best-first search** gives each frontier node a score $f(n)$, called the evaluation function. It always chooses the node with the smallest score. A different $f$ gives a different algorithm.

![Tokens on a tray, each with a bar under it; a hand lifts the token with the shortest bar.](assets/term-cues/best-first-search.jpg)

> [check 8]
> The frontier holds $X$ with $f=9$, $Y$ with $f=4$ and $Z$ with $f=6$. Which node does best-first search choose?
> (a) $X$  (b) $Y$  (c) $Z$  (d) the node that arrived first

**Uniform-cost search** is best-first search with $f(n)=g(n)$, the path cost from the root. It is also called Dijkstra's algorithm. It looks only back, at the cost already paid. It has no estimate of the cost that remains, so it is uninformed.

![Walkers with trails of different lengths behind them; the walker with the shortest trail is chosen.](assets/term-cues/uniform-cost-search.jpg)

> [check 9]
> Node $P$ has $g=7$, $h=1$. Node $Q$ has $g=3$, $h=9$. Which node does uniform-cost search choose?
> (a) $P$  (b) $Q$

**Greedy best-first search** is best-first search with $f(n)=h(n)$. It looks only forward. It expands the node that appears to be closest to the goal, so it is informed.

![Walkers with dotted lines ahead of them to a flag; the walker with the shortest line ahead is chosen.](assets/term-cues/greedy-best-first-search.jpg)

> [check 10]
> Use $P$ and $Q$ of Check 9. Which node does greedy best-first search choose?
> (a) $P$  (b) $Q$

### Breadth-first search

**Breadth-first search** expands the root node first. Then it expands all the successors of the root node, then their successors, and so on. It finishes each depth before it starts the next depth.

![Rings of dots light up level by level from the top of a tree.](assets/term-cues/breadth-first-search.jpg)

> [check 11]
> Breadth-first search has expanded every node at depth 1. Which nodes does it expand next?
> (a) one node at depth 3  (b) the nodes at depth 2  (c) the root again  (d) the deepest node

The frontier is a **FIFO queue** (first in, first out). It first removes the node that it received first. New nodes go to the back of the queue, so shallow nodes come out before deep nodes.

![Tokens enter a tube at the back and leave at the front in the same order.](assets/term-cues/fifo-queue.jpg)

> [check 12]
> The nodes $K$, $L$, $M$ enter a FIFO queue in this order. Which node leaves first?
> (a) $K$  (b) $L$  (c) $M$

The **branching factor** $b$ is the number of successors of a node. With $b=3$, the root has 3 children and 9 grandchildren.

![One dot fans out to three dots, and each of those to three more.](assets/term-cues/branching-factor.jpg)

> [check 13]
> With $b=2$, how many nodes are at depth 3?
> (a) 3  (b) 6  (c) 8  (d) 9

We write $O(b^{d})$, read “order $b^{d}$”, for the **order of growth** of a count: the count grows at most like a fixed multiple of $b^{d}$. The largest term decides the order.

![Rows of dots widen fast: one, then three, then nine, then many.](assets/term-cues/order-of-growth.jpg)

> [check 14]
> A count is $3d^{2}+5d+2$. What is its order of growth?
> (a) $O(d)$  (b) $O(d^{2})$  (c) $O(5d)$  (d) $O(2)$

Let $d$ be the depth of the shallowest goal. Breadth-first search is complete: it finds a goal if one exists, when $b$ is finite. It finds a solution with the fewest actions, so it is cost-optimal when all actions have the same cost. It keeps all generated nodes, and time and memory both grow as $O(b^{d})$.

> [look] Why breadth-first search costs $O(b^{d})$
> $$\begin{aligned}\text{nodes up to depth } d &= 1+b+b^{2}+\dots+b^{d} &&\text{one row per depth}\\ b=2,\ d=3:\quad &= 1+2+4+8=15 &&\text{last row }8\text{ is over half}\\ &\le 2\,b^{d} &&\text{for } b\ge 2\\ &= O(b^{d}) &&\text{the last row decides}\end{aligned}$$

### Depth-first and depth-limited search

**Depth-first search** always expands the deepest node in the frontier first. It goes down one branch until it reaches a node with no successors. Then it backs up to the deepest node that still has an unexpanded successor.

![One plunging line runs from the root to the bottom of a tree.](assets/term-cues/depth-first-search.jpg)

> [check 15]
> Depth-first search has just expanded $A$ at depth 1, and $A$ has a child $C$. Which node comes next?
> (a) a sibling of $A$  (b) $C$  (c) the root  (d) any node at depth 1

Its frontier is a **stack**, also called a LIFO queue (last in, first out). It first removes the node that it received last.

![Plates go on top of a pile and come off from the top.](assets/term-cues/stack.jpg)

> [check 16]
> The nodes $K$, $L$, $M$ go onto a stack in this order. Which node comes off first?
> (a) $K$  (b) $L$  (c) $M$

Depth-first search is not cost-optimal: it returns the first solution that it finds. In an infinite state space it can go down an infinite path, so it is incomplete. Its advantage is memory. It keeps only one path and the unexpanded siblings on that path, $O(bm)$ nodes, where $m$ is the maximum depth.

> [look] Why depth-first search keeps only $O(bm)$ nodes
> $$\begin{aligned}\text{levels on the current path} &= m &&\text{one branch only}\\ \text{nodes kept per level} &\le b &&\text{a node and its siblings}\\ \text{nodes kept} &\le b\times m = O(bm) &&\text{not } b^{m}\end{aligned}$$

**Depth-limited search** is depth-first search with a depth limit $\ell$. It treats all nodes at depth $\ell$ as if they had no successors. Time grows as $O(b^{\ell})$ and memory as $O(b\ell)$. Iterative deepening runs depth-limited search with $\ell=0,1,2,\dots$ until it finds a goal.

![A tree of dots with a fence across it; the dots below the fence are grey.](assets/term-cues/depth-limited-search.jpg)

> [check 17]
> Depth-limited search runs with $\ell=2$. Does it expand a node at depth 2?
> (a) yes, like any other node  (b) no, it treats the node as having no successors

==Form 1: the limit stops above the goal.== If $\ell$ is smaller than the depth of every goal, the search never makes the goal node. It fails, although a goal exists.

![The fence crosses the tree above the flag, and the flag below it is grey.](assets/term-cues/depth-limit-above-goal.jpg)

> [check 18]
> The only goal is at depth 3. The limit is $\ell=2$. What does depth-limited search return?
> (a) the goal  (b) failure  (c) the root  (d) a random node

==Form 2: the limit reaches the goal.== If $\ell$ is at least the depth of the shallowest goal, the search can reach that goal, in depth-first order.

![The fence crosses the tree below the flag, and the flag above it is bright.](assets/term-cues/depth-limit-reaches-goal.jpg)

> [check 19]
> The only goal is at depth 3. Which is the smallest limit that finds it?
> (a) $\ell=1$  (b) $\ell=2$  (c) $\ell=3$  (d) $\ell=4$

### Try it: three orders on one tree

![One tree: root S; S has the children A and B; A has C and D; B has E and the goal G.](assets/setup-tree.png)

The root is $S$. $S$ has the children $A$ and $B$. $A$ has the children $C$ and $D$. $B$ has the children $E$ and $G$. The goal is $G$. Each algorithm makes the children from left to right. Count each removal from the frontier as one step.

> [check 20]
> Breadth-first search: which node does it remove third?
> (a) $A$  (b) $B$  (c) $C$  (d) $D$

> [check 21]
> Depth-first search: which node does it remove third?
> (a) $A$  (b) $B$  (c) $C$  (d) $E$

> [check 22]
> Depth-first search: at which step does it remove $G$?
> (a) 4  (b) 5  (c) 6  (d) 7

> [check 23]
> Depth-limited search with $\ell=1$: does it find $G$?
> (a) yes, at step 3  (b) yes, at step 7  (c) no

> [check 24]
> Which of the three rules uses an estimate of the distance to $G$?
> (a) breadth-first  (b) depth-first  (c) depth-limited  (d) none of them

### Try it: put A* in its group

![At the same fork, one traveller has no signs and one traveller reads signposts toward a flag.](assets/teach-informed.jpg)

**A\* search** is best-first search with the evaluation function $f(n)=g(n)+h(n)$, where $g(n)$ is the path cost from the initial state to $n$ and $h(n)$ is the estimated cost from $n$ to a goal. So $f(n)$ is the estimated cost of the best path that continues from $n$ to a goal.

![A route made of a solid walked part and a dotted estimated part to a flag.](assets/term-cues/a-star-search.jpg)

> [check 25]
> A node has $g=6$ and $h=5$. What is its A* score?
> (a) 1  (b) 5  (c) 6  (d) 11

> [look] What the A* score adds up
> $$\begin{aligned}f(n) &= \underbrace{g(n)}_{\text{walked}}+\underbrace{h(n)}_{\text{estimated}} &&\text{root}\to n\to\text{goal}\\ f(A) &= 2+6 = 8 &&g=2,\ h=6\\ f(B) &= 4+1 = 5 &&g=4,\ h=1\end{aligned}$$

The frontier holds $A$ with $g=2$, $h=6$ and $B$ with $g=4$, $h=1$. $A$ arrived first.

> [check 26]
> Which node does breadth-first search take?
> (a) $A$  (b) $B$

> [check 27]
> Which node does uniform-cost search take?
> (a) $A$  (b) $B$

> [check 28]
> Which node does A* take?
> (a) $A$  (b) $B$


| Algorithm | Rule that chooses the node | Uses $h(n)$? | Group |
| --- | --- | --- | --- |
| Breadth-first | earliest arrival (FIFO) | no | uninformed |
| Depth-first | latest arrival (stack) | no | uninformed |
| Depth-limited | latest arrival, depth at most $\ell$ | no | uninformed |
| Uniform-cost | smallest $g(n)$ | no | uninformed |
| Greedy best-first | smallest $h(n)$ | yes | informed |
| A* | smallest $g(n)+h(n)$ | yes | informed |

!!Watch out.!! The use of action costs does not make a search informed. Uniform-cost search uses $g(n)$ and is uninformed. Only an estimate of the cost that remains to the goal makes a search informed.

## Check answers

1. **(b)** A state is one situation, here one city. A road is an action, and its length is a cost.
2. **(c)** $2+5+1+4=12$.
3. **(a)** Follow the parent links back from the goal, then read the route from the root: $S\to B\to$ goal.
4. **(b)** $S$ is expanded, so it leaves the frontier. Its children $A$ and $B$ are reached but not expanded.
5. **(b)** The action costs are part of the problem definition. The other three items are estimates or extra knowledge.
6. **(b)** $h(\text{Sibiu})=253$, the straight-line estimate.
7. **(a)** The rule uses $h(n)$, an estimate of the distance to the goal.
8. **(b)** $Y$ has the smallest score, 4.
9. **(b)** Uniform-cost search uses $g$ only: $g(Q)=3<7=g(P)$.
10. **(a)** Greedy search uses $h$ only: $h(P)=1<9=h(Q)$.
11. **(b)** It finishes each depth before the next depth.
12. **(a)** First in, first out.
13. **(c)** $2^{3}=8$.
14. **(b)** The largest term is $3d^{2}$, so the count is $O(d^{2})$.
15. **(b)** Depth-first search goes down first.
16. **(c)** Last in, first out.
17. **(b)** Nodes at depth $\ell$ are treated as if they had no successors. The search takes them from the frontier and tests them, but it does not expand them.
18. **(b)** The search never makes a node at depth 3.
19. **(c)** The limit must be at least the depth of the goal.
20. **(b)** The order is $S, A, B, C, D, E, G$.
21. **(c)** The order is $S, A, C, D, B, E, G$.
22. **(d)** $G$ is the seventh removal.
23. **(c)** It removes only $S, A, B$ and never makes $G$.
24. **(d)** All three rules use only the order of arrival and the depth. All three searches are uninformed.

   ![Three copies of the tree, numbered in the order of breadth-first, depth-first and depth-limited removal.](assets/worked-orders.png)

25. **(d)** $f=g+h=6+5=11$.
26. **(a)** $A$ arrived first.
27. **(a)** $g(A)=2<4=g(B)$.
28. **(b)** $f(B)=5<8=f(A)$. The estimate $h$ changes the choice.

## Practice

1. A tree has the root $R$. $R$ has the children $P$ and $Q$. $P$ has the children $T$ and $U$. $Q$ has the children $V$ and $W$. The goal is $W$, and children are made from left to right. Write the order in which breadth-first search removes nodes from its FIFO queue. Write the contents of the queue after each removal.
2. Use the tree of Problem 1. Write the order in which depth-first search removes nodes from its stack. Then run depth-limited search with $\ell=1$. Which of the two runs finds $W$?
3. For each algorithm, write the rule that chooses the next node and state whether the algorithm is informed or uninformed: (a) uniform-cost search, (b) greedy best-first search, (c) iterative deepening search, (d) A* search.
4. A frontier holds three nodes. They arrived in the order $X$, $Y$, $Z$. Their values are $X$: $g=3$, $h=4$; $Y$: $g=5$, $h=1$; $Z$: $g=2$, $h=7$. Which node does each algorithm remove next: (a) breadth-first search, (b) depth-first search, (c) uniform-cost search, (d) A* search?
