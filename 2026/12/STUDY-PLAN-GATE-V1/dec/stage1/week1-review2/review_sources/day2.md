# 2.1 Admissible heuristics and A* bounds

> **Discipline:** Artificial Intelligence · **Source:** GATE DA 2024 Q.23

## Exam Question & Solution

Let $h_1$ and $h_2$ be two admissible heuristics used in $A^*$ search. Which ONE of the following expressions is always an admissible heuristic?

- (A) $h_1 + h_2$
- (B) $h_1 \times h_2$
- (C) $h_1 / h_2,\ (h_2 \ne 0)$
- (D) $|h_1 - h_2|$

**Worked solution.** Picture the true remaining cost $h^*(n)$ as a strict ceiling height $H$ above the floor $0$. Being an *admissible* (optimistic) heuristic means both $h_1(n)$ and $h_2(n)$ sit between $0$ and the ceiling: $0 \le h_1(n) \le h^*(n)$ and $0 \le h_2(n) \le h^*(n)$.

Now ask: can the distance $|h_1(n) - h_2(n)|$ between two points inside $[0, h^*(n)]$ ever be wider than the whole interval $[0, h^*(n)]$ itself? Never! In fact $|h_1 - h_2| \le \max(h_1, h_2) \le h^*$. So **$|h_1 - h_2|$ (Option D)** is *always* admissible!

To rule out (A), (B), and (C), one counterexample suffices: suppose $h^* = 3$. If $h_1 = 3$ and $h_2 = 3$, then $h_1 + h_2 = 6 > 3$ and $h_1 \times h_2 = 9 > 3$ both smash through the ceiling. If $h_1 = 3$ and $h_2 = \tfrac12$, then $h_1 / h_2 = 6 > 3$ also bursts above $h^*$.

## Similar GATE-Style Question

Suppose $h_1$ and $h_2$ are two nonnegative admissible heuristics for $A^*$ search. Which ONE of the following expressions is ALWAYS admissible?

- (A) $h_1 + h_2$
- (B) $2\min(h_1, h_2)$
- (C) $\tfrac13 h_1 + \tfrac23 h_2$
- (D) $\max(h_1, h_2) + 1$

**Answer check:** (C) $\tfrac13 h_1 + \tfrac23 h_2$ (a convex combination of values in $[0,h^*]$ lies in $[0,h^*]$; all others can exceed $h^*$).

## Concept Review

Let us visualize every building block in informed state-space search.

A **state** represents a configuration of the search environment (such as a city or a board layout). Path cost $g(n)$ tracks the exact cost paid from the start state to node $n$.

The **frontier** is the boundary set of generated nodes waiting to be expanded. Expanding a node generates its successors and moves the frontier forward.

A **heuristic** $h(n)$ estimates the cheapest remaining cost from $n$ to a goal. $A^*$ prioritizes frontier nodes by $f(n) = g(n) + h(n)$, choosing the smallest $f(n)$ next.

A heuristic is **admissible** if $0 \le h(n) \le h^*(n)$ for every node $n$, where $h^*(n)$ is the true optimal remaining cost—it never overestimates.

Combining two admissible heuristics via their **pointwise maximum** $\max(h_1(n), h_2(n))$ picks the tighter (larger) lower bound while staying $\le h^*(n)$.

{{TEACHING_ASTAR}}

*Why $|h_1 - h_2|$ stays admissible (and when it could fail):* Because $h_1, h_2 \in [0, h^*]$, their gap $|h_1 - h_2|$ can never exceed the width of the interval $[0, h^*]$, which is $h^*$ itself (in fact $|h_1 - h_2| \le \max(h_1, h_2) \le h^*$). Note that nonnegativity is essential: if a heuristic were allowed to be negative (say $h_2 = -5$ with $h^* = 3, h_1 = 2$), $|2 - (-5)| = 7 > 3$. Standard $A^*$ heuristics estimate nonnegative step/path costs, so $h \ge 0$ holds throughout.

**Worked example 1 (Tracing $f = g+h$ on a graph).** In the diagram above, $S$ expands to $A$ ($g=2, h=2, f=4$) and $B$ ($g=3, h=1, f=4$). Expanding $A$ reveals $G$ ($g=5, h=0, f=5$). Since $B$ still has $f=4$, expand it before selecting $G$. Its path to $G$ costs $3+4=7$, so retain the cheaper cost 5. Selecting $G$ returns the route through $A$.

![A* graph trace with f=g+h values and pruned suboptimal route](review_sources/diagrams/ex_2_1_1.svg)

**Worked example 2 (Comparing bounds at a fixed state).** If $h^*(n)=8$ while $h_1(n)=2$ and $h_2(n)=7$, both are admissible. Their pointwise maximum $\max(2,7)=7$ dominates both because it leaves an error gap of only $1$ instead of $6$.

