# In every world where X holds, Y holds too

## Previous-year question

Sentence $X$ is said to entail Sentence $Y$ if whenever $X$ is TRUE, $Y$ also must hold TRUE. Which of the following statements is/are correct if $X$ entails $Y$?

- (A) $X\Rightarrow Y$
- (B) $X\land\lnot Y$ is FALSE
- (C) if $X$ then $Y$
- (D) if $Y$ then $X$

## Reading

### All worlds in one table

A sentence is built from symbols such as $P$ and $Q$, and each symbol is true (1) or false (0). The signs are $\land$ (and), $\lor$ (or), $\lnot$ (not) and $\Rightarrow$ (if … then).

A **world** is ==one choice of true or false for every symbol.== Two symbols give four worlds: 11, 10, 01 and 00, where the first digit is $P$ and the second one is $Q$. In general $n$ symbols give $2^n$ worlds.

![Four small trays with two lamps each, lit in different ways.](assets/term-cues/world.jpg)

> [check 1]
> How many worlds are there for the three symbols $P$, $Q$ and $R$?
> (a) 6  (b) 8  (c) 9  (d) 3

> [twin 1]
> How many worlds are there for five symbols?
> (a) 10  (b) 25  (c) 32  (d) 16
> Answer: **(c)** $2^5=32$.

The **implication** $P\Rightarrow Q$ is ==false in one case only: $P$ is true and $Q$ is false.== When $P$ is false, the implication promises nothing, so it counts as true.

![A closed gate; only one of four roads is blocked.](assets/term-cues/implication.jpg)

> [see] Four worlds, four sentences
> | $P$ | $Q$ | $P\land Q$ | $P\lor Q$ | $P\Rightarrow Q$ |
> | --- | --- | --- | --- | --- |
> | 1 | 1 | 1 | 1 | 1 |
> | 1 | 0 | 0 | 1 | 0 |
> | 0 | 1 | 0 | 1 | 1 |
> | 0 | 0 | 0 | 0 | 1 |
> <->
> **And** needs both.
>
> **Or** needs at least one.
>
> **If … then** has a single 0: true in front, false behind.

> [check 2]
> In which world is $P\Rightarrow Q$ false?
> (a) $P$ false, $Q$ false  (b) $P$ false, $Q$ true  (c) $P$ true, $Q$ true  (d) $P$ true, $Q$ false

> [twin 2]
> In which world is $P\lor Q$ false?
> (a) $P$ false, $Q$ false  (b) $P$ false, $Q$ true  (c) $P$ true, $Q$ true  (d) $P$ true, $Q$ false
> Answer: **(a)** "Or" needs at least one true symbol.

The **true worlds** of a sentence are ==all worlds in which it is true.== A sentence that says more has fewer true worlds: $P\land Q$ has one, $P\lor Q$ has three.

![Four tiles in a square; three of them are lit.](assets/term-cues/true-worlds.jpg)

> [check 3]
> There are two symbols, $P$ and $Q$. How many true worlds does $P\Rightarrow Q$ have?
> (a) 1  (b) 2  (c) 3  (d) 4

> [twin 3]
> There are two symbols, $P$ and $Q$. How many true worlds does $P\land\lnot Q$ have?
> (a) 0  (b) 1  (c) 2  (d) 3
> Answer: **(b)** Only the world with $P$ true and $Q$ false.

> [check 4]
> There are three symbols, $P$, $Q$ and $R$. How many true worlds does $P\land Q$ have?
> (a) 2  (b) 1  (c) 4  (d) 6

> [twin 4]
> There are three symbols, $P$, $Q$ and $R$. How many true worlds does $P\Rightarrow Q$ have?
> (a) 3  (b) 4  (c) 7  (d) 6
> Answer: **(d)** Three of the four choices for $P,Q$ fit, and $R$ is free: $3\cdot2=6$.

### Does Y follow?

**Entailment** ($X\models Y$, read "$X$ entails $Y$") means: ==every true world of $X$ is also a true world of $Y$.== Only the true worlds of $X$ are looked at. What $Y$ does in the other worlds plays no part.

![A small ring lies wholly inside a larger ring.](assets/term-cues/entailment.jpg)

