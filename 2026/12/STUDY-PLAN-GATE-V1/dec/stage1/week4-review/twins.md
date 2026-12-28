# Twins of the Week 4 review: the same question with other values

Written by author/write.py; do not edit. One block for each question, named by the question's id in the page (part, section, position):
`@id`, the stem, the options, `= key`, `> ` the explanation.

@w4d1-1-2
$X(K,L)$ has the rows (7, a), (8, a), (8, b), (8, c). How many rows does $\{t\mid t\in X\wedge\exists z\in X\,(z[K]=t[K]\wedge z[L]\ne t[L])\}$ return?
(a) $3$
(b) $0$
(c) $1$
(d) $4$
= a
> The witness must have the same K and **another** L, so a row cannot be its own witness. Only the rows with a repeated K pass: 3.

@w4d1-1-3
A student has **no** row in the table of marks. Which of these conditions does this student pass?
(a) “The student has a mark of 50 or less”, written with $\exists$
(b) “The student has only marks above 50”, written with $\neg\exists$
(c) “There is a mark for the student”
(d) None of them, because a student without marks fails every test
= b
> $\neg\exists$ asks whether a row breaks the rule. There is no row at all, so none breaks it: passed. Every $\exists$ needs a row and fails.

@w4d1-1-4
**enrol**

| $name$ | $cid$ |
| --- | --- |
| Asha | C2 |
| Asha | C4 |
| Biju | C1 |
| Cyra | C2 |
| Dona | C4 |
| Eby | C3 |


**course**

| $cid$ | $dept$ |
| --- | --- |
| C1 | Maths |
| C2 | Physics |
| C3 | Maths |
| C4 | Physics |


The query
$$\{t\mid\exists e\in enrol\,(t[name]=e[name]\wedge\exists c\in course\,(c[cid]=e[cid]\wedge c[dept]=\text{Physics}))\}$$
returns tuples on the single attribute $name$. The number of tuples returned is ______ .
= 3
> **Free variable.** Only $t$ is free, so an answer is a name. **One witness for each name.** Asha, Cyra, Dona have an $enrol$ row whose course is in Physics. Biju, Eby have none. **Count each name once.** Asha has two witnesses and is still one tuple. The result has **3** tuples.

@w4d1-1-5
Consider $Student(roll, name)$ and $Mark(roll, subject, score)$. Which expression returns the $Student$ tuples of the students who have **more than 90 in at least one** subject?
(A) $\{t\mid t\in Mark\wedge\exists u\in Student\,(u[roll]=t[roll]\wedge t[score]>90)\}$
(B) $\{t\mid t\in Student\wedge\exists u\in Mark\,(u[roll]=t[roll])\wedge\exists w\in Mark\,(w[score]>90)\}$
(C) $\{t\mid t\in Student\wedge\exists u\in Mark\,(u[roll]=t[roll]\wedge u[score]>90)\}$
(D) $\{t\mid t\in Student\wedge\forall u\in Mark\,(u[roll]=t[roll]\wedge u[score]>90)\}$
= C
> **Answer rows.** They must come from $Student$, so (A) is out: it returns $Mark$ rows. **One witness for both conditions.** (C) asks for one $Mark$ row that belongs to $t$ **and** has the large value. **Two witnesses.** In (B) the row with the large value may belong to somebody else. **For all.** (D) asks that every $Mark$ row belongs to $t$. Answer **(C)**.

@w4d1-1-6
**R**

| $A$ | $B$ |
| --- | --- |
| 1 | p |
| 2 | q |
| 3 | r |
| 4 | s |


**S**

| $A$ | $C$ |
| --- | --- |
| 2 | 9 |
| 2 | 7 |
| 4 | 8 |
| 4 | 3 |


Let $Q_1=\{t\mid t\in R\wedge\neg\exists s\in S\,(s[A]=t[A])\}$ and $Q_2=\{t\mid t\in R\wedge\forall s\in S\,(s[A]=t[A]\Rightarrow s[C]>6)\}$. Which of the following statements is/are correct?
(A) Every row of $Q_1$ is also in $Q_2$
(B) $Q_1$ returns exactly (1, p) and (3, r)
(C) $Q_2$ returns three rows
(D) $Q_2$ returns exactly the one row (2, q)
= ABC
> **$Q_1$, no witness.** (1, p) and (3, r) have no partner in $S$, so (B) is true. **$Q_2$, every partner.** A row fails only when one of its partners has $C\le6$. The rows with $A=2$ and $A=4$ have partners; only $A=2$ passes. **No partner, no failure.** (1, p) and (3, r) have nothing that could fail, so $Q_2$ keeps them too: $Q_2$ has 3 rows. (D) is false, (C) is true, and (A) is true. Answer **(A), (B), (C)**.

@w4d1-1-7
**Shop**

| $sid$ | $city$ |
| --- | --- |
| M1 | Goa |
| M2 | Pune |
| M3 | Agra |
| M4 | Goa |
| M5 | Delhi |
| M6 | Kochi |


The number of tuples returned by $\{t\mid t\in Shop\wedge\exists u\in Shop\,(u[city]=t[city]\wedge u[sid]\ne t[sid])\}$ is ______ .
= 2
> **Not its own witness.** With $u=t$ the part $u[sid]\ne t[sid]$ is false, so the witness is a **different** row with the same city. **Test each row.** M1, M4 find such a row. M2, M3, M5, M6 stand alone. **Count.** **2** tuples. Without the part with $\ne$ all 6 rows would stay.

@w4d1-2-2
A list has 10 different keys. After **4 passes** of insertion sort, which keys stand surely in their final places?
(a) The first 4
(b) The last 4
(c) The first 5
(d) None is sure
= d
> The first 5 keys are in order among themselves, but a smaller key may still wait behind them. “The first 4” belongs to selection sort, “the last 4” to bubble sort.

@w4d1-2-3
The smallest key of a list stands at place 8. Bubble sort goes from left to right and moves large keys to the end. At which place is the smallest key after **5 passes**?
(a) $8$
(b) $2$
(c) $1$
(d) $3$
= d
> In one pass the smallest key changes places only with its left neighbour: one step. After 5 passes it stands at $8-5=3$.

@w4d1-2-4
Insertion sort is run on [22, 9, 17, 30, 12]. In pass 1 the second key is inserted, in pass 2 the third key, and so on. What is the list after exactly **three** passes?
(A) [22, 9, 17, 30, 12]
(B) [9, 12, 17, 22, 30]
(C) [9, 17, 22, 30, 12]
(D) [9, 12, 17, 30, 22]
= C
> **What is settled.** After 3 passes the first 4 keys, [22, 9, 17, 30], are sorted among themselves: [9, 17, 22, 30]. **What is untouched.** The last key 12 has not been looked at. **The list.** [9, 17, 22, 30, 12]. (D) is selection sort after 3 passes, and (B) is the finished list. Answer **(C)**.

@w4d1-2-5
Bubble sort (left to right, no early stop) is run on a list of 12 keys. The part that is already settled at the end is not compared again. The number of comparisons in the first **four** passes together is ______ .
= 38
> **Pass 1** compares all neighbours: $11$ pairs. **Each later pass** has one pair less. **Add.** $11+10+9+8=\mathbf{38}$. All 11 passes together would need $\tfrac{12\cdot11}{2}=66$.

@w4d1-2-6
Each of the three sorting algorithms is run on its own copy of [4, 6, 1, 5, 2] and stopped after exactly **two** passes. Bubble sort goes from left to right, and selection sort swaps the smallest key to the front. Which of the following statements is/are correct?
(A) Selection sort gives [1, 2, 4, 5, 6]
(B) Bubble sort gives [1, 4, 2, 5, 6]
(C) Insertion sort gives [1, 4, 6, 5, 2]
(D) At least one of the three lists is sorted
= ABCD
> **Bubble sort.** [4, 1, 5, 2, 6], then [1, 4, 2, 5, 6]: the two largest keys stand at the end, so (B) is true. **Insertion sort.** [4, 6, 1, 5, 2], then [1, 4, 6, 5, 2]: only the first three keys are in order, so (C) is true. **Selection sort.** [1, 6, 4, 5, 2], then [1, 2, 4, 5, 6]: one swap in each pass, and the rest keeps its places. (A) is true. **Sorted?** (D) is true. Answer **(A), (B), (C), (D)**.

@w4d1-2-7
A sorting algorithm is run on [5, 2, 6, 3, 1]. After exactly two passes the list is [2, 5, 6, 3, 1]. Which algorithm was it?
(A) Bubble sort from right to left (smallest key to the front)
(B) Insertion sort
(C) Bubble sort from left to right
(D) Selection sort (smallest key to the front)
= B
> **Left to right bubble** settles the end: [2, 3, 1, 5, 6]. **Insertion** orders only the first three keys: [2, 5, 6, 3, 1]. **Selection** makes one swap in each pass: [1, 2, 6, 3, 5]. **Right to left bubble** carries the smallest key forward past its neighbours, so the others move one place back: [1, 2, 5, 3, 6]. Answer **(B)**.

@w4d1-2-8
Bubble sort (left to right) is run on [2, 5, 3, 4, 1]. The smallest number of passes after which the list is sorted is ______ .
= 4
> **A large key** can go far in one pass, **a small key** goes only one place to the left. **The longest way.** 1 must move 4 places to the left, so at least 4 passes are needed. **Check.** [2, 3, 4, 1, 5], then [2, 3, 1, 4, 5], then [2, 1, 3, 4, 5], then [1, 2, 3, 4, 5]. After pass 4 the list is sorted: **4**.

@w4d1-2-9
Consider (i) bubble sort from left to right, (ii) insertion sort and (iii) selection sort that swaps the smallest key to the front. Which of them sorts [5, 2, 3, 4, 1] after **exactly one** pass?
(A) (iii) only
(B) (ii) only
(C) None of them
(D) (i) only
= A
> **Bubble sort** gives [2, 3, 4, 1, 5]. **Insertion sort** only inserts the second key: [2, 5, 3, 4, 1]. **Selection sort** only brings the smallest key to the front: [1, 2, 3, 4, 5]. **Compare** with [1, 2, 3, 4, 5]: only (iii) is sorted, because the one swap puts both ends right. Answer **(A)**.

@w4d1-3-2
$f(x)=x^{6}$ has $f'(0)=0$ and $f''(0)=0$. What is $x=0$?
(a) It cannot be decided
(b) A local minimum, by the signs of $f'$
(c) Neither, because $f''(0)=0$
(d) A local maximum, by the signs of $f'$
= b
> $f'(x)=6\,x^{5}$ is negative left of 0 and positive right of 0. $f''(0)=0$ only means that the second test says nothing; the sign chart still decides.

@w4d1-3-3
$f'(x)=(x+2)^{3}(x-2)$. How many local extremes has $f$?
(a) $1$
(b) $3$
(c) $2$
(d) $0$
= c
> A factor changes its sign only when its power is odd. $(x+2)^{3}$ has an odd power, $(x-2)$ has the power 1. So both roots are extremes.

@w4d1-3-4
Consider $f:\mathbb{R}\to\mathbb{R}$, $f(x)=\tfrac{x^{4}}{4}-\tfrac{x^{3}}{3}-x^{2}+3$. Which of the following statements is/are TRUE?
(A) $x=2$ is a local maximum of $f$
(B) $x=-1$ is a local minimum of $f$
(C) $x=0$ is a local minimum of $f$
(D) $f$ has exactly one local maximum
= BD
> **Differentiate and factor.** $f'(x)=x^{3}-x^{2}-2x=x(x+1)(x-2)$. **Signs** from left to right: $-,+,-,+$. **Read each root.** At $-1$ the sign goes $-\to+$: a local minimum. At $0$ the sign goes $+\to-$: a local maximum. At $2$ the sign goes $-\to+$: a local minimum. (B) and (D) are true. Answer **(B), (D)**.

@w4d1-3-5
The derivative of $f:\mathbb{R}\to\mathbb{R}$ is $f'(x)=(x-1)^{2}(x-4)$. Which of the following statements is/are TRUE?
(A) $x=1$ is a local maximum of $f$
(B) $f$ has a local maximum somewhere
(C) $f$ has no local extreme value at $x=1$
(D) $x=4$ is a local minimum of $f$
= CD
> **The square.** $(x-1)^{2}\ge0$ on both sides of $1$, so the sign of $f'$ is the sign of $(x-4)$. **Signs** from left to right: $-,-,+$. **Read.** At $1$ the sign goes $-\to-$: no local extreme value. At $4$ the sign goes $-\to+$: a local minimum. A flat point is not enough: the sign must change. Answer **(C), (D)**.

@w4d1-3-6
The derivative of $f$ is $f'(x)=-x(x+4)(x-2)$. What are the local extreme values of $f$ from left to right? (max: local maximum, min: local minimum, none: no local extreme value)
(A) max at $-4$, min at $0$, max at $2$
(B) max at $-4$, none at $0$, min at $2$
(C) min at $-4$, min at $0$, max at $2$
(D) min at $-4$, max at $0$, min at $2$
= A
> **Start at the right.** For large $x$ the three factors are positive and the minus sign makes $f'<0$. **Go left:** the sign changes at each single root. From left to right: $+,-,+,-$. **Read.** At $-4$ the sign goes $+\to-$: a local maximum. At $0$ the sign goes $-\to+$: a local minimum. At $2$ the sign goes $+\to-$: a local maximum. (D) forgets the minus sign. Answer **(A)**.

@w4d1-3-7
The derivative of $f:\mathbb{R}\to\mathbb{R}$ is $f'(x)=x(x+2)^{2}(x-3)^{3}$. The number of points at which $f$ has a local extreme value is ______ .
= 2
> **Flat points.** $-2$, $0$, $3$. **Odd or even.** At $-2$ the power is 2: the sign stays. At $0$ the power is 1: the sign changes. At $3$ the power is 3: the sign changes. **Count.** **2**.

@w4d1-3-8
Let $g(x)=-x^{4}+3$. Which ONE of the following is correct at $x=0$?
(A) $g$ has a local minimum
(B) $g$ has no local extreme value, since $g''(0)=0$
(C) It cannot be decided, since $g''(0)=0$
(D) $g$ has a local maximum
= D
> **The shortcut is silent.** $g''(0)=0$ says nothing at all. **Use $g'$.** $g'(x)=-4x^{3}$ is $+$ for $x<0$ and $-$ for $x>0$. **Read.** The sign goes $+\to-$: a local maximum. (B) and (C) take silence for an answer. Answer **(D)**.

@w4d1-3-9
Let $f(x)=\tfrac{x^{4}}{4}-\tfrac{2x^{3}}{3}-\tfrac{5x^{2}}{2}+6x+1$ for $x\in\mathbb{R}$. Write all the points at which $f$ has a **local minimum**. (Answer format: a,b with the smaller value first)
= -2,3
> **Differentiate.** $f'(x)=x^{3}-2x^{2}-5x+6$. **All roots.** $1$ gives 0 when you put it in; then $f'(x)=(x+2)(x-1)(x-3)$. **Signs:** $-,+,-,+$. **Read.** At $-2$ the sign goes $-\to+$: a local minimum. At $1$ the sign goes $+\to-$: a local maximum. At $3$ the sign goes $-\to+$: a local minimum. **Answer:** **-2,3**.

