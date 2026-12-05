# 4.1 Geometric series and interleaved streams

> **Discipline:** Calculus & Optimization · **Source:** GATE DA 2024 Q.4

## Exam Question & Solution

Find the sum of the infinite series $2 + \frac12 + \frac13 + \frac14 + \frac18 + \frac19 + \frac{1}{16} + \frac{1}{27} + \cdots$.

- (A) $11/3$
- (B) $7/2$
- (C) $13/4$
- (D) $9/2$

**Worked solution.** Notice how two different families of fractions got shuffled together in line after the starting number $2$:

- Pull out the powers of $\frac12$: $\frac12 + \frac14 + \frac18 + \frac{1}{16} + \cdots$. This has first term $a=\frac12$ and ratio $r=\frac12$, so $\frac{a}{1-r} = \frac{1/2}{1 - 1/2} = 1$.
- Pull out the powers of $\frac13$: $\frac13 + \frac19 + \frac{1}{27} + \cdots$. This has first term $a=\frac13$ and ratio $r=\frac13$, so $\frac{a}{1-r} = \frac{1/3}{1 - 1/3} = \frac12$.
- Remember the standalone $2$ waiting at the front!

![Ribbon diagram decomposing 2 plus two geometric streams totaling 7/2](review_sources/diagrams/sol_4_1_interleave.svg)

Add all three pieces together: $2 + 1 + \frac12 =$ **7/2 (Option B)**.

## Similar GATE-Style Question

Evaluate the infinite sum $1 + \frac13 + \frac14 + \frac19 + \frac{1}{16} + \frac{1}{27} + \frac{1}{64} + \cdots$.

- (A) $11/6$
- (B) $7/6$
- (C) $5/3$
- (D) $13/6$

**Answer check:** (A) $11/6$ ($1 + \frac{1/3}{2/3} + \frac{1/4}{3/4} = 1 + \frac12 + \frac13 = \frac{11}{6}$).

## Concept Review

For infinite sums, a geometric series $\sum_{j=0}^\infty a r^j$ converges whenever $|r| < 1$ with sum $\frac{a}{1-r}$ (where $a$ is the first term and $r$ is the common ratio). When two convergent streams are interleaved, the Sum Law for limits guarantees the total equals the sum of the separate stream limits—just watch carefully for any standalone leading constant!

## Practice Review

### Q1
**Prompt.** Find the sum of $1 + \frac13 + \frac19 + \frac{1}{27} + \cdots$, and then find the sum of the tail starting at $\frac19$.

**Solution.** Both use ratio $r = \frac13$ (each step multiplies by $\frac13$). Starting at $a = 1$ gives $\frac{1}{1 - 1/3} = \frac{1}{2/3} = \frac32$. Starting later at $a = \frac19$ (leaving out $1 + \frac13 = \frac43$) gives $\frac{1/9}{2/3} = \frac16$ (check: $\frac32 - \frac43 = \frac16$).

**Try independently:**
- **1.1** Evaluate $\frac14 + \frac{1}{16} + \frac{1}{64} + \cdots$. || $\frac{1/4}{3/4} = \frac13$.

### Q2
**Prompt.** Compute the first four partial sums of $4 - 2 + 1 - \frac12 + \cdots$ and find its infinite sum.

**Solution.** Add one term at a time for partial sums: $S_1 = 4$; $S_2 = 4 - 2 = 2$; $S_3 = 2 + 1 = 3$; $S_4 = 3 - \frac12 = \frac52$. Notice the signs flip every step, so each term multiplies the previous one by $r = -\frac12$ (with $|r| = \frac12 < 1$). Plugging $a=4, r=-\frac12$ into $\frac{a}{1-r}$ gives $\frac{4}{1 - (-1/2)} = \frac{4}{3/2} = \frac83$.

**Try independently:**
- **2.1** Find the infinite sum of $6 - 2 + \frac23 - \frac29 + \cdots$. || $\frac{6}{1 + 1/3} = \frac{9}{2}$.

### Q3
**Prompt.** Express the repeating decimal $0.171717\ldots$ as a reduced fraction using geometric series.

