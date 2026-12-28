# Week 4 cumulative practice paper

100 MCQ (OMR, four options, one right). Sets 1–4: 18 per Week 4 day, weighted to the readings the day reviews flagged. Set 5: 18 on the misses of the Week 3 paper. Set 6: 10 spaced items. Rules: ../week3-review/create_practice.md. Written by author/write.py; do not edit.

## S1 · Day 1 — Witnesses, passes, signs, shadows (Q1–18)

1. [MCQ] **R**
   | $A$ | $B$ |
   | --- | --- |
   | 1 | x |
   | 2 | x |
   | 3 | y |
   | 4 | z |
   **S**
   | $A$ | $Q$ |
   | --- | --- |
   | 1 | 7 |
   | 1 | 9 |
   | 2 | 4 |
   | 2 | 8 |
   | 4 | 6 |
   How many tuples does $\{t\mid t\in R\wedge\forall s\in S\,(s[A]=t[A]\to s[Q]>5)\}$ return?
   (A) $2$
   (B) $1$
   (C) $4$
   (D) $3$
   Answer: D
   Solution: **Look for a counterexample.** A tuple is lost only if one partner has $Q\le5$. $A=2$ has the partner $(2,4)$ and is lost. **No partner.** $A=3$ has no partner in $S$, so nothing can fail and it stays. **Left.** $A=1,3,4$: 3 tuples. Leaving $A=3$ out gives 2. Answer **(D)**.
2. [MCQ] $Student(sid,name)$ has the key $sid$, and $Enrol(sid,course,grade)$ refers to it. What does $\{t\mid t\in Student\wedge\neg\exists e\in Enrol\,(e[sid]=t[sid]\wedge e[grade]=\text{F})\}$ return?
   (A) The students who failed every course
   (B) The students who take a course and have no grade F
   (C) The students without any grade F, also those who take no course
   (D) The students who have at least one grade that is not F
   Answer: C
   Solution: **Read the inside.** “There is an enrolment of this student with grade F.” **Negate it.** There is none. **Who fits?** Also a student without any enrolment, because then no such row exists. (B) would need a second part $\exists e\in Enrol(e[sid]=t[sid])$. In (D) another course may still have the grade F. Answer **(C)**.
3. [MCQ] **S**
   | $A$ | $B$ |
   | --- | --- |
   | 1 | 5 |
   | 2 | 5 |
   | 2 | 7 |
   | 3 | 6 |
   | 4 | 8 |
   | 4 | 9 |
   $R(A)$ holds the values 1, 2, 3, 4. How many tuples does $\{t\mid t\in R\wedge\exists s\in S\,\exists u\in S\,(s[A]=t[A]\wedge u[A]=t[A]\wedge s[B]\ne u[B])\}$ return?
   (A) $3$
   (B) $2$
   (C) $1$
   (D) $4$
   Answer: B
   Solution: **Two witnesses.** $s$ and $u$ must have the same $A$ and **different** $B$. **Check each value.** $A=1$ has only $B=5$, $A=2$ has 5 and 7, $A=3$ has only 6, $A=4$ has 8 and 9. **Count.** 2. Without the last part, $s$ and $u$ could be the same row, and all 4 values would come back. Answer **(B)**.
4. [MCQ] Selection sort swaps the smallest remaining key to the front of the unsorted part. What is the array $[4, 6, 2, 5, 1, 3]$ after **3** passes?
   (A) $[1, 2, 3, 5, 4, 6]$
   (B) $[1, 2, 3, 4, 6, 5]$
   (C) $[2, 1, 3, 4, 5, 6]$
   (D) $[2, 4, 5, 6, 1, 3]$
   Answer: A
   Solution: **Pass by pass.** $[1, 6, 2, 5, 4, 3]$, then $[1, 2, 6, 5, 4, 3]$, then $[1, 2, 3, 5, 4, 6]$. **Compare.** (D) is insertion sort: its first four keys are only sorted among themselves. (C) is bubble sort from the left: its largest keys stand at the end. (B) carries the small keys to the front by swaps of neighbours, which leaves another order behind them. Answer **(A)**.
5. [MCQ] Selection sort is run on 12 different keys. How many comparisons between keys does it make?
   (A) $144$ for every starting order
   (B) between $0$ and $66$, depending on the order
   (C) $66$ for every starting order
   (D) $11$ for a sorted list, more for the others
   Answer: C
   Solution: **Pass 1** looks at all keys: 11 comparisons. **Every further pass** needs one less. **Add.** $11+10+\dots+1=\tfrac{12\cdot11}{2}=66$. Selection sort always reads the whole rest, so the order does not matter. (D) fits insertion sort, which can stop early. Answer **(C)**.
6. [MCQ] Insertion sort is run on 9 different keys, and pass 1 inserts the second key. Which statement is **always** true after 3 passes?
   (A) The 3 smallest keys stand at the front
   (B) The first 4 keys are in order among themselves
   (C) The 3 largest keys stand at the end
   (D) The first 4 keys stand in their final places
   Answer: B
   Solution: **What was read?** Only the first 4 keys. The other keys are still in their old places. **What is certain?** The first 4 keys are sorted among themselves. **Not final.** The smallest key of all may still be the last one, so (A) and (D) can fail. (C) fits bubble sort. Answer **(B)**.
7. [MCQ] Bubble sort (from left to right) has made exactly **two** passes on a list of the keys 1 to 6. Which list is possible?
   (A) $[4, 3, 2, 1, 6, 5]$
   (B) $[1, 2, 6, 3, 4, 5]$
   (C) $[2, 3, 1, 5, 4, 6]$
   (D) $[3, 1, 4, 2, 5, 6]$
   Answer: D
   Solution: **After two passes** the two largest keys are final: 5 and 6 stand at the end in this order. **Check the ends.** Only (D) ends with 5, 6. (C) would fit one pass, because only the 6 is in its place. (B) and (A) do not end with 6 at all. Answer **(D)**.
8. [MCQ] Let $f(x)=x^4-8x^3+18x^2$ for $x\in\mathbb{R}$. Which ONE of the following is correct?
   (A) $f$ has exactly one local extreme value, a local minimum at $x=0$
   (B) $f$ has a local minimum at $x=0$ and a local maximum at $x=3$
   (C) $f$ has a local maximum at $x=0$ and a local minimum at $x=3$
   (D) $f$ has local minima at $x=0$ and at $x=3$
   Answer: A
   Solution: **Factor.** $f'(x)=4x^3-24x^2+36x=4x(x-3)^2$. **Signs.** The square never changes its sign, so $f'$ has the sign of $x$: $-,+,+$. **Read.** A minimum at 0 and nothing at 3. The curve is flat at 3 and keeps rising. Answer **(A)**.
9. [MCQ] The derivative of $f$ is $f'(x)=(x+1)^2(x-2)^3(x-4)$. How many local maxima and how many local minima has $f$?
   (A) No local maximum and one local minimum
   (B) Two local maxima and one local minimum
   (C) One local maximum and two local minima
   (D) One local maximum and one local minimum
   Answer: D
   Solution: **Which factors change the sign?** Those with an odd power: $(x-2)^3$ and $(x-4)$. At $-1$ the sign stays. **Signs of $f'$.** $+,+,-,+$ on the four parts. **Read.** $+\to-$ at 2 is a maximum, $-\to+$ at 4 is a minimum. Answer **(D)**.
10. [MCQ] $f$ is a polynomial with $f'(1)=0$, $f''(1)=0$ and $f'''(1)=6$. What happens at $x=1$?
   (A) $f$ has a local maximum at $1$
   (B) $f$ has no local extreme value at $1$
   (C) All three cases are possible
   (D) $f$ has a local minimum at $1$
   Answer: B
   Solution: **The slope near 1.** $f'(x)$ behaves like $\tfrac{6}{2}(x-1)^2=3(x-1)^2$. **Sign.** This is positive on both sides, so $f$ rises before and after 1. **So** there is no extreme value. An example is $(x-1)^3$. (C) would be right if only $f'(1)=f''(1)=0$ were known. Answer **(B)**.
