# Week 1 repair — what the test showed {tab=WEEK 1}

The Week 1 test had 100 questions. You were right on 34 of the 62 that you answered (55%), and you left 38 blank. Most of the lost marks are blanks. This part re-teaches each Week 1 topic that lost marks, with new examples. The test questions themselves are in the question explorer: redo them after each section.

| Section | Week 1 reading | Test result | Redo these test items |
| --- | --- | --- | --- |
| B1 | 2.4 Python lists, 4.3 sets and loops | 0 of 6 answered right | Q36–40, Q71–73 |
| B2 | 4.2 Implication and tautologies | 2 of 7 | Q64, 65, 67, 68, 69 |
| B3 | 5.4 Quantifiers and exceptions | all 7 blank | Q94–100 |
| B4 | 3.1 Binomial counts, 5.1 events | 0 of 3; 4 blank | Q41–44, Q82–85 |
| B5 | 3.3 Nearest neighbours | 0 of 2 | Q50–53 |
| B6 | 3.4 Entropy and information gain | 2 right, 5 blank | Q55–59 |
| B7 | 2.1 Heuristics, 4.4 BFS and DFS | 4 right, 3 wrong, 7 blank | Q22, 24–27, 75–80 |
| B8 | Short repairs: 1.1, 1.2, 1.3, 1.4, 2.2, 2.3, 4.1, 5.2, 5.3 | one or two each | listed on each card |

## B1 · Python tracing: names, lists and sets {disc=Programming, DS & Algorithms | q=Test Q36–40, Q71–73}

**What slipped.** All six answered Python items were wrong. Each wrong answer missed one of four facts: whether a line **mutates** a list or **rebinds** a name, what a method **returns**, whether a loop reads a **live** list, and whether a name inside a function is **local**.

### The words you need

:::cue cues-2-1 | Two luggage tags tied to the same box.
Two names are **aliases** when they refer to the same object. `b = a` makes no copy: it ties a second name to the list that `a` names.
:::

:::check
`a = [1]; b = a; b.append(2)`. What is `a`?
(a) `[1]`  (b) `[1, 2]`  (c) `[2]`
:::

:::ans Check
**(b)** One list, two names.
:::

:::cue cues-2-2 | A hand drops a marble into the same tagged box.
To **mutate** a list is to change the object itself: `append`, `extend`, `insert`, `sort`, `reverse`, `x[i] = v` and `+=` on a list. Every alias sees the change.
:::

:::check
Which line mutates the list `a`?
(a) `a = a + [3]`  (b) `a += [3]`  (c) `c = a[:]`
:::

:::ans Check
**(b)** On a list, `+=` extends in place.
:::

:::cue cues-2-3 | A tag string is cut from one box and tied to a new box.
To **rebind** a name is to point it at a different object with `=`. The old object does not change, and its other names still see the old contents. `a = a + [3]` builds a new list, then rebinds `a`.
:::

:::check
`a = [1]; b = a; a = a + [2]`. What is `b`?
(a) `[1]`  (b) `[1, 2]`
:::

:::ans Check
**(a)** Only `a` moved to the new list.
:::

:::cue cues-2-4 | Two boxes with the same marbles, one tag each.
A **copy** is a new list with the same items: `a[:]`, `list(a)`, `a.copy()`, `sorted(a)`, `a[::-1]`. Changing the copy does not change `a`.
:::

:::check
`a = [3, 1]; s = sorted(a)`. Is `s is a` true?
(a) yes  (b) no
:::

:::ans Check
**(b)** `sorted` returns a new list.
:::

:::cue cues-2-5 | A machine reorders a box and hands back an empty tray.
A method that mutates in place **returns `None`**: `append`, `sort`, `reverse`, `insert`, `extend`. Saving its result gives `None`, not the list.
:::

:::check
`y = [2, 1].sort()`. What is `y`?
(a) `[1, 2]`  (b) `None`  (c) `[2, 1]`
:::

:::ans Check
**(b)**
:::

:::cue cues-2-6 | A pointer waits over one box while a hand swaps a box further along.
A `for` loop reads the list **live**: it keeps a position, and on each step it reads the item that is at that position **now**. A change to a later item is seen when the loop gets there.
:::

:::check
`d = [1, 2, 3]`; in the first step of `for v in d:` the body runs `d[2] = 9`. What is `v` in the third step?
(a) 3  (b) 9
:::

:::ans Check
**(b)** The loop reads position 2 when it gets there.
:::

:::cue cues-2-9 | Inside a room, a tag reaches out to a box outside.
A **local name** is a name assigned inside a function. A parameter is local too. Rebinding it (`d = []`) changes only the function's own name; mutating through it (`d[0] = 5`) changes the caller's list.
:::

:::check
`def f(d): d = [0]`. After `x = [7]; f(x)`, what is `x`?
(a) `[0]`  (b) `[7]`
:::

:::ans Check
**(b)** Rebinding a local name does not touch the caller's list.
:::

### Rules used

:::theorem The four questions for every line
1. **Mutate or rebind?** A method or `+=` on a list mutates; `name = ...` rebinds.
2. **What does it return?** In-place methods return `None`; `sorted`, slices and `+` return new lists.
3. **Live list?** A loop reads each position at the moment it gets there.
4. **Local?** A rebind inside a function stays inside it.
:::

:::theorem The trace table
Before you look at the options, write **one row per line**: each name, the object it refers to (give objects labels $L_1, L_2,\dots$), and that object's contents.
:::

### Worked examples

:::example Worked example 1 · `+=` versus `= a + ...`
![A tag moves to a new box while a second tag stays on the old box.](teach/teach-D-2.jpg){side}
```python
a = [1, 2]
b = a
a += [3]
a = a + [4]
b.append(5)
print(a, b)
```
| Line | `a` → | `b` → | Objects |
| --- | --- | --- | --- |
| `b = a` | $L_1$ | $L_1$ | $L_1=[1,2]$ |
| `a += [3]` | $L_1$ | $L_1$ | $L_1=[1,2,3]$ (mutate) |
| `a = a + [4]` | $L_2$ | $L_1$ | $L_2=[1,2,3,4]$ (new) |
| `b.append(5)` | $L_2$ | $L_1$ | $L_1=[1,2,3,5]$ |

Output: `[1, 2, 3, 4] [1, 2, 3, 5]`.
:::