**Solution.** Break $0.171717\ldots$ into two-digit blocks: $\frac{17}{100} + \frac{17}{10{,}000} + \frac{17}{1{,}000{,}000} + \cdots$. That is a geometric series starting at $a = \frac{17}{100}$ where each block shrinks by $r = \frac{1}{100}$. Its sum is $\frac{17/100}{1 - 1/100} = \frac{17/100}{99/100} = \frac{17}{99}$ (and $17, 99$ share no factor, so it is reduced).

**Try independently:**
- **3.1** Express $0.272727\ldots$ as a reduced fraction. || $27/99 = 3/11$.

### Q4
**Prompt.** A series begins with $3$ followed by two merged streams: $\frac15, \frac{1}{25}, \frac{1}{125}, \ldots$ and $\frac12, \frac14, \frac18, \ldots$. Find the total sum and explain the role of the leading $3$.

**Solution.** The leading $3$ is an extra constant sitting in front—it does *not* belong to either geometric pattern, so we add it once at the end. Meanwhile the fifths sum to $\frac{1/5}{1 - 1/5} = \frac14$, and the halves sum to $\frac{1/2}{1 - 1/2} = 1$. Total sum $= 3 + \frac14 + 1 = \frac{17}{4}$.

**Try independently:**
- **4.1** Find the sum of $5 + \frac13 + \frac15 + \frac19 + \frac{1}{25} + \frac{1}{27} + \frac{1}{125} + \cdots$. || $5 + \frac12 + \frac14 = \frac{23}{4}$.

---

# 4.2 Implication, vacuous truth, and tautologies

> **Discipline:** General Aptitude · **Source:** GATE DA 2024 Q.29

## Exam Question & Solution

Let $x$ and $y$ be two propositions. Which of the following statements **is a tautology / are tautologies**?

- (A) $(\neg x \land y) \implies (y \implies x)$
- (B) $(x \land \neg y) \implies (\neg x \implies y)$
- (C) $(\neg x \land y) \implies (\neg x \implies y)$
- (D) $(x \land \neg y) \implies (y \implies x)$

**Worked solution.** Remember the golden rule of $A \implies B$: an implication is *only* a liar when its left side ($A$) is True and its right side ($B$) is False! Whenever $A$ is False, $A \implies B$ is automatically True (*vacuous truth*). So for each option, check the *single* row where its left side is True:

- *(A)* Left side $\neg x \land y$ is True only when $x=F, y=T$. On that row, the right side $y \implies x$ becomes $T \implies F$, which is False! So (A) fails on $(F,T)$—not a tautology.
- *(B)* Left side $x \land \neg y$ is True only when $x=T, y=F$. On that row, $\neg x$ is False, so $\neg x \implies y$ is $F \implies F =$ True! No failing row exists $\implies$ Tautology!
- *(C)* Left side $\neg x \land y$ is True only when $x=F, y=T$. On that row, $\neg x \implies y$ is $T \implies T =$ True! Tautology!
- *(D)* Left side $x \land \neg y$ is True only when $x=T, y=F$. On that row, $y \implies x$ is $F \implies T =$ True! Tautology!

Therefore **(B), (C), and (D)** are all tautologies.

## Similar GATE-Style Question

Let $p$ and $q$ be propositions. Which of the following is NOT a tautology?

- (A) $(p \land q) \implies (p \lor q)$
- (B) $(p \land \neg q) \implies (q \implies p)$
- (C) $(\neg p \land \neg q) \implies (p \implies q)$
- (D) $(\neg p \land q) \implies (p \land q)$

**Answer check:** (D) (at $p=F, q=T$, hypothesis is $T$ while conclusion $p\land q$ is $F$).

## Concept Review

For propositional statements:

In $p \implies q$, $p$ is the hypothesis and $q$ is the conclusion. The **conditional** is false *in only one case*: when the hypothesis $p$ is true ($T$) and the conclusion $q$ is false ($F$). In all other three rows—including *vacuous truth* when $p=F$—the conditional evaluates to $T$ (logically equivalent to $\neg p \lor q$). Think of a rule: *"If you are under 18 ($p$), you must carry an ID ($q$)."* The rule is broken *only* by someone under 18 with no ID ($T \implies F$). Anyone 18 or older ($p=F$) satisfies the rule automatically whether or not they carry an ID!

