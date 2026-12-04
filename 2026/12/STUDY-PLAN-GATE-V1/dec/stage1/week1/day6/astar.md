# A* search and the frontier

## Previous-year question

The state graph shows the action cost along the edges and the heuristic function $h$ associated with each state.

![Official Q.44 directed graph with action costs and boxed heuristic values](assets/official-q44.png)

Suppose A* algorithm is applied on this state graph using priority queue to store the frontier. In what sequence are the nodes expanded?

- (A) $S,A,E,C,B,D,G$
- (B) $S,E,A,C,B,D,G$
- (C) $S,A,E,B,C,D,G$
- (D) $S,A,B,E,C,D,G$

## Reading

### What the queue remembers

Each circle is a **state**. An outgoing arrow is an allowed move and its label is the **action cost**. For a candidate route to state $n$, $g(n)$ is the sum of costs already paid. The heuristic $h(n)$ estimates the cost still needed to reach the goal. A* uses $f(n)=g(n)+h(n)$ to rank waiting routes.

The **frontier** is the collection waiting to be selected. A priority queue removes the smallest $f$ first. Expanding the selected state means following its outgoing arrows. If a new route reaches a waiting state more cheaply, update its stored cost and priority. Stop when the goal is selected.

### Watch a cheaper route enter the queue

In this separate graph use $h(P)=1$, $h(Q)=4$, $h(R)=2$, and $h(G)=0$. The purple arrows mark the cheaper route to $R$.

![A* teaching graph. S to P costs 2, S to Q costs 1, P to R costs 5, Q to R costs 2, and R to G costs 2.](assets/routes.jpg)

| Selected | Frontier after selection, cheapest priority first |
| --- | --- |
| $S$ | $P:2+1=3$, $Q:1+4=5$ |
| $P$ | $Q:5$, $R:(2+5)+2=9$ |
| $Q$ | $R:(1+2)+2=5$ replaces its old score of $9$ |
| $R$ | $G:(3+2)+0=5$ |
| $G$ | Stop |

The selected order is $S,P,Q,R,G$. The route returned is $S,Q,R,G$, costing $5$. Exploring $P$ helped compare routes. The final route follows the best predecessor at each state.

### Estimate versus actual remaining cost

From $Q$, the cheapest remaining cost is $2+2=4$. This actual minimum is written $h^*(Q)$. A heuristic is **admissible** if $h(n)\le h^*(n)$ at every state. At $Q$, $h=4$ meets the bound and $h=5$ exceeds it. Setting every $h$ to zero makes A* compare the costs already paid.

## Practice

1. Order priorities for $(g,h)$ pairs $U:(5,2)$, $V:(3,5)$, $W:(4,1)$.
2. Change $P\to R$ to cost $1$. Trace the queue. Break ties alphabetically.
3. Restore the figure and change $h(P)$ to $4$. Give the selected order and final route.
4. A stored route has $g=9$, $h=2$. New routes to the state cost $11$ and then $6$. Record its priority after each arrival.
5. Calculate $h^*(P)$. Give one allowed estimate and one that exceeds the bound.
