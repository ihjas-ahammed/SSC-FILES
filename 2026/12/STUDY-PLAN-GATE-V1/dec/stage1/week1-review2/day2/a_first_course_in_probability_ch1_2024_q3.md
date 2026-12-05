# Day 2 · Probability & Statistics · GATE DA 2024 Q.3

## Previous-year question

How many 4-digit positive integers divisible by 3 can be formed using only the digits $\{1,3,4,6,7\}$, such that no digit appears more than once in a number?

- (A) $24$
- (B) $48$
- (C) $72$
- (D) $12$

## Reading

### Digits, place value, and divisibility

The ten symbols $0$ through $9$ are called **digits**. A digit’s **place value** depends on its position. Moving one place left multiplies that value by ten. For instance, $2546$ represents $2$ thousands, $5$ hundreds, $4$ tens, and $6$ units. A four-digit positive integer has a nonzero thousands digit.

An integer is **divisible by 3** if division by $3$ leaves remainder zero. A **multiple of 3** is a number of the form $3k$ for an integer $k$. Distinct digits are all different. A digit set records which digits are used. A digit sequence records their order as well.

### The basic principle of counting

Suppose that two experiments are to be performed. Then if experiment 1 can result in any one of $m$ possible outcomes and if, for each outcome of experiment 1, there are $n$ possible outcomes of experiment 2, then together there are $mn$ possible outcomes of the two experiments.

The same rule extends to several stages. If the numbers of available choices at successive stages are $n_1,n_2,\ldots,n_r$, with each count holding for every allowable history of earlier choices, multiply the counts.

### Permutations of distinct objects

How many different ordered arrangements of the letters $a$, $b$, and $c$ are possible? By direct enumeration we see that there are $6$, namely, abc, acb, bac, bca, cab, and cba. Each arrangement is known as a permutation.

![Three positions to fill, ordered first to third](assets/counting-slots.png)

The first position has three choices. After choosing the first letter, there are two choices for the second position and one for the third. This gives $3\cdot2\cdot1=6$. For $n$ distinct objects, the number of arrangements of all $n$ objects is $n!$, read “$n$ factorial.” For positive $n$, this is the product of the integers from $1$ through $n$:

$$
n!=n(n-1)(n-2)\cdots2\cdot1.
$$

In a restricted counting problem, first identify the sets of objects that satisfy the restriction, then count the possible arrangements of each set. Every arrangement corresponds to exactly one underlying set. If zero is among the digits, a leading zero would fail to create a number of the specified length.

### Divisibility by 3

A number is divisible by 3 if the sum of digits in the number is divisible by 3. For example, the number 3792 is divisible by 3 since $3+7+9+2=21$, which is divisible by 3.

Reordering digits preserves the digit sum. You can therefore check a digit set for divisibility before counting how many arrangements it gives.

## Practice

- How many seven-place license plates are possible if the first two places are for letters and the other five for digits? Repeat under the assumption that no letter or digit can be repeated in a single plate.
- Twenty workers are to be assigned to twenty different jobs, one to each job. How many different assignments are possible?
- When all letters are used, how many different arrangements can be made from the letters in *Fluke*?
- Use the digit-sum rule to find all possible digits $d$ for which the number $53d7$ is divisible by 3.
- How many three-digit multiples of 3 can be formed using distinct digits from $\{0,1,2,4\}$? Account for the leading digit.
