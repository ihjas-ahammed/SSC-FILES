# Same truth value in every row

## Previous-year question

Let $p$ and $q$ be any two propositions. Consider the following propositional statements.

$$\begin{aligned}S_1&:\ p\rightarrow q,\\ S_2&:\ \neg p\wedge q,\\ S_3&:\ \neg p\vee q,\\ S_4&:\ \neg p\vee\neg q,\end{aligned}$$

where $\wedge$ denotes conjunction (AND operation), $\vee$ denotes disjunction (OR operation), and $\neg$ denotes negation (NOT operation). Which one of the following options is correct?

(Note: $\equiv$ denotes logical equivalence)

- (A) $S_1\equiv S_3$
- (B) $S_2\equiv S_3$
- (C) $S_2\equiv S_4$
- (D) $S_1\equiv S_4$

## Reading

### Propositions and truth values

A **proposition** is a declarative sentence that is **either true or false, but not both**. "$2+1=3$" is a true proposition. "Toronto is the capital of Canada" is a false proposition. "$x+1=2$" is not a proposition, because its truth depends on the value of $x$. "Read this carefully" is not a proposition, because it does not assert anything.

![A card on a stand that shows a green tick on one face and a red cross on the other face.](assets/term-cues/proposition.jpg)

> [check 1]
> Which sentence is a proposition?
> (a) Close the door.  (b) $x>5$  (c) $7$ is an even number.  (d) Is it raining?

The **truth value** of a proposition is T (true) or F (false). We name propositions with letters such as $p$, $q$ and $r$.

![A two-position switch with one side marked by a lit lamp and the other side by a dark lamp.](assets/term-cues/truth-value.jpg)

> [check 2]
> What is the truth value of the proposition "$3\cdot4=12$"?
> (a) T  (b) F  (c) it has no truth value

### Build new propositions with not, and, or

The **negation** $\neg p$ ("not $p$") has the opposite truth value of $p$.

![A lamp that is on beside a flipped copy of it that is off.](assets/term-cues/negation.jpg)

> [check 3]
> $p$ is "The door is open", and $p$ is true. What is the truth value of $\neg p$?
> (a) T  (b) F

The **conjunction** $p\wedge q$ ("$p$ and $q$") is **true only when both $p$ and $q$ are true**.

![Two switches in a row on one wire: the lamp lights only when both switches are closed.](assets/term-cues/conjunction.jpg)

> [check 4]
> What is the truth value of "$5>3$ and $2>4$"?
> (a) T  (b) F

The **disjunction** $p\vee q$ ("$p$ or $q$") is **false only when both $p$ and $q$ are false**. It is the inclusive or: "$p$ or $q$ or both".

![Two switches side by side on two parallel wires: the lamp lights when either switch is closed.](assets/term-cues/disjunction.jpg)

> [check 5]
> What is the truth value of "$5>3$ or $2>4$"?
> (a) T  (b) F

Here are the truth values of the three operators, one row for each combination of $p$ and $q$:

| $p$ | $q$ | $\neg p$ | $p\wedge q$ | $p\vee q$ |
| --- | --- | --- | --- | --- |
| T | T | F | T | T |
| T | F | F | F | T |
| F | T | T | F | T |
| F | F | T | F | F |

A **compound proposition** is built from propositions with the operators $\neg$, $\wedge$, $\vee$ and others, for example $\neg r\wedge(s\vee t)$.

![Small coloured blocks for single propositions are joined by connector pieces into one bigger block.](assets/term-cues/compound-proposition.jpg)

> [check 6]
> Let $r$ be "It is raining" (true) and $w$ be "It is windy" (false). What is the truth value of the compound proposition $\neg r\vee\neg w$?
> (a) T  (b) F

A **truth table** lists every combination of truth values of the propositions, one combination in each row, and gives the truth value of a compound proposition in each row. ==Work from the inside out==: find the values of the inner parts first, each in its own column.

![A grid of small lamps in rows, each row a different on-off pattern for two switches.](assets/term-cues/truth-table.jpg)

> [look] Why $n$ propositions need $2^{n}$ rows
> $$\begin{aligned}p&:\ \text{T or F} &&2\text{ rows}\\ p,q&:\ 2\times2 &&4\text{ rows}\\ p,q,r&:\ 2\times2\times2 &&8\text{ rows}\\ n\text{ letters}&:\ 2^{n} &&\text{one factor each}\end{aligned}$$