@w4d1-3-10
Let $f(x)=12x^{5}-60x^{4}-100x^{3}$. The **sum** of all the points $x$ at which $f$ has a local extreme value is ______ .
= 4
> **Differentiate.** $f'(x)=60x^{4}-240x^{3}-300x^{2}=60x^{2}(x+1)(x-5)$. **Roots:** $-1$, $0$, $5$. **Signs:** $+,-,-,+$. **Read.** At $-1$ the sign goes $+\to-$: a local maximum. At $0$ the sign goes $-\to-$: no local extreme value. At $5$ the sign goes $-\to+$: a local minimum. **Add.** $(-1)+5=\mathbf{4}$. The root 0 adds nothing to the sum, but it is no extreme point either.

@w4d1-3-11
Let $f(x)=3x^{4}+4x^{3}-12x^{2}$ for $x\in\mathbb{R}$. What is the **smallest value** that $f$ takes?
(A) $-5$
(B) $-32$
(C) $0$
(D) $-2$
= B
> **Differentiate.** $f'(x)=12x(x+2)(x-1)$. **Local minima** at $-2$ and $1$. **Compare the values.** $f(-2)=-32$ and $f(1)=-5$. The curve goes up without end on both sides, so the smaller of them is the smallest value: $-32$. (A) is the other local minimum, (D) is the point, not the value. Answer **(B)**.

@w4d1-4-2
$P$ is the projection of $\mathbb{R}^{2}$ onto a line and $A=2P-I$. Which matrix has an inverse?
(a) Only $P$, and $P^{-1}=P$
(b) Both
(c) Neither
(d) Only $A$, and $A^{-1}=A$
= d
> $A^{2}=I$ says that $A$ undoes itself. $P$ sends the direction across the line to 0, so nothing can bring it back.

@w4d1-4-3
$u=(2,1)^{T}$. For which $v$ is $uv^{T}$ symmetric?
(a) $(0,1)^{T}$
(b) $(1,-2)^{T}$
(c) $(4,2)^{T}$
(d) $(1,2)^{T}$
= c
> $uv^{T}$ has the entries $u_iv_j$. It is symmetric when $u_1v_2=u_2v_1$, so when $v$ is a multiple of $u$: $2\cdot2=1\cdot4$.

@w4d1-4-4
Let $a=(1,1,1,1)^T$ and $P=\dfrac{aa^T}{a^Ta}$. Which of the following statements is/are correct?
(A) $P^2=P$
(B) $P$ is invertible
(C) $\mathrm{Trace}(P)=4$
(D) $Pa=a$
= AD
> **Length.** $a^Ta=4$, so $P=\tfrac1{4}aa^T$. **Twice.** $P^2=\tfrac1{4^2}a(a^Ta)a^T=P$: (A) is true. **On $a$.** $Pa=\tfrac1{4}a(a^Ta)=a$: (D) is true. **Trace.** The diagonal of $aa^T$ adds up to $a^Ta$, so $\mathrm{Trace}(P)=1$, not 4. **Invertible?** Every $Pb$ is a multiple of $a$, so the rank is 1 and $P$ is not invertible. Answer **(A), (D)**.

@w4d1-4-5
Let $a=(2,1,2)^T$, $b=(5,0,4)^T$ and $P=\dfrac{aa^T}{a^Ta}$. The entry number 3 of the vector $Pb$ is ______ .
= 4
> **Two dot products.** $a^Tb=18$ and $a^Ta=9$. **The number in front.** $\tfrac{18}{9}=2$. **Times $a$.** $Pb=(4,2,4)^T$. The entry number 3 is $\mathbf{4}$.

@w4d1-4-6
$P=\dfrac{aa^T}{a^Ta}$ for a non-zero vector $a\in\mathbb{R}^{6}$, and $Q=I_{6}-P$. Which ONE of the following is correct?
(A) $Q^2=Q$ and $\mathrm{Trace}(Q)=5$
(B) $Q^2=I_{6}$ and $\mathrm{Trace}(Q)=5$
(C) $Q^2=Q$ and $\mathrm{Trace}(Q)=1$
(D) $Q$ is invertible, since $I_{6}$ is invertible
= A
> **Expand.** $Q^2=I-2P+P^2=I-2P+P=I-P=Q$. **Trace.** $\mathrm{Trace}(Q)=6-1=5$. **Not invertible.** $Qa=a-Pa=0$ with $a\ne0$. So (A) is correct. The centering matrix is this $Q$ for $a=\mathbf{1}$. Answer **(A)**.

@w4d1-4-7
Let $M=I_5-\tfrac15\mathbf{1}\mathbf{1}^T$ and $x=(1,2,6,7,9)^T$. The value of $x^TMx$ is ______ .
= 46
> **One short vector.** $x^TMx=(Mx)^T(Mx)$. **Center.** The mean is $5$, so $Mx=(-4,-3,1,2,4)^T$. **Square and add.** $16+9+1+4+16=\mathbf{46}$.

@w4d1-4-8
Let $u\in\mathbb{R}^n$ with $u^Tu=9$, and $A=I_n-c\,uu^T$ with $c\ne0$. For which $c$ is $A^2=A$?
(A) $c=\tfrac{1}{9}$
(B) $c=\tfrac{2}{9}$
(C) $c=9$
(D) $c=1$
= A
> **Expand.** $A^2=I-2c\,uu^T+c^2(u^Tu)uu^T=I-(2c-9c^2)\,uu^T$. **For $A^2=A$** the bracket must be $c$ again: $2c-9c^2=c$, so $c=\tfrac{1}{9}$. **Two different matrices.** The factor $\tfrac1{u^Tu}$ gives a projection, the double factor $\tfrac2{u^Tu}$ gives a mirror. (B) belongs to the other property, (D) forgets to divide by $u^Tu$. Answer **(A)**.

@w4d1-4-9
Let $M=I_4-\tfrac14\mathbf{1}\mathbf{1}^T$ and $H=I_4-\tfrac24\mathbf{1}\mathbf{1}^T$. Which of the following statements is/are correct?
(A) $H^2=I_4$
(B) $M\mathbf{1}=0$ and $H\mathbf{1}=-\mathbf{1}$
(C) $M$ and $H$ are both invertible
(D) $M^2=I_4$
= AB
> **On $\mathbf{1}$.** $\mathbf{1}^T\mathbf{1}=4$, so $M\mathbf{1}=\mathbf{1}-\mathbf{1}=0$ and $H\mathbf{1}=\mathbf{1}-2\cdot\mathbf{1}=-\mathbf{1}$: (B) is true. **Twice.** $M^2=M$, so (D) is false. $H^2=I$, so (A) is true: $H$ undoes itself. **Invertible?** $M$ sends $\mathbf{1}$ to 0, so it has no inverse: (C) is false. Answer **(A), (B)**.

@w4d1-4-10
Let $u\in\mathbb{R}^{9}$ with $u^Tu=1$ and $H=I_{9}-2uu^T$. The value of $\mathrm{Trace}(H)+\mathrm{Trace}(H^2)$ is ______ .
= 16
> **Trace of $H$.** $\mathrm{Trace}(uu^T)=u^Tu=1$, so $\mathrm{Trace}(H)=9-2=7$. **$H^2$.** $H^2=I-4uu^T+4u(u^Tu)u^T=I$, so its trace is 9. **Add.** $7+9=\mathbf{16}$.

@w4d1-4-11
Let $M=I_{10}-\tfrac1{10}\mathbf{1}\mathbf{1}^T$. The value of $\mathrm{Trace}(M^{4})+\mathrm{Trace}(I_{10}-M)$ is ______ .
= 10
> **Powers.** $M^2=M$, so every power is $M$, and $\mathrm{Trace}(M)=10-10\cdot\tfrac1{10}=9$. **The rest.** $I-M=\tfrac1{10}\mathbf{1}\mathbf{1}^T$ has the trace 1. **Add.** $9+1=\mathbf{10}$. The two projections share the 10 dimensions between them.

@w4d1-4-12
Let $M=I_7-\tfrac17\mathbf{1}\mathbf{1}^T$ and $A=I_7+2M$. The value of $\mathrm{Trace}(A^2)$ is ______ .
= 55
> **Expand.** $A^2=I+4M+4M^2=I+8M$. **Trace of $M$.** $7-1=6$. **Trace of $A^2$.** $7+8\cdot6=\mathbf{55}$. With $M^2=I$ by mistake the result would be $59$.

@w4d1-4-13
Let $M=I_9-\tfrac19\mathbf{1}\mathbf{1}^T$. Which ONE of the following is correct?
(A) $\mathrm{Trace}(M)=8$ and $\mathrm{rank}(M)=9$
(B) $\mathrm{Trace}(M)=9$ and $\mathrm{rank}(M)=9$
(C) $\mathrm{Trace}(M)=8$ and $\mathrm{rank}(M)=8$
(D) $\mathrm{Trace}(M)=0$ and $\mathrm{rank}(M)=8$
= C
> **Trace.** $9\cdot(1-\tfrac19)=8$. **Rank.** Only the multiples of $\mathbf{1}$ go to 0: one direction is lost and 8 stay. **Together.** For a projection matrix the trace **is** the rank. Answer **(C)**.

@w4d2-1-2
$f(x)=x^{2}-10x$ on $[1,4]$. Where is the minimum attained?
(a) At $x=4$
(b) At $x=5$
(c) At $x=1$
(d) Nowhere, because $f'$ has no root in the interval
= a
> $f'(x)=2x-10=0$ at $x=5$, which is outside: drop it. The ends are left: $f(1)=-9$ and $f(4)=-24$.

@w4d2-1-3
On a closed interval the candidates of $f$ have the values $f(1)=-5$ and $f(3)=20$. Which sentence is right?
(a) The minimum value is $1$
(b) The maximum is attained at $x=20$
(c) The maximum value is $20$, attained at $x=3$
(d) The maximum value is $3$, attained at $x=20$
= c
> The value is the height $f(x)$, the place is $x$. The largest height is $20$, and it stands over $x=3$.

@w4d2-1-4
Consider $f(x)=\tfrac{x^{3}}{3}-4x+1$ for $x\in[-5,3]$. Which of the following statements is/are correct?
(A) The maximum value of $f$ is attained at $x=-2$
(B) The minimum value of $f$ is attained at $x=-5$
(C) The minimum value of $f'$ is attained at $x=1$
(D) The minimum value of $f$ is $-\tfrac{62}{3}$
= ABD
> **Flat points.** $f'(x)=x^{2}-4=(x+2)(x-2)$. **List of candidates:** the two ends and the flat points inside. **Values.** $f(-5)=-\tfrac{62}{3}$, $f(-2)=\tfrac{19}{3}$, $f(2)=-\tfrac{13}{3}$, $f(3)=-2$. The maximum is at $x=-2$, so (A) is true. The minimum is at $x=-5$, so (B) is true, and its value makes (D) true. **$f'$ itself** is a parabola that opens upwards. Its lowest point is where $f''(x)=2x=0$: at $x=0$. (C) is false. Answer **(A), (B), (D)**.

@w4d2-1-5
Let $f(x)=x^{3}-3x+2$ for $x\in[0,3]$. What is the **maximum value** of $f$?
(A) $4$
(B) $2$
(C) $3$
(D) $20$
= D
> **Flat points.** $f'(x)=3(x+1)(x-1)$, so $x=-1$ and $x=1$. $-1$ lies outside the interval and drops out. **Candidates.** $f(0)=2$, $f(1)=0$, $f(3)=20$. **Largest value:** $20$, at $x=3$. (A) is the value at the point outside, and (C) is the point, not the value. Answer **(D)**.

@w4d2-1-6
Let $f(x)=x^{3}-3x^{2}-24x+6$ for $x\in[-3,7]$. The difference between the absolute maximum value and the absolute minimum value of $f$ is ______ .
= 108
> **Flat points.** $f'(x)=3(x+2)(x-4)$. **Four candidates.** $f(-3)=24$, $f(-2)=34$, $f(4)=-74$, $f(7)=34$. **Largest and smallest.** $34$ at $x=-2$ and $x=7$ and $-74$ at $x=4$. **Subtract.** $34-(-74)=\mathbf{108}$.

@w4d2-1-7
Let $f(x)=2x^{3}-12x^{2}+18x$ for $x\in[0,5]$. The absolute maximum value of $f$ is ______ .
= 40
> **Flat points.** $f'(x)=6(x-1)(x-3)$. **Candidates.** $f(0)=0$, $f(1)=8$, $f(3)=0$, $f(5)=40$. **Largest.** $\mathbf{40}$, at $x=5$. The local maximum at $x=1$ has the value $8$.

@w4d2-1-8
Let $f(x)=x^{4}-2x^{2}+3$ for $x\in[-1,2]$. Which ONE of the following is correct?
(A) The maximum value is $2$ and the minimum value is $1$
(B) The maximum value is $11$ and the minimum value is $2$
(C) The maximum value is $11$ and the minimum value is $3$
(D) The maximum value is $3$ and the minimum value is $2$
= B
> **Flat points.** $f'(x)=4x(x+1)(x-1)$, so $x=0$ and $x=\pm1$. In the interval: $-1$, $0$, $1$. **Values.** $f(-1)=2$, $f(0)=3$, $f(1)=2$, $f(2)=11$. **Read.** The largest value $11$ is at $x=2$, the smallest value $2$ at $x=-1$ and $x=1$. (D) stops at the local maximum $x=0$, and (A) gives points in place of values. Answer **(B)**.

@w4d2-1-9
Let $f(x)=x^2-16$ for $x\in[-2,4]$. The largest value of $|f(x)|$ on this interval is ______ .
= 16
> **Candidates for $f$.** $f'(x)=2x$, so the flat point is $x=0$. **Values.** $f(-2)=-12$, $f(0)=-16$, $f(4)=0$. **Take the sizes.** $12$, $16$ and $0$. The largest size is $\mathbf{16}$, at $x=0$: it comes from the **minimum** of $f$.

@w4d2-1-10
Let $f(x)=x^{3}-6x^{2}+9x+1$ for $x\in[0,4]$. At which points is the absolute **minimum** of $f$ attained?
(A) at $x=0$ and $x=3$
(B) only at $x=3$
(C) only at $x=0$
(D) at $x=1$ and $x=3$
= A
> **Flat points.** $f'(x)=3(x-1)(x-3)$. **Values.** $f(0)=1$, $f(1)=5$, $f(3)=1$, $f(4)=5$. **Smallest value.** $1$ appears twice: $x=0$ and $x=3$. A minimum is one value, but it can be attained at several points. (D) names the two flat points, and one of them is the maximum. Answer **(A)**.

@w4d2-1-11
Let $f(x)=x^{4}-8x^{2}$ for $x\in[-1,4]$. The number of points of the interval at which $f$ takes its absolute **minimum** value is ______ .
= 1
> **Flat points.** $f'(x)=4x(x+2)(x-2)$. **Values.** $f(-1)=-7$, $f(0)=0$, $f(2)=-16$, $f(4)=128$. **Smallest value.** $-16$, at $x=2$. **Count.** **1** point.

