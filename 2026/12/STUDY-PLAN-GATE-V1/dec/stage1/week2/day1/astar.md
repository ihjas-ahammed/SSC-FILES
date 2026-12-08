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

A\* searches for a route from a start state to a goal. Each circle shows a **state**, one situation the search can reach. An arrow shows an allowed move. Its **action cost** is the cost of that move. Add these costs along a route to state $n$ to get its path cost $g(n)$. At the start, the path cost is zero.

![The highlighted circle is one state in a network.](assets/term-cues/state.png)
![An arrow between two states carries the cost of that move.](assets/term-cues/action-cost.png)

The **heuristic** $h(n)$ estimates the remaining cost from state $n$ to a goal. At a goal, the estimate is zero. Add the cost so far and the estimate to get the A* score $f(n)=g(n)+h(n)$.

![A dashed path toward a goal represents estimated remaining cost.](assets/term-cues/heuristic.png)

The **frontier** holds the routes that wait for selection. Start with the route that contains only the start state. Keep the frontier in a priority queue. This queue selects the route with the smallest score $f$ first. This is the best-first rule.

![Two waiting states sit inside the frontier; the current state and an unreached goal sit outside.](assets/term-cues/frontier.png)

Test the selected state for the goal. If it is a goal, return the selected route. If it is a different state, expand it. To expand a state, follow each outgoing arrow to find the next states. Record each new path cost and the state that came before it.

Keep the lowest path cost found for each state. If a new route has a lower $g$ for a state already in the frontier, replace its route and update its score. A lower cost can also put a previously expanded state back on the frontier. If the frontier becomes empty before the search selects a goal, there is no route to a goal.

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

The selected order is $S,P,Q,R,G$. The search first reaches $R$ from $P$ at cost $7$. The route through $Q$ lowers that cost to $3$. From $G$, follow the recorded previous states back to $S$. Reverse this order to get the route $S,Q,R,G$ with cost $5$.

### Estimate versus actual remaining cost

From $Q$, the lowest remaining cost is $2+2=4$. Write this actual minimum as $h^*(Q)$. A heuristic is **admissible** if, at every state $n$, the estimate $h(n)$ is at most the actual minimum $h^*(n)$. At $Q$, $h=4$ meets this condition. The estimate $h=5$ exceeds the minimum. If every $h$ is zero, A* selects routes by path cost alone.

![A shorter estimate bar fits inside the true minimum cost bar.](assets/term-cues/admissible.png)

## Practice

For problems 2 and 3, start at $S$ and use goal $G$. The arrows $S\to P$, $S\to Q$, $Q\to R$, and $R\to G$ cost $2,1,2,2$, in that order. Use $h(Q)=4$, $h(R)=2$, and $h(G)=0$.

1. The frontier holds three routes. Their $(g,h)$ pairs are $U:(5,2)$, $V:(3,5)$, and $W:(4,1)$. List their states in the order that A* selects them. Assume no new routes enter the frontier.
2. Let $P\to R$ cost $1$ and let $h(P)=1$. With the shared data above, trace the frontier until it selects $G$. Break ties in alphabetical order.
3. Let $P\to R$ cost $5$ and let $h(P)=4$. With the shared data above, give the selection order and the route to $G$. Break ties in alphabetical order.
4. A frontier entry has $g=9$ and $h=2$. Two new routes to that state arrive with costs $11$ and then $6$. Give its score after each arrival.
5. The only route from $P$ to goal $G$ uses $P\to R$ at cost $5$ and $R\to G$ at cost $2$. Find $h^*(P)$. Give one estimate that meets the admissibility condition at $P$ and one that exceeds the minimum.
