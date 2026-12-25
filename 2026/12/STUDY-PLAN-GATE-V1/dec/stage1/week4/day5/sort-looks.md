# How often a sort looks

## Previous-year question

Consider the problem of sorting the given array in ascending order:

```text
P = [1, 2, 3, 5, 4]
```

Consider two sorting algorithms Bubble Sort (BS) and Insertion Sort (IS).

Let `N1` be the total number of comparisons done by BS on the elements of `P` and `N2` be the total number of comparisons done by IS on the elements of `P`.

Which of the following options is/are correct?

- (A) `N1` = 10, `N2` = 4
- (B) `N1` > `N2`
- (C) IS on `P` will perform only one swap
- (D) Both BS and IS on `P` will make at least one unnecessary comparison (i.e., comparing elements that are already in correct order)

## Reading

### A look and a move

An array holds its *keys* (here: numbers) at the positions 0, 1, 2, and so on. To sort in *ascending order* means: the smallest key first, the largest key last. A sort does two kinds of work. It looks at keys, and it moves keys.

A **key comparison** ==puts two keys of the array beside each other and asks which one is larger.== A test of a position, such as `j > 0`, is not a key comparison.

![A balance with a small block on the left pan and a big block on the right pan.](assets/term-cues/key-comparison.jpg)

> [check 1]
> Which line holds a key comparison of the array `A`?
> (a) `j = j + 1`  (b) `if A[j] > A[j + 1]:`  (c) `while j < n:`  (d) `n = len(A)`

> [twin 1]
> Which line holds a key comparison of the array `A`?
> (a) `for i in range(n):`  (b) `while j > 0:`  (c) `if A[j - 1] > A[j]:`  (d) `return A`
> Answer: **(c)** Only this line puts two keys side by side. The other lines work with positions or with the whole array.

A **swap** ==exchanges two keys. Here the two keys always stand side by side.== A pair of neighbours needs a swap when its left key is larger.

![A tall block and a short block change places along two arrows.](assets/term-cues/swap.jpg)

A **needless comparison** ==looks at two keys that are already in the right order, so no swap follows.== Its result was not known before, so the algorithm cannot simply leave it out. But it moves nothing.

![A short block and a tall block in rising order; a magnifying glass is held over them.](assets/term-cues/needless-comparison.jpg)

> [check 2]
> The array is [2, 6, 4, 9]. How many of its three pairs of neighbours are already in ascending order?
> (a) 0  (b) 1  (c) 3  (d) 2

> [twin 2]
> The array is [5, 1, 7, 8, 3]. How many of its four pairs of neighbours are already in ascending order?
> (a) 2  (b) 1  (c) 3  (d) 4
> Answer: **(a)** 1, 7 and 7, 8 rise. 5, 1 and 8, 3 fall.

How many swaps are needed? Each swap of neighbours puts right exactly one pair of keys that is in the wrong order. So the number of swaps is the number of pairs in which the larger key stands somewhere to the left of the smaller one.

> [see] Count the wrong pairs of [1, 4, 3, 2]
> | Key | Larger keys on its left | Number |
> | --- | --- | --- |
> | 1 | none | 0 |
> | 4 | none | 0 |
> | 3 | 4 | 1 |
> | 2 | 4, 3 | 2 |
> <->
> Three wrong pairs: (4, 3), (4, 2) and (3, 2). So **3** swaps of neighbours sort this array, in bubble sort and in insertion sort.

> [check 3]
> How many swaps of neighbours does it take to sort [1, 2, 5, 3, 4]?
> (a) 2  (b) 1  (c) 3  (d) 4

> [twin 3]
> How many swaps of neighbours does it take to sort [4, 1, 2, 3]?
> (a) 1  (b) 3  (c) 2  (d) 6
> Answer: **(b)** The 4 stands on the left of 1, 2 and 3: three wrong pairs.

An array is **nearly sorted** when ==only a few pairs of its keys are in the wrong order.== For such an array a good method should do little work. We now count how often two methods look.

![Six blocks rise like stairs, but the last two have changed places.](assets/term-cues/nearly-sorted.jpg)

### Bubble sort looks at every pair

