# At least one is one minus none

## Previous-year question

A random experiment consists of throwing 100 fair dice, each die having six faces numbered 1 to 6. An event $A$ represents the set of all outcomes where at least one of the dice shows a 1. Then, $P(A)=$

- (A) $0$
- (B) $1$
- (C) $1-\left(\dfrac{5}{6}\right)^{100}$
- (D) $\left(\dfrac{5}{6}\right)^{100}$

## Reading

### Outcomes, events and the opposite event

The **sample space** $\Omega$ (capital omega) of an experiment is ==the set of all its possible outcomes.== Rice: throw a coin twice and record the faces, and $\Omega=\{hh,\,ht,\,th,\,tt\}$. Throw two dice, and each outcome is an ordered pair (first die, second die), from $(1,1)$ to $(6,6)$.

![A tray holding every possible pair of two small tiles, laid out in a full square grid.](assets/term-cues/sample-space.jpg)

> [check 1]
> A coin is thrown three times and the faces are recorded in order. How many outcomes does $\Omega$ have?
> (a) 8  (b) 6  (c) 3  (d) 9

An **event** is ==a set of outcomes, a part of $\Omega$.== The event *happens* when the outcome of the experiment is one of its members. "At least one head in two throws" is the event $\{hh,\,ht,\,th\}$.

![The same square grid of tile pairs with a few cells circled together as one group.](assets/term-cues/event.jpg)

> [check 2]
> Two coins are thrown. Which set is the event "exactly one head"?
> (a) $\{ht,\,th\}$  (b) $\{hh,\,ht\}$  (c) $\{hh\}$  (d) $\{ht,\,th,\,hh\}$

The **complement** $A^{c}$ of an event $A$ is ==the event that $A$ does not happen: all the outcomes of $\Omega$ that are not in $A$.== $A$ and $A^{c}$ have no outcome in common, and together they make up all of $\Omega$.

![A square split into a small coloured patch and the rest of the square in a second colour; together they fill the square.](assets/term-cues/complement.jpg)

> [check 3]
> Two coins are thrown, and $A$ = "at least one head". What is $A^{c}$?
> (a) $\{tt\}$  (b) $\{hh\}$  (c) $\{ht,\,th\}$  (d) $\{tt,\,ht\}$

Rice's **Property A** follows from the axioms of probability ($P(\Omega)=1$, and $P(A\cup B)=P(A)+P(B)$ when $A$ and $B$ have no common outcome):

> [look] The complement rule (Rice, Property A)
> $$\begin{aligned}&A\cap A^{c}=\varnothing,\quad A\cup A^{c}=\Omega &&\text{no overlap, all outcomes}\\ &P(A)+P(A^{c})=P(\Omega) &&\text{third axiom}\\ &P(A)+P(A^{c})=1 &&\text{first axiom}\\ &P(A^{c})=1-P(A) &&\text{rearrange}\end{aligned}$$

> [check 4]
> $P(A)=0.37$. What is $P(A^{c})$?
> (a) 0.63  (b) 0.37  (c) 1.37  (d) 0.137

When all $N$ outcomes of a finite $\Omega$ have the same probability, they are **equally likely**, and ==$P(A)=\dfrac{\text{number of outcomes in }A}{N}$.== "Fair" dice and coins give equally likely outcomes. Rice warns that this count works **only** when the outcomes are equally likely.

![Six equal blocks, all the same size, one on each of six identical stands.](assets/term-cues/equally-likely.jpg)

> [check 5]
> Two fair coins are thrown. What is $P(\text{at least one head})$?
> (a) $\tfrac34$  (b) $\tfrac12$  (c) $\tfrac14$  (d) $1$

To count the outcomes, use the **multiplication principle** (Rice §1.4.1): ==if one step has $n_1$ results and the next has $n_2$, the two together have $n_1n_2$ results==; for $k$ steps, $n_1n_2\cdots n_k$. Two dice: $6\times6=36$ outcomes. $k$ dice: $6^{k}$ outcomes.

![A branching tree: one trunk splits into three branches, and each branch splits again into two twigs, six twig tips in all.](assets/term-cues/multiplication-principle.jpg)

![The 36 outcomes of two dice as a 6 by 6 grid; the 25 cells with no 1 on either die are shaded, and the 11 cells in the first row and first column hold a 1.](assets/setup-two-dice.png)

