# The best move is the one with the least bad reply

## Previous-year question

Consider the game tree for a two-player turn-taking minimax game as shown in the figure. The value of a terminal node represents the utility of the game state if the game ends there. The numbers written next to the edges denote the strategies.

There are two players MAX and MIN. At any particular state of the game, MAX prefers to move to a state of maximum value. On the other hand, MIN prefers to move to a state of minimum value.

Suppose MAX starts the game at the root and has three strategies: 1, 2 and 3. Next, MIN plays and also has three strategies: 1, 2 and 3. The game ends there. Both players always take optimal strategies throughout the game.

![MAX root with three moves to three MIN nodes; the leaves are 8, 6, −1, then 1, 5, 7, then −4, −3, −12.](assets/gate-tree.png)

At the root, the best strategy for MAX is ______ . (Answer in integer)

## Reading

### The question asks for a move

MAX wants the game to end at a large number, MIN at a small one. MAX moves first and MIN answers. The moves of each player have numbers: 1, 2, 3.

A **strategy** at the root is here ==the number of the move, not the number at the end of the game.== So "best strategy 3" can belong to a result of 4 points.

![A signpost with three arms; one arm is coloured.](assets/term-cues/strategy.jpg)

> [check 1]
> MAX's moves 1, 2 and 3 lead to positions with the values 4, 7 and 2. What is the best strategy for MAX?
> (a) 7  (b) 2  (c) 3  (d) 1

> [twin 1]
> MAX's moves 1, 2 and 3 lead to positions with the values 5, 1 and 9. What is the best strategy for MAX?
> (a) 9  (b) 1  (c) 2  (d) 3
> Answer: **(d)** The largest value is 9, and move 3 leads to it.

When each player moves once, the tree fits into a table. The **move table** has ==one row for each move of MAX and one column for each reply of MIN; the cell holds the result.==

![A board with three rows and three columns of number tiles.](assets/term-cues/move-table.jpg)

> [see] The tree as a table
> | MAX ↓ MIN → | 1 | 2 | 3 |
> | --- | --- | --- | --- |
> | **1** | 7 | 2 | 9 |
> | **2** | 8 | −1 | 3 |
> | **3** | 4 | 6 | 5 |
> <->
> MAX chooses the **row**. After that, MIN chooses the **cell** in this row.
>
> MAX plays 2, MIN replies 1: the game ends at 8.

> [check 2]
> Look at the move table above. MAX plays 1 and MIN replies 3. What is the result?
> (a) 4  (b) 2  (c) 8  (d) 9

> [twin 2]
> Look at the move table above. MAX plays 3 and MIN replies 2. What is the result?
> (a) 6  (b) −1  (c) 5  (d) 2
> Answer: **(a)** Row 3, column 2: 6.

The **worst reply** to a move is ==the reply of MIN that gives the smallest result in this row.== It is the worst one for MAX, and so the best one for MIN.

![A row of three tiles; a hand takes the smallest one.](assets/term-cues/worst-reply.jpg)

> [check 3]
> The replies 1, 2 and 3 to a move give the results 6, −2 and 4. Which reply is the worst one for MAX?
> (a) −2  (b) 1  (c) 2  (d) 3

> [twin 3]
> The replies 1, 2 and 3 to a move give the results 4, 9 and −5. Which reply is the worst one for MAX?
> (a) 1  (b) 3  (c) 2  (d) −5
> Answer: **(b)** The smallest result is −5, and reply 3 gives it.

The **guaranteed value** of a move is ==the smallest number in its row: MAX gets at least this much, whatever MIN does.==

![A safety net under a row of steps.](assets/term-cues/guaranteed-value.jpg)

> [check 4]
> The replies to a move give the results 10, 3 and 12. What is the guaranteed value of the move?
> (a) 3  (b) 12  (c) 10  (d) 25

> [twin 4]
> The replies to a move give the results 5, 11 and 7. What is the guaranteed value of the move?
> (a) 11  (b) 7  (c) 5  (d) 23
> Answer: **(c)** The smallest number in the row is 5.