A **bubble pass** ==goes from left to right, compares each pair of neighbours, and swaps the pair when its left key is larger.== At the end of the pass the largest key stands at the right end.

![Five blocks in a row; a frame stands around the first two and moves one block further each time.](assets/term-cues/bubble-pass.jpg)

> [see] One bubble pass over [4, 2, 5, 1]
> | Look at | Swap? | Array |
> | --- | --- | --- |
> | 4, 2 | yes | [2, 4, 5, 1] |
> | 4, 5 | no | [2, 4, 5, 1] |
> | 5, 1 | yes | [2, 4, 1, 5] |
> <->
> Four keys have three pairs of neighbours, so the pass has **3** comparisons. The number of swaps depends on the keys. The number of comparisons does not.

> [check 4]
> One pass goes over an array of 7 keys. How many key comparisons does it make?
> (a) 7  (b) 21  (c) 6  (d) 5

> [twin 4]
> One pass goes over an array of 9 keys. How many key comparisons does it make?
> (a) 9  (b) 36  (c) 7  (d) 8
> Answer: **(d)** 9 keys stand in a row and have 8 pairs of neighbours.

The largest key is at its place now. So the next pass can leave out the right end. This gives the **shrinking pass**: ==each new pass has one comparison less than the pass before it.==

![Four strips under one another; each one is a little shorter.](assets/term-cues/shrinking-pass.jpg)

> [look] All comparisons of bubble sort
> $$\begin{aligned}&\qa{n-1} &&\text{first pass}\\ &\qb{n-2} &&\text{second pass}\\ &\dots,\ \qc{1} &&\text{last pass}\\ &\qa{(n-1)}+\qb{(n-2)}+\dots+\qc{1}=\qd{\tfrac{n(n-1)}{2}} &&\text{add all passes}\end{aligned}$$
> <->
> ![Rows of 3, 2 and 1 arcs over four keys.](assets/setup-passes.png)
> <#>
> For $n=4$: [[a:3]] + [[b:2]] + [[c:1]] = [[d:6]].
>
> This is the number of **all pairs** of $n$ keys. Without a stop rule it is the same for every array of this length, sorted or not.

> [check 5]
> Bubble sort without a stop rule sorts 6 keys. How many key comparisons does it make in total?
> (a) 5  (b) 15  (c) 30  (d) 36

> [twin 5]
> Bubble sort without a stop rule sorts 7 keys. How many key comparisons does it make in total?
> (a) 21  (b) 6  (c) 42  (d) 28
> Answer: **(a)** $6+5+4+3+2+1=\frac{7\cdot6}{2}=21$.

Many programs add a stop rule. The **early stop** says: ==when a whole pass makes no swap, the array is sorted, so stop.== The last pass, the one without a swap, must still be done. Only this pass shows that nothing is left to do.

![Five blocks rise like stairs; a stop paddle stands at the right.](assets/term-cues/early-stop.jpg)

> [check 6]
> Bubble sort with the early stop gets [1, 2, 3, 4, 5, 6]. How many key comparisons does it make?
> (a) 0  (b) 15  (c) 6  (d) 5

> [twin 6]
> Bubble sort with the early stop gets [1, 2, 3, 4, 5, 6, 7, 8]. How many key comparisons does it make?
> (a) 1  (b) 7  (c) 8  (d) 28
> Answer: **(b)** One pass of 7 comparisons, without a swap. Then it stops.

> [check 7]
> Bubble sort with the early stop gets [2, 1, 3, 4, 5]. How many key comparisons does it make?
> (a) 7  (b) 4  (c) 10  (d) 5

> [twin 7]
> Bubble sort with the early stop gets [1, 3, 2, 4, 5, 6]. How many key comparisons does it make?
> (a) 5  (b) 15  (c) 9  (d) 6
> Answer: **(c)** The first pass has 5 comparisons and one swap. The second pass has 4 and no swap. $5+4=9$.

#### Check answers · A look and a move

1. **(b)** Only this line puts two keys side by side. The other lines work with positions or with the length.
2. **(d)** 2, 6 and 4, 9 rise. 6, 4 falls.
3. **(a)** The 5 stands on the left of 3 and of 4: two wrong pairs.

