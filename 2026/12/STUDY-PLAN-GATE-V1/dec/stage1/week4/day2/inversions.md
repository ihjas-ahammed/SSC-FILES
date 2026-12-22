# Each swap undoes one wrong pair

## Previous-year question

Suppose that insertion sort is applied to the array

$$[1,\ 3,\ 5,\ 7,\ 9,\ 11,\ x,\ 15,\ 13]$$

and it takes exactly two swaps to sort the array. Select all possible values of $x$.

- (A) 10
- (B) 12
- (C) 14
- (D) 16

## Reading

### Insertion sort, one swap at a time

An *array* (a list) keeps its keys at the positions $0,1,2,\dots$ from left to right. To sort it means to put the keys in increasing order. An **adjacent swap** ==exchanges two keys that stand side by side.== No other key moves.

![A tall block and a short block side by side exchange places along two curved arrows.](assets/term-cues/adjacent-swap.jpg)

> [check 1]
> In $[2,7,5]$, swap the keys at positions 1 and 2. What is the new list?
> (a) $[7,2,5]$  (b) $[2,5,7]$  (c) $[5,7,2]$  (d) $[2,7,5]$

> [twin 1]
> In $[9,4,6]$, swap the keys at positions 0 and 1. What is the new list?
> (a) $[9,6,4]$  (b) $[6,4,9]$  (c) $[4,9,6]$  (d) $[4,6,9]$
> Answer: **(c)** $[4,9,6]$: the keys 9 and 4 exchange places and 6 stays.

A **sorted prefix** is ==the first part of the list when its keys already stand in increasing order.== The keys after it can stand in any order.

![Six blocks: the left four rise like stairs, the right two are out of order.](assets/term-cues/sorted-prefix.jpg)

> [check 2]
> How many keys are in the longest sorted prefix of $[1,4,6,3,8]$?
> (a) 3  (b) 5  (c) 2  (d) 4

> [twin 2]
> How many keys are in the longest sorted prefix of $[2,5,7,9,4]$?
> (a) 5  (b) 3  (c) 2  (d) 4
> Answer: **(d)** 2, 5, 7, 9 rise, and then 4 is smaller than 9.

Insertion sort makes the sorted prefix one key longer in each pass. An **insertion step** ==takes the first key after the sorted prefix and swaps it left, one place at a time, until the key on its left is not larger.==

![A row of rising blocks; a short copper block at the right end moves left past two taller blocks.](assets/term-cues/insertion-step.jpg)

> [see] Insert 4 into the sorted prefix [2, 5, 8]
> | Compare | Swap? | List |
> | --- | --- | --- |
> | 8 and 4 | yes | $[2,5,4,8]$ |
> | 5 and 4 | yes | $[2,4,5,8]$ |
> | 2 and 4 | no | $[2,4,5,8]$ |
> <->
> The key 4 passed the **two** keys that are larger than 4. Two larger keys, two swaps.

> [check 3]
> The sorted prefix is $[2,5,8,9]$ and the next key is 4. How many swaps does this insertion step make?
> (a) 1  (b) 2  (c) 4  (d) 3

> [twin 3]
> The sorted prefix is $[1,3,6,7]$ and the next key is 5. How many swaps does this insertion step make?
> (a) 4  (b) 2  (c) 1  (d) 3
> Answer: **(b)** The keys 6 and 7 are larger than 5, so 5 passes two keys.

This program counts the swaps. Change the list in the last lines and run it again.

```python
def insertion_sort(A):
    swaps = 0
    for k in range(1, len(A)):              # insert the key A[k]
        j = k
        while j > 0 and A[j - 1] > A[j]:    # the left key is larger
            A[j - 1], A[j] = A[j], A[j - 1]
            swaps += 1
            j -= 1
    return swaps

A = [4, 1, 3]
print(insertion_sort(A), "swaps:", A)
```

> [check 4]
> How many swaps does insertion sort make in total on $[3,1,2]$?
> (a) 1  (b) 3  (c) 2  (d) 0

