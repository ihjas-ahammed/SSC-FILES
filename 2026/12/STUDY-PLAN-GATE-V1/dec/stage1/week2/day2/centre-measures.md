# Five numbers from three summaries

## Previous-year question

Five integers are picked from 0 to 20, with possible repetitions, such that their mean is 12, median is 18, and they have a single mode of 20.

Ignoring permutations, the number of ways to pick these five integers is \_\_\_\_\_

- (A) 0
- (B) 1
- (C) 2
- (D) 3

## Reading

### Three measures of the centre

Let $x_1,x_2,\dots,x_N$ be $N$ observed values of a numeric attribute, such as salary. A measure of central tendency gives one value near the middle of the data.

The **mean** is the sum of the values divided by their number:

$$\bar{x}=\frac{x_1+x_2+\dots+x_N}{N}.$$

==A known mean gives a known sum: $x_1+\dots+x_N=N\bar{x}$.==

![Five blocks balance a beam at one point.](assets/term-cues/mean.jpg)

==Example.== Twelve salaries, in thousands of dollars, in increasing order: 30, 36, 47, 50, 52, 52, 56, 60, 63, 70, 70, 110. Their sum is 696, so the mean is $696/12=58$.

The **median** is the middle value of the data after you sort it in increasing order. If $N$ is odd, the median is the value in position $(N+1)/2$. If $N$ is even, the median is the average of the values in positions $N/2$ and $N/2+1$.

![Blocks sorted by height, with the middle block marked.](assets/term-cues/median.jpg)

The twelve salaries have an even count. Positions 6 and 7 hold 52 and 56, so the median is $(52+56)/2=54$. For the first eleven salaries, the median is the sixth value, 52. The single large value 110 pulls the mean up, but it does not change the median.

The **mode** is the value that occurs most often in the data.

![One column of beads is taller than the others.](assets/term-cues/mode.jpg)

A data set with exactly one mode is **unimodal**.

![One column of beads is the tallest.](assets/term-cues/unimodal.jpg)

A data set with two or more modes is **multimodal**: two or more values share the greatest count. If each value occurs only once, the data set has no mode. The salaries contain 52 twice and 70 twice. All other values occur once. So the salaries are bimodal, with the modes 52 and 70.

![Two columns of beads are equally tallest.](assets/term-cues/multimodal.jpg)

==A single mode $m$ must occur more often than every other value.== A tie for the greatest count gives two modes.

### Ignore the order: one sorted list for each pick

A **multiset** is a collection in which repeated values count but the order does not. The picks $(5,1,5,3)$ and $(1,3,5,5)$ are the same multiset. "Ignoring permutations" asks you to count multisets.

![A pouch spills beads; two of them are the same.](assets/term-cues/multiset.jpg)

Write each multiset as one sorted list $x_1\le x_2\le\dots\le x_N$. Each multiset has exactly one sorted list. So count the sorted lists.

### Turn each summary into a condition

1. **Mean.** Write the required sum.
2. **Median.** Fix the middle slot of the sorted list.
3. **Single mode.** Decide how many slots the mode can fill. Use the order: the mode must sit on the correct side of the median.
4. **Other slots.** Fill them with values that keep the order, stay in the range, and do not create a tie with the mode.
5. **Count.** List the solutions one by one.

### Worked example: mean 6, median 7, single mode 9

![Five slots in order. The middle slot holds 7. Slots four and five hold 9. Slots one and two hold two different values that add to 5.](assets/worked-slots.png)

Five integers from 0 to 10 have the mean 6, the median 7 and the single mode 9.

1. **Mean.** The sum is $5\times6=30$.
2. **Median.** The sorted list is $x_1\le x_2\le 7\le x_4\le x_5$.
3. **Single mode.** The value 9 is larger than 7, so it can only use slots 4 and 5. It needs at least two copies to be a mode. So $x_4=x_5=9$. It cannot have three copies, because slot 3 holds 7.
4. **Other slots.** Now $x_1+x_2=30-7-18=5$. Each of $x_1$ and $x_2$ may occur only once, because a second copy would tie with 9. So $x_1<x_2<7$.
5. **Count.** The pairs with the sum 5 are $(0,5)$, $(1,4)$ and $(2,3)$. ==There are 3 multisets.==

![Five blocks in order of height. The middle block is marked, and the two tallest blocks are equal.](assets/teach-slots.jpg)

==What changes with the mean.== If the mean is 7, then $x_1+x_2=10$ with $x_1<x_2\le 6$. Only $(4,6)$ fits, so there is 1 multiset. If the mean is 5, then $x_1+x_2=0$. Only $(0,0)$ fits. It makes 0 occur twice, which ties with 9. So there are 0 multisets.

!!Check.!! After you find a list, recompute its mean, median and mode. Look for a tie in the counts.

## Practice

1. Find the mean, the median and every mode of the data 4, 7, 7, 9, 12, 15, 15. Is the data set unimodal?
2. Five integers from 0 to 10 have the mean 5, the median 6 and the single mode 8. Ignoring permutations, how many such picks are there? List them.
3. Five integers from 0 to 20 have the median 15 and the single mode 20. Find the smallest possible mean.
4. Four integers have the median 6.5, the mean 7 and the single mode 4. Find the four integers.