### Insertion sort looks until it can stop

**Insertion by swaps** ==takes the next key and swaps it to the left, one place at a time, as long as the key on its left is larger.== The keys on its left are already sorted among themselves.

![Four blocks rise like stairs; a short fifth block jumps to the left over two taller blocks.](assets/term-cues/insertion-by-swaps.jpg)

Every swap comes from one comparison. After the last swap there is usually one comparison more. The **stopping comparison** ==finds a key on the left that is not larger, and ends the insertion of this key.== There is no stopping comparison when the key goes all the way to the left end: nothing is left to look at.

![A block touches a shorter block on its left and stops there.](assets/term-cues/stopping-comparison.jpg)

![A block slides past one taller block and stops at a shorter one.](assets/teach-stop.jpg)

> [see] Insert the last key into the sorted keys on its left
> | Array | Looks at | Swaps |
> | --- | --- | --- |
> | [2, 5, 8, **4**] | 8, 5, 2 | 2 |
> | [2, 5, 8, **9**] | 8 | 0 |
> | [2, 5, 8, **1**] | 8, 5, 2 | 3 |
> <->
> **4:** two swaps and one stopping comparison (with 2): 3 looks. **9:** only the stopping comparison: 1 look. **1:** three swaps, then the left end: 3 looks.

> [check 8]
> Insertion sort inserts the last key of [2, 5, 8, 9, 6]. How many key comparisons does this take?
> (a) 2  (b) 4  (c) 3  (d) 1

> [twin 8]
> Insertion sort inserts the last key of [1, 3, 4, 7, 8]. How many key comparisons does this take?
> (a) 1  (b) 0  (c) 4  (d) 5
> Answer: **(a)** 8 is compared with 7. The 7 is not larger, so this insertion ends at once.

> [check 9]
> Insertion sort inserts the last key of [3, 5, 6, 9, 1]. How many key comparisons does this take?
> (a) 3  (b) 5  (c) 1  (d) 4

> [twin 9]
> Insertion sort inserts the last key of [4, 5, 7, 8, 9, 2]. How many key comparisons does this take?
> (a) 6  (b) 4  (c) 5  (d) 1
> Answer: **(c)** 2 is smaller than all five keys on its left. After five swaps it is at the left end, and there is no stopping comparison.

The first key has nothing on its left, so insertion sort starts with the second key. Add the comparisons of all insertions to get the total.

> [check 10]
> Insertion sort gets the sorted array [1, 2, 3, 4, 5, 6, 7, 8]. How many key comparisons does it make in total?
> (a) 8  (b) 7  (c) 28  (d) 0

> [twin 10]
> Insertion sort gets a sorted array of 12 different keys. How many key comparisons does it make in total?
> (a) 12  (b) 0  (c) 66  (d) 11
> Answer: **(d)** Each of the 11 keys after the first one needs exactly one stopping comparison.

> [check 11]
> Insertion sort gets [1, 3, 5, 2]. How many key comparisons does it make in total?
> (a) 3  (b) 4  (c) 5  (d) 6

> [twin 11]
> Insertion sort gets [3, 1, 4, 2]. How many key comparisons does it make in total?
> (a) 3  (b) 5  (c) 6  (d) 4
> Answer: **(b)** 1 looks at 3 (one). 4 looks at 3 (one). 2 looks at 4, 3 and 1 (three). $1+1+3=5$.

> [check 12]
> Insertion sort gets [5, 4, 3, 2, 1]. How many key comparisons does it make in total?
> (a) 10  (b) 4  (c) 14  (d) 20

> [twin 12]
> Insertion sort gets [6, 5, 4, 3, 2, 1]. How many key comparisons does it make in total?
> (a) 5  (b) 20  (c) 30  (d) 15
> Answer: **(d)** Each key goes to the left end: $1+2+3+4+5=15$, all pairs.

> [graph] looks Comparisons against the number of keys

> [check 13 msq]
> Both methods get the sorted array [1, 2, 3, 4, 5, 6]. Which statements are true?
> (a) Insertion sort makes 5 key comparisons.  (b) Bubble sort without a stop rule makes 15 key comparisons.  (c) Bubble sort with the early stop makes 10 key comparisons.  (d) Insertion sort makes at least one swap.

