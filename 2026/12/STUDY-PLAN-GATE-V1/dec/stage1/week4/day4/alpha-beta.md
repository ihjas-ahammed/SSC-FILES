# Skip what cannot change the answer

## Previous-year question

Consider game trees Tree-1 and Tree-2 as shown. The first level is a MAX agent and the second level is a MIN agent. The value in the square node is the output of the utility function.

![Tree-1: MAX node A has a square child 2 and the MIN node B; B has the square children x and, on a dotted line, 1. Tree-2: MAX node C has the MIN nodes D and E; D has the square children 5 and y; E has the square child 2 and, on a dotted line, a triangle.](assets/exam-trees.png)

For what ranges of $x$ and $y$, the right child of node $B$ and the right child of node $E$ will be pruned by alpha-beta pruning algorithm?

- (A) $x\in[1,\infty)$ and $y\in(-\infty,2]$
- (B) $x\in(-\infty,2]$ and $y\in(-\infty,5]$
- (C) $x\in(-\infty,2]$ and $y\in[2,\infty)$
- (D) $x\in[1,\infty)$ and $y\in(-\infty,5]$

## Reading

### Two players, one value

Two players move in turn. We call them MAX and MIN. A **game tree** is ==a picture of all possible moves: each node is a position of the game, and each line down is one move.== The top node is the *root*. The nodes under a node are its *children*. A node without children is a *leaf*: there the game is over. In the pictures a player's node is a circle and a leaf is a square.

![A node at the top, two nodes under it, and four tiles at the ends.](assets/term-cues/game-tree.jpg)

> [check 1]
> At the root there are 3 moves. After each of them the other player has 2 replies, and then the game is over. How many leaves does the game tree have?
> (a) 5  (b) 3  (c) 6  (d) 9

> [twin 1]
> At the root there are 2 moves. After each of them the other player has 4 replies, and then the game is over. How many leaves does the game tree have?
> (a) 8  (b) 6  (c) 4  (d) 16
> Answer: **(a)** Each of the 2 moves leads to 4 leaves: $2\cdot4=8$.

The **utility** is ==the number at a leaf: the result of the game, seen by MAX.== A large number is good for MAX and bad for MIN. So MAX wants to end at a large number, and MIN wants to end at a small one.

![A path that ends at one square tile with a flag.](assets/term-cues/utility.jpg)

> [check 2]
> The leaves have the utilities 5, −3, 0 and 2. Which one does MIN like most?
> (a) −3  (b) 0  (c) 2  (d) 5

> [twin 2]
> The leaves have the utilities 4, −1, 7 and −6. Which one does MIN like most?
> (a) −1  (b) 4  (c) 7  (d) −6
> Answer: **(d)** MIN wants the smallest utility, and that is −6.

At a **MAX node** it is MAX's turn. ==Its value is the largest value among its children.== At a **MIN node** it is MIN's turn. ==Its value is the smallest value among its children.==

![A node takes the biggest of three tiles.](assets/term-cues/max-node.jpg)

![A node takes the smallest of three tiles.](assets/term-cues/min-node.jpg)

![Two robots: one pulls a bar up, the other pulls it down.](assets/teach-robots.jpg)

> [check 3]
> A MIN node has three leaves with the utilities 7, 3 and 9. What is its value?
> (a) 9  (b) 3  (c) 7  (d) 19

> [twin 3]
> A MIN node has three leaves with the utilities 8, 6 and 11. What is its value?
> (a) 11  (b) 8  (c) 6  (d) 25
> Answer: **(c)** MIN takes the smallest child: $\min(8,6,11)=6$.

The **minimax value** of a node is ==its value when both players play as well as they can.== Work it out from the leaves up to the root: first the lowest circles, then the ones above them.

![A line runs from one leaf through a middle node to the top.](assets/term-cues/minimax-value.jpg)

> [see] From the leaves to the root
> ![A MAX root over two MIN nodes; the leaves are 6, 9 and 4, 8; the MIN values are 6 and 4; the root is 6.](assets/setup-minimax.png)
> <->
> Left MIN node: $\min(6,9)=$ **6**.
>
> Right MIN node: $\min(4,8)=$ **4**.
>
> Root, MAX: $\max(6,4)=$ **6**. MAX plays the left move.

