# Breadth-first and depth-first search

## Previous-year question

Consider a state space where the start state is number 1. The successor function for the state numbered $n$ returns two states numbered $n+1$ and $n+2$. Assume that the states in the unexpanded state list are expanded in the ascending order of numbers and the previously expanded states are not added to the unexpanded state list.

Which **ONE** of the following statements about breadth-first search (BFS) and depth-first search (DFS) is true, when reaching the goal state number 6?

- (A) BFS expands more states than DFS.
- (B) DFS expands more states than BFS.
- (C) Both BFS and DFS expand equal number of states.
- (D) Both BFS and DFS do not reach the goal state number 6.

## Reading

### States, successors, and the frontier

A **state** records the situation at a point in the problem. The **start state** is the initial situation. A **goal state** satisfies the task. The **successors** are the states that can be reached in one step. A search **node** represents a state reached along a particular path. Its **depth** is the number of steps from the start along that path.

To **expand** a node, generate its successors. The **frontier** holds the nodes waiting to be considered. Keep a separate record of states that have been reached or expanded, according to the rule being used. The same state can be reached along different paths, so this record helps avoid repeating work. Where the rule only forbids previously expanded states, account for any duplicate entries already waiting on the frontier.

### What BFS and DFS select

**Breadth-first search** expands the shallowest frontier node first. A first-in, first-out **queue** implements this order by putting new nodes at the back and taking the oldest from the front. **Depth-first search** expands the deepest frontier node first. A last-in, first-out **stack** returns the most recently pushed node. To take the smaller numbered child first from a stack, push the larger child first.

![A seven-node search tree with two levels below its root](assets/search-tree.jpg)

**Worked example.** Call the root $S$. Its left and right children are $A$ and $B$. The children of $A$ are $C,D$, and those of $B$ are $E,F$. With left-to-right order among siblings and all nodes visited, BFS visits $S,A,B,C,D,E,F$. DFS visits $S,A,C,D,B,E,F$. The order changes because DFS finishes the left branch before returning to $B$.

### Pick a goal-test convention before counting expansions

A **goal test** tells whether a node's state is a goal. A search can check for a goal as soon as it generates a successor, or when it later removes that node from the frontier. A node that is accepted as a goal typically has no successors generated, so it is selected without being expanded. Comparing two traces requires a consistent goal-test convention.

For a trace, record the frontier before selection, the selected state, the successors generated if it is expanded, and any duplicates removed or skipped. Carry the ordering rule from the problem into each step.

**Worked example.** Suppose $S$ has children $A,B$, and $A$ has a child $G$, the goal. BFS places $A$ and $B$ on the frontier in that order. When it expands $A$, a generation-time test finds $G$ immediately. With a selection-time test, $B$ is taken before $G$ because it was already waiting. The count of expansions can therefore change with the goal-test convention.

## Practice

- In the illustrated tree, take $E$ as the goal. With goal testing on selection and left-first sibling order, list the nodes expanded by BFS and DFS before selecting $E$.
- Suppose $S$ has children $A,B$ and both lead to $C$. Trace BFS until it selects $C$. Explain where a reached-state record prevents a duplicate.
- Let state $m$ have successors $2m$ and $2m+1$. Start at 1, expand lower numbered siblings first, and compare the BFS and DFS traces up to goal 4 using selection-time goal tests.
- Suppose the goal is the right child of $S$ and its left child has no successors. Compare the BFS expansion counts under both goal-test conventions.
