# What each pass settles

## Previous-year question

Consider the following sorting algorithms:

- (i) Bubble sort
- (ii) Insertion sort
- (iii) Selection sort

Which **ONE** among the following choices of sorting algorithms sorts the numbers in the array [4, 3, 2, 1, 5] in increasing order after **exactly two** passes over the array?

- (A) (i) only
- (B) (iii) only
- (C) (i) and (iii) only
- (D) (ii) and (iii) only

## Reading

### Sorting, swaps and passes

**Sorting** is the problem of ==putting a list of numbers (the *keys*) into **nondecreasing order**: each key is at most the key after it.== Cormen states it as: the input is a sequence $\langle a_1,a_2,\dots,a_n\rangle$, and the output is a reordering $\langle a_1',a_2',\dots,a_n'\rangle$ with $a_1'\le a_2'\le\dots\le a_n'$. "Nondecreasing" allows equal keys side by side, as in 2, 5, 5, 9. "Increasing order" in an exam means the same.

![A shuffled row of rods of mixed heights on the left; the same rods stand in order from shortest to tallest on the right.](assets/term-cues/sorting.jpg)

> [check 1]
> Which list is in nondecreasing order?
> (a) [9, 5, 5, 2]  (b) [2, 5, 9, 5]  (c) [2, 5, 5, 9]  (d) [5, 2, 5, 9]

In Python the keys sit in a list `A`, at the positions (indices) `0, 1, …, n-1`, where `n = len(A)`. All three algorithms of this reading sort **in place**: ==they rearrange the keys inside `A` itself and keep at most a fixed few keys outside it.==

![One wooden tray with fixed slots; two rods are lifted and exchanged within the same tray, and no second tray is used.](assets/term-cues/in-place.jpg)

A **swap** ==exchanges the keys at two positions.== In Python, `A[i], A[j] = A[j], A[i]` does it in one line: both values on the right are read first, then both positions are written.

![Two blocks on a shelf exchange places; two curved arrows cross over each other.](assets/term-cues/swap.jpg)

> [check 2]
> `A = [7, 3, 9]`. What is `A` after `A[0], A[2] = A[2], A[0]`?
> (a) [3, 7, 9]  (b) [9, 3, 7]  (c) [7, 9, 3]  (d) [9, 7, 3]

A **pass** is ==one run of the outer loop of a sorting algorithm: one sweep over the part of the list that is not yet settled.== The three algorithms below each have an outer loop and an inner loop. When an exam says "after exactly two passes", it means: stop after the outer loop has run twice, and look at the list.

![A small brass lamp travels once along a row of blocks from the left end to the right end, leaving a dotted trail.](assets/term-cues/pass.jpg)

> [check 3]
> An outer loop is written `for i in range(n - 1):`. With `n = 6`, how many passes does it make?
> (a) 5  (b) 4  (c) 6  (d) 7

Each algorithm keeps a promise that is true at the start of every pass. Cormen calls it a **loop invariant**: ==a statement about the list that is true before the first pass and stays true after each pass.== When the loop ends, the invariant tells us why the list is sorted. Two words describe what the invariants promise.

![A row of slots where a rope barrier fences off the left part; the blocks inside the fence are in order, the blocks outside are mixed.](assets/term-cues/loop-invariant.jpg)

A **sorted prefix** is ==a first part `A[0..k]` of the list whose keys are in nondecreasing order among themselves.== The keys after it can still be in any order.

![A shelf: the left part holds blocks in increasing height, the right part holds blocks in mixed order, with a thin gold line between them.](assets/term-cues/sorted-prefix.jpg)

A key is in its **final position** ==when it already sits where it will be in the sorted list, and no later pass moves it.==

![A block rests in its slot under a small closed padlock.](assets/term-cues/final-position.jpg)

> [check 4]
> The sorted form of [2, 1, 3] is [1, 2, 3]. In [2, 1, 3], which key is already in its final position?
> (a) 2  (b) 1  (c) no key  (d) 3

### Bubble sort carries the largest to the end

**Bubble sort** ==compares each pair of neighbours from left to right and swaps the pair when the left key is larger.== In one pass the largest key of the unsettled part is carried, swap by swap, to the end of that part, like a bubble that rises.