> [check 4]
> The root is a MAX node. Its children are three MIN nodes with these leaves. What is the value of the root?
> | MIN node | Leaves |
> | --- | --- |
> | first | 4, 9 |
> | second | 6, 5 |
> | third | 2, 8 |
> (a) 9  (b) 4  (c) 2  (d) 5

> [twin 4]
> The root is a MAX node. Its children are three MIN nodes with these leaves. What is the value of the root?
> | MIN node | Leaves |
> | --- | --- |
> | first | 3, 10 |
> | second | 7, 9 |
> | third | 1, 12 |
> (a) 12  (b) 7  (c) 3  (d) 1
> Answer: **(b)** The MIN values are 3, 7 and 1. MAX takes the largest: 7.

**The root can also be a MIN node.** Nothing new happens: each level takes its own largest or smallest value.

> [check 5]
> The root is a MIN node. Its children are two MAX nodes with the leaves 3, 8 and 5, 1. What is the value of the root?
> (a) 1  (b) 8  (c) 5  (d) 3

> [twin 5]
> The root is a MIN node. Its children are two MAX nodes with the leaves 2, 6 and 9, 4. What is the value of the root?
> (a) 6  (b) 9  (c) 2  (d) 4
> Answer: **(a)** The MAX values are 6 and 9. MIN takes the smallest: 6.

### The bound that decides

You read the tree from left to right. Often you can stop early, because the rest cannot change the value of the root. For this you carry a bound with you. **Alpha**, written $\alpha$, is ==the best value that MAX already has for sure on the way to this node.== At the start MAX has nothing, so $\alpha=-\infty$. Alpha can only rise.

![A shelf at a middle height that a strong stand holds from below.](assets/term-cues/alpha.jpg)

> [look] Why MIN's node can be left early
> Suppose that a move on the left already gives MAX the value $\qa{\alpha}$. Let $B$ be a MIN node, and let its first child have the value $\qb{x}$. MIN takes the smallest child, so
> $$\text{value}(B)\le\qb{x}.$$
> Now suppose that $\qb{x}\le\qa{\alpha}$. Then $\text{value}(B)\le\qa{\alpha}$ too. The root takes the larger of the two moves:
> $$\text{root}=\max(\qa{\alpha},\,\text{value}(B))=\qa{\alpha}.$$
> This holds whatever the other children of $B$ are. So they need no look.
> <->
> ![A MAX root with the left child 10 and the MIN node B; the first child of B is 7; the line to the next child is cut.](assets/setup-cut.png)
> <#>
> MAX has [[a:10]]. The first child of $B$ is [[b:7]], so $B$ is at most [[b:7]]. A next child 12 leaves $B=7$, and a next child 2 makes $B=2$. The root is [[a:10]] both times.
>
> One small child is enough to make $B$ useless for MAX.

> [check 6]
> The root is a MAX node, and its left child has the value 7. The next child is the MIN node $B$, and the first child of $B$ is 5. What is certain about the value of $B$?
> (a) It is at most 5  (b) It is exactly 5  (c) It is at least 5  (d) It is at least 7

> [twin 6]
> The root is a MAX node, and its left child has the value 4. The next child is the MIN node $B$, and the first child of $B$ is 9. What is certain about the value of $B$?
> (a) It is at least 9  (b) It is exactly 9  (c) It is at most 9  (d) It is at most 4
> Answer: **(c)** MIN takes the smallest child, so $B$ can only be 9 or less. Here 9 is above 4, so $B$ may still help MAX, and the search goes on.

**Pruning** means: ==a child and everything under it is not looked at, because it cannot change the value of the root.== The rule at a MIN node: **stop as soon as its value so far is less than or equal to $\alpha$.** An equal value is enough to stop, because an equal move does not improve the root.

![Scissors cut off one branch of a small tree.](assets/term-cues/pruning.jpg)

![A gate closes the way to the right branch; everything behind it is grey.](assets/teach-gate.jpg)

> [graph] cut The value of the root, when B has the children x and v