> [check 5]
> Which sentence does $P\land Q$ entail?
> (a) $\lnot P$  (b) $P\lor R$  (c) $R$  (d) $P\land R$

> [twin 5]
> Which sentence does $\lnot P$ entail?
> (a) $Q$  (b) $\lnot Q$  (c) $P\lor Q$  (d) $P\Rightarrow Q$
> Answer: **(d)** When $P$ is false, the implication is true.

A **counterexample** is ==a world in which $X$ is true and $Y$ is false.== One is enough to show that $X$ does not entail $Y$.

![A chain of equal links; one link is broken.](assets/term-cues/counterexample.jpg)

> [check 6]
> Which world shows that $P\lor Q$ does not entail $P$?
> (a) $P$ true, $Q$ true  (b) $P$ true, $Q$ false  (c) $P$ false, $Q$ false  (d) $P$ false, $Q$ true

> [twin 6]
> Which world shows that $P\Rightarrow Q$ does not entail $Q$?
> (a) $P$ false, $Q$ false  (b) $P$ true, $Q$ true  (c) $P$ false, $Q$ true  (d) $P$ true, $Q$ false
> Answer: **(a)** The implication is true there, and $Q$ is false.

A **knowledge base** is ==a list of sentences that are all taken as true: it is one long "and".== To find out what follows, keep only the worlds that fit every sentence.

![A box with three cards; a sieve below lets only few balls through.](assets/term-cues/knowledge-base.jpg)

> [check 7]
> The knowledge base holds $P$ and $P\Rightarrow Q$. Which sentence does it entail?
> (a) $\lnot P$  (b) $\lnot Q$  (c) $Q$  (d) $R$

> [twin 7]
> The knowledge base holds $\lnot Q$ and $P\Rightarrow Q$. Which sentence does it entail?
> (a) $P$  (b) $\lnot P$  (c) $Q$  (d) $R$
> Answer: **(b)** With $Q$ false, $P$ true would make the implication false.

![A small lit field inside a larger lit field on a board.](assets/teach-inside.jpg)

> [look] Test one entailment
> Does $X=\qa{\lnot Q}$ entail $Y=\qb{\lnot(P\land Q)}$? List the worlds $PQ$ in which $X$ is true:
> $$\qa{\{10,\,00\}}.$$
> The sentence $Y$ is false only when both symbols are true. So its true worlds are all but 11:
> $$\qb{\{10,\,01,\,00\}}.$$
> Every world of the first list also stands in the second one:
> $$\qa{\{10,\,00\}}\subseteq\qb{\{10,\,01,\,00\}}.$$
> So no world makes $X$ true and $Y$ false. There is no counterexample, and this means
> $$X\models Y.$$
> <->
> ![Four worlds as squares; the frame of X lies inside the frame of Y.](assets/setup-worlds.png)
> <#>
> The other direction fails: in the world 01 the sentence [[b:Y]] is true and [[a:X]] is false.
>
> **Inside** means entails. The way back is a **new question**.

> [check 8 msq]
> $X=P\land Q$ and $Y=P$. Which statements are true?
> (a) Every true world of $X$ is a true world of $Y$.  (b) $Y$ entails $X$.  (c) $Y$ has more true worlds than $X$.  (d) There is a counterexample to "$X$ entails $Y$".

> [twin 8]
> $X=P\lor Q$ and $Y=P\land Q$. Which statements are true?
> (a) $X$ entails $Y$.  (b) $Y$ entails $X$.  (c) The world 10 is a counterexample to "$X$ entails $Y$".  (d) $X$ has fewer true worlds than $Y$.
> Answer: **(b), (c)** "Both" is stronger than "at least one". In the world 10 only $P$ is true.

#### Check answers · All worlds in one table

1. **(b)** $2^3=8$.
2. **(d)** The promise is broken only when the front is true and the back is false.
3. **(c)** All worlds except the one with $P$ true and $Q$ false.
4. **(a)** $P$ and $Q$ are fixed, and $R$ is free.

### Say it another way

A **valid sentence** is ==true in every world.== An example is $P\Rightarrow P$. It says nothing about the world, and everything entails it.

![Four lamps in a row, all lit.](assets/term-cues/valid-sentence.jpg)

A **contradiction** is ==false in every world.== An example is $P\land(P\Rightarrow Q)\land\lnot Q$.

