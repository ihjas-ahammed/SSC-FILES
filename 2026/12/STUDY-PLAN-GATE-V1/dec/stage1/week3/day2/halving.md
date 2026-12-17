# Halve what is left, count one comparison

## Previous-year question

Let $F(n)$ denote the maximum number of comparisons made while searching for an entry in a sorted array of size $n$ using binary search.

Which **ONE** of the following options is **TRUE**?

- (A) $F(n)=F(\lfloor n/2\rfloor)+1$
- (B) $F(n)=F(\lfloor n/2\rfloor)+F(\lceil n/2\rceil)$
- (C) $F(n)=F(\lfloor n/2\rfloor)$
- (D) $F(n)=F(n-1)+1$

## Reading

### Searching a sorted array

An **array** is a row of $n$ storage cells, one value in each cell. Each cell has an **index**, its position number. In Python the indices are $0,1,\dots,n-1$, and `data[j]` is the value at index $j$.

![A row of identical numbered drawers in one cabinet, with one drawer pulled open to show a single ball inside.](assets/term-cues/array.jpg)

> [check 1]
> `data = [4, 9, 15, 21, 30]`. What is `data[2]`?
> (a) 9  (b) 15  (c) 21  (d) 2

An array is **sorted** if its values never go down from left to right: $data[0]\le data[1]\le\dots\le data[n-1]$.

![A row of paper rods standing side by side, each rod at least as tall as the rod on its left.](assets/term-cues/sorted.jpg)

> [check 2]
> Which array is sorted?
> (a) `[3, 8, 8, 12, 20]`  (b) `[3, 8, 5, 12, 20]`  (c) `[20, 12, 8, 3]`  (d) `[8, 3]`

The searching problem: given a **target** value, find whether it is in the array. A **comparison** here is one test of the target against one entry of the array. ==One comparison decides at once whether the target is equal to, less than or greater than that entry.== We count comparisons because the search spends its time on them.

![A hand holds one ball up beside one open drawer, and a balance scale between them tips to one side.](assets/term-cues/comparison.jpg)

> [check 3]
> One comparison of the target 20 with the entry 35 of a sorted array tells us:
> (a) $20<35$, so the target can only be left of 35  (b) the target is found  (c) nothing

**Sequential search** (or *linear search*) compares the target with the entries one by one from the left, until it finds the target or reaches the end.

![A torch beam moves along a row of drawers one drawer at a time from left to right.](assets/term-cues/sequential-search.jpg)

> [check 4]
> Sequential search looks for 2 in `[5, 9, 2, 7]`. How many comparisons does it make?
> (a) 1  (b) 2  (c) 3  (d) 4

The **worst case** of a method is the input of a given size that makes it do the most work. "The maximum number of comparisons" means the comparisons in the worst case. For sequential search on $n$ entries, the worst case is a target that is not in the array (or is the last entry): all $n$ entries are compared.

![Of three paths up a hill, the longest and steepest one is lit up, and the two shorter paths are faded.](assets/term-cues/worst-case.jpg)

> [check 5]
> Sequential search runs on an array of 50 entries. What is the largest number of comparisons it can make?
> (a) 1  (b) 6  (c) 25  (d) 50

Halving a count often gives a fraction, and an index must be a whole number. The **floor** $\lfloor x\rfloor$ is the largest whole number $\le x$: round down. The **ceiling** $\lceil x\rceil$ is the smallest whole number $\ge x$: round up. For example, $\lfloor 3.5\rfloor=3$, $\lceil 3.5\rceil=4$, and $\lfloor 4\rfloor=\lceil 4\rceil=4$. In Python, `a // 2` gives $\lfloor a/2\rfloor$ for $a\ge0$.

![A ball rests on a staircase landing just below it; a second ball rests on the landing just above.](assets/term-cues/floor.jpg)
![A ball on a staircase pushed up to the next landing above it.](assets/term-cues/ceiling.jpg)

> [check 6]
> What are $\lfloor 13/2\rfloor$ and $\lceil 13/2\rceil$?
> (a) 6 and 7  (b) 7 and 6  (c) 6 and 6  (d) 6.5 and 6.5

> [check 7]
> For which whole numbers $m$ is $\lfloor m/2\rfloor=\lceil m/2\rceil$?
> (a) odd $m$  (b) even $m$  (c) every $m$  (d) no $m$

### Binary search

In a sorted array, one comparison with an entry tells us on which side of it the target must lie. **Binary search** uses this. It keeps two indices, *low* and *high*. The entries with an index from *low* to *high* are the **candidates**: the entries that might still equal the target. At the start, $low=0$ and $high=n-1$, so all $n$ entries are candidates.

