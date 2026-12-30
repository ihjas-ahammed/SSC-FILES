# If and only if goes both ways

## Previous-year question

Assume that a Creative ($C$) person will Succeed ($S$) if the person is also Disciplined ($D$), but will not succeed otherwise. Now, consider the following statements:

(i) $C\land S\Leftrightarrow D$

(ii) $C\Rightarrow(S\Leftrightarrow D)$

(iii) $C\Leftrightarrow((D\Rightarrow S)\lor\lnot S)$

Which of the following options is correct?

- (A) Both (i) and (ii) are TRUE
- (B) Only (ii) is TRUE
- (C) Both (ii) and (iii) are TRUE
- (D) Only (iii) is TRUE

## Reading

### From a sentence to a formula

A **symbol** is ==a letter for one simple fact, which is either true (1) or false (0).== The signs between symbols are $\land$ (and), $\lor$ (or, also when both are true) and $\lnot$ (not).

![A blank tag tied to an umbrella.](assets/term-cues/symbol.jpg)

> [check 1]
> $L$: the lamp is on. $S$: the switch is closed. Which formula says "the lamp is off and the switch is closed"?
> (a) $\lnot S\land L$  (b) $\lnot(L\land S)$  (c) $\lnot L\land S$  (d) $\lnot L\lor S$

> [twin 1]
> $L$: the lamp is on. $S$: the switch is closed. Which formula says "the lamp is on or the switch is open"?
> (a) $L\land\lnot S$  (b) $L\lor\lnot S$  (c) $\lnot L\lor S$  (d) $\lnot(L\lor S)$
> Answer: **(b)** "Open" is "not closed", so the second part is $\lnot S$.

The **implication** $P\Rightarrow Q$ (if $P$, then $Q$) ==promises $Q$ in every case in which $P$ is true.== It is false in one case only: $P=1$ and $Q=0$. When $P=0$, nothing was promised, so it counts as true.

![Two houses and one arrow from the left one to the right one.](assets/term-cues/implication.jpg)

> [check 2]
> $P=1$, $Q=0$ and $R=1$. Which formula is true?
> (a) $Q\Rightarrow P$  (b) $P\Rightarrow Q$  (c) $R\Rightarrow Q$  (d) $P\Rightarrow\lnot R$

> [twin 2]
> $P=0$, $Q=1$ and $R=0$. Which formula is false?
> (a) $P\Rightarrow R$  (b) $R\Rightarrow Q$  (c) $P\Rightarrow Q$  (d) $Q\Rightarrow R$
> Answer: **(d)** The left part is 1 and the right part is 0. In the other three the left part is 0.

"**Only if**" ==names something that $P$ cannot do without: "$P$ only if $Q$" is $P\Rightarrow Q$.== It does not say that $Q$ is enough. "$P$ if $Q$", without "only", is the other direction, $Q\Rightarrow P$.

![A closed gate and one key in front of it.](assets/term-cues/only-if.jpg)

> [check 3]
> "You may enter ($E$) only if you have a ticket ($T$)." Which formula is it?
> (a) $T\Rightarrow E$  (b) $E\land T$  (c) $\lnot E\Rightarrow T$  (d) $E\Rightarrow T$

> [twin 3]
> "The alarm rings ($R$) only if the door is open ($D$)." Which formula is it?
> (a) $D\Rightarrow R$  (b) $\lnot D\Rightarrow R$  (c) $R\Rightarrow D$  (d) $R\land D$
> Answer: **(c)** Without an open door there is no alarm. An open door alone may be silent.

The **or-form** of $P\Rightarrow Q$ is ==$\lnot P\lor Q$: either $P$ fails, or $Q$ holds.== Both are false for $P=1$, $Q=0$ and true in the other three cases.

![A path that leads to two open doors.](assets/term-cues/or-form.jpg)

> [check 4]
> Which formula has the same values as $A\Rightarrow\lnot B$?
> (a) $A\lor B$  (b) $\lnot A\lor\lnot B$  (c) $\lnot A\lor B$  (d) $A\lor\lnot B$