> [check 7]
> $\alpha=4$ at a MIN node. Its children are 9, 3, 6 and 1, from left to right. How many of these children are pruned?
> (a) 1  (b) 2  (c) 3  (d) 0

> [twin 7]
> $\alpha=5$ at a MIN node. Its children are 8, 7, 5 and 2, from left to right. How many of these children are pruned?
> (a) 2  (b) 3  (c) 0  (d) 1
> Answer: **(d)** 8 and 7 are above 5. The third child makes the value so far 5, and $5\le5$, so the search stops. Only the last child is pruned.

**The mirror image for MIN.** **Beta**, written $\beta$, is ==the best (smallest) value that MIN already has for sure on the way to this node.== At the start $\beta=+\infty$. The rule at a MAX node: **stop as soon as its value so far is greater than or equal to $\beta$.**

![A shelf at a middle height that two strings hold from above.](assets/term-cues/beta.jpg)

> [check 8]
> $\beta=6$ at a MAX node. Its children are 2, 7, 4 and 9, from left to right. How many of these children are pruned?
> (a) 0  (b) 1  (c) 3  (d) 2

> [twin 8]
> $\beta=5$ at a MAX node. Its children are 6, 1, 8 and 3, from left to right. How many of these children are pruned?
> (a) 2  (b) 3  (c) 1  (d) 0
> Answer: **(b)** The first child already gives $6\ge5$, so the other three children are pruned.

> [check 9 msq]
> The root is a MAX node, and its first child has the value 8. The second child is the MIN node $B$ with three children, and the first of them is 3. Which statements are true?
> (a) $B$ is at most 3.  (b) $B$ is exactly 3.  (c) The other two children of $B$ are pruned.  (d) The root is less than 8.

> [twin 9]
> The root is a MAX node, and its first child has the value 2. The second child is the MIN node $B$ with three children, and the first of them is 7. Which statements are true?
> (a) $B$ is at least 7.  (b) $B$ is at most 7.  (c) The other two children of $B$ are pruned.  (d) The second child of $B$ is looked at.
> Answer: **(b), (d)** MIN can only go down from 7. Because $7>2$, there is no cut, and the second child of $B$ is looked at.

#### Check answers · Two players, one value

1. **(c)** Each of the 3 moves leads to 2 leaves: $3\cdot2=6$.
2. **(a)** MIN wants the smallest utility, and that is −3.
3. **(b)** MIN takes the smallest child: $\min(7,3,9)=3$.
4. **(d)** The MIN values are 4, 5 and 2. MAX takes the largest: 5.
5. **(c)** The MAX values are 8 and 5. MIN takes the smallest: 5.

### Which values of a leaf give a cut

Sometimes one leaf is a letter, and the question is: for which values of the letter is there a cut? The answer is a set of numbers. $(-\infty,3]$ is the set of all numbers that are 3 or less. $[3,\infty)$ is the set of all numbers that are 3 or more. The square bracket says that 3 itself belongs to the set.

> [check 10]
> Which set holds exactly the numbers $y$ with $y\ge4$?
> (a) $(-\infty,4]$  (b) $[4,\infty)$  (c) $(4,\infty)$  (d) $(-\infty,4)$

> [twin 10]
> Which set holds exactly the numbers $y$ with $y\le-1$?
> (a) $[-1,\infty)$  (b) $(-\infty,-1)$  (c) $(-1,\infty)$  (d) $(-\infty,-1]$
> Answer: **(d)** All numbers up to $-1$, and $-1$ itself belongs to the set.

A **subtree** is ==a node together with everything under it.== In a picture it is often a triangle: what is inside does not matter for the question. A dotted line marks the child that may be pruned.

![A node with one tile and one big closed triangle.](assets/term-cues/subtree.jpg)

**Case 1: the letter is the first child of the MIN node.** Then $\alpha$ is a known number, and the cut comes when the letter is small: $x\le\alpha$.

> [check 11]
> The root is a MAX node, and its left child is a leaf with the value 6. Its right child is the MIN node $B$ with the children $x$ (first) and 8. For which $x$ is the child 8 pruned?
> (a) $(-\infty,6]$  (b) $[6,\infty)$  (c) $(-\infty,8]$  (d) $[8,\infty)$