![A row of drawers with two bookends; only the drawers between the bookends are lit, and the drawers outside them are dark.](assets/term-cues/candidates.jpg)
![A row of drawers with a pointer at the middle drawer; the half of the row on one side of the pointer is folded away.](assets/term-cues/binary-search.jpg)

> [check 8]
> A binary search has $low=3$ and $high=9$. How many candidates are there?
> (a) 6  (b) 7  (c) 9  (d) 12

![A thick dictionary is opened at the middle page; a finger points to that page and the half of the book that cannot hold the word is closed.](assets/teach-dictionary.jpg)

Each step compares the target with the **middle candidate** `data[mid]`, where $mid=\lfloor(low+high)/2\rfloor$. There are three cases:

1. target $=$ `data[mid]`: found; stop.
2. target $<$ `data[mid]`: the target can only be to the left, so search $low$ to $mid-1$.
3. target $>$ `data[mid]`: the target can only be to the right, so search $mid+1$ to $high$.

If $low>high$, there are no candidates left, and the target is not in the array.


```python
def bsearch(data, t, low, high):
    """True if t is in data[low] .. data[high]."""
    if low > high:
        return False          # no candidates left
    mid = (low + high) // 2
    if t == data[mid]:        # found a match
        return True
    elif t < data[mid]:       # go to the left part
        return bsearch(data, t, low, mid - 1)
    else:                     # go to the right part
        return bsearch(data, t, mid + 1, high)
```

In the code, `t` is the target and `//` divides and rounds down.

![The sorted array 3, 8, 11, 17, 24, 31, 40, 52, 66 at the indices 0 to 8.](assets/setup-array9.png)

The picture shows a sorted array of 9 entries. The first call is `bsearch(data, t, 0, 8)`.

> [check 9]
> For this array, which entry does the first comparison use?
> (a) `data[4]` $=24$  (b) `data[0]` $=3$  (c) `data[8]` $=66$  (d) `data[5]` $=31$

> [check 10]
> For this array and the target 40, which index does the second comparison use?
> (a) 5  (b) 6  (c) 7  (d) 2

> [check 11]
> For this array and the target 10, which is not in the array, how many comparisons does binary search make?
> (a) 2  (b) 3  (c) 4  (d) 9

**How many candidates are left?** Let $m=high-low+1$ be the number of candidates. After one comparison that does not find the target, the search keeps one side of *mid*.

> [look] The larger side has at most $\lfloor m/2\rfloor$ candidates
> $$\begin{aligned}\text{left side: }&mid-low=\lfloor(m-1)/2\rfloor &&low\text{ to }mid-1\\ \text{right side: }&high-mid=\lceil(m-1)/2\rceil &&mid+1\text{ to }high\\ &\lceil(m-1)/2\rceil=\lfloor m/2\rfloor &&\text{check }m=7,8\\ m=8:\ &\text{sides }3\text{ and }4=\lfloor8/2\rfloor &&\text{indices }0..7,\ mid=3\\ m=7:\ &\text{sides }3\text{ and }3=\lfloor7/2\rfloor &&\text{indices }0..6,\ mid=3\end{aligned}$$

![Eight cells with mid at index 3: three cells on the left side and four on the right side; seven cells with mid at index 3: three cells on each side.](assets/look-sides.png)

So ==each comparison that fails leaves at most $\lfloor m/2\rfloor$ candidates==, and the worst case is the side with $\lfloor m/2\rfloor$.

> [check 12]
> A binary search has 20 candidates and the comparison fails. What is the largest number of candidates left?
> (a) 9  (b) 10  (c) 11  (d) 19

> [check 13]
> A binary search has 13 candidates and the comparison fails. What is the largest number of candidates left?
> (a) 5  (b) 6  (c) 7  (d) 12

#### Check answers · Searching a sorted array

1. **(b)** Index 2 is the third cell: 15.
2. **(a)** The values never go down; equal neighbours are allowed.
3. **(a)** One comparison decides less, equal or greater at once.
4. **(c)** It compares 5, 9 and then 2, and stops.
5. **(d)** In the worst case every one of the 50 entries is compared.
6. **(a)** $13/2=6.5$: round down to 6, round up to 7.
7. **(b)** For even $m$, $m/2$ is already whole.

### Recurrences

A **recurrence** is an equation that gives a quantity for size $m$ in terms of the same quantity for smaller sizes. A recurrence needs a **base case**: a value for a small size that it gives directly, so that the chain of smaller sizes stops.

![A stack of nesting dolls opened in a row from largest to smallest, ending at one small solid doll that does not open.](assets/term-cues/recurrence.jpg)

