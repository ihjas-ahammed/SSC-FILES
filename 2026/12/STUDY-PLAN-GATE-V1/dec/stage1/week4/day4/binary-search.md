# Each look halves what is left

## Previous-year question

Let A be a sorted array containing 1000 distinct integers. You perform a recursive binary search on A to find an element $y$. Suppose each comparison checks whether the middle element computed during the current recursive step is equal to, less than, or greater than $y$.

The maximum number of comparisons that may have to be performed if $y$ is not an element of A is ______ . (Answer in integer)

## Reading

### Look in the middle

An array holds *keys* (here: numbers) at the positions 0, 1, 2, and so on. A **sorted array** is ==an array in which every key is larger than the key on its left.== *Distinct* keys means that no key comes twice.

![Seven bars in a row; each one is taller than the one on its left.](assets/term-cues/sorted-array.jpg)

> [check 1]
> Which array is sorted?
> (a) [2, 5, 4, 9]  (b) [9, 7, 3, 1]  (c) [1, 4, 6, 8]  (d) [3, 6, 2, 7]

> [twin 1]
> Which array is sorted?
> (a) [0, 3, 7, 9]  (b) [8, 5, 4, 2]  (c) [1, 6, 5, 9]  (d) [4, 2, 8, 9]
> Answer: **(a)** $0<3<7<9$. The other three have a smaller key somewhere to the right of a larger one.

The task is: find the position of a key $y$, or say that $y$ is not in the array. We call a key *absent* when it is not in the array. **Linear search** ==looks at the keys one after another from the left, until it finds $y$ or comes to the end.== It works for every array. But for an absent key it must look at all $n$ keys.

![An arrow hops from tile to tile, one tile at a time.](assets/term-cues/linear-search.jpg)

> [check 2]
> An array that is not sorted has 60 keys. Linear search looks for a key that is absent. How many keys does it look at?
> (a) 30  (b) 60  (c) 59  (d) 6

> [twin 2]
> An array that is not sorted has 90 keys. Linear search looks for a key that is absent. How many keys does it look at?
> (a) 45  (b) 89  (c) 7  (d) 90
> Answer: **(d)** The key can stand at any position, so all 90 keys must be looked at.

In a sorted array one look can tell much more, if you look in the middle. The **middle element** of the positions *low* to *high* is ==the key at the position $\text{mid}=\left\lfloor\frac{\text{low}+\text{high}}{2}\right\rfloor$.== The marks $\lfloor\ \rfloor$ mean: round down to a whole number, for example $\lfloor 4.5\rfloor=4$.

![Seven tiles; the fourth one, in the middle, is lifted.](assets/term-cues/middle-element.jpg)

> [see] The middle of two ranges of positions
> | Position | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
> | --- | --- | --- | --- | --- | --- | --- | --- |
> | Key | 5 | 8 | 14 | 21 | 30 | 37 | 42 |
> <->
> Positions **0 to 6**: mid $=\lfloor 6/2\rfloor=3$, so the middle element is **21**.
>
> Positions **4 to 6**: mid $=\lfloor 10/2\rfloor=5$, so it is **37**.
>
> Positions **1 to 2**: mid $=\lfloor 3/2\rfloor=1$, so it is **8**. With two keys the left one is the middle.

> [check 3]
> What is the middle element of the positions 2 to 7?
> | Position | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | Key | 4 | 9 | 11 | 15 | 22 | 28 | 36 | 41 | 57 |
> (a) 15  (b) 28  (c) 41  (d) 22

> [twin 3]
> What is the middle element of the positions 4 to 8?
> | Position | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | Key | 3 | 7 | 12 | 18 | 25 | 33 | 40 | 52 | 60 |
> (a) 33  (b) 40  (c) 25  (d) 60
> Answer: **(b)** mid $=\lfloor(4+8)/2\rfloor=6$, and the key at position 6 is 40.