![A row of blocks in a trough; the tallest block has been carried step by step to the far right end, with faint outlines of its earlier places.](assets/term-cues/bubble-sort.jpg)

```python
def bubble_sort(A):
    n = len(A)
    for i in range(n - 1):            # pass i + 1
        for j in range(n - 1 - i):    # neighbours A[j], A[j + 1]
            if A[j] > A[j + 1]:
                A[j], A[j + 1] = A[j + 1], A[j]
```

> [see] One pass of bubble sort on [5, 1, 4, 2, 8]
> | Compare | Swap? | List after |
> | --- | --- | --- |
> | 5, 1 | yes | [1, 5, 4, 2, 8] |
> | 5, 4 | yes | [1, 4, 5, 2, 8] |
> | 5, 2 | yes | [1, 4, 2, 5, 8] |
> | 5, 8 | no | [1, 4, 2, 5, 8] |
> <->
> 5 is carried right until it meets the larger 8; then 8 is carried to the end. After pass 1 the largest key, **8, is in its final position**. The front, [1, 4, 2], is not sorted yet.

![A long trough holding stones of mixed sizes; the largest stone is rolled to the far right end over its neighbours one by one.](assets/teach-trough.jpg)

**Why the largest key reaches the end.** Once the pass meets the largest key, every comparison after that has the largest key on the left, so every one of them swaps it one place right. The second pass does the same for the second largest key, and so on. **After $k$ passes, the last $k$ positions hold the $k$ largest keys in their final positions.**

> [check 5]
> What is the list after **one** pass of `bubble_sort` on [3, 1, 4, 2]?
> (a) [1, 2, 3, 4]  (b) [3, 1, 2, 4]  (c) [1, 3, 4, 2]  (d) [1, 3, 2, 4]

> [check 6]
> `bubble_sort` has done 2 passes on a list of 6 keys. Which positions surely hold their final keys?
> (a) the first two  (b) the last two  (c) the middle two  (d) no position yet

**How many comparisons?** Pass $i+1$ compares the neighbours $A[j],A[j+1]$ for $j=0,\dots,n-2-i$: that is $n-1-i$ comparisons, one fewer each pass, because the settled end is not compared again.

> [look] All the comparisons of `bubble_sort` on $n$ keys
> $$\begin{aligned}&\text{pass }1,2,\dots,n-1 &&\text{outer loop}\\ &(n-1)+(n-2)+\dots+1 &&n-1-i\text{ per pass}\\ &=\tfrac{(n-1)n}{2} &&\text{sum } 1+\dots+m=\tfrac{m(m+1)}{2}\end{aligned}$$
> With $n=5$: $4+3+2+1=10$. The count does not depend on the keys; only the number of swaps does.

> [check 7]
> With $n=6$ keys, how many comparisons does pass 3 of `bubble_sort` make?
> (a) 3  (b) 5  (c) 4  (d) 6

> [check 8 msq]
> One pass of `bubble_sort` is run on [4, 1, 3, 2]. Which statements are true afterwards?
> (a) 4 is at the last position  (b) the list is now sorted  (c) 1 is at the first position  (d) exactly three swaps were made

Cormen's version (Problem 2-2) runs its inner loop from the right end to the left and carries the **smallest** key to the **front** in each pass. It is the mirror image of the version above: after $k$ passes the first $k$ positions are final. Read the code an exam gives to see which end it settles.

#### Check answers · Sorting, swaps and passes

1. **(c)** Each key is at most the next: $2\le5\le5\le9$.
2. **(b)** `A[0]` becomes 9 and `A[2]` becomes 7.
3. **(a)** `range(5)` gives `i = 0, 1, 2, 3, 4`: five passes.
4. **(d)** 3 is at the last position in both lists; 2 and 1 must exchange.

### Insertion sort grows a sorted prefix

**Insertion sort** ==takes the next key and moves it left, past every larger key, into its place in the sorted prefix.== Cormen compares it with sorting a hand of playing cards: take one card at a time from the table and insert it into the right place among the cards already in the hand. Goodrich's Python code:

![A hand holds a fan of ordered playing cards and slides one new card into the gap where it belongs.](assets/term-cues/insertion-sort.jpg)