11. [MCQ] For which value of $a$ does $f(x)=x^3+ax^2+3x$ have a local maximum **and** a local minimum?
   (A) $a=2$
   (B) $a=3$
   (C) $a=4$
   (D) $a=1$
   Answer: C
   Solution: **Derivative.** $f'(x)=3x^2+2ax+3$. **Two sign changes** need two different roots: $4a^2-36>0$, so $|a|>3$. **The border case.** For $a=3$, $f'(x)=3(x+1)^2$ has one double root, and the sign does not change. **So** only $a=4$ fits. Answer **(C)**.
12. [MCQ] Let $f(x)=3x^{4}-8x^{3}-18x^{2}$ for $x\in\mathbb{R}$. By how much do the two local minimum values of $f$ differ?
   (A) $128$
   (B) $4$
   (C) $7$
   (D) $135$
   Answer: A
   Solution: **Flat points.** $f'(x)=12x(x-3)(x+1)$, zero at $-1,0,3$. **Signs.** $-,+,-,+$: minima at $-1$ and $3$. **Values.** $f(-1)=-7$ and $f(3)=-135$. **Difference.** $128$. The number 4 is the distance of the points, not of the values. Answer **(A)**.
13. [MCQ] Let $M=I_6-\tfrac16\mathbf{1}\mathbf{1}^T$. What is the set of all solutions of $Mx=0$?
   (A) All multiples of $\mathbf{1}$, a line
   (B) All of $\mathbb{R}^6$
   (C) All vectors whose entries add up to 0, of dimension 5
   (D) Only $x=0$
   Answer: A
   Solution: **What does $M$ do?** It subtracts the mean from every entry. **When is nothing left?** Only if all entries are equal: $x=c\mathbf{1}$. **Check with the rank.** $M$ has rank 5, so the solutions have the dimension $6-5=1$. (C) is the set that $M$ leaves unchanged. Answer **(A)**.
14. [MCQ] $P=\dfrac{aa^T}{a^Ta}$ with $a\ne0$ in $\mathbb{R}^n$, $n\ge2$. What is the inverse of $H=I-2P$?
   (A) $I+2P$
   (B) $H$ has no inverse
   (C) $I-\tfrac12P$
   (D) $I-2P$
   Answer: D
   Solution: **Square it.** $H^2=I-4P+4P^2$. **Use $P^2=P$.** $H^2=I-4P+4P=I$. **So** $H$ is its own inverse: a mirror used twice gives back the vector. (B) would be right for $I-P$, which loses the part along $a$. Answer **(D)**.
15. [MCQ] $P$ is a projection matrix, so $P^2=P$. What is $(I+P)^{-1}$?
   (A) $I-2P$
   (B) $I-\tfrac12P$
   (C) $I-P$
   (D) $I+P$
   Answer: B
   Solution: **Try $I+cP$.** $(I+P)(I+cP)=I+(1+c)P+cP^2$. **Use $P^2=P$.** This is $I+(1+2c)P$. **Make it $I$.** $1+2c=0$ gives $c=-\tfrac12$. (C) forgets the term $cP^2$. Answer **(B)**.
16. [MCQ] Let $u=(1,2,3)^T$, $v=(2,0,-1)^T$ and $A=uv^T$. What are the rank and the trace of $A$?
   (A) Rank 1 and trace $6$
   (B) Rank 2 and trace $2$
   (C) Rank 1 and trace $-1$
   (D) Rank 3 and trace $-1$
   Answer: C
   Solution: **Rank.** Every row of $uv^T$ is a multiple of $v^T$: rank 1. **Diagonal.** The entries are $u_iv_i$: $2,0,-3$. **Trace.** Their sum is $v^Tu=-1$. The number 6 is the sum of **all** entries of $A$. Answer **(C)**.
17. [MCQ] Which of these matrices projects every vector of $\mathbb{R}^2$ **at a right angle** onto a line?
   (A) $\begin{bmatrix}\tfrac{1}{5}&\tfrac{2}{5}\\\tfrac{2}{5}&\tfrac{4}{5}\end{bmatrix}$
   (B) $\begin{bmatrix}1&1\\0&0\end{bmatrix}$
   (C) $\begin{bmatrix}0&1\\1&0\end{bmatrix}$
   (D) $\begin{bmatrix}\tfrac{1}{2}&-\tfrac{1}{2}\\\tfrac{1}{2}&\tfrac{1}{2}\end{bmatrix}$
   Answer: A
   Solution: **Two tests.** $P^2=P$ and $P^T=P$. **(A)** passes both; it is $\tfrac{aa^T}{a^Ta}$ with $a=(1,2)^T$. **(B)** has $P^2=P$ but is not symmetric: it projects at a slant. **(C)** has $P^2=I$, a mirror. **(D)** is not symmetric and turns the vector. Answer **(A)**.
18. [MCQ] Let $M=I_4-\tfrac14\mathbf{1}\mathbf{1}^T$ and $x=(1,2,3,6)^T$. What is $\lVert Mx\rVert^2$?
   (A) $0$
   (B) $\tfrac{7}{2}$
   (C) $50$
   (D) $14$
   Answer: D
   Solution: **Mean.** $3$. **Entries of $Mx$.** $(-2,-1,0,3)^T$. **Squares.** $4+1+0+9=14$. The number 50 is $\lVert x\rVert^2$, and 3.5 is the variance, which divides by 4 as well. The **sum** of the entries of $Mx$ is 0. Answer **(D)**.

## S2 · Day 2 — Ends, pairs, subsets, unit vectors (Q19–36)

19. [MCQ] Let $f(x)=x^{3}-3x^{2}-9x+7$ for $x\in[-2,2]$. What is the absolute **minimum** value of $f$?
   (A) $12$
   (B) $-20$
   (C) $5$
   (D) $-15$
   Answer: D
   Solution: **Flat points.** $f'(x)=3(x+1)(x-3)$: $-1$ is inside, 3 is **outside** and drops out. **Candidates.** $f(-2)=5$, $f(-1)=12$, $f(2)=-15$. **Smallest.** $-15$, at the end $x=2$. The number $-20$ is $f(3)$, a value that is not reached on this interval. Answer **(D)**.
20. [MCQ] Let $f(x)=x+\dfrac4x$ for $x\in[1,5]$. What are the smallest and the largest value of $f$?
   (A) $4$ and $5.8$
   (B) $4$ and $5$
   (C) $2$ and $5$
   (D) $5$ and $5.8$
   Answer: A
   Solution: **Flat point.** $f'(x)=1-\tfrac4{x^2}=0$ gives $x=2$ ($-2$ is outside). **Values.** $f(1)=5$, $f(2)=4$, $f(5)=5.8$. **Answer.** Smallest 4, largest 5.8. (B) forgets the right end, (D) forgets the flat point, and (C) mixes the points 2 and 5 with the values. Answer **(A)**.
21. [MCQ] What is the absolute **maximum** value of $f(x)=x^2-8\ln x$ on $[1,e]$?
   (A) $e^2-8$
   (B) $1$
   (C) $4-8\ln2$
   (D) $0$
   Answer: B
   Solution: **Flat point.** $f'(x)=2x-\tfrac8x=0$ gives $x=2$, inside. **Values.** $f(1)=1$, $f(2)=4-8\ln2\approx-1.5$, $f(e)=e^2-8\approx-0.6$. **Largest.** 1, at the left end. (C) is the minimum: a flat point is not always the maximum. Answer **(B)**.
22. [MCQ] Let $f(x)=|x|+|x-2|$ for $x\in[-1,3]$. At how many points does $f$ take its absolute **minimum** value?
   (A) Two
   (B) One
   (C) Infinitely many
   (D) Three
   Answer: C
   Solution: **Between 0 and 2.** $f(x)=x+(2-x)=2$, a flat piece. **Outside.** $f$ is larger: $f(-1)=4$ and $f(3)=4$. **So** every $x\in[0,2]$ gives the minimum value 2. The minimum **value** is one number, but it may be taken at many points. (A) counts only the corners 0 and 2. Answer **(C)**.