> [twin 4]
> How many swaps does insertion sort make in total on $[3,2,1]$?
> (a) 3  (b) 2  (c) 1  (d) 0
> Answer: **(a)** 2 passes 3 (one swap), then 1 passes 3 and 2 (two swaps).

### Inversions count the swaps

You can find the number of swaps without running the algorithm. An **inversion** is ==a pair of keys in the wrong order: the key on the left is larger than the key on the right.== The two keys do not have to be neighbours.

![Four blocks; a taller one on the left and a shorter one on the right are joined by an arch.](assets/term-cues/inversion.jpg)

> [check 5]
> Which pair of keys in $[2,6,4]$ is an inversion?
> (a) 2 and 6  (b) 2 and 4  (c) 6 and 4  (d) no pair

> [twin 5]
> Which pair of keys in $[5,3,8]$ is an inversion?
> (a) 5 and 3  (b) 5 and 8  (c) 3 and 8  (d) no pair
> Answer: **(a)** 5 stands to the left of 3 and is larger.

The **inversion count** of a list is ==the number of all its inversions.== To count without missing one, go from left to right. For each key, count the **smaller keys to its right**, then add.

![A tall block with two shorter blocks to its right; two arrows join the tall block to each of them.](assets/term-cues/inversion-count.jpg)

> [see] The inversion count of [2, 3, 8, 6, 1]
> | Key | Smaller keys to its right | Count |
> | --- | --- | --- |
> | 2 | 1 | 1 |
> | 3 | 1 | 1 |
> | 8 | 6, 1 | 2 |
> | 6 | 1 | 1 |
> | 1 | none | 0 |
> <->
> The sum is $1+1+2+1+0=5$. Insertion sort makes exactly **5 swaps** on this list.

> [check 6]
> What is the inversion count of $[3,1,4,2]$?
> (a) 2  (b) 3  (c) 4  (d) 1

> [twin 6]
> What is the inversion count of $[4,2,1,3]$?
> (a) 2  (b) 3  (c) 5  (d) 4
> Answer: **(d)** 4 has three smaller keys to its right (2, 1, 3) and 2 has one (1): $3+1=4$.

**Why the two numbers are equal.** Insertion sort swaps two neighbours only when the left one is larger, that is, only when they are an inversion.

> [look] One swap removes exactly one inversion
> $$\begin{aligned}&\dots,\,p,\,q,\,\dots\quad p>q &&\text{neighbours, wrong order}\\ &\dots,\,q,\,p,\,\dots &&\text{after the swap}\\ &(p,q)\ \text{is now in order} &&\text{one inversion less}\\ &\text{all other pairs keep their order} &&\text{no other key moved}\\ &\text{swaps}=\text{inversion count} &&\text{it stops at }0\end{aligned}$$
> A sorted list has no inversion. Each swap lowers the count by 1. So the number of swaps is the count at the start.

![Five blocks in a row; two neighbours in the middle exchange places and the other three stay still.](assets/teach-swap.jpg)

Two special lists show the smallest and the largest counts. A **reversed list** ==stands in strictly decreasing order, so every pair is an inversion.== With $n$ keys there are $\tfrac{n(n-1)}{2}$ pairs, because the first key has $n-1$ keys to its right, the next has $n-2$, and so on.

![Five blocks that go down in height from left to right.](assets/term-cues/reversed-list.jpg)

> [check 7]
> How many swaps does insertion sort make on $[5,4,3,2,1]$?
> (a) 4  (b) 5  (c) 20  (d) 10

> [twin 7]
> How many swaps does insertion sort make on $[6,5,4,3,2,1]$?
> (a) 15  (b) 6  (c) 30  (d) 12
> Answer: **(a)** All pairs are inversions: $\tfrac{6\cdot5}{2}=15$.

A **nearly sorted list** ==has only a few inversions, so insertion sort needs only a few swaps.==