> [see] Count "no 1" with the multiplication principle
> **Two dice.** Each die must show 2, 3, 4, 5 or 6: $5\times5=25$ outcomes with no 1, out of $36$.
> <->
> $P(\text{no 1})=\dfrac{25}{36}$, and $P(\text{at least one 1})=1-\dfrac{25}{36}=\dfrac{11}{36}$.
>
> In the grid: 25 shaded cells; the first row and first column hold $6+6-1=11$ cells.

> [check 6]
> Three fair dice are thrown. How many outcomes show **no 6** on any die?
> (a) 125  (b) 216  (c) 15  (d) 180

> [check 7]
> Three fair dice are thrown. What is $P(\text{no 6 on any die})$?
> (a) $\tfrac{125}{216}$  (b) $\tfrac{15}{216}$  (c) $\tfrac{91}{216}$  (d) $\tfrac{1}{216}$

### Independent dice

Two events $A$ and $B$ are **independent** if ==$P(A\cap B)=P(A)\,P(B)$.== Rice: intuitively, knowing that one has happened gives no information about the other. $A\cap B$ is the event that **both** happen.

![Two separate spinners side by side, not connected; each spins on its own.](assets/term-cues/independent.jpg)

> [see] Rice's card example
> One card is drawn from a deck of 52. $A$ = "an ace", $D$ = "a diamond".
> <->
> $P(A)=\dfrac{4}{52}=\dfrac1{13}$, $P(D)=\dfrac14$, and $A\cap D$ = "the ace of diamonds", $P(A\cap D)=\dfrac1{52}$.
> <->
> $\dfrac1{13}\cdot\dfrac14=\dfrac1{52}$: the product rule holds, so $A$ and $D$ are independent.

> [check 8]
> $P(A)=0.5$, $P(B)=0.4$, and $A$ and $B$ are independent. What is $P(A\cap B)$?
> (a) 0.2  (b) 0.9  (c) 0.1  (d) 0.45

For more than two events, independence of each pair is not enough. Events $A_1,\dots,A_n$ are **mutually independent** if ==for every group of them, the probability that all in the group happen is the product of their probabilities.== Rice shows two coin throws with $A$ = "head first", $B$ = "head second", $C$ = "exactly one head": each pair is independent, but $P(A\cap B\cap C)=0\ne\tfrac18$.

![Many separate spinners in a row, none connected to any other.](assets/term-cues/mutually-independent.jpg)

> [check 9]
> Two fair coins: $A$ = "head first", $B$ = "head second", $C$ = "exactly one head". What is $P(A\cap B\cap C)$?
> (a) 0  (b) $\tfrac18$  (c) $\tfrac14$  (d) $\tfrac12$

Separate throws of fair dice are mutually independent: one die does not affect another. So the probability that **every** die avoids a face is a product of equal factors.

> [look] Two ways to get P(no 1 on n dice)
> $$\begin{aligned}&P(\text{die } i\text{ shows no 1})=\tfrac56 &&\text{5 faces of 6}\\ &P(\text{no 1 on all } n)=\tfrac56\cdot\tfrac56\cdots\tfrac56=\left(\tfrac56\right)^{n} &&\text{mutual independence}\\ &\text{check: }\frac{5^{n}}{6^{n}}=\left(\tfrac56\right)^{n} &&\text{multiplication principle}\end{aligned}$$

> [check 10]
> Four fair dice are thrown. What is $P(\text{no die shows }1)$?
> (a) $\left(\tfrac56\right)^{4}$  (b) $\left(\tfrac16\right)^{4}$  (c) $\tfrac46$  (d) $1-\left(\tfrac56\right)^{4}$

> [check 11 msq]
> Ten fair coins are thrown. Which expressions equal $P(\text{all ten show tails})$?
> (a) $\left(\tfrac12\right)^{10}$  (b) $\tfrac{1}{2^{10}}$  (c) $\tfrac{10}{2}$  (d) $1-\left(\tfrac12\right)^{10}$

#### Check answers · Outcomes, events and the opposite event

1. **(a)** $2\times2\times2=8$.
2. **(a)** One head and one tail, in either order.
3. **(a)** The only outcome with no head is $tt$.
4. **(a)** $1-0.37=0.63$.
5. **(a)** $\{hh,ht,th\}$ has 3 of the 4 outcomes.
6. **(a)** Each die has 5 faces that are not 6: $5^{3}=125$.
7. **(a)** $125/6^{3}=125/216$.

### At least one is one minus none

The event **at least one** ("at least one die shows a 1") ==happens when one, two, or more of the parts succeed.== It has many cases: exactly one, exactly two, …, all of them. Counting them one by one is long.