23. [MCQ] Let $f(x)=x^2-2ax$ for $x\in[0,4]$. For which $a$ is the absolute maximum attained at **both** ends?
   (A) $a=2$
   (B) $a=4$
   (C) $a=1$
   (D) $a=8$
   Answer: A
   Solution: **Shape.** The parabola opens upwards, so the maximum stands at an end. **Values.** $f(0)=0$ and $f(4)=16-8a$. **Equal.** $16-8a=0$ gives $a=2$: the flat point $x=a$ is then the middle of the interval. For $a=4$ the flat point is the right end, and the maximum is only at 0. Answer **(A)**.
24. [MCQ] Let $f(x)=x^2$ for $x$ in the **open** interval $(-1,2)$. Which statement is correct?
   (A) $f$ has the absolute minimum 1 and the absolute maximum 4
   (B) $f$ has neither an absolute minimum nor an absolute maximum
   (C) $f$ has the absolute minimum 0 and the absolute maximum 4
   (D) $f$ has the absolute minimum 0 and no absolute maximum
   Answer: D
   Solution: **Minimum.** $x=0$ is inside, and $f(0)=0$ is the smallest value. **Maximum.** The values come as near to 4 as you like for $x\to2$, but 2 does not belong to the interval. **So** there is no largest value. On the closed interval $[-1,2]$ the maximum would be 4. Answer **(D)**.
25. [MCQ] An array of 7 different keys has 9 inversions. How many inversions has the array when it is written **backwards**?
   (A) $9$
   (B) $12$
   (C) $30$
   (D) $21$
   Answer: B
   Solution: **All pairs.** $\binom72=21$. **One pair.** It is in the wrong order either in the array or in the reversed array, never in both. **Subtract.** $21-9=12$. Answer **(B)**.
26. [MCQ] In the sorted array $[1,2,\dots,6]$ the first and the last key are exchanged. How many swaps of neighbours does insertion sort then need?
   (A) $1$
   (B) $15$
   (C) $9$
   (D) $5$
   Answer: C
   Solution: **The array.** $[6, 2, 3, 4, 5, 1]$. **Inversions.** The 6 in front is larger than 5 keys behind it. The 1 at the end is smaller than 5 keys before it. The pair (6, 1) was counted twice. **Count.** $5+5-1=9$. One far swap can cost many swaps of neighbours. Answer **(C)**.
27. [MCQ] All $5!$ orders of 5 different keys are equally likely. What is the **mean** number of swaps that insertion sort makes?
   (A) $10$
   (B) $2$
   (C) $\tfrac{25}{2}$
   (D) $5$
   Answer: D
   Solution: **Swaps = inversions.** There are $\binom52=10$ pairs. **One pair** stands in the wrong order in half of all orders. **Mean.** $10\cdot\tfrac12=5$. The number 10 belongs to the reversed list, the worst case. Answer **(D)**.
28. [MCQ] How many subsets of $\{1,2,\dots,8\}$ contain **at least one** multiple of 3?
   (A) $3$
   (B) $255$
   (C) $192$
   (D) $64$
   Answer: C
   Solution: **Multiples of 3.** 3 and 6. **None of them.** The other 6 numbers are free: $2^{6}=64$ subsets. **Subtract.** $2^{8}-2^{6}=256-64=192$. The number 64 counts the opposite. Answer **(C)**.
29. [MCQ] A **non-empty** subset of $\{1,2,\dots,6\}$ is chosen at random. What is the probability that its smallest element is 2?
   (A) $\tfrac{16}{63}$
   (B) $\tfrac{5}{21}$
   (C) $\tfrac{1}{4}$
   (D) $\tfrac{1}{6}$
   Answer: A
   Solution: **What is fixed?** 1 is not in the set, 2 is in it. **What is free?** The numbers 3 to 6: $2^{4}=16$ sets. **All sets.** $2^{6}-1=63$ non-empty ones. **Probability.** $\tfrac{16}{63}$. (C) forgets that the empty set is not allowed, and (B) also leaves out the set $\{2\}$. Answer **(A)**.
30. [MCQ] How many subsets with exactly **three** elements has $\{1,2,\dots,7\}$ whose product is even?
   (A) $112$
   (B) $31$
   (C) $4$
   (D) $35$
   Answer: B
   Solution: **All triples.** $\binom73=35$. **Odd product.** All three from the 4 odd numbers: $\binom43=4$. **Subtract.** $35-4=31$. (A) counts subsets of every size. Answer **(B)**.
31. [MCQ] How many pairs $(A,B)$ of subsets of $\{1,2,3,4\}$ satisfy $A\subseteq B$?
   (A) $256$
   (B) $16$
   (C) $81$
   (D) $70$
   Answer: C
   Solution: **Look at one number.** It has three allowed places: in both sets, only in $B$, or in neither. The fourth place, only in $A$, is forbidden. **All numbers.** $3^{4}=81$. (A) would allow all four places. Answer **(C)**.
32. [MCQ] What is the largest value of $x^TAx$ over all unit vectors $x$, for $A=\begin{bmatrix}2&2\\2&5\end{bmatrix}$?
   (A) $7$
   (B) $9$
   (C) $5$
   (D) $6$
   Answer: D
   Solution: **Largest value = largest eigenvalue.** **Find it.** Sum 7 and product $2\cdot5-2\cdot2=6$: the eigenvalues are 6 and 1. **Answer.** 6, reached along $(1,2)$. The number 5 is only the value at $(0,1)$, 7 is the trace, and 9 is $x^TAx$ at $x=(0,1)$ plus the two entries beside the diagonal. Answer **(D)**.
33. [MCQ] $A=\begin{bmatrix}1&0\\0&3\end{bmatrix}$. What is the largest value of $x^TAx$ over all $x$ with $x^Tx=4$?
   (A) $12$
   (B) $6$
   (C) $4$
   (D) $3$
   Answer: A
   Solution: **Unit vectors.** The largest value is the largest eigenvalue, 3. **Here** $x=2u$ with a unit vector $u$, because $x^Tx=4$. **Scale.** $x^TAx=4\,u^TAu$, so the largest value is $4\cdot3=12$. The factor enters **squared**: (B) multiplies only once. Answer **(A)**.
34. [MCQ] Let $B=cI_4-\mathbf{1}\mathbf{1}^T$ with $\mathbf{1}\in\mathbb{R}^4$. For which $c$ is $x^TBx>0$ for **every** $x\ne0$?
   (A) $c>1$
   (B) $c>4$
   (C) $c>\tfrac14$
   (D) $c>0$
   Answer: B
   Solution: **Eigenvalues of $\mathbf{1}\mathbf{1}^T$.** 4 along $\mathbf{1}$, and 0 for the vectors perpendicular to it. **Eigenvalues of $B$.** $c-4$ and $c$. **All positive** needs $c>4$. Test $x=\mathbf{1}$: $x^TBx=4c-16$, which is negative for $c=2$. Answer **(B)**.
35. [MCQ] Let $u=(2,3,6)^T$. What is the largest value of $(u^Tx)^2$ over all unit vectors $x\in\mathbb{R}^3$?
   (A) $49$
   (B) $7$
   (C) $11$
   (D) $36$
   Answer: A
   Solution: **Write it as a form.** $(u^Tx)^2=x^T(uu^T)x$. **Eigenvalues of $uu^T$.** $u^Tu=49$ along $u$, else 0. **Largest.** 49, for $x=u/\lVert u\rVert$. The number 7 is $\lVert u\rVert$, the largest value of $u^Tx$ without the square, and 36 belongs to the unit vector $(0,0,1)$. Answer **(A)**.
36. [MCQ] Let $A=\begin{bmatrix}4&1\\1&4\end{bmatrix}$. Which number is **not** a value of $x^TAx$ for any unit vector $x\in\mathbb{R}^2$?
   (A) $5$
   (B) $5.5$
   (C) $3$
   (D) $4$
   Answer: B
   Solution: **Eigenvalues.** $4-1=3$ along $(1,-1)$ and $4+1=5$ along $(1,1)$. **All values.** While $x$ turns round the circle, $x^TAx$ takes every number from 3 to 5, the ends included. **Outside.** Only $5.5$. Answer **(B)**.

## S3 · Day 3 — Splits, joins, slopes, tables of dot products (Q37–54)