A **three-way comparison** ==puts $y$ beside one key and gives one of three results: equal, less or greater.== It counts as **one** comparison, not as three. "Less" means that $y$ can only be on the left of this key. "Greater" means that it can only be on the right.

![A signpost with an arm to the left, an arm to the right and an arm that points up.](assets/term-cues/three-way-comparison.jpg)

![A row of seven tiles; the fourth is marked; the three on the right stay in colour.](assets/teach-half.jpg)

> [check 4]
> The array is [3, 8, 12, 20, 31, 40, 55] and $y=12$. You compare $y$ with the middle element 20. At which positions can $y$ still be?
> (a) 0 to 2  (b) 0 to 3  (c) 4 to 6  (d) 3 to 6

> [twin 4]
> The array is [5, 11, 17, 26, 34, 48, 59] and $y=48$. You compare $y$ with the middle element 26. At which positions can $y$ still be?
> (a) 0 to 2  (b) 3 to 6  (c) 4 to 6  (d) 0 to 3
> Answer: **(c)** 48 is greater than 26, so $y$ is on the right of position 3: positions 4 to 6.

**Binary search** ==compares $y$ with the middle element, keeps only the side on which $y$ can still be, and does the same again there.== It stops when the result is "equal" or when nothing is left.

![A row of seven tiles, then three, then one.](assets/term-cues/binary-search.jpg)

> [check 5]
> Binary search looks for $y=30$ in [4, 9, 13, 18, 25, 30, 44]. With which keys is $y$ compared, in this order?
> (a) 30  (b) 18, 25, 30  (c) 18, 30  (d) 18, 44, 30

> [twin 5]
> Binary search looks for $y=2$ in [2, 6, 10, 15, 21, 29, 35]. With which keys is $y$ compared, in this order?
> (a) 15, 2  (b) 15, 6, 2  (c) 2  (d) 15, 10, 6, 2
> Answer: **(b)** Positions 0 to 6: the middle is 15. Positions 0 to 2: the middle is 6. Position 0: the key is 2, equal.

### What is left after a miss

The **search range** is ==the positions at which $y$ can still be: from *low* to *high*.== At the start it is the whole array. All positions outside the range are ruled out for good.

![Nine tiles; two posts stand around the four tiles on the right.](assets/term-cues/search-range.jpg)

A *miss* is a comparison with the result "less" or "greater". After a miss the middle element is ruled out as well. So the two sides together have one key less than the range.

> [look] How many keys are left after a miss
> Let the range hold $\qa{n}$ keys. One of them is the middle element. Call the number of keys on its left $\qb{L}$ and on its right $\qc{R}$. Then
> $$\qa{n}=\qd{1}+\qb{L}+\qc{R}.$$
> Because the middle position is rounded down, the left side gets the smaller half:
> $$\qb{L}=\left\lfloor\frac{n-1}{2}\right\rfloor.$$
> The other keys are on the right, so
> $$\qc{R}=\left\lfloor\frac{n}{2}\right\rfloor\ge\qb{L}.$$
> A miss keeps one side only. Hence at most $\lfloor n/2\rfloor$ keys are left.
> <->
> ![Fourteen tiles: six on the left, the middle one, seven on the right.](assets/setup-halves.png)
> <#>
> A range of [[a:14]] keys: [[a:14]] = [[d:1]] + [[b:6]] + [[c:7]]. After a miss, [[b:6]] or [[c:7]] keys are left.
>
> The worst case keeps the right side, $\lfloor n/2\rfloor$ keys.

> [check 6]
> The search range has 40 keys, and the comparison is a miss. How many keys are left at most?
> (a) 19  (b) 20  (c) 21  (d) 39

> [twin 6]
> The search range has 25 keys, and the comparison is a miss. How many keys are left at most?
> (a) 12  (b) 13  (c) 24  (d) 11
> Answer: **(a)** $\lfloor25/2\rfloor=12$. Here both sides have 12 keys: $25=1+12+12$.