### First the rows, then the column of minima

The **best strategy** of MAX is ==the row with the largest guaranteed value.== So the work has two steps: write the smallest number beside each row, then take the largest of these numbers and read its **row number**.

![Three rows with a small flag at the end; the highest flag is coloured.](assets/term-cues/best-strategy.jpg)

The **value of the game** is ==the result when both players play as well as they can: the largest guaranteed value.== It is a number of points. The best strategy is the number of a row.

![A small cup on a stand holds one ball.](assets/term-cues/value-of-the-game.jpg)

> [look] Row minima, then the largest one
> Let MAX choose row $i$, and let $\qa{m_i}$ be the smallest number of this row. MIN chooses the cell, and MIN takes the smallest one. So row $i$ is worth exactly
> $$\qa{m_i}=\min_j u_{ij}.$$
> MAX knows this before the move, and picks the row where this number is largest:
> $$\qd{v}=\max_i\,\qa{m_i}=\max_i\,\min_j u_{ij}.$$
> <->
> ![The move table with the smallest number of each row framed and written at the right.](assets/setup-minima.png)
> <#>
> The rows 16, 12, 14 and 22, 9, 15 and 13, 11, 18 have the minima [[a:12]], [[b:9]] and [[c:11]]. The value is [[a:12]] and the strategy is [[d:1]]. The 22 stands in row 2, but MIN does not give it.
>
> Read once more whether the question wants the **value** or the **strategy**.

![Three doors; behind each door stands the smallest prize in front.](assets/teach-doors.jpg)

> [check 5]
> What is the best strategy for MAX?
>
> | move | reply 1 | reply 2 |
> | --- | --- | --- |
> | 1 | 5 | 9 |
> | 2 | 6 | 7 |
> | 3 | 3 | 20 |
>
> (a) 1  (b) 6  (c) 2  (d) 3

> [twin 5]
> What is the best strategy for MAX?
>
> | move | reply 1 | reply 2 |
> | --- | --- | --- |
> | 1 | 8 | 2 |
> | 2 | 4 | 12 |
> | 3 | 5 | 6 |
>
> (a) 3  (b) 2  (c) 1  (d) 5
> Answer: **(a)** The row minima are 2, 4 and 5. The largest is 5, in row 3.

The **line of best play** is ==the moves that are really played when both players play as well as they can.== It starts with the best strategy, and then comes the worst reply to it.

![One coloured path through a small tree.](assets/term-cues/line-of-best-play.jpg)

> [check 6]
> Which moves are played when both players play as well as they can?
>
> | move | reply 1 | reply 2 |
> | --- | --- | --- |
> | 1 | 5 | 9 |
> | 2 | 6 | 7 |
> | 3 | 3 | 20 |
>
> (a) MAX 2, then MIN 1  (b) MAX 2, then MIN 2  (c) MAX 3, then MIN 2  (d) MAX 1, then MIN 1

> [twin 6]
> Which moves are played when both players play as well as they can?
>
> | move | reply 1 | reply 2 |
> | --- | --- | --- |
> | 1 | 8 | 2 |
> | 2 | 4 | 12 |
> | 3 | 5 | 6 |
>
> (a) MAX 2, then MIN 2  (b) MAX 1, then MIN 2  (c) MAX 3, then MIN 2  (d) MAX 3, then MIN 1
> Answer: **(d)** Row 3 has the largest minimum, 5, and reply 1 gives this 5.

> [check 7]
> MAX simply plays the row that holds the largest number of the whole table. What does MAX forget?
> (a) Results can be negative.  (b) MIN chooses the reply.  (c) MAX moves first.  (d) The game ends after two moves.

> [twin 7]
> MAX simply plays the row with the largest sum. Why can this be wrong?
> (a) The sum must be divided by 2.  (b) Negative numbers do not count.  (c) MIN gives only one of the replies, the worst one.  (d) The columns must be added.
> Answer: **(c)** A large number that MIN never chooses still makes the sum large.