> [twin 11]
> The root is a MAX node, and its left child is a leaf with the value 3. Its right child is the MIN node $B$ with the children $x$ (first) and 5. For which $x$ is the child 5 pruned?
> (a) $[3,\infty)$  (b) $(-\infty,5]$  (c) $(-\infty,3]$  (d) $[5,\infty)$
> Answer: **(c)** $\alpha=3$ when $B$ begins. The cut comes when $x\le3$. The value of the pruned child plays no part.

**Case 2: the letter is on the left and decides $\alpha$.** Then $\alpha$ itself depends on the letter. Work out $\alpha$ first, then ask for the cut.

> [look] The letter stands in the first MIN node
> Let the first MIN node have the leaves $\qd{k}$ and $\qb{y}$, and let $\qc{c}$ be the first child of the second MIN node. The first MIN node gives MAX
> $$\qa{\alpha}=\min(\qd{k},\qb{y}).$$
> The second node is cut when $\qc{c}\le\qa{\alpha}$, that is, when
> $$\qc{c}\le\min(\qd{k},\qb{y}).$$
> A number is below the smaller of two numbers exactly when it is below both. So the condition is
> $$\qc{c}\le\qd{k}\quad\text{and}\quad\qc{c}\le\qb{y}.$$
> <->
> ![A MAX root over two MIN nodes; the left one has the leaves 15 and y; the right one has the first leaf 8 and a triangle on a dotted line.](assets/setup-unknown.png)
> <#>
> $k=$ [[d:15]] and $c=$ [[c:8]]. For [[b:y = 11]]: $\alpha=$ [[a:11]], and $8\le11$, so the triangle is pruned. For [[b:y = 3]]: $\alpha=$ [[a:3]], and $8>3$, so it is not.
>
> $8\le15$ is always true, so only $y\ge8$ is left: a **large** $y$ gives the cut.

> [check 12]
> The root is a MAX node with two MIN children. The first MIN node has the leaves 8 and $y$. The second MIN node has the first child 5 and then a subtree. For which $y$ is the subtree pruned?
> (a) $(-\infty,5]$  (b) $(-\infty,8]$  (c) $[8,\infty)$  (d) $[5,\infty)$

> [twin 12]
> The root is a MAX node with two MIN children. The first MIN node has the leaves 7 and $y$. The second MIN node has the first child 3 and then a subtree. For which $y$ is the subtree pruned?
> (a) $[3,\infty)$  (b) $(-\infty,3]$  (c) $[7,\infty)$  (d) $(-\infty,7]$
> Answer: **(a)** $\alpha=\min(7,y)$. The cut needs $3\le7$ (true) and $3\le y$.

> [check 13]
> The root is a MAX node with two MIN children. The first MIN node has the leaves 4 and $y$. The second MIN node has the first child 6 and then a subtree. For which $y$ is the subtree pruned?
> (a) $[6,\infty)$  (b) $[4,\infty)$  (c) for no value of $y$  (d) for every value of $y$

> [twin 13]
> The root is a MAX node with two MIN children. The first MIN node has the leaves 2 and $y$. The second MIN node has the first child 5 and then a subtree. For which $y$ is the subtree pruned?
> (a) $[2,\infty)$  (b) for no value of $y$  (c) $[5,\infty)$  (d) for every value of $y$
> Answer: **(b)** $\alpha=\min(2,y)$ is never more than 2. The cut needs $5\le\alpha$, and that cannot happen.

**The mirror image again.** Under a MIN root the letter must be **large** to cut a MAX node: $x\ge\beta$.

> [check 14]
> The root is a MIN node, and its left child is a leaf with the value 5. Its right child is a MAX node with the children $x$ (first) and then a subtree. For which $x$ is the subtree pruned?
> (a) $(-\infty,5]$  (b) $[5,\infty)$  (c) for no value of $x$  (d) for every value of $x$

> [twin 14]
> The root is a MIN node, and its left child is a leaf with the value 2. Its right child is a MAX node with the children $x$ (first) and then a subtree. For which $x$ is the subtree pruned?
> (a) $(-\infty,2]$  (b) for no value of $x$  (c) $[2,\infty)$  (d) for every value of $x$
> Answer: **(c)** $\beta=2$ when the MAX node begins. The cut comes when $x\ge2$.