> [check 7 msq]
> The search range has 8 keys, and the comparison is a miss. How many keys can be left?
> (a) 5  (b) 4  (c) 7  (d) 3

> [twin 7]
> The search range has 6 keys, and the comparison is a miss. How many keys can be left?
> (a) 3  (b) 4  (c) 2  (d) 5
> Answer: **(a), (c)** $6=1+2+3$: 2 keys on the left of the middle, or 3 keys on its right.

"Recursive" means that a procedure uses itself on a smaller case. A **recursive call** of binary search is ==the same search again, on the side that is left.== After "less" the new range is *low* to mid − 1. After "greater" it is mid + 1 to *high*.

![Four boxes, one inside the other.](assets/term-cues/recursive-call.jpg)

> [check 8]
> The range is the positions 0 to 14, and $y$ is greater than the middle element. What is the range of the next recursive call?
> (a) 0 to 6  (b) 7 to 14  (c) 8 to 13  (d) 8 to 14

> [twin 8]
> The range is the positions 10 to 20, and $y$ is less than the middle element. What is the range of the next recursive call?
> (a) 10 to 15  (b) 0 to 14  (c) 10 to 14  (d) 16 to 20
> Answer: **(c)** mid $=15$, and "less" keeps the positions 10 to $15-1=14$.

The **base case** is ==the case in which the procedure stops without a new call.== Here it is the empty range, $\text{low}>\text{high}$: no position is left, so $y$ is absent. An empty range costs **no** comparison. A range with one or more keys costs exactly one.

![A staircase goes down to an empty tray.](assets/term-cues/base-case.jpg)

> [check 9]
> The range is only the position 6, and $y$ is less than the key there. What is the next range?
> (a) low 6, high 5: empty  (b) low 5, high 6: two keys  (c) low 6, high 6: one key  (d) low 0, high 5: six keys

> [twin 9]
> The range is only the position 3, and $y$ is greater than the key there. What is the next range?
> (a) low 3, high 4: two keys  (b) low 3, high 3: one key  (c) low 4, high 9: six keys  (d) low 4, high 3: empty
> Answer: **(d)** "Greater" sets low to mid $+1=4$, and high stays 3. So low > high, and the range is empty.

#### Check answers · Look in the middle

1. **(c)** $1<4<6<8$. The other three have a smaller key somewhere to the right of a larger one.
2. **(b)** The key can stand at any position, so all 60 keys must be looked at.
3. **(d)** mid $=\lfloor(2+7)/2\rfloor=\lfloor4.5\rfloor=4$, and the key at position 4 is 22.
4. **(a)** 12 is less than 20, so $y$ is on the left of position 3: positions 0 to 2.
5. **(c)** Positions 0 to 6: the middle is 18. Positions 4 to 6: the middle is 30, equal.

### The longest path

The **worst case** is ==the input for which the procedure needs the most comparisons.== For binary search two things must come together: $y$ is never equal to a middle element, and every miss leaves the larger side.

![Paths that fork downwards; the longest one is marked.](assets/term-cues/worst-case.jpg)

> [see] The worst case for 10 keys
> | Comparison | 1 | 2 | 3 | 4 | stop |
> | --- | --- | --- | --- | --- | --- |
> | Keys in the range | 10 | 5 | 2 | 1 | 0 |
> <->
> Each time $\lfloor n/2\rfloor$ keys are left: $10\to5\to2\to1\to0$.
>
> The range is not empty **4** times, so there are **4** comparisons.

A picture shows all searches at once. In a **comparison tree** ==every node is one comparison, and the two lines under it lead to the next comparison after "less" and after "greater".== The *levels* of the tree are its rows. A search goes down one path, so the largest number of comparisons is the number of levels.

![The comparison tree of six keys with three levels: 1, 2 and 3 nodes.](assets/setup-tree.png)