> [check 7]
> How many rows does the truth table of $(p\vee q)\wedge\neg r\wedge s$ need?
> (a) 4  (b) 8  (c) 16  (d) 32

### The conditional statement

Think of a promise: "If you finish the course, then you get a certificate." You finish the course and get no certificate: the promise is broken. In every other case it is kept. If you do not finish, the promise says nothing about you, so it is not broken.

The **conditional statement** $p\rightarrow q$ ("if $p$, then $q$") is **false only when $p$ is true and $q$ is false**. $p$ is the *hypothesis* and $q$ is the *conclusion*.

![Four small scenes of a promise; only the scene where the condition holds and the reward is missing has a red cross.](assets/teach-promise.jpg)

==Form 1: the one false row.== The hypothesis is true and the conclusion is false.

![A bridge with a sign that promises the far side; the walker crosses but the far side is missing, with a red cross.](assets/term-cues/conditional-false-row.jpg)

> [check 8]
> What is the truth value of "If $1+1=2$, then $3$ is an even number"?
> (a) T  (b) F

==Form 2: a false hypothesis.== If $p$ is false, then $p\rightarrow q$ is true, whatever $q$ is.

![A promise card for a race that never started lies on the ground with a green tick: nothing was broken.](assets/term-cues/conditional-false-hypothesis.jpg)

> [check 9]
> What is the truth value of "If $2+2=5$, then the moon is made of cheese"?
> (a) T  (b) F

English has many ways to say $p\rightarrow q$: "$q$ whenever $p$", "$p$ only if $q$", "$q$ unless $\neg p$". In "only if", the part after "only if" is the conclusion.

> [check 10]
> "You can vote only if you are 18 or older." Let $v$ be "you can vote" and $a$ be "you are 18 or older". Which statement is it?
> (a) $v\rightarrow a$  (b) $a\rightarrow v$  (c) $v\wedge a$  (d) $v\vee a$

Three statements come from $p\rightarrow q$ by swapping or negating its parts. Take the statement "If it snows today, then I will ski tomorrow".

==Form A: the converse swaps the parts.== The **converse** of $p\rightarrow q$ is $q\rightarrow p$: "If I ski tomorrow, then it snowed today".

![A one-way arrow from a left card to a right card, beside the same arrow now pointing from right to left.](assets/term-cues/converse.jpg)

> [check 11]
> What is the converse of "If a shape is a square, then it has four sides"?
> (a) If a shape has four sides, then it is a square.  (b) If a shape is not a square, then it does not have four sides.  (c) If a shape does not have four sides, then it is not a square.  (d) A shape is a square and it has four sides.

==Form B: the contrapositive swaps and negates.== The **contrapositive** of $p\rightarrow q$ is $\neg q\rightarrow\neg p$: "If I do not ski tomorrow, then it did not snow today".

![A one-way arrow between two cards, beside the same arrow turned back with both cards flipped over.](assets/term-cues/contrapositive.jpg)

> [check 12]
> What is the contrapositive of "If it rains, then the ground is wet"?
> (a) If the ground is wet, then it rains.  (b) If the ground is not wet, then it does not rain.  (c) If it does not rain, then the ground is not wet.  (d) It rains and the ground is not wet.

==Form C: the inverse negates without a swap.== The **inverse** of $p\rightarrow q$ is $\neg p\rightarrow\neg q$: "If it does not snow today, then I will not ski tomorrow".

![A one-way arrow from a left card to a right card, beside the same arrow with both cards flipped over and the arrow unchanged.](assets/term-cues/inverse.jpg)

> [check 13]
> What is the inverse of "If $n$ is even, then $n^{2}$ is even"?
> (a) If $n^{2}$ is even, then $n$ is even.  (b) If $n$ is not even, then $n^{2}$ is not even.  (c) If $n^{2}$ is not even, then $n$ is not even.  (d) $n$ is even and $n^{2}$ is not even.

### Logical equivalence: compare the columns

Two compound propositions are **logically equivalent** if they have **the same truth value in every row** of the truth table. We write $P\equiv Q$. To test it, ==compare the two columns row by row==. One row with different values is enough to show that they are not equivalent.