:::example Worked example 2 · What a method returns
![A machine reorders the box and hands back an empty tray.](cues/cues-2-5.jpg){side}
```python
x = [3, 1, 2]
y = x.sort()
z = sorted(x, reverse=True)
z.insert(1, 7)
print(y, x, z)
```
1. **`x.sort()`** mutates $x$ to `[1, 2, 3]` and returns `None`, so `y` is `None`.
2. **`sorted(...)`** makes a new list `[3, 2, 1]`.
3. **`z.insert(1, 7)`** puts 7 at index 1: `[3, 7, 2, 1]`.

Output: `None [1, 2, 3] [3, 7, 2, 1]`.
:::

:::example Worked example 3 · Inside a function: mutate through, rebind locally
![A room with its own tag that reaches out to a box outside.](teach/teach-D-3.jpg){side}
```python
def f(nums):
    for v in nums:
        v = v * 10
def g(d):
    for j in range(len(d)):
        d[j] = d[j] + 1
    d = []
data = [1, 2]
f(data)
g(data)
print(data)
```
1. **`f`.** `v = v * 10` rebinds the loop name `v` only. Integers cannot change, so `data` stays `[1, 2]`.
2. **`g`.** `d[j] = ...` mutates the caller's list: `[2, 3]`.
3. **`d = []`.** Rebinds the local `d` only.

Output: `[2, 3]`.
:::

:::example Worked example 4 · A loop that reads a live list
![A pointer over the second box while a hand swaps the third box.](teach/teach-D-4.jpg){side}
```python
d = [5, 6, 7, 8]
it = iter(d)
a = next(it)
d[1] = 60
b = next(it)
rest = list(it)
print(a, b, len(rest))
```
1. **`next(it)`** reads position 0: `a = 5`. The iterator now waits at position 1.
2. **`d[1] = 60`** changes the item at position 1 before it is read.
3. **`next(it)`** reads position 1 now: `b = 60`. Positions 2 and 3 remain.

Output: `5 60 2`.
:::

### Sets in one table

:::cue cues-2-7 | Two rings with only the overlap filled.
The **intersection** `A & B` keeps the items in both sets. The **union** `A | B` keeps the items in either.
:::

:::check
`{1, 2, 3} & {2, 3, 4}` is
(a) `{2, 3}`  (b) `{1, 2, 3, 4}`  (c) `{1, 4}`
:::

:::ans Check
**(a)**
:::

:::cue cues-2-8 | Two rings with only the two crescents filled.
The **symmetric difference** `A ^ B` keeps the items in exactly one of the sets. The **difference** `A - B` keeps the items of `A` that are not in `B`.
:::

:::check
`{1, 2, 3} ^ {2, 3, 4}` is
(a) `{2, 3}`  (b) `{1, 4}`  (c) `{1}`
:::

:::ans Check
**(b)**
:::

:::example Worked example 5 · A while-loop on sets
```python
A = {1, 2, 3}
B = {3, 4}
while 3 in A:
    A = A - B
    B = B | {1}
print(A, B)
```
**Round 1.** $3\in A$. $A=\{1,2,3\}-\{3,4\}=\{1,2\}$. $B=\{3,4\}\cup\{1\}=\{1,3,4\}$. **Test again.** $3\notin A$: stop.

Output: `{1, 2} {1, 3, 4}`.
:::

### Practice

:::new B1.1
```python
p = [0]
q = p
p = p + [1]
q += [2]
print(p, q)
```
Write the output.
:::

:::ans B1.1
`[0, 1] [0, 2]`. `p` moved to a new list; `q += [2]` mutates the old one.
:::

:::new B1.2
```python
r = [4, 5, 6]
s = r[::-1]
t = r.reverse()
print(r, s, t, s is r)
```
:::

:::ans B1.2
`[6, 5, 4] [6, 5, 4] None False`.
:::

:::new B1.3
```python
def h(xs):
    xs.append(len(xs))
    xs = [9]
    xs.append(1)
m = [7]
h(m)
h(m)
print(m)
```
:::

:::ans B1.3
`[7, 1, 2]`. Each call appends the current length to `m`; the rebind to `[9]` is local.
:::

:::new B1.4
```python
d = [1, 2, 3, 4]
for i, v in enumerate(d):
    if i == 0:
        d[2] = 30
    print(v, end=' ')
```
:::

:::ans B1.4
`1 2 30 4`.
:::

:::new B1.5
```python
S = {1, 2, 3}
T = {2, 3, 4}
k = 0
while 2 in S:
    S = S ^ T
    T = T & {1, 2, 3}
    k += 1
print(k, S, T)
```
:::

:::ans B1.5
`1 {1, 4} {2, 3}`. After one round $2\notin S$.
:::

:::new B1.6
Is `A - (B | C) == (A - B) | (A - C)` true for all sets? Give a counterexample or a reason. Then say why `lst.pop(0)` on a list of $n$ items costs $O(n)$.
:::

:::ans B1.6
False. $A=\{1,2\}$, $B=\{1\}$, $C=\{2\}$: left $\varnothing$, right $\{1,2\}$. (The true identity uses `&`.) `pop(0)` shifts each of the other $n-1$ items one place left.
:::

## B2 · Implication and tautologies {disc=General Aptitude | q=Test Q64, 65, 67, 68, 69}

**What slipped.** Four wrong and one blank. The test asked for tautologies and for rows where two formulas differ. The fast tool is to **hunt for the one row that makes a formula false**.

:::cue cues-3-1 | Four cases of a promise; only "scroll but no medal" is crossed.
The **conditional** $p\to q$ is false in **one row only**: $p$ true and $q$ false. In the other three rows it is true.
:::

:::check
$p$: "you finish the project", $q$: "you get a medal". In which case is the promise $p\to q$ broken?
(a) finish, medal (b) finish, no medal (c) no finish, medal (d) no finish, no medal
:::

:::ans Check
**(b)**
:::

:::cue cues-3-2 | A promise about an empty room; a tick floats above it.
A conditional with a false hypothesis is true: this is **vacuous truth**. "Every student in this empty room got a medal" is true, because no student breaks it.
:::

:::check
$p$ is false. What is the value of $p\to q$?
(a) true (b) false (c) depends on $q$
:::

:::ans Check
**(a)**
:::

:::cue cues-3-3 | A column of eight lamps, all lit.
A **tautology** is true in every row of its truth table. To refute "tautology", find one false row.
:::

:::check
Is $p\vee\neg p$ a tautology?
(a) yes (b) no
:::