```python
# alpha-beta on a tree of lists: a number is a leaf; change the tree and run it again
inf = float("inf")
seen = []
def value(node, is_max, alpha, beta):
    if not isinstance(node, list):
        seen.append(node)                 # this leaf is looked at
        return node
    best = -inf if is_max else inf
    for child in node:
        v = value(child, not is_max, alpha, beta)
        if is_max:
            best = max(best, v)
            alpha = max(alpha, best)
        else:
            best = min(best, v)
            beta = min(beta, best)
        if beta <= alpha:                 # the cut
            break
    return best
tree = [[9, 6], [4, 7], [8, 5, 3]]        # a MAX root over three MIN nodes
print("root:", value(tree, True, -inf, inf), " leaves looked at:", seen)
```

#### Check answers · The bound that decides

6. **(a)** MIN takes the smallest child, so $B$ can only be 5 or less. MAX already has 7, so $B$ is of no use.
7. **(b)** 9 is above 4. The second child makes the value so far 3, and $3\le4$, so the search stops. The last two children are pruned.
8. **(d)** 2 is below 6. The second child gives $7\ge6$, so the last two children are pruned.
9. **(a), (c)** MIN can only go down from 3. Because $3\le8$, the rest of $B$ is pruned. The value of $B$ may be lower than 3. The root is at least 8, because MAX already has 8.

## Practice

1. [NAT] The root of a game tree is a MAX node. Its three children are MIN nodes with the leaves shown, from left to right. Alpha-beta pruning looks at the tree from left to right. The number of leaves that are **not** looked at is ______ .
   | MIN node | Leaves |
   | --- | --- |
   | first | 5, 8, 6 |
   | second | 4, 9, 7 |
   | third | 7, 6, 3 |
   Answer: 2
   Hint: Go node by node from the left and write α after each node. A node stops at the first leaf that is at most α.
   Solution: **First node.** All three leaves are read, and its value is $\min(5,8,6)=5$. So $\alpha=5$. **Second node.** The first leaf is $4\le5$: cut, and 9 and 7 are not looked at. **Third node.** $7>5$, $6>5$, and then $3\le5$, but no leaf is left to skip. **Count.** The number of skipped leaves is $\mathbf{2}$.
1b. [NAT] The root of a game tree is a MAX node. Its three children are MIN nodes with the leaves shown, from left to right. Alpha-beta pruning looks at the tree from left to right. The number of leaves that are **not** looked at is ______ .
   | MIN node | Leaves |
   | --- | --- |
   | first | 3, 7, 4 |
   | second | 6, 2, 9 |
   | third | 1, 8, 5 |
   Answer: 3
   Solution: **First node.** Its value is $\min(3,7,4)=3$, so $\alpha=3$. **Second node.** $6>3$, then $2\le3$: cut, and 9 is not looked at. **Third node.** $1\le3$: cut, and 8 and 5 are not looked at. **Count.** $1+2=\mathbf{3}$.
2. [MCQ] The root is a MAX node with two MIN children. The first MIN node has the leaves 6, $x$ and 9. The second MIN node has the first leaf 4 and then more leaves. For which values of $x$ are the other leaves of the second MIN node pruned by alpha-beta pruning (left to right)?
   (A) $x\in(-\infty,4]$
   (B) $x\in[6,\infty)$
   (C) $x\in(-\infty,6]$
   (D) $x\in[4,\infty)$
   Answer: D
   Hint: First write the value of the first MIN node with $x$ in it. That value is α.
   Solution: **Alpha.** The first node has the value $\min(6,x,9)=\min(6,x)$, and this is $\alpha$. **Cut.** The first leaf 4 cuts when $4\le\min(6,x)$. $4\le6$ is true, so the condition is $x\ge4$. Answer **(D)**.