![Bar gauge showing max(h1,h2)=7 closing the gap toward ceiling h*=8](review_sources/diagrams/ex_2_1_2.jpg)

**Worked example 3 (Testing invalid combinations).** At $h^*=4$, let $h_1=3$ and $h_2=0.5$. Then $h_1+h_2=3.5\le 4$ happens to work here, *but* $h_1/h_2 = 6 > 4$ already gives a counterexample disproving "always admissible" for division.

![Invalid heuristic ratio exceeding ceiling h*=4](review_sources/diagrams/ex_2_1_3.jpg)

**Worked example 4 (Manhattan distance vs. misplaced tiles).** In the 8-puzzle, one move slides a single tile by 1 square. Every misplaced tile needs $\ge 1$ move, and every tile needs at least its Manhattan row+column distance. Both are admissible; Manhattan distance dominates misplaced tiles because it is always $\ge$ the misplaced count while never exceeding $h^*$.

![8-puzzle grid showing Manhattan path length vs misplaced tiles bound](review_sources/diagrams/ex_2_1_4.jpg)

## Practice Review

### Q1
**Prompt.** On the path $S \to A \to G$ with edge costs $c(S,A)=2$ and $c(A,G)=3$ (no other routes), calculate $h^*$ at $S, A,$ and $G$, and check whether $h(S)=4$, $h(A)=1$, $h(G)=0$ are admissible.

**Solution.** Work backward from the finish line $G$ to find the true cheapest remaining cost $h^*$:

- Already standing at $G$: $0$ steps left, so $h^*(G) = 0$.
- Standing at $A$: only edge $A \to G$ remains, costing $h^*(A) = 3$.
- Standing at $S$: you must pay $2$ to reach $A$ and then $3$ to reach $G$, so $h^*(S) = 2 + 3 = 5$.

Now check each estimate against $0 \le h(n) \le h^*(n)$: $4 \le 5$ (passes), $1 \le 3$ (passes), and $0 \le 0$ (passes). None overestimates, so all three are admissible!

**Try independently:**
- **1.1** On the unique path $S \to B \to G$ with edge costs $4$ and $7$, compute $h^*(S), h^*(B), h^*(G)$. || $11, 7, 0$.
- **1.2** From $A$ the only path to $G$ costs $5$. Which of $h(A) \in \{0, 4, 6\}$ violate admissibility? || $6$ (exceeds $5$).
- **1.3** From $S$, two routes to $G$ cost $9$ and $6$. Is $h(S)=7$ admissible? || No ($h^*(S)=6$, and $7>6$).
- **1.4** True remaining costs at $S, A, G$ are $8, 3, 0$. Estimates are $h(S)=8, h(A)=3, h(G)=1$. Which node fails admissibility? || $G$ ($h(G)=1 > 0$).

### Q2
**Prompt.** At a state with $h^* = 7$, two heuristics return $h_1 = 2$ and $h_2 = 6$. Find $\min(h_1, h_2)$ and $\max(h_1, h_2)$, and compare both against $h^*$.

**Solution.** Think of guessing the height of a $7$-meter wall without ever guessing higher than $7$: one guess is $2$ (too short by $5$) and the other is $6$ (almost exact—short by only $1$). Taking $\min(2,6) = 2 \le 7$ throws away the better clue, whereas taking the *pointwise maximum* $\max(2,6) = 6 \le 7$ stays safely under the ceiling $7$ while shrinking the error gap to $1$, making $A^*$ search faster!

**Try independently:**
- **2.1** At a state with $h^*=10$, compare $h_1=3$ and $h_2=9$ by their underestimation gaps. || Gaps are $7$ and $1$.
- **2.2** At states $(A, B)$, $h_1$ gives $(4,8)$ and $h_2$ gives $(6,5)$. Compute their pointwise maximum. || $(6,8)$.
- **2.3** If $h^*=6$, give a concrete pair of admissible estimates $h_1, h_2$ showing $\sqrt{h_1 h_2}$ is admissible here while $h_1 + h_2$ fails. || $h_1=4, h_2=4$: $\sqrt{16}=4\le 6$, but $4+4=8>6$.
- **2.4** Why does $\max(h_1,h_2)$ dominate both $h_1$ and $h_2$ in $A^*$? || At every node, $\max(h_1,h_2) \ge h_i$ while still $\le h^*$; this gives at least as tight a lower bound.

### Q3
**Prompt.** Prove that the arithmetic mean $\frac{h_1 + h_2}{2}$ of two nonnegative admissible heuristics is admissible, and check its value at a goal state.