:::ans Check
**(a)** One of $p$, $\neg p$ is always true.
:::

:::cue cues-3-4 | A column of eight lamps, all dark.
A **contradiction** is false in every row. To show it, prove that no row makes it true.
:::

:::check
Is $p\wedge\neg p$ a contradiction?
(a) yes (b) no
:::

:::ans Check
**(a)**
:::

### Rules used

:::theorem The row hunt
To test "$A\to B$ is a tautology": try to make $A$ true and $B$ false at the same time. If you can, that row refutes it. If the attempt forces a variable to be both T and F, it is a tautology.
:::

:::theorem Useful tautologies
**Modus tollens** $((p\to q)\wedge\neg q)\to\neg p$. **Hypothetical syllogism** $((p\to q)\wedge(q\to r))\to(p\to r)$. **Addition** $p\to(p\vee q)$.
:::

### Worked examples

:::example Worked example 1 · A tautology by the row hunt
Is $(p\wedge q)\to(p\vee r)$ a tautology?

1. **Make the conclusion false.** $p\vee r=\mathrm F$ needs $p=\mathrm F$ and $r=\mathrm F$.
2. **Make the hypothesis true.** $p\wedge q=\mathrm T$ needs $p=\mathrm T$.
3. **Clash.** $p$ cannot be both. No false row: **tautology**.
:::

:::example Worked example 2 · Refuted by one row
Is $(p\to q)\to(q\to p)$ a tautology?

1. **Make $q\to p$ false.** $q=\mathrm T$, $p=\mathrm F$.
2. **Check the hypothesis in that row.** $p\to q=\mathrm F\to\mathrm T=\mathrm T$.
3. **Result.** $\mathrm T\to\mathrm F=\mathrm F$ in row $p=\mathrm F,q=\mathrm T$: **not a tautology** (a conditional does not imply its converse).
:::

:::example Worked example 3 · Count the rows where two formulas differ
Compare $L=p\to(q\to r)$ and $R=(p\to q)\to r$.

| $p$ | $q$ | $r$ | $L$ | $p\to q$ | $R$ | differ? |
| --- | --- | --- | --- | --- | --- | --- |
| T | T | T | T | T | T | |
| T | T | F | **F** | T | **F** | |
| T | F | T | T | F | T | |
| T | F | F | T | F | T | |
| F | T | T | T | T | T | |
| F | T | F | T | T | **F** | ✔ |
| F | F | T | T | T | T | |
| F | F | F | T | T | **F** | ✔ |

$L$ is false only at (T, T, F). $R$ is false where $p\to q$ is true and $r$ is false. They differ in **2 rows**.
:::

:::example Worked example 4 · Prove modus tollens, then spot a contradiction
**(a)** $((p\to q)\wedge\neg q)\to\neg p$. Make the conclusion false: $p=\mathrm T$. Make the hypothesis true: $\neg q=\mathrm T$, so $q=\mathrm F$, and then $p\to q=\mathrm T\to\mathrm F=\mathrm F$. Clash: **tautology**.

**(b)** $(p\to q)\wedge(\neg p\to q)\wedge(p\to\neg q)\wedge(\neg p\to\neg q)$. The first two force $q=\mathrm T$ (whatever $p$ is). The last two force $\neg q=\mathrm T$. No row makes all four true: **contradiction**.
:::

### Practice

:::new B2.1
Is $(p\to q)\vee(q\to p)$ a tautology?
:::

:::ans B2.1
Yes. If $q=\mathrm T$, then $p\to q$ is true; if $q=\mathrm F$, then $q\to p$ is true.
:::

:::new B2.2
Is $(p\vee q)\to(p\wedge q)$ a tautology?
:::

:::ans B2.2
No: $p=\mathrm T$, $q=\mathrm F$ gives $\mathrm T\to\mathrm F$.
:::

:::new B2.3
In how many of the 8 rows do $p\wedge(q\to r)$ and $(p\wedge q)\to r$ differ?
:::

:::ans B2.3
4. When $p=\mathrm F$ the first is F and the second is T (4 rows). When $p=\mathrm T$ both reduce to $q\to r$.
:::

:::new B2.4
Show that $((p\to q)\wedge(q\to r))\to(p\to r)$ is a tautology.
:::

:::ans B2.4
For a false row we need $p=\mathrm T$, $r=\mathrm F$. Then $p\to q$ forces $q=\mathrm T$, and $q\to r=\mathrm T\to\mathrm F=\mathrm F$. Clash, so no false row.
:::

## B3 · Quantifiers, negation and exceptions {disc=General Aptitude | q=Test Q94–100 (all blank)}

**What slipped.** The test never reached this reading: all seven items are blank. Read this section untimed.

:::cue cues-3-5 | Every sheep in the pen wears a bell.
A **predicate** $P(x)$ is a statement about a variable $x$, such as "$x$ wears a bell". The **universal quantifier** $\forall x\,P(x)$ says that $P(x)$ is true for **every** $x$ in the domain.
:::

:::check
Domain: the sheep in one pen. Five wear bells and one does not. Is $\forall x\,\text{Bell}(x)$ true?
(a) yes (b) no
:::

:::ans Check
**(b)** One sheep breaks it.
:::

:::cue cues-3-6 | One sheep among many wears a bell.
The **existential quantifier** $\exists x\,P(x)$ says that $P(x)$ is true for **at least one** $x$ in the domain.
:::

:::check
Same pen: five bells, one without. Is $\exists x\,\neg\text{Bell}(x)$ true?
(a) yes (b) no
:::

:::ans Check
**(a)**
:::

:::cue cues-3-7 | All sheep have bells except one under a spotlight.
**Negation swaps the quantifier**: $\neg\forall x\,P(x)\equiv\exists x\,\neg P(x)$ and $\neg\exists x\,P(x)\equiv\forall x\,\neg P(x)$. To deny "all", show **one** exception.
:::

:::check
Negate "every sheep has a bell".
(a) no sheep has a bell (b) some sheep has no bell (c) every sheep has no bell
:::

:::ans Check
**(b)**
:::

### Rules used

:::theorem Restricted quantifiers
"All $A$ are $B$" is $\forall x\,(A(x)\to B(x))$. "Some $A$ is $B$" is $\exists x\,(A(x)\wedge B(x))$. "No $A$ is $B$" is $\forall x\,(A(x)\to\neg B(x))$.
:::