> [check 14]
> Which line is a base case?
> (a) $T(m)=T(m-1)+1$  (b) $T(1)=1$  (c) $T(m)=2T(m/2)$  (d) $T(m)=T(m-2)+3$

> [see] Sequential search as a recurrence
> Let $S(m)$ be the worst-case comparisons of sequential search on $m$ entries. One comparison checks the first entry; in the worst case the search goes on with the other $m-1$ entries.
>
> $$S(m)=S(m-1)+1,\qquad S(0)=0.$$
>
> Unroll it: $S(3)=S(2)+1=S(1)+2=S(0)+3=3$. In general $S(m)=m$.

> [check 15]
> $T(m)=T(m-1)+2$ and $T(1)=2$. What is $T(4)$?
> (a) 4  (b) 6  (c) 8  (d) 16

Binary search is a **divide-and-conquer** method. It *divides* the problem into smaller problems of the same kind, *conquers* them by calling itself, and *combines* their answers. Binary search keeps only one of the two halves, so it has only one smaller problem to conquer.

![A paper strip is cut into two halves; one half is set aside and the other half is cut again into two halves.](assets/term-cues/divide-and-conquer.jpg)

> [check 16]
> What are the three steps of divide and conquer?
> (a) divide, conquer, combine  (b) sort, search, print  (c) guess, check, repeat

To write a recurrence for an algorithm, count ==the work in this call (the "+ something") and add one term for each smaller call that it makes==. A term with no "+ something" counts nothing in the current call.

> [look] Worst-case comparisons of binary search on m candidates
> $$\begin{aligned}&\text{this call: one comparison with }data[mid] &&+1\\ &\text{worst case: it fails} &&\text{target not at }mid\\ &\text{one smaller call on the larger side} &&\le\lfloor m/2\rfloor\text{ candidates}\\ &C(m)=C(\lfloor m/2\rfloor)+1,\quad C(0)=0 &&\text{the recurrence}\end{aligned}$$

Here $C(0)=0$ because with no candidates the search stops without a comparison.

![A row of sixteen cards: the right half is turned face down, then half of the remaining cards, then half again, until one card stays face up.](assets/teach-halves.jpg)

The next checks use other algorithms. Match each algorithm with the recurrence that counts its work.

> [check 17]
> `largest(a)` splits the array into two halves, finds the largest entry of **each** half by calling itself, then compares the two answers once. Let $M(m)$ count its comparisons. Which recurrence fits?
> (a) $M(m)=M(\lceil m/2\rceil)+M(\lfloor m/2\rfloor)+1$  (b) $M(m)=M(\lfloor m/2\rfloor)+1$  (c) $M(m)=M(m-1)$  (d) $M(m)=2M(m)+1$

> [check 18]
> A procedure compares the target with the last entry, then calls itself on the first $m-1$ entries. Let $L(m)$ count its comparisons in the worst case. Which recurrence fits?
> (a) $L(m)=L(\lfloor m/2\rfloor)+1$  (b) $L(m)=L(m-1)+1$  (c) $L(m)=2L(m-1)$  (d) $L(m)=L(m-1)$

> [check 19]
> A recurrence is $G(m)=G(\lfloor m/2\rfloor)$ with $G(1)=0$. What is $G(m)$ for every $m\ge1$?
> (a) $m$  (b) $\lfloor m/2\rfloor$  (c) 0  (d) 1

#### Check answers · Binary search

8. **(b)** $high-low+1=9-3+1=7$.
9. **(a)** $mid=\lfloor(0+8)/2\rfloor=4$, and `data[4]` is 24.
10. **(b)** $40>24$, so $low=5$; $mid=\lfloor(5+8)/2\rfloor=6$ (and `data[6]` is 40).
11. **(b)** mid 4 (24): go left, high 3; mid 1 (8): go right, low 2; mid 2 (11): go left, high 1. Now $low>high$: 3 comparisons.
12. **(b)** $\lfloor20/2\rfloor=10$ (the two sides have 9 and 10).
13. **(b)** $\lfloor13/2\rfloor=6$ (the sides have 6 and 6).

### Solve the recurrence: count the comparisons

To solve $C(m)=C(\lfloor m/2\rfloor)+1$, unroll it: each line halves the size and adds one comparison, until the size is 0.

> [look] Unroll C(m) for m = 16
> $$\begin{aligned}C(16)&=C(8)+1 &&\text{one comparison}\\ &=C(4)+2 &&\text{size halves}\\ &=C(2)+3=C(1)+4 &&\text{keep halving}\\ &=C(0)+5=5 &&\text{base case }C(0)=0\end{aligned}$$