> [look] How many keys k comparisons can handle
> Each comparison is one level of the comparison tree. Level by level, the tree holds at most $1,2,4,\dots$ nodes. So $k$ levels hold at most
> $$\qa{1+2+4+\dots+2^{k-1}}=\qb{2^k-1}$$
> nodes, one node for each key. Therefore $\qc{k}$ comparisons are enough when $n\le\qb{2^k-1}$, and $k-1$ are too few when $n>2^{k-1}-1$. Both together say
> $$2^{\qc{k}-1}\le n<2^{\qc{k}}.$$
> Taking $\log_2$ of all three parts gives
> $$\qc{k}=\lfloor\log_2 n\rfloor+1.$$
> <->
> ![Four full levels with 1, 2, 4 and 8 nodes: together 15.](assets/setup-levels.png)
> <#>
> 500 keys: [[b:8]] levels hold only [[a:255]] nodes, and 9 levels hold [[a:511]]. So [[c:9]] comparisons.
>
> Find the powers of 2 on both sides of $n$. The exponent of the larger one is the answer.

> [check 10]
> A sorted array has 50 keys, and $y$ is absent. What is the largest number of comparisons of binary search?
> (a) 5  (b) 7  (c) 6  (d) 25

> [twin 10]
> A sorted array has 200 keys, and $y$ is absent. What is the largest number of comparisons of binary search?
> (a) 8  (b) 7  (c) 9  (d) 100
> Answer: **(a)** $2^7=128\le200<256=2^8$, so 8.

> [check 11]
> Binary search must never need more than 5 comparisons. How many keys can the sorted array have at most?
> (a) 32  (b) 31  (c) 25  (d) 16

> [twin 11]
> Binary search must never need more than 6 comparisons. How many keys can the sorted array have at most?
> (a) 64  (b) 36  (c) 32  (d) 63
> Answer: **(d)** $2^6-1=63$. With 64 keys a 7th level begins.

> [check 12]
> A sorted array grows from 300 to 600 keys. By how much does the largest number of comparisons grow?
> (a) 300  (b) 0  (c) 2  (d) 1

> [twin 12]
> A sorted array grows from 300 to 1200 keys. By how much does the largest number of comparisons grow?
> (a) 4  (b) 2  (c) 1  (d) 900
> Answer: **(b)** 1200 is $300\cdot2\cdot2$. Each doubling costs one more comparison: from 9 to 11.

**Not every absent key needs the largest number.** When $n$ is not of the form $2^k-1$, the last level of the tree is not full. Then some paths end one comparison earlier.

> [check 13 msq]
> A sorted array has 20 keys. Which statements about absent keys are true?
> (a) No search needs more than 5 comparisons.  (b) Every absent key needs exactly 5 comparisons.  (c) Some absent key needs only 4 comparisons.  (d) Some absent key needs 6 comparisons.

> [twin 13]
> A sorted array has 12 keys. Which statements about absent keys are true?
> (a) Every absent key needs exactly 4 comparisons.  (b) Some absent key needs only 3 comparisons.  (c) Some absent key needs 5 comparisons.  (d) No search needs more than 4 comparisons.
> Answer: **(b), (d)** $2^3\le12<2^4$, so 4 is the maximum. The fourth level has only $12-7=5$ of 8 nodes, so some paths end after 3.

**The same idea without an array.** Someone thinks of a whole number from 1 to $n$. You guess, and the answer is "right", "lower" or "higher". Guess the middle each time: this is binary search on the keys 1 to $n$.

> [check 14]
> A friend thinks of a whole number from 1 to 100 and answers "right", "lower" or "higher". How many guesses are always enough, if you guess well?
> (a) 7  (b) 6  (c) 50  (d) 10

> [twin 14]
> A friend thinks of a whole number from 1 to 500 and answers "right", "lower" or "higher". How many guesses are always enough, if you guess well?
> (a) 8  (b) 250  (c) 9  (d) 22
> Answer: **(c)** $2^8=256\le500<512=2^9$, so 9.

