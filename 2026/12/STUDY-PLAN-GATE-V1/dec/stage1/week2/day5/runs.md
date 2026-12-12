# What survives a drop?

## Previous-year question

Consider the function `computeS(X)` whose pseudocode is given below:

~~~pseudocode
computeS(X)
S[1] ← 1
for i ← 2 to length(X)
    S[i] ← 1
    if X[i − 1] ≤ X[i]
        S[i] ← S[i] + S[i − 1]
    end if
end for
return S
~~~

Which **ONE** of the following values is returned by the function `computeS(X)` for $X=[6,3,5,4,10]$?

- (A) $[1,1,2,3,4]$
- (B) $[1,1,2,3,3]$
- (C) $[1,1,2,1,2]$
- (D) $[1,1,2,1,5]$

## Reading

### Read a row of cells

Pseudocode describes a procedure without requiring the syntax of a particular programming language. Read statements from top to bottom unless a test or a loop changes which statement comes next.

An **array** is an ordered row of storage cells. Each cell holds one entry. Different cells may hold the same value. The length counts all cells, including repeated entries. In the picture the same two colours occur several times.

![A row of five compartments holds alternating green and orange beads.](assets/array.png)

> [check 1] A row contains green, orange, green, orange, green. What is the length of this array?

An **index** names a position. Here the first position is 1. For an array $A$ of length $n$, the final entry is $A[n]$. When the current index is $i$, the previous entry is $A[i-1]$. This requires $i\geq2$. The entry’s value and its position may differ.

![Positions 1 through 4 hold 8, 6, 9 and 2.](assets/index.png)

> [check 2] With one-based indexing, $A=[8,6,9,2]$ and $i=3$. What is $A[i-1]$?

An **assignment** writes a new value into a cell. In $t\leftarrow t+2$, read the old value of $t$ on the right, add 2, then replace $t$ on the left. The arrow points at the destination. A write to one cell leaves the other cells unchanged.

![A write targets only the middle cell in a three-cell row.](assets/write.png)

> [check 3] Let $B=[4,7,2]$ with positions starting at 1. Execute $B[2]\leftarrow B[2]+B[1]$. What is the new middle entry?

### Follow one pass

A **for loop** repeats a group of statements for each specified index. One pass is an iteration. In this notation the final index is included. For a nonempty array of length $n$, start at 2 when each pass needs a left neighbour. Process the first cell separately. When $n=1$ the loop has no passes.

![The first slot is separate, then the loop visits 2, 3, 4 and 5.](assets/loop.png)

> [check 4] A loop runs from 2 to 5 inclusive in steps of one. How many passes does it make?

A **condition** is a test with a true or false result. An if statement runs its indented body only when its condition is true. At the end of the if block, both paths continue. The symbol $\leq$ means less than or equal to, so equal neighbours pass this test.

![Equal neighbouring values of 4 sit on the same level.](assets/equal.png)

> [check 5] The test is $L\leq R$. With $L=4$ and $R=4$, is the test true or false?

An **initial value** is the first value assigned before later updates. If a loop sets each new output cell to 1 before the test, a false result leaves that 1 in place. Earlier output cells keep their values. A return statement ends the function and gives its stated result to the caller.

![A new output cell begins at 1 before an optional update.](assets/initial.png)

> [check 6] A pass sets $T[4]$ to 1, then adds 6 to it only if $9\leq2$. What is the final value of $T[4]$?

> [look] Count adjacent comparisons
> Let $n\geq2$ be the length and $c$ the number of visits when the index starts at 2 and stops at $n$.
> $$\begin{aligned}c&=n-2+1&&\text{include both endpoints}\\&=n-1&&\text{combine the constants}\end{aligned}$$
> The first cell has no predecessor. Every other cell has exactly one. A single cell therefore needs zero comparisons.

#### Check answers · Read a row of cells

1. $5$. Count positions, including repeated colours.
2. $6$. The previous position is $3-1=2$, which holds 6.
3. $11$. The right side reads the old values $7+4$ before the write.

### Extend or restart