> [check 8 msq]
> Both players play as well as they can. Which statements are true?
>
> | move | reply 1 | reply 2 |
> | --- | --- | --- |
> | 1 | 3 | 8 |
> | 2 | 5 | 4 |
> | 3 | −2 | 15 |
>
> (a) The best strategy is 2.  (b) The best strategy is 3.  (c) The value of the game is 4.  (d) The worst reply to move 1 is reply 2.

> [twin 8]
> Both players play as well as they can. Which statements are true?
>
> | move | reply 1 | reply 2 |
> | --- | --- | --- |
> | 1 | 6 | 1 |
> | 2 | 2 | 9 |
> | 3 | 0 | 7 |
>
> (a) The value of the game is 1.  (b) The best strategy is 2.  (c) The worst reply to move 3 is reply 1.  (d) The best strategy is 1.
> Answer: **(b), (c)** The row minima are 1, 2 and 0. The largest is 2, in row 2. In row 3 the smallest number is 0, from reply 1.

#### Check answers · The question asks for a move

1. **(b)** The largest value is 7, and move 2 leads to it.
2. **(d)** Row 1, column 3: 9.
3. **(c)** The smallest result is −2, and reply 2 gives it.
4. **(a)** The smallest number in the row is 3.

### Another opponent, another first player

The best strategy depends on how the other player chooses. A **random opponent** ==takes every reply with the same probability, without looking at the result.== Against such a player MAX should compare the **means** of the rows, not their minima.

![A die is thrown to choose one of the tiles.](assets/term-cues/random-opponent.jpg)

> [graph] opponent The best row against two opponents

> [check 9]
> MIN is replaced by a random opponent. Which move has the largest mean result?
>
> | move | reply 1 | reply 2 |
> | --- | --- | --- |
> | 1 | 5 | 9 |
> | 2 | 6 | 7 |
> | 3 | 3 | 20 |
>
> (a) 1  (b) 2  (c) 1 and 2 together  (d) 3

> [twin 9]
> MIN is replaced by a random opponent. Which move has the largest mean result?
>
> | move | reply 1 | reply 2 |
> | --- | --- | --- |
> | 1 | 8 | 2 |
> | 2 | 4 | 12 |
> | 3 | 5 | 6 |
>
> (a) 1  (b) 2  (c) 3  (d) All are equal
> Answer: **(b)** The means are 5, 8 and 5.5.

> [check 10]
> MAX plays the best strategy, but MIN makes a mistake. What can you say about the result?
> (a) It is at least the value of the game.  (b) It is below the value of the game.  (c) It is 0.  (d) It is always the largest number of the table.

> [twin 10]
> MAX plays a move with a smaller guaranteed value than the best one, and MIN gives the worst reply. What can you say about the result?
> (a) It is above the value of the game.  (b) It is equal to the value of the game.  (c) It is below the value of the game.  (d) It is the mean of the row.
> Answer: **(c)** The result is the guaranteed value of this move, and that is smaller.

**If MIN moves first**, turn everything round. MAX then gives the reply, so each row is worth its **largest** number, and MIN plays the row where this number is smallest.

> [check 11]
> MIN moves first and MAX replies. What is the best strategy for MIN?
>
> | move of MIN | reply 1 | reply 2 |
> | --- | --- | --- |
> | 1 | 4 | 9 |
> | 2 | 6 | 7 |
> | 3 | 2 | 11 |
>
> (a) 1  (b) 3  (c) 2  (d) 7

> [twin 11]
> MIN moves first and MAX replies. What is the best strategy for MIN?
>
> | move of MIN | reply 1 | reply 2 |
> | --- | --- | --- |
> | 1 | 5 | 3 |
> | 2 | 8 | 1 |
> | 3 | 4 | 6 |
>
> (a) 2  (b) 3  (c) 5  (d) 1
> Answer: **(d)** The row maxima are 5, 8 and 6. The smallest is 5, in row 1.

Some moves need no calculation. A **dominated move** is ==a move whose result is never better than that of another move, and worse for at least one reply.== MAX can cross it out.

![Two rows of bars; each bar of the lower row is not higher than the one above it.](assets/term-cues/dominated-move.jpg)