![Two different machines take the same four input cards and light exactly the same lamp patterns.](assets/term-cues/logical-equivalence.jpg)

> [check 14]
> Two columns agree in rows 1, 2 and 4 and differ in row 3. Are the two propositions logically equivalent?
> (a) yes  (b) no

![Two different machines receive the same four input cards and light the same lamp pattern for each card.](assets/teach-machines.jpg)

Here is a truth table for a conditional, its contrapositive and its converse:

| $p$ | $q$ | $p\rightarrow q$ | $\neg q\rightarrow\neg p$ | $q\rightarrow p$ |
| --- | --- | --- | --- | --- |
| T | T | T | T | T |
| T | F | F | F | T |
| F | T | T | T | F |
| F | F | T | T | T |

> [check 15]
> Which statement is logically equivalent to $p\rightarrow q$?
> (a) its converse $q\rightarrow p$  (b) its contrapositive $\neg q\rightarrow\neg p$  (c) neither  (d) both

> [check 16]
> In which row do $p\rightarrow q$ and $q\rightarrow p$ have different truth values? Give $(p,q)$.
> (a) (T, T) only  (b) (T, F) and (F, T)  (c) (F, F) only  (d) no row

A **tautology** is a compound proposition that is **true in every row**, whatever the truth values of its parts. For example, $p\vee\neg p$ is a tautology. Two propositions $P$ and $Q$ are logically equivalent exactly when "$P$ if and only if $Q$" is a tautology.

![A lamp that stays lit in every position of every switch.](assets/term-cues/tautology.jpg)

> [check 17]
> Which proposition is a tautology?
> (a) $p\wedge\neg p$  (b) $p\rightarrow p$  (c) $p\wedge q$  (d) $\neg p$

### De Morgan's laws

**De Morgan's laws** tell us how to negate a conjunction and a disjunction. To negate a conjunction, form the disjunction of the negations. To negate a disjunction, form the conjunction of the negations.

==Form 1: not (and).== $\neg(p\wedge q)\equiv\neg p\vee\neg q$.

![A chain of two links breaks; at least one of the two links is broken.](assets/term-cues/de-morgan-not-and.jpg)

> [check 18]
> What is the negation of "The file is large and the network is slow"?
> (a) The file is not large and the network is not slow.  (b) The file is not large, or the network is not slow.  (c) The file is large or the network is slow.  (d) The file is small and the network is slow.

==Form 2: not (or).== $\neg(p\vee q)\equiv\neg p\wedge\neg q$.

![Two doors to a room are both closed, so there is no way in.](assets/term-cues/de-morgan-not-or.jpg)

> [check 19]
> What is the negation of "Ana will sing or Ana will dance"?
> (a) Ana will neither sing nor dance.  (b) Ana will not sing, or Ana will not dance.  (c) Ana will sing and dance.  (d) Ana will dance.

> [look] Form 1 from the rows
> $$\begin{aligned}p\wedge q\text{ is T} &\iff\text{row (T, T)} &&\text{only one T row}\\ \neg(p\wedge q)\text{ is F} &\iff\text{row (T, T)} &&\text{negate the column}\\ \neg p\vee\neg q\text{ is F} &\iff\text{row (T, T)} &&\text{both negations F}\end{aligned}$$

!!Watch out.!! $\neg p\wedge\neg q$ ("neither … nor") is the negation of $p\vee q$, not of $p\wedge q$. Saying "The summer is not hot and not sunny" is a stronger claim than "It is not the case that the summer is hot and sunny".

### A table of useful equivalences

Each line of this table can be checked with a truth table:

| Name | Equivalence |
| --- | --- |
| Double negation | $\neg(\neg p)\equiv p$ |
| Commutative laws | $p\wedge q\equiv q\wedge p$, $\ p\vee q\equiv q\vee p$ |
| De Morgan's laws | $\neg(p\wedge q)\equiv\neg p\vee\neg q$, $\ \neg(p\vee q)\equiv\neg p\wedge\neg q$ |
| Conditional as an or | $p\rightarrow q\equiv\neg p\vee q$ |
| Contrapositive | $p\rightarrow q\equiv\neg q\rightarrow\neg p$ |
| Negated conditional | $\neg(p\rightarrow q)\equiv p\wedge\neg q$ |