@w4d2-1-12
Let $f(x)=x(8-x)$ for $x\in[1,5]$. Which of the following statements is/are correct?
(A) $f$ has no minimum on the interval, since $f'$ is zero only once
(B) The maximum value of $f$ is $16$
(C) The minimum of $f$ is attained at the end $x=1$
(D) The maximum of $f$ is attained at the end $x=5$
= BC
> **One flat point.** $f'(x)=8-2x=0$ at $x=4$, inside the interval. **Values.** $f(1)=7$, $f(4)=16$, $f(5)=15$. The top value $16$ makes (B) true. **Ends.** The smallest value $7$ is at $x=1$, so (C) is true. **Always there.** A continuous function on a closed interval has a maximum **and** a minimum: (A) is false. Answer **(B), (C)**.

@w4d2-1-13
Let $f(x)=x^{3}+3x^{2}-9x+2$ for $x\in[-4,2]$. The absolute maximum of $f$ is attained at $x=a$ and the absolute minimum at $x=b$. Find $a$ and $b$. (Answer format: a,b in this order)
= ordered -3,1
> **Flat points.** $f'(x)=3(x+3)(x-1)$. **Values.** $f(-4)=22$, $f(-3)=29$, $f(1)=-3$, $f(2)=4$. **Largest** at $a=-3$, **smallest** at $b=1$. **Answer:** **-3,1**, in this order.

@w4d2-1-14
Let $f(x)=x^{3}-12x$ on $[0,b]$ with $b>2$. For which $b$ is the absolute maximum of $f$ attained at the end $x=b$ and **not** at $x=0$?
(A) no $b$ at all
(B) $b>2\sqrt3$
(C) every $b>2$
(D) $b>6$
= B
> **Inside.** $f'(x)=3(x+2)(x-2)$: the flat point $x=2$ is a local minimum, so the maximum is at an end. **Compare the ends.** $f(0)=0$ and $f(b)=b(b^2-12)$. **When larger?** $b^2>12$, that is $b>2\sqrt3$. Answer **(B)**.

@w4d2-1-15
Let $f(x)=x^{3}-3x^{2}+4$ for $x\in[-1,4]$. Which of the following statements is/are correct?
(A) The absolute maximum value of $f$ is $4$
(B) The absolute maximum of $f$ is attained at the right end
(C) $f'$ is zero at every point where $f$ takes its absolute maximum
(D) The absolute minimum of $f$ is attained at $x=2$
= BD
> **Flat points.** $f'(x)=3x(x-2)$. **Values.** $f(-1)=0$, $f(0)=4$, $f(2)=0$, $f(4)=20$. **Maximum.** $20$ at $x=4$. **Minimum.** $0$ at $x=-1$ and $x=2$. **Check the four.** (A) is false, (D) is true, (C) is false, (B) is true. Answer **(B), (D)**.

@w4d2-2-2
For which start list does insertion sort make exactly **4** swaps?
(a) $[1, 3, 2, 4]$
(b) $[4, 3, 2, 1]$
(c) $[4, 1, 3, 2]$
(d) $[2, 1, 4, 3]$
= c
> Count the wrong pairs: $[4, 1, 3, 2]$ has 4. The others have 1, 6 and 2. The keys are the same, only the order at the start decides.

@w4d2-2-3
A list has 9 inversions. Two neighbours in the wrong order are swapped once. How many inversions are left?
(a) $10$
(b) $7$
(c) $9$
(d) $8$
= d
> Only the pair that was swapped changes. All other pairs keep their order, so exactly one inversion goes: 8.

@w4d2-2-4
Insertion sort with adjacent swaps is applied to the array $[4, 9, 2, 7, 1, 8]$. The total number of swaps is ______ .
= 8
> **One key at a time.** 9 has 0 larger before it, 2 has 2 larger before it, 7 has 1 larger before it, 1 has 4 larger before it, 8 has 1 larger before it. **Add.** $0+2+1+4+1=\mathbf{8}$.

@w4d2-2-5
Insertion sort takes exactly **three** swaps to sort the array $[2, x, 6, 11, 14, 8]$. Which of the following values can $x$ have?
(A) 1
(B) 4
(C) 7
(D) 9
= AC
> **Without $x$.** [2, 6, 11, 14, 8] has 2 inversions. **What $x$ must add:** $3-2=1$. **Test each value** against the keys before and after it. $x=1$ adds 1, $x=4$ adds 0, $x=7$ adds 1, $x=9$ adds 2. Answer **(A), (C)**.

@w4d2-2-6
Insertion sort with adjacent swaps is applied to an array of 12 different keys. Which statement about the number of swaps is correct?
(A) It lies between 11 and 66
(B) It lies between 0 and 11
(C) It is always 66, since every pair is compared
(D) It lies between 0 and 66, and the order of the keys decides it
= D
> **Sorted array.** No pair is in the wrong order: 0 swaps. **Reversed array.** Every pair is in the wrong order: $\tfrac{12\cdot11}{2}=66$ swaps. **In between.** The number of swaps is the number of inversions, so it depends on the starting order. Answer **(D)**.

@w4d2-2-7
In the array $[2, x, 5, 12, 9]$, $x$ is an integer with $2<x<12$ that is different from the other keys. The number of values of $x$ for which insertion sort makes exactly **two** swaps is ______ .
= 3
> **Without $x$.** 1 inversion, the pair (12, 9). **$x$ must add one.** It stands after 2 and before 5, 12, 9. **Go through the ranges.** Exactly one is added for $x\in\{6,7,8\}$. **Count.** **3** values.

@w4d2-3-2
A set has 7 elements, and 3 is one of them. How many of its subsets contain 3?
(a) $2^{7}-1$
(b) $2^{6}-1$
(c) $2^{6}$
(d) $2^{7}$
= c
> The switch of 3 is fixed to “in”. The other 6 switches are free: $2^{6}$. One of these subsets is $\{3\}$ itself, with all the others off.

@w4d2-3-3
A set has 4 odd and 3 even numbers. How many subsets have an even product?
(a) $112$
(b) $7$
(c) $127$
(d) $105$
= a
> At least one even number: $2^{3}-1=7$ ways. The odd numbers are free, also none of them: $2^{4}=16$ ways. Together $7\cdot16=112$.

@w4d2-3-4
Let $M$ be a randomly chosen **non-empty** subset of $\{1,2,\dots,12\}$. What is the probability that the product of all the elements of $M$ is a multiple of 5?
(A) $(2^{2}-1)/(2^{12}-1)$
(B) $2^{10}(2^{2}-1)/(2^{12}-1)$
(C) $2^{10}(2^{2}-1)/2^{12}$
(D) $2^{10}/(2^{12}-1)$
= B
> **Turn the product into a rule.** 5 is prime, so $M$ needs at least one multiple of 5: 5, 10. **Choose them.** $2^{2}-1$ non-empty choices. **The other 10 numbers** are free: $2^{10}$ choices, and here “none” is allowed. **Divide** by the $2^{12}-1$ non-empty subsets. (C) still counts the empty set, (A) forgets the free numbers. Answer **(B)**.

@w4d2-3-5
The number of **non-empty** subsets of $\{1,2,\dots,7\}$ whose product of elements is a multiple of 4 is ______ .
= 80
> **Count the failures.** The product is not a multiple of 4 when the subset has no even number, or exactly one of 2 and 6. **Odd numbers:** 1, 3, 5, 7, with $2^{4}=16$ choices. **Failures with the empty set:** $16\cdot(1+2)=48$. **Subtract from all.** $2^{7}-48=128-48=\mathbf{80}$. The empty set has the product 1, so it is among the failures and never counted.

@w4d2-3-6
$M$ is a random **non-empty** subset of $\{1,2,\dots,9\}$, and every such subset has the same chance. Which of the following statements is/are correct?
(A) There are $31$ subsets $M$ with an odd product
(B) The product of $M$ is a multiple of 7 with probability $\dfrac{256}{511}$
(C) The product of $M$ is a multiple of 7 with probability $\dfrac12$
(D) There are $32$ subsets $M$ with an odd product
= AB
> **Multiple of 7.** Only the number 7 itself helps. It is in, the other 8 numbers are free: $2^{8}=256$ subsets of $511$. So (B) is true and (C) is false: without the empty set it is a little more than one half. **Odd product.** Only the 5 odd numbers may be used: $2^{5}-1=31$ non-empty choices. (A) is true, and (D) still counts the empty set. Answer **(A), (B)**.

@w4d2-3-7
The number of **non-empty** subsets of $\{1,2,\dots,9\}$ whose product of elements is even is ______ .
= 480
> **All subsets.** $2^{9}=512$. **Without an even number.** The 5 odd numbers give $2^{5}=32$ subsets, and the empty set is one of them. **Subtract.** $512-32=\mathbf{480}$. The empty set goes away with the odd ones, so nothing more is taken off.

@w4d2-3-8
The number of subsets of $\{1,2,\dots,10\}$ whose **sum** of elements is odd is ______ .
= 512
> **Not a product now.** An odd sum needs an **odd number** of odd elements. **Pair the subsets.** Take any subset of the other 9 numbers. With or without the 1: exactly one of the two sums is odd. **Count the pairs.** $2^{9}=\mathbf{512}$. The empty set has the sum 0, so it is not counted.

@w4d2-3-9
How many non-empty subsets of $\{1,2,\dots,8\}$ have a product that is a multiple of **6**?
(A) 183
(B) 184
(C) 176
(D) 248
= B
> **What fails.** No even number: $16$ subsets. No multiple of 3: $64$ subsets. Neither of them: $8$ subsets, which stand in both counts. **Failures together.** $16+64-8=72$, with the empty set among them. **Subtract.** $256-72=184$. (C) takes the common part off twice, and (D) only avoids numbers that are neither even nor a multiple of 3. Answer **(B)**.

@w4d2-3-10
A **non-empty** subset $M$ of $\{1,2,\dots,7\}$ is chosen at random. Which of the following statements is/are correct?
(A) $P(1\in M\text{ and }2\in M)=\tfrac{32}{127}$
(B) $P(1\in M)=\tfrac{64}{127}$
(C) $P(M\text{ has exactly 2 elements})=\tfrac{21}{127}$
(D) $P(1\in M)=\tfrac12$
= ABC
> **Number of subsets.** $2^{7}-1=127$. **With 1.** The other 6 numbers are free: $2^{6}=64$, so (B) is true and (D) is false. **Two elements.** $\binom{7}{2}=21$: (C) is true. **With 1 and 2.** $2^{5}=32$ subsets: (A) is true. The value $\tfrac12$ would be right if the empty set were allowed. Answer **(A), (B), (C)**.

@w4d2-3-11
A **non-empty** subset $M$ of $\{1,2,\dots,8\}$ is chosen at random, and its product turns out to be **odd**. Given this, the probability that $1\in M$ is ______ (rounded off to three decimal places).
= 0.533(0.532to0.534)
> **What is left.** Only non-empty subsets of the 4 odd numbers: $2^{4}-1=15$. **Good ones.** With 1 in, the other 3 odd numbers are free: $2^{3}=8$. **Divide.** $\tfrac{8}{15}\approx\mathbf{0.533}$.

@w4d2-3-12
$M$ is a random **non-empty** subset of $\{1,2,\dots,8\}$. What is the probability that the product of its elements is **even**?
(A) $\dfrac{240}{256}$
(B) $\dfrac{1}{17}$
(C) $\dfrac{16}{17}$
(D) $\dfrac{239}{255}$
= C
> **All.** $2^{8}-1=255$ non-empty subsets. **Odd product.** $2^{4}-1=15$ of them. **Even product.** $255-15=240$. **Divide.** $\tfrac{240}{255}=\tfrac{16}{17}$. (A) divides by all $2^{8}$ subsets, (B) is the chance of an odd product, and (D) takes the empty set off twice. Answer **(C)**.

@w4d2-3-13
A subset of $\{1,2,\dots,9\}$ is chosen at random, and the empty set is allowed too (its product is 1). The probability that the product is a multiple of 3 is ______ (rounded off to three decimal places).
= 0.875(0.874to0.876)
> **The other side.** The product is not a multiple of 3 when the 3 multiples (3, 6, 9) are all out. **Each is out with chance $\tfrac12$:** $\left(\tfrac12\right)^{3}=0.125$. **Subtract.** $1-0.125=\mathbf{0.875}$. With the empty set allowed, the other numbers play no part.

@w4d2-4-2
A symmetric $2\times2$ matrix has the eigenvalues 10 and 2. A unit vector $x$ has the share $c_1^{2}=\tfrac{3}{4}$ on the eigenvector of 10. What is $x^{T}Ax$?
(a) $8$
(b) $4$
(c) $12$
(d) $\tfrac{15}{2}$
= a
> $x^{T}Ax=\tfrac{3}{4}\cdot10+\tfrac{1}{4}\cdot2=8$, an average of the two eigenvalues.

@w4d2-4-3
$A=\begin{bmatrix}5&2\\2&5\end{bmatrix}$ and $x=\tfrac1{\sqrt2}(1,1)^T$. What is $x^{T}Ax$?
(a) $14$
(b) $5$
(c) $3$
(d) $7$
= d
> $A(1,1)^T=(7,7)^T=7\,(1,1)^T$: $x$ is an eigenvector with length 1, so the value is its eigenvalue 7.

@w4d2-4-4
Let $B=I_4+3\mathbf{1}\mathbf{1}^T$ with $\mathbf{1}=(1,1,1,1)^T$. The largest value of $x^TBx$ over all $x\in\mathbb{R}^4$ with $x^Tx=1$ is ______ .
= 13
> **Eigenvalues of $\mathbf{1}\mathbf{1}^T$.** $\mathbf{1}\mathbf{1}^T\mathbf{1}=4\cdot\mathbf{1}$, and every $x$ with $\mathbf{1}^Tx=0$ goes to 0. So they are $4$ and $0$. **Eigenvalues of $B$.** $1+3\cdot4=13$ and $1$. **Largest value.** $\mathbf{13}$, at $x=\tfrac1{\sqrt{4}}\mathbf{1}$.

@w4d2-4-5
Let $B=8I_5-\mathbf{1}\mathbf{1}^T$ with $\mathbf{1}\in\mathbb{R}^5$. What are the **smallest** and the **largest** value of $x^TBx$ over all unit vectors $x$?
(A) $3$ and $8$
(B) $8$ and $13$
(C) $0$ and $8$
(D) $7$ and $8$
= A
> **Expand.** For a unit vector $x^TBx=8-(\mathbf{1}^Tx)^2$. **Largest.** $\mathbf{1}^Tx=0$ gives $8$. **Smallest.** $x$ along $\mathbf{1}$ gives $(\mathbf{1}^Tx)^2=5$, so $8-5=3$. These are the two eigenvalues of $B$. Answer **(A)**.

@w4d2-4-6
Let $u=(2,1,2)^T$ and $B=3I_3+5uu^T$. The largest value of $x^TBx$ over all $x\in\mathbb{R}^3$ with $x^Tx=1$ is ______ .
= 48
> **Expand.** $x^TBx=3+5(u^Tx)^2$. **Largest square.** $u^Tx$ is largest when $x$ points along $u$: then $(u^Tx)^2=u^Tu=9$. **Value.** $3+5\cdot9=\mathbf{48}$. That is the eigenvalue of $B$ with the eigenvector $u$.

