# Count the sets that fail

## Previous-year question

Let $M$ be a randomly chosen non-empty subset of $S=\{1,2,3,\dots,2026\}$.

Which of the following is the probability that the product of all the elements of $M$ is even?

- (A) $2^{1013}\,(2^{1013}-1)/2^{2026}$
- (B) $2^{1013}/2^{2026}$
- (C) $2^{1013}\,(2^{1013}-1)/(2^{2026}-1)$
- (D) $1/(2^{2026}-1)$

## Reading

### In or out: counting subsets

A *set* is a collection of different things, its *elements*, written in braces: $\{2,4,7\}$. The order does not matter. A **subset** of $S$ is ==a set whose elements all come from $S$.== The set $S$ is a subset of itself.

![A tray with six different solids; a smaller tray holds copies of three of them.](assets/term-cues/subset.jpg)

> [check 1]
> Which set is a subset of $\{2,4,7\}$?
> (a) $\{2,5\}$  (b) $\{4,7\}$  (c) $\{4,8\}$  (d) $\{1,7\}$

> [twin 1]
> Which set is a subset of $\{1,3,9\}$?
> (a) $\{3,4\}$  (b) $\{0,1\}$  (c) $\{2,9\}$  (d) $\{1,9\}$
> Answer: **(d)** 1 and 9 are both elements of $\{1,3,9\}$. Each other set has an element from outside.

The **empty set** $\emptyset=\{\}$ is ==the set with no elements.== It is a subset of every set, because it has no element that could come from outside.

![One open tray with nothing in it.](assets/term-cues/empty-set.jpg)

> [check 2]
> How many elements does $\emptyset$ have, and is it a subset of $\{5,6\}$?
> (a) 0 elements, yes  (b) 0 elements, no  (c) 1 element, yes  (d) 1 element, no

> [twin 2]
> Which list shows all the subsets of $\{8\}$?
> (a) $\{8\}$ only  (b) $\emptyset$ only  (c) $\emptyset$ and $\{8\}$  (d) $8$ and $\{8\}$
> Answer: **(c)** The element 8 is out or in: this gives $\emptyset$ and $\{8\}$.

To build a subset, go through the elements of $S$ one by one. Each element makes an **in-or-out choice**: ==it is in the subset or it is out of it, 2 ways.== When choices are made one after another, the numbers of ways **multiply**. A set with $n$ elements therefore has

$$\underbrace{2\cdot2\cdots2}_{n}=2^n\ \text{subsets.}$$

![A row of four switches, two up and two down.](assets/term-cues/in-or-out.jpg)

> [see] The subsets of {1, 2, 3}
> | 1 | 2 | 3 | Subset |
> | --- | --- | --- | --- |
> | out | out | out | $\emptyset$ |
> | in | out | out | $\{1\}$ |
> | out | in | out | $\{2\}$ |
> | out | out | in | $\{3\}$ |
> | in | in | out | $\{1,2\}$ |
> | in | out | in | $\{1,3\}$ |
> | out | in | in | $\{2,3\}$ |
> | in | in | in | $\{1,2,3\}$ |
> <->
> Three choices with 2 ways each: $2\cdot2\cdot2=2^3=8$ rows. The first row, "all out", is the empty set.

![A panel of six switches, three up and three down, beside a tray that holds three solids.](assets/teach-switches.jpg)

> [check 3]
> How many subsets does a set with 5 elements have?
> (a) 10  (b) 25  (c) 31  (d) 32

> [twin 3]
> How many subsets does a set with 6 elements have?
> (a) 63  (b) 64  (c) 36  (d) 12
> Answer: **(b)** $2^6=64$. The value 63 leaves out the empty set.

A **non-empty subset** ==has at least one element.== Only one subset, $\emptyset$, is not of this kind. So a set with $n$ elements has $2^n-1$ non-empty subsets.

![Four trays: the empty one is pushed aside, the other three hold at least one ball each.](assets/term-cues/non-empty-subset.jpg)

> [check 4]
> How many non-empty subsets does a set with 4 elements have?
> (a) 16  (b) 8  (c) 15  (d) 14

> [twin 4]
> How many non-empty subsets does a set with 3 elements have?
> (a) 7  (b) 8  (c) 6  (d) 3
> Answer: **(a)** $2^3-1=7$.