:::look Negate "all A are B"
$$\begin{aligned}\neg\forall x\,(A\to B)&\equiv\exists x\,\neg(A\to B)&&\text{swap the quantifier}\\&\equiv\exists x\,\neg(\neg A\vee B)&&p\to q\equiv\neg p\vee q\\&\equiv\exists x\,(A\wedge\neg B)&&\text{De Morgan}\end{aligned}$$
:::

:::theorem Order matters
$\exists y\,\forall x\,P(x,y)$ implies $\forall x\,\exists y\,P(x,y)$, but not the other way round. Also $\exists x\,(P\wedge Q)$ implies $\exists x\,P\wedge\exists x\,Q$, but not the other way round (the two witnesses can differ).
:::

### Worked examples

:::example Worked example 1 · Translate, then find the equivalent form
"Every student who submits is registered."

1. **Symbols.** $\forall x\,(S(x)\to R(x))$.
2. **Contrapositive inside.** $\forall x\,(\neg R(x)\to\neg S(x))$: "nobody who is not registered submits". Equivalent.
3. **Converse.** $\forall x\,(R(x)\to S(x))$: "every registered student submits". **Not** equivalent.
:::

:::example Worked example 2 · Negate a "some" statement
"Some library book is digital": $\exists x\,(B(x)\wedge D(x))$.

1. **Swap the quantifier.** $\forall x\,\neg(B\wedge D)$.
2. **De Morgan, then rewrite.** $\forall x\,(\neg B\vee\neg D)\equiv\forall x\,(B\to\neg D)$.
3. **Words.** "No library book is digital."
:::

:::example Worked example 3 · Deny "all" with one counterexample
Domain: positive integers. "Every multiple of 6 is a multiple of 4": $\forall x\,(6\mid x\to4\mid x)$.

1. **Negation.** $\exists x\,(6\mid x\wedge4\nmid x)$.
2. **Witness.** $x=6$: $6\mid6$ and $4\nmid6$. The negation is true, so the original is false.
:::

:::example Worked example 4 · The order of $\forall$ and $\exists$
![Four children each hold their own balloon; next to them, four children stand under one umbrella.](cues/cues-3-8.jpg){side}
Domain: real numbers. $\alpha$: $\forall x\,\exists y\,(x+y=0)$. $\beta$: $\exists y\,\forall x\,(x+y=0)$.

1. **$\alpha$.** For each $x$ choose $y=-x$: each $x$ gets **its own** $y$ (its own balloon). True.
2. **$\beta$.** One $y$ would have to work for $x=0$ and $x=1$, so $y=0$ and $y=-1$. False: no single umbrella covers everyone.
:::

:::example Worked example 5 · Chain the exceptions
Premises: no bird is a lion ($B\to\neg L$); everything that is not a lion is docile ($\neg L\to D$); no mammal is docile ($M\to\neg D$).

1. **Chain the first two.** $B\to\neg L\to D$, so $B\to D$.
2. **Contrapositive of the third.** $M\to\neg D\equiv D\to\neg M$.
3. **Chain again.** $B\to D\to\neg M$: "no bird is a mammal".
:::

### Practice

:::new B3.1
Write "Every intern has a badge" in symbols. Negate it, in symbols and in words.
:::

:::ans B3.1
$\forall x\,(I(x)\to B(x))$. Negation $\exists x\,(I(x)\wedge\neg B(x))$: "some intern has no badge".
:::

:::new B3.2
Domain: positive integers. Give the truth value of $\exists x\,(\text{even}(x)\wedge\text{odd}(x))$ and of $\exists x\,\text{even}(x)\wedge\exists x\,\text{odd}(x)$.
:::

:::ans B3.2
False; true. Different witnesses are allowed only in the second.
:::

:::new B3.3
Domain: real numbers. Decide $\forall x\,\exists y\,(y>x)$ and $\exists y\,\forall x\,(y>x)$.
:::

:::ans B3.3
True (take $y=x+1$); false (no largest real).
:::

:::new B3.4
Every coder drinks tea. No tea drinker is sleepy. Which follows? (a) every coder is sleepy (b) no coder is sleepy (c) some sleepy person codes (d) none of these
:::

:::ans B3.4
**(b)** $C\to T$ and $T\to\neg S$ give $C\to\neg S$.
:::

## B4 · Counting every case {disc=Probability & Statistics | q=Test Q41–44, Q82–85}

**What slipped.** Every wrong answer here missed one case: "exactly 2" instead of "at least 2", or a forbidden pair that was not subtracted. Count the cases out loud.

:::cue cues-4-1 | A spinning coin above two trays.
A **Bernoulli trial** has two outcomes, success with probability $p$ and failure with $q=1-p$. In $n$ independent trials the number of successes $X$ has the **binomial** law $P(X=k)=\binom nk p^kq^{n-k}$.
:::

:::check
Three independent trials with $p=\tfrac12$. What is $P(X=3)$?
(a) $\tfrac18$ (b) $\tfrac38$ (c) $\tfrac12$
:::

:::ans Check
**(a)** $\binom33(\tfrac12)^3$.
:::

:::cue cues-4-3 | Two people who refuse to sit together, crossed out.
A **forbidden pair** count: count all groups, then subtract the groups that contain both members of the pair.
:::

:::check
Choose 2 from 4 people; A and B refuse to serve together. How many pairs?
(a) 6 (b) 5 (c) 4
:::

:::ans Check
**(b)** $\binom42-1$.
:::

:::cue cues-4-4 | A chain with one broken link has fallen.
A **series system** works only if every part works: $P=p_1p_2\cdots p_n$ for independent parts.
:::

:::check
Two independent parts in series each work with probability 0.9. The system works with probability
(a) 0.81 (b) 0.9 (c) 0.99
:::

:::ans Check
**(a)**
:::

:::cue cues-4-5 | Two bridges side by side; one is broken and one carries a walker.
A **parallel stage** fails only if every unit fails: $P(\text{works})=1-q_1q_2\cdots q_m$.
:::

:::check
Two independent units in parallel each fail with probability 0.1. The stage works with probability
(a) 0.9 (b) 0.99 (c) 0.81
:::

:::ans Check
**(b)**
:::

### Rules used

:::theorem Binomial law and "at least"
$P(X=k)=\binom nk p^kq^{n-k}$. "At least $k$" $=\sum_{j\ge k}P(X=j)=1-\sum_{j<k}P(X=j)$. Write every case before you add.
:::