37. [MCQ] 10-fold cross-validation compares every combination of 4 values of one setting with 3 values of another. How many times is a model trained, before the final training on all the data?
   (A) $120$
   (B) $12$
   (C) $108$
   (D) $70$
   Answer: A
   Solution: **Combinations.** $4\cdot3=12$ candidates. **Each candidate** is trained once for each fold: 10 times. **Together.** $12\cdot10=120$. (D) adds the two settings, but every value of one is tried with every value of the other. Answer **(A)**.
38. [MCQ] | $x$ | 1 | 2 | 4 | 8 | 13 | 15 |
   | --- | --- | --- | --- | --- | --- | --- |
   | Class | P | P | Q | P | Q | Q |
   A classifier takes the majority of the **three** nearest training samples (distance $|x-x'|$). It is judged by leave-one-out cross-validation. How many of the 6 samples are classified wrongly?
   (A) $3$
   (B) $2$
   (C) $4$
   (D) $0$
   Answer: B
   Solution: **Leave the sample out** and look at its three nearest neighbours among the others. **One by one.** 1 gets P, 2 gets P, 4 gets P, 8 gets Q, 13 gets Q, 15 gets Q. **Compare with the true classes.** 2 wrong. A sample must never vote for itself. Answer **(B)**.
39. [MCQ] A model answers every question with the **mean** of its training values. The data are $y=1, 4, 7$. What is the mean squared error by leave-one-out cross-validation?
   (A) $0$
   (B) $40.5$
   (C) $6$
   (D) $13.5$
   Answer: D
   Solution: **Leave one out, take the mean of the other two.** 1: $5.5$, 4: $4$, 7: $2.5$. **Errors.** $-4.5,\ 0,\ 4.5$. **Mean of the squares.** $13.5$. The number 6 is the error on the training data itself: it is smaller, because each value helped to make its own answer. Answer **(D)**.
40. [MCQ] **R**
   | $K$ | $A$ |
   | --- | --- |
   | 1 | a |
   | 2 | b |
   | 3 | NULL |
   | 4 | a |
   **S**
   | $A$ | $V$ |
   | --- | --- |
   | a | 10 |
   | b | 20 |
   | c | 30 |
   How many rows does `SELECT * FROM R, S WHERE R.A = S.A` return?
   (A) $12$
   (B) $4$
   (C) $3$
   (D) $5$
   Answer: C
   Solution: **Row by row of R.** $K=1$ finds a, $K=2$ finds b, $K=4$ finds a. **NULL.** A comparison with NULL is unknown, not true, so $K=3$ finds nothing. **Count.** 3. The row c of S has no partner and is lost too. The full product would have $4\cdot3=12$ rows. Answer **(C)**.
41. [MCQ] $R$ has 5 rows, and in 3 of them $F=1$. $S$ has 4 rows. How many rows does `SELECT * FROM R, S WHERE R.F = 1` return?
   (A) $20$
   (B) $3$
   (C) $12$
   (D) $7$
   Answer: C
   Solution: **No join condition.** The query never compares R with S, so every row of R meets every row of S. **After the filter.** 3 rows of R are left. **Product.** $3\cdot4=12$. (B) would need a condition that gives each row of R one partner. Answer **(C)**.
42. [MCQ] **R**
   | $A$ | $B$ | $C$ |
   | --- | --- | --- |
   | p | 5 | x |
   | q | 12 | y |
   | r | 20 | x |
   | s | 8 | y |
   | t | 15 | z |
   How many rows does `SELECT * FROM R WHERE NOT (B > 10 OR C = 'x')` return?
   (A) $0$
   (B) $3$
   (C) $4$
   (D) $1$
   Answer: D
   Solution: **Move the NOT inside.** NOT ($p$ OR $q$) is (NOT $p$) AND (NOT $q$). **So** the row needs $B\le10$ **and** $C\ne x$. **Check.** Only s, with 8 and y. **Count.** 1. Keeping the OR after moving the NOT gives 4 rows. Answer **(D)**.
43. [MCQ] Let $f(x)=\dfrac{1}{1+e^{-x}}$. What is $f(\ln3)$?
   (A) $\tfrac{3}{4}$
   (B) $\tfrac{1}{4}$
   (C) $\tfrac{1}{3}$
   (D) $3$
   Answer: A
   Solution: **The exponential.** $e^{-\ln3}=\tfrac13$. **Put it in.** $\dfrac1{1+\frac13}=\tfrac34$. **Check.** $\ln3>0$, so the value must lie between $\tfrac12$ and 1. (B) is $f(-\ln3)$. Answer **(A)**.
44. [MCQ] Let $f(x)=\dfrac{1}{1+e^{-x}}$. For which $a$ is $f(a)=0.8$?
   (A) $a=\ln0.8$
   (B) $a=\ln4$
   (C) $a=\ln1.25$
   (D) $a=4$
   Answer: B
   Solution: **Turn it round.** $1+e^{-a}=\tfrac1{0.8}=1.25$. **So** $e^{-a}=0.25$ and $a=\ln4$. **Short way.** $a=\ln\tfrac{f}{1-f}=\ln\tfrac{0.8}{0.2}$. (D) forgets the logarithm: 4 is the ratio itself. Answer **(B)**.
45. [MCQ] Let $f(x)=\dfrac{1}{1+e^{-x}}$. What is the derivative of $\ln f(x)$?
   (A) $f(x)$
   (B) $f(x)\,(1-f(x))$
   (C) $1-f(x)$
   (D) $\dfrac{1}{f(x)}$
   Answer: C
   Solution: **Chain rule.** $\left(\ln f\right)'=\dfrac{f'}{f}$. **Put in $f'=f(1-f)$.** $\dfrac{f(1-f)}{f}=1-f$. (B) is $f'$ alone, and (D) forgets the inner derivative. Answer **(C)**.
46. [MCQ] Let $f(x)=\dfrac{1}{1+e^{-x}}$, and let $f(a)=\tfrac13$. What is $f(a+\ln2)$?
   (A) $\tfrac12$
   (B) $\tfrac16$
   (C) $\tfrac13+\ln2$
   (D) $\tfrac23$
   Answer: A
   Solution: **The ratio** $\tfrac{f}{1-f}$ is $e^{x}$. At $a$ it is $\tfrac{1/3}{2/3}=\tfrac12$. **Add $\ln2$.** The ratio is multiplied by 2 and becomes 1. **Back.** $f=1-f$ gives $f=\tfrac12$. (D) doubles the value $f$ instead of the ratio. Answer **(A)**.
47. [MCQ] The tangent line to $f(x)=\dfrac{1}{1+e^{-x}}$ at $x=0$ reaches the height 1 at
   (A) $x=4$
   (B) $x=2$
   (C) no $x$, because $f(x)<1$ for all $x$
   (D) $x=1$
   Answer: B
   Solution: **Point and slope.** $f(0)=\tfrac12$ and $f'(0)=\tfrac14$. **Line.** $y=\tfrac12+\tfrac x4$. **Height 1.** $\tfrac x4=\tfrac12$ gives $x=2$. The curve stays below 1, but its tangent line does not. Answer **(B)**.
48. [MCQ] For two vectors, $A_{ij}=x_i^Tx_j$ gives $A=\begin{bmatrix}4&2\\2&9\end{bmatrix}$. What is the distance $\lVert x_1-x_2\rVert$?
   (A) $\sqrt{17}$
   (B) $1$
   (C) $\sqrt{13}$
   (D) $3$
   Answer: D
   Solution: **Multiply out.** $\lVert x_1-x_2\rVert^2=x_1^Tx_1-2x_1^Tx_2+x_2^Tx_2$. **Numbers.** $4-2\cdot2+9=9$. **Root.** $3$. (C) leaves the middle term out, (A) has its sign wrong, and (B) subtracts the lengths $3-2$. Answer **(D)**.
49. [MCQ] For two vectors, $A_{ij}=x_i^Tx_j$ gives $A=\begin{bmatrix}4&3\\3&9\end{bmatrix}$. What is the angle between $x_1$ and $x_2$?
   (A) $45^\circ$
   (B) $30^\circ$
   (C) $60^\circ$
   (D) $90^\circ$
   Answer: C
   Solution: **Lengths.** The diagonal holds the squares: $\lVert x_1\rVert=2$, $\lVert x_2\rVert=3$. **Cosine.** $\tfrac{3}{2\cdot3}=\tfrac12$. **Angle.** $60^\circ$. Forgetting the roots would give $\tfrac{3}{36}$, which is no known angle. Answer **(C)**.