```python
def insertion_sort(A):
    for k in range(1, len(A)):        # pass k
        cur = A[k]                    # the key to insert
        j = k
        while j > 0 and A[j - 1] > cur:
            A[j] = A[j - 1]           # shift a larger key right
            j -= 1
        A[j] = cur
```

![Two hands: the left holds a neat fan of ordered cards, the right slides one more card into its place inside the fan.](assets/teach-cards.jpg)

> [see] Insertion sort on [5, 2, 4, 6, 1, 3] (Cormen, Figure 2.2)
> | Pass | Key inserted | List after the pass |
> | --- | --- | --- |
> | 1 | 2 | [2, 5, 4, 6, 1, 3] |
> | 2 | 4 | [2, 4, 5, 6, 1, 3] |
> | 3 | 6 | [2, 4, 5, 6, 1, 3] |
> | 4 | 1 | [1, 2, 4, 5, 6, 3] |
> | 5 | 3 | [1, 2, 3, 4, 5, 6] |
> <->
> After pass $k$ the first $k+1$ keys are sorted **among themselves**. They are not final: in pass 4 the key 1 pushes 2, 4, 5 and 6 one place right.

**The invariant (Cormen).** At the start of pass $k$, `A[0..k-1]` holds the keys that were first in positions `0..k-1`, now in sorted order. So after $k$ passes the sorted prefix has $k+1$ keys, and the keys to its right are **untouched**. A small key that is still to the right will later move every key of the prefix that is larger than it.

> [check 9]
> What is the list after **one** pass of `insertion_sort` on [8, 3, 5, 1]?
> (a) [3, 5, 8, 1]  (b) [3, 8, 5, 1]  (c) [1, 3, 5, 8]  (d) [8, 3, 1, 5]

> [check 10]
> After **two** passes, `insertion_sort` turns [8, 3, 5, 1] into [3, 5, 8, 1]. Is 8 in its final position?
> (a) yes, it is the largest  (b) yes, the prefix is sorted  (c) no, 1 still moves it  (d) no, 8 moves to the front

> [check 11]
> In pass 3, `insertion_sort` inserts the key 1 into [3, 5, 8, 1]. How many keys does it shift right?
> (a) 1  (b) 2  (c) 0  (d) 3

> [check 12 msq]
> `insertion_sort` has done $k$ passes on a list of $n>k+1$ keys. Which statements are always true?
> (a) `A[0..k]` is sorted among itself  (b) `A[0..k-1]` holds the $k$ smallest keys  (c) the keys after `A[k]` are untouched  (d) the last $k$ keys are in final place

#### Check answers · Bubble sort carries the largest to the end

5. **(d)** 3, 1 swap; 3, 4 stay; 4, 2 swap: [1, 3, 2, 4].
6. **(b)** Each pass settles one more key at the end.
7. **(a)** $n-1-i$ with $i=2$: $6-1-2=3$.
8. **(a), (c), (d)** [4, 1, 3, 2] → [1, 4, 3, 2] → [1, 3, 4, 2] → [1, 3, 2, 4]: three swaps, and 3, 2 are still out of order, so (b) is false.

### Selection sort fixes one position per pass

**Selection sort** (Cormen, Exercise 2.2-2) ==finds the smallest key of the unsettled part and swaps it into the first unsettled position.== Pass 1 puts the smallest key at `A[0]`, pass 2 puts the second smallest at `A[1]`, and so on.

![Tongs pick the smallest pebble out of a mixed heap and place it in the first empty slot at the left of a row of slots.](assets/term-cues/selection-sort.jpg)

```python
def selection_sort(A):
    n = len(A)
    for i in range(n - 1):            # pass i + 1
        m = i                         # index of the smallest so far
        for j in range(i + 1, n):
            if A[j] < A[m]:
                m = j
        A[i], A[m] = A[m], A[i]       # one swap per pass
```

![Tongs lift the smallest pebble from a heap into the leftmost empty slot; two slots on the left already hold small pebbles.](assets/teach-tongs.jpg)