**Solution.** If two guesses $h_1$ and $h_2$ are each between $0$ and the ceiling $h^*$, their midpoint (average) must also sit between $0$ and $h^*$! Formally, add $0 \le h_1(n) \le h^*(n)$ and $0 \le h_2(n) \le h^*(n)$ together to get $0 \le h_1(n) + h_2(n) \le 2h^*(n)$. Dividing everything by $2$ gives $0 \le \frac{h_1(n)+h_2(n)}{2} \le h^*(n)$, proving admissibility. At any goal state $G$, true remaining cost is $h^*(G)=0$, squeezing $0 \le h_1(G), h_2(G) \le 0$ so both are $0$, making their average $0$ as well.

**Try independently:**
- **3.1** Prove $0.2\,h_1 + 0.8\,h_2$ is admissible whenever $h_1, h_2$ are nonnegative admissible. || $0.2h_1 + 0.8h_2 \le 0.2h^* + 0.8h^* = h^*$.
- **3.2** True cost is $h^*=5$. Compute the average of three admissible estimates $1, 4, 4$ and verify admissibility. || $(1+4+4)/3 = 3 \le 5$.
- **3.3** Give numbers showing $1.5\,h_1 + 0.5\,h_2$ can fail admissibility. || Take $h^*=4, h_1=4, h_2=2$: $6+1=7 > 4$.
- **3.4** Can two admissible heuristics satisfy $\frac{h_1(G)+h_2(G)}{2} = 0$ at a goal if negative values were allowed? || Yes, e.g. $h_1=-2, h_2=+2$ would violate admissibility of $h_2$ at $G$.

### Q4
**Prompt.** Explain why the number of misplaced tiles is an admissible lower bound for the 8-puzzle when each move slides one tile into the blank square.

**Solution.** Imagine $m$ numbered blocks sitting in the wrong seats, and each move lets you pick up *only one* numbered block and slide it into the empty spot. Because a single move can fix *at most one* wrong-seat block, fixing all $m$ wrong-seat blocks must take *at least* $m$ moves—maybe even more if blocks get in each other's way! Therefore $\text{misplaced count } m \le h^*$ always holds (never overestimating).

**Try independently:**
- **4.1** In a 15-puzzle, $7$ numbered tiles are not in their goal positions. What lower bound does the misplaced-tile heuristic give? || $7$ moves.
- **4.2** Suppose a modified puzzle lets a single swap exchange two adjacent tiles (fixing up to 2 misplaced tiles per move). If 7 tiles are misplaced, what is a valid lower bound on moves? || $\lceil 7/2 \rceil = 4$ moves.
- **4.3** On a 3×3 board, each slide moves one tile by 1 row or 1 column step. Why does the sum of Manhattan distances remain admissible? || Each slide reduces a single tile's Manhattan distance by at most 1, so total moves $\ge$ total Manhattan distance.
- **4.4** If a puzzle rule allowed swapping *any* two numbered tiles in 1 move, show by example why misplaced-tile count would no longer be admissible. || Two swapped tiles have misplaced count $2$, yet 1 swap solves them ($2 > h^*=1$).

---

# 2.2 Word intensity and analogy

> **Discipline:** General Aptitude · **Source:** GATE DA 2024 Q.1

## Exam Question & Solution

If ‘$\to$’ denotes increasing order of intensity, then the meaning of the words `[sick -> infirm -> moribund]` is analogous to `[silly -> _______ -> daft]`. Which option fills the blank?

- (A) frown
- (B) fawn
- (C) vein
- (D) vain

**Worked solution.** Look at the first ladder: *sick* (unwell) $\to$ *infirm* (weak) $\to$ *moribund* (near death)—all three belong to the same ladder of worsening health. Now look at the four options for the middle step between *silly* and *daft*:

- *frown*: wrinkling your eyebrows (unrelated facial expression).
- *fawn*: flattering someone excessively (unrelated action).
- *vein*: a tube carrying blood (sound-alike distractor!).
- *vain*: excessively proud or foolish/futile—the only choice aligned with the exam's *silly* $\to$ *vain* $\to$ *daft* sequence! (As a note for everyday English, *vain* usually means overly proud or futile, so here the exam relies on eliminating the completely unrelated distractors.) Answer: **(D) vain**.

## Similar GATE-Style Question

Using the vocabulary reference above, if ‘$\to$’ denotes increasing order of intensity, `[warm -> hot -> scorching]` is analogous to `[annoyed -> _______ -> furious]`. Which option fits?

- (A) angry
- (B) calm
- (C) weary
- (D) alert

**Answer check:** (A) angry (mild irritation $\to$ anger $\to$ intense rage).

## Concept Review

In verbal analogy problems, read $A : B :: C : D$ as "$A$ relates to $B$ in the same way $C$ relates to $D$." First identify the exact relation in the given pair—such as **intensity** (degree/strength of the same quality, e.g. *wish* $\to$ *desire*, *error* $\to$ *blunder*), *synonymy* (<code>S</code> — same meaning), *antonymy* (<code>O</code> — opposite meaning), or *different/unrelated* (<code>D</code>).