50. [MCQ] Which matrix **cannot** be a matrix of dot products $A_{ij}=x_i^Tx_j$ of two real vectors?
   (A) $\begin{bmatrix}4&0\\0&0\end{bmatrix}$
   (B) $\begin{bmatrix}1&1\\1&1\end{bmatrix}$
   (C) $\begin{bmatrix}2&1\\1&2\end{bmatrix}$
   (D) $\begin{bmatrix}1&2\\2&1\end{bmatrix}$
   Answer: D
   Solution: **The test.** $z^TAz=\lVert Xz\rVert^2$ is never negative, so $\det A\ge0$. **Determinants.** (D): $-3$. (C): 3. (B): 0, two equal vectors. (A): 0, the second vector is zero. **So** (D) is impossible: with length 1 each, the dot product cannot be 2. Answer **(D)**.
51. [MCQ] Three vectors in $\mathbb{R}^5$ have the matrix $A_{ij}=x_i^Tx_j$ with $\det A=12$. Then $x_1$ is replaced by $2x_1$. What is $\det A$ now?
   (A) $12$
   (B) $48$
   (C) $24$
   (D) $96$
   Answer: B
   Solution: **What changes?** The first row and the first column of $A$ are each multiplied by 2. **Determinant.** One factor for the row and one for the column: $2\cdot2=4$. **New value.** $4\cdot12=48$. (C) counts the row only. Answer **(B)**.
52. [MCQ] $X$ is a $3\times5$ matrix of rank 3. What is the dimension of the set of all $z$ with $X^TXz=0$?
   (A) $2$
   (B) $5$
   (C) $3$
   (D) $0$
   Answer: A
   Solution: **Same solutions.** $X^TXz=0$ gives $z^TX^TXz=\lVert Xz\rVert^2=0$, so $Xz=0$. **Dimension.** $n-\operatorname{rank}X=5-3=2$. (D) would hold for independent columns, but five columns in $\mathbb{R}^3$ cannot be independent. Answer **(A)**.
53. [MCQ] The three columns of the $4\times3$ matrix $X$ are perpendicular to each other and have the lengths 2, 3 and 4. What is $\det(X^TX)$?
   (A) $0$
   (B) $576$
   (C) $24$
   (D) $29$
   Answer: B
   Solution: **Entries.** Beside the diagonal the dot products are 0. On it stand the **squares** of the lengths: 4, 9, 16. **Product.** $4\cdot9\cdot16=576$. (C) multiplies the lengths, (D) adds the squares. $XX^T$, of size $4\times4$, would have the determinant 0. Answer **(B)**.
54. [MCQ] $X^TX=\begin{bmatrix}5&2\\2&2\end{bmatrix}$. What is the largest length of $Xz$ over all unit vectors $z$?
   (A) $\sqrt6$
   (B) $\sqrt5$
   (C) $6$
   (D) $\sqrt7$
   Answer: A
   Solution: **Square of the length.** $\lVert Xz\rVert^2=z^TX^TXz$. **Largest value.** The largest eigenvalue of $X^TX$: sum 7, product 6, so 6 and 1. **Length.** $\sqrt6$. (C) forgets the root, and $\sqrt5$ is only the length for $z=(1,0)$. Answer **(A)**.

## S4 · Day 4 — Halving, sharing, pruning, fitting (Q55–72)

55. [MCQ] What is the largest number of three-way comparisons of binary search in a sorted array of 2000 keys?
   (A) $1000$
   (B) $11$
   (C) $12$
   (D) $10$
   Answer: B
   Solution: **Powers of two.** $2^{10}=1024\le2000<2048=2^{11}$. **Rule.** $\lfloor\lg n\rfloor+1=10+1=11$. **Why plus one?** After 10 halvings one key is left, and it must still be compared. Answer **(B)**.
56. [MCQ] Each of the 7 keys of a sorted array is searched equally often by binary search. What is the **mean** number of three-way comparisons?
   (A) $\tfrac{24}{7}$
   (B) $3$
   (C) $2$
   (D) $\tfrac{17}{7}$
   Answer: D
   Solution: **Found with 1 comparison:** 1 key. **With 2:** 2 keys. **With 3:** 4 keys. **Mean.** $\dfrac{1\cdot1+2\cdot2+4\cdot3}{7}=\tfrac{17}{7}$. The number 2 is the mean of 1, 2 and 3, which forgets that most keys lie deep. Answer **(D)**.
57. [MCQ] A sorted array has 20 different keys. How many of them does binary search find with **exactly 4** three-way comparisons?
   (A) $8$
   (B) $16$
   (C) $5$
   (D) $4$
   Answer: A
   Solution: **Levels.** One comparison finds 1 key, two find 2, three find 4, four find 8. **Do they exist?** $1+2+4+8=15\le20$, so the fourth level is full. **Answer.** 8. The other $20-15=5$ keys need five comparisons. Answer **(A)**.
58. [MCQ] Binary search looks for 45 in a sorted array. Which list **cannot** be the keys it reads, in this order?
   (A) $10,\ 90,\ 30,\ 80,\ 45$
   (B) $20,\ 70,\ 50,\ 30,\ 45$
   (C) $60,\ 25,\ 48,\ 20,\ 45$
   (D) $80,\ 60,\ 20,\ 40,\ 45$
   Answer: C
   Solution: **Keep the limits.** After a smaller key everything must be larger than it, after a larger key everything must be smaller. **(C)** After 25 every key must be larger than 25, but 20 comes later. The other three stay between their limits; big jumps are allowed. Answer **(C)**.
59. [MCQ] How many solutions has $x_1+x_2+x_3+x_4=10$ in **positive** integers?
   (A) $84$
   (B) $126$
   (C) $120$
   (D) $286$
   Answer: A
   Solution: **Give 1 to each.** 6 are left for 4 variables that may be 0. **Stars and bars.** $\binom{6+3}{3}=\binom93=84$. **Short way.** Choose 3 of the 9 gaps between 10 stars. (D) counts the solutions with zeros. Answer **(A)**.
60. [MCQ] How many solutions has $x_1+x_2+x_3=8$ in integers with $0\le x_i\le5$?
   (A) $39$
   (B) $45$
   (C) $27$
   (D) $21$
   Answer: C
   Solution: **Without the upper limit.** $\binom{10}2=45$. **One variable too large.** Give it 6 first: 2 are left, $\binom42=6$ ways. Two variables cannot both reach 6. **Subtract for each of the three.** $45-3\cdot6=27$. (A) subtracts only once. Answer **(C)**.
61. [MCQ] 5 **different** gifts are given to 3 children, and a child may get any number of them, also none. In how many ways?
   (A) $10$
   (B) $125$
   (C) $21$
   (D) $243$
   Answer: D
   Solution: **Different gifts** are not stars and bars. **One gift** has 3 choices. **All gifts.** $3^{5}=243$. (B) has the base and the exponent the wrong way round. (C) would be right for **equal** gifts, where only the numbers count. Answer **(D)**.
62. [MCQ] How many solutions has $x_1+x_2+x_3=12$ in non-negative **even** integers?
   (A) $91$
   (B) $28$
   (C) $55$
   (D) $10$
   Answer: B
   Solution: **Write** $x_i=2y_i$. **New equation.** $y_1+y_2+y_3=6$ with $y_i\ge0$. **Count.** $\binom{8}{2}=28$. (D) would need $y_i\ge1$, and (A) forgets the word “even”. Answer **(B)**.
63. [MCQ] The root is a MAX node, and its three children are MIN nodes with the leaves $(6,9,7),\ (5,8,10),\ (8,4,3)$ from left to right. How many leaves does alpha-beta pruning read?
   (A) $5$
   (B) $9$
   (C) $6$
   (D) $7$
   Answer: C
   Solution: **First child.** All 3 leaves: value 6, so $\alpha=6$. **Second child.** The leaf 5 is $\le6$: stop after 1 leaf. **Third child.** 8 is no reason to stop, then $4\le6$: stop after 2 leaves. **Together.** $3+1+2=6$. The root value is 6. Answer **(C)**.
