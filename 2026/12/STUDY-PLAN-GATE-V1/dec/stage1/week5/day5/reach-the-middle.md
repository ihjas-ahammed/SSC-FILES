# To halve a list, you must reach its middle

## Previous-year question

For which of the following inputs does binary search take time $O(\log n)$ in the worst case?

- (A) An array of $n$ integers in any order
- (B) A linked list of $n$ integers in any order
- (C) An array of $n$ integers in increasing order
- (D) A linked list of $n$ integers in increasing order

## Reading

### How do you get to one item?

An **array** ==stores its items side by side in memory, and every item has the same size.== The index starts at 0.

![Six boxes side by side.](assets/term-cues/array.jpg)

So the place of an item can be calculated: address = start + index · size. This is **direct access**: ==one step leads to any item, however long the array is.== The time is $O(1)$.

![An arrow from above goes straight into the fourth box.](assets/term-cues/direct-access.jpg)

> [check 1]
> An array starts at address 200, and each item needs 4 bytes. What is the address of the item with index 5?
> (a) 220  (b) 205  (c) 216  (d) 224

> [twin 1]
> An array starts at address 400, and each item needs 8 bytes. What is the address of the item with index 3?
> (a) 403  (b) 416  (c) 432  (d) 424
> Answer: **(d)** $400+3\cdot8=424$.

A **linked list** ==stores its items anywhere in memory; each item only knows where the next one is.==

![Four boxes at different places, joined by arrows.](assets/term-cues/linked-list.jpg)

This knowledge is a **pointer**: ==the stored address of the next item.== From outside you know only the first item.

![A box with a hole; an arrow leads out of it to the next box.](assets/term-cues/pointer.jpg)

To reach an item in the list you have to **walk**: ==follow the pointers one by one from the first item.== The item number $k$ is $k-1$ steps away.

![A path hops from box to box.](assets/term-cues/walk.jpg)

> [check 2]
> You stand at item 1 of a linked list. How many steps is item 9 away?
> (a) 1  (b) 9  (c) 8  (d) 4

> [twin 2]
> You know the start of an array. How many items must you read to get item 9?
> (a) 9  (b) 1  (c) 8  (d) 4
> Answer: **(b)** The address is calculated, so only item 9 itself is read.

> [check 3]
> A linked list has 101 items. You stand at item 1. How many steps is the middle item away?
> (a) 51  (b) 50  (c) 1  (d) 7

> [twin 3]
> A linked list has 41 items. You stand at item 1. How many steps is the middle item away?
> (a) 1  (b) 21  (c) 20  (d) 6
> Answer: **(c)** The middle item is number 21, and $21-1=20$.

> [check 4]
> You stand at item 1 of a linked list with $n$ items. How does the time to reach the middle item grow?
> (a) $O(1)$  (b) $O(\log n)$  (c) $O(n^2)$  (d) $O(n)$

> [twin 4]
> An array has $n$ items. How does the time to reach the middle item grow?
> (a) $O(1)$  (b) $O(\log n)$  (c) $O(n)$  (d) $O(n^2)$
> Answer: **(a)** One calculation and one read, for every $n$.

### What lets you throw away a half?

In **sorted order** ==every item is at least as large as all items before it.== One look at the middle item then says something about a whole half.

![Five bars, each higher than the one before.](assets/term-cues/sorted-order.jpg)

The **lost half** is ==the half in which the searched key $y$ cannot be: if the middle item is larger than $y$, all items to the right are too large as well.== Without an order there is no such half.

![Eight boxes; the left four are only outlines.](assets/term-cues/lost-half.jpg)

![A row with an arrow straight into the middle; below it a list with a path that hops along.](assets/teach-two-ways.jpg)