2b. [MCQ] The root is a MAX node with two MIN children. The first MIN node has the leaves 9, $x$ and 7. The second MIN node has the first leaf 5 and then more leaves. For which values of $x$ are the other leaves of the second MIN node pruned by alpha-beta pruning (left to right)?
   (A) $x\in[5,\infty)$
   (B) $x\in(-\infty,5]$
   (C) $x\in[7,\infty)$
   (D) $x\in(-\infty,7]$
   Answer: A
   Solution: **Alpha.** $\alpha=\min(9,x,7)=\min(7,x)$. **Cut.** $5\le\min(7,x)$. $5\le7$ is true, so the condition is $x\ge5$. Answer **(A)**.
3. [MSQ] The root is a **MIN** node with two MAX children. The first MAX node has the leaves 3 and 7. The second MAX node has the leaves $z$, 2 and 9, from left to right. Alpha-beta pruning goes from left to right. Which of the following statements is/are correct?
   (A) For $z=5$ the leaves 2 and 9 are pruned
   (B) For $z=7$ the leaves 2 and 9 are pruned
   (C) For $z=8$ the value of the root is 8
   (D) For every $z$ the value of the root is 7
   Answer: B, D
   Hint: The root is a MIN node, so carry β, the best value MIN has. A MAX node stops when its value reaches β.
   Solution: **Beta.** The first MAX node has the value 7, so $\beta=7$. **Cut** in the second MAX node: when $z\ge7$. **(A)** $5<7$, no cut: false. **(B)** $7\ge7$, cut: true. **(C)** MIN takes the 7, not the 8: false. **(D)** The second node has a value of at least 9 when all its leaves are read, and at least 7 when it is cut. MIN takes the first node: true. Answer **(B), (D)**.
3b. [MSQ] The root is a **MIN** node with two MAX children. The first MAX node has the leaves 4 and 1. The second MAX node has the leaves $z$, 3 and 6, from left to right. Alpha-beta pruning goes from left to right. Which of the following statements is/are correct?
   (A) For $z=4$ the leaves 3 and 6 are pruned
   (B) For $z=2$ the leaves 3 and 6 are pruned
   (C) For every $z$ the value of the root is 4
   (D) For $z=9$ the value of the root is 9
   Answer: A, C
   Solution: **Beta.** The first MAX node has the value 4, so $\beta=4$. **Cut** when $z\ge4$. **(A)** $4\ge4$, cut: true. **(B)** $2<4$, no cut: false. **(C)** The second node is worth at least 6 without a cut and at least 4 with a cut, so MIN takes 4: true. **(D)** MIN takes 4, not 9: false. Answer **(A), (C)**.
4. [NAT] The root is a MAX node with 4 MIN children, and each MIN node has 5 leaves. All leaves have different utilities. If the children stand in the best possible order for alpha-beta pruning, the number of leaves that are looked at is ______ .
   Answer: 8
   Hint: The first MIN node has no bound yet. In the best order, how many leaves does each later node need?
   Solution: **First MIN node.** There is no bound yet, so all 5 leaves are read. **The best order** puts the best MIN node first, and in each other node a leaf below $\alpha$ first. **Other MIN nodes.** One leaf is enough for the cut: $3\cdot1=3$ leaves. **Count.** $5+3=\mathbf{8}$ of the 20 leaves.
4b. [NAT] The root is a MAX node with 3 MIN children, and each MIN node has 7 leaves. All leaves have different utilities. If the children stand in the best possible order for alpha-beta pruning, the number of leaves that are looked at is ______ .
   Answer: 9
   Solution: **First MIN node.** All 7 leaves are read. **Other MIN nodes** in the best order: one leaf each, $2\cdot1=2$. **Count.** $7+2=\mathbf{9}$ of the 21 leaves.

#### Check answers · Which values of a leaf give a cut

10. **(b)** All numbers from 4 upwards, and 4 itself belongs to the set.
11. **(a)** $\alpha=6$ when $B$ begins. The cut comes when $x\le6$. The value of the pruned child plays no part.
12. **(d)** $\alpha=\min(8,y)$. The cut needs $5\le8$ (true) and $5\le y$.
13. **(c)** $\alpha=\min(4,y)$ is never more than 4. The cut needs $6\le\alpha$, and that cannot happen.
14. **(b)** $\beta=5$ when the MAX node begins. The cut comes when $x\ge5$.