64. [MCQ] The root is a **MAX** node, its two children are MIN nodes, and their children are MAX nodes with two leaves each: $\{(3,8),(5,2)\}$ on the left and $\{(7,1),(9,6)\}$ on the right. What is the minimax value of the root?
   (A) $9$
   (B) $7$
   (C) $3$
   (D) $5$
   Answer: B
   Solution: **Lowest MAX nodes.** 8 and 5 on the left, 7 and 9 on the right. **MIN nodes.** $\min(8,5)=5$ and $\min(7,9)=7$. **Root.** $\max(5,7)=7$. (A) is the largest leaf: MIN will not let MAX reach it. Answer **(B)**.
65. [MCQ] The root is a MAX node. Its children are MIN nodes with the leaves $(7,5),\ (4,9),\ (6,2)$ from left to right. Which leaves does alpha-beta pruning **not** read?
   (A) 9, 6 and 2
   (B) Only 2
   (C) 9 and 2
   (D) Only 9
   Answer: D
   Solution: **First child.** $\min(7,5)=5$, so $\alpha=5$. **Second child.** $4\le5$: stop, 9 is not read. **Third child.** $6>5$ is no reason to stop, so 2 is read as well. **Skipped.** Only 9. A cut needs a leaf that is $\le\alpha$, and it can only skip leaves that come **after** it. Answer **(D)**.
66. [MCQ] The children of the nodes of a game tree are put into another order. What can change when alpha-beta pruning is run again?
   (A) The number of leaves that are read, but not the root value
   (B) The root value, but not the number of leaves that are read
   (C) Both the root value and the number of leaves
   (D) Neither of them
   Answer: A
   Solution: **Root value.** It is a maximum of minima, and these do not depend on the order. Pruning skips only leaves that cannot change it. **Work.** If the good moves come first, the limits become sharp early and more leaves are skipped. **So** only the work changes. Answer **(A)**.
67. [MCQ] The root is a MAX node with two MIN children. Their leaves are $(5,8)$ and $(x,7)$. For which $x$ is the root value equal to $x$?
   (A) $x=3$
   (B) $x=8$
   (C) $x=4$
   (D) $x=6$
   Answer: D
   Solution: **Children.** $\min(5,8)=5$ and $\min(x,7)$. **Root.** $\max(5,\min(x,7))$. **It equals $x$** only if $5\le x\le7$: below 5 the first child wins, above 7 the leaf 7 is smaller. **So** $x=6$. For $x=8$ the root value is 7. Answer **(D)**.
68. [MCQ] Alpha-beta pruning reaches a **MAX** node with $\alpha=4$ and $\beta=9$. Its first child returns the value $v$. For which $v$ are the other children skipped?
   (A) $v=8$
   (B) $v=5$
   (C) $v=10$
   (D) $v=3$
   Answer: C
   Solution: **A MAX node can only grow.** Its value will be at least $v$. **Who stops it?** The MIN node above already has a choice worth 9. It will not come here if the value is $\ge9$. **So** $v=10$. A small value such as 3 stops a MIN node, not a MAX node. Answer **(C)**.
69. [MCQ] The model $y=wx$ is fitted by least squares to the points $(1,2),\ (2,3),\ (3,7)$. What is the best $w$?
   (A) $\tfrac{29}{14}$
   (B) $\tfrac{5}{2}$
   (C) $2$
   (D) $\tfrac{35}{18}$
   Answer: A
   Solution: **Two sums.** $\sum xy=2+6+21=29$ and $\sum x^2=1+4+9=14$. **Divide.** $w=\tfrac{29}{14}\approx2.07$. (C) is $\tfrac{\sum y}{\sum x}$, (D) is the mean of the three ratios, and (B) is the slope of a line that may also have an intercept. Answer **(A)**.
70. [MCQ] The model $y=a+bx$ is fitted by least squares to $(1,3),\ (2,2),\ (3,5),\ (6,10)$. What is the best slope $b$?
   (A) $\tfrac{7}{5}$
   (B) $\tfrac{11}{7}$
   (C) $\tfrac{41}{25}$
   (D) $\tfrac{5}{3}$
   Answer: B
   Solution: **Means.** $\bar x=3$ and $\bar y=5$. **Deviations.** $\sum(x-\bar x)(y-\bar y)=22$ and $\sum(x-\bar x)^2=14$. **Slope.** $b=\tfrac{11}{7}$. **Intercept.** $a=\bar y-b\bar x=\tfrac{2}{7}$. (C) forgets the intercept: it uses $\tfrac{\sum xy}{\sum x^2}$. Answer **(B)**.
71. [MCQ] The model $y=wx$ is fitted by least squares, and the best slope is $w$. Then a new point $(x_0,wx_0)$ with $x_0\ne0$ is added and the model is fitted again. What happens to the best slope?
   (A) It stays the same
   (B) It cannot be known without the data
   (C) It moves towards 0
   (D) It becomes larger if $x_0>0$
   Answer: A
   Solution: **The new point lies on the old line,** so its squared error is 0 for $w$. **For any other slope** the old errors are larger and the new one is not 0. **So** $w$ is still best. **In formulas.** $\tfrac{S+wx_0^2}{Q+x_0^2}=w$, because $S=wQ$. Answer **(A)**.
72. [MCQ] The model $y=wx$ is fitted by least squares to three points with $x=1,2,3$. The $y$ of the point with $x=3$ is raised by 5. By how much does the best $w$ grow?
   (A) $5$
   (B) $\tfrac{5}{3}$
   (C) $\tfrac{15}{14}$
   (D) $\tfrac{5}{14}$
   Answer: C
   Solution: **Formula.** $w=\dfrac{\sum xy}{\sum x^2}$. **What changes?** Only the top, by $3\cdot5=15$. **Bottom.** $1+4+9=14$. **Growth.** $\tfrac{15}{14}$. A point far from 0 pulls more: the same change at $x=1$ would move $w$ by $\tfrac{5}{14}$ only. Answer **(C)**.

## S5 · Week 3 repair (Q73–90)

73. [MCQ] **r**
   | $name$ | $skill$ |
   | --- | --- |
   | Ann | x |
   | Ann | y |
   | Ann | z |
   | Bob | x |
   | Bob | z |
   | Cid | x |
   | Cid | y |
   | Dan | z |
   $s(skill)$ holds the values x and y. How many tuples has $r\div s$?
   (A) $4$
   (B) $2$
   (C) $1$
   (D) $3$
   Answer: B
   Solution: **The question.** Which names stand with **every** skill of $s$? **Check.** Ann has x and y, Bob lacks y, Cid has both, Dan has neither. **Count.** 2. More skills than needed, like Ann's z, do no harm. Counting the names with at least one of the skills gives 3. Answer **(B)**.
74. [MCQ] Which expression is equal to $\sigma_{p\,\vee\,q}(r)$ for every relation $r$ and all conditions $p$ and $q$?
   (A) $\sigma_p(\sigma_q(r))$
   (B) $\sigma_p(r)\cap\sigma_q(r)$
   (C) $r\setminus\sigma_{p\wedge q}(r)$
   (D) $\sigma_p(r)\cup\sigma_q(r)$
   Answer: D
   Solution: **Or.** A tuple stays if it meets $p$, or $q$, or both: the union. **And.** (A) and (B) both keep only the tuples that meet the two conditions, which is $\sigma_{p\wedge q}(r)$. **(C)** keeps the tuples that miss at least one condition, also those that miss both. Answer **(D)**.
75. [MCQ] **r**
   | $A$ | $B$ |
   | --- | --- |
   | 1 | 5 |
   | 1 | 6 |
   | 2 | 5 |
   | 3 | 9 |
   **s**
   | $A$ | $C$ |
   | --- | --- |
   | 1 | 7 |
   | 1 | 8 |
   | 2 | 7 |
   | 2 | 9 |
   | 4 | 1 |
   How many tuples has $r\bowtie s$?
   (A) $6$
   (B) $4$
   (C) $3$
   (D) $20$
   Answer: A
   Solution: **Shared column.** $A$, and it is a key of neither table. **Multiply for each value.** $A=1$: $2\cdot2=4$. $A=2$: $1\cdot2=2$. 3 and 4 have no partner. **Add.** 6. The limit “at most as many rows as $r$” holds only if $A$ is a key of $s$. Answer **(A)**.