### Vocabulary Reference (Study Before Attempting Examples & Drills)

| Word | Meaning in Context | Word | Meaning in Context |
| :--- | :--- | :--- | :--- |
| **Alarmed** | Suddenly frightened or alerted to danger | **Hinder** | Obstruct or hold back progress |
| **Annoyed** | Mildly irritated or bothered | **Infirm** | Physically weak or frail |
| **Apprehensive** | Anxious that something bad may happen | **Moribund** | Near death; losing vitality |
| **Astonished** | Filled with sudden, strong surprise | **Peril** | Serious and immediate danger |
| **Blunder** | A serious, careless mistake | **Ripple** | A small, gentle wave on water |
| **Breeze** | A light, gentle wind | **Scorching** | Extremely hot; burning |
| **Daft** | Very foolish or absurd | **Silly** | Lacking seriousness or good sense |
| **Downpour** | A sudden, heavy fall of rain | **Skirmish** | A small, brief fight or clash |
| **Drizzle** | Very light, fine rain | **Terrified** | Experiencing extreme fear |
| **Dumbfounded** | So shocked as to be speechless | **Uneasy** | Slightly worried or uncomfortable |
| **Epidemic** | Widespread outbreak of a disease | **Vain** | Excessively proud; futile |
| **Fawn** | Flatter excessively to gain favor | **Vein** | Blood vessel carrying blood to the heart |
| **Frightened** | Afraid or scared | **Vigilant** | Keeping careful watch for danger |
| **Gale** | A very strong wind | **Wave** | A larger ridge moving across water |
| **Glimmer** | A faint or unsteady light | **Glare** | A harsh, dazzlingly bright light |
| **Angry** | Feeling displeasure or anger | **Furious** | Extremely angry |
| **Frown** | Draw the eyebrows together | **Sick** | Unwell |
| **Warm** | Moderately heated | **Hot** | At a high temperature |
| **Calm** | At ease or undisturbed | **Weary** | Tired |
| **Alert** | Attentive and ready to react | **Surprised** | Reacting to something unexpected |
| **Timid** | Easily frightened | **Outbreak** | Sudden appearance of cases of a disease |

**Worked example 1 (Intensity).** *Warm $\to$ hot $\to$ scorching* shares the dimension of heat, moving from mild to extreme. Inserting a word from another dimension (like *humid*) breaks the scale.

![Intensity ladder warm to hot to scorching excluding off-axis humid](review_sources/diagrams/ex_2_2_1.jpg)

**Worked example 2 (Synonym vs. Intensity).** *Danger* and *peril* are near synonyms (<code>S</code>): both mean risk/harm, without a reliable three-step scale. Contrast *error* $\to$ *blunder*, where *blunder* clearly raises severity.

![Balanced synonym danger/peril vs rising staircase error/blunder](review_sources/diagrams/ex_2_2_2.jpg)

**Worked example 3 (Sound-alike distractors).** In *vein* vs. *vain*, pronunciation matches while meanings differ completely. Always verify the dictionary meaning from the vocabulary table rather than guessing by sound.

![Sound-alike trap distinguishing vein and vain](review_sources/diagrams/ex_2_2_3.jpg)

**Worked example 4 (Opposite vs. Different).** *Help / hinder* point in opposite directions (<code>O</code>), whereas *chair / table* belong to the same category (furniture) without opposing or matching in meaning (<code>D</code>).

![Opposites help/hinder vs category pair chair/table](review_sources/diagrams/ex_2_2_4.jpg)

## Practice Review

### Q1
**Prompt.** Using the Vocabulary Reference above, complete `Skirmish : War :: Disease : ?` choosing from *medicine*, *patient*, *epidemic*, and *infection*.

**Solution.** Look at how *skirmish* grows into *war*: a *skirmish* is a tiny fight between a few people, while a *war* is fighting blown up across an entire country. Now apply that exact "small scale $\to$ massive scale" jump to *disease*: *medicine* fixes it, a *patient* catches it, *infection* is just how it happens—only **epidemic** means the same sickness scaled up across a huge population!

**Try independently:**
- **1.1** Complete `Drizzle : Downpour :: Breeze : ?` from (*gale*, *cloud*, *mist*, *storm-drain*). || *gale* (light wind $\to$ very strong wind).
- **1.2** State the exact relationship between *ripple* and *wave*. || Increasing scale/intensity of water movement.
- **1.3** Complete `Spark : Wildfire :: Outbreak : ?` from (*epidemic*, *vaccine*, *doctor*, *fever*). || *epidemic*.
- **1.4** Complete `Whisper : Shout :: Glimmer : ?` from (*glare*, *shadow*, *mirror*, *spark*). || *glare* (faint light $\to$ harsh bright light).