### When is a product even?

An **even number** is ==a whole number that is 2 times a whole number: $2,4,6,\dots$== 

![Six balls in three neat pairs.](assets/term-cues/even-number.jpg)

> [check 5]
> How many numbers in $\{1,2,\dots,9\}$ are even?
> (a) 4  (b) 5  (c) 3  (d) 9

> [twin 5]
> How many numbers in $\{1,2,\dots,15\}$ are even?
> (a) 8  (b) 6  (c) 7  (d) 15
> Answer: **(c)** 2, 4, 6, 8, 10, 12, 14: seven numbers.

An **odd number** is ==a whole number that is not even: $1,3,5,\dots$== In $\{1,2,\dots,2m\}$ the numbers take turns, so exactly $m$ are odd and $m$ are even. In $\{1,2,\dots,2m+1\}$ there is one more odd number.

![Seven balls: three pairs and one single ball.](assets/term-cues/odd-number.jpg)

> [check 6]
> How many numbers in $\{1,2,\dots,11\}$ are odd?
> (a) 5  (b) 6  (c) 11  (d) 7

> [twin 6]
> How many numbers in $\{1,2,\dots,13\}$ are odd?
> (a) 6  (b) 13  (c) 8  (d) 7
> Answer: **(d)** 1, 3, 5, 7, 9, 11, 13: seven numbers.

The **parity of a product** (even or odd) ==follows one rule: one even factor makes the whole product even. The product is odd only when every factor is odd.==

![A machine with three funnels; one copper ball among the inputs makes the output copper.](assets/term-cues/parity-of-product.jpg)

> [look] Why one even factor is enough
> $$\begin{aligned}&a=2k &&\text{one even factor}\\ &a\cdot b\cdot c=2\,(k\,b\,c) &&\text{take out the }2\\ &\text{even} &&2\times\text{a whole number}\\ &(2k+1)(2l+1)=2(2kl+k+l)+1 &&\text{two odd factors}\\ &\text{odd} &&\text{not a multiple of }2\end{aligned}$$
> The same reasoning works for any prime $p$ (3, 5, 7, …): a product is a multiple of $p$ exactly when at least one factor is.

![Two trays: the left one holds only pale balls; the right one holds one copper cube as well, and its whole floor is copper.](assets/teach-one-even.jpg)

> [check 7]
> Which product is odd?
> (a) $3\cdot4\cdot5$  (b) $2\cdot7\cdot9$  (c) $3\cdot5\cdot6$  (d) $3\cdot5\cdot9$

> [twin 7]
> Which product is odd?
> (a) $5\cdot7\cdot11$  (b) $5\cdot8\cdot11$  (c) $2\cdot3\cdot5$  (d) $7\cdot9\cdot10$
> Answer: **(a)** All three factors are odd. Each other product has one even factor.

So a subset has an odd product exactly when **all** its elements are odd, that is, when it is a subset of the odd numbers only.

> [check 8]
> How many non-empty subsets of $\{1,2,3,4,5\}$ have an odd product?
> (a) 8  (b) 3  (c) 7  (d) 31

> [twin 8]
> How many non-empty subsets of $\{1,2,\dots,7\}$ have an odd product?
> (a) 16  (b) 15  (c) 127  (d) 4
> Answer: **(b)** The odd numbers are 1, 3, 5, 7. They have $2^4-1=15$ non-empty subsets.

#### Check answers · In or out: counting subsets

1. **(b)** 4 and 7 are both elements of $\{2,4,7\}$. The numbers 5, 8 and 1 are not.
2. **(a)** The empty set has 0 elements and is a subset of every set.
3. **(d)** $2^5=32$. The value 31 leaves out the empty set.
4. **(c)** $2^4-1=15$.

### One minus the sets that fail

The **sample space** is ==the set of all results that can happen.== If a **non-empty** subset of an $n$-element set is chosen, the sample space has $2^n-1$ results, not $2^n$, because the empty set cannot happen.

![A board covered by a grid of equal cards inside one low wall.](assets/term-cues/sample-space.jpg)

> [check 9]
> A non-empty subset of $\{a,b,c\}$ is chosen at random. How many results are in the sample space?
> (a) 8  (b) 7  (c) 3  (d) 6