A **tautology** is true under every truth assignment (never fails), whereas a *contingency* is true on some assignments and false on others.

A **contradiction** is false under every truth assignment (never holds).

*Fast counterexample test for $A \implies B$:* Instead of guessing, ask: *"Can I choose truth values making $A$ true and $B$ false simultaneously?"* If yes, that single row refutes tautology. If assuming $A=T$ forces $B=T$, it is a tautology!

**Worked example 1 (Truth table of $(p \land q) \implies p$).** Whenever $p \land q$ is $T$, both $p=T$ and $q=T$, forcing the conclusion $p=T$. Every other row has $p\land q = F$, making the implication vacuously $T$. Hence $(p\land q)\implies p$ is a tautology.

![Truth table proving (p ^ q) => p is a tautology](review_sources/diagrams/ex_4_2_1.svg)

**Worked example 2 (Vacuous truth in nested implication).** Evaluate $(x \land \neg y) \implies (y \implies x)$. To make the outer hypothesis $T$, we must set $x=T, y=F$. Under $(T,F)$, the inner implication $y \implies x$ is $F \implies T = T$. Thus no counterexample exists—it is a tautology.

![Vacuous truth check at row (T, F) for nested implication](review_sources/diagrams/ex_4_2_2.svg)

**Worked example 3 (Refuting by targeted search).** Test $(p \implies q) \implies p$. For this to be $F$, we need outer conclusion $p=F$ AND outer hypothesis $(p \implies q)=T$. Since $p=F$ makes $p\implies q$ vacuously $T$ for *any* $q$, both $(F,T)$ and $(F,F)$ make the whole formula $F$!

![Counterexample rows (F,T) and (F,F) refuting (p => q) => p](review_sources/diagrams/ex_4_2_3.svg)

**Worked example 4 (Equivalence check).** Notice $p \implies q$ matches $\neg p \lor q$ on all four rows $(T,F,T,T)$ for $(TT,TF,FT,FF)$, which is why $\neg(p\implies q) \equiv p \land \neg q$.

![Truth table showing p => q matches ~p v q and flips in ~(p => q)](review_sources/diagrams/ex_4_2_4.svg)

## Practice Review

### Q1
**Prompt.** Construct the complete truth table for $p \implies (p \lor q)$ and classify it as a tautology, contradiction, or contingency.

**Solution.** Think of the promise *"If $p$ happens, then either $p$ or $q$ happens."* Obviously true! Checking all four rows in order $(T,T), (T,F), (F,T), (F,F)$:

- $(T,T)$: $p\lor q = T$, so $T \implies T$ is $T$.
- $(T,F)$: $p\lor q = T$, so $T \implies T$ is $T$.
- $(F,T)$: $p\lor q = T$, so $F \implies T$ is $T$ (vacuously true).
- $(F,F)$: $p\lor q = F$, so $F \implies F$ is $T$ (vacuously true).

Every single row is $T$, so it is a **tautology**.

**Try independently:**
- **1.1** Classify $q \implies (p \lor q)$ by truth table or direct reasoning. || Tautology.
- **1.2** List the truth column of $(p \land q) \implies q$ in $(TT, TF, FT, FF)$ order. || $T, T, T, T$ (tautology).
- **1.3** Is $(p \lor q) \implies p$ a tautology? Give a counterexample row if not. || No; fails at $p=F, q=T$.
- **1.4** Give a direct proof without a table that $p \implies (p \lor r)$ is a tautology. || Whenever $p=T$, $p\lor r = T$; whenever $p=F$, the implication is vacuously $T$.

### Q2
**Prompt.** Construct the full truth table for $(p \implies q) \implies p$, classify it, and give a counterexample if it is not a tautology.

**Solution.** Check all four rows $(TT, TF, FT, FF)$ carefully:

- $(T,T)$: inner $(T\implies T)=T$, outer $(T\implies T) = T$.
- $(T,F)$: inner $(T\implies F)=F$, outer $(F\implies T) = T$ (false hypothesis makes the outer implication vacuously true!).
- $(F,T)$: inner $(F\implies T)=T$, outer $(T\implies F) = F$!
- $(F,F)$: inner $(F\implies F)=T$, outer $(T\implies F) = F$!

Because the column $(T, T, F, F)$ has both $T$ and $F$, the formula is a **contingency**, refuted by $(p=F, q=T)$ or $(p=F, q=F)$.

**Try independently:**
- **2.1** Classify $(q \implies p) \implies q$. || Contingency (false whenever $q=F$).
- **2.2** Evaluate $(p \implies q) \implies q$ when $p=F$ and $q=T$. || $T \implies T = T$.
- **2.3** List the truth column of $p \implies (q \implies p)$ in $(TT, TF, FT, FF)$ order. || $T, T, T, T$ (tautology).
- **2.4** Find a truth assignment that falsifies $(p \implies q) \implies (q \implies p)$. || $p=F, q=T$ (gives $T \implies F = F$).

### Q3
**Prompt.** Find a truth assignment that makes $(p \lor q) \implies (p \land q)$ false.

**Solution.** To make an implication false, we *must* make its left side ($p \lor q$, "at least one is true") equal $T$, while making its right side ($p \land q$, "both are true") equal $F$. Simply make one variable true and the other false: e.g., **$p = T, q = F$** (or $p = F, q = T$). Then $T \implies F$ evaluates to $F$!

**Try independently:**
- **3.1** Find a counterexample to $p \implies (p \land q)$. || $p=T, q=F$.
- **3.2** List all rows in $(TT, TF, FT, FF)$ where $(p \lor q) \implies (p \land q)$ is false. || $TF$ and $FT$.
- **3.3** Give a counterexample to $(p \lor q) \implies \neg p$. || Any row with $p=T$ (e.g., $p=T, q=F$ or $p=T, q=T$).
- **3.4** Give a counterexample to $(p \land q) \implies r$. || $p=T, q=T, r=F$.

### Q4
**Prompt.** Classify $(p \land q) \implies (q \lor r)$ and explain why no counterexample can exist.

**Solution.** Try as hard as you can to break it (make left $= T$ and right $= F$):

- To make the left side $p \land q$ true, *both* $p=T$ and $q=T$ are forced.
- The instant $q=T$, the right side $q \lor r$ ("at least one of $q$ or $r$ is true") automatically becomes $T$, no matter what $r$ is!
- What if $p \land q = F$? Then the implication is vacuously true anyway.

Since no row can ever yield $T \implies F$, no counterexample exists—it is a **tautology**.

**Try independently:**
- **4.1** Classify $(a \land b) \implies (b \lor c)$. || Tautology.
- **4.2** Is $(a \land b) \implies (b \land c)$ a tautology? Give a counterexample if not. || No; $a=T, b=T, c=F$.
- **4.3** Which single variable being true in $(p \land r)$ forces $(q \lor r)$ to be true? || $r$.
- **4.4** Prove directly that $((a \implies b) \land a) \implies b$ is a tautology (modus ponens). || If the hypothesis is true, both $a=T$ and $a\implies b = T$, forcing $b=T$.

---

# 4.3 Tracing Python sets and loops

> **Discipline:** Programming, Data Structures & Algorithms · **Source:** GATE DA 2025 Q.47

## Exam Question & Solution

```python
A = {"this", "that"}
B = {"that", "other"}
C = {"other", "this"}
while "other" in C:
    if "this" in A:
        A, B, C = A - B, B - C, C - A
    if "that" in B:
        A, B, C = C | A, A | B, B | C
```

At the end of execution, which set(s) contain `"this"`? **(A)** Only A · **(B)** Only B · **(C)** Only C · **(D)** A, C

**Worked solution.** Think of simultaneous assignment `A, B, C = ...` as taking a snapshot of all three boxes *first*, doing the set math using the snapshot, and only *then* replacing all three boxes together!