> [look] One comparison loses a half
> Let $n$ items stand in increasing order, let $\qa{m}$ be the middle place and $\qc{y}$ the searched key. Suppose the middle item is larger than $\qc{y}$. In increasing order every place $i\ge\qa{m}$ holds an item that is at least as large:
> $$A[i]\;\ge\;\qb{A[m]}\;>\;\qc{y}.$$
> So $\qc{y}$ is at none of these places. If $\qb{A[m]}<\qc{y}$, the same is true for all places $i\le\qa{m}$. In both cases at most $\frac n2$ items are left. After $t$ such rounds at most
> $$\frac{n}{2^t}$$
> items are left, and the search is over when this is below 1. So about $\log_2n$ rounds are enough.
> <->
> ![Eleven boxes; the middle one is marked, the boxes to its right are crossed out.](assets/setup-half.png)
> <#>
> 11 items, $\qc{y}=\qc{58}$: the middle item is number [[a:6]] and has the value [[b:71]], so the items 6 to 11 are lost and 1 to 5 are left. The next ranges have at most 2 and 1 items. To reach item [[a:6]] from item 1 takes 1 step in an array and 5 steps in a linked list.
>
> **Two things** make a round fast: the **order**, to lose a half, and **direct access**, to reach the middle.

> [check 5]
> An array is in increasing order. The middle item is 55, and you look for 40. Where can 40 be?
> (a) Only right of the middle  (b) Only left of the middle  (c) On either side  (d) Nowhere

> [twin 5]
> An array is in any order. The middle item is 55, and you look for 40. Where can 40 be?
> (a) Only right of the middle  (b) Only left of the middle  (c) Nowhere  (d) On either side
> Answer: **(d)** Without an order the middle item says nothing about the others.

The **linear search** ==compares $y$ with one item after another.== It needs no order and no direct access. If $y$ is not there, it needs all $n$ comparisons.

![A magnifying glass over the first of five boxes.](assets/term-cues/linear-search.jpg)

> [check 6]
> An array with 64 items is in any order, and $y$ is not in it. How many items must be compared with $y$ to be sure?
> (a) 6  (b) 7  (c) 64  (d) 32

> [twin 6]
> An array with 31 items is in increasing order. $y$ is compared with the middle item, and they are not equal. How many items are left?
> (a) 30  (b) 16  (c) 15  (d) 1
> Answer: **(c)** The middle item is number 16, with 15 items on each side. One side is lost.

> [check 7]
> Binary search looks for 9 in the list 2, 9, 4, 7, 5. What happens?
> (a) It misses the 9.  (b) It finds the 9 with one comparison.  (c) It finds the 9 with two comparisons.  (d) It finds the 9 with three comparisons.

> [twin 7]
> Binary search looks for 7 in the list 2, 4, 5, 7, 9. With an even number of items it takes the left one of the two middle items. What happens?
> (a) It misses the 7.  (b) It finds the 7 with two comparisons.  (c) It finds the 7 with one comparison.  (d) It finds the 7 with three comparisons.
> Answer: **(b)** First 5: 7 is larger. In the rest 7, 9 the left middle item is 7.

> [check 8 msq]
> For which arrays does one comparison with the middle item always rule out at least one half?
> (a) In increasing order  (b) In decreasing order  (c) In any order  (d) First all even numbers, then all odd numbers

> [twin 8]
> Which statements about linear search are true?
> (a) It works on an array in any order.  (b) It works on a linked list.  (c) Its worst case is $O(\log n)$.  (d) If $y$ is not in an unsorted array, it needs $n$ comparisons.
> Answer: **(a), (b), (d)** It only goes from one item to the next. The price is the worst case $O(n)$.

#### Check answers · How do you get to one item?

1. **(a)** $200+5\cdot4=220$.
2. **(c)** From item 1 to item 9 there are 8 pointers.
3. **(b)** The middle item is number 51, and $51-1=50$.
4. **(d)** Half of the list is about $\frac n2$ steps, and this grows like $n$.

### Count the steps, not only the comparisons

The **logarithm count** is ==the number of times you can halve $n$ until 1 is left, about $\log_2n$.== For a sorted list of $n$ items, $\lfloor\log_2n\rfloor+1$ comparisons with $y$ are always enough.

![Four bars, each half as long as the one before.](assets/term-cues/logarithm-count.jpg)

> [see] How slowly the logarithm grows
> | $n$ | $\lfloor\log_2n\rfloor+1$ |
> | --- | --- |
> | 7 | 3 |
> | 100 | 7 |
> | 1000 | 10 |
> | 1000000 | 20 |
> <->
> **Doubling $n$** costs one comparison more.
>
> **Linear search** needs up to $n$ comparisons, so doubling $n$ doubles the work.