> [twin 9]
> A non-empty subset of a set with 5 elements is chosen at random. How many results are in the sample space?
> (a) 32  (b) 5  (c) 25  (d) 31
> Answer: **(d)** $2^5-1=31$: the empty set is not allowed.

"Randomly chosen" means that all results are **equally likely**: ==each result has the same probability.== Then the probability of an *event* (a set of results) is a ratio of counts:

$$P(\text{event})=\frac{\text{number of results in the event}}{\text{number of results in the sample space}}.$$

![Five boxes of the same size on a level beam.](assets/term-cues/equally-likely.jpg)

> [check 10]
> A box has 8 equal tickets, and 3 of them are red. One ticket is drawn at random. What is $P(\text{red})$?
> (a) $\tfrac35$  (b) $\tfrac13$  (c) $\tfrac58$  (d) $\tfrac38$

> [twin 10]
> A box has 10 equal tickets, and 7 of them are blue. One ticket is drawn at random. What is $P(\text{blue})$?
> (a) $\tfrac{7}{10}$  (b) $\tfrac{7}{3}$  (c) $\tfrac{3}{10}$  (d) $\tfrac17$
> Answer: **(a)** 7 of the 10 equally likely tickets are blue.

The **complement** of an event is ==everything in the sample space that is not in the event: "the event does not happen".== So $P(\text{event})=1-P(\text{complement})$. Use it when the complement is easier to count.

![A square board cut into a small corner piece and the large rest.](assets/term-cues/complement.jpg)

> [check 11]
> What is the complement of "the product of the elements is even"?
> (a) all elements are odd  (b) some element is odd  (c) no element is odd  (d) one element is odd

> [twin 11]
> What is the complement of "at least one element is below 5"?
> (a) some element is 5 or more  (b) one element is 5 or more  (c) all elements are 5 or more  (d) all elements are below 5
> Answer: **(c)** "At least one is below 5" fails only when none is below 5, that is, when all are 5 or more.

**Subtract the same set on both sides.** The empty set is not in the sample space, so it is not in the complement either. Leave it out of **both** counts.

> [see] A random non-empty subset of {1, 2, 3, 4}: is the product even?
> | Count | Which sets | Number |
> | --- | --- | --- |
> | all results | non-empty subsets of $\{1,2,3,4\}$ | $2^4-1=15$ |
> | fail (odd product) | $\{1\},\{3\},\{1,3\}$ | $2^2-1=3$ |
> | event (even product) | the rest | $15-3=12$ |
> <->
> $P(\text{even})=\dfrac{12}{15}$. The division by 16 is the usual mistake: it counts the empty set as a result.

> [check 12 msq]
> A non-empty subset of $\{1,2,3,4,5\}$ is chosen at random. Which statements are true?
> (a) the sample space has 31 results  (b) 7 results have an odd product  (c) $P(\text{even product})=\tfrac{24}{32}$  (d) $P(\text{even product})=\tfrac{24}{31}$

> [twin 12]
> A non-empty subset of $\{1,2,\dots,6\}$ is chosen at random. Which statements are true?
> (a) the sample space has 64 results  (b) 7 results have an odd product  (c) $P(\text{even product})=\tfrac{56}{63}$  (d) $P(\text{even product})=\tfrac{57}{64}$
> Answer: **(b), (c)** There are $2^6-1=63$ results. The odd numbers 1, 3, 5 give $2^3-1=7$ of them, and $63-7=56$.

**Write the count as a product.** Exam options often show the count in factored form.

> [look] Factor a difference of powers of 2
> $$\begin{aligned}&(2^{2m}-1)-(2^m-1) &&\text{all minus fail}\\ &=2^{2m}-2^m &&\text{the }1\text{s cancel}\\ &=2^m\cdot2^m-2^m &&2^{2m}=2^m\cdot2^m\\ &=2^m\,(2^m-1) &&\text{take out }2^m\end{aligned}$$
> Check with $m=2$: $4\cdot3=12$, as in the table above. The factors have a meaning too: any choice of the $m$ odd numbers, times a **non-empty** choice of the $m$ even numbers.