@w4d2-4-7
Let $A=3I_4-\tfrac{3}{4}\mathbf{1}\mathbf{1}^T$ and $x=(2,8,5,5)^T$. The value of $x^TAx$ is ______ .
= 54
> **Split off the number.** $A=3M$ with $M=I_4-\tfrac14\mathbf{1}\mathbf{1}^T$. **Center.** The mean is $5$, so $Mx=(-3,3,0,0)^T$ and $x^TMx=18$. **Times 3.** $\mathbf{54}$.

@w4d2-4-8
Let $P=\tfrac15\mathbf{1}\mathbf{1}^T$ with $\mathbf{1}\in\mathbb{R}^5$, and let $x$ run over all unit vectors in $\mathbb{R}^5$. Which of the following statements is/are correct?
(A) The maximum of $x^TPx$ is $1$
(B) The maximum of $x^TPx$ is $5$
(C) Every unit $x$ with $\mathbf{1}^Tx=0$ gives the minimum
(D) Exactly one unit vector gives the maximum
= AC
> **Short form.** $x^TPx=\tfrac15(\mathbf{1}^Tx)^2$. **Maximum.** Along $\mathbf{1}$ the sum is $\sqrt{5}$, so the value is $\tfrac15\cdot5=1$: (A) is true, (B) is false. **Minimum.** The value 0 comes for every $x$ with $\mathbf{1}^Tx=0$: (C) is true. **How many?** $x$ and $-x$ give the same value, so two unit vectors reach the maximum: (D) is false. Answer **(A), (C)**.

@w4d2-4-9
Let $M=I_8-\tfrac18\mathbf{1}\mathbf{1}^T$ and $x\in\mathbb{R}^8$ with $x^Tx=1$ and $\mathbf{1}^Tx=2$. The value of $x^TMx$ is ______ (answer to one decimal place).
= 0.5
> **Expand.** $x^TMx=x^Tx-\tfrac18(\mathbf{1}^Tx)^2$. **Put in.** $1-\tfrac{4}{8}=\mathbf{0.5}$. The value is $0$ only when $x$ points along $\mathbf{1}$, and $1$ only when $\mathbf{1}^Tx=0$.

@w4d2-4-10
Let $M=I_n-\tfrac1n\mathbf{1}\mathbf{1}^T$ with $n\ge3$. For which unit vectors $x$ is $x^TMx$ **smallest**?
(A) Only the unit vectors with one entry $\pm1$ and the rest $0$
(B) All unit vectors whose entries add up to $0$
(C) Every unit vector, since $M$ is a projection matrix
(D) Only $\pm\tfrac1{\sqrt n}\mathbf{1}$
= D
> **Short form.** $x^TMx=1-\tfrac1n(\mathbf{1}^Tx)^2$. **Smallest** means that as much as possible is taken off: $x$ along $\mathbf{1}$, where $(\mathbf{1}^Tx)^2=n$ and the value is 0. These are the eigenvectors with the eigenvalue 0. (A) gives $1-\tfrac1n$, a value in between. Answer **(D)**.

@w4d2-4-11
Let $A=\begin{bmatrix}6&3\\3&6\end{bmatrix}$. What is the **smallest** value of $x^TAx$ over all $x\in\mathbb{R}^2$ with $x^Tx=1$?
(A) 0
(B) 3
(C) 6
(D) 9
= B
> **Eigenvalues.** $A(1,1)^T=9(1,1)^T$ and $A(1,-1)^T=3(1,-1)^T$. **On unit vectors** $x^TAx$ moves between the smallest and the largest eigenvalue. **Smallest.** $3$. (C) is the value at $x=(1,0)^T$, (D) is the largest value, and (A) would need a non-zero $x$ with $x^TAx=0$. Answer **(B)**.

@w4d2-4-12
Let $A=\begin{bmatrix}2&0\\0&12\end{bmatrix}$ and $x=(0.8,0.6)^T$, a unit vector. The value of $x^TAx$ is ______ (rounded off to two decimal places).
= 5.6(5.595to5.605)
> **Squares.** $x_1^2=0.64$ and $x_2^2=0.36$, together 1. **A weighted mean of the eigenvalues.** $2\cdot0.64+12\cdot0.36=\mathbf{5.6}$. So the value lies between the smallest eigenvalue 2 and the largest eigenvalue 12.

@w4d2-4-13
Let $A=\begin{bmatrix}5&2\\2&5\end{bmatrix}$. Which of the following numbers is/are a value of $x^TAx$ for some $x\in\mathbb{R}^2$ with $x^Tx=1$?
(A) $5$
(B) $3.5$
(C) $9$
(D) $7$
= ABD
> **Ends.** The eigenvalues are $3$ and $7$. **Between them.** When $x$ turns round the unit circle, $x^TAx$ changes without a jump, so **every** number from $3$ to $7$ is a value. (D), (A) and (B) are in this range. **Outside.** (C) is larger than the largest eigenvalue. Answer **(A), (B), (D)**.

@w4d3-1-2
240 samples, 40 of them kept for the final test. Each input has 20 numbers, and there are 4 classes. How many models does LOOCV train?
(a) $240$
(b) $199$
(c) $40$
(d) $200$
= d
> First take away the test samples: $240-40=200$. Then one split for each sample that is left. Each model trains on 199 samples.

@w4d3-1-3
5-fold cross-validation with 60 samples. How often is one fixed sample used for **training**?
(a) $5\text{ times}$
(b) $4\text{ times}$
(c) $12\text{ times}$
(d) $1\text{ time}$
= b
> There are 5 runs. The sample validates in exactly one of them and trains in the other 4.

@w4d3-1-4
A data set has 1500 samples, and each input has 50 numbers. 40 percent of the samples are kept for testing. A setting of the model is chosen from $\{1,3,5\}$ by LOOCV on the remaining samples. The total number of training runs is ______ .
= 2700
> **Training samples.** $1500\cdot0.6=900$. **One candidate** is trained once for each sample that is left out: 900 runs. **All 3 candidates.** $3\cdot900=\mathbf{2700}$. The 50 numbers in an input play no part.