> [twin 4]
> Which formula has the same values as $\lnot A\Rightarrow B$?
> (a) $A\lor B$  (b) $\lnot A\lor B$  (c) $A\lor\lnot B$  (d) $\lnot A\lor\lnot B$
> Answer: **(a)** Negate the left part $\lnot A$. This gives $A$.

### One arrow or two

The **biconditional** $P\Leftrightarrow Q$ (if and only if) ==is both arrows at once: it is true exactly when $P$ and $Q$ have the same value.==

![Two houses with one arrow in each direction.](assets/term-cues/biconditional.jpg)

![One arrow between two houses, and below it two arrows, one in each direction.](assets/teach-arrows.jpg)

> [check 5]
> In how many of the four rows for $P$ and $Q$ is $P\Leftrightarrow Q$ true?
> (a) 1  (b) 3  (c) 2  (d) 4

> [twin 5]
> In how many of the four rows for $P$ and $Q$ is $P\Rightarrow Q$ true?
> (a) 1  (b) 3  (c) 2  (d) 4
> Answer: **(b)** Only the row $P=1$, $Q=0$ makes it false.

The word "**otherwise**" ==speaks about the cases in which the condition fails.== "$P$ if $Q$, but not otherwise" promises two things: with $Q$ there is $P$, and without $Q$ there is no $P$.

![A track that splits: one branch to a house, one to a buffer.](assets/term-cues/otherwise.jpg)

> [look] "Not otherwise" adds the second arrow
> The sentence "$\qa{P}$ if $\qb{Q}$, but not otherwise" has two parts:
> $$\qb{Q}\Rightarrow\qa{P}\qquad\text{and}\qquad\lnot\qb{Q}\Rightarrow\lnot\qa{P}.$$
> Look at the second part. When $\qa{P}$ is true, $\qb{Q}$ cannot be false, for then $\qa{P}$ would be false too. So it says:
> $$\qa{P}\Rightarrow\qb{Q}.$$
> Now there is one arrow in each direction:
> $$(\qb{Q}\Rightarrow\qa{P})\land(\qa{P}\Rightarrow\qb{Q})\quad\text{is}\quad\qa{P}\Leftrightarrow\qb{Q}.$$
> <->
> ![A table of the four rows for P and Q; the first arrow fails in one row, the second arrow in another, and both hold where the values are equal.](assets/setup-arrows.png)
> <#>
> "The fan runs [[a:(P)]] if it is hot [[b:(Q)]], but not otherwise." Hot and no fan breaks the first arrow. A fan on a cold day breaks the second one.
>
> **"If"** is one arrow. **"If, but not otherwise"** is two.

> [check 6]
> "The shop is open ($O$) if it is a weekday ($W$), but not otherwise." Which formula is it?
> (a) $W\Rightarrow O$  (b) $W\land O$  (c) $O\Rightarrow\lnot W$  (d) $O\Leftrightarrow W$

> [twin 6]
> "The shop is open ($O$) if it is a weekday ($W$)." Nothing more is said. Which formula is it?
> (a) $W\Rightarrow O$  (b) $O\Rightarrow W$  (c) $O\Leftrightarrow W$  (d) $O\land W$
> Answer: **(a)** The sentence does not say what happens at the weekend.

A **guard** is ==a condition in front of a whole rule: $A\Rightarrow(\dots)$.== The rule in the brackets is promised only when $A$ holds. In all other cases the formula says nothing and counts as true.

![An umbrella over a small balance.](assets/term-cues/guard.jpg)

> [check 7]
> "On a school day ($S$) the bus comes ($B$) only if the road is open ($R$)." Which formula is it?
> (a) $(S\Rightarrow B)\Rightarrow R$  (b) $S\Rightarrow(B\Rightarrow R)$  (c) $S\land B\land R$  (d) $B\Rightarrow(S\land R)$