> [check 13]
> Which expression is equal to $2^{2m}-2^m$?
> (a) $2^m$  (b) $2^{2m-1}$  (c) $2^m(2^m-1)$  (d) $2^m(2^m+1)$

> [twin 13]
> Which expression is equal to $2^{3m}-2^m$?
> (a) $2^{2m}$  (b) $2^m(2^{3}-1)$  (c) $2^m(2^m-1)$  (d) $2^m(2^{2m}-1)$
> Answer: **(d)** $2^{3m}=2^m\cdot2^{2m}$, so take out $2^m$ and $2^{2m}-1$ is left.

> [card] Probability for a random subset
> 1. **Each element is in or out: $2^n$ subsets.** Example: 5 elements give 32.
> 2. **"Non-empty" removes one: $2^n-1$ results.** Example: 4 elements give 15.
> 3. **A product is even when at least one factor is even.** Example: $3\cdot4\cdot5$ is even, $3\cdot5\cdot9$ is odd.
> 4. **Count the complement: all elements odd.** Example: $\{1,2,3,4\}$ has 3 such sets.
> 5. **Leave out the empty set above and below the line.** Example: $\tfrac{15-3}{15}$, not $\tfrac{16-3}{16}$.
> 6. **Factor the count.** Example: $2^4-2^2=2^2(2^2-1)=12$.

#### Check answers · When is a product even?

5. **(a)** 2, 4, 6, 8: four numbers.
6. **(b)** 1, 3, 5, 7, 9, 11: six numbers.
7. **(d)** 3, 5 and 9 are all odd. Each other product has one even factor.
8. **(c)** The odd numbers are 1, 3, 5. They have $2^3-1=7$ non-empty subsets.

## Practice

> [card] Probability for a random subset
> 1. **Each element is in or out: $2^n$ subsets.** Example: 5 elements give 32.
> 2. **"Non-empty" removes one: $2^n-1$ results.** Example: 4 elements give 15.
> 3. **A product is even when at least one factor is even.** Example: $3\cdot4\cdot5$ is even, $3\cdot5\cdot9$ is odd.
> 4. **Count the complement: all elements odd.** Example: $\{1,2,3,4\}$ has 3 such sets.
> 5. **Leave out the empty set above and below the line.** Example: $\tfrac{15-3}{15}$, not $\tfrac{16-3}{16}$.
> 6. **Factor the count.** Example: $2^4-2^2=2^2(2^2-1)=12$.

1. [MCQ] Let $M$ be a randomly chosen non-empty subset of $\{1,2,\dots,9\}$. What is the probability that the product of all the elements of $M$ is a multiple of 3?
   (A) $2^{6}(2^{3}-1)/(2^{9}-1)$
   (B) $2^{6}(2^{3}-1)/2^{9}$
   (C) $(2^{3}-1)/(2^{9}-1)$
   (D) $2^{6}/(2^{9}-1)$
   Answer: A
   Solution: **When it fails.** 3 is prime, so the product is a multiple of 3 when at least one element is. The multiples are 3, 6, 9, and the other 6 numbers are not. **Count.** All results: $2^9-1=511$. Fail: non-empty subsets of the other 6 numbers, $2^6-1=63$. Event: $511-63=448=2^9-2^6=2^6(2^3-1)$. **Divide** by $2^9-1$, not by $2^9$. Answer **(A)**.
1b. [MCQ] Let $M$ be a randomly chosen non-empty subset of $\{1,2,\dots,10\}$. What is the probability that the product of all the elements of $M$ is a multiple of 5?
   (A) $2^{8}(2^{2}-1)/2^{10}$
   (B) $2^{8}/(2^{10}-1)$
   (C) $2^{8}(2^{2}-1)/(2^{10}-1)$
   (D) $(2^{2}-1)/(2^{10}-1)$
   Answer: C
   Solution: **Count.** The multiples of 5 are 5 and 10, and the other 8 numbers are not. All results: $2^{10}-1$. Fail: $2^8-1$. Event: $2^{10}-2^8=2^8(2^2-1)=768$. Divide by $2^{10}-1$. Answer **(C)**.
2. [NAT] The number of non-empty subsets of $\{1,2,\dots,8\}$ whose product of elements is even is ______ .
   Answer: 240
   Solution: **All.** $2^8-1=255$. **Fail.** The odd numbers 1, 3, 5, 7 have $2^4-1=15$ non-empty subsets. **Event.** $255-15=\mathbf{240}=2^4(2^4-1)$.