![Six blocks that rise like stairs, but the last two are exchanged.](assets/term-cues/nearly-sorted-list.jpg)

> [check 8]
> How many swaps does insertion sort make on $[1,2,3,4,6,5]$?
> (a) 1  (b) 2  (c) 5  (d) 6

> [twin 8]
> How many swaps does insertion sort make on $[1,3,2,4,6,5]$?
> (a) 1  (b) 6  (c) 2  (d) 4
> Answer: **(c)** The inversions are 3 with 2, and 6 with 5.

**Equal keys** are ==two keys with the same value; they are never an inversion==, because neither is larger. Insertion sort does not swap them.

![Two blocks of the same height with a level bar on both.](assets/term-cues/equal-keys.jpg)

> [check 9]
> What is the inversion count of $[2,5,5,3]$?
> (a) 3  (b) 2  (c) 1  (d) 4

> [twin 9]
> What is the inversion count of $[4,4,1,1]$?
> (a) 2  (b) 3  (c) 1  (d) 4
> Answer: **(d)** Each 4 has two smaller keys to its right: $2+2=4$. The pairs 4, 4 and 1, 1 are not inversions.

> [check 10 msq]
> Which statements about insertion sort with adjacent swaps are true?
> (a) the swaps equal the inversion count  (b) the start order makes no difference  (c) a sorted list needs no swaps  (d) one swap can remove two inversions

> [twin 10]
> Insertion sort runs on a list of 4 different keys. Which statements are true?
> (a) it makes at least 1 swap  (b) it makes at most 6 swaps  (c) it makes at most 4 swaps  (d) it makes 0 swaps when sorted
> Answer: **(b), (d)** The largest count is $\tfrac{4\cdot3}{2}=6$, for a reversed list. The smallest is 0, for a sorted list.

#### Check answers · Insertion sort, one swap at a time

1. **(b)** $[2,5,7]$: 7 and 5 exchange places and 2 stays.
2. **(a)** 1, 4, 6 rise, and then 3 is smaller than 6.
3. **(d)** The keys 5, 8 and 9 are larger than 4, so 4 passes three keys.
4. **(c)** 1 passes 3, then 2 passes 3: two swaps.

### An unknown key in the list

Now one key is a letter $x$, and the number of swaps is given. Split the inversion count into two parts.

1. **Pairs without $x$.** Count them once. They do not depend on $x$.
2. **Pairs with $x$.** These are the **larger keys to the left** of $x$ and the **smaller keys to the right** of $x$.

The second part changes only when $x$ moves past one of the other keys. So mark the other keys on a number line and test **one value in each gap**.

> [see] [2, 4, x, 9, 7]: the swaps for each place of x
> The pair 9, 7 is an inversion for every $x$: **1** fixed swap.
>
> | $x$ | Larger on the left | Smaller on the right | Total swaps |
> | --- | --- | --- | --- |
> | $x<2$ | 2, 4 | none | $1+2=3$ |
> | $2<x<4$ | 4 | none | $1+1=2$ |
> | $4<x<7$ | none | none | $1+0=1$ |
> | $7<x<9$ | none | 7 | $1+1=2$ |
> | $x>9$ | none | 9, 7 | $1+2=3$ |
> <->
> Two swaps are possible in **two** gaps: between 2 and 4, and between 7 and 9. The usual mistake is to find one gap and stop.

![A number line with the keys 2, 4, 7 and 9 marked; the gaps between them carry the totals 3, 2, 1, 2 and 3.](assets/setup-gaps.png)

![Eight blocks that rise like stairs; one short block near the right end hops left over exactly two taller blocks.](assets/teach-hop.jpg)

> [check 11]
> In $[1,6,x,8]$ let $x=3$. How many inversions contain $x$?
> (a) 0  (b) 2  (c) 3  (d) 1

> [twin 11]
> In $[2,5,7,x]$ let $x=4$. How many inversions contain $x$?
> (a) 1  (b) 2  (c) 3  (d) 0
> Answer: **(b)** The keys 5 and 7 stand to the left of 4 and are larger.