> [twin 7]
> "If it rains ($R$), the match stops ($S$) or goes on in the hall ($H$)." Which formula is it?
> (a) $(R\Rightarrow S)\land\lnot H$  (b) $R\land(S\lor H)$  (c) $(S\lor H)\Rightarrow R$  (d) $R\Rightarrow(S\lor H)$
> Answer: **(d)** The rain is the guard. On a dry day nothing is promised.

> [check 8 msq]
> Which rows make $A\Rightarrow(P\land Q)$ true?
> (a) $A=0,\ P=0,\ Q=0$  (b) $A=1,\ P=1,\ Q=0$  (c) $A=0,\ P=1,\ Q=0$  (d) $A=1,\ P=0,\ Q=1$

> [twin 8]
> Which rows make $A\Rightarrow(P\lor Q)$ true?
> (a) $A=1,\ P=0,\ Q=0$  (b) $A=1,\ P=0,\ Q=1$  (c) $A=0,\ P=0,\ Q=0$  (d) $A=1,\ P=1,\ Q=1$
> Answer: **(b), (c), (d)** Only the first row has $A=1$ and a false bracket.

#### Check answers · From a sentence to a formula

1. **(c)** "Off" is "not on", so the first part is $\lnot L$.
2. **(a)** The left part $Q$ is 0. The others go from 1 to 0.
3. **(d)** Whoever enters has a ticket. A ticket alone does not mean that you enter.
4. **(b)** Negate the left part and keep the right part.

### Test the formula against the story

Two formulas are **equivalent** when ==they have the same value in every row.== Then one can take the place of the other.

![Two strips of four boxes with the same pattern.](assets/term-cues/equivalent.jpg)

> [see] Turn an arrow round
> | $P$ | $Q$ | $P\Rightarrow Q$ | $Q\Rightarrow P$ | $\lnot Q\Rightarrow\lnot P$ |
> | --- | --- | --- | --- | --- |
> | 0 | 0 | 1 | 1 | 1 |
> | 0 | 1 | 1 | 0 | 1 |
> | 1 | 0 | 0 | 1 | 0 |
> | 1 | 1 | 1 | 1 | 1 |
> <->
> **Only turned round:** another formula.
>
> **Turned round, with "not" at both parts:** the same column, so equivalent.

> [check 9]
> Which formula is equivalent to $P\Rightarrow Q$?
> (a) $\lnot Q\Rightarrow\lnot P$  (b) $Q\Rightarrow P$  (c) $\lnot P\Rightarrow\lnot Q$  (d) $P\land Q$

> [twin 9]
> Which formula is equivalent to $\lnot(P\Rightarrow Q)$?
> (a) $\lnot P\Rightarrow\lnot Q$  (b) $Q\Rightarrow P$  (c) $P\land\lnot Q$  (d) $\lnot P\land Q$
> Answer: **(c)** The implication is false in one row only: $P=1$, $Q=0$.

An **always-true** formula ==has the value 1 in every row, for example $P\lor\lnot P$.== It says nothing about the world. An "or" with an always-true part is always true as a whole.

![A strip of four boxes, all coloured.](assets/term-cues/always-true.jpg)

> [check 10]
> Which formula is always true?
> (a) $P\Rightarrow\lnot P$  (b) $P\land\lnot P$  (c) $(P\land Q)\Rightarrow P$  (d) $P\Rightarrow(P\land Q)$

> [twin 10]
> Which formula is always true?
> (a) $Q\Rightarrow(P\lor Q)$  (b) $(P\lor Q)\Rightarrow Q$  (c) $P\Leftrightarrow\lnot P$  (d) $P\lor Q$
> Answer: **(a)** When $Q$ is true, the "or" is true as well.

A **separating row** is ==a row in which the story and the formula have different values.== One such row is enough to reject the formula. Look first at the cases that a quick reader forgets.

![Two strips of four boxes; one box differs, and a magnifying glass is over it.](assets/term-cues/separating-row.jpg)