> [see] Selection sort on [64, 25, 12, 22, 11]
> | Pass | Smallest of the rest | List after the pass |
> | --- | --- | --- |
> | 1 | 11 | [11, 25, 12, 22, 64] |
> | 2 | 12 | [11, 12, 25, 22, 64] |
> | 3 | 22 | [11, 12, 22, 25, 64] |
> | 4 | 25 | [11, 12, 22, 25, 64] |
> <->
> **After $k$ passes the first $k$ positions hold the $k$ smallest keys in their final positions.** The rest is in any order. Pass 4 swaps 25 with itself.

It needs only $n-1$ passes: when the first $n-1$ keys are the $n-1$ smallest, in order, the one key left is the largest, and it is already at the end.

> [check 13]
> What is the list after **one** pass of `selection_sort` on [6, 2, 9, 1]?
> (a) [2, 6, 9, 1]  (b) [1, 6, 9, 2]  (c) [1, 2, 9, 6]  (d) [6, 2, 1, 9]

> [check 14]
> How many swaps does one pass of `selection_sort` make?
> (a) exactly one  (b) one per larger key  (c) none at all  (d) one per comparison

> [check 15]
> For every list of at least 2 keys, which algorithm surely puts the **smallest** key at `A[0]` in its **first** pass?
> (a) `bubble_sort`  (b) `insertion_sort`  (c) all three of them  (d) `selection_sort`

**Is the list sorted after exactly $k$ passes?** Run the $k$ passes by hand and look. The invariants tell you where to look first: bubble sort has settled only the **end**, selection sort only the **front**, and insertion sort has sorted only the **first $k+1$** keys and left the rest untouched.

> [check 16]
> `selection_sort` has done 2 passes on [3, 1, 2, 5, 4] and gives [1, 2, 3, 5, 4]. What is still out of order?
> (a) 3 and 1  (b) 2 and 3  (c) 5 and 4  (d) nothing at all

> [card] What one pass does, and what $k$ passes settle
> 1. **A pass is one run of the outer loop.** Stop after the $k$-th run and look. Example: `for i in range(n - 1)` makes $n-1$ passes.
> 2. **Bubble sort: neighbours, left to right.** After $k$ passes the last $k$ keys are the largest, in final place. Example: one pass on [5, 1, 4, 2, 8] gives [1, 4, 2, 5, 8].
> 3. **Insertion sort: insert the next key into the prefix.** After $k$ passes `A[0..k]` is sorted among itself; the rest is untouched. Example: two passes on [8, 3, 5, 1] give [3, 5, 8, 1].
> 4. **Selection sort: swap the smallest of the rest to the front.** After $k$ passes the first $k$ keys are the smallest, in final place. Example: one pass on [6, 2, 9, 1] gives [1, 2, 9, 6].
> 5. **Comparisons of bubble sort: $(n-1)+(n-2)+\dots+1$.** Example: $n=5$ gives 10.

#### Check answers · Insertion sort grows a sorted prefix

9. **(b)** Pass 1 inserts 3 before 8: [3, 8, 5, 1].
10. **(c)** The key 1 will push 3, 5 and 8 one place right; 8 ends at the last position.
11. **(d)** 8, 5 and 3 are all larger than 1, so all three shift right.
12. **(a), (c)** The prefix is sorted among itself, and the keys after it are not touched yet. (b) fails for [8, 3, 5, 1]: after one pass `A[0]` is 3, not the smallest key 1. (d) is the bubble-sort promise.

## Practice

> [card] What one pass does, and what $k$ passes settle
> 1. **A pass is one run of the outer loop.** Example: `for i in range(n - 1)` makes $n-1$ passes.
> 2. **Bubble sort: neighbours, left to right.** Example: one pass on [5, 1, 4, 2, 8] gives [1, 4, 2, 5, 8].
> 3. **Insertion sort: insert the next key into the prefix.** Example: two passes on [8, 3, 5, 1] give [3, 5, 8, 1].
> 4. **Selection sort: swap the smallest of the rest to the front.** Example: one pass on [6, 2, 9, 1] gives [1, 2, 9, 6].
> 5. **Comparisons of bubble sort: $(n-1)+(n-2)+\dots+1$.** Example: $n=5$ gives 10.

