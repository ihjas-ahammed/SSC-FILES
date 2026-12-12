# Which branch can you skip?

## Previous-year question

Consider the following statement:

In adversarial search, $\alpha$–$\beta$ pruning can be applied to game trees of any depth where $\alpha$ is the $\underline{\quad\mathbf{(m)}\quad}$ value choice we have formed so far at any choice point along the path for the MAX player and $\beta$ is the $\underline{\quad\mathbf{(n)}\quad}$ value choice we have formed so far at any choice point along the path for the MIN player.

Which **ONE** of the following choices of **(m)** and **(n)** makes the above statement valid?

- (A) **(m)** = highest, **(n)** = highest
- (B) **(m)** = lowest, **(n)** = highest
- (C) **(m)** = highest, **(n)** = lowest
- (D) **(m)** = lowest, **(n)** = lowest

## Reading

### Two players, one score

**Adversarial search** compares moves while allowing an opponent to choose the reply. Imagine a board game with no dice or hidden pieces. The players take turns. Both know the rules and see the whole board. A final score of $+1$ means the first player wins, zero means a draw and $-1$ means the first player loses.

![Two players face each other across one shared board.](assets/game.png)

> [check 1] The second player wants the first to lose. Which final score does the second player prefer, $-1$ or $+1$?

A **game tree** shows possible moves from a starting position, the root. Each dot is a position or node. A line runs from a parent to a child, the position after one move. Follow the lines to trace a path. Its depth counts moves. A leaf has no children. In a complete tree, its score gives the outcome.

![Both moves from the root allow two replies each.](assets/tree.png)

> [check 2] A player has two moves. Each move allows two replies and then play ends. How many leaves are there?

**Minimax** assigns each position the score that follows if both players choose optimally. Use the same score throughout. MAX wants it large. MIN wants it small. Start at the leaves. At each parent, ==take the largest child value for MAX and the smallest for MIN==. Pass that value up one level.

![MAX chooses between two MIN positions with leaves 4 and 8, or 2 and 9.](assets/minimax.png)

> [check 3] MAX can offer MIN either $(4,8)$ or $(2,9)$. MIN chooses one number in the offered pair. What score can MAX guarantee?

### Carry two bounds

A bound is a limit on a value. A lower bound tells us what we can guarantee. An upper bound tells us what we cannot exceed. Suppose MAX can already secure 6 by turning left. Even before the right branch is complete, MAX knows the final choice is worth at least 6. Explore one branch down to a leaf before moving sideways. This order keeps the current path clear.

**Alpha** ($\alpha$) records the best guarantee already available to MAX along this path. Start at $-\infty$, below every finite score. When a child at MAX returns a value $v$, keep the larger of the old guarantee and $v$. A worse alternative cannot take the earlier move away.

![A MAX node has an available move worth 6 and a new move worth 4.](assets/alpha.png)

> [check 4] MAX enters with $\alpha=6$ and sees a child worth 4. What is the updated $\alpha$?

**Beta** ($\beta$) records the best ceiling already available to MIN along the path. Start at $+\infty$, above every finite score. At MIN, a smaller child value lowers the ceiling. A larger child value leaves it unchanged. Both symbols refer to choices already available, including choices higher in the tree.

![A MIN node has a ceiling of 9 and sees a new move worth 5.](assets/beta.png)

> [check 5] MIN enters with $\beta=9$ and sees a child worth 5. What is the updated $\beta$?

A **search window** is the interval between the inherited bounds. A child receives the current pair. When the child returns, its parent uses the returned value to update its own bound. !!Do not carry a private bound from one child straight into its sibling.!!

![A shaded interval runs between 3 and 10 with a candidate at 7.](assets/window.png)

> [check 6] With $\alpha=3$ and $\beta=10$, does a score of 7 lie strictly inside the window?

> [look] Why a bound can move only one way
> Let $v$ be the next child value and let a prime mean “after this child”.
> $$\begin{aligned}\alpha'&=\max(\alpha,v)&&\text{keep MAX's better option}\\&\geq\alpha&&\text{old option still available}\\\beta'&=\min(\beta,v)&&\text{keep MIN's better option}\\&\leq\beta&&\text{old option still available}\end{aligned}$$