```python
# binary search for every absent key: change n and run it again
n = 200
A = list(range(0, 2 * n, 2))      # the even keys; every odd y is absent
counts = []
for y in range(-1, 2 * n, 2):
    low, high, c = 0, n - 1, 0
    while low <= high:            # the range is not empty
        mid = (low + high) // 2
        c += 1                    # one three-way comparison
        if y < A[mid]:
            high = mid - 1
        else:
            low = mid + 1
    counts.append(c)
print("fewest:", min(counts), " most:", max(counts))
```

#### Check answers · What is left after a miss

6. **(b)** $\lfloor40/2\rfloor=20$. The sides have 19 and 20 keys: $40=1+19+20$.
7. **(b), (d)** $8=1+3+4$: 3 keys on the left of the middle, or 4 keys on its right.
8. **(d)** mid $=7$, and "greater" keeps the positions $7+1=8$ to 14.
9. **(a)** "Less" sets high to mid $-1=5$, and low stays 6. So low > high, and the range is empty.

## Practice

1. [NAT] The sorted array A has 600 distinct keys, and the sorted array B has 90 distinct keys. A key $y$ is looked up in A by recursive binary search. If it is not in A, it is looked up in B in the same way. Each comparison has the result equal, less or greater. The maximum number of comparisons if $y$ is in neither array is ______ .
   Answer: 17
   Hint: Each array is searched on its own. Find the two powers of 2 around each size, then decide how the two counts combine.
   Solution: **Array A.** $2^9=512\le600<1024=2^{10}$, so 10 comparisons at most. **Array B.** $2^6=64\le90<128=2^7$, so 7 comparisons at most. **Both.** One absent key can be the worst case in both arrays: $10+7=\mathbf{17}$. Do not add the keys first: $690$ keys in one array would need only 10.
1b. [NAT] The sorted array A has 300 distinct keys, and the sorted array B has 40 distinct keys. A key $y$ is looked up in A by recursive binary search. If it is not in A, it is looked up in B in the same way. Each comparison has the result equal, less or greater. The maximum number of comparisons if $y$ is in neither array is ______ .
   Answer: 15
   Solution: **Array A.** $2^8=256\le300<512=2^9$, so 9 at most. **Array B.** $2^5=32\le40<64=2^6$, so 6 at most. **Both.** $9+6=\mathbf{15}$.
2. [NAT] A sorted array has 100 distinct keys. Recursive binary search uses mid $=\lfloor(\text{low}+\text{high})/2\rfloor$, and each comparison has the result equal, less or greater. The **minimum** number of comparisons after which it can say that $y$ is not in the array is ______ .
   Answer: 6
   Hint: For the minimum, each miss should leave the smaller side. How many keys are on that side?
   Solution: **The best case for an absent key** is that each miss leaves the smaller side, $\lfloor(n-1)/2\rfloor$ keys. **Follow it:** $100\to49\to24\to11\to5\to2\to0$. The range is not empty 6 times, so there are $\mathbf{6}$ comparisons. The largest number is 7: the last level of the tree is not full.
2b. [NAT] A sorted array has 40 distinct keys. Recursive binary search uses mid $=\lfloor(\text{low}+\text{high})/2\rfloor$, and each comparison has the result equal, less or greater. The **minimum** number of comparisons after which it can say that $y$ is not in the array is ______ .
   Answer: 5
   Solution: **Each miss leaves the smaller side**, $\lfloor(n-1)/2\rfloor$ keys. **Follow it:** $40\to19\to9\to4\to1\to0$. The range is not empty 5 times, so there are $\mathbf{5}$ comparisons.