> [twin 13]
> Both methods get the array [4, 3, 2, 1]. Which statements are true?
> (a) Insertion sort makes only 3 swaps.  (b) Insertion sort makes 6 key comparisons.  (c) Bubble sort without a stop rule makes 6 swaps.  (d) Bubble sort without a stop rule makes 4 key comparisons.
> Answer: **(b), (c)** All 6 pairs are in the wrong order, so each method makes 6 swaps. Insertion sort needs $1+2+3=6$ comparisons, and bubble sort always makes 6.

> [check 14]
> A shelf holds 20 books in order, but the last two have changed places. You put them right by insertion sort. How many comparisons of two books do you make?
> (a) 19  (b) 21  (c) 190  (d) 20

> [twin 14]
> A shelf holds 30 books in order, but the **first** two have changed places. You put them right by insertion sort. How many comparisons of two books do you make?
> (a) 30  (b) 435  (c) 29  (d) 31
> Answer: **(c)** The second book looks at the first one, swaps, and is at the left end: one comparison. Each of the other 28 books needs one: together 29.

```python
# count the comparisons of both methods: change the array and run it again
def insertion(A):
    A, looks, swaps = A[:], 0, 0
    for i in range(1, len(A)):
        j = i
        while j > 0:
            looks += 1                      # one key comparison
            if A[j - 1] <= A[j]:
                break                       # the stopping comparison
            A[j - 1], A[j] = A[j], A[j - 1]
            swaps, j = swaps + 1, j - 1
    return looks, swaps

def bubble(A, early_stop):
    A, looks = A[:], 0
    for last in range(len(A) - 1, 0, -1):
        swapped = False
        for j in range(last):
            looks += 1
            if A[j] > A[j + 1]:
                A[j], A[j + 1], swapped = A[j + 1], A[j], True
        if early_stop and not swapped:
            break
    return looks

A = [2, 1, 3, 4, 6, 5]
print("insertion sort (looks, swaps):", insertion(A))
print("bubble sort, no stop rule:", bubble(A, False), " with the early stop:", bubble(A, True))
```

#### Check answers · Bubble sort looks at every pair

4. **(c)** 7 keys stand in a row and have 6 pairs of neighbours.
5. **(b)** $5+4+3+2+1=\frac{6\cdot5}{2}=15$.
6. **(d)** One pass of 5 comparisons, without a swap. Then it stops.
7. **(a)** The first pass has 4 comparisons and one swap. The second pass has 3 and no swap. $4+3=7$.

## Practice

1. [NAT] Insertion sort (by swaps of neighbours, from left to right) sorts [3, 1, 4, 2, 5] in ascending order. The total number of comparisons between two keys is ______ .
   Answer: 6
   Solution: **1** looks at 3: one comparison, left end. **4** looks at 3: one. **2** looks at 4, 3 and 1: three. **5** looks at 4: one. **Together.** $1+1+3+1=\mathbf{6}$.
1b. [NAT] Insertion sort (by swaps of neighbours, from left to right) sorts [2, 5, 1, 3, 4] in ascending order. The total number of comparisons between two keys is ______ .
   Answer: 7
   Solution: **5** looks at 2: one comparison. **1** looks at 5 and 2: two, left end. **3** looks at 5 and 2: two. **4** looks at 5 and 3: two. **Together.** $1+2+2+2=\mathbf{7}$.
2. [NAT] Bubble sort makes passes from left to right. Each pass leaves out the keys that are already at their place at the right end, and the sort stops after a pass without a swap. For [2, 3, 1, 4, 5] the total number of comparisons between two keys is ______ .
   Answer: 9
   Solution: **Pass 1:** 4 comparisons, one swap: [2, 1, 3, 4, 5]. **Pass 2:** 3 comparisons, one swap: [1, 2, 3, 4, 5]. **Pass 3:** 2 comparisons, no swap: stop. **Together.** $4+3+2=\mathbf{9}$. The array is sorted after pass 2, but only pass 3 shows it.