> [check 12]
> The replies 1, 2, 3 give 4, 6, 5 for move 1 and 3, 6, 2 for move 2. Which move of MAX is dominated?
> (a) Move 1  (b) Move 2  (c) Both moves  (d) Neither move

> [twin 12]
> The replies 1, 2 give 2, 9 for move 1 and 5, 4 for move 2. Which move of MAX is dominated?
> (a) Neither move  (b) Move 1  (c) Move 2  (d) Both moves
> Answer: **(a)** Move 2 is better for reply 1, and move 1 is better for reply 2.

> [check 13]
> Every result in the table gets 10 points more. What happens?
> (a) The best strategy changes.  (b) The value of the game stays the same.  (c) MIN gets a new worst reply.  (d) The best strategy stays, and the value is 10 larger.

> [twin 13]
> Every result in the table is doubled. What happens?
> (a) The value of the game stays the same.  (b) The best strategy stays, and the value is doubled.  (c) The best strategy changes.  (d) MIN gets a new worst reply.
> Answer: **(b)** The order of the numbers does not change, so the same cells are chosen.

#### Check answers · First the rows, then the column of minima

5. **(c)** The row minima are 5, 6 and 3. The largest is 6, in row 2.
6. **(a)** Row 2 has the largest minimum, 6, and reply 1 gives this 6.
7. **(b)** MIN will not play the reply that leads to the largest number.
8. **(a), (c)** The row minima are 3, 4 and −2. The largest is 4, in row 2. The worst reply to move 1 is reply 1.

## Practice

1. [NAT] MAX moves first and has the strategies 1 to 4. MIN then replies with 1, 2 or 3, and the game ends. The results are given. The best strategy for MAX is ______ .

   | move | reply 1 | reply 2 | reply 3 |
   | --- | --- | --- | --- |
   | 1 | −3 | 5 | 2 |
   | 2 | 4 | −6 | 9 |
   | 3 | 0 | 1 | −2 |
   | 4 | 8 | −5 | 7 |

   Answer: 3
   Hint: MIN chooses the cell after MAX chose the row. Write one number beside each row.
   Solution: **Row minima.** −3, −6, −2, −5. **Largest one.** −2, in row 3. The best strategy is $\mathbf{3}$. The value of the game is −2.
1b. [NAT] MAX moves first and has the strategies 1 to 4. MIN then replies with 1, 2 or 3, and the game ends. The results are given. The best strategy for MAX is ______ .

   | move | reply 1 | reply 2 | reply 3 |
   | --- | --- | --- | --- |
   | 1 | 5 | 3 | −1 |
   | 2 | 2 | −4 | 6 |
   | 3 | −7 | 9 | 8 |
   | 4 | 1 | −2 | 0 |

   Answer: 1
   Solution: **Row minima.** −1, −4, −7, −2. **Largest one.** −1, in row 1. The best strategy is $\mathbf{1}$. The value of the game is −1.
2. [NAT] MAX plays as well as possible in both cases. Let $a$ be the largest mean result against a random opponent who takes both replies with the same probability, and let $b$ be the value of the game against MIN. Then $a-b$ is ______ .

   | move | reply 1 | reply 2 |
   | --- | --- | --- |
   | 1 | 10 | 0 |
   | 2 | 4 | 5 |
   | 3 | 3 | 8 |

   Answer: 1.5
   Hint: Work out the two numbers separately: one uses the mean of each row, the other the smallest number of each row.
   Solution: **Means.** 5, 4.5, 5.5, so $a=5.5$. **Minima.** 0, 4, 3, so $b=4$. **Difference.** $5.5-4=\mathbf{1.5}$.
2b. [NAT] MAX plays as well as possible in both cases. Let $a$ be the largest mean result against a random opponent who takes both replies with the same probability, and let $b$ be the value of the game against MIN. Then $a-b$ is ______ .

   | move | reply 1 | reply 2 |
   | --- | --- | --- |
   | 1 | 12 | 2 |
   | 2 | 6 | 5 |
   | 3 | 1 | 9 |

   Answer: 2
   Solution: **Means.** 7, 5.5, 5, so $a=7$. **Minima.** 2, 5, 1, so $b=5$. **Difference.** $7-5=\mathbf{2}$.