- *Start:* `A={"this","that"}`, `B={"that","other"}`, `C={"other","this"}`.
- *Pass 1 (`"other" in C` is True):* First `if` (`"this" in A` is True) sets `A={"this"}`, `B={"that"}`, `C={"other"}`. Next `if` (`"that" in B` is True, using those updated sets) takes unions: `A = C|A = {"other","this"}`, `B = A|B = {"this","that"}`, `C = B|C = {"that","other"}`.
- *Pass 2 (`"other" in C` is True):* First `if` (`"this" in A` is True) computes `A-B={"other"}`, `B-C={"this"}`, `C-A={"that"}`, giving `A={"other"}, B={"this"}, C={"that"}`. Second `if` (`"that" in B` is False) is skipped.
- *Stop check:* `"other" in C` is now False (`C={"that"}`), so the loop exits.

![Snapshot state transitions across Pass 1 and Pass 2 of GATE Q.47 loop](review_sources/diagrams/sol_4_3_settrace.svg)

`"this"` sits in **Only B (Option B)**.

## Similar GATE-Style Question

Trace the Python snippet below. At termination, what is `A`?

```python
A, B = {1, 2}, {2, 3}
while 2 in A:
    A, B = A - B, A | B
```

- (A) `{1}`
- (B) `{1, 2}`
- (C) `set()`
- (D) `{1, 3}`

**Answer check:** (A) `{1}` (simultaneous evaluation gives `A={1}, B={1,2,3}` in 1 iteration, then loop stops).

## Concept Review

For Python sets and control flow: `A - B` keeps elements in `A` absent from `B`; `A | B` forms the union. In simultaneous assignment `A, B, C = expr1, expr2, expr3`, Python evaluates *every* right-hand expression before rebinding *any* name on the left. Two consecutive `if` blocks execute independently (the second sees updates from the first), unlike `if ... elif ...` where at most one branch runs per iteration.

## Practice Review

### Q1
**Prompt.** For sets `A = {1, 4, 5}` and `B = {4, 6}`, compute `A - B`, `B - A`, and `A | B`.

**Solution.** Think of `A - B` as *"keep what is in A, throwing away anything shared with B"*: `4` is in both, so `A - B = {1, 5}`. Likewise `B - A = {6}`. Finally `A | B` dumps both bags together and removes duplicates: `{1, 4, 5, 6}`.

**Try independently:**
- **1.1** With `A = {1, 3}` and `B = {3, 8}`, find `B - A` and `A | B`. || `{8}` and `{1, 3, 8}`.

### Q2
**Prompt.** Starting from `S = {1, 2}` and `T = {2, 3}`, trace `S, T = T - S, S | T`, and then trace `S, T = T, S` using those new sets.

**Solution.** Freeze the old values `S={1,2}` and `T={2,3}` while evaluating the right-hand side: `T - S = {3}` and `S | T = {1, 2, 3}` (note `S | T` still uses the old `S`!). Binding them gives `S = {3}` and `T = {1, 2, 3}`. Next, `S, T = T, S` cleanly swaps the two boxes without overwriting either mid-swap, ending with `S = {1, 2, 3}` and `T = {3}`.

**Try independently:**
- **2.1** Starting from `S = {4}` and `T = {4, 5}`, trace `S, T = T - S, S`. || `S = {5}, T = {4}`.

### Q3
**Prompt.** In the loop below, replace `if 1 in done:` with `elif 1 in done:` at the same indentation and trace the final sets `todo` and `done`.

```python
todo, done = {1, 2}, set()
while 1 in todo:
    if 2 in todo:
        todo, done = todo - {1}, done | {1}
    if 1 in done:
        done = done | {3}
```

**Solution.** With `if ... elif ...`, `elif` means *"only run this if the `if` above did NOT run!"* Enter the loop since `1 in {1, 2}` is True. The first `if 2 in todo:` succeeds, moving `1` from `todo` to `done` (`todo = {2}, done = {1}`). Because the first branch ran, Python skips the `elif` completely (so `3` is never added!). At the top of the next pass, `1 in todo` is False, so the loop ends with `todo = {2}, done = {1}`.

**Try independently:**
- **3.1** Start with `x = 1` and run `if x == 1: x = 2` followed by `elif x == 2: x = 3`. What is `x`? || `2`.