### Q2
**Prompt.** Classify each pair as **S** (same/synonym), **O** (opposite), or **D** (merely different): *danger / peril*, *help / hinder*, *want / desire*, *chair / table*.

**Solution.** Test each pair by meaning:

- *danger / peril*: both mean being unsafe/at risk $\implies$ **S** (same).
- *help / hinder*: helping pushes forward, hindering blocks $\implies$ **O** (opposite).
- *want / desire*: both mean wishing for something $\implies$ **S** (same).
- *chair / table*: both are furniture, neither same nor opposite $\implies$ **D** (different).

**Try independently:**
- **2.1** Classify *vigilant / watchful*, *brave / timid*, and *pen / paper* as **S**, **O**, or **D**. || **S**, **O**, **D**.

### Q3
**Prompt.** Arrange *furious*, *annoyed*, and *angry* from weakest to strongest, and name their shared quality.

**Solution.** Think of an anger thermometer from mild to exploding: first you feel slightly bothered (*annoyed*), then clearly mad (*angry*), and finally boiling with rage (*furious*). Order: **annoyed $\to$ angry $\to$ furious** (all sharing the quality of *anger*).

**Try independently:**
- **3.1** Order *scorching*, *warm*, and *hot* from weakest to strongest. || *Warm $\to$ hot $\to$ scorching*.

### Q4
**Prompt.** Construct a three-step ascending intensity scale for fear using words from the Vocabulary Reference, and explain each step.

**Solution.** Climb the fear ladder one step at a time: start at *uneasy* (a tiny nervous tummy feeling), step up to *frightened* (plainly scared), and top out at *terrified* (frozen with extreme fear). Order: **uneasy $\to$ frightened $\to$ terrified**. Every word stays on the *fear* scale and rises cleanly in strength.

**Try independently:**
- **4.1** Order *terrified*, *apprehensive*, and *frightened* from weakest to strongest. || *Apprehensive $\to$ frightened $\to$ terrified*.
- **4.2** Order *dumbfounded*, *surprised*, and *astonished* by increasing shock. || *Surprised $\to$ astonished $\to$ dumbfounded*.
- **4.3** Choose the best middle step between *uneasy* and *terrified* from (*alarmed*, *calm*, *bored*). || *Alarmed*.
- **4.4** Which word breaks the intensity scale `[uneasy -> frightened -> furious]` and why? || *Furious* shifts the emotion from fear to anger.

---

# 2.3 Counting without repetition and divisibility by 3

> **Discipline:** Probability & Statistics · **Source:** GATE DA 2024 Q.3

## Exam Question & Solution

How many 4-digit positive integers divisible by 3 can be formed using only the digits $\{1, 3, 4, 6, 7\}$, such that no digit appears more than once in a number?

- (A) $24$
- (B) $48$
- (C) $72$
- (D) $12$

**Worked solution.** To be divisible by $3$, only the *sum* of the 4 chosen digits matters—not their order! Add all five given digits together first: $1+3+4+6+7 = 21$. Since we pick $4$ digits out of $5$, we are really just *leaving 1 digit behind*:

- Remaining sum $= 21 - (\text{left-out digit})$. Because $21$ is already a multiple of $3$, the 4-digit sum is a multiple of $3$ *only if* the left-out digit is also a multiple of $3$!
- In $\{1, 3, 4, 6, 7\}$, only $3$ and $6$ are multiples of $3$.
- Leave out $3 \implies$ use $\{1, 4, 6, 7\}$ (sum $18$). Four distinct digits give $4\times 3\times 2\times 1 = 4! = 24$ numbers.
- Leave out $6 \implies$ use $\{1, 3, 4, 7\}$ (sum $15$). Again $4! = 24$ numbers.

Since $0$ is not in our digit pool, no number can start with $0$. Adding both groups gives $24 + 24 =$ **48 (Option B)**.

## Similar GATE-Style Question

How many 4-digit positive integers divisible by 3 can be formed using only the digits $\{0, 1, 3, 4, 7\}$ without repeating any digit?

- (A) $24$
- (B) $36$
- (C) $42$
- (D) $48$

**Answer check:** (C) $42$ (total sum is $15$, so omit $0$ to get $\{1,3,4,7\}$ giving $4!=24$, or omit $3$ to get $\{0,1,4,7\}$ giving $3\times 3!=18$; $24+18=42$).

## Concept Review

Combining digit-sum rules with permutations:

*Divisibility-by-3 screen:* An integer is divisible by $3$ iff the sum of its digits is divisible by $3$. Because addition is independent of order, screen *unordered digit subsets* first before counting permutations.

A **permutation** is an ordered arrangement of distinct objects. Choosing $k$ distinct items in order from $n$ items gives $n(n-1)\cdots(n-k+1)$ arrangements; arranging all $n$ distinct items gives $n!$.