A **nondecreasing run** is a contiguous stretch in which each entry is at least the previous one. Contiguous means no positions are skipped. A run ending at the current cell must include that cell. A drop breaks the stretch even if a later entry rises above every earlier value.

![The orange stretch starts immediately after the drop from the green bars.](assets/bars.png)

> [check 7] For $[2,3,4,5,6,7,1,4,5]$, how long is the longest nondecreasing stretch ending at the last position?

An **extension** adds one new cell to the previous stretch. Let $A$ hold the input and let $R[i]$ count the longest nondecreasing stretch ending at position $i$. If $A[i-1]\leq A[i]$, append the current entry to the entire previous stretch. Read its length from $R[i-1]$, not from the input.

![The last entry can join a two-cell stretch ending in 6.](assets/extend.png)

> [check 8] The input neighbours are 6 and 6. The longest stretch ending at the first 6 has length 2. What is the length after the second 6 joins it?

A **restart** begins a fresh stretch with the current entry. A strict drop makes every longer stretch ending here impossible, because each would contain the failing pair. A single entry always qualifies. Earlier stretches may be longer, but they end at different positions.

![The drop from 9 to 3 breaks the link to the earlier stretch.](assets/restart.png)

> [check 9] The input ends in $[7,8,9,3]$. How many entries are in the longest nondecreasing stretch ending at 3?

> [look] Why the update needs only one old length
> Let $r$ be the length ending just before position $i$. A longer stretch at $i$ would leave a stretch longer than $r$ when its last entry is removed.
> $$\begin{aligned}R[1]&=1&&\text{count the first entry}\\R[i]&=1+r&&\text{if the pair passes}\\R[i]&=1&&\text{if the pair drops}\end{aligned}$$
> For each pass, write the index, the two input values, the test result and the new output cell. !!Return the entire row when the procedure asks for an array.!!

#### Check answers · Follow one pass

4. $4$. The visited positions are 2, 3, 4 and 5.
5. True. Equality is included in $\leq$.
6. $1$. The test is false, so the addition never runs.

## Practice

1. ==Trace the output.== For $A=[31,41,59,26,41,58]$, let $R[i]$ count the longest contiguous nondecreasing stretch ending at position $i$. Start at position 1.  
   a) Write the result of each adjacent comparison in order.  
   b) Return the full array $R$.

   | $i$ | $A[i]$ | Pair passes? | $R[i]$ |
   | --- | --- | --- | --- |
   | 1 | 31 | — |   |
   | 2 | 41 |   |   |
   | 3 | 59 |   |   |
   | 4 | 26 |   |   |
   | 5 | 41 |   |   |
   | 6 | 58 |   |   |
2. ==Change one comparison.== For $A=[2,2,5,5,1]$, track the longest contiguous stretch ending at each position. Every new stretch starts with length 1.  
   a) Give the length array when equality is allowed.  
   b) Give it when each next entry must be strictly larger.
3. ==Check the boundary.== A nonempty one-based array $A$ has length $n$. Set $R[1]=1$. For positions 2 through $n$, set $R[i]=1$ and add $R[i-1]$ if $A[i-1]\leq A[i]$. Return $R$.  
   a) For $A=[12]$, count loop passes and give the return value.  
   b) For $A=[9,7,4,2]$, count comparisons and give the return value.
4. ==Find the faulty write.== A routine counts the longest contiguous nondecreasing stretch ending at each cell of $A=[8,10,3,4]$. It starts with $R[1]=1$. On a drop it writes 1. On a passing pair it mistakenly writes $1+A[i-1]$.  
   a) At which one-based position does the first wrong value appear?  
   b) Correct the update and give the complete corrected row.

   | $i$ | $A[i]$ | Pair passes? | $R[i]$ |
   | --- | --- | --- | --- |
   | 1 | 8 | — |   |
   | 2 | 10 |   |   |
   | 3 | 3 |   |   |
   | 4 | 4 |   |   |

#### Check answers · Extend or restart

7. $3$. The final stretch is $[1,4,5]$. It cannot cross the drop from 7 to 1.
8. $3$. Equality passes the test, so add one to the earlier length of 2.
9. $1$. The drop from 9 to 3 leaves only the last entry.