### Q4
**Prompt.** In the same loop (with both `if` statements), change the loop condition to `while 2 in todo:`. Does the loop terminate? Explain.

**Solution.** Enter pass 1 because `2` is in `{1, 2}`. The first `if` removes `1` from `todo` (leaving `todo = {2}`, `done = {1}`), and the second `if` adds `3` (`done = {1, 3}`). Now look back at the top: `while 2 in todo:` checks whether `2` is still inside `todo`—and `2` *never leaves* `todo`! Every repeat tries to subtract `{1}` from `{2}` (still `{2}`) and add `{1}, {3}` to `{1, 3}` (still `{1, 3}`). Nothing ever removes `2`, so the loop runs forever and does not terminate.

**Try independently:**
- **4.1** Starting with `S = {1, 2}`, trace `while 1 in S: S.discard(2)`. Does it terminate? || No; `1` remains in `S` forever.

---

# 4.4 Breadth-first search, depth-first search, and goal tests

> **Discipline:** Artificial Intelligence · **Source:** GATE DA 2024 Q.44

## Exam Question & Solution

A state space starts at state `1`. The successor function for state $n$ returns `n + 1` and `n + 2`. Unexpanded states are expanded in ascending order of state numbers, and previously expanded states are never re-added to the unexpanded list. Comparing BFS and DFS when reaching goal state `6`, which statement is true?

- (A) BFS expands more states than DFS.
- (B) DFS expands more states than BFS.
- (C) Both BFS and DFS expand equal number of states.
- (D) Both BFS and DFS do not reach the goal state number 6.

**Worked solution.** Read the problem's exact rule carefully: *"states in the unexpanded state list are expanded in ascending order of numbers, and previously expanded states are not added to the unexpanded state list."*

- Start at `1` (expand `1` $\to$ adds `2, 3`). Next smallest unexpanded is `2` (expand `2` $\to$ adds `3, 4`). Next smallest is `3` (expand `3` $\to$ adds `4, 5`). Next smallest is `4` (expand `4` $\to$ adds `5, 6`). Next smallest is `5` (expand `5` $\to$ adds `6, 7`). Next smallest is goal `6`!
- Under both BFS (expanding smallest/shallowest unexpanded first) and DFS (expanding smaller child `n+1` first while skipping already-expanded states: `1 -> 2 -> 3 -> 4 -> 5 -> 6`), the exact same 5 states (`1, 2, 3, 4, 5`) get expanded before reaching `6`!

![Ascending expansion chain 1..5 to goal 6 shared by BFS and DFS](review_sources/diagrams/sol_4_4_ascend.svg)

Therefore **both BFS and DFS expand an equal number of states (Option C)**.

## Similar GATE-Style Question

Start at state `1` with goal `5`. Each state $n$ has successors `n + 1` and `n + 2` (pushed so smaller numbers are popped first, avoiding re-expansion of already-visited states). How many states are expanded before `5` is popped by (i) BFS and (ii) DFS?

- (A) BFS: 4, DFS: 4
- (B) BFS: 4, DFS: 3
- (C) BFS: 3, DFS: 4
- (D) BFS: 5, DFS: 4

**Answer check:** (A) BFS: 4, DFS: 4 (both expand `1, 2, 3, 4` before selecting `5`).

## Concept Review

For uninformed graph and tree search:

**Breadth-first search** uses a FIFO queue to expand all nodes at depth $d$ before any node at depth $d+1$.

**Depth-first search** uses a LIFO stack to plunge down the deepest branch first (to pop the leftmost/smaller child first from a stack, push the rightmost/larger child first).

A **goal test** checks whether a node's state equals the goal, and its timing changes expansion counts! On *generation* (eager BFS), each child is checked immediately when created—stopping during $S$'s expansion on $S\to(A,G)$ (*1* expansion). On *selection* (standard graph search), a node is checked only when popped from the frontier—popping $A$ before $G$ (*2* expansions). Always apply the *same* goal-test convention when comparing algorithms.

*Reached-state / duplicate check:* Maintaining a `reached` set when generating nodes ensures each state enters the frontier at most once (saving memory and preventing infinite cycles).

{{TEACHING_BFSDFS}}