76. [MCQ] $A$ and $B$ are relations with the same attributes. What is $A\setminus(A\setminus B)$?
   (A) $A\cup B$
   (B) $B$
   (C) $A\cap B$
   (D) $B\setminus A$
   Answer: C
   Solution: **Inside.** $A\setminus B$ is the part of $A$ that is not in $B$. **Take it away from $A$.** The part of $A$ that **is** in $B$ is left: $A\cap B$. **Test.** $A=\{1,2,3\}$, $B=\{2,3,4\}$: $A\setminus\{1\}=\{2,3\}$. (B) holds only if $B\subseteq A$. Answer **(C)**.
77. [MCQ] A person can have several degrees, and each degree has a title, a college and a year. How is the attribute **degree** of the entity set $person$ described?
   (A) Multivalued, but not composite
   (B) Composite and multivalued
   (C) Composite and derived
   (D) Derived and multivalued
   Answer: B
   Solution: **Several values?** Yes, one for each degree: multivalued. **Parts?** Title, college and year: composite. **Computed from another attribute?** No, so it is not derived. The two words answer different questions, and an attribute can be both. Answer **(B)**.
78. [MCQ] **staff**
   | $id$ | $mgr$ |
   | --- | --- |
   | 1 | NULL |
   | 2 | 1 |
   | 3 | 1 |
   | 4 | 2 |
   | 5 | 3 |
   | 6 | 1 |
   $mgr$ references the primary key $id$ of the same table with **ON DELETE SET NULL**. The row with $id=1$ is deleted. How many rows have $mgr=$ NULL afterwards?
   (A) $3$
   (B) $0$
   (C) $1$
   (D) $5$
   Answer: A
   Solution: **SET NULL** deletes only the row itself. **Who pointed to it?** The rows 2, 3 and 6: their $mgr$ becomes NULL. **The rest.** 4 and 5 point to rows that still exist. **Count.** 3. With CASCADE all five other rows would have been deleted. Answer **(A)**.
79. [MCQ] What is the derivative of $f(x)=x\,|x|$ for $x\in\mathbb{R}$?
   (A) $|x|$ for every $x$
   (B) $2|x|$ for $x\ne0$, and it does not exist at 0
   (C) $2x$ for every $x$
   (D) $2|x|$ for every $x$
   Answer: D
   Solution: **Two pieces.** $x^2$ for $x\ge0$ with the slope $2x$, and $-x^2$ for $x<0$ with the slope $-2x$. **Together.** $2|x|$. **At 0.** $\tfrac{h|h|}{h}=|h|\to0$, so the derivative exists and is 0. The factor $x$ removes the corner of $|x|$. Answer **(D)**.
80. [MCQ] What is $\displaystyle\lim_{x\to0}\frac{3x-\sin x}{x+\sin x}$?
   (A) $2$
   (B) $3$
   (C) $1$
   (D) $0$
   Answer: C
   Solution: **Divide by $x$.** $\dfrac{3-\frac{\sin x}x}{1+\frac{\sin x}x}$. **For $x\to0$** the quotient $\tfrac{\sin x}x$ goes to 1. **Limit.** $\tfrac{3-1}{1+1}=1$. The number 3 is the limit for $x\to\infty$, where $\tfrac{\sin x}x$ goes to 0. Look first where $x$ goes. Answer **(C)**.
81. [MCQ] What is the absolute maximum value of $f(x)=x^2e^{-x}$ on $[0,\infty)$?
   (A) $\dfrac1e$
   (B) $\dfrac{4}{e^2}$
   (C) It does not exist
   (D) $2$
   Answer: B
   Solution: **Derivative.** $f'(x)=x(2-x)e^{-x}$. **Signs.** $+$ on $(0,2)$ and $-$ after 2. **So** the maximum is at $x=2$. **Value.** $f(2)=4e^{-2}\approx0.54$. (D) is the point, not the value. (A) is $f(1)$. Answer **(B)**.
82. [MCQ] Let $f(x)=x^5-5x^4$. What happens at $x=0$?
   (A) A local minimum
   (B) No extreme value, because $f'$ keeps its sign
   (C) A local maximum
   (D) No extreme value, because $f''(0)=0$
   Answer: C
   Solution: **Factor.** $f'(x)=5x^4-20x^3=5x^3(x-4)$. **Near 0** the factor $x-4$ is negative and $x^3$ changes its sign. **Signs of $f'$.** $+$ before and $-$ after 0: a local maximum. $f''(0)=0$ says nothing. The power 3 is odd; with $x^2$ in its place the sign would stay. Answer **(C)**.
83. [MCQ] $T(1)=1$ and $T(n)=2T(n/2)+1$ for $n=2,4,8,\dots$ What is $T(n)$?
   (A) $\Theta(n)$
   (B) $\Theta(\lg n)$
   (C) $\Theta(1)$
   (D) $\Theta(n\lg n)$
   Answer: A
   Solution: **Unroll.** 1 call, then 2, then 4, down to $n$ calls of size 1. **Add.** $1+2+4+\dots+n=2n-1$. **So** $\Theta(n)$. (B) belongs to $T(n)=T(n/2)+1$, with one half only, and (D) to $T(n)=2T(n/2)+n$. Answer **(A)**.
84. [MCQ] What is printed?
   ```python
   x = [1, 2]
   y = [x, x[:]]
   x.append(3)
   y[1].append(4)
   print(y)
   ```
   (A) `[[1, 2], [1, 2, 4]]`
   (B) `[[1, 2, 3, 4], [1, 2, 3, 4]]`
   (C) `[[1, 2, 3], [1, 2, 3, 4]]`
   (D) `[[1, 2, 3], [1, 2, 4]]`
   Answer: D
   Solution: **Same list.** `y[0]` is `x` itself, so `x.append(3)` is seen there. **Own list.** `x[:]` made a copy with 1 and 2 before the append, so `y[1]` does not get the 3. **Last append.** It changes only the copy. **Result.** `[[1, 2, 3], [1, 2, 4]]`. Answer **(D)**.
85. [MCQ] Every node of a tree has 2 children, and the only goal is the **leftmost** node of depth 3. Iterative deepening with the limits 0, 1, 2, 3 tests a node when it is removed. How many removals are made, the goal included?
   (A) $26$
   (B) $15$
   (C) $11$
   (D) $4$
   Answer: B
   Solution: **Limits 0, 1, 2.** No goal inside, so each round removes its whole tree: $1+3+7=11$. **Limit 3.** Depth-first goes straight down the left side: 4 nodes. **Together.** 15. (D) counts the last round only, and (A) forgets that the last round stops at the goal. Answer **(B)**.
86. [MCQ] Which formula is equivalent to $\neg\,\exists x\,\forall y\,\big(P(x,y)\to Q(y)\big)$?
   (A) $\forall x\,\exists y\,\big(P(x,y)\to\neg Q(y)\big)$
   (B) $\exists x\,\forall y\,\big(P(x,y)\wedge\neg Q(y)\big)$
   (C) $\forall x\,\exists y\,\big(P(x,y)\wedge\neg Q(y)\big)$
   (D) $\forall x\,\exists y\,\big(\neg P(x,y)\wedge Q(y)\big)$
   Answer: C
   Solution: **Move the $\neg$ to the right.** $\exists$ becomes $\forall$, $\forall$ becomes $\exists$. **Negate the implication.** $\neg(P\to Q)$ is $P\wedge\neg Q$. (A) negates only the second part and keeps the arrow. (B) forgets to turn the quantifiers. Answer **(C)**.
87. [MCQ] “A page is shown **only if** the user is signed in.” Which sentence says the same?
   (A) If the user is not signed in, the page is not shown.
   (B) The page is shown, or the user is signed in.
   (C) If the user is signed in, the page is shown.
   (D) If the page is not shown, the user is not signed in.
   Answer: A
   Solution: **“$p$ only if $q$”** means $p\to q$: shown implies signed in. **Contrapositive.** $\neg q\to\neg p$: not signed in implies not shown. (C) is the converse and (D) the inverse. They say the same as each other, but not the same as the sentence. Answer **(A)**.