:::look Where $\binom nk$ comes from
$$\begin{aligned}P(\text{one fixed order with }k\text{ successes})&=p^kq^{n-k}&&\text{independence}\\\#\{\text{orders}\}&=\binom nk&&\text{choose the success places}\\P(X=k)&=\binom nk p^kq^{n-k}&&\text{add disjoint orders}\end{aligned}$$
:::

### Worked examples

:::example Worked example 1 · "At least 2" means 2 or 3
![Eight rows of three coins; the four rows with at least two heads are framed.](diagrams/coin-rows.pdf){side}
Three independent trials, $p=0.4$. Find $P(X\ge2)$.

1. **List the cases.** $X=2$ and $X=3$.
2. **$X=2$.** $\binom32(0.4)^2(0.6)=3(0.16)(0.6)=0.288$.
3. **$X=3$.** $(0.4)^3=0.064$.
4. **Add.** $0.352$. Stopping at "exactly 2" would give 0.288: the slip of the test.
:::

:::example Worked example 2 · A ratio of two binomial terms
$n=5$, $p=\tfrac14$. Find $P(X=3)/P(X=2)$.

$$\frac{P(X=3)}{P(X=2)}=\frac{\binom53}{\binom52}\cdot\frac pq=\frac{10}{10}\cdot\frac{1/4}{3/4}=\frac13.$$
The powers cancel except one $p$ on top and one $q$ below.
:::

:::example Worked example 3 · Subtract the forbidden pair
![Six people wait by a five-seat bench; two holding hands are crossed out.](teach/teach-F-2.jpg){side}
Choose 3 of 7 people. A and B refuse to serve together.

1. **All groups.** $\binom73=35$.
2. **Bad groups.** Contain A and B plus one of the other 5: $5$.
3. **Answer.** $35-5=30$.
:::

:::example Worked example 4 · Stages in parallel, stages in series
![Three stages in a row; each stage has two units side by side.](diagrams/series-parallel.pdf){side}
Three stages in series. Each stage has two units in parallel; each unit fails with probability $0.1$, independently.

1. **One stage.** Fails only if both units fail: $0.1^2=0.01$. Works: $0.99$.
2. **Series.** All three stages must work: $0.99^3\approx0.970$.
:::

### Practice

:::new B4.1
Four tosses of a fair coin. Find $P(\text{at least 3 heads})$.
:::

:::ans B4.1
$\dfrac{\binom43+\binom44}{16}=\dfrac5{16}$.
:::

:::new B4.2
A committee of 2 men and 2 women is chosen from 5 men and 4 women. Two particular men refuse to serve together. How many committees?
:::

:::ans B4.2
Men: $\binom52-1=9$. Women: $\binom42=6$. Total $54$.
:::

:::new B4.3
$P(A)=0.8$ and $P(B)=0.5$; the events need not be independent. Find the largest and the smallest possible $P(A\cap B)$.
:::

:::ans B4.3
Largest $\min(0.8,0.5)=0.5$ (when $B\subseteq A$). Smallest $0.8+0.5-1=0.3$ (when $A\cup B$ is everything).
:::

:::new B4.4
Two fair coins. $A$: first is heads. $B$: second is heads. $C$: both coins agree. Are $A,B,C$ pairwise independent? Mutually independent?
:::

:::ans B4.4
Each pair: $P=\tfrac14=\tfrac12\cdot\tfrac12$, so pairwise yes. $P(A\cap B\cap C)=P(HH)=\tfrac14\ne\tfrac18$: not mutually independent.
:::

## B5 · Nearest neighbours and ties {disc=DBMS & Warehousing | q=Test Q50–53}

**What slipped.** Both answered items were wrong and two were blank. The fix is mechanical: **list the distances in sorted order before you vote**.

:::cue cues-4-6 | A star with a dashed ring around its three nearest shapes.
The **$k$-nearest-neighbour** rule gives a query point the majority class of the $k$ training points closest to it.
:::

:::check
The 3 nearest points to a query are a circle, a square and a circle. Which class does 3-NN give?
(a) circle (b) square (c) a tie
:::

:::ans Check
**(a)** 2 to 1.
:::

### Rules used

:::theorem Method
1. Compute every **squared** distance (no roots needed to sort). 2. Sort. 3. Take the first $k$. 4. Vote. 5. If the $k$-th and $(k+1)$-th distances are equal, the set of $k$ nearest is **not fixed**: the answer depends on tie-breaking.
:::

:::theorem Three distances
For $\mathbf d=\mathbf x-\mathbf y$: $L_1=\sum|d_i|$, $L_2=\sqrt{\sum d_i^2}$, $L_\infty=\max|d_i|$. Always $L_\infty\le L_2\le L_1$.
:::

### Worked examples

:::example Worked example 1 · Sort, then vote for each $k$
![Query star at (2,2) with circles and squares at the listed points and dashed rings at squared distances 1, 2 and 4.](diagrams/knn-rings.pdf){side}
Query $(2,2)$. Circles: $A(2,3)$, $C(1,1)$, $F(0,0)$. Squares: $B(3,2)$, $D(4,2)$, $E(2,0)$.

| Point | $A$○ | $B$□ | $C$○ | $D$□ | $E$□ | $F$○ |
| --- | --- | --- | --- | --- | --- | --- |
| $d^2$ | 1 | 1 | 2 | 4 | 4 | 8 |

**$k=1$.** $A$ and $B$ tie at $d^2=1$ with different classes: a tie-break decides.
**$k=3$.** $A,B,C$: circles 2–1.
**$k=5$.** $A,B,C,D,E$: squares 3–2.
:::

:::example Worked example 2 · What changes when $k$ grows
![Three dashed rings of growing size around a star in a field of circles and squares.](teach/teach-E-3.jpg){side}
Use the table of Worked example 1. Going from $k=3$ to $k=5$ adds $D$ and $E$, both squares, and the answer flips from circle to square. A larger $k$ looks further out, so **distant points can outvote near ones**.
:::

:::example Worked example 3 · Three norms of one difference
$\mathbf x-\mathbf y=(3,-1,2,-4)$.

$L_1=3+1+2+4=10$. $L_2=\sqrt{9+1+4+16}=\sqrt{30}\approx5.48$. $L_\infty=4$.
:::

:::example Worked example 4 · An odd $k$ can still tie
With **three** classes and $k=3$, the three nearest can be one of each class: a 1–1–1 tie. An odd $k$ prevents ties only with two classes **and** no distance tie at the boundary.
:::

### Practice