**Worked example 1 (Start is already the goal).** If start $S = G$, an initial check finds the goal before expanding any node: *0 expansions* under both conventions.

![Start state S already at goal G giving 0 expansions](review_sources/diagrams/ex_4_4_1.svg)

**Worked example 2 (Generation vs. selection on $S \to (A, G)$).** With $S$ having children $A$ then $G$ (and $A$ a leaf): generation-time BFS stops when generating $G$ from $S$ (*1 expansion*: $S$). Selection-time BFS pops $S$, enqueues $[A, G]$, pops $A$ (not goal, expands $A$), then pops $G$ (*2 expansions*: $S, A$).

![Generation-time vs selection-time goal check on tree S->(A,G)](review_sources/diagrams/ex_4_4_2.svg)

**Worked example 3 (DFS vs. BFS with a deep goal).** Tree: $S \to (A, B)$ and $A \to G$. With selection-time testing and left-first order: BFS expands $S$, enqueues $[A,B]$, expands $A$, enqueues $[B,G]$, expands $B$, then pops $G$ (*3 expansions*: $S, A, B$). Left-first DFS pushes $B$ then $A$, pops/expands $A$, pushes $G$, pops $G$ (*2 expansions*: $S, A$).

![DFS reaching deep goal G in 2 expansions vs BFS 3](review_sources/diagrams/ex_4_4_3.svg)

**Worked example 4 (Duplicate prevention).** Graph $S \to A, S \to B, A \to C, B \to C$. When expanding $A$, $C$ is generated and added to `reached`. When $B$ later generates $C$, `reached` skips adding a second copy of $C$ to the queue.

![Diamond DAG skipping duplicate entry of C via reached set](review_sources/diagrams/ex_4_4_4.svg)

## Practice Review

### Q1
**Prompt.** On the 7-node binary tree $S\to(A,B),\ A\to(C,D),\ B\to(E,F)$, using left-first order and goal testing on selection, list the nodes expanded by BFS and by DFS before selecting goal $E$.

**Solution.** Imagine searching a 3-floor treehouse for treasure $E$, checking each room only when you step inside it (selection-time goal test):

- *BFS (floor by floor, left to right):* Check/expand root $S$ (puts $A, B$ in line), then floor 1: $A$ (adds $C, D$) and $B$ (adds $E, F$), then floor 2: $C$ (leaf), $D$ (leaf), and next in line is treasure $E$! Expanded: **$S, A, B, C, D$** (5 nodes).
- *DFS (go all the way down left branches first):* Check/expand $S$, go left to $A$, go left to $C$ (dead end), backtrack to $D$ (dead end), backtrack up to $B$, and pop left child $E$! Expanded: **$S, A, C, D, B$** (also 5 nodes, different order!).

**Try independently:**
- **1.1** On the tree $S\to(A,B)$, $A\to(C,D)$ and $B\to(E,F)$, list BFS expansions (left-first, selection test) before selecting goal $D$. || $S, A, B, C$.
- **1.2** On $S \to (A, B)$ with $A \to G$, list left-first DFS expansions (selection test) before selecting $G$. || $S, A$.
- **1.3** On $S \to (A, B)$ with $B \to G$ ($A$ a leaf), list left-first BFS expansions (selection test) before selecting $G$. || $S, A, B$.
- **1.4** On $S \to (A, B)$ with $A \to C$ and $B = G$, compare left-first BFS and DFS expansions (selection test). || BFS: $S, A$; DFS: $S, A, C$.

### Q2
**Prompt.** Suppose $S$ has children $A, B$, and both $A$ and $B$ have child $C$ (the goal). Trace BFS with a `reached` set initialized to $\{S\}$ (marking on generation, testing on selection) until $C$ is selected.

**Solution.** Follow the FIFO queue and `reached` notebook step by step:

1. Start: queue `[S]`, `reached = {S}`.
2. Pop & expand $S$: generate $A, B$ (neither seen yet $\to$ mark both reached and enqueue). Queue `[A, B]`, `reached = {S, A, B}`.
3. Pop & expand $A$: generate $C$ (new $\to$ mark reached and enqueue). Queue `[B, C]`, `reached = {S, A, B, C}`.
4. Pop & expand $B$: generates $C$, *but $C$ is already in `reached`*, so we skip adding a duplicate! Queue `[C]`.
5. Pop $C$: goal test passes—done!