1. [MCQ] `insertion_sort` (as in the reading) is run on the list [31, 41, 59, 26, 41, 58]. What is the list after exactly **three** passes of its outer loop?
   (A) [26, 31, 41, 41, 59, 58]
   (B) [26, 31, 41, 59, 41, 58]
   (C) [31, 41, 26, 59, 41, 58]
   (D) [26, 31, 41, 41, 58, 59]
   Answer: B
   Solution: **Invariant.** After $k$ passes the first $k+1$ keys are sorted among themselves and the rest is untouched. **Pass 1** inserts 41 after 31: no change. **Pass 2** inserts 59: no change. **Pass 3** inserts 26: it is smaller than 59, 41 and 31, so they shift right, and 26 goes to the front: [26, 31, 41, 59, 41, 58]. The keys 41 and 58 at the end are not touched yet. Answer **(B)** (Cormen, Exercise 2.1-1 data). (A) is the list after pass 4, and (D) is the sorted list.
2. [NAT] The function `bubble_sort` of the reading (with no early stop) is run on a list of 8 numbers. The total number of comparisons `A[j] > A[j + 1]` that it makes is ______ .
   Answer: 28
   Solution: **Comparisons per pass.** Pass $i+1$ makes $n-1-i$ comparisons, for $i=0,\dots,n-2$. **Sum.** With $n=8$: $7+6+5+4+3+2+1=\tfrac{7\cdot8}{2}=\mathbf{28}$. The count does not depend on the order of the keys, because this version always runs every pass in full.
3. [MSQ] Each of `bubble_sort`, `insertion_sort` and `selection_sort` (as in the reading) is run on its own copy of the list [2, 6, 3, 1, 5] and stopped after exactly **two** passes of its outer loop. Which of the following statements is/are correct?
   (A) Bubble sort gives [2, 1, 3, 5, 6]
   (B) Insertion sort gives [2, 3, 6, 1, 5]
   (C) Selection sort gives [1, 2, 3, 5, 6]
   (D) None of the three lists is sorted
   Answer: A, B, D
   Solution: **Bubble sort.** Pass 1: (2, 6) stay; (6, 3) swap; (6, 1) swap; (6, 5) swap: [2, 3, 1, 5, 6]. Pass 2: (2, 3) stay; (3, 1) swap; (3, 5) stay: [2, 1, 3, 5, 6]. (A) holds. **Insertion sort.** Pass 1 inserts 6: no change. Pass 2 inserts 3 between 2 and 6: [2, 3, 6, 1, 5]. (B) holds. **Selection sort.** Pass 1 swaps the smallest, 1, into `A[0]`: [1, 6, 3, 2, 5]. Pass 2 swaps the smallest of the rest, 2, into `A[1]`: [1, 2, 3, 6, 5]. So (C) is false, and 6, 5 is still out of order. **None is sorted:** (D) holds. Answer **(A), (B), (D)**.
4. [MCQ] Consider the sorting algorithms (i) bubble sort, (ii) insertion sort and (iii) selection sort, as in the reading. Which one among the following choices sorts the list [5, 1, 2, 3, 4] in increasing order after **exactly one** pass?
   (A) (ii) only
   (B) (i) and (iii) only
   (C) (iii) only
   (D) (i) only
   Answer: D
   Solution: **Bubble sort** carries the largest key to the end in one pass: 5 is swapped past 1, 2, 3 and 4, giving [1, 2, 3, 4, 5], sorted. **Insertion sort** pass 1 inserts 1 before 5: [1, 5, 2, 3, 4], not sorted. **Selection sort** pass 1 swaps the smallest key, 1, with `A[0]` = 5: [1, 5, 2, 3, 4], not sorted. Only (i). Answer **(D)**.

#### Check answers · Selection sort fixes one position per pass

13. **(c)** The smallest key, 1, is swapped with `A[0]` = 6: [1, 2, 9, 6].
14. **(a)** The inner loop only finds the index; the swap is done once, after it.
15. **(d)** Selection sort swaps the smallest into `A[0]`. Bubble sort carries the largest to the end; insertion sort only orders the first two keys.
16. **(c)** The first two positions are final (1, 2); 3 is in place by chance; 5 and 4 still need a swap.