> [check 11]
> Story: the light is on ($L$) exactly when both switches $P$ and $Q$ are closed. A student writes $L\Leftrightarrow(P\lor Q)$. Which row separates them?
> (a) $P=0,\ Q=0,\ L=0$  (b) $P=1,\ Q=1,\ L=1$  (c) $P=1,\ Q=1,\ L=0$  (d) $P=1,\ Q=0,\ L=0$

> [twin 11]
> Story: the light is on ($L$) exactly when at least one of the switches $P$ and $Q$ is closed. A student writes $L\Leftrightarrow(P\land Q)$. Which row separates them?
> (a) $P=0,\ Q=0,\ L=0$  (b) $P=0,\ Q=1,\ L=1$  (c) $P=1,\ Q=1,\ L=1$  (d) $P=0,\ Q=0,\ L=1$
> Answer: **(b)** The story fits this row, but the formula is false there. In (d) both are false.

> [check 12]
> In how many of the eight rows for $P$, $Q$ and $R$ is $(P\land Q)\Rightarrow R$ false?
> (a) 7  (b) 1  (c) 2  (d) 4

> [twin 12]
> In how many of the eight rows for $P$, $Q$ and $R$ is $(P\lor Q)\Rightarrow R$ false?
> (a) 1  (b) 5  (c) 2  (d) 3
> Answer: **(d)** $R=0$, and $P$ and $Q$ are 10, 01 or 11.

> [check 13]
> $T$ is always true. Which formula is equivalent to $\lnot T\lor P$?
> (a) $P$  (b) $T$  (c) $\lnot P$  (d) $\lnot T$

> [twin 13]
> $T$ is always true. Which formula is equivalent to $P\Rightarrow T$?
> (a) $P$  (b) $\lnot P$  (c) $T$  (d) $P\land T$
> Answer: **(c)** An arrow to something true never fails.

> [graph] rows How often is each formula true?

#### Check answers · One arrow or two

5. **(c)** The rows 00 and 11.
6. **(d)** "But not otherwise" closes the shop on all other days: two arrows.
7. **(b)** The school day is the guard, and "only if" gives the arrow from the bus to the road.
8. **(a), (c)** With $A=0$ the formula is true at once. With $A=1$ both $P$ and $Q$ must be 1.

## Practice

1. [MCQ] "The drone flies ($F$) if the battery is full ($B$) and the wind is weak ($W$), but not otherwise." Consider three formulas:

   (i) $(B\land W)\Rightarrow F$

   (ii) $F\Leftrightarrow(B\land W)$

   (iii) $(F\Rightarrow B)\land(F\Rightarrow W)$

   Which of them say exactly the same as the sentence?
   (A) Only (i)
   (B) Only (ii)
   (C) Both (i) and (iii)
   (D) Both (ii) and (iii)
   Answer: B
   Hint: Count the arrows that the sentence needs. Then test each formula in a case in which the condition fails, and in one in which it holds.
   Solution: **Arrows.** "If" gives the arrow from the condition to the flight, "not otherwise" the arrow back:
   $$F\Leftrightarrow(B\land W).$$
   So (ii) is the sentence. **(i)** has one arrow only: a flight with an empty battery would be allowed. **(iii)** has only the way back: a drone that stays on the ground with $B=W=1$ would be allowed. Answer **(B)**.
1b. [MCQ] "The heater is on ($H$) only if the window is closed ($C$)." Consider three formulas:

   (i) $H\Rightarrow C$

   (ii) $C\Rightarrow H$

   (iii) $\lnot C\Rightarrow\lnot H$

   Which of them say exactly the same as the sentence?
   (A) Only (i)
   (B) Only (ii)
   (C) Both (i) and (iii)
   (D) Both (ii) and (iii)
   Answer: C
   Solution: **Only if.** The heater cannot do without a closed window: $H\Rightarrow C$. **Turned round.** (iii) is the same arrow, turned round and with "not" at both parts, so it is equivalent. **(ii)** says that a closed window is enough: this is not in the sentence. Answer **(C)**.