2b. [NAT] The number of non-empty subsets of $\{1,2,\dots,7\}$ whose product of elements is even is ______ .
   Answer: 112
   Solution: **All.** $2^7-1=127$. **Fail.** The odd numbers 1, 3, 5, 7 have $2^4-1=15$ non-empty subsets. **Event.** $127-15=\mathbf{112}=2^4(2^3-1)$: four odd and three even numbers.
3. [MSQ] A non-empty subset $M$ of $\{1,2,3,4,5,6\}$ is chosen at random. Which of the following statements is/are correct?
   (A) $P(6\in M)=\tfrac{32}{63}$
   (B) $P(\text{product of }M\text{ is odd})=\tfrac{1}{9}$
   (C) $P(M\text{ has one element})=\tfrac{6}{64}$
   (D) $P(6\in M)=\tfrac{1}{2}$
   Answer: A, B
   Solution: **Sample space.** $2^6-1=63$ results. **6 in $M$.** The other 5 numbers are in or out: $2^5=32$ sets, all non-empty. So $\tfrac{32}{63}$: (A) is true and (D) is false. It is a little more than $\tfrac12$, because the one missing result, $\emptyset$, does not contain 6. **Odd product.** Non-empty subsets of $\{1,3,5\}$: 7, and $\tfrac{7}{63}=\tfrac19$: (B) is true. **One element.** 6 sets, so $\tfrac{6}{63}$: (C) is false. Answer **(A), (B)**.
3b. [MSQ] A non-empty subset $M$ of $\{1,2,3,4,5\}$ is chosen at random. Which of the following statements is/are correct?
   (A) $P(5\in M)=\tfrac{1}{2}$
   (B) $P(M\text{ has one element})=\tfrac{5}{31}$
   (C) $P(\text{product of }M\text{ is even})=\tfrac{24}{31}$
   (D) $P(\text{product of }M\text{ is odd})=\tfrac{8}{31}$
   Answer: B, C
   Solution: **Sample space.** $2^5-1=31$ results. **5 in $M$.** $2^4=16$ sets, so $\tfrac{16}{31}$: (A) is false. **One element.** 5 sets: (B) is true. **Odd product.** Non-empty subsets of $\{1,3,5\}$: 7, so $\tfrac{7}{31}$: (D) is false, and even is $\tfrac{24}{31}$: (C) is true. Answer **(B), (C)**.
4. [NAT] A subset of $\{1,2,3,4,5,6\}$ is chosen at random, and this time the empty set is allowed too. The product of the empty set is taken as 1. The probability that the product is even is ______ . (Rounded off to three decimal places)
   Answer: 0.875 (0.874 to 0.876)
   Solution: **Sample space.** Now the empty set is a result, so there are $2^6=64$. **Fail.** All subsets of $\{1,3,5\}$, with the empty set (product 1, odd): $2^3=8$. **Event.** $\tfrac{64-8}{64}=\tfrac{56}{64}=\mathbf{0.875}$. The allowed set changed, so both counts changed.
4b. [NAT] A subset of $\{1,2,3,4,5\}$ is chosen at random, and this time the empty set is allowed too. The product of the empty set is taken as 1. The probability that the product is even is ______ . (Rounded off to two decimal places)
   Answer: 0.75 (0.745 to 0.755)
   Solution: **Sample space.** $2^5=32$ results. **Fail.** All subsets of $\{1,3,5\}$: $2^3=8$. **Event.** $\tfrac{32-8}{32}=\mathbf{0.75}$.

#### Check answers · One minus the sets that fail

9. **(b)** $2^3-1=7$: the empty set is not allowed.
10. **(d)** 3 of the 8 equally likely tickets are red.
11. **(a)** The product is not even exactly when it is odd, and it is odd only when every element is odd.
12. **(a), (b), (d)** There are $2^5-1=31$ results. The odd numbers 1, 3, 5 give $2^3-1=7$, and $31-7=24$. (c) divides by 32, which counts the empty set.
13. **(c)** $2^{2m}=2^m\cdot2^m$, so take out $2^m$ and $2^m-1$ is left.