*Leading-zero exclusion:* A $k$-digit positive integer cannot start with $0$. If a chosen $k$-digit subset contains $0$, there are $(k-1)$ choices for the first position and $(k-1)!$ arrangements for the rest, giving $(k-1)\cdot(k-1)!$ valid integers (or equivalently $k! - (k-1)!$).

**Worked example 1.** From $\{1,2,4,5\}$, how many 3-digit multiples of 3 without repeats? Subset sums: omit $1\to 11$, omit $2\to 10$, omit $4\to 8$, omit $5\to 7$. None is divisible by 3, so $0$ numbers exist!

![Checklist of omitted digits from {1,2,4,5} yielding zero multiples of 3](review_sources/diagrams/ex_2_3_1.jpg)

**Worked example 2.** From $\{0,1,2,3\}$, form 3-digit multiples of 3 without repeats. Valid subsets: $\{0,1,2\}$ (sum 3) and $\{1,2,3\}$ (sum 6). Set $\{1,2,3\}$ has $3!=6$ numbers; $\{0,1,2\}$ has $2\cdot 2!=4$ numbers (excluding $012, 021$). Total $= 10$.

![Branching subsets {1,2,3} and {0,1,2} with leading-zero lock](review_sources/diagrams/ex_2_3_2.jpg)

**Worked example 3.** From $\{0,3,6,9\}$, every digit is a multiple of 3, so *any* 3-digit choice works. Total 3-digit numbers without repeats: $3$ choices for hundreds digit (not $0$), then $3$, then $2$, giving $3\times 3\times 2 = 18$.

![Three combination slots for {0,3,6,9} giving 3 x 3 x 2 = 18](review_sources/diagrams/ex_2_3_3.jpg)

**Worked example 4.** From $\{1,2,3,4,5\}$, form 2-digit multiples of 3 without repeats. Pairs summing to a multiple of 3: $\{1,2\}, \{1,5\}, \{2,4\}, \{4,5\}$. Four pairs $\times 2! = 8$ numbers.

![Four mod-3 digit pairs connected to give 4 x 2! = 8 numbers](review_sources/diagrams/ex_2_3_4.jpg)

## Practice Review

### Q1
**Prompt.** How many 7-place license plates have 2 letters followed by 5 digits (a) with repetition allowed, and (b) with no letter or digit repeated?

**Solution.** Think of 7 empty boxes in a row (2 letter boxes using A–Z, then 5 digit boxes using 0–9; the first digit may be zero):

- *(a) Repeats allowed:* $26$ choices for each letter box, $10$ choices for each digit box $\implies 26\times 26\times 10^5 = 67{,}600{,}000$.
- *(b) No repeats:* After picking the 1st letter ($26$), only $25$ remain; after picking the 1st digit ($10$), only $9, 8, 7, 6$ remain $\implies 26\times 25\times 10\times 9\times 8\times 7\times 6 = 19{,}656{,}000$.

**Try independently:**
- **1.1** How many 4-character codes have 1 letter followed by 3 distinct digits? || $26 \times 10 \times 9 \times 8 = 18{,}720$.

### Q2
**Prompt.** Twenty workers are assigned to twenty distinct jobs, one per job. How many assignments are possible?

**Solution.** Line up the 20 jobs in order: Job 1 has $20$ available workers, Job 2 has $19$ left, Job 3 has $18$ left, all the way down to $1$ worker for the last job. Multiplying all choices gives $20\times 19\times\cdots\times 1 = 20!$.

**Try independently:**
- **2.1** Assign $6$ speakers to $6$ distinct time slots. How many schedules exist? || $6! = 720$.

### Q3
**Prompt.** How many distinct arrangements can be made using all letters of the word *Fluke*?

**Solution.** Check for duplicate letters first: `F, l, u, k, e` are $5$ completely different letters. Filling 5 slots without repeats gives $5\times 4\times 3\times 2\times 1 = 5! = 120$ arrangements.

**Try independently:**
- **3.1** How many distinct arrangements can be made using all letters of *propose*? (Watch out for repeated `p` and `o`!) || $\frac{7!}{2!\,2!} = 1260$.

### Q4
**Prompt.** Find all digits $d \in \{0,\ldots,9\}$ such that the 4-digit number $53d7$ is divisible by 3.

**Solution.** Add the known digits first: $5 + 3 + 7 = 15$. Including $d$ gives total digit sum $15 + d$. Since $15$ is already divisible by $3$, $15 + d$ is divisible by $3$ precisely when $d$ itself is a multiple of $3$: $d \in \{0, 3, 6, 9\}$.

**Try independently:**
- **4.1** Find all digits $d$ such that $4d7$ is divisible by 3. || $11+d \equiv 0 \pmod 3 \implies d \in \{1, 4, 7\}$.