2. [NAT] $A$, $B$ and $C$ are symbols. The number of rows of the truth table (out of 8) in which $(A\Leftrightarrow B)\land(B\Rightarrow C)$ is true is ______ .
   Answer: 3
   Hint: Start with the part that allows the fewest rows. Then go through the values of the symbol that is left.
   Solution: **First part.** $A$ and $B$ are equal: both 0 or both 1. **Second part.** With $B=0$ the arrow is true for both values of $C$: 2 rows. With $B=1$ it needs $C=1$: 1 row. **Sum.**
   $$2+1=\mathbf{3}.$$
2b. [NAT] $A$, $B$ and $C$ are symbols. The number of rows of the truth table (out of 8) in which $(A\Leftrightarrow B)\lor C$ is true is ______ .
   Answer: 6
   Solution: **$C=1$.** All 4 rows are true. **$C=0$.** $A$ and $B$ must be equal: 2 rows. **Sum.** $\mathbf{6}$.
3. [MSQ] "The door opens ($O$) if the code is right ($K$), but not otherwise." Which formulas are equivalent to this sentence?
   (A) $(K\Rightarrow O)\land(O\Rightarrow K)$
   (B) $K\land O$
   (C) $\lnot K\Leftrightarrow\lnot O$
   (D) $(K\land O)\lor(\lnot K\land\lnot O)$
   Answer: A, C, D
   Hint: Write down in which of the four rows the sentence is true. Then compare each formula row by row.
   Solution: **Rows of the sentence.** It is true when $K$ and $O$ have the same value: 00 and 11.
   ![A table of the four rows; the columns of (A), (C) and (D) agree with the sentence, and the column of (B) differs in the row 00.](assets/sol-rows.png)
   **(A)** Both arrows: right. **(B)** It is false for a wrong code and a closed door, but the sentence is true there: wrong. **(C)** "Not" at both sides keeps "the same value": right. **(D)** It names the two rows 11 and 00: right. Answer **(A), (C), (D)**.
3b. [MSQ] "Exactly one of the two lamps $P$ and $Q$ is on." Which formulas are equivalent to this sentence?
   (A) $P\lor Q$
   (B) $P\Leftrightarrow\lnot Q$
   (C) $\lnot P\land\lnot Q$
   (D) $\lnot(P\Leftrightarrow Q)$
   Answer: B, D
   Solution: **Rows of the sentence.** 10 and 01. **(A)** It is true for 11 as well: wrong. **(B)** and **(D)** say that the values are different: right. **(C)** It is true only for 00: wrong. Answer **(B), (D)**.
4. [NAT] $A$, $B$, $C$ and $D$ are symbols. The number of rows of the truth table (out of 16) in which $(A\Rightarrow B)\land(B\Rightarrow C)\land(C\Rightarrow D)$ is true is ______ .
   Answer: 5
   Hint: Follow the arrows from left to right. What happens after the first symbol that is true?
   Solution: **One true symbol pulls the next.** After the first 1 all symbols to its right are 1. **List the rows.** So a row is some zeros and then only ones:
   $$0000,\ 0001,\ 0011,\ 0111,\ 1111.$$
   **Count.** There are $\mathbf{5}$.
4b. [NAT] $A$, $B$, $C$ and $D$ are symbols. The number of rows of the truth table (out of 16) in which $(A\Leftrightarrow B)\land(B\Leftrightarrow C)\land(C\Leftrightarrow D)$ is true is ______ .
   Answer: 2
   Solution: **Equal neighbours.** All four symbols have the same value. **List the rows.** 0000 and 1111: $\mathbf{2}$.

#### Check answers · Test the formula against the story

9. **(a)** Turned round and with "not" at both parts it has the same column.
10. **(c)** When $P$ and $Q$ are both true, $P$ is true.
11. **(d)** One closed switch and no light: the story fits this row, but the formula is false there. In (c) both are false.
12. **(b)** Only $P=Q=1$ with $R=0$ breaks it.
13. **(a)** $\lnot T$ is always 0, so only $P$ decides.