![Four dark lamps inside one ring.](assets/term-cues/contradiction.jpg)

> [graph] worlds Two sentences in the eight worlds of P, Q and R

> [check 9]
> Which sentence is valid?
> (a) $P\lor\lnot P$  (b) $P\land\lnot P$  (c) $P\lor Q$  (d) $P\Rightarrow Q$

> [twin 9]
> Which sentence is a contradiction?
> (a) $P\lor\lnot P$  (b) $P\Rightarrow\lnot P$  (c) $P\land\lnot P$  (d) $\lnot P$
> Answer: **(c)** No world makes $P$ true and false at once. $P\Rightarrow\lnot P$ is true when $P$ is false.

The **contrapositive** of $P\Rightarrow Q$ is ==$\lnot Q\Rightarrow\lnot P$: turn it round and negate both parts.== It is true in exactly the same worlds. Turning it round without "not" gives another sentence.

![A shape and the same shape turned upside down and in the other colour.](assets/term-cues/contrapositive.jpg)

> [check 10]
> Which sentence is true in exactly the same worlds as $P\Rightarrow Q$?
> (a) $Q\Rightarrow P$  (b) $\lnot P\Rightarrow\lnot Q$  (c) $P\land Q$  (d) $\lnot Q\Rightarrow\lnot P$

> [twin 10]
> Which sentence is true in exactly the same worlds as $\lnot P\Rightarrow R$?
> (a) $R\Rightarrow\lnot P$  (b) $\lnot R\Rightarrow P$  (c) $P\Rightarrow\lnot R$  (d) $P\land R$
> Answer: **(b)** Turn it round and negate both: $\lnot R\Rightarrow\lnot\lnot P$, and this is $\lnot R\Rightarrow P$.

An **indirect proof** ==adds the opposite of the goal to the knowledge base and shows that no world is left.== Then the goal must follow.

![A box is filled until its lid cannot close.](assets/term-cues/indirect-proof.jpg)

> [check 11]
> A knowledge base $K$ has true worlds. You add $\lnot G$, and no true world is left. What have you shown?
> (a) $K$ entails $\lnot G$.  (b) $K$ is a contradiction.  (c) $K$ entails $G$.  (d) $G$ is valid.

> [twin 11]
> You add $\lnot G$ to a knowledge base $K$, and one true world is left. What have you shown?
> (a) $K$ does not entail $G$.  (b) $K$ entails $G$.  (c) $K$ entails $\lnot G$.  (d) $G$ is a contradiction.
> Answer: **(a)** This world is a counterexample: $K$ is true and $G$ is false.

An **empty premise** is ==a contradiction in the place of $X$: it has no true world, so no counterexample can exist.==

![An empty ring inside a larger ring.](assets/term-cues/empty-premise.jpg)

> [check 12]
> $X$ is a contradiction. Which sentences does $X$ entail?
> (a) None  (b) Every sentence  (c) Only valid sentences  (d) Only contradictions

> [twin 12]
> $Y$ is a valid sentence. Which sentences entail $Y$?
> (a) None  (b) Only valid sentences  (c) Only contradictions  (d) Every sentence
> Answer: **(d)** $Y$ is true in every world, so it is true in the true worlds of any $X$.

> [check 13]
> You know: "If it rains, the road is wet." And: "The road is wet." What follows about the rain?
> (a) Nothing  (b) It rains.  (c) It does not rain.  (d) It rained before.

> [twin 13]
> You know: "If it rains, the road is wet." And: "The road is not wet." What follows about the rain?
> (a) Nothing  (b) It rains.  (c) It does not rain.  (d) It rained before.
> Answer: **(c)** This is the contrapositive: not wet, so no rain.

#### Check answers · Does Y follow?

5. **(b)** $P$ is true, so "$P$ or $R$" is true, whatever $R$ is.
6. **(d)** "Or" is true because of $Q$, and $P$ is false.
7. **(c)** $P$ is true and the implication is true, so $Q$ must be true.
8. **(a), (c)** $X$ has one true world, 11. $Y$ has two, 11 and 10. So $Y$ does not entail $X$.

## Practice