3. [MSQ] A sorted array A has 63 distinct keys at the positions 0 to 62. Binary search uses mid $=\lfloor(\text{low}+\text{high})/2\rfloor$ and three-way comparisons. Which of the following statements is/are correct?
   (A) Every $y$ that is not in A needs exactly 6 comparisons
   (B) With one more key in A, the maximum number of comparisons is still 6
   (C) Exactly 32 keys of A are found only with the 6th comparison
   (D) The key at position 32 is found with the first comparison
   Answer: A, C
   Hint: 63 is one less than a power of 2. Draw the comparison tree level by level and test each statement on it.
   Solution: **Levels.** $63=2^6-1$, so the tree has 6 full levels with 1, 2, 4, 8, 16 and 32 nodes. **(A)** Every path to an empty range goes through all 6 levels: true. **(B)** 64 keys need a 7th level: false. **(C)** The 6th level has 32 nodes: true. **(D)** mid $=\lfloor62/2\rfloor=31$, not 32: false. Answer **(A), (C)**.
3b. [MSQ] A sorted array A has 31 distinct keys at the positions 0 to 30. Binary search uses mid $=\lfloor(\text{low}+\text{high})/2\rfloor$ and three-way comparisons. Which of the following statements is/are correct?
   (A) The key at position 14 is found with the first comparison
   (B) Exactly 8 keys of A are found with the 4th comparison
   (C) The maximum number of comparisons for a $y$ that is not in A is 5
   (D) Some $y$ that is not in A needs only 4 comparisons
   Answer: B, C
   Solution: **Levels.** $31=2^5-1$: 5 full levels with 1, 2, 4, 8 and 16 nodes. **(A)** mid $=\lfloor30/2\rfloor=15$: false. **(B)** The 4th level has 8 nodes: true. **(C)** 5 levels: true. **(D)** All levels are full, so every absent key needs exactly 5: false. Answer **(B), (C)**.
4. [MCQ] Binary search with mid $=\lfloor(\text{low}+\text{high})/2\rfloor$ looks for $y=40$ in this array. With which keys is $y$ compared, in this order?
   | Position | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
   | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
   | Key | 2 | 5 | 8 | 12 | 16 | 19 | 23 | 27 | 31 | 38 | 45 | 50 |
   (A) 23, 38, 45
   (B) 19, 31, 38, 45
   (C) 19, 31, 45, 38
   (D) 19, 38, 45
   Answer: C
   Hint: Write low, high and mid for every step. Stop only when the range is empty.
   Solution: **0 to 11:** mid 5, key 19, greater. **6 to 11:** mid 8, key 31, greater. **9 to 11:** mid 10, key 45, less. **9 to 9:** mid 9, key 38, greater. **10 to 9:** empty, so 40 is absent. Answer **(C)**.
4b. [MCQ] Binary search with mid $=\lfloor(\text{low}+\text{high})/2\rfloor$ looks for $y=8$ in this array. With which keys is $y$ compared, in this order?
   | Position | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
   | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
   | Key | 3 | 7 | 10 | 14 | 18 | 22 | 29 | 33 | 41 | 47 |
   (A) 18, 7, 10
   (B) 22, 10, 7
   (C) 18, 10, 7
   (D) 18, 7, 3
   Answer: A
   Solution: **0 to 9:** mid 4, key 18, less. **0 to 3:** mid 1, key 7, greater. **2 to 3:** mid 2, key 10, less. **2 to 1:** empty, so 8 is absent. Answer **(A)**.

#### Check answers · The longest path

10. **(c)** $2^5=32\le50<64=2^6$, so 6.
11. **(b)** $2^5-1=31$. With 32 keys a 6th level begins.
12. **(d)** 600 is $300\cdot2$. One doubling costs one more comparison: from 9 to 10.
13. **(a), (c)** $2^4\le20<2^5$, so 5 is the maximum. The fifth level has only $20-15=5$ of 16 nodes, so some paths end after 4.
14. **(a)** $2^6=64\le100<128=2^7$, so 7.