3. [MSQ] MAX moves first, MIN replies. One result is the unknown integer $x$. Which of the following statements is/are correct?

   | move | reply 1 | reply 2 |
   | --- | --- | --- |
   | 1 | 5 | 8 |
   | 2 | $x$ | 6 |
   | 3 | 4 | 9 |

   (A) For $x=7$ the best strategy is 2
   (B) For $x=3$ the best strategy is 1
   (C) For some $x$ the value of the game is 7
   (D) For no $x$ is 3 the best strategy
   Answer: A, B, D
   Hint: Write the smallest number of each row. Row 2 depends on $x$: what is the largest value that its minimum can take?
   Solution: **Row minima.** 5, $\min(x,6)$, 4. **(A)** $\min(7,6)=6>5$: true. **(B)** 5, 3, 4: row 1, true. **(C)** $\min(x,6)$ is at most 6: false. **(D)** Row 1 always gives 5, and row 3 only 4: true. Answer **(A), (B), (D)**.
3b. [MSQ] MAX moves first, MIN replies. One result is the unknown integer $x$. Which of the following statements is/are correct?

   | move | reply 1 | reply 2 |
   | --- | --- | --- |
   | 1 | 3 | 7 |
   | 2 | 9 | 2 |
   | 3 | $x$ | 5 |

   (A) For $x=4$ the best strategy is 3
   (B) For $x=1$ the best strategy is 2
   (C) For every $x$ the value of the game is at least 3
   (D) For some $x$ the value of the game is 6
   Answer: A, C
   Solution: **Row minima.** 3, 2, $\min(x,5)$. **(A)** $\min(4,5)=4$ is the largest: true. **(B)** 3, 2, 1: row 1, false. **(C)** Row 1 alone guarantees 3: true. **(D)** The value is at most 5: false. Answer **(A), (C)**.
4. [MCQ] MAX moves, then MIN replies, then MAX moves once more. The last results are given. What does MAX play first, and what is the value of the game?

   | first move | reply 1 | reply 2 |
   | --- | --- | --- |
   | 1 | 2 or 7 | 4 or 1 |
   | 2 | 5 or 6 | 9 or 3 |

   (A) Move 1, value 7
   (B) Move 2, value 9
   (C) Move 2, value 6
   (D) Move 1, value 4
   Answer: C
   Hint: Start at the last move and go up: at each level ask who chooses there.
   Solution: **Last move, MAX.** Row 1: 7 and 4. Row 2: 6 and 9. **Reply, MIN.** Row 1: 4. Row 2: 6. **First move, MAX.** Move 2 with the value 6. Answer **(C)**.
   ![The three levels of the game with the value of each position.](assets/sol-levels.png)
4b. [MCQ] MAX moves, then MIN replies, then MAX moves once more. The last results are given. What does MAX play first, and what is the value of the game?

   | first move | reply 1 | reply 2 |
   | --- | --- | --- |
   | 1 | 3 or 8 | 5 or 6 |
   | 2 | 9 or 2 | 1 or 4 |

   (A) Move 1, value 6
   (B) Move 2, value 9
   (C) Move 1, value 8
   (D) Move 2, value 4
   Answer: A
   Solution: **Last move, MAX.** Row 1: 8 and 6. Row 2: 9 and 4. **Reply, MIN.** Row 1: 6. Row 2: 4. **First move, MAX.** Move 1 with the value 6. Answer **(A)**.

#### Check answers · Another opponent, another first player

9. **(d)** The means are 7, 6.5 and 11.5.
10. **(a)** Every other reply gives at least the smallest number of the row.
11. **(c)** The row maxima are 9, 7 and 11. The smallest is 7, in row 2.
12. **(b)** $3<4$, $6=6$, $2<5$: move 2 is never better.
13. **(d)** The order of the numbers does not change, so the same cells are chosen.