> [check 9]
> A sorted array has 500 items. How many comparisons with $y$ are always enough?
> (a) 500  (b) 250  (c) 50  (d) 9

> [twin 9]
> A sorted array has 5000 items. How many comparisons with $y$ are always enough?
> (a) 13  (b) 50  (c) 2500  (d) 5000
> Answer: **(a)** $2^{12}=4096$ is not above 5000, and $2^{13}=8192$ is. So $12+1=13$.

In a linked list every round has to walk to the next middle item. The **walk total** is ==the sum of all these steps: about $\frac n2+\frac n4+\frac n8+\dots$, and this is almost $n$.== The comparisons are few, but the way to them is long.

![Four pieces end to end, each half as long as the one before.](assets/term-cues/walk-total.jpg)

> [graph] steps Comparisons and steps for a sorted input

> [check 10]
> What is $8+4+2+1$, the walk total for halves that start with 8?
> (a) 16  (b) 15  (c) 8  (d) 4

> [twin 10]
> What is $32+16+8+4+2+1$, the walk total for halves that start with 32?
> (a) 64  (b) 6  (c) 63  (d) 32
> Answer: **(c)** The sum is one less than the next power of 2.

> [check 11]
> A linked list with $n$ items is sorted, and binary search is used. How does the number of comparisons with $y$ grow in the worst case?
> (a) $O(n)$, not less  (b) $O(1)$  (c) $O(\log n)$  (d) $O(n^2)$, not less

> [twin 11]
> A sorted array with $n$ items is searched by linear search. How does the number of comparisons with $y$ grow in the worst case?
> (a) $O(1)$  (b) $O(\log n)$  (c) $O(n^2)$, not less  (d) $O(n)$, not less
> Answer: **(d)** Linear search does not use the order. If $y$ is the last item, all $n$ items are compared.

> [check 12]
> A sorted array grows from 512 to 1024 items. By how much does the largest number of comparisons of binary search grow?
> (a) 1  (b) 2  (c) 10  (d) 512

> [twin 12]
> An array grows from 500 to 1000 items. By how much does the largest number of comparisons of linear search grow?
> (a) 1  (b) 500  (c) 2  (d) 1000
> Answer: **(b)** Every new item can need one comparison more.

> [check 13]
> An array with $n$ items is in any order, and you search only once. Which time is enough and cannot be improved in the worst case?
> (a) $O(1)$  (b) $O(\log n)$  (c) $O(n\log n)$  (d) $O(n)$

> [twin 13]
> An array in any order is first sorted in $O(n\log n)$. Then one binary search follows. How does the total time grow?
> (a) $O(n\log n)$  (b) $O(n)$  (c) $O(\log n)$  (d) $O(n^2)$
> Answer: **(a)** The larger part counts, and this is the sorting. For one search it does not pay.

#### Check answers · What lets you throw away a half?

5. **(b)** Everything to the right is at least 55.
6. **(c)** No item says anything about another one, so all 64 must be compared.
7. **(a)** The middle item is 4. Because 9 is larger, the search goes on in 7, 5, and there is no 9.
8. **(a), (b)** In decreasing order the comparison is only turned round. In (d) the middle item can be even; then another even number can stand on either side.

## Practice

1. [MSQ] For which tasks is the worst-case time $O(\log n)$ enough?
   (A) Find a key in an array of $n$ integers in decreasing order
   (B) Find the largest item in an array of $n$ integers in any order
   (C) Find the first item that is at least 100 in an array of $n$ integers in increasing order
   (D) Reach the middle item of a linked list of $n$ integers in increasing order
   Answer: A, C
   Hint: Ask two things for each task: does one look at the middle rule out a half, and do you get to the middle in one step?
   Solution: **(A)** Binary search with the comparison turned round: right. **(B)** Every item can be the largest one, so all must be read: wrong. **(C)** Each look at the middle still loses a half: right. **(D)** The walk has about $\frac n2$ steps: wrong. Answer **(A), (C)**.