**Try independently:**
- **2.1** In $S \to (A,B)$ where both $A,B$ lead to $D$, how many copies of $D$ enter the BFS queue if marked on insertion? || One copy.
- **2.2** On a cycle $S \to A \to S$, which mechanism stops DFS/BFS from re-enqueuing $S$? || A `reached` (visited) set initialized with $S$.
- **2.3** Given $S\to(A,B),\ A\to C,\ B\to(C,D)$, give the left-first BFS queue right after expanding $B$ (marking on generation). || $[C, D]$.
- **2.4** Two paths reach goal $G$ at depths $2$ and $3$. Which path does unit-cost BFS with `reached` marking find first? || The depth-$2$ path.

### Q3
**Prompt.** In the infinite binary tree where state $m$ has children $2m$ and $2m+1$, start at $1$ with left-first ordering and selection-time goal testing. Compare BFS and DFS traces up to goal $4$.

**Solution.** Notice the pattern: $1$ has children $2, 3$; $2$ has children $4, 5$; $3$ has children $6, 7$:

- *BFS (FIFO queue):* Pop/expand `1` (queue `[2, 3]`) $\to$ pop/expand `2` (queue `[3, 4, 5]`) $\to$ pop/expand `3` (queue `[4, 5, 6, 7]`) $\to$ pop `4` (goal!). BFS expands **`1, 2, 3`**.
- *DFS (LIFO stack, push larger right child first so smaller pops first):* Pop/expand `1` (push `3`, then `2` $\to$ top is `2`) $\to$ pop/expand `2` (push `5`, then `4` $\to$ top is `4`) $\to$ pop `4` (goal!). DFS expands only **`1, 2`**.

**Try independently:**
- **3.1** Start at $1$. Each node $m$ has left child $2m$ and right child $2m+1$. List left-first BFS expansions (selection test) before selecting goal $5$. || $1, 2, 3, 4$.
- **3.2** Starting at $1$ in the tree where $m$ has children $2m$ and $2m+1$, list lower-first DFS expansions (selection test) before selecting goal $8$. || $1, 2, 4$.
- **3.3** In the tree rooted at $1$ (depth zero), each $m$ has children $2m$ and $2m+1$. What is the depth of node $6$? || Depth $2$ ($1 \to 3 \to 6$).
- **3.4** In the infinite tree where $m$ has children $2m$ and $2m+1$, can lower-first DFS from $1$ ever reach goal $3$? Explain. || No—it follows the infinite left branch $1 \to 2 \to 4 \to 8 \to \cdots$ forever.

### Q4
**Prompt.** Suppose start $S$ has two leaf children $(A, G)$ in left-to-right order, where $G$ is the goal. Compare the BFS expansion count under generation-time vs. selection-time goal testing.

**Solution.** Think of opening gift boxes $A$ and $G$ sitting inside big box $S$:

- *Generation-time check ("peek as soon as you open $S$"):* You open $S$ (1 expansion), see $A$ and $G$ pop out, immediately spot the prize inside $G$, and stop right there! Total: **1 expansion** ($S$).
- *Selection-time check ("only peek when a box reaches the front of the queue"):* You open $S$ (1st expansion) and put $A, G$ in line. Next at the front is $A$—so you must open $A$ too (2nd expansion) before $G$ reaches the front! Total: **2 expansions** ($S, A$).

**Try independently:**
- **4.1** On $S \to G$ alone, compare BFS expansion counts under generation vs. selection testing. || $1$ under each ($S$).
- **4.2** $S$ has three leaf children $A, B, G$ in order. Compare BFS expansion counts to reach $G$ under both conventions. || Generation: $1$ ($S$); Selection: $3$ ($S, A, B$).
- **4.3** If $S$ itself is the goal (with initial start check), how many nodes are expanded? || $0$.
- **4.4** On the chain $S \to A \to G$, compare BFS expansion counts under both conventions. || $2$ under each ($S, A$).