:::new B5.1
Query $(0,0)$. Squares $(0,1)$, $(2,0)$, $(3,0)$. Circles $(1,1)$, $(-1,-1)$, $(0,-2)$. Classify with $k=1$, $3$, $5$.
:::

:::ans B5.1
Sorted $d^2$: □1; ○2, ○2; □4, ○4; □9. $k=1$: square. $k=3$: circle (2–1). $k=5$: circle (3–2).
:::

:::new B5.2
Find $L_1$, $L_2$ and $L_\infty$ of $(2,-2,1)$.
:::

:::ans B5.2
$5$, $3$, $2$.
:::

:::new B5.3
Around a query: one square at distance 1; two circles and one square at distance 2; one square at distance 3. For which $k\in\{1,3,4,5\}$ is the vote decided with no tie-break?
:::

:::ans B5.3
$k=1$ (square) and $k=5$ (square 3–2). At $k=3$ two of the three points at distance 2 must be chosen; at $k=4$ the vote is 2–2.
:::

:::new B5.4
Give a 3-class example where 3-NN ties.
:::

:::ans B5.4
The three nearest points are one circle, one square and one triangle: 1–1–1.
:::

## B6 · Entropy and information gain, faster {disc=Machine Learning | q=Test Q55–59}

**What slipped.** Two answered items were right, five were blank. You know the method; it is slow. Learn a few values by heart and use symmetry.

:::cue cues-4-7 | One jar of a single colour, one jar evenly mixed.
The **entropy** of a node with class shares $p$ and $1-p$ is $H(p)=-p\log_2p-(1-p)\log_2(1-p)$ bits. A pure node has $H=0$; a 50–50 node has $H=1$.
:::

:::check
A node holds 6 positives and 6 negatives. $H=$
(a) 0 (b) 0.5 (c) 1
:::

:::ans Check
**(c)**
:::

:::cue cues-4-8 | A mixed jar pours through a sieve into two purer jars.
The **information gain** of a split is the parent entropy minus the weighted average entropy of the children: $\text{Gain}=H(\text{parent})-\sum_i\frac{n_i}{n}H(\text{child}_i)$.
:::

:::check
A split sends a 50–50 parent into two pure children. Gain $=$
(a) 0 (b) 1 (c) 0.5
:::

:::ans Check
**(b)**
:::

### Values to know

| $p$ | $0$ | $\tfrac18$ | $\tfrac15$ | $\tfrac14$ | $\tfrac13$ | $\tfrac38$ | $\tfrac25$ | $\tfrac12$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $H(p)$ | 0 | 0.544 | 0.722 | 0.811 | 0.918 | 0.954 | 0.971 | 1 |

![The curve H(p) from 0 at p = 0 up to 1 at p = 1/2 and back to 0 at p = 1, with the table values marked.](diagrams/entropy-curve.pdf){w=0.62}

:::theorem Symmetry
$H(p)=H(1-p)$: a (3, 9) node and a (9, 3) node have the same entropy.
:::

### Worked examples

:::example Worked example 1 · Rank four nodes without a calculator
Nodes (positives, negatives): $(0,8)$, $(2,6)$, $(6,2)$, $(3,5)$.

Shares $0$, $\tfrac14$, $\tfrac34$, $\tfrac38$. From the table: $0<0.811=0.811<0.954$. So $(0,8)<(2,6)=(6,2)<(3,5)$.
:::

:::example Worked example 2 · Conditional entropy
$X=0$ with probability 0.4, and then $Y$ is 50–50. $X=1$ with probability 0.6, and then $Y$ is fixed.

$H(Y\mid X)=0.4(1)+0.6(0)=0.4$ bits.
:::

:::example Worked example 3 · Compare two splits
![A mixed jar pours into two purer jars.](teach/teach-E-4.jpg){side}
Parent (8+, 8−): $H=1$.

**Split A.** (6+, 2−) and (2+, 6−), 8 items each: $1-\tfrac12(0.811)-\tfrac12(0.811)=0.189$.

**Split B.** (4+, 0−), 4 items, and (4+, 8−), 12 items: $1-\tfrac4{16}(0)-\tfrac{12}{16}(0.918)=1-0.689=0.311$.

Split B is better by about 0.12: one pure child is worth a lot.
:::