88. [MCQ] $Q$ is a $3\times2$ matrix with orthonormal columns. Which statement is true for **all** $x\in\mathbb{R}^2$ and $y\in\mathbb{R}^3$?
   (A) $QQ^Ty=y$
   (B) $\lVert Q^Ty\rVert=\lVert y\rVert$
   (C) $Qx=0$ for some $x\ne0$
   (D) $\lVert Qx\rVert=\lVert x\rVert$
   Answer: D
   Solution: **Use $Q^TQ=I_2$.** $\lVert Qx\rVert^2=x^TQ^TQx=x^Tx$, so lengths are kept. **The other way** a part of $y$ can be lost: if $y$ is perpendicular to both columns, $Q^Ty=0$. That is a counterexample to (B) and (A). **Independent columns** rule out (C). Answer **(D)**.
89. [MCQ] $A$ is a $4\times6$ matrix of rank 3. How many solutions can $Ax=b$ have, for the different $b\in\mathbb{R}^4$?
   (A) None or infinitely many
   (B) None or exactly one
   (C) Infinitely many for every $b$
   (D) Exactly one for every $b$
   Answer: A
   Solution: **Rows.** The rank 3 is less than 4, so some $b$ cannot be reached: no solution. **Columns.** The rank is less than 6, so $6-3=3$ unknowns are free: if there is a solution, there are infinitely many. **Together.** None or infinitely many. (C) would need rank 4. Answer **(A)**.
90. [MCQ] Three fair dice are thrown. What is the probability that **exactly two** of them show the same number?
   (A) $\tfrac{5}{72}$
   (B) $\tfrac{4}{9}$
   (C) $\tfrac{5}{9}$
   (D) $\tfrac{5}{12}$
   Answer: D
   Solution: **All results.** $6^3=216$. **The pair.** 6 numbers, and $\binom32=3$ choices of the two dice. **The third die.** 5 other numbers. **Probability.** $\tfrac{6\cdot3\cdot5}{216}=\tfrac{5}{12}$. (B) also counts three equal dice, (C) is “all different”. Answer **(D)**.

## S6 · Spaced practice (Q91–100)

91. [MCQ] $X$ and $Y$ are independent with $\mathrm{Var}(X)=2$ and $\mathrm{Var}(Y)=1$. What is $\mathrm{Var}(2X-3Y)$?
   (A) $-1$
   (B) $1$
   (C) $7$
   (D) $17$
   Answer: D
   Solution: **Rule.** $\mathrm{Var}(aX+bY)=a^2\mathrm{Var}(X)+b^2\mathrm{Var}(Y)$ for independent variables. **Numbers.** $4\cdot2+9\cdot1=17$. The factors are squared, so the minus sign disappears. A variance can never be negative, which rules out (A). Answer **(D)**.
92. [MCQ] A $2\times2$ matrix has the trace 7 and the determinant 10. What are its eigenvalues?
   (A) $7$ and $10$
   (B) $2$ and $5$
   (C) $1$ and $10$
   (D) $-2$ and $-5$
   Answer: B
   Solution: **Two facts.** The sum of the eigenvalues is the trace, the product is the determinant. **Find them.** $\lambda^2-7\lambda+10=(\lambda-2)(\lambda-5)$. **Check.** $2+5=7$ and $2\cdot5=10$. (C) has the right product but the sum 11. Answer **(B)**.
93. [MCQ] Urn 1 holds 3 red and 1 blue ball, urn 2 holds 1 red and 4 blue balls. An urn is chosen by a fair coin, and one ball is drawn. It is red. What is the probability that it came from urn 1?
   (A) $\tfrac{3}{4}$
   (B) $\tfrac{1}{2}$
   (C) $\tfrac{15}{19}$
   (D) $\tfrac{3}{8}$
   Answer: C
   Solution: **Red from urn 1.** $\tfrac12\cdot\tfrac34=\tfrac38$. **Red from urn 2.** $\tfrac12\cdot\tfrac15=\tfrac1{10}$. **Divide.** $\tfrac{3/8}{3/8+1/10}=\tfrac{15}{19}$. (A) is the probability of red when urn 1 is known, the other way round. Answer **(C)**.
94. [MCQ] $R(A,B,C,D)$ has the dependencies $A\to B$, $B\to C$ and $C\to A$, and no others except those they imply. How many candidate keys has $R$?
   (A) $3$
   (B) $4$
   (C) $1$
   (D) $2$
   Answer: A
   Solution: **$D$ is on no right side,** so it must be in every key. **With one more.** $A$, $B$ and $C$ give each other in a circle, so each of them is enough. **Keys.** $AD$, $BD$, $CD$: 3. $D$ alone gives only itself. Answer **(A)**.
95. [MCQ] A node has 4 samples of class P and 4 of class Q. A split sends 3 P and 1 Q to the left, and 1 P and 3 Q to the right. What is the information gain in bits, with $H\!\left(\tfrac14,\tfrac34\right)\approx0.81$?
   (A) $0.62$
   (B) $1$
   (C) $0.19$
   (D) $0.81$
   Answer: C
   Solution: **Before.** Half and half: $H=1$ bit. **After.** Both sides have the shares $\tfrac34$ and $\tfrac14$: 0.81 bits each, and so is the weighted mean. **Gain.** $1-0.81=0.19$. (D) is what is left after the split, not what was gained. Answer **(C)**.
96. [MCQ] What is $\displaystyle\lim_{x\to0}\frac{\sqrt{x+9}-3}{x}$?
   (A) $\tfrac{1}{9}$
   (B) $\tfrac{1}{6}$
   (C) $\tfrac{1}{3}$
   (D) $0$
   Answer: B
   Solution: **Multiply** top and bottom by $\sqrt{x+9}+3$. **Top.** $(x+9)-9=x$, which cancels. **Limit.** $\dfrac1{\sqrt9+3}=\tfrac16$. It is also the slope of $\sqrt x$ at 9: $\tfrac1{2\sqrt9}$. (C) forgets the 2. Answer **(B)**.
97. [MCQ] $h_1$ and $h_2$ are two **admissible** heuristics (they never overestimate the cost to the goal). Which of these is certainly admissible too?
   (A) $h_1\cdot h_2$
   (B) $2h_1$
   (C) $h_1+h_2$
   (D) $\max(h_1,h_2)$
   Answer: D
   Solution: **Test at one node.** Both values are at most the true cost $h^*$. **Maximum.** It is one of the two values, so it is at most $h^*$ as well. **The others** can be larger than $h^*$: with $h^*=5$ and $h_1=h_2=4$ they give 8, 8 and 16. The maximum is also the best choice, because it is nearer to $h^*$. Answer **(D)**.
98. [MCQ] A fair coin is thrown 4 times. What is the probability of **exactly 2** heads?
   (A) $\tfrac{3}{8}$
   (B) $\tfrac{1}{2}$
   (C) $\tfrac{1}{4}$
   (D) $\tfrac{11}{16}$
   Answer: A
   Solution: **All results.** $2^{4}=16$. **Which throws are heads?** $\binom42=6$ choices. **Probability.** $\tfrac{6}{16}=\tfrac{3}{8}$. (D) is the probability of at least two heads. Two heads are the most likely number, but still less likely than all the others together. Answer **(A)**.
99. [MCQ] The mean of 5 numbers was found as 12. Then it turned out that one number, 20, had been read as 10. What is the correct mean?
   (A) $22$
   (B) $13$
   (C) $14$
   (D) $12$
   Answer: C
   Solution: **Wrong sum.** $5\cdot12=60$. **Correct it.** $60-10+20=70$. **Divide.** $70/5=14$. The error of 10 is spread over all 5 numbers, so the mean moves by 2 only. Answer **(C)**.
100. [MCQ] What is printed?
   ```python
   def f(n):
       if n < 2:
           return 1
       return f(n - 1) + f(n - 2)
   print(f(5))
   ```
   (A) $6$
   (B) $8$
   (C) $13$
   (D) $5$
   Answer: B
   Solution: **Start.** $f(0)=f(1)=1$. **Build up.** $f(2)=2$, $f(3)=3$, $f(4)=5$, $f(5)=8$. **The trap.** With the start value `return n` the result would be 5: always read the first case. Answer **(B)**.