1b. [MSQ] For which tasks is the worst-case time $O(1)$ enough? The length $n$ is known.
   (A) Find the largest item in an array of $n$ integers in increasing order
   (B) Find the smallest item in an array of $n$ integers in decreasing order
   (C) Find the largest item in an array of $n$ integers in any order
   (D) Read the first item of a linked list of $n$ integers in any order
   Answer: A, B, D
   Solution: **(A)** It is the last item, and an array has direct access: right. **(B)** Also the last item: right. **(C)** All items must be read: wrong. **(D)** You stand there already: right. Answer **(A), (B), (D)**.
2. [NAT] A sorted linked list has 31 items, and $y$ is larger than all of them. The search starts at item 1. In each round it walks to the middle item of the range, and because $y$ is larger, it goes one step on to the first item of the new range. It stops at the last item. The total number of steps is ______ .
   Answer: 30
   Hint: Follow the places that the search visits. Does it ever go back?
   Solution: **Only forwards.** The search never goes back, because $y$ is always larger. **Places.** It stands at the items 1, 16, 17, 24, 25, 28, 29, 30 and 31. **Steps.** From item 1 to item 31 there are 30 pointers, but only 5 comparisons with $y$:
   $$15+1+7+1+3+1+1+1=\mathbf{30}.$$
2b. [NAT] A sorted linked list has 63 items, and $y$ is larger than all of them. The search starts at item 1. In each round it walks to the middle item of the range, and because $y$ is larger, it goes one step on to the first item of the new range. It stops at the last item. The total number of steps is ______ .
   Answer: 62
   Solution: **Only forwards.** The search never goes back, because $y$ is always larger. **Steps.** From item 1 to item 63 there are $63-1=\mathbf{62}$ pointers, but only 6 comparisons with $y$.
3. [NAT] The largest $n$ for which 5 comparisons with $y$ are always enough in a sorted array of $n$ items is ______ .
   Answer: 31
   Hint: Go backwards. How many items can one comparison settle, and how many can two?
   Solution: **Backwards.** One comparison settles 1 item. One comparison more settles a middle item and such a range on each side: the number is doubled, plus 1.
   ![Five rows of boxes with 1, 3, 7, 15 and 31 items; the middle item of each row is marked.](assets/sol-halves.png)
   **Result.** After five comparisons:
   $$2^5-1=\mathbf{31}.$$
3b. [NAT] The largest $n$ for which 7 comparisons with $y$ are always enough in a sorted array of $n$ items is ______ .
   Answer: 127
   Solution: **Backwards.** One comparison settles 1 item. Each comparison more doubles the number and adds the middle item: 1, 3, 7, 15, 31, 63, 127. **Result.** $2^7-1=\mathbf{127}$.
4. [NAT] An array has 1024 items in any order. Sorting it costs 10240 comparisons, and after that each search costs 11. Without sorting each search costs 1024. The smallest number of searches for which sorting first costs less in total is ______ .
   Answer: 11
   Hint: Write the total cost of $m$ searches in both ways, and find the first whole $m$ for which sorting costs less.
   Solution: **Compare.** For $m$ searches sorting first costs less when $10240+11m<1024m$. **Solve.** Take $11m$ to the right:
   $$m>\frac{10240}{1013}\approx10.1.$$
   **Whole number.** The first one above this is $\mathbf{11}$.
4b. [NAT] An array has 256 items in any order. Sorting it costs 2048 comparisons, and after that each search costs 9. Without sorting each search costs 256. The smallest number of searches for which sorting first costs less in total is ______ .
   Answer: 9
   Solution: **Compare.** $2048+9m<256m$. **Solve.** $m>\frac{2048}{247}\approx8.3$. **Whole number.** $\mathbf{9}$.

#### Check answers · Count the steps, not only the comparisons

9. **(d)** $2^8=256$ is not above 500, and $2^9=512$ is. So $8+1=9$.
10. **(b)** The sum is one less than the next power of 2.
11. **(c)** Each round still loses a half. Only the walks between the rounds are long.
12. **(a)** From $9+1$ to $10+1$: one halving more.
13. **(d)** Every item can be the searched one, so all must be read. Sorting first would cost more.