![A chain of boxes holding 16, 8, 4, 2, 1 and 0 candidates, with one comparison counted on each arrow between them: five arrows in all.](assets/look-halving-chain.png)

The number of halvings from $m$ down to 1 is the **base-2 logarithm** of $m$, written $\lg m$: the power to which we raise 2 to get $m$. So $\lg 16=4$ because $2^{4}=16$, and $\lg 1024=10$. For an $m$ that is not a power of 2, the halvings (rounded down) reach 1 after $\lfloor\lg m\rfloor$ steps. One more comparison takes the size from 1 to 0:

$$C(m)=\lfloor\lg m\rfloor+1\quad\text{for }m\ge1. \tag{1}$$

![A staircase where each step down is half as tall as the step above it, ending at the floor.](assets/term-cues/logarithm.jpg)

> [check 20]
> $2^{5}=32$. What is $\lg 32$?
> (a) 5  (b) 16  (c) 32  (d) 2

| $m$ | 1 | 2 | 3 | 4 | 5–7 | 8 | 9–15 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $C(m)$ | 1 | 2 | 2 | 3 | 3 | 4 | 4 | 5 |

The count grows by one only when $m$ doubles. That is why binary search is fast: for $m=1{,}000{,}000$ it needs at most 20 comparisons, where sequential search may need 1,000,000.

> [check 21]
> Use $C(m)=C(\lfloor m/2\rfloor)+1$, $C(0)=0$. What is $C(12)$?
> (a) 3  (b) 4  (c) 5  (d) 12

> [check 22]
> What is $\lg 64$?
> (a) 6  (b) 8  (c) 32  (d) 64

> [check 23]
> A sorted array grows from 500 to 1000 entries. How many more comparisons does binary search need in the worst case?
> (a) 0  (b) 1  (c) 2  (d) 500

> [card] Count the work of a recursive search
> 1. **Name the count:** $C(m)$ = worst-case comparisons on $m$ candidates.
> 2. **This call:** add the comparisons made before the recursive call (+1 for binary search).
> 3. **Smaller calls:** add one $C(\cdot)$ term for each call made, with its size ($\lfloor m/2\rfloor$ for the larger half; $m-1$ if one entry is removed).
> 4. **Base case:** give the count for the smallest size ($C(0)=0$).
> 5. **Unroll:** halving sizes give $\lfloor\lg m\rfloor+1$; sizes that drop by one give $m$.

#### Check answers · Recurrences

14. **(b)** It gives a value directly, with no smaller $T$ on the right.
15. **(c)** $T(2)=4$, $T(3)=6$, $T(4)=8$.
16. **(a)** Divide into smaller problems, solve them, combine the answers.
17. **(a)** One comparison in this call, plus one smaller call on **each** half.
18. **(b)** One comparison, then one call on $m-1$ entries.
19. **(c)** Nothing is added at any step, so the value stays $G(1)=0$.

## Practice

1. A sorted array $A[1..n]$ and a target $v$ are given.
   a) Write **iterative** pseudocode for binary search (a loop, no recursive call).
   b) Explain why the loop runs at most $\lfloor\lg n\rfloor+1$ times.
2. The sorted array is `[2, 5, 7, 12, 18, 23, 29, 34, 41, 47, 56]` (indices 0 to 10).
   a) Trace binary search for the target **23**. List *low*, *high* and *mid* at each step.
   b) Trace it for the target **45**. How many comparisons are made?
   c) Compare your answer to b) with $\lfloor\lg 11\rfloor+1$.
3. Write a recurrence with a base case for each count.
   a) $S(m)$: the worst-case comparisons of sequential search on $m$ entries. Solve it.
   b) $M(m)$: the comparisons of `largest(a)`, which finds the largest entry of each half by calling itself and then compares the two answers once ($M(1)=0$). Find $M(2)$, $M(4)$ and $M(8)$.
   c) Which of the two counts grows faster when $m$ doubles?
4. Let $C(m)=C(\lfloor m/2\rfloor)+1$ with $C(0)=0$.
   a) Make a table of $C(m)$ for $m=1,2,\dots,10$.
   b) Find the smallest $m$ with $C(m)=6$.
   c) A sorted list of names grows from 1000 to 4000 entries. How many more comparisons does binary search need in the worst case?

#### Check answers · Solve the recurrence: count the comparisons

20. **(a)** $\lg 32$ is the power of 2 that gives 32.
21. **(b)** $C(12)=C(6)+1=C(3)+2=C(1)+3=C(0)+4=4$; also $\lfloor\lg12\rfloor+1=3+1$.
22. **(a)** $2^{6}=64$.
23. **(b)** $\lfloor\lg500\rfloor+1=9$ and $\lfloor\lg1000\rfloor+1=10$.