### Q5
**Prompt.** How many 3-digit positive integers divisible by 3 can be formed using distinct digits from $\{0, 1, 2, 4\}$?

**Solution.** Always pick your 3-digit *sets* first, then count valid *orders* without a leading `0`:

1. All four digits sum to $0+1+2+4 = 7$. Leaving one digit out leaves sums $7-0=7$, $7-1=6$, $7-2=5$, $7-4=3$. Only $\{0, 2, 4\}$ (sum $6$) and $\{0, 1, 2\}$ (sum $3$) are multiples of $3$.
2. Both winning sets contain `0`! For a 3-digit integer, the hundreds digit has only $2$ legal choices (not `0`), then $2$ choices for tens, and $1$ for units: $2\times 2\times 1 = 4$ numbers per set (equivalently $3! - 2! = 4$).

Adding both sets gives $4 + 4 =$ **8** integers.

**Try independently:**
- **5.1** How many 3-digit multiples of 3 without repeats can be formed from $\{0, 1, 2, 3, 5\}$? || Total sum 11: valid 3-digit subsets are $\{0,1,2\}$ ($4$), $\{0,1,5\}$ ($4$), $\{1,2,3\}$ ($6$), $\{1,3,5\}$ ($6$) $\implies 20$.
- **5.2** How many 4-digit multiples of 3 without repeats can be formed from $\{0, 2, 3, 5, 8\}$? || Sum 18: omit $0$ ($\{2,3,5,8\}\to 24$) or omit $3$ ($\{0,2,5,8\}\to 18$). Total $42$.
- **5.3** How many 2-digit multiples of 3 without repeats can be formed from $\{0, 1, 2, 4, 5\}$? || Pairs: $\{1,2\}, \{1,5\}, \{2,4\}, \{4,5\}$ ($4\times 2 = 8$).
- **5.4** How many 3-digit multiples of 3 without repeats can be formed from $\{0, 3, 6, 9\}$? || Every 3-digit choice works: $3\times 3\times 2 = 18$.

---

# 2.4 Python lists, mutability, and aliases

> **Discipline:** Programming, Data Structures & Algorithms · **Source:** GATE DA 2025 Q.23

## Exam Question & Solution

Given `A = [1, 2, 3]` and `B = [4, 5, 6]`, which statement produces `A = [1, 2, 3, 4, 5, 6]`?

- (A) `A.extend(B)`
- (B) `A.append(B)`
- (C) `A.update(B)`
- (D) `A.insert(B)`

**Worked solution.** Imagine `A` is a train with 3 cars `[1, 2, 3]`, and `B` is another train `[4, 5, 6]`:

- `A.extend(B)` uncouples `B`'s cars one by one and hooks `4`, then `5`, then `6` onto the back of `A`, giving `[1, 2, 3, 4, 5, 6]` **(Option A)**.
- `A.append(B)` puts the *entire* box `B` inside one single new car at the end: `[1, 2, 3, [4, 5, 6]]` (nested!).
- `update` belongs to sets/dictionaries (lists raise `AttributeError`), and `insert(index, item)` needs two arguments (`A.insert(B)` raises `TypeError`).

## Similar GATE-Style Question

Consider `X = [10, 20]` and `Y = [30, 40]`. After executing `Z = X; X.append(Y); X.extend([50])`, what is `Z`?

- (A) `[10, 20]`
- (B) `[10, 20, 30, 40, 50]`
- (C) `[10, 20, [30, 40], 50]`
- (D) `[10, 20, [30, 40]]`

**Answer check:** (C) `[10, 20, [30, 40], 50]` (`Z` is an alias for `X`; `append(Y)` nests `Y`, `extend([50])` appends `50`).

## Concept Review

When working with Python lists, a list is a *mutable* zero-indexed sequence. An **alias** occurs when two identifiers (`q = p`) bind to the *exact same* list object in memory; mutating the list through `p` immediately affects `q` as well.

In contrast, slicing (`q = p[:]`) or concatenation (`p = p + [2]`) builds a *new list object*, breaking aliasing (`+=` mutates in place; `p = p + ...` rebinds!).

`xs.reverse()` reverses `xs` *in place* and returns `None`, whereas `xs[::-1]` returns a *new reversed list* leaving `xs` unchanged.

**Worked example 1 (`append` vs. `extend`).** Starting from `a = [1, 2]`, `a.append([3, 4])` gives `[1, 2, [3, 4]]` (length `3`), whereas `a.extend([3, 4])` gives `[1, 2, 3, 4]` (length `4`).

![Memory box comparison of append vs extend](review_sources/diagrams/ex_2_4_1.svg)

**Worked example 2 (Aliasing vs. slice copy).** With `p = [5]` and `q = p`, `p.append(6)` changes `q` to `[5, 6]`. If you also set `r = p[:]` before the append, `r` stays `[5]`.