> [check 12]
> Insertion sort makes exactly **one** swap on $[3,5,x,10,8]$. Which value can $x$ have?
> (a) 4  (b) 9  (c) 7  (d) 12

> [twin 12]
> Insertion sort makes exactly **one** swap on $[2,6,x,11,9]$. Which value can $x$ have?
> (a) 7  (b) 4  (c) 10  (d) 13
> Answer: **(a)** The pair 11, 9 already gives one swap, so $x$ must be in order with all others: $6\le x\le9$. Only 7 fits.

> [check 13 msq]
> Insertion sort makes exactly **two** swaps on $[1,5,x,12,10]$. Which values can $x$ have?
> (a) 3  (b) 11  (c) 7  (d) 14

> [twin 13]
> Insertion sort makes exactly **two** swaps on $[2,6,x,13,9]$. Which values can $x$ have?
> (a) 7  (b) 4  (c) 1  (d) 11
> Answer: **(b), (d)** The pair 13, 9 gives one swap, so $x$ must add exactly one. $x=4$ has 6 on its left and $x=11$ has 9 on its right. $x=7$ adds 0 and $x=1$ adds 2.

> [card] Count swaps by counting wrong pairs
> 1. **An inversion is a larger key to the left of a smaller key.** Example: 6 and 4 in $[2,6,4]$.
> 2. **Swaps of insertion sort = inversion count.** Example: $[2,3,8,6,1]$ has 5 inversions, so 5 swaps.
> 3. **Count the smaller keys to the right of each key, then add.** Example: 8 in $[2,3,8,6,1]$ gives 2.
> 4. **Sorted: 0. Reversed: $\tfrac{n(n-1)}{2}$. Equal keys: no inversion.** Example: 5 reversed keys give 10.
> 5. **With an unknown $x$, count the fixed pairs first, then test every gap.** Example: $[2,4,x,9,7]$ has two swaps for $2<x<4$ and for $7<x<9$.

#### Check answers · Inversions count the swaps

5. **(c)** 6 stands to the left of 4 and is larger.
6. **(b)** 3 has two smaller keys to its right (1, 2) and 4 has one (2): $2+0+1=3$.
7. **(d)** All pairs are inversions: $\tfrac{5\cdot4}{2}=10$.
8. **(a)** Only the pair 6, 5 is in the wrong order.
9. **(b)** Each 5 has the smaller key 3 to its right. The pair 5, 5 is not an inversion.
10. **(a), (c)** Each swap removes exactly one inversion, so (a) is true and (d) is false. A sorted list has none, so (c) is true. The start order decides the count, so (b) is false.

## Practice

> [card] Count swaps by counting wrong pairs
> 1. **An inversion is a larger key to the left of a smaller key.** Example: 6 and 4 in $[2,6,4]$.
> 2. **Swaps of insertion sort = inversion count.** Example: $[2,3,8,6,1]$ has 5 inversions, so 5 swaps.
> 3. **Count the smaller keys to the right of each key, then add.** Example: 8 in $[2,3,8,6,1]$ gives 2.
> 4. **Sorted: 0. Reversed: $\tfrac{n(n-1)}{2}$. Equal keys: no inversion.** Example: 5 reversed keys give 10.
> 5. **With an unknown $x$, count the fixed pairs first, then test every gap.** Example: $[2,4,x,9,7]$ has two swaps for $2<x<4$ and for $7<x<9$.

1. [NAT] Insertion sort with adjacent swaps is applied to the array $[6,2,5,1,4]$. The total number of swaps is ______ .
   Answer: 7
   Solution: **Count the smaller keys to the right.** 6: 2, 5, 1, 4 gives 4. 2: 1 gives 1. 5: 1, 4 gives 2. 1: none. **Add.** $4+1+2+0=\mathbf{7}$.