:::example Worked example 4 · The two extremes
**Perfect split** (every child pure): Gain $=H(\text{parent})$. **Useless split** (every child has the parent's class shares): Gain $=0$. Every real split lies between.
:::

### Practice

:::new B6.1
Order by entropy: $(5,5)$, $(1,3)$, $(0,6)$, $(3,1)$.
:::

:::ans B6.1
$(0,6)<(1,3)=(3,1)<(5,5)$: $0<0.811<1$.
:::

:::new B6.2
Parent (6+, 6−). Children (6+, 2−) and (0+, 4−). Find the gain.
:::

:::ans B6.2
$1-\tfrac8{12}(0.811)-0=1-0.541=0.459$.
:::

:::new B6.3
Parent (4+, 4−) splits into two children of (2+, 2−). Gain?
:::

:::ans B6.3
$0$: both children keep the parent's shares.
:::

:::new B6.4
Find $H(Y)$ when $P(Y=1)=\tfrac18$, without the table.
:::

:::ans B6.4
$\tfrac18\cdot3+\tfrac78\log_2\tfrac87\approx0.375+0.169=0.544$.
:::

## B7 · Heuristics and search traces {disc=Artificial Intelligence | q=Test Q22, 24–27, 75–80}

**What slipped.** Half of the answered items were right. The traces slipped on two points: **when** the goal test is done, and the **reached-state** check. Seven items were blank.

:::cue cues-4-9 | A short direct path and a longer bent path between the same stones.
A heuristic is **consistent** when $h(n)\le c(n,n')+h(n')$ for every action $n\to n'$ (a triangle inequality). A consistent heuristic is admissible.
:::

:::check
$h(S)=6$, the action $S\to A$ costs 2, $h(A)=3$. Is $h$ consistent on this action?
(a) yes (b) no
:::

:::ans Check
**(b)** $6>2+3$.
:::

### Rules used

:::theorem Building admissible heuristics
If $h_1,h_2\le h^*$ then $\max(h_1,h_2)$, $\min(h_1,h_2)$ and every weighted average $\theta h_1+(1-\theta)h_2$ ($0\le\theta\le1$) are $\le h^*$. A **sum** $h_1+h_2$ need not be. If $h_2\ge h_1$ (both admissible), A* with $h_2$ never expands more nodes than with $h_1$ (dominance).
:::

:::theorem Goal test: early or late
Testing at **generation** (early) is safe for breadth-first search with equal costs. For uniform-cost search and A*, test at **selection** (late); an early test can return a costlier route.
:::

### Worked examples

:::example Worked example 1 · Which combinations stay admissible?
At some state $h^*=7$, $h_1=4$, $h_2=6$.

$\max=6\le7$ ✓. Average $5$ ✓. $0.3h_1+0.7h_2=5.4$ ✓. Sum $10>7$ ✗. $1.5\max=9$ ✗.
:::

:::example Worked example 2 · Early versus late goal test
![S to A costs 2, S to B costs 3, A to C costs 3, C to G costs 2, B to G costs 6.](diagrams/ucs-early-late.pdf){side}
Uniform-cost search on $S\to A$ (2), $S\to B$ (3), $A\to C$ (3), $C\to G$ (2), $B\to G$ (6).

1. **Expand $S$**: $A{:}2$, $B{:}3$. **Expand $A$**: $C{:}5$. **Expand $B$**: generates $G{:}9$.
2. **Early test** returns $G$ at cost **9** here.
3. **Late test** keeps going: expand $C{:}5$, which lowers $G$ to $7$; then select $G{:}7$. Cost **7**, the true optimum.
:::

:::example Worked example 3 · The reached-state check in breadth-first search
![S has children A and B; A has children C and D; B has children C and E.](diagrams/bfs-reached.pdf){side}
$S\to A,B$; $A\to C,D$; $B\to C,E$. Keep a set of **reached** states.

After $S$: $[A,B]$. After $A$: $[B,C,D]$. After $B$: $C$ is already reached, so only $E$ is added: $[C,D,E]$.
:::

:::example Worked example 4 · Consistency on every edge
Edges $S\to A$ (1), $A\to G$ (4), $S\to G$ (6). $h(S)=5$, $h(A)=4$, $h(G)=0$.

$S\to A$: $5\le1+4$ ✓. $A\to G$: $4\le4+0$ ✓. $S\to G$: $5\le6+0$ ✓. Consistent, so also admissible ($h^*(S)=5$, $h^*(A)=4$).
:::

### Practice

:::new B7.1
$h_1$ and $h_2$ are admissible. Which are admissible? (a) $\min(h_1,h_2)$ (b) $\tfrac12(h_1+h_2)$ (c) $h_1+h_2$ (d) $\max(h_1,h_2)$
:::

:::ans B7.1
(a), (b) and (d).
:::

:::new B7.2
The action $P\to Q$ costs 3. $h(P)=7$, $h(Q)=3$. Is $h$ consistent on this action?
:::

:::ans B7.2
No: $7>3+3$.
:::

:::new B7.3
Uniform-cost search on $S\to A$ (1), $S\to B$ (4), $A\to G$ (6), $B\to G$ (1). What cost does it return with an early goal test, and with a late one?
:::

:::ans B7.3
Early: expanding $A$ generates $G{:}7$, returned: **7**. Late: $B{:}4$ is selected before $G{:}7$ and lowers $G$ to 5: **5**.
:::

:::new B7.4
Breadth-first search with a reached set on $S\to A,B$; $A\to B,C$; $B\to D$; $C\to D$. Give the queue after expanding $S$, $A$ and $B$.
:::

:::ans B7.4
$[A,B]$; $[B,C]$ ($B$ already reached); $[C,D]$.
:::

## B8 · Short repairs {disc=Mixed | q=One or two test items each}

Each card gives the rule, one worked example and two practice items.

:::theorem 1.1 · Even, odd and monotone (missed Q3, Q4)
$f$ is **even** if $f(-x)=f(x)$, **odd** if $f(-x)=-f(x)$. An odd $f$ has $f(0)=0$. Odd × odd = even; odd ∘ odd = odd. If $f<0$ and $f$ rises on an interval, then $|f|=-f$ falls there.
:::

:::example Worked example · Even and strictly decreasing on $(0,\infty)$
$\frac1{x^2}$: even, falls on $(0,\infty)$ ✓. $-\frac1{x^2}$: even, but rises toward 0 ✗. $x^3$: odd ✗. $1-x^{2/3}$: even, and $x^{2/3}$ grows, so it falls ✓.
:::

:::new B8.1
Is $e^{-x^2}$ even? Is it strictly decreasing on $(0,\infty)$?
:::

:::ans B8.1
Yes and yes ($-x^2$ falls for $x>0$).
:::

:::new B8.2
$f$ and $g$ are nonzero odd functions. Is $fg$ even or odd? Is $f\circ g$?
:::

:::ans B8.2
$fg$ is even; $f\circ g$ is odd.
:::

:::theorem 1.2 · Angle from a dot product (missed Q7, Q9)
$\cos\theta=\dfrac{\mathbf v\cdot\mathbf w}{\|\mathbf v\|\|\mathbf w\|}$. Parallel, same direction: $\cos\theta=1$. Opposite: $-1$. Perpendicular: $0$.
:::

:::example Worked example · Opposite, not just parallel
$\mathbf v=(2,-1)$, $\mathbf w=(-4,k)$. Parallel needs $\mathbf w=c\mathbf v$: $c=-2$, so $k=2$. Then $c<0$: the vectors point opposite ways, $\cos\theta=-1$.
:::

:::new B8.3
Find the angle between $(1,2,2)$ and $(2,1,-2)$.
:::

:::ans B8.3
Dot product $2+2-4=0$: $90^\circ$.
:::

:::new B8.4
Find the angle between $(1,1,0)$ and $(1,0,1)$.
:::

:::ans B8.4
$\cos\theta=\frac1{\sqrt2\sqrt2}=\frac12$: $60^\circ$.
:::

:::theorem 1.3 · Running sums of squares (missed Q11, Q13, Q14)
About a fixed centre $c$, keep the **sum** $S_n=\sum(x_i-c)^2=nq_n$. A new point adds $(x_{n+1}-c)^2$. The ML variance $\frac1N\sum(x_i-\bar x)^2$ is biased: its mean is $\frac{N-1}N\sigma^2$.
:::

:::example Worked example · Add one point
Five points have average squared deviation 4 about $c=10$. A sixth point is 13. $S_5=20$; $S_6=20+9=29$; $q_6=29/6\approx4.83$.
:::

:::new B8.5
Nine points have average squared deviation 2 about $c=5$. A tenth point is 1. Find the new average.
:::

:::ans B8.5
$(18+16)/10=3.4$.
:::

:::new B8.6
Group A: 10 values, mean 20. Group B: 30 values, mean 24. Find the combined mean.
:::

:::ans B8.6
$(200+720)/40=23$.
:::

:::theorem 1.4 · Bayes with a transfer (missed Q15, Q17, Q18)
Split on what was **moved**, then on what was **drawn**. The two branches are the "boxes" of a Bayes table.
:::

:::example Worked example · Transfer, then draw
Urn A: 2 red, 3 blue. Urn B: 3 red, 2 blue. One ball moves from A to B; then a ball is drawn from B and is red.

Moved red ($\tfrac25$): B has 4R, 2B, $P(\text{red})=\tfrac23$; joint $\tfrac4{15}$. Moved blue ($\tfrac35$): B has 3R, 3B, $\tfrac12$; joint $\tfrac3{10}$. $P(\text{moved red}\mid\text{red})=\dfrac{8/30}{8/30+9/30}=\tfrac8{17}$.
:::

:::new B8.7
Urn A: 1 red, 1 blue. Urn B: 1 red, 2 blue. One ball moves from A to B; a red ball is then drawn from B. Find $P(\text{moved red}\mid\text{red})$.
:::

:::ans B8.7
$\dfrac{\frac12\cdot\frac12}{\frac12\cdot\frac12+\frac12\cdot\frac14}=\tfrac23$.
:::

:::new B8.8
2% of chips are faulty. A test flags 90% of faulty chips and 10% of sound ones. Find $P(\text{faulty}\mid\text{flag})$.
:::

:::ans B8.8
$0.018/(0.018+0.098)\approx0.155$.
:::

:::theorem 2.2 · One scale per chain (missed Q30, Q31)
In a chain of rising intensity, every word measures **the same quality**. A chain that moves from fear to anger is not one scale.
:::

:::new B8.9
Which chain is not one scale? (a) cool → cold → freezing (b) warm → hot → scorching (c) damp → wet → drenched (d) tired → sleepy → hungry
:::

:::ans B8.9
**(d)**
:::

:::new B8.10
Kind : Cruel :: Ancient : ?  (a) Old (b) Modern (c) Antique (d) Agent
:::

:::ans B8.10
**(b)** Antonyms.
:::

:::theorem 2.3 · Divisibility screens (missed Q33, Q35)
By 3 or 9: digit sum. By 2: last digit even. By 4: last two digits. By 8: last three digits. By 11: alternating digit sum divisible by 11. Screen digit **sets** first, then arrange, and drop leading zeros.
:::

:::example Worked example · Divisible by 6, distinct digits from {0, 1, 2, 3}
Three-digit numbers. Need digit sum $\equiv0\pmod3$ and an even last digit. Sets: $\{0,1,2\}$ (sum 3) and $\{1,2,3\}$ (sum 6). From $\{0,1,2\}$: 120, 210, 102. From $\{1,2,3\}$: 132, 312. Total **5**.
:::

:::new B8.11
How many 4-digit numbers that use each of 1, 2, 3, 4 once are divisible by 4?
:::

:::ans B8.11
Last two digits 12, 24 or 32; the other two digits go in front in 2 ways: $3\times2=6$.
:::

:::new B8.12
The number $5x6$ is divisible by 9. Find the digit $x$.
:::

:::ans B8.12
$11+x$ divisible by 9: $x=7$.
:::

:::theorem 4.1 · Geometric series (missed Q62, Q63)
$\sum_{n\ge0}ar^n=\dfrac a{1-r}$ only when $|r|<1$. For a bouncing ball, every rebound is travelled twice.
:::

:::example Worked example · Ratio condition and a bouncing ball
$\sum_{n\ge0}\big(\tfrac{x+1}3\big)^n$ needs $|x+1|<3$, so $-4<x<2$; sum $\dfrac1{1-(x+1)/3}=\dfrac3{2-x}$.
A ball falls 10 m and rebounds to $\tfrac35$ of each height: $10+2\cdot\dfrac{6}{1-3/5}=10+30=40$ m.
:::

:::new B8.13
For which $x$ does $\sum_{n\ge0}(2x)^n$ converge, and to what?
:::

:::ans B8.13
$|x|<\tfrac12$; $\dfrac1{1-2x}$.
:::

:::new B8.14
A ball falls 9 m and rebounds to $\tfrac13$ of each height. Total distance?
:::

:::ans B8.14
$9+2\cdot\dfrac3{1-1/3}=9+9=18$ m.
:::

:::theorem 5.2 · Variance of a sum (missed Q89)
$\operatorname{var}(X+Y)=\operatorname{var}X+\operatorname{var}Y+2\operatorname{cov}(X,Y)$. For indicators: $\operatorname{var}(1_A)=p(1-p)$, $\operatorname{cov}(1_A,1_B)=P(A\cap B)-P(A)P(B)$.
:::

:::new B8.15
$P(A)=0.5$, $P(B)=0.4$, $P(A\cap B)=0.3$. Find $\operatorname{var}(1_A+1_B)$.
:::

:::ans B8.15
$0.25+0.24+2(0.3-0.2)=0.69$.
:::

:::new B8.16
$\operatorname{var}X=4$, $\operatorname{var}Y=9$, $\operatorname{cov}(X,Y)=-2$. Find $\operatorname{var}(X-Y)$.
:::

:::ans B8.16
$4+9-2(-2)=17$.
:::

:::theorem 5.3 · Averages of a convex cost; missing values (missed Q92, Q93)
For a convex $C$, the average of $C(x_i)$ is at least $C(\bar x)$. A known mean gives the sum of the missing values; a known spread gives their squares.
:::

:::new B8.17
Data 1 and 3 with equal counts. $C(x)=x^2+1$. Compare $C(\bar x)$ with the average of $C$.
:::

:::ans B8.17
$C(2)=5$; average $(2+10)/2=6\ge5$.
:::

:::new B8.18
Five values have mean 10. Three are 8, 9 and 13. The other two differ by 4. Find them.
:::

:::ans B8.18
They add to $50-30=20$ and differ by 4: 8 and 12.
:::

:::theorem Pacing · the last 15 questions were never seen
Allow **1.5 minutes** a question. If you cannot start one within **30 seconds**, mark it and move on. Make a second pass for the marked ones. A blank costs as much as a wrong answer that you never had time to try.
:::