#### Check answers · Two players, one score

1. $-1$. The score is measured for the first player. A loss for that player suits the second.
2. $4$. Each of the two first moves has two endings.
3. $4$. MIN can force 4 on the left or 2 on the right. MAX prefers 4.

### When the window closes

**Pruning at MIN** skips the replies that cannot improve MAX’s earlier choice. Suppose MAX can secure 7 elsewhere. A MIN reply worth 4 makes this branch worth at most 4. An unseen reply can only maintain or reduce that ceiling.

![MAX has 7 on the left. On the right MIN sees 4 with a reply still hidden.](assets/cutmin.png)

> [check 7] MAX can secure 7. A competing MIN branch has shown 4. Could a remaining reply worth 20 lift this branch above 7?

**Pruning at MAX** reverses the comparison. If MIN can already hold the score to 5 and a competing MAX node reaches 8, the new branch is worth at least 8. MIN can avoid it. This stopping point is a cutoff. Stop as soon as $\alpha\geq\beta$, including equality when only the optimal value matters.

![MIN has 5 on the left. A competing MAX position offers 8 and one unseen move.](assets/cutmax.png)

> [check 8] MIN can choose 5 elsewhere. At a MAX node, the first child is worth 8. How many of its four remaining children must be examined to decide the root value?

> [look] Why one reply can settle a branch
> ![The dashed edge leads to the only unvisited leaf.](assets/prune.png)
> MAX has a move worth $a$. Elsewhere MIN has seen $b$. Write $u$ for an unseen reply and $r$ for the root score. Assume $b\leq a$.
> $$\begin{aligned}\min(b,u)&\leq b&&\text{MIN can choose }b\\&\leq a&&\text{use the given comparison}\\r&=\max(a,\min(b,u))&&\text{MAX chooses a branch}\\&=a&&\text{the alternative cannot win}\end{aligned}$$

**Move ordering** is the sequence in which the search visits children. A strong move early can close the window sooner. Changing the order preserves the minimax value. It can change the amount of work and which equally good move is returned. A cut branch may yield only a bound on its true value.

![The same two replies occur in opposite visit orders.](assets/order.png)

> [check 9] A MIN node inherits $\alpha=6$. Its replies are 9 and 2. Which reply should it visit first to allow an immediate cut?

#### Check answers · Carry two bounds

4. $6$. The update keeps $\max(6,4)$.
5. $5$. The new ceiling is $\min(9,5)$.
6. Yes. The strict inequalities $3<7<10$ both hold.

## Practice

1. ==Back up the scores.== At the root MAX chooses left or right. MIN then chooses one leaf. The left scores are $-3,6,7$. The right scores are $-2,0,5$.  
   a) Find the value at each MIN node.  
   b) Give MAX’s move and the root value.
2. ==Track the window.== A MAX node starts with $\alpha=2$ and $\beta=11$. Its children return 3, 1, 8 and 12 in that order, with a fifth child unseen.  
   a) Record $\alpha$ after each visited child.  
   b) Identify the first cutoff and say whether the fifth child is needed.
3. ==Test equality.== A MIN root has a completed move worth 6. Its other move reaches MAX with children 6, 2 and 9 in that order.  
   a) For the root value alone, which leaves can the search skip?  
   b) If the search stops at the first possible cut, does it know the exact value of the MAX node? Explain.
4. ==Count leaf visits.== MAX has two MIN children. The first has leaves 5 and 8. The second has leaves 9, 3 and 7. Visit the first child completely before the second. Use alpha–beta pruning.  
   a) Count all visited leaves in the stated order.  
   b) Count them when only the second list changes to 3, 9, 7. Compare root values.

#### Check answers · When the window closes

7. No. MIN can still select 4. Even a reply worth 20 cannot remove that option.
8. $0$. MAX already has at least 8. MIN can keep the earlier 5.
9. $2$. This lowers the ceiling below 6 immediately. Seeing 9 first would keep the window open.