1b. [NAT] Insertion sort with adjacent swaps is applied to the array $[5,3,6,2,1]$. The total number of swaps is ______ .
   Answer: 8
   Solution: **Count the smaller keys to the right.** 5: 3, 2, 1 gives 3. 3: 2, 1 gives 2. 6: 2, 1 gives 2. 2: 1 gives 1. **Add.** $3+2+2+1=\mathbf{8}$.
2. [MSQ] Insertion sort takes exactly **three** swaps to sort the array $[2,4,6,8,x,12,10]$. Which of the following values can $x$ have?
   (A) 5
   (B) 9
   (C) 11
   (D) 13
   Answer: A, D
   Solution: **Fixed pairs.** Only 12, 10 is an inversion: 1 swap. So $x$ must add exactly 2. **$x=5$:** 6 and 8 are larger on the left, so 2: total 3. **$x=9$:** adds 0, total 1. **$x=11$:** 10 is smaller on the right, adds 1, total 2. **$x=13$:** 12 and 10 are smaller on the right, adds 2, total 3. Answer **(A), (D)**.
2b. [MSQ] Insertion sort takes exactly **three** swaps to sort the array $[3,6,9,12,x,20,15]$. Which of the following values can $x$ have?
   (A) 10
   (B) 7
   (C) 22
   (D) 17
   Answer: B, C
   Solution: **Fixed pairs.** 20, 15 gives 1 swap, so $x$ must add 2. $x=10$ adds 1 (12). $x=7$ adds 2 (9, 12). $x=22$ adds 2 (20, 15). $x=17$ adds 1 (15). Answer **(B), (C)**.
3. [MCQ] Insertion sort with adjacent swaps is applied to an array of 10 different keys. What is the largest possible number of swaps?
   (A) 55
   (B) 45
   (C) 90
   (D) 9
   Answer: B
   Solution: **Largest count.** The largest inversion count is that of a reversed array, where every pair is an inversion: $\tfrac{10\cdot9}{2}=45$. Answer **(B)**. The value 90 counts each pair twice, and 9 is the number of passes.
3b. [MCQ] Insertion sort with adjacent swaps is applied to an array of 12 different keys. What is the largest possible number of swaps?
   (A) 144
   (B) 78
   (C) 11
   (D) 66
   Answer: D
   Solution: **Largest count.** Every pair of a reversed array is an inversion: $\tfrac{12\cdot11}{2}=66$. Answer **(D)**.
4. [NAT] In the array $[1,4,x,10,7]$, $x$ is an integer with $1<x<10$ and $x$ is different from 4 and 7. The number of values of $x$ for which insertion sort makes exactly two swaps is ______ .
   Answer: 4
   Solution: **Fixed pairs.** 10, 7 gives 1 swap, so $x$ must add exactly 1. **Gap $1<x<4$:** 4 is larger on the left, adds 1: $x=2,3$. **Gap $4<x<7$:** adds 0. **Gap $7<x<10$:** 7 is smaller on the right, adds 1: $x=8,9$. There are **4** values.
4b. [NAT] In the array $[2,6,x,13,9]$, $x$ is an integer with $2<x<13$ and $x$ is different from 6 and 9. The number of values of $x$ for which insertion sort makes exactly two swaps is ______ .
   Answer: 6
   Solution: **Fixed pairs.** 13, 9 gives 1 swap, so $x$ must add exactly 1. **Gap $2<x<6$:** $x=3,4,5$. **Gap $9<x<13$:** $x=10,11,12$. There are **6** values.

#### Check answers · An unknown key in the list

11. **(d)** 6 stands to the left of 3 and is larger. 1 and 8 are in order with 3.
12. **(c)** The pair 10, 8 already gives one swap, so $x$ must add none: $5\le x\le8$. Only 7 fits.
13. **(a), (b)** The pair 12, 10 gives one swap, so $x$ must add exactly one. $x=3$ has 5 on its left, and $x=11$ has 10 on its right. $x=7$ adds 0 and $x=14$ adds 2.