@w4d3-1-5
Six training samples lie on a line. The nearest-neighbour classifier (one neighbour, distance $\lvert x-x'\rvert$) is judged by LOOCV. The number of samples that it classifies wrongly is ______ .

| $x$ | 2 | 3 | 7 | 12 | 13 | 17 |
| --- | --- | --- | --- | --- | --- | --- |
| Class | Q | Q | P | Q | P | P |
= 3
> **One round for each sample:** the sample and its nearest other sample. 2→3 right, 3→2 right, 7→3 **wrong**, 12→13 **wrong**, 13→12 **wrong**, 17→13 right. **Count.** **3** wrong. A sample is never its own neighbour, because it is left out in its round.

@w4d3-1-6
8-fold cross-validation and LOOCV are both run on the same 240 training samples with **one** candidate model. Each input has 64 numbers. Which of the following statements is/are correct?
(A) In both methods every sample is used exactly once for judging
(B) In LOOCV each split judges the model on 30 samples
(C) In 8-fold cross-validation each split trains on 210 samples
(D) LOOCV trains the model 64 times
= AC
> **8-fold.** One part has $240/8=30$ samples, and the other 210 train: (C) is true. **LOOCV** is the cut into 240 parts of one sample: it judges on 1 sample and trains 240 times. (B) and (D) are false. **Every part takes its turn once,** so each sample is judged exactly once in both methods: (A) is true. Answer **(A), (C)**.

@w4d3-1-7
A training set has 10 samples, 4 of class P and 6 of class Q. The majority classifier always answers with the class that is most frequent in its training part. What is its accuracy (the part of right answers) in LOOCV?
(A) 0.4
(B) 0.5
(C) 0.6
(D) 1
= C
> **Leave out a Q.** 5 Q against 4 P remain: the answer is Q, right. **Leave out a P.** 6 Q against 3 P remain: the answer is Q, wrong. **Accuracy.** $\tfrac{6}{10}=0.6$. Answer **(C)**.

@w4d3-1-8
A training set has 5 samples of class P and 5 of class Q. The majority classifier always answers with the class that is most frequent in its training part. In LOOCV the number of **wrong** answers is ______ .
= 10
> **Leave out a P.** 4 P and 5 Q remain: the answer is Q, wrong. **Leave out a Q.** The same the other way round: wrong. **Count.** All **10** answers are wrong. The left-out sample itself turns the majority against it.

@w4d3-1-9
LOOCV is used on 50 training samples to choose between 3 candidate models. Which of the following statements is/are correct?
(A) The cross-validation error of a candidate is the mean of 50 single results
(B) The test samples decide which candidate is chosen
(C) Each candidate is trained on 49 samples in every split
(D) After the choice, the best candidate is usually trained once more on all 50 samples
= ACD
> **Splits.** One sample is out, 49 train: (C) is true. **Error.** There are 50 splits, and the error is their mean: (A) is true. **Afterwards** the chosen model may use all training samples: (D) is true. **Test samples** are kept back for the final judgement. If they decided the choice, they would no longer be an honest test: (B) is false. Answer **(A), (C), (D)**.

@w4d3-2-2
`WHERE City = 'Kochi' OR City = 'Surat' AND Price > 90`. A row has the city Kochi and the price 70. Is it kept?
(a) Yes, because AND belongs only to Surat
(b) No, because a row cannot have two cities
(c) No, because the price is not above 90
(d) Yes, because the price is never tested
= a
> AND binds first: `City = 'Kochi' OR (City = 'Surat' AND Price > 90)`. The first part is true, so the row stays. For Surat the price **is** tested.

@w4d3-2-3
R has 4 columns and S has 4. They share 1 column, ID. How many columns does `SELECT * FROM R, S WHERE R.ID = S.ID` print?
(a) $7$
(b) $16$
(c) $6$
(d) $8$
= d
> `FROM R, S` puts all columns side by side: $4+4=8$. ID stands there twice. Only `NATURAL JOIN` merges it and prints 7.

@w4d3-2-4
MID is the primary key of Member, and the MID in Club references it. The number of rows returned by `SELECT * FROM Member, Club WHERE Member.MID = Club.MID AND Game = 'Chess' AND Age >= 20` is ______ .

**Member**

| MID | Name | Age |
| --- | --- | --- |
| 1 | Ajay | 20 |
| 2 | Bina | 25 |
| 3 | Chitra | 18 |
| 4 | Dinu | 21 |


**Club**

| Game | MID | Hours |
| --- | --- | --- |
| Chess | 1 | 3 |
| Yoga | 2 | 5 |
| Chess | 3 | 6 |
| Chess | 4 | 2 |
| Yoga | 1 | 1 |
= 2
> **One partner each.** MID is a key, so every row of Club gives exactly one joined row. **Keep Chess.** The members 1, 3, 4. **Keep the age.** Ajay (20) stays, Chitra (18) goes, Dinu (21) stays. **Count.** **2** rows. `>=` keeps the age 20 itself.

@w4d3-2-5
In the tables R and S the attribute B is **not** a key. The number of rows returned by `SELECT * FROM R, S WHERE R.B = S.B` is ______ .

**R**

| A | B |
| --- | --- |
| 1 | p |
| 2 | q |
| 3 | q |
| 4 | r |
| 5 | q |


**S**

| B | C |
| --- | --- |
| q | 1 |
| q | 2 |
| r | 3 |
| s | 4 |
= 7
> **Value by value,** rows in R times rows in S. p: $1\cdot0=0$, q: $3\cdot2=6$, r: $1\cdot1=1$, s: $0\cdot1=0$. **Add.** $0+6+1+0=\mathbf{7}$.

@w4d3-2-6
DID is the primary key of Dept, which has 8 rows. Emp has 30 rows, and its attribute DID references Dept but **may be NULL**. Which of the following statements is/are correct?
(A) `SELECT * FROM Dept, Emp` returns 240 rows
(B) `SELECT * FROM Dept, Emp WHERE Dept.DID = Emp.DID` always returns exactly 30 rows
(C) `SELECT * FROM Dept, Emp WHERE Dept.DID = Emp.DID` returns at least 8 rows
(D) `SELECT * FROM Dept, Emp WHERE Dept.DID = Emp.DID` returns at most 30 rows
= AD
> **No condition.** Every pair: $8\cdot30=240$ rows, (A) is true. **With the condition** a row of Emp has one partner, because DID is a key, or none when its DID is NULL. So at most 30 rows: (D) is true and (B) is false. **A department without employees** has no joined row, so nothing guarantees 8 rows: (C) is false. Answer **(A), (D)**.

@w4d3-2-7
How many rows does `SELECT * FROM Item, Stock WHERE Item.ID = Stock.ID AND City = 'Pune' OR Qty > 30` return?

**Item**

| ID | Price |
| --- | --- |
| 1 | 20 |
| 2 | 60 |


**Stock**

| City | ID | Qty |
| --- | --- | --- |
| Pune | 2 | 9 |
| Delhi | 2 | 40 |
| Pune | 1 | 50 |
(A) 6
(B) 3
(C) 5
(D) 2
= C
> **Brackets.** `(Item.ID = Stock.ID AND City = 'Pune') OR Qty > 30`. **First part:** 2 rows. **Second part** holds for **every** pair with a large Qty, also when the IDs differ: 4 rows. **Together,** each row once: 5. (B) puts the brackets round the OR. Answer **(C)**.

@w4d3-2-8
The number of rows returned by `SELECT * FROM Shop, Sale WHERE Shop.SID = Sale.SID AND (Zone = 'S' OR Amount > 20)` is ______ .

**Shop**

| SID | Zone |
| --- | --- |
| 1 | N |
| 2 | S |
| 3 | S |


**Sale**

| SID | Amount |
| --- | --- |
| 1 | 5 |
| 2 | 25 |
| 3 | 10 |
| 2 | 50 |
= 3
> **Join.** Each row of Sale meets its one shop. **Test the bracket.** (1, 5): zone N, goes, (2, 25): zone S, stays, (3, 10): zone S, stays, (2, 50): zone S, stays. **Count.** **3** rows. Without the brackets, pairs with different SID could come in too.

@w4d3-2-9
R has the attributes K and 1 more, and S has the attributes K and 5 more. How many columns does `SELECT * FROM R, S WHERE R.K = S.K` return?
(A) 8
(B) 7
(C) 6
(D) 12
= A
> **Columns of a product.** All columns of R and all columns of S: $2+6=8$. **The condition only removes rows.** Both K columns stay, with equal values. (B) would be the natural join, which prints the shared column once. Answer **(A)**.

@w4d3-3-2
$f$ is the sigmoid. At a point its height is $\tfrac{9}{10}$. What can you say about its slope there when $x$ grows?
(a) It is still growing, because $1-2f>0$
(b) It is already shrinking, because $1-2f<0$
(c) It is negative
(d) It has its largest value
= b
> $f''=f(1-f)(1-2f)$ has the sign of $1-2f=-\tfrac{4}{5}$. The slope itself is always positive, and it is largest at the height $\tfrac12$.

@w4d3-3-3
$g(x)=\sigma(2x)$. At a point $g(x)=\tfrac{1}{5}$. What is $g'(x)$?
(a) $\tfrac{8}{25}$
(b) $\tfrac{16}{25}$
(c) $\tfrac{2}{5}$
(d) $\tfrac{4}{25}$
= a
> The inner factor 2 stands once in front: $g'=2\,g(1-g)=2\cdot\tfrac{1}{5}\cdot\tfrac{4}{5}=\tfrac{8}{25}$.

@w4d3-3-4
Let $f(x)=\dfrac{1}{1+e^{-x}}$. The value of the second derivative $f''(x)$ at the point where $f(x)=0.9$ is ______ (rounded off to three decimal places).
= -0.072(-0.0725to-0.0715)
> **First derivative.** $f'=f(1-f)=f-f^2$. **Once more.** $f''=f'-2ff'=f(1-f)(1-2f)$. **Put in** $f=0.9$: $0.9\cdot0.1\cdot(-0.8)=\mathbf{-0.072}$. Above $f=\tfrac12$ the slope falls, so $f''<0$.

@w4d3-3-5
Let $f(x)=\dfrac{1}{1+e^{-x}}$. What are $f'(x)$ and $f''(x)$ at the point where $f(x)=\dfrac{1}{4}$?
(A) $f'=\tfrac{3}{16}$ and $f''=-\tfrac{3}{32}$
(B) $f'=\tfrac{3}{16}$ and $f''=\tfrac{3}{32}$
(C) $f'=\tfrac{3}{4}$ and $f''=\tfrac{3}{32}$
(D) $f'=\tfrac{3}{16}$ and $f''=\tfrac{9}{256}$
= B
> **Slope.** $f'=\tfrac{1}{4}\cdot\tfrac{3}{4}=\tfrac{3}{16}$. **The third factor.** $1-2f=\tfrac{1}{2}$. **Second derivative.** $\tfrac{3}{16}\cdot(\tfrac{1}{2})=\tfrac{3}{32}$. (D) squares the slope, and (A) has the wrong sign. Answer **(B)**.

@w4d3-3-6
Let $f(x)=\dfrac{1}{1+e^{-x}}$. The value of $f'(x)$ at the point where $f''(x)=0$ is ______ (answer as a decimal).
= 0.25
> **Factors.** $f''=f(1-f)(1-2f)$. **Only one can vanish.** $0<f<1$, so $1-2f=0$ and $f=\tfrac12$, at $x=0$. **Slope there.** $f'=\tfrac12\cdot\tfrac12=\mathbf{0.25}$: the largest slope of the curve.

@w4d3-3-7
Let $g(x)=2f(3x)$, where $f(x)=\dfrac{1}{1+e^{-x}}$. The value of $g'(x)$ at the point where $g(x)=0.4$ is ______ (rounded off to two decimal places).
= 0.96(0.955to0.965)
> **Find $f$.** $2f=0.4$, so $f=0.2$. **Chain rule.** $g'(x)=2\cdot f'(3x)\cdot3$. **Put in.** $f'=0.2\cdot0.8=0.16$, so $g'=6\cdot0.16=\mathbf{0.96}$. One factor stands outside, the other comes from the inner function.

@w4d3-3-8
Let $g(x)=2f(5x)-1$, where $f(x)=\dfrac{1}{1+e^{-x}}$. Which formula gives $g'(x)$ in terms of $g(x)$?
(A) $g'=5\,g(1-g)$
(B) $g'=\dfrac{5}{4}\,(1-g^2)$
(C) $g'=\dfrac{5}{2}\,(1-g^2)$
(D) $g'=10\,(1-g^2)$
= C
> **Back to $f$.** $f=\tfrac{1+g}2$ and $1-f=\tfrac{1-g}2$. **Chain rule.** $g'=2\cdot5\cdot f(1-f)$. **Put in.** $2\cdot5\cdot\tfrac{(1+g)(1-g)}{4}=\tfrac{5}{2}(1-g^2)$. **Two different 2s:** one stands in front of $f$, and the 4 comes from the two halves. (B) forgets the first. Answer **(C)**.

@w4d3-3-9
Let $g(x)=10f(2x)$, where $f(x)=\dfrac{1}{1+e^{-x}}$. The largest value of $g'(x)$ over all $x\in\mathbb{R}$ is ______ .
= 5
> **Slope of $f$.** $f(1-f)$ is largest at $f=\tfrac12$: the value is $\tfrac14$. **Factors in front.** $10\cdot2=20$. **Largest slope.** $20\cdot\tfrac14=\mathbf{5}$, at $x=0$.

@w4d3-3-10
Let $f(x)=\dfrac{1}{1+e^{-x}}$. Which of the following statements is/are correct for all $x\in\mathbb{R}$?
(A) $f''(-x)=-f''(x)$
(B) $f(-x)=-f(x)$
(C) $f(3x)+f(-3x)=1$
(D) $f'(-x)=-f'(x)$
= AC
> **The mirror rule.** $f(-x)=1-f(x)$ for every input, also for $3x$: (C) is true. (B) would make $f(0)=0$, but $f(0)=\tfrac12$. **Differentiate.** $-f'(-x)=-f'(x)$, so $f'(-x)=f'(x)$: the slope is the same on both sides and (D) is false. **Once more.** $-f''(-x)=f''(x)$: (A) is true. Answer **(A), (C)**.

@w4d3-3-11
Let $f(x)=\dfrac{1}{1+e^{-x}}$. For some real $a$ it is known that $f(a)=0.2$. The value of $5f(-a)$ is ______ (answer to one decimal place).
= 4
> **Mirror rule.** $f(-a)=\tfrac1{1+e^{a}}=1-f(a)$. **Put in.** $1-0.2=0.8$. **Times 5.** $\mathbf{4.0}$.

@w4d3-3-12
Let $f(x)=\dfrac{1}{1+e^{-x}}$, and let $f(a)=0.3$. At which other point does $f$ have the **same slope** as at $a$?
(A) At $1-a$, where $f=0.7$
(B) At no other point, since $f$ is increasing
(C) At $-a$, where $f=0.3$
(D) At $-a$, where $f=0.7$
= D
> **Slope at $a$.** $0.3\cdot0.7=0.21$. **Same product.** $f(1-f)$ stays the same when $f$ and $1-f$ change places: $f=0.7$. **Where?** $f(-a)=1-f(a)=0.7$, at $-a$. $f$ is increasing, but its slope first grows and then falls. Answer **(D)**.

@w4d3-3-13
Let $f(x)=\dfrac{1}{1+e^{-x}}$ and $L(x)=\ln\left(1+e^{x}\right)$. What is $L'(x)$ at the point where $f(x)=0.9$?
(A) $0.1$
(B) $0.09$
(C) $-0.1$
(D) $0.9$
= D
> **Differentiate.** $L'(x)=\tfrac{e^x}{1+e^x}$. **Divide by $e^x$.** $\tfrac{1}{e^{-x}+1}=f(x)$. **Value.** $0.9$. (C) belongs to $\ln(1+e^{-x})$, whose derivative is $f(x)-1$, and (B) is $f'(x)$. Answer **(D)**.

@w4d3-4-2
$X$ has the columns $(2,1)^T$ and $(6,3)^T$. For which $z$ is $Xz=0$?
(a) $(3,1)^T$
(b) $(1,1)^T$
(c) $(3,-1)^T$
(d) $(-1,3)^T$
= c
> $Xz$ is $z_1$ times the first column plus $z_2$ times the second. The second column is 3 times the first, so $3\cdot x_1-x_2=0$. The columns are dependent, and $\det X^{T}X=0$.

@w4d3-4-3
$X$ has 4 rows and 3 **independent** columns. Which matrix is invertible?
(a) $XX^{T}$, a $4\times4$ matrix
(b) $X^{T}X$, a $3\times3$ matrix
(c) Neither, because $X$ is not square
(d) Both
= b
> Both products have the rank 3. That is full for size 3 and too small for size 4.

@w4d3-4-4
Let $x_1=(1,2,1)^T$, $x_2=(1,0,1)^T$, and let $A$ be the $2\times2$ matrix with $A_{ij}=x_i^Tx_j$. The determinant of $A$ is ______ .
= 8
> **Dot products.** $x_1^Tx_1=6$, $x_1^Tx_2=2$, $x_2^Tx_2=2$. **Matrix.** $A=\begin{bmatrix}6&2\\2&2\end{bmatrix}$. **Determinant.** $6\cdot2-2^2=\mathbf{8}$. It is positive, because the two vectors point in different directions.

@w4d3-4-5
Let $x_1=(2,1)^T$, $x_2=(1,4)^T$, and let $A$ be the $2\times2$ matrix with $A_{ij}=x_i^Tx_j$. The determinant of $A$ is ______ .
= 49
> **Square $X$.** $X=\begin{bmatrix}2&1\\1&4\end{bmatrix}$ has the determinant $7$. **Product rule.** $\det A=\det(X^T)\det(X)=(\det X)^2=\mathbf{49}$. **Check.** $A=\begin{bmatrix}5&6\\6&17\end{bmatrix}$ and $5\cdot17-6^2=49$. This short way needs a square $X$.

@w4d3-4-6
Two vectors of $\mathbb{R}^7$ have the lengths $\lVert x_1\rVert=4$ and $\lVert x_2\rVert=3$, and $x_1^Tx_2=5$. What is the determinant of the $2\times2$ matrix $A$ with $A_{ij}=x_i^Tx_j$?
(A) 119
(B) 169
(C) 144
(D) -13
= A
> **Diagonal.** $4^2=16$ and $3^2=9$. **Off the diagonal** twice $5$. **Determinant.** $16\cdot9-5^2=119$. (D) forgets to square the lengths, and (B) adds the last product. The size 7 of the vectors plays no part. Answer **(A)**.

@w4d3-4-7
Let $x_1=(1,0,2)^T$, $x_2=(0,1,1)^T$, $x_3=(3,1,a)^T$, and let $A$ be the $3\times3$ matrix with $A_{ij}=x_i^Tx_j$. $A$ is **not** invertible for $a=$ ______ .
= 7
> **Dependent vectors.** $A=X^TX$ is not invertible exactly when $x_1,x_2,x_3$ are linearly dependent. **Find $x_3=c_1x_1+c_2x_2$.** The first two entries give $c_1=3$ and $c_2=1$. **Third entry.** $a=3\cdot2+1\cdot1=\mathbf{7}$. For every other $a$ the three vectors are independent.

@w4d3-4-8
Let $x_1=(1,1,0)^T$, $x_2=(0,1,1)^T$, $x_3=(1,2,1)^T$, $x_4=(1,0,0)^T$, and let $A$ be the $4\times4$ matrix with $A_{ij}=x_i^Tx_j$. The rank of $A$ is ______ .
= 3
> **Rank of $A$.** $A=X^TX$ has the same rank as $X$. **Look for dependent vectors.** $x_3=x_1+x_2$, and $x_4$ is not a combination of $x_1$ and $x_2$. **Independent ones.** 3 of the four. The rank is **3**, so $A$ is a $4\times4$ matrix that is not invertible.

@w4d3-4-9
Let $x_1,\dots,x_{7}$ be vectors in $\mathbb{R}^{4}$, and let $A$ be the $7\times7$ matrix with $A_{ij}=x_i^Tx_j$. Which ONE of the following is always correct?
(A) $A$ is not invertible
(B) $\mathrm{rank}(A)=4$
(C) $A$ is invertible when no two of the vectors are parallel
(D) $\det A>0$ when all the vectors are different
= A
> **Too many vectors.** In $\mathbb{R}^{4}$ at most 4 vectors are independent, so 7 vectors are dependent. **Then** $Xz=0$ for some $z\ne0$, and $Az=X^TXz=0$: $A$ is not invertible, its determinant is 0. **The rank** is at most 4, and it is smaller when the vectors lie in a plane or on a line: (B) is not always true. Answer **(A)**.

@w4d3-4-10
Let $x_1,\dots,x_{6}\in\mathbb{R}^{6}$ be linearly **independent**, and let $A_{ij}=x_i^Tx_j$. Which of the following statements is/are always correct?
(A) All eigenvalues of $A$ are positive
(B) All entries of $A$ are positive
(C) $A$ is symmetric and invertible
(D) $z^TAz=0$ for some $z\ne0$
= AC
> **Length.** $z^TAz=z^TX^TXz=\lVert Xz\rVert^2$. **Independent columns:** $Xz=0$ only for $z=0$. So $z^TAz>0$ for every $z\ne0$: (D) is false. **Eigenvalues.** With $Az=\lambda z$ we get $\lambda\lVert z\rVert^2=\lVert Xz\rVert^2>0$: (A) is true, and so is (C). **Entries.** $x_1^Tx_2$ is negative when the angle is larger than a right angle: (B) is false. Answer **(A), (C)**.

@w4d3-4-11
Let $x_1=(1,1,0)^T$, $x_2=(0,2,1)^T$, $x_3=(1,0,1)^T$, let $A$ be the $3\times3$ matrix with $A_{ij}=x_i^Tx_j$, and let $z=(2,1,-1)^T$. The value of $z^TAz$ is ______ .
= 17
> **One vector.** $Xz=2x_1+x_2-x_3=(1,4,0)^T$. **Its squared length.** $1+16+0=\mathbf{17}$. So $z^TAz$ is a squared length: it can never be negative.

@w4d3-4-12
The largest eigenvalue of $X^TX$ is $16$. What does this say about the length of $Xz$ for unit vectors $z$?
(A) Nothing, since $X$ need not be square
(B) It is at most $16$, and $16$ is reached
(C) It is at most $4$, and $4$ is reached
(D) It is at least $4$ for every $z$
= C
> **Square of the length.** $\lVert Xz\rVert^2=z^T(X^TX)z\le16$ for a unit vector $z$. **Take the root.** $\lVert Xz\rVert\le4$, and the eigenvector reaches it. **Name.** This largest stretch $4=\sqrt{16}$ is the largest **singular value** of $X$. $X^TX$ is square for every $X$. Answer **(C)**.

@w4d3-4-13
Let $X$ be a $6\times3$ real matrix of rank 3. Which ONE of the following statements is correct?
(A) $XX^T$ is invertible, since $X$ has full column rank
(B) $\mathrm{rank}(XX^T)=3$, so the $6\times6$ matrix $XX^T$ is not invertible
(C) $\det(X^TX)=(\det X)^2$
(D) $X^TX$ and $XX^T$ have the same size
= B
> **Sizes.** $X^TX$ is $3\times3$, $XX^T$ is $6\times6$. **Rank.** Both have the rank of $X$, which is 3. **Small one:** rank 3 of 3, invertible. **Large one:** rank 3 of 6, not invertible. $\det X$ does not exist, because $X$ is not square, so (C) has no meaning. Answer **(B)**.

@w4d3-4-14
Let $X=\begin{bmatrix}1&1\\1&2\\0&1\end{bmatrix}$. The value of $\det(X^TX)+\det(XX^T)$ is ______ .
= 3
> **The large one.** $XX^T$ is $3\times3$, but its rank is at most 2, so its determinant is 0. **The small one.** $X^TX=\begin{bmatrix}2&3\\3&6\end{bmatrix}$ has the determinant $2\cdot6-3^2=3$. **Add.** $3+0=\mathbf{3}$.

@w4d3-4-15
Let $X$ be a $5\times4$ real matrix of rank 3. Which of the following statements is/are correct?
(A) $X^TX$ is invertible
(B) $X^TX$ has a negative eigenvalue
(C) $\mathrm{rank}(X^TX)=3$
(D) $0$ is an eigenvalue of $X^TX$
= CD
> **Same rank.** $X^TX$ has the rank of $X$: (C) is true. **Its size** is $4\times4$ and the rank is only 3, so it is not invertible: (A) is false, and 0 is an eigenvalue: (D) is true. **Never negative.** $z^TX^TXz=\lVert Xz\rVert^2\ge0$: (B) is false. Answer **(C), (D)**.

@w4d4-1-2
Follow the larger side of a binary search on 45 keys. How many three-way comparisons are needed at most?
(a) $6$
(b) $23$
(c) $7$
(d) $5$
= a
> $45\to22\to11\to5\to2\to1\to0$. The range is not empty 6 times: 6 comparisons.

@w4d4-1-3
A search looks at 7 middle keys. Each look says “equal, less or greater”. How many comparisons does the question count?
(a) $21$
(b) $8$
(c) $14$
(d) $7$
= d
> “Equal, less or greater” is one comparison with three results. 7 looks are 7 comparisons.

@w4d4-1-4
Three sorted arrays have 700, 20 and 3 distinct keys. A key $y$ is looked up by binary search in the first, then in the second, then in the third array, until it is found. Each comparison has the result equal, less or greater. The maximum number of comparisons if $y$ is in **none** of them is ______ .
= 17
> **After a miss** at most $\lfloor n/2\rfloor$ keys are left. **Chains.** $700\to350\to175\to87\to43\to21\to10\to5\to2\to1$; $20\to10\to5\to2\to1$; $3\to1$. **Lengths.** $10+5+2$. **Add.** $\mathbf{17}$. One look at the middle key is **one** comparison, whatever its result.

@w4d4-1-5
A sorted array grows from 100 to 200 distinct keys. By how much does the **maximum** number of three-way comparisons of binary search grow?
(A) It doubles from 8 to 16
(B) By 7
(C) By 1
(D) By 50
= C
> **One look** at the middle key of 200 leaves at most 100. **Then** the old search starts. **Count.** 100 keys need at most 7, 200 keys at most $7+1=8$ comparisons. Doubling the size costs one more comparison. Answer **(C)**.

@w4d4-1-6
Binary search with three-way comparisons needs **at most 9** comparisons for every key $y$, present or not. The largest possible number of keys in the array is ______ .
= 511
> **Build it up.** 1 comparison handles 1 key. One more comparison adds the middle key and a second half: $1,3,7,15,\dots$ **Rule.** $k$ comparisons handle $2^k-1$ keys. **Put in.** $2^{9}-1=\mathbf{511}$. With 512 keys the chain of halves has 10 steps.

@w4d4-1-7
A sorted array has 200 distinct keys. Binary search uses mid $=\lfloor(\text{low}+\text{high})/2\rfloor$ and three-way comparisons. The **minimum** number of comparisons after which it can say that $y$ is **not** in the array is ______ .
= 7
> **The smaller part.** One key is looked at, and of the other $n-1$ the smaller side has $\lfloor(n-1)/2\rfloor$. **Chain.** $200\to99\to49\to24\to11\to5\to2\to0$. **Count the looks** until nothing is left: **7**. The maximum would be 8.

@w4d4-1-8
A sorted array has 127 distinct keys at the positions 0 to 126. Binary search uses mid $=\lfloor(\text{low}+\text{high})/2\rfloor$ and three-way comparisons. Which of the following statements is/are correct?
(A) With one more key the maximum number of comparisons stays the same
(B) Exactly 64 keys are found with the last possible comparison, number 7
(C) Some absent keys need fewer than 7 comparisons
(D) The first comparison looks at position 63
= BD
> **Full levels.** $127=2^{7}-1$: the comparisons 1, 2, 3, … can find 1, 2, 4, … keys. **First look.** $\lfloor(0+126)/2\rfloor=63$: (D) is true. **Last level.** $2^{6}=64$ keys: (B) is true. **One key more** starts a new level, so the maximum becomes 8: (A) is false. **Absent keys** always fall through all 7 levels: (C) is false. Answer **(B), (D)**.

@w4d4-1-9
Binary search with mid $=\lfloor(\text{low}+\text{high})/2\rfloor$ looks for $y=20$ in this array. With which keys is $y$ compared, in this order?

| Position | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Key | 4 | 9 | 13 | 17 | 20 | 26 | 31 | 35 | 42 | 48 | 55 | 60 | 66 |
(A) 31, 20
(B) 31, 13, 20
(C) 31, 17, 26, 20
(D) 31, 13, 26, 20
= B
> **Step by step.** $[0,12]$ → position 6, key 31, go left; $[0,5]$ → position 2, key 13, go right; $[3,5]$ → position 4, key 20, found. **Order:** 31, 13, 20. Answer **(B)**.

@w4d4-2-2
How many solutions with $x_i\ge0$ has $x_1+x_2+x_3=8$?
(a) $\binom{10}{2}$
(b) $\binom{11}{3}$
(c) $\binom{7}{2}$
(d) $\binom{8}{2}$
= a
> 8 units and 2 bars need $8+2=10$ places. Choose the places of the bars: $\binom{10}{2}=45$.

@w4d4-2-3
9 equal sweets go to 4 children, and **every child gets at least one**. In how many ways?
(a) $\binom{12}{3}$
(b) $\binom{5}{3}$
(c) $\binom{9}{4}$
(d) $\binom{8}{3}$
= d
> Give one to each child, 5 are left. Or put 3 bars into the 8 gaps between the sweets: $\binom{8}{3}=56$. $\binom{12}{3}$ would let a child go away empty.

@w4d4-2-4
The number of integer solutions of $x_1+x_2+x_3+x_4=15$ with $x_1\ge2$, $x_2\ge1$, $x_3\ge3$, $x_4\ge1$ is ______ .
= 165
> **Give the minimums.** $2+1+3+1=7$, so $15-7=8$ is left. **Share it out freely.** Non-negative solutions of $y_1+\dots+y_4=8$: $\binom{11}{3}=\mathbf{165}$. The bars are $4-1=3$, the places are $8+3=11$.

@w4d4-2-5
One non-negative integer solution of $x_1+x_2+x_3=6$ is chosen at random, and every solution has the same chance. What is the probability that **all three** numbers are positive?
(A) $\dfrac{15}{28}$
(B) $\dfrac{5}{18}$
(C) $\dfrac{5}{14}$
(D) $\dfrac{9}{14}$
= C
> **All solutions.** $\binom{8}{2}=28$. **Positive ones.** Give each 1, then $\binom{5}{2}=10$. **Divide.** $\tfrac{10}{28}=\tfrac{5}{14}$. (D) is the chance of at least one 0. Answer **(C)**.

@w4d4-2-6
Consider the integer solutions of $x_1+x_2+x_3=8$. Which of the following statements is/are correct?
(A) Exactly 8 non-negative solutions have $x_1=0$
(B) There are 28 non-negative solutions
(C) There are 21 positive solutions
(D) There are 45 non-negative solutions
= CD
> **Non-negative.** $\binom{10}{2}=45$: (D) is true, (B) is false. **Positive.** $\binom{7}{2}=21$: (C) is true. **$x_1=0$.** $x_2+x_3=8$ with $x_2=0,1,\dots,8$: that is $9$ solutions, so (A) is false. The end values 0 and 8 both count. Answer **(C), (D)**.

@w4d4-2-7
The number of non-negative integer solutions of $x_1+x_2+x_3+x_4=11$ in which **exactly one** of the variables is 0 is ______ .
= 180
> **Choose the zero.** 4 ways. **The other three are positive** and add up to 11: $\binom{10}{2}=45$ ways. **Multiply.** $4\cdot45=\mathbf{180}$. With non-negative values for the others, solutions with two zeros would come in more than once.

@w4d4-2-8
Which count is equal to the number of **non-negative** integer solutions of $x_1+\dots+x_5=5$?
(A) **Positive** solutions of $y_1+\dots+y_5=5$
(B) **Positive** solutions of $y_1+\dots+y_5=10$
(C) **Non-negative** solutions of $y_1+\dots+y_6=5$
(D) **Positive** solutions of $y_1+\dots+y_5=9$
= B
> **Add 1 to each.** $y_i=x_i+1$ turns $x_i\ge0$ into $y_i\ge1$, and the sum grows by 5: from 5 to 10. **Same number** of solutions, one for one: $\binom{9}{4}=126$ on both sides. (A) forgets the step in the sum. Answer **(B)**.

@w4d4-2-9
The number of integer solutions of $x_1+x_2+x_3\le9$ with $x_1\ge1$, $x_2\ge1$ and $x_3\ge1$ is ______ .
= 84
> **Slack variable.** $x_1+x_2+x_3+t=9$ with $t\ge0$. **Give the minimums.** $9-3=6$ is left for **four** variables. **Count.** $\binom{9}{3}=\mathbf{84}$.

@w4d4-3-2
The root is MAX. Its first MIN child has the leaves 4 and 7, its second MIN child the leaves 3, 10, 6. How many leaves are pruned?
(a) $1$
(b) $0$
(c) $2$
(d) $3$
= c
> $\alpha=4$. In the second node the first leaf already is at most $\alpha$. The leaf 3 causes the cut and was read. After it 2 leaves are left: 2 are pruned.

@w4d4-3-3
MIN already has the value 9. When does the search stop at a **MAX** node below it?
(a) At the first child $\ge9$
(b) Only after all children were read
(c) Only at a child $>9$, equality is not enough
(d) At the first child $\le9$
= a
> $\beta=9$. One child $\ge9$ already makes the node no better than that for the player above, and equality gives them nothing new.

@w4d4-3-4
The root of a game tree is a MAX node. Its four children are MIN nodes with the leaves shown, from left to right. Alpha-beta pruning looks at the tree from left to right. The number of leaves that are **not** looked at is ______ .

| MIN node | Leaves |
| --- | --- |
| first | 4, 8, 5 |
| second | 2, 9, 6 |
| third | 6, 5, 7 |
| fourth | 5, 1, 9 |
= 4
> **First.** 4, 8, 5: value 4. **Second.** 2: value at most 2, so the rest is pruned. **Third.** 6, 5, 7: value 5. **Fourth.** 5: value at most 5, so the rest is pruned. **Count.** Read are 8 of 12 leaves, **4** are skipped. The value of the root is 5.

@w4d4-3-5
The root is a MAX node with two MIN children. The first MIN node has the leaves 3, $x$ and 8. The second MIN node has the first leaf 6 and then more leaves. For which $x$ are the other leaves of the second MIN node pruned by alpha-beta pruning (left to right)?
(A) $x\ge6$
(B) for no $x$
(C) $x\ge3$
(D) $x\le6$
= B
> **First MIN node.** Its value is $\min(3,x,8)$, which is at most 3. So $\alpha\le3$ for every $x$. **Second MIN node.** After the leaf 6 its value is at most 6. **Prune** needs $6\le\alpha$. But $\alpha\le3<6$, so it never happens. Answer **(B)**.

@w4d4-3-6
The root is a **MIN** node with two MAX children. The first MAX node has the leaves 9 and 5. The second MAX node has the leaves $z$, 1 and 7, from left to right. Alpha-beta pruning goes from left to right. Which of the following statements is/are correct?
(A) For $z=7$ the value of the root is 9
(B) For $z=8$ the leaves 1 and 7 are pruned
(C) For $z=12$ the value of the root is 9
(D) For $z=9$ the leaves 1 and 7 are pruned
= CD
> **First MAX node.** Value 9, so $\beta=9$. **Second MAX node.** After $z$ its value is at least $z$. **Prune** when $z\ge9$: (D) is true, equality is enough. For $z=8$ all leaves are read: (B) is false. **Root.** For $z=12$ the second child is at least 12, so MIN takes 9: (C) is true. For $z=7$ the second child is worth 7, and MIN takes this smaller value: (A) is false. Answer **(C), (D)**.

@w4d4-3-7
The root of a game tree is a **MIN** node. Its three children are MAX nodes with the leaves shown, from left to right. Alpha-beta pruning looks at the tree from left to right. The number of leaves that are looked at is ______ .

| MAX node | Leaves |
| --- | --- |
| first | 7, 3, 6 |
| second | 2, 7, 9 |
| third | 8, 1, 4 |
= 6
> **First.** 7, 3, 6: value 7. **Second.** 2, 7: value at least 7, so the rest is pruned. **Third.** 8: value at least 8, so the rest is pruned. **Count.** **6** of 9 leaves are read. The value of the root is 7.

@w4d4-3-8
At a MIN node below a MAX root $\alpha=8$. The first leaf of this MIN node is also $8$. What does alpha-beta pruning do with the other leaves of this node?
(A) It reads them, since pruning needs a value **smaller** than $\alpha$
(B) It reads them, since a later leaf may be larger
(C) It prunes them, and the value of the root becomes smaller than $8$
(D) It prunes them, since the node can no longer be better than $8$ for MAX
= D
> **The MIN node** is worth at most 8 from now on; a larger leaf cannot raise it. **The root** already has a child worth 8. **No gain possible,** so the rest is pruned: the test is $\le\alpha$, not $<\alpha$. The value of the root stays at least 8. Answer **(D)**.

@w4d4-3-9
The root is a MAX node with 5 MIN children, and each MIN node has 7 leaves. All leaves have different utilities. If children and leaves stand in the best possible order for alpha-beta pruning, the number of leaves that are looked at is ______ .
= 11
> **First MIN node.** Its value needs all 7 leaves. **Every other MIN node** shows its smallest leaf first; one leaf is enough to see that it is worse. **Count.** $7+4\cdot1=\mathbf{11}$ of 35 leaves.

@w4d4-3-10
The root is a MAX node with 4 MIN children, and each MIN node has 3 leaves. All leaves have different utilities. If the leaves stand in the **worst** possible order for alpha-beta pruning, the number of leaves that are looked at is ______ .
= 12
> **Worst order.** Each MIN node is better for MAX than all nodes before it. Then none of its leaves is $\le\alpha$. **So nothing is pruned** and all $4\cdot3=\mathbf{12}$ leaves are read. Pruning never changes the value of the root, but it need not save anything.

@w4d4-3-11
The root is a MAX node with 3 MIN children, and each MIN node has 7 leaves with different utilities. At most how many leaves can alpha-beta pruning **skip**?
(A) 14
(B) 9
(C) 12
(D) 18
= C
> **Always read.** All 7 leaves of the first MIN node, and at least one leaf of each of the other 2 nodes. **Together** $7+2=9$. **Skipped at most.** $21-9=12$. (A) forgets that each later node must show one leaf, and (B) counts the leaves that are read. Answer **(C)**.

@w4d4-4-2
Fit $y=wx$ to $(1,1)$ and $(3,5)$. What is $w$?
(a) $\tfrac{8}{5}$
(b) $\tfrac{4}{3}$
(c) $\tfrac{3}{2}$
(d) $2$
= a
> $w=\frac{1+15}{1+9}=\tfrac{8}{5}$. The slope of the line through both points, $2$, belongs to a model with a constant.

@w4d4-4-3
$y=a+bx$ was fitted with the smallest sum of squared errors, $r_i=y_i-a-bx_i$. Which sums are surely 0?
(a) Only $\sum r_i$
(b) $\sum r_i$ and $\sum x_ir_i$
(c) Only $\sum x_ir_i$
(d) $\sum r_i$ and $\sum r_i^{2}$
= b
> $\partial E/\partial a=0$ gives $\sum r_i=0$, and $\partial E/\partial b=0$ gives $\sum x_ir_i=0$: one equation for each number that was fitted.

@w4d4-4-4
The model $y=wx$ is fitted by least squares to the data in the table. The optimal value of $w$ is ______ (answer to one decimal place).

| $x$ | −2 | 1 | 1 | 2 |
| --- | --- | --- | --- | --- |
| $y$ | −4 | 1 | 3 | 4 |
= 2
> **Two sums.** $\sum xy=8+1+3+8=20$ and $\sum x^2=4+1+1+4=10$. **Divide.** $w=\tfrac{20}{10}=\mathbf{2}$. **Check.** The residuals $y-wx$ satisfy $\sum x(y-wx)=0$.

@w4d4-4-5
The model $y=wx$ is fitted by least squares to the data in the table, and the best slope is $w=3$. The value of $a$ is ______ (answer to one decimal place).

| $x$ | 1 | 2 | 2 |
| --- | --- | --- | --- |
| $y$ | $a$ | 5 | 6 |
= 5
> **Condition.** $\sum xy=w\sum x^2$. **Right side.** $3\cdot9=27$. **Left side.** $22+a$. **Solve.** $a=\tfrac{27-22}{1}=\mathbf{5}$.

@w4d4-4-6
The model $y=wx$ is fitted by least squares to the data in the table. What is the best slope $w$?

| $x$ | 1 | 1 | 3 |
| --- | --- | --- | --- |
| $y$ | 2 | 5 | 4 |
(A) $\dfrac{25}{9}$
(B) $\dfrac{11}{5}$
(C) $\dfrac{11}{19}$
(D) $\dfrac{19}{11}$
= D
> **Two sums.** $\sum xy=2+5+12=19$ and $\sum x^2=1+1+9=11$. **Divide.** $w=\tfrac{19}{11}$. (B) is $\sum y/\sum x$, (A) is the mean of the three ratios $y/x$, and (C) is the fraction upside down. Points with a large $x$ count more, because $xy$ and $x^2$ grow with $x$. Answer **(D)**.

@w4d4-4-7
The model $y=wx$ is fitted by least squares to the points $(1,3)$ and $(2,1)$. The **smallest value** of the sum of squared errors is ______ (answer to one decimal place).
= 5
> **Slope.** $w=\tfrac{5}{5}=1$. **Residuals.** $3-1\cdot1=2$ and $1-1\cdot2=-1$. **Squares.** $4+1=\mathbf{5}$. **Short check.** $\sum y^2-\tfrac{(\sum xy)^2}{\sum x^2}=10-\tfrac{25}{5}$, the same value.

@w4d4-4-8
The model $y=wx$ is fitted by least squares to the points $(1,5),\ (1,1),\ (2,0)$, and $r_1,r_2,r_3$ are the residuals $y-wx$. Which of the following statements is/are correct?
(A) The point $(0,7)$, added to the data, changes $w$
(B) If every $y$ value is doubled, $w$ is doubled
(C) $r_1+r_2+r_3=0$
(D) $r_1+r_2+2r_3=0$
= BD
> **Slope.** $w=\tfrac{6}{6}=1$. **Residuals.** $4,\ 0,\ -2$. **Weighted with $x$** they add up to 0: (D) is true. That is where the formula for $w$ comes from. **Without weights** the sum is $2$: (C) is false. **A point with $x=0$** adds nothing to $\sum xy$ and $\sum x^2$: (A) is false. **Doubled $y$** doubles only $\sum xy$: (B) is true. Answer **(B), (D)**.

@w4d4-4-9
The model $y=wx$ is fitted by least squares to $n$ points, not all with $x=0$, and the best slope is $w$. Then every $x$ is replaced by $5x$, and the $y$ values stay. What is the new best slope?
(A) $5w$
(B) $w$
(C) $\dfrac{w}{5}$
(D) $\dfrac{w}{25}$
= C
> **Top.** $\sum(5x)y=5\sum xy$. **Bottom.** $\sum(5x)^2=25\sum x^2$. **Divide.** $\tfrac{5}{25}w=\tfrac{w}{5}$. **Picture.** The points move 5 times as far to the right at the same height, so the line is flatter. (D) squares only the bottom. Answer **(C)**.

@w3-repair-1-0
Both relations have the attribute $name$. Which condition says that **every name in** $Pilot$ **also appears in** $Member$?
(A) $\Pi_{name}(Pilot)\cup \Pi_{name}(Member)=\phi$
(B) $\Pi_{name}(Member)\setminus \Pi_{name}(Pilot)=\phi$
(C) $\Pi_{name}(Pilot)\cap \Pi_{name}(Member)=\phi$
(D) $\Pi_{name}(Pilot)\setminus \Pi_{name}(Member)=\phi$
= D
> **Name the empty part.** “In $Pilot$ but not in $Member$” is the part that must be empty, so the difference is empty: (D). (C) would mean that they share no name at all. (B) turns the difference round, and (A) is true only when both are empty. Answer **(D)**.

@w3-repair-1-1
**r**

| $A$ | $B$ | $C$ |
| --- | --- | --- |
| 1 | 3 | u |
| 2 | 8 | v |
| 3 | 8 | u |
| 4 | 6 | w |
| 5 | 1 | v |
| 6 | 2 | w |


The number of tuples in $\sigma_{B>5\,\vee\,C=u}(r)$ is ______ .
= 4
> **First condition.** Rows 2, 3, 4. **Second condition.** Rows 1, 3. **Union, not intersection.** $\sigma_{p\vee q}(r)=\sigma_p(r)\cup\sigma_q(r)$: rows 1, 2, 3, 4. **Count.** **4**. The intersection would belong to $\wedge$ and has 1.

@w3-repair-1-2
$r(A,B)$ has 45 rows and $s(B,C)$ has 12 rows. $B$ is the primary key of $s$, and $r.B$ is a foreign key to $s$ without empty values. How many rows has $r\bowtie s$?
(A) Exactly 45
(B) Exactly 12
(C) Exactly 57
(D) At most 540, but the exact number is open
= A
> **At most one partner.** $B$ is a key of $s$. **At least one partner.** The foreign key says that the value exists in $s$. **So** every row of $r$ gives exactly one joined row: 45. Rows of $s$ without a partner add nothing. Answer **(A)**.

@w3-repair-1-3
**r**

| $A$ | $B$ | $C$ |
| --- | --- | --- |
| 3 | k | 1 |
| 4 | k | 2 |
| 4 | m | 3 |


**s**

| $A$ | $B$ | $D$ |
| --- | --- | --- |
| 3 | k | u |
| 4 | k | v |
| 4 | k | w |
| 4 | m | x |


The number of tuples in $r\bowtie s$ is ______ .
= 4
> **Shared columns.** $A$ **and** $B$. **Go through $r$.** (3, k) finds 1, (4, k) finds 2, (4, m) finds 1. **Add.** **4**. Comparing only $A$ would give 7.

@w3-repair-1-4
**r**

| $name$ | $skill$ |
| --- | --- |
| Eva | p |
| Fay | q |
| Eva | q |
| Gus | p |
| Hari | r |


$s(skill)$ has **no** rows. The number of tuples in $r\div s$ is ______ .
= 4
> **The question of division.** Which names of $r$ stand with every skill in $s$? **Nothing to miss.** $s$ is empty, so no name can fail. **Answer.** All names of $r$: Eva, Fay, Gus, Hari. That is **4**. It is the same reason why a rule “for every partner” holds for a row without a partner.

@w3-repair-2-0
An employee has the attributes years of service (computed from the joining date), skills (any number of them) and name (first, middle, last). Which description is right?
(A) years of service: derived; name: multivalued; skills: composite
(B) name: derived; skills: multivalued; years of service: composite
(C) years of service: derived; skills: multivalued; name: composite
(D) skills: derived; years of service: multivalued; name: composite
= C
> **Computed** from the joining date: years of service is **derived**. **Several values** for one employee: skills is **multivalued**. **Parts** with their own names: name is **composite**. Composite means parts of one value, multivalued means several values. Answer **(C)**.

@w3-repair-2-1
**staff**

| $id$ | $mgr$ |
| --- | --- |
| 1 | NULL |
| 2 | 1 |
| 3 | 2 |
| 4 | 2 |
| 5 | 3 |
| 6 | 1 |
| 7 | 6 |


$mgr$ is a foreign key that references the primary key $id$ of the same table, with **ON DELETE CASCADE**. The row with $id=2$ is deleted. The number of rows that are left is ______ .
= 3
> **Follow the chain.** Deleted are 2, 3, 4, 5. **Stop** when nobody points to a deleted row any more. **Left.** $7-4=\mathbf{3}$ rows. Cascade goes from the referenced row to the rows that point to it, never upwards.

@w3-repair-2-2
$Loan.bid$ is a foreign key to the primary key $bid$ of $Book$. There is **no** ON DELETE clause and no ON UPDATE clause. Rows of $Loan$ with $bid=5$ exist. Which of the following changes is/are **rejected**?
(A) Inserting a row into $Book$ with a new value of $bid$
(B) Deleting the row $bid=5$ from $Book$
(C) Deleting all rows with $bid=5$ from $Loan$
(D) Inserting a row into $Loan$ with a value of $bid$ that is not in $Book$
= BD
> **The rule.** Every $bid$ in $Loan$ must exist in $Book$. **It breaks** when the right side loses a value that is in use, (B), or when the left side gets a value that does not exist, (D). **It cannot break** when the left side shrinks, (C), or the right side grows, (A). Answer **(B), (D)**.

@w3-repair-3-0
Let $f(x)=x\sin\frac1x$ for $x\ne0$ and $f(0)=0$. What is true at $x=0$?
(A) $f$ is differentiable and $f'(0)=1$
(B) $f$ is continuous but not differentiable
(C) $f$ is not continuous
(D) $f$ is differentiable and $f'(0)=0$
= B
> **Definition.** $\tfrac{f(h)-0}{h}=\sin\tfrac1h$. **No limit.** $\sin\tfrac1h$ swings between $-1$ and $1$ for ever. **Continuous** all the same: $|x\sin\tfrac1x|\le|x|\to0$. One factor $x$ less, and the slope is lost. Answer **(B)**.

@w3-repair-3-1
$\displaystyle\lim_{x\to\infty}\frac{5x+\cos x}{2x-\sin x}=$ ______ (answer to one decimal place).
= 2.5
> **Divide by $x$.** $\dfrac{5+\frac{\cos x}{x}}{2-\frac{\sin x}{x}}$. **The waves die out.** A bounded number divided by $x$ goes to 0. **Limit.** $\tfrac{5}{2}=\mathbf{2.5}$. L'Hôpital's rule does not help here: the quotient of the derivatives keeps swinging and has no limit.

@w3-repair-3-2
Which of the following functions is/are differentiable at $x=0$?
(A) $\sin|x|$
(B) $|x|-x^{2}$
(C) $\cos|x|$
(D) $|x|^{3}$
= CD
> **Slope from the right and from the left.** (C) is $\cos x$ on both sides, because the cosine is even: 0 and 0. (A) is $\sin x$ and $-\sin x$: slopes 1 and $-1$. (D) is $x^3$ and $-x^3$: 0 and 0. (B) has the slopes 1 and $-1$. **Equal slopes** mean differentiable. The sign $|\cdot|$ alone does not decide it. Answer **(C), (D)**.

@w3-repair-3-3
Let $f(x)=x\,e^{-x/2}$ for $x\in\mathbb{R}$. Which ONE of the following is correct?
(A) $f$ has no global maximum, since $x$ grows without end
(B) $f$ has a global maximum at $x=2$ and no global minimum
(C) $f$ has a global maximum at $x=2$ and a global minimum at $x=0$
(D) $f$ has a global maximum at $x=1$ and no global minimum
= B
> **Derivative.** $f'(x)=\left(1-\tfrac x2\right)e^{-x/2}$, and the exponential part is always positive. **Sign.** $+$ for $x<2$ and $-$ for $x>2$. **One sign change** on the whole line: the maximum at $2$ is global. **Minimum.** For $x\to-\infty$ the function falls without end, so there is none. Answer **(B)**.

@w3-repair-3-4
Which of the following statements is/are correct?
(A) Every convex function is differentiable
(B) $f(x)=x^{4}-4x^{3}$ has a local extreme value at $x=0$
(C) $f(x)=x^{4}$ is strictly convex, although $f''(0)=0$
(D) $f(x)=e^{-x}$ is strictly convex and has no minimum
= CD
> **$x^4$.** Its slope $4x^3$ grows strictly, so it is strictly convex: (C) is true. $f''>0$ is enough, but not needed. **$e^{-x}$.** $f''=e^{-x}>0$, and it falls towards 0 without reaching it: (D) is true. **$|x|$** is convex with a corner: (A) is false. **$x^4-4x^3$.** $f'=4x^2(x-3)$ does not change its sign at 0: (B) is false. Answer **(C), (D)**.

@w3-repair-3-5
$\displaystyle\lim_{x\to0}\frac{1-\cos 6x}{x^{2}}=$ ______ .
= 18
> **Known limit.** $\tfrac{1-\cos t}{t^2}\to\tfrac12$. **Put $t=6x$.** $\tfrac{1-\cos 6x}{x^2}=36\cdot\tfrac{1-\cos t}{t^2}$, because $t^2=36x^2$. **Limit.** $36\cdot\tfrac12=\mathbf{18}$. The factor comes in **squared**.

@w3-repair-4-0
$T(1)=1$ and $T(n)=T(n/2)+1$ for $n=2,4,8,\dots$ What is $T(n)$?
(A) $\Theta(n^2)$
(B) $\Theta(n)$
(C) $\Theta(\lg n)$
(D) $\Theta(n\lg n)$
= C
> **Unroll.** $1+1+\dots+1$, one for each halving. **How many?** $\lg n$ halvings lead from $n$ to 1. **So** $T(n)=\Theta(\lg n)$. This is binary search: constant work in each step. With the work $n$ in the first step the sum would be $\Theta(n)$. Answer **(C)**.

@w3-repair-4-1
Every node of a tree has 2 children, and the only goal is the **last** node (rightmost) of depth 3. Iterative deepening runs with the limits $0,1,2,3$ and tests a node when it is removed. The total number of removals up to and including the goal is ______ .
= 26
> **Rounds.** Down to the limit $\ell$ the tree has 1, 3, 7, 15 nodes for $\ell=0,1,2,3$. **The goal is last,** so the last round removes all its nodes too. **Add.** $1+3+7+15=\mathbf{26}$.

@w3-repair-4-2
The branching factor is $b\ge2$ and the shallowest goal has the depth $d$. Which of the following statements about **iterative deepening** is/are correct?
(A) It visits the nodes near the root several times
(B) It can fail to find a goal of depth $d$ in a tree of infinite depth
(C) With equal step costs its first goal has the smallest depth
(D) It uses about as much space as breadth-first search
= AC
> **Starting again** visits the upper levels in every round: (A). **The limit** stops each round, so an endless branch cannot trap it: (B) is false. **Space** is that of depth-first search, $b\cdot d$, not $b^d$: (D) is false. **Level by level,** so the first goal is a shallowest one: (C). Answer **(A), (C)**.

@w3-repair-4-3
What is printed?
```python
a = [[0] * 2 for i in range(3)]
a[1][0] = 5
a[2] = [7, 7]
print(a)
```
(A) `[[0, 0], [5, 0], [7, 7]]`
(B) `[[5, 0], [5, 0], [5, 0]]`
(C) `[[5, 0], [5, 0], [7, 7]]`
(D) `[[7, 7], [7, 7], [7, 7]]`
= A
> **Three inner lists.** The comprehension runs `[0] * 2` three times and makes a new list each time. **Change one.** `a[1][0] = 5` is seen only in place 1. **Rebind.** `a[2] = [7, 7]` puts a new list into place 2. With `* 3` the first two places would both show the 5. Answer **(A)**.

@w3-repair-5-0
What is the logical **negation** of “If the server is down, then the page shows an error”?
(A) If the server is down, then the page does not show an error.
(B) If the server is not down, then the page does not show an error.
(C) The server is not down, and the page shows an error.
(D) The server is down, and the page does not show an error.
= D
> **When is it false?** Only when the first part is true and the second is false. **So** $\neg(p\to q)\equiv p\wedge\neg q$. The negation is an **and**, not another “if”. (A) and (B) are again “if” sentences; (A) can even be true together with the original, when the first part is false. Answer **(D)**.

@w3-repair-5-1
What is the logical **negation** of “Some shop sells every kind of tea.”?
(A) No shop sells any kind of tea.
(B) Every shop sells some kind of tea.
(C) Some shop does not sell every kind of tea.
(D) For every shop there is a kind of tea that it does not sell.
= D
> **Symbols.** $\exists s\,\forall k\,T(s,k)$. **Negate step by step.** $\forall s\,\exists k\,\neg T(s,k)$: each shop lacks at least one kind. (A) is too strong. (C) speaks of one shop only, and another shop could still sell all kinds. (B) does not say that anything is missing. Answer **(D)**.

@w3-repair-5-2
Which of the following formulas is/are logically equivalent to $\neg(p\to q)$?
(A) $\neg p\to\neg q$
(B) $\neg(\neg p\vee q)$
(C) $p\to\neg q$
(D) $p\wedge\neg q$
= BD
> **The one true row** of $\neg(p\to q)$ is $p$ true, $q$ false. (D) says exactly this, and (B) is the same after De Morgan's rule. (C) is also true when $p$ is false. (A) is the inverse of $p\to q$, not its negation. Answer **(B), (D)**.

@w3-repair-6-0
$Q$ is a $4\times3$ matrix with orthonormal columns. Which ONE of the following is correct?
(A) $Q^{-1}=Q^T$
(B) $Q^TQ=I_3$, and $QQ^T$ is a projection matrix of rank 3
(C) $Q^TQ=I_3$ and $QQ^T=I_4$
(D) $QQ^T=I_4$, and $Q^TQ$ is a projection matrix of rank 3
= B
> **Dot products of the columns.** $Q^TQ=I_3$. **The other order** is $4\times4$ with rank 3, so it cannot be $I_4$. **What is it?** $(QQ^T)^2=Q(Q^TQ)Q^T=QQ^T$: the projection onto the space of the columns. $Q$ is not square, so it has no inverse. Answer **(B)**.

@w3-repair-6-1
$q_1=(0,0.6,0.8)^T$ and $q_2=(1,0,0)^T$ are orthonormal, and $b=(2,6,4)^T$. The entry number 2 of the projection of $b$ onto the plane of $q_1$ and $q_2$ is ______ (rounded off to two decimal places).
= 4.08(4.075to4.085)
> **Two dot products.** $q_1^Tb=6.8$ and $q_2^Tb=2$. **Add the parts.** $p=6.8\,q_1+2\,q_2=(2,4.08,5.44)^T$. **Entry 2:** $\mathbf{4.08}$. Each basis vector works alone, because the two are perpendicular and have the length 1.

@w3-repair-6-2
$A$ is a $3\times5$ matrix of rank 3. How many solutions can $Ax=b$ have, for the different $b\in\mathbb{R}^{3}$?
(A) None or infinitely many, depending on $b$
(B) Exactly one for every $b$
(C) Infinitely many for every $b$
(D) None or exactly one, depending on $b$
= C
> **Rows.** The rank is 3, the number of rows: every $b$ is reached. **Columns.** There are 5 columns but the rank is 3, so $5-3=2$ unknowns are free. **Together:** infinitely many solutions for every $b$. Answer **(C)**.

@w3-repair-6-3
Four fair dice are thrown. The probability that **at least two** of them show the same number is ______ (rounded off to two decimal places).
= 0.72(0.715to0.725)
> **All different.** $\tfrac66\cdot\tfrac56\cdot\tfrac46\cdot\tfrac36=\tfrac{5}{18}$. **Subtract from 1.** $1-\tfrac{5}{18}=\tfrac{13}{18}\approx\mathbf{0.72}$. Counting the cases with exactly two, exactly three and so on would take much longer.

@w3-repair-6-4
The number of three-digit **odd** numbers with three different digits is ______ .
= 320
> **Last digit** 1, 3, 5, 7 or 9: 5 choices. **First digit:** not 0 and not the last digit: 8 choices. **Middle digit:** 8 choices are left. **Multiply.** $5\cdot8\cdot8=\mathbf{320}$. No separate case is needed, because 0 is not odd.

@w3-repair-6-5
A fair die has 8 equally likely sides. The entropy of one throw, in bits, is ______ .
= 3
> **Equal chances.** $H=-\sum p\lg p=-8\cdot\tfrac1{8}\lg\tfrac1{8}=\lg8$. **Power of two.** $8=2^{3}$. **Answer.** **3** bits: 3 yes-no questions, each of which halves what is left.

@spaced-2-0
The model $y=wx$ is fitted by least squares to the points $(1,1)$ and $(3,6)$. The best slope is $w=$ ______ (answer to one decimal place).
= 1.9
> **Two sums.** $\sum xy=19$ and $\sum x^2=10$. **Divide.** $w=\mathbf{1.9}$.

@spaced-2-1
What is certain after **one** pass of selection sort that swaps the smallest key to the front on any list?
(A) Nothing is certain
(B) The largest key stands at the end
(C) The first two keys are in order among themselves, and nothing else is certain
(D) The smallest key stands at the front
= D
> **Bubble sort** pushes the larger of two neighbours to the right, so the largest key rides to the end. **Selection sort** looks for the smallest key and swaps it to the front. **Insertion sort** is the one that orders the first two keys. Answer **(D)**.

@spaced-2-2
4-fold cross-validation is run on 80 training samples. Each split trains the model on ______ samples.
= 60
> **One part** has $80/4=20$ samples. **The others train:** $80-20=\mathbf{60}$.

@spaced-2-3
Let $A=\begin{bmatrix}7&0&0\\0&4&0\\0&0&6\end{bmatrix}$. The smallest value of $x^TAx$ over all unit vectors $x\in\mathbb{R}^3$ is ______ .
= 4
> **A weighted mean.** The weights $x_1^2,x_2^2,x_3^2$ add up to 1, so $x^TAx$ is a weighted mean of 7, 4 and 6. **Smallest.** Put all the weight on $\mathbf{4}$: the smallest eigenvalue.

@spaced-2-4
$S$ is **empty** and $R$ has 5 tuples. What does $\{t\mid t\in R\wedge\exists s\in S\,(s[A]=t[A])\}$ return?
(A) Every tuple of $R$
(B) The query is not allowed
(C) No tuple
(D) Only the tuples of $R$ that contain NULL
= C
> **For all:** a tuple fails only through a counterexample in $S$, and an empty $S$ has none, so every tuple stays. **There is:** a tuple needs a witness in $S$, and an empty $S$ has none, so no tuple stays. Here the sign is $\exists$. Answer **(C)**.

@spaced-2-5
The number of **non-negative** integer solutions of $x_1+x_2+x_3+x_4=4$ is ______ .
= 35
> **Places.** 4 stars and 3 bars stand in 7 places. **Choose the bars.** $\binom{7}{3}=\mathbf{35}$.

@spaced-2-6
Let $f(x)=\dfrac{1}{1+e^{-x}}$. The value of $f(0)-f'(0)$ is ______ .
= 0.25
> **Height.** $f(0)=\tfrac12$. **Slope.** $f'(0)=\tfrac12\cdot\tfrac12=\tfrac14$. **Together.** $0.5-0.25=\mathbf{0.25}$.

@spaced-2-7
The absolute **maximum** value of $f(x)=x^2-6x$ on $[1,4]$ is ______ .
= -5
> **Candidates.** $f(1)=-5$, $f(3)=-9$, $f(4)=-8$. **Largest.** $\mathbf{-5}$. The flat point $x=3$ is the minimum, so the maximum is at an end.

@spaced-2-8
The largest number of three-way comparisons that binary search makes in a sorted array of 60 keys is ______ .
= 6
> **Chain.** $60\to30\to15\to7\to3\to1$. **Length.** $\mathbf{6}$, one comparison for each number.

@spaced-2-9
$f'(x)=(x+1)(x-3)^{2}$. Where does $f$ have a local extreme value?
(A) Only at $x=-1$, a local minimum
(B) At $x=-1$ and at $x=3$
(C) Only at $x=-1$, a local maximum
(D) Only at $x=3$
= A
> **The square** $(x-3)^{2}$ never changes its sign: nothing at $3$. **The single factor** $(x+1)$ goes from $-$ to $+$ at $-1$: a local minimum. Answer **(A)**.

@spaced-2-10
$X$ is a $5\times5$ matrix of rank 2. The number of zero eigenvalues of $X^TX$, counted with multiplicity, is ______ .
= 3
> **Size.** $X^TX$ is $5\times5$. **Rank.** The same as that of $X$: 2. **Zero eigenvalues.** $5-2=\mathbf{3}$, because $X^TX$ is symmetric.

@spaced-2-11
The number of swaps of neighbours that insertion sort makes on $[5, 1, 2, 3, 4]$ is ______ .
= 4
> **Swaps = inversions.** Only the pairs with the 5 are in the wrong order. **Count.** $\mathbf{4}$.

@spaced-2-12
When may alpha-beta pruning stop reading the children of a **MIN** node?
(A) As soon as one leaf was read
(B) As soon as its value is $\le\alpha$
(C) Never, only the root prunes
(D) As soon as its value is $\ge\beta$
= B
> **A MAX node** can only grow. Once it reaches $\beta$, the MIN node above will not choose it. **A MIN node** can only shrink. Once it falls to $\alpha$, the MAX node above will not choose it. Answer **(B)**.

@spaced-2-13
The trace of $I_{11}-\tfrac1{11}\mathbf{1}\mathbf{1}^T$ is ______ .
= 10
> **Diagonal.** Each entry is $1-\tfrac1{11}$. **Add.** $11\left(1-\tfrac1{11}\right)=\mathbf{10}$.

@spaced-2-14
How does SQL read the condition `r OR p AND q`?
(A) From left to right, whatever the words are
(B) `r OR (p AND q)`
(C) `(r OR p) AND q`
(D) It is an error without brackets
= B
> **AND binds before OR,** as multiplication comes before addition. **So** `r OR p AND q` means `r OR (p AND q)`. For the other meaning you must write the brackets. Answer **(B)**.

@spaced-2-15
The number of **non-empty** subsets of $\{1,2,\dots,8\}$ with an **odd** product is ______ .
= 15
> **Only odd numbers:** 4 of them. **Choices.** $2^{4}=16$, without the empty set $\mathbf{15}$.

@spaced-3-0
The projection of $b=(5,5)$ onto the line through $a=(1,2)$ is $p=(p_1,p_2)$. Then $p_2=$ ______ .
= 6
> **Dot products.** $a^Tb=15$, $a^Ta=5$. **Number in front.** $3$. **Times $a$.** $p=(3,6)$, so $p_2=\mathbf{6}$.

@spaced-3-1
A disease affects 1% of the people. A test is positive for 80% of the sick and for 5% of the healthy. A person tests positive. The probability that the person is sick is ______ (a number between 0 and 1, rounded off to two decimal places).
= 0.14(0.135to0.145)
> **10 000 people.** Sick and positive: 80. Healthy and positive: 495. **Divide.** $\tfrac{80}{80+495}\approx\mathbf{0.14}$. The answer is a part of 1, not a percentage.

@spaced-3-2
$R(student,course,teacher,grade)$ has the only key $\{student,course\}$, and $course\to teacher$ also holds. Which normal form does $R$ fail first?
(A) 3NF, but it is in 2NF
(B) BCNF, but it is in 3NF
(C) None: it is in BCNF
(D) 2NF, because of a partial dependency
= D
> **Part of the key.** $course$ alone decides $teacher$, and $teacher$ is in no key. **So** a non-key attribute depends on a part of the key: $R$ is not in 2NF, and so it cannot be in 3NF or BCNF either. Answer **(D)**.

@spaced-3-3
An A* frontier holds $X$ ($g=5$, $h=5$), $Y$ ($g=2$, $h=7$) and $Z$ ($g=8$, $h=3$). Which node is removed first?
(A) $Y$
(B) $X$
(C) $Z$
(D) The node with the smallest $h$, whatever $g$ is
= A
> **Sums.** $f(X)=10$, $f(Y)=9$, $f(Z)=11$. **Smallest first.** $Y$. Only greedy search looks at $h$ alone. Answer **(A)**.

@spaced-3-4
A variable takes its values with the probabilities $\tfrac14,\tfrac14,\tfrac14,\tfrac18,\tfrac18$. Its entropy in bits is ______ .
= 2.25
> **Bits for each value.** $2,\ 2,\ 2,\ 3,\ 3$. **Weighted sum.** $\tfrac14\cdot2+\tfrac14\cdot2+\tfrac14\cdot2+\tfrac18\cdot3+\tfrac18\cdot3=\mathbf{2.25}$.

@spaced-3-5
$f(x)=x^{2}$ for $x\le2$ and $f(x)=ax+b$ for $x>2$. If $f$ is differentiable at $x=2$, then $b=$ ______ .
= -4
> **Equal slopes.** $a=2\cdot2^{1}=4$. **Equal values.** $4\cdot2+b=4$. **So** $b=\mathbf{-4}$.

@spaced-3-6
A fair die with 4 sides is thrown 3 times. The probability of at least one 1 is ______ (rounded off to two decimal places).
= 0.58(0.575to0.585)
> **No 1.** $\left(\tfrac{3}{4}\right)^{3}=\tfrac{27}{64}$. **Subtract.** $1-\tfrac{27}{64}=\tfrac{37}{64}\approx\mathbf{0.58}$.

@spaced-3-7
$X$ is a random variable with a positive variance and $Y=2X-7$. What is the correlation of $X$ and $Y$?
(A) $-1$
(B) $2$
(C) $1$
(D) It depends on the variance of $X$
= C
> **Covariance.** $2\,\mathrm{Var}(X)$. **Standard deviations.** $\sigma_Y=2\,\sigma_X$. **Divide.** Only the sign of the slope is left: $1$. The number -7 moves $Y$ and changes nothing. Answer **(C)**.