![Memory diagram showing q aliasing p while slice r copies separately](review_sources/diagrams/ex_2_4_2.svg)

**Worked example 3 (`+=` vs. `+`).** With `p = [1]` and `q = p`, `p += [2]` mutates in place so `q` becomes `[1, 2]`, whereas `p = p + [2]` creates a new list so `q` remains `[1]`.

![In-place += vs new list rebinding with +](review_sources/diagrams/ex_2_4_3.svg)

**Worked example 4 (In-place vs. copy reversal).** On `x = [1, 3, 2]`, `r = x.reverse()` sets `x = [2, 3, 1]` and `r = None`, while `y = x[::-1]` leaves `x` unchanged.

![In-place reverse() returning None vs [::-1] slice copy](review_sources/diagrams/ex_2_4_4.svg)

## Practice Review

### Q1
**Prompt.** Starting separately from `x = [10]` and `y = [20, 30]`, find the resulting list and length of `x` after (a) `x.append(y)` and (b) `x.extend(y)`.

**Solution.** (a) `x.append(y)` drops the whole list `y` in as one single slot at the back, so `x` becomes `[10, [20, 30]]`, which has only `2` top-level slots (`len(x) == 2`). (b) `x.extend(y)` unpacks `y` and adds `20` and `30` separately, giving `[10, 20, 30]` of length `3`.

**Try independently:**
- **1.1** Start with `a = [1, 2]` and run `a.extend([3, [4, 5]])`. What are `a` and `len(a)`? || `[1, 2, 3, [4, 5]]`, length `4`.

### Q2
**Prompt.** Start with `letters = ['a', 'c']`. Write the `insert` call that places `'b'` between `'a'` and `'c'`.

**Solution.** Python counts positions starting at `0`, so `'a'` sits at slot `0` and `'c'` sits at slot `1`. Calling `insert(i, val)` squeezes `val` *just before* slot `i`, pushing `'c'` rightward. So `letters.insert(1, 'b')` produces `['a', 'b', 'c']`.

**Try independently:**
- **2.1** Starting with `nums = [10, 30]`, write an `insert` call to make `nums` equal `[10, 20, 30]`. || `nums.insert(1, 20)`.

### Q3
**Prompt.** Write a Python function reversing a list of integers, contrasting an in-place reversal with returning a new reversed list.

**Solution.** An *in-place* function swaps elements inside the caller's existing box (and returns `None` by Python convention, just like `xs.reverse()`):

```python
def rev_inplace(xs):
    i, j = 0, len(xs) - 1
    while i < j:
        xs[i], xs[j] = xs[j], xs[i]
        i, j = i + 1, j - 1
```

By contrast, `def rev_copy(xs): return xs[::-1]` leaves the caller's list untouched and hands back a brand-new reversed copy.

**Try independently:**
- **3.1** After `a = [4, 7, 1]; r = a.reverse()`, what are `a` and `r`? || `a = [1, 7, 4]`, `r = None`.
- **3.2** After `a = [1, 2, 3]; b = a[::-1]; b.append(9)`, what are `a` and `b`? || `a = [1, 2, 3]`, `b = [3, 2, 1, 9]`.
- **3.3** After `a = [5, 8]; b = a; a.reverse()`, what is `b`? || `[8, 5]` (`b` aliases `a`).
- **3.4** For a list of integers, does `for val in data: val *= 2` double the elements inside list `data`? Why or why not? || No; rebinding local loop variable `val` leaves the list slots unchanged.

### Q4
**Prompt.** Given `p = [0]` and `q = p`, what does `q` refer to after `p.append(1)`? Starting again from `p = [0]; q = p`, what does `q` refer to after `p.extend([1, 2])`?

**Solution.** Think of `p` and `q` as two sticky notes stuck onto the *same* single box `[0]`. Because `append` and `extend` reach *inside* the box rather than swapping it for a new box, whatever `p` puts inside is immediately seen through `q`! So `p.append(1)` makes `q` read `[0, 1]`, and on a fresh start `p.extend([1, 2])` makes `q` read `[0, 1, 2]`.

![Shared list object with sticky-note aliases p and q](review_sources/diagrams/sol_2_4_boxes.svg)

**Try independently:**
- **4.1** With `a = [4]; b = a[:]`, what is `b` after `a.append(5)`? || `[4]` (slice created a separate list).
- **4.2** With `a = [1]; b = a`, what is `b` after `a = a + [2]`? || `[1]` (`+` builds a new list and rebinds `a`).
- **4.3** With `a = [1]; b = a`, what is `b` after `a += [2]`? || `[1, 2]` (`+=` mutates lists in place).
- **4.4** In `data[j] *= factor`, integers are immutable, so why does `data` still change for an alias? || Index assignment `data[j] = ...` mutates the container slot inside the shared list object.
