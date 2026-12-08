# A* search and the frontier

> GATE Week 2 reading retained as a format example for the FYUG notes.

## Previous-year question

The state graph shows the action cost along the edges and the heuristic function $h$ associated with each state.

![Official Q.44 directed graph with action costs and boxed heuristic values](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/official-q44.png)

Suppose A* algorithm is applied on this state graph using priority queue to store the frontier. In what sequence are the nodes expanded?

- (A) $S,A,E,C,B,D,G$
- (B) $S,E,A,C,B,D,G$
- (C) $S,A,E,B,C,D,G$
- (D) $S,A,B,E,C,D,G$

## Reading

### What the queue remembers

Each circle is a **state**, one situation the search can reach. An arrow shows an allowed move. Its **action cost** is the amount paid for that one move. For a route to state $n$, $g(n)$ is the sum of those costs so far.

![The highlighted circle is one state in a network.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/state.png)
![An arrow between two states carries the cost of that move.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/action-cost.png)

The **heuristic** $h(n)$ estimates the cost still needed to reach a goal. A* ranks waiting routes by $f(n)=g(n)+h(n)$.

![A dashed path toward a goal represents estimated remaining cost.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/heuristic.png)

The **frontier** contains routes waiting to be selected. A priority queue removes the route with the smallest $f$ first. Test whether its state is the goal. If it is, return its route. Otherwise expand the state by generating successors along outgoing arrows. If a newly generated route reaches a waiting state with a lower $g$, update that state's stored route and priority.

![Two waiting states sit inside the frontier; the current state and an unreached goal sit outside.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/frontier.png)

### Watch a cheaper route enter the queue

In this separate graph use $h(P)=1$, $h(Q)=4$, $h(R)=2$, and $h(G)=0$. The purple arrows mark the cheaper route to $R$.

![A* teaching graph. S to P costs 2, S to Q costs 1, P to R costs 5, Q to R costs 2, and R to G costs 2.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/routes.jpg)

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

![A shorter estimate bar fits inside the true minimum cost bar.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/admissible.png)

## Practice

1. Order priorities for $(g,h)$ pairs $U:(5,2)$, $V:(3,5)$, $W:(4,1)$.
2. Use the worked graph with $P\to R$ changed to cost $1$. Trace the queue from $S$. Break ties alphabetically.
3. Use the original worked graph with $h(P)=4$ and the other estimates unchanged. Give the selected order and final route from $S$. Break ties alphabetically.
4. A stored route has $g=9$, $h=2$. New routes to the state cost $11$ and then $6$. Record its priority after each arrival.
5. Using the original worked graph, calculate $h^*(P)$. Give one allowed estimate and one that exceeds the bound.