![A row of cups, some with a ball inside; a ring is drawn round the whole row because at least one cup holds a ball.](assets/term-cues/at-least-one.jpg)

**Its complement has one case only.** "Not at least one 1" means "no die shows a 1": every die shows 2 to 6. So

$$P(\text{at least one})=1-P(\text{none}). \tag{1}$$

![A long row of ten navy dice; every die shows two or more pips, none shows a single pip.](assets/teach-no-ones.jpg)

> [check 12]
> Two fair dice are thrown. What is $P(\text{at least one 6})$?
> (a) $\tfrac{11}{36}$  (b) $\tfrac{12}{36}$  (c) $\tfrac{25}{36}$  (d) $\tfrac{1}{36}$

!!Do not add the chances of the parts.!! Each die shows a 1 with probability $\tfrac16$, but $P(\text{at least one 1 on two dice})\ne\tfrac16+\tfrac16$: the outcome $(1,1)$ would be counted twice. With 100 dice, adding would give $\tfrac{100}{6}>1$, which no probability can be. Rice uses the same argument against adding small risks.

> [check 13]
> A student says "with 12 dice, $P(\text{at least one 1})=12\cdot\tfrac16=2$". What is wrong?
> (a) overlaps are counted many times  (b) the dice are not independent  (c) $\tfrac16$ is the wrong chance  (d) nothing, it is right

Rice's **series system** works the same way. A system of $n$ parts in a line fails ==if any one part fails==. With mutually independent parts that each fail with probability $p$, the system works only if all parts work, with probability $(1-p)^{n}$, so

$$P(\text{system fails})=1-(1-p)^{n}. \tag{2}$$

![A chain of five links in a row; one cracked link is enough to break the chain.](assets/term-cues/series-system.jpg)

> [check 14]
> A series system has 10 independent parts, each failing with probability 0.05. Rice: $0.95^{10}\approx0.60$. What is $P(\text{system fails})$?
> (a) about 0.40  (b) about 0.60  (c) exactly 0.50  (d) exactly 0.05

**How small is "none" for many dice?** Each extra die multiplies $P(\text{none})$ by $\tfrac56$, so it shrinks by the same fraction each time. $\left(\tfrac56\right)^{10}\approx0.16$, $\left(\tfrac56\right)^{50}\approx1.1\times10^{-4}$, and $\left(\tfrac56\right)^{100}\approx1.2\times10^{-8}$.

![A row of mustard bars, each shorter than the one to its left by the same fraction, ending in a very short coral bar.](assets/teach-shrink.jpg)

> [graph] dice P(at least one 1) with n dice

!!Very close to 1 is not 1.!! The outcome "all 100 dice show 6" is possible and has no 1, so $P(\text{none})>0$ and $P(\text{at least one})<1$. A probability is 1 only for an event that contains every outcome.

> [check 15]
> Five fair dice are thrown. Use $\left(\tfrac56\right)^{5}\approx0.402$. What is $P(\text{at least one 1})$, to two decimal places?
> (a) 0.60  (b) 0.40  (c) 0.83  (d) 0.17

> [check 16 msq]
> Eight fair coins are thrown, and $H$ = "at least one head". Which statements are true?
> (a) $P(H)=1-\left(\tfrac12\right)^{8}$  (b) $P(H)<1$  (c) $P(H)=8\cdot\tfrac12$  (d) $P(H^{c})=0$

> [card] P(at least one), step by step
> 1. **Name the complement.** "Not at least one" is "none". Example: not (at least one 1) = every die shows 2 to 6.
> 2. **Find P(none).** Count with the multiplication principle, or multiply independent chances. Example: $\left(\tfrac56\right)^{n}$ for $n$ dice.
> 3. **Subtract from 1.** $P(\text{at least one})=1-P(\text{none})$. Example: two dice give $1-\tfrac{25}{36}=\tfrac{11}{36}$.
> 4. **Never add the parts.** Adding counts overlaps again and can pass 1. Example: $100\cdot\tfrac16>1$.
> 5. **Close to 1 is not 1.** If "none" can happen, $P(\text{at least one})<1$. Example: $\left(\tfrac56\right)^{100}>0$.

#### Check answers · Independent dice

8. **(a)** $0.5\times0.4=0.2$.
9. **(a)** "Head first and head second" is $hh$, which has two heads, so $C$ fails: the three cannot happen together.
10. **(a)** Each die avoids 1 with probability $\tfrac56$, independently.
11. **(a), (b)** Both are $\tfrac{1}{1024}$; (d) is the chance of at least one head.

## Practice