2b. [NAT] Bubble sort makes passes from left to right. Each pass leaves out the keys that are already at their place at the right end, and the sort stops after a pass without a swap. For [1, 3, 4, 2, 5, 6] the total number of comparisons between two keys is ______ .
   Answer: 12
   Solution: **Pass 1:** 5 comparisons, one swap: [1, 3, 2, 4, 5, 6]. **Pass 2:** 4 comparisons, one swap: [1, 2, 3, 4, 5, 6]. **Pass 3:** 3 comparisons, no swap: stop. **Together.** $5+4+3=\mathbf{12}$.
3. [MSQ] $N_1$ is the number of key comparisons of bubble sort without a stop rule on Q = [1, 2, 4, 3, 5, 6], and $N_2$ is the number of key comparisons of insertion sort on Q. Which of the following statements is/are correct?
   (A) $N_1=15$ and $N_2=6$
   (B) Insertion sort on Q performs exactly one swap
   (C) $N_1=N_2$
   (D) In insertion sort on Q every comparison is followed by a swap
   Answer: A, B
   Solution: **Bubble sort.** $\frac{6\cdot5}{2}=15$. **Insertion sort.** 2: one; 4: one; 3 looks at 4 and 2: two; 5: one; 6: one: together 6. (A) is true and (C) is false. **(B)** Only the pair (4, 3) is wrong: true. **(D)** 6 comparisons, but one swap: false. Answer **(A), (B)**.
3b. [MSQ] $N_1$ is the number of key comparisons of bubble sort without a stop rule on Q = [2, 1, 3, 4], and $N_2$ is the number of key comparisons of insertion sort on Q. Which of the following statements is/are correct?
   (A) $N_1=6$ and $N_2=4$
   (B) $N_1=2N_2$
   (C) Insertion sort on Q performs exactly two swaps
   (D) In bubble sort on Q the second pass makes no swap
   Answer: B, D
   Solution: **Bubble sort.** $\frac{4\cdot3}{2}=6$. **Insertion sort.** 1 looks at 2 and is at the left end: one; 3: one; 4: one: together 3. (A) is false and (B) is true. **(C)** Only the pair (2, 1) is wrong: one swap, false. **(D)** The first pass gives [1, 2, 3, 4], so the second one has nothing to swap: true. Answer **(B), (D)**.
4. [MCQ] For which array does insertion sort make the largest number of key comparisons?
   (A) [5, 1, 2, 3, 4]
   (B) [2, 3, 4, 5, 1]
   (C) [5, 4, 3, 2, 1]
   (D) [1, 2, 3, 4, 5]
   Answer: C
   Solution: **(A)** 1 looks once; 2, 3 and 4 look twice each: 7. **(B)** 3, 4 and 5 look once each; 1 looks four times: 7. **(C)** $1+2+3+4=10$, all pairs. **(D)** 4. Answer **(C)**.
4b. [MCQ] For which array does insertion sort make the smallest number of key comparisons?
   (A) [4, 3, 2, 1]
   (B) [2, 1, 4, 3]
   (C) [1, 4, 3, 2]
   (D) [2, 1, 3, 4]
   Answer: D
   Solution: **(A)** $1+2+3=6$. **(B)** $1+1+2=4$. **(C)** $1+2+3=6$. **(D)** $1+1+1=3$. Answer **(D)**.

#### Check answers · Insertion sort looks until it can stop

8. **(c)** 6 looks at 9 and 8 (two swaps) and at 5, where it stops.
9. **(d)** 1 is smaller than all four keys on its left. After four swaps it is at the left end, and there is no stopping comparison.
10. **(b)** Each of the 7 keys after the first one needs exactly one stopping comparison.
11. **(c)** 3 looks at 1 (one). 5 looks at 3 (one). 2 looks at 5, 3 and 1 (three). $1+1+3=5$.
12. **(a)** Each key goes to the left end: $1+2+3+4=10$, all pairs.
13. **(a), (b)** Insertion sort needs one stopping comparison for each of 5 keys. The early stop would end bubble sort after its first pass, with 5 comparisons, not 10. No pair is wrong, so there is no swap.
14. **(d)** Each of the first 18 books after the first one needs one comparison. The last book looks at its neighbour, swaps, and looks once more: two. $18+2=20$.