1. [MSQ] The knowledge base holds $P$ and $P\Rightarrow Q$. Which of the following sentences does it entail?
   (A) $P\land Q$
   (B) $Q\lor R$
   (C) $\lnot Q$
   (D) $R\Rightarrow Q$
   Answer: A, B, D
   Hint: Find all worlds that fit the knowledge base. Test each option in every one of them, also for both values of $R$.
   Solution: **True worlds.** $P$ and $Q$ are true, $R$ is free. **(A)** true in both. **(B)** $Q$ is enough. **(C)** false. **(D)** The back part is true, so the implication is true. Answer **(A), (B), (D)**.
1b. [MSQ] The knowledge base holds $P\lor Q$ and $\lnot Q$. Which of the following sentences does it entail?
   (A) $P$
   (B) $Q\land R$
   (C) $Q\Rightarrow R$
   (D) $\lnot P$
   Answer: A, C
   Solution: **True worlds.** $P$ is true, $Q$ is false, $R$ is free. **(A)** true. **(B)** $Q$ is false: no. **(C)** The front part is false, so the implication is true. **(D)** false. Answer **(A), (C)**.
2. [NAT] The number of worlds of $P$, $Q$ and $R$ in which both $P\Rightarrow Q$ and $Q\Rightarrow R$ are true is ______ .
   Answer: 4
   Hint: Ask what a true symbol forces on the symbols after it. Then list the worlds.
   Solution: **Once true, always true:** after a true symbol the next ones must be true. **Worlds** $PQR$: 111, 011, 001, 000. **Count.** $\mathbf{4}$.
2b. [NAT] The number of worlds of $P$, $Q$ and $R$ in which $P\lor Q\lor R$ is true and $P\land Q$ is false is ______ .
   Answer: 5
   Solution: **At least one is true:** $8-1=7$ worlds. **Take away** the worlds with $P$ and $Q$ both true: 111 and 110. **Count.** $7-2=\mathbf{5}$.
3. [MCQ] Which sentence follows from $P\Rightarrow Q$ and $Q\Rightarrow R$ together?
   (A) $R\Rightarrow P$
   (B) $P\Rightarrow R$
   (C) $P\land R$
   (D) $\lnot P$
   Answer: B
   Hint: List the true worlds of both sentences together. One world is enough to rule out an option.
   Solution: **True worlds.** 111, 011, 001, 000. **(B)** In 111 the back part is true, in the others $P$ is false: always true. **(A)** fails in 011, **(C)** in 000, **(D)** in 111. Answer **(B)**.
3b. [MCQ] Which sentence follows from $P\Rightarrow R$ and $Q\Rightarrow R$ together?
   (A) $R$
   (B) $P\lor Q$
   (C) $\lnot R\Rightarrow P$
   (D) $(P\lor Q)\Rightarrow R$
   Answer: D
   Solution: **(D)** If one of $P$, $Q$ is true, its own implication gives $R$. **(A)**, **(B)** and **(C)** fail in the world 000. Answer **(D)**.
4. [NAT] There are four symbols. $X$ is true in 5 worlds, $X$ entails $Y$, and $Y$ is not valid. The largest number of worlds in which $Y$ can be true is ______ .
   Answer: 15
   Hint: How many worlds are there in all? What does "not valid" ask for?
   Solution: **All worlds.** $2^4=16$. **Not valid** means false in at least one world, and this world must lie outside $X$, which is possible. **Largest.** $16-1=\mathbf{15}$.
   ![Sixteen worlds: five in the frame of X, fifteen in the frame of Y, one outside.](assets/sol-nested.png)
4b. [NAT] There are four symbols. $X$ is true in 5 worlds, $X$ entails $Y$, and $Y$ does not entail $X$. The smallest number of worlds in which $Y$ can be true is ______ .
   Answer: 6
   Solution: **Inside.** $Y$ is true in all 5 worlds of $X$. **Not back** means $Y$ has at least one more. **Smallest.** $5+1=\mathbf{6}$.

#### Check answers · Say it another way

9. **(a)** One of the two parts is true in every world.
10. **(d)** This is the contrapositive. The others differ from it in at least one world.
11. **(c)** No world makes $K$ true and $G$ false, so there is no counterexample.
12. **(b)** There is no world with $X$ true, so there is no counterexample to anything.
13. **(a)** The road can be wet for another reason. The implication does not run backwards.