==Read the conditional line through its one false row.== $p\rightarrow q$ is false only in the row where the hypothesis is true and the conclusion is false. "Not the hypothesis, or the conclusion" is false in that same row only. Two propositions with the same single false row have the same column.

> [check 20]
> Use the table. Which proposition is logically equivalent to $\neg r\rightarrow s$?
> (a) $r\vee s$  (b) $\neg r\vee s$  (c) $r\wedge s$  (d) $s\rightarrow\neg r$

> [check 21]
> Use the table. Which proposition is the negation of $r\rightarrow s$?
> (a) $\neg r\rightarrow\neg s$  (b) $r\wedge\neg s$  (c) $\neg r\vee s$  (d) $s\rightarrow r$

==Chain the equivalences.== Replace one part at a time with an equivalent part. Each step uses one line of the table. For example:

$$\neg(r\wedge\neg s)\equiv\neg r\vee\neg(\neg s)\equiv\neg r\vee s.$$

> [check 22]
> Which two lines of the table does the chain above use, in order?
> (a) De Morgan, then double negation  (b) double negation, then De Morgan  (c) contrapositive, then De Morgan  (d) commutative, then contrapositive

## Check answers

1. **(c)** It is a declarative sentence and it is false. (a) is an order, (b) depends on $x$ and (d) is a question.
2. **(a)** $3\cdot4=12$ is true.
3. **(b)** A negation has the opposite truth value.
4. **(b)** $2>4$ is false, and a conjunction needs both parts true.
5. **(a)** $5>3$ is true, and a disjunction needs only one true part.
6. **(a)** $\neg r$ is F, but $\neg w$ is T, so the disjunction is T.
7. **(c)** Four letters $p,q,r,s$: $2^{4}=16$ rows.
8. **(b)** The hypothesis is true and the conclusion is false: the one false row.
9. **(a)** The hypothesis is false, so the conditional is true.
10. **(a)** The part after "only if" is the conclusion: if you can vote, then you are 18 or older.
11. **(a)** The converse swaps the hypothesis and the conclusion. (c) is the contrapositive and (b) is the inverse.
12. **(b)** Swap the parts and negate both.
13. **(b)** Negate both parts and keep the order.
14. **(b)** Equivalent columns agree in every row.
15. **(b)** The columns of $p\rightarrow q$ and $\neg q\rightarrow\neg p$ agree in all four rows. The converse differs in two rows.
16. **(b)** Row (T, F): F and T. Row (F, T): T and F.
17. **(b)** $p\rightarrow p$ could be false only if $p$ were true and false at the same time. (a) is false in every row.
18. **(b)** Form 1: not (large and slow) is (not large) or (not slow).
19. **(a)** Form 2: not (sing or dance) is (not sing) and (not dance).
20. **(a)** Conditional as an or gives $\neg(\neg r)\vee s$, and double negation gives $r\vee s$.
21. **(b)** Negated conditional: the hypothesis is true and the conclusion is false.
22. **(a)** De Morgan's law changes $\neg(r\wedge\neg s)$ to $\neg r\vee\neg(\neg s)$; double negation changes $\neg(\neg s)$ to $s$.

## Practice

1. Use De Morgan's laws to find the negation of each statement. (a) Jan is rich and happy. (b) Carlos will bicycle or run tomorrow. (c) Mei walks or takes the bus to class. (d) Ibrahim is smart and hard working.
2. Use truth tables to show that (a) $p\vee(p\wedge q)\equiv p$ and (b) $p\wedge(p\vee q)\equiv p$.
3. Write the converse, the contrapositive and the inverse of "If it snows today, then I will ski tomorrow." Which of the three is logically equivalent to the original statement? Give a truth-table reason.
4. Let $p$ and $q$ be any two propositions. Consider $T_1: p\rightarrow\neg q$, $T_2: \neg p\vee\neg q$, $T_3: q\rightarrow p$ and $T_4: p\wedge\neg q$. Which one of the following options is correct? (A) $T_1\equiv T_2$ (B) $T_1\equiv T_3$ (C) $T_2\equiv T_4$ (D) $T_3\equiv T_4$