> [card] P(at least one), step by step
> 1. **Name the complement.** Example: not (at least one 1) = every die shows 2 to 6.
> 2. **Find P(none).** Example: $\left(\tfrac56\right)^{n}$ for $n$ dice.
> 3. **Subtract from 1.** Example: two dice give $1-\tfrac{25}{36}=\tfrac{11}{36}$.
> 4. **Never add the parts.** Example: $100\cdot\tfrac16>1$.
> 5. **Close to 1 is not 1.** Example: $\left(\tfrac56\right)^{100}>0$.

1. [NAT] Each item made by a machine is defective with probability 0.01, independently of the other items. The smallest number $m$ of items that must be inspected so that the probability of finding at least one defective item is at least 0.90 is ______.
   Answer: 230
   Solution: **Complement.** $P(\text{at least one defective in }m)=1-0.99^{m}$. **Condition.** $1-0.99^{m}\ge0.90$ gives $0.99^{m}\le0.10$. **Take logarithms** (both are negative, so the inequality turns round when dividing): $m\ge\dfrac{\ln0.10}{\ln0.99}=\dfrac{-2.302585}{-0.010050}\approx229.1$. **Smallest whole number:** $m=\mathbf{230}$. Check: $0.99^{229}\approx0.1003>0.10$ and $0.99^{230}\approx0.0993\le0.10$. (Rice, Problem 18, with independent items.)
2. [MCQ] A system has 8 parts connected in series: it fails if any one part fails. The parts fail independently, each with probability 0.1. The probability that the system fails, to two decimal places, is
   (A) 0.57
   (B) 0.80
   (C) 0.43
   (D) 0.10
   Answer: A
   Solution: **The system works only if all 8 parts work.** $P(\text{works})=0.9^{8}\approx0.4305$ by mutual independence. **Complement.** $P(\text{fails})=1-0.4305\approx\mathbf{0.57}$. (C) is the chance that it works; (B) adds $8\times0.1$.
3. [MSQ] Two fair dice are thrown, and $E$ is the event that at least one die shows a 6. The table lists all 36 equally likely outcomes by the first die (rows) and the second die (columns); a ✓ marks the outcomes in $E$.
   | | 1 | 2 | 3 | 4 | 5 | 6 |
   | --- | --- | --- | --- | --- | --- | --- |
   | 1 | | | | | | ✓ |
   | 2 | | | | | | ✓ |
   | 3 | | | | | | ✓ |
   | 4 | | | | | | ✓ |
   | 5 | | | | | | ✓ |
   | 6 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
   Which of the following statements is/are correct?
   (A) $P(E)=\tfrac{11}{36}$
   (B) $P(E)=\tfrac{1}{6}+\tfrac{1}{6}$
   (C) $P(E^{c})=\tfrac{25}{36}$
   (D) $P(E)=1-\left(\tfrac{1}{6}\right)^{2}$
   Answer: A, C
   Solution: **Count the ticks.** The last column has 6 and the last row has 6, with $(6,6)$ in both: $6+6-1=11$, so $P(E)=\tfrac{11}{36}$: (A). **Complement.** $E^{c}$ = no 6 on either die, $5\times5=25$ outcomes: (C). (B) equals $\tfrac{12}{36}$: it counts $(6,6)$ twice. (D) uses the chance of "both show 6" instead of "neither shows 6". Answer **(A), (C)**.
4. [MCQ] Fifty fair coins are tossed. The probability that at least one coin shows a head **and** at least one coin shows a tail is
   (A) $1-2^{-49}$
   (B) $1-2^{-50}$
   (C) $2^{-49}$
   (D) $1$
   Answer: A
   Solution: **Complement.** The event fails only when all 50 show heads or all 50 show tails. **These two cases do not overlap**, and each has probability $\left(\tfrac12\right)^{50}=2^{-50}$ by mutual independence. So $P(\text{fails})=2\cdot2^{-50}=2^{-49}$, and $P=\mathbf{1-2^{-49}}$. (B) forgets one of the two cases; (D) forgets that "all heads" can happen.

#### Check answers · At least one is one minus none

12. **(a)** $1-\tfrac{25}{36}=\tfrac{11}{36}$.
13. **(a)** Outcomes with two or more 1s are counted several times, so the sum can pass 1.
14. **(a)** $1-0.60=0.40$.
15. **(a)** $1-0.402=0.598\approx0.60$.
16. **(a), (b)** "All tails" can happen, so $P(H)<1$ and $P(H^{c})=\tfrac{1}{256}\ne0$; (c) adds the parts and gives 4.
