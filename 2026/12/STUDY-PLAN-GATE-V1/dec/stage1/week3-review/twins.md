# Twins of the Week 3 review: the same question with other values

One block for each question, named by the question's id in the page (part, section, position). The page shows a twin inside the
wrong-answer card of its original. Format: `@id`, the stem, the options, `= key` (letters, or a number with an optional range),
`> ` the explanation. The kind (check, MCQ, MSQ, NAT) is that of the original. `verify_keys.py` works out every key.

@w3d1-1-4
$book(isbn, title, publisher, city)$ has the key $isbn$, and $publisher\to city$ also holds. Which dependency makes the table fail 3NF?
(a) $isbn\to title$
(b) $publisher\to city$
(c) $isbn\to publisher$
(d) $isbn\to city$
= b
> $publisher$ is not a superkey and $city$ is in no candidate key. The other three start at the key.

@w3d1-1-7
$R(order, item, supplier, city)$ has the dependencies $\{order, item\}\to supplier$ and $supplier\to city$, and no others except those they imply. Which of the following statements is/are correct?
(A) $\{order, item\}$ is a candidate key of $R$
(B) $R$ is in 3NF
(C) $(order, item, supplier)$ and $(supplier, city)$ are both in 3NF
(D) $supplier$ is a candidate key of $R$
= AC
> $\{order, item\}$ gives *supplier* and then *city* (A). $supplier\to city$ starts at a non-key and ends at a column that is in no key, so (B) is false. After the split each dependency starts at a key (C). *supplier* does not give *order* (D).

@w3d1-1-8
$book(bid, title, pub, pcity)$ holds the 6 rows (B1, Sun, Orion, Delhi), (B2, Sea, Orion, Delhi), (B3, Sky, Vega, Pune), (B4, Fog, Lyra, Pune), (B5, Dew, Vega, Pune), (B6, Ice, Crux, Agra). The dependencies are $bid\to title, pub$ and $pub\to pcity$. After the 3NF split into $(bid, title, pub)$ and $(pub, pcity)$, the number of rows in $(pub, pcity)$ is ______.
= 4
> One row for each publisher: Orion, Vega, Lyra, Crux. Two publishers may share a city; they are still two rows.

@w3d1-2-5
For any three sets $A$, $B$, $C$, which of the following statements is/are **always** true?
(A) $(A\cup B)\setminus C=\emptyset$ implies $A\setminus C=\emptyset$
(B) $A\setminus C=\emptyset$ implies $(A\cup B)\setminus C=\emptyset$
(C) $A\setminus(B\cap C)=\emptyset$ implies $A\setminus B=\emptyset$
(D) $A\setminus B=\emptyset$ implies $A\setminus(B\cap C)=\emptyset$
= AC
> (A): $A\subseteq A\cup B\subseteq C$. (C): $A\subseteq B\cap C\subseteq B$. (B) fails when $B$ has an element outside $C$. (D) fails for $A=B=\{1\}$, $C=\emptyset$.

@w3d1-4-3
For $\theta=60^{\circ}$, the turned pair $q_1=(\cos\theta,\sin\theta)$, $q_2=(-\sin\theta,\cos\theta)$ is
(a) $(\tfrac12,\tfrac{\sqrt3}2)$ and $(\tfrac{\sqrt3}2,\tfrac12)$
(b) $(\tfrac{\sqrt3}2,\tfrac12)$ and $(-\tfrac12,\tfrac{\sqrt3}2)$
(c) $(\tfrac12,\tfrac{\sqrt3}2)$ and $(-\tfrac{\sqrt3}2,\tfrac12)$
(d) $(\tfrac12,\tfrac{\sqrt3}2)$ and $(-\tfrac12,\tfrac{\sqrt3}2)$
= c
> $\cos60^{\circ}=\tfrac12$ and $\sin60^{\circ}=\tfrac{\sqrt3}2$. (b) is the pair for $30^{\circ}$; (a) and (d) are not at a right angle.

@w3d1-4-11
$q_1$ and $q_2$ are orthonormal vectors in $\mathbb{R}^{4}$ and $v=c_1q_1+c_2q_2$. Which of the following statements is/are correct?
(A) $c_1=q_1\cdot v$
(B) $q_1$ and $q_2$ can be parallel
(C) If $v=0$, then $c_1=c_2=0$
(D) $c_1=c_2$ for every such $v$
= AC
> Dot with $q_1$: $q_1\cdot v=c_1\cdot1+c_2\cdot0=c_1$ (A). For $v=0$ this gives $c_1=0$, and $q_2$ gives $c_2=0$ (C). Parallel unit vectors have the dot product $\pm1$, not 0. $v=q_1$ has $c_1=1$, $c_2=0$.

@w3d1-4-13
The number of vectors $q_3\in\mathbb{R}^{3}$ for which $\{(1,0,0),\ (0,0.6,0.8),\ q_3\}$ is an orthonormal basis of $\mathbb{R}^{3}$ is ______.
= 2
> $q_3$ is a unit vector on the one line at right angles to both: $(0,-0.8,0.6)$ or $(0,0.8,-0.6)$. A line has two unit vectors.

@w3d1-4-18
Which of the following sets are linearly independent?
(A) $\{(1,1,0),(2,2,0)\}$
(B) $\{(2,1),(1,2)\}$
(C) $\{(0,0),(1,4)\}$
(D) $\{(1,0,0),(1,1,0),(1,1,1)\}$
= BD
> (B): neither is a multiple of the other. (D): the third needs a 1 in the last place, the second a 1 in the middle, so no vector comes from the others. (A): the second is twice the first. (C) holds the zero vector.

@w3d1-4-19
Which statement is correct?
(A) Two vectors with the dot product 0 are always linearly independent
(B) Three mutually orthogonal unit vectors in $\mathbb{R}^{3}$ always form a basis
(C) Three independent vectors in $\mathbb{R}^{3}$ are always orthonormal
(D) Two different unit vectors are always orthogonal
= B
> Orthogonal unit vectors are independent, and three independent vectors in $\mathbb{R}^{3}$ form a basis. (A) fails for the zero vector, (C) for $(1,0,0),(1,1,0),(1,1,1)$, (D) for $(1,0)$ and $(0.6,0.8)$.

@w3d1-4-20
The largest number of nonzero, mutually orthogonal vectors in the plane $x_1+x_2+x_3=0$ of $\mathbb{R}^{3}$ is ______.
= 2
> Nonzero orthogonal vectors are independent, and the plane has dimension 2. The pair $(1,-1,0)$, $(1,1,-2)$ reaches 2.

@w3d2-1-2
The values are 4, 6, 9 and 13. Their deviations from the mean are
(a) $-4,\ -2,\ 1,\ 5$
(b) $-5,\ -3,\ 0,\ 4$
(c) $0,\ 2,\ 5,\ 9$
(d) $4,\ 2,\ -1,\ -5$
= a
> The mean is $32/4=8$, and $-4-2+1+5=0$. (d) has the signs the wrong way round: deviation is value minus mean.

@w3d2-1-3
Four values have the deviations $-5$, $+1$, $+7$ and $d$ from their mean. What is $d$?
(a) $+3$
(b) it cannot be found
(c) $-13$
(d) $-3$
= d
> The deviations add to zero: $-5+1+7+d=0$, so $d=-3$.

@w3d2-1-4
The values of an attribute are 5, 5, 10, 20 and 60. Using the standard deviation with divisor $n$, the z-score of 60 is closest to
(A) 0.67
(B) 1.93
(C) 2.90
(D) 3.00
= B
> Mean $100/5=20$. The squared deviations add to $225+225+100+0+1600=2150$, so $\sigma^{2}=430$ and $\sigma\approx20.74$. $z=40/20.74\approx1.93$.

@w3d2-1-5
For the attribute *marks* the minimum is 20, the maximum 95, the mean 61 and the standard deviation 15. The min-max normalized value of 53 on $[0.0,1.0]$, to two decimal places, is ______.
= 0.44
> $(53-20)/(95-20)=33/75=0.44$. The mean and the standard deviation are not used.

@w3d2-1-6
Meera scores 66 in Biology (class mean 58, standard deviation 5) and 81 in Chemistry (class mean 63, standard deviation 12). Which statement is correct?
(A) Both are equally far above their means
(B) Chemistry is further above its mean in standard deviations
(C) Biology is further above its mean in standard deviations
(D) The marks cannot be compared without the maxima
= C
> Biology $z=8/5=1.6$; Chemistry $z=18/12=1.5$. The larger raw gap is not the larger z-score.

@w3d2-1-7
An attribute has the mean 30 and the standard deviation 4. Which of the following statements is/are correct?
(A) The value 38 has the z-score $+2$
(B) The value 28 has the z-score $-0.5$
(C) If every value is doubled, every z-score is doubled
(D) The z-scores of all the values add to 30
= AB
> $(38-30)/4=2$ and $(28-30)/4=-0.5$. Doubling doubles the deviation and the standard deviation, so the ratio stays. The z-scores add to 0.

@w3d2-2-2
With $Student(sid, dept)$, $Takes(sid, cid)$ and $Course(cid, dept)$, which expression gives the ids of the students who take a course of their own department?
(A) $\Pi_{sid}(Student\bowtie Takes)$
(B) $\Pi_{sid}(Student\bowtie Takes\bowtie Course)$
(C) $\Pi_{sid}(Takes\bowtie Course)$
(D) $\Pi_{sid}(Student\times Course)$
= B
> $Student\bowtie Takes$ has $(sid, dept, cid)$. The join with $Course(cid, dept)$ tests **both** shared names, so the student's department must be the department of the course.

@w3d2-2-3
With $Student(sid, name, city)$ and $Takes(sid, course)$, which expressions give the names of the students who live in Goa and take ML?
(A) $\Pi_{name}(\sigma_{city=\text{“Goa”}\wedge course=\text{“ML”}}(Student\bowtie Takes))$
(B) $\Pi_{name}(\sigma_{city=\text{“Goa”}\vee course=\text{“ML”}}(Student\bowtie Takes))$
(C) $\Pi_{name}(\sigma_{city=\text{“Goa”}}(Student)\bowtie\sigma_{course=\text{“ML”}}(Takes))$
(D) $\sigma_{course=\text{“ML”}}(\Pi_{name}(Student\bowtie Takes))$
= AC
> (A) selects both conditions after the join, (C) each on its own table before it: the same rows. (B) means "or". (D) tests *course* after the projection removed it.

@w3d2-2-4
**employee**

| person | city |
| --- | --- |
| Eli | Goa |
| Fay | Pune |
| Gus | Goa |
| Hal | Agra |
| Ivy | Goa |

**works**

| person | company | salary |
| --- | --- | --- |
| Eli | ABC | 7000 |
| Fay | ABC | 14000 |
| Gus | XYZ | 16000 |
| Hal | ABC | 11000 |
| Ivy | ABC | 18000 |

The number of tuples in $\Pi_{person,\,city}(employee\bowtie\sigma_{company=\text{“ABC”}\wedge salary>10000}(works))$ is ______.
= 3
> The select keeps Fay, Hal and Ivy. Eli earns 7000 and Gus works for XYZ.

@w3d2-2-5
With $results(student, dept, marks)$, what does $\Pi_{dept}(\sigma_{marks<40}(results))$ compute?
(A) The students who have less than 40 marks
(B) The departments in which every student has less than 40 marks
(C) The number of students who have less than 40 marks
(D) The departments that have at least one student with less than 40 marks
= D
> One row with $marks<40$ is enough to keep its department. "Every" needs a difference or a division.

@w3d2-2-6
$Film(fid, title, did)$ holds (F1, Dawn, D1), (F2, Rain, D3), (F3, Echo, D2), (F4, Moss, D3), (F5, Tide, D1), (F6, Leaf, D4). $Director(did, name, country)$ holds (D1, Nair, India), (D2, Lee, Korea), (D3, Sen, India), (D4, Roy, India). The number of tuples in $\Pi_{name}(Film\bowtie\sigma_{country=\text{“India”}}(Director))$ is ______.
= 3
> The join keeps F1, F2, F4, F5 and F6. Their directors are Nair, Sen, Sen, Nair, Roy: three different names.

@w3d2-2-7
With $Patient(pid, pname, city)$, $Visit(pid, did, day)$ and $Doctor(did, dname, dept)$, what does $\Pi_{dept}(\sigma_{pname=\text{“Asha”}}(Patient)\bowtie Visit\bowtie Doctor)$ compute?
(A) The departments of the doctors whom Asha visited
(B) The departments of all doctors, if Asha exists
(C) The doctors whom Asha visited
(D) The patients who visited the same departments as Asha
= A
> Inside out: Asha's row, then her visits, then the doctors of those visits; keep only *dept*.

@w3d2-2-8
$r(A,B)$ has 6 tuples and $s(C)$ has 7 tuples. The number of tuples in $r\bowtie s$ is ______.
= 42
> No shared attribute name, so the natural join is the Cartesian product: $6\times7=42$.

@w3d2-3-2
$f(x)=x^{2}$ for $x<3$ and $f(x)=5x-6$ for $x\ge3$. What is $f'_{-}(3)$?
(a) 5
(b) 6
(c) 9
(d) it does not exist
= b
> The values meet ($9=9$), so the left-hand derivative is the slope of $x^{2}$ at 3: $2\cdot3=6$. The right one is 5.

@w3d2-3-3
$f(x)=x^{2}$ for $x<2$ and $f(x)=4x-4$ for $x\ge2$. Is $f$ differentiable at 2?
(a) no, the values of the pieces do not meet
(b) no, the slopes of the pieces differ
(c) yes, the values meet and the slopes are equal
(d) yes, because each piece is a polynomial
= c
> Values $4=4$; slopes $2\cdot2=4$ and $4$. Being a polynomial on each side is not enough: both rules must hold at the seam.

@w3d2-3-4
Let $f(x)=5$ for $x\le1$, $f(x)=ax+b$ for $1<x<4$, and $f(x)=-1$ for $x\ge4$. If $f$ is continuous at every $x$, then $b=$ ______.
= 7
> $a+b=5$ and $4a+b=-1$, so $3a=-6$, $a=-2$ and $b=7$.

@w3d2-3-5
Let $g(x)=x^{3}-2x+4$ for $x<0$ and $g(x)=kx+4$ for $x\ge0$. For which value of $k$ is $g$ differentiable at $x=0$?
(A) $-2$
(B) 2
(C) 4
(D) no value of $k$
= A
> The values meet at 4 for every $k$. Slopes at 0: $3x^{2}-2\to-2$ and $k$, so $k=-2$.

@w3d2-3-6
Let $h(x)=ax^{2}-2$ for $x\le1$ and $h(x)=bx-5$ for $x>1$. If $h$ is differentiable at 1, then $b=$ ______.
= 6
> Value: $a-2=b-5$. Slope: $2a=b$. So $a-2=2a-5$, $a=3$ and $b=6$.

@w3d2-3-7
Let $k(x)=-4x$ for $x<-1$, $k(x)=ax^{2}+c$ for $x\in[-1,1]$, and $k(x)=4x$ for $x>1$. Which values make $k$ continuous and differentiable?
(A) $a=1,\ c=3$
(B) $a=4,\ c=0$
(C) $a=2,\ c=2$
(D) $a=0,\ c=4$
= C
> At 1: slope $2a=4$, value $a+c=4$, so $a=2$, $c=2$. The seam at $-1$ gives the same equations.

@w3d2-4-2
The largest number of comparisons that binary search makes on a sorted array of 500 entries is
(A) 8
(B) 9
(C) 250
(D) 10
= B
> $\lfloor\lg500\rfloor+1=8+1=9$, because $2^{8}=256\le500<512$.

@w3d2-4-3
Binary search with $mid=\lfloor(low+high)/2\rfloor$ runs on `[3, 8, 11, 15, 21, 27, 33, 40, 52]` (indices 0 to 8) for the target 40. The number of entries compared with 40 is ______.
= 3
> mid 4 (21), low 5; mid 6 (33), low 7; mid 7 (40) found.

@w3d2-4-4
$T(n)=2T(n/2)+n$ with $T(1)=0$, for $n$ a power of 2. Then $T(n)$ equals
(A) $n-1$
(B) $2n$
(C) $\lg n$
(D) $n\lg n$
= D
> $T(2)=2$, $T(4)=8$, $T(8)=24$: each of the $\lg n$ levels adds $n$.

@w3d2-4-5
For $C(m)=C(\lfloor m/3\rfloor)+1$ with $C(0)=0$, the smallest $m$ with $C(m)=5$ is ______.
= 81
> One third is left after each step, so $C(m)=\lfloor\log_3m\rfloor+1$. It is 5 first at $m=3^{4}=81$.

@w3d3-1-2
In $book(\underline{bid}, pid)$, the column $pid$ is a foreign key that references $publisher(\underline{pid}, city)$. Which operations can violate the constraint, so that the system must check the other relation?
(A) Inserting a row into $publisher$
(B) Changing the $pid$ value of a row of $publisher$
(C) Deleting a row from $book$
(D) Deleting a row from $publisher$
= BD
> (B) is a delete plus an insert in $publisher$, and the delete can leave a book without its publisher; so can (D). (A) adds a target and (C) removes an arrow: both are safe.

@w3d3-1-3
$Team(tid)$ holds T1, T2, T3, and $Player(pid, tid)$ holds (P1, T1), (P2, T1), (P3, T3), with $Player.tid$ referencing $Team$ and no cascade. Each of these operations is tried on its own: insert (P4, T2) into $Player$; insert (P5, T7) into $Player$; insert (P6, T9) into $Player$; delete T2 from $Team$; delete T3 from $Team$. The number of operations that are rejected is ______.
= 3
> T7 and T9 do not exist: two rejected. T2 has no player: allowed. T3 is used by P3: rejected.

@w3d3-1-4
$Part(pid, whole)$ holds (1, 1), (2, 1), (3, 2), (4, 2), (5, 3), where $whole$ references $pid$ of the same relation (no cascade). Which single deletion can be done without violating the constraint?
(A) the row of 1
(B) the row of 2
(C) the row of 3
(D) the row of 5
= D
> 1 is used by 1 and 2, 2 by 3 and 4, 3 by 5. No row has $whole=5$.

@w3d3-1-5
The table $T(A, C)$ has the primary key $A$, and $C$ is a foreign key that references $A$ with **on delete cascade**. The rows are (1, 1), (2, 1), (3, 1), (4, 2), (5, 6), (6, 6), (7, 4). When the row (1, 1) is deleted, the number of **other** rows that are deleted as a result is ______.
= 4
> $C=1$: rows 2 and 3 go. $C=2$: row 4 goes. $C=4$: row 7 goes. Rows 5 and 6 point at 6, which stays.

@w3d3-2-2
**Owns** (the dividend)

| person | tool |
| --- | --- |
| Dev | saw |
| Dev | drill |
| Esha | drill |
| Esha | tape |
| Farid | saw |
| Farid | drill |
| Farid | tape |

**Needed** (the divisor)

| tool |
| --- |
| drill |
| tape |

Which persons are in $Owns\div Needed$?
(a) Esha and Farid
(b) Farid only
(c) Dev, Esha and Farid
(d) Dev only
= a
> Esha has both; Farid has both and one more; Dev has no tape.

@w3d3-2-3
**Has** holds (Lia, SQL), (Mia, SQL), (Mia, R), (Noa, R), (Noa, SQL), (Noa, Go) and **Need** holds SQL and R. What is $(\Pi_{name}(Has)\times Need)-Has$?
(a) {(Lia, SQL)}
(b) {(Noa, Go)}
(c) {(Lia, R)}
(d) {(Mia, R)}
= c
> The needed pairs are Lia, Mia, Noa each with SQL and R. Only (Lia, R) is missing from *Has*. So the quotient is {Mia, Noa}.

@w3d3-2-4
$Shop(sname, zone)$ holds (K1, North), (K2, South), (K3, North), (K4, North). $Buys(cust, sname)$ holds (Ira, K1), (Ira, K3), (Ira, K4), (Jai, K1), (Jai, K3), (Kim, K1), (Kim, K2), (Kim, K3), (Lal, K2). The number of tuples in $Buys\div\Pi_{sname}(\sigma_{zone=\text{“North”}}(Shop))$ is ______.
= 1
> Checklist {K1, K3, K4}: only Ira has all three. Jai and Kim have no K4.

@w3d3-2-5
$Speaks(person, lang)$ holds (Ann, ta), (Ann, hi), (Bob, hi), (Cat, hi), (Cat, en), (Cat, ta), (Dan, en) and $Lang(lang, group)$ holds (ta, A), (hi, A), (en, B). What is $Speaks\div\pi_{lang}(\sigma_{group=\text{“A”}}(Lang))$?
(A) {Ann}
(B) {Cat}
(C) {Ann, Cat}
(D) {Ann, Bob, Cat}
= C
> Checklist {ta, hi}. Ann ✓✓, Bob has no ta, Cat ✓✓ (en is extra), Dan has neither.

@w3d3-2-6
$r(emp, skill)$ holds (A, x), (B, y), (B, z), (C, x), (C, y), (C, z), (D, z), and $s(skill)$ holds x, y, z. In the formula $r\div s=c-\Pi_{emp}((c\times s)-r)$ with $c=\Pi_{emp}(r)$, the number of tuples in $(c\times s)-r$ is ______.
= 5
> $c\times s$ has $4\times3=12$ pairs, and all 7 tuples of $r$ are among them: $12-7=5$. The quotient is {C}.

@w3d3-2-7
$Visited(person, city)$ holds (Om, C1), (Om, C2), (Om, C3), (Pia, C1), (Pia, C3), (Raj, C2), (Raj, C3), (Sue, C3), (Sue, C1), (Sue, C4). $City(city, state)$ holds (C1, KL), (C2, TN), (C3, KL), (C4, TN). The number of tuples in $Visited\div\pi_{city}(\sigma_{state=\text{“KL”}}(City))$ is ______.
= 3
> Checklist {C1, C3}: Om, Pia and Sue have both. Raj has no C1.

@w3d3-2-8
A row is removed from the divisor $s$ of $r\div s$, and $s$ is still not empty. What can happen to the quotient?
(A) It stays the same or it gains tuples
(B) It always becomes empty
(C) It stays the same or it loses tuples
(D) It always stays the same
= A
> The checklist is shorter, so every old winner still has a full row of ticks, and a candidate that missed only the removed value now has one too.

@w3d3-2-9
For relations $r(R)$ and $s(S)$ with $S\subseteq R$, which of the following statements is/are correct?
(A) If $s\subseteq s'$, then $r\div s'\subseteq r\div s$
(B) Removing a tuple from $r$ can add a tuple to $r\div s$
(C) $(r\div s)\times s\subseteq r$
(D) Every tuple of $\Pi_{R-S}(r)$ is in $r\div s$
= AC
> (A): a longer checklist only removes candidates. (C): each tuple of the quotient has a pair in $r$ with every tuple of $s$. (B): fewer pairs mean fewer ticks. (D) forgets the test.

@w3d3-2-10
$Reads(person, book)$ holds (Ada, B1), (Ada, B2), (Bo, B2), (Bo, B3), (Cy, B1), (Cy, B2), (Cy, B3), (Di, B3). $Book(book, kind)$ holds (B1, poem), (B2, novel), (B3, novel). After the row (B4, poem) is added to $Book$ and no one has read B4, the number of tuples in $Reads\div\pi_{book}(\sigma_{kind=\text{“poem”}}(Book))$ is ______.
= 0
> The new row is a poem, so the checklist is {B1, B4}. No one has B4: the quotient is empty.

@w3d3-3-2
$u$ and $v$ are differentiable at 1 with $u(1)=4$, $u'(1)=2$, $v(1)=-3$ and $v'(1)=5$. The derivative of $uv$ at $x=1$ is ______.
= 14
> $u'v+uv'=2(-3)+4\cdot5=-6+20=14$.

@w3d3-3-3
| $x$ | $f(x)$ | $g(x)$ | $f'(x)$ | $g'(x)$ |
| --- | --- | --- | --- | --- |
| 0 | 5 | 2 | 3 | 4 |
| 2 | 1 | 0 | −7 | 6 |

The derivative of $f(g(x))$ at $x=0$ is ______.
= -28
> $f'(g(0))\,g'(0)=f'(2)\cdot4=-7\cdot4=-28$. The slope of $f$ is read at $g(0)=2$, not at 0.

@w3d3-3-4
$p$ and $q$ are differentiable at 1, and $q(1)=2$. Which of the following are **always** differentiable at 1?
(A) $p/q$
(B) $|p|$
(C) $|q|$
(D) $p\circ q$
= AC
> (A): the bottom is not 0 at 1. (C): $q$ is positive near 1, so $|q|=q$ there. (B) fails for $p=x-1$. (D) needs $p$ smooth at $q(1)=2$, which is not given.

@w3d3-3-5
Let $a(x)=|x-3|$ and $b(x)=2x+1$, and $c=1$. Which of the following is differentiable at $x=1$?
(A) $a\circ b+b\circ a$
(B) $b\circ a$
(C) $a\circ b$
(D) none of the three
= B
> $a\circ b=|2x-2|$ has a corner at 1. $b\circ a=2|x-3|+1=7-2x$ near 1: smooth. The sum keeps the corner.

@w3d3-4-2
Which of the following subsets of $\mathbb{R}^{3}$ are subspaces?
(A) $\{x\mid x_1=x_2=0\}$
(B) $\{x\mid x_1\ge0\}$
(C) $\{x\mid x_1+x_2+x_3=2\}$
(D) $\{x\mid 3x_1-x_3=0\}$
= AD
> (A) is the $x_3$ axis, a line through 0; (D) is a plane through 0. (B) holds $(1,0,0)$ but not $-1$ times it. (C) misses 0.

@w3d3-4-3
The ball $x_1^{2}+(x_2-3)^{2}+(x_3-1)^{2}\le100$ is cut by the plane $x_2=-3$. The radius of the disk of intersection is ______.
= 8
> The centre $(0,3,1)$ is at distance $d=6$ from the plane; $\rho=\sqrt{100-36}=8$.

@w3d3-4-4
Let $K=\{x\in\mathbb{R}^{3}\mid x^{T}x\le49\}$. The area of $K\cap\{x\mid x_1=2x_3\}$ is
(A) $7\pi$
(B) $14\pi$
(C) $49\pi^{2}$
(D) $49\pi$
= D
> $x_1-2x_3=0$ is a plane through 0, so the disk has the full radius 7: area $49\pi$.

@w3d3-4-5
Let $K=\{x\in\mathbb{R}^{3}\mid x^{T}x\le6.25\}$ and let $V$ be the span of $(3,0,4)$. The length of $K\cap V$ is ______.
= 5
> The radius is $\sqrt{6.25}=2.5$, and a line through the centre cuts out a diameter: $2\cdot2.5=5$.

@w3d4-1-2
$Pupil(pid, house)$ holds (U1, Red), (U2, Blue), (U3, Red), (U4, Green). $Plays(pid, club)$ holds (U1, Chess), (U2, Chess), (U3, Drama), (U4, Drama). $Club(club, house)$ holds (Chess, Blue), (Drama, Green). What is $\Pi_{pid}(Pupil\bowtie Plays\bowtie Club)$?
(A) U2 and U4
(B) U2 only
(C) U1, U2, U3 and U4
(D) Zero rows
= A
> $Pupil\bowtie Plays$ has $(pid, house, club)$; the join with $Club$ tests *club* **and** *house*. U2 (Chess, Blue) and U4 (Drama, Green) agree on both. Joining on *club* alone gives (C).

@w3d4-1-3
$R(A, B)$ holds (1, u), (4, v), (5, w) and $S(B, C)$ holds (u, NULL), (v, 2), (w, 9). Which rows are in $\sigma_{(C<5\ \vee\ A<3)}(R\bowtie S)$?
(A) (1, u, NULL)
(B) (5, w, 9)
(C) (4, v, 2)
(D) (5, w, NULL)
= AC
> (1, u, NULL): unknown ∨ true is true, kept. (4, v, 2): $2<5$, kept. (5, w, 9): false ∨ false, dropped. (D) is not a row of the join.

@w3d4-1-4
$M(k, a)$ holds (1, p), (2, q), (3, q), (4, p), (5, r). $N(k, b)$ holds (1, 4), (2, 8), (3, 8), (4, 9), (5, 6). $T(k, c)$ holds (2, NULL), (3, w), (4, w), (5, w). The number of rows in $\Pi_{a,b}\big[\sigma_{(b>5)}(M\bowtie N)\bowtie T\big]$ is ______.
= 3
> The select drops only $k=1$. All four others pair with $T$ (the NULL is in $c$, which is not shared). The projection gives (q, 8), (q, 8), (p, 9), (r, 6): three different rows.

@w3d4-1-5
$A(p, q, r)$ holds (1, 2, x), (2, 2, y), (3, 4, z); $B(p, s)$ holds (1, 9), (2, 5), (3, 5); $C(q, s)$ holds (2, 5), (4, 9). What is $\Pi_{r}\big[(A\bowtie B)\bowtie C\big]$?
(A) Three rows (x), (y) and (z)
(B) One row (y)
(C) Zero rows
(D) Two rows (x) and (y)
= B
> $A\bowtie B$: (1, 2, x, 9), (2, 2, y, 5), (3, 4, z, 5). The join with $C$ tests $(q, s)$: (2, 9) no, (2, 5) yes, (4, 5) no.

@w3d4-2-2
$f(x)=2x^{3}-24x$ has a local minimum at $x=2$ with $f(2)=-32$. Which statement is correct?
(a) $f$ has no global minimum on $\mathbb{R}$
(b) $-32$ is the global minimum value of $f$
(c) the global minimum of $f$ is at $x=-2$
(d) $f$ has no local maximum
= a
> $f(x)\to-\infty$ as $x\to-\infty$ ($f(-5)=-130$), so no value is lowest. $x=-2$ is a local maximum.

@w3d4-2-3
$f(x)=x^{4}-50x^{2}$. The sum of all the local minimum values of $f$ is
(a) $-625$
(b) $0$
(c) $10$
(d) $-1250$
= d
> $f'=4x(x^{2}-25)$: minima at $x=\pm5$, each with the value $625-1250=-625$. The sum is $-1250$.

@w3d4-2-4
$f(x)=x^{4}-8x^{2}+1$. Which statements are correct?
(a) the global minimum value is $-30$
(b) $x=0$ is a local maximum point
(c) the local minimum points are $x=-2$ and $x=2$
(d) the local minimum value is $-15$
= bcd
> $f'=4x(x^{2}-4)$, $f''(0)=-16<0$, $f''(\pm2)=32>0$, $f(\pm2)=16-32+1=-15$. $-30$ is the **sum** of the two values.

@w3d4-2-5
Let $f(x)=x^{4}+4x^{3}$, $x\in\mathbb{R}$. Which of the following statements is/are correct?
(A) $f$ has a global minimum at $x=-3$
(B) $f$ has a local minimum at $x=0$
(C) The global minimum value of $f$ is $-27$
(D) The Second Derivative Test fails at $x=0$
= ACD
> $f'=4x^{2}(x+3)$: $f$ falls before $-3$ and rises after it, also through 0. $f(-3)=81-108=-27$. $f''=12x^{2}+24x$ is 0 at 0.

@w3d4-2-6
Let $f(x)=x^{3}-9x^{2}$, $x\in\mathbb{R}$. At $x=0$, the function $f$ has
(A) a global maximum on $\mathbb{R}$
(B) a local minimum
(C) a local maximum that is not a global maximum
(D) no extreme value
= C
> $f'=3x(x-6)$, $f''(0)=-18<0$: a local maximum with $f(0)=0$. But $f(10)=100>0$: not global.

@w3d4-2-7
Let $f(x)=32x-x^{4}$, $x\in\mathbb{R}$. The global maximum value of $f$ on $\mathbb{R}$ is ______.
= 48
> $f'=32-4x^{3}$ is positive before $x=2$ and negative after it, so $f(2)=64-16=48$ is the largest value.

@w3d4-2-8
$f:\mathbb{R}\to\mathbb{R}$ is twice differentiable, $f'(c)=0$ and $f''(c)>0$. Which of the following are **necessarily** true?
(A) $f(c)\le f(x)$ for every $x\in\mathbb{R}$
(B) $f$ has a local minimum at $c$
(C) $f'(x)>0$ for every $x$ close to $c$ on its right
(D) $f$ has no other local minimum
= BC
> The test gives a local minimum (B), and $f''(c)>0$ makes $f'$ rise through 0 at $c$ (C). (A) fails for $x^{3}-3x$ at 1, (D) for $x^{4}-2x^{2}$ at 1.

@w3d4-2-9
Let $f(x)=x^{4}-2x^{2}+5$, $x\in\mathbb{R}$. The sum of all the local minimum **values** of $f$ is ______.
= 8
> Minimum points $x=\pm1$; each value is $1-2+5=4$; the sum is 8.

@w3d4-2-10
Let $f(x)=x^{4}-32x^{2}$, $x\in\mathbb{R}$. The local minimum **value** of $f$ is
(A) $-512$
(B) $-4$ and $4$
(C) $0$
(D) $-256$
= D
> $f'=4x(x^{2}-16)$: minima at the points $\pm4$ (option B), with the value $256-512=-256$. (A) adds the two values; (C) is the local maximum value.

@w3d4-2-11
Let $f(x)=x^{3}-3x^{2}-9x+2$. The local maximum **value** of $f$ minus its local minimum **value** is ______.
= 32
> $f'=3(x+1)(x-3)$: maximum at $-1$ with $f(-1)=7$, minimum at 3 with $f(3)=-25$. $7-(-25)=32$.

@w3d4-2-12
Let $f(x)=(x^{2}-1)^{2}+3$, $x\in\mathbb{R}$. Which of the following statements is/are correct?
(A) The local minimum value of $f$ is $0$
(B) The local maximum value of $f$ is $4$
(C) The global minimum value of $f$ is $3$
(D) The local maximum point of $f$ is $x=4$
= BC
> The square is 0 at $x=\pm1$, so the lowest value is 3 (C). The local maximum is at the **point** 0 with the **value** $1+3=4$ (B); (D) writes the value for the point.

@w3d4-2-13
Which function has $f'(1)=0$ and $f''(1)=0$ and also a local maximum at $x=1$?
(A) $(x-1)^{3}$
(B) $-(x-1)^{4}$
(C) $(x-1)^{4}$
(D) $-(x-1)^{2}$
= B
> $-(x-1)^{4}\le0=f(1)$, and both derivatives are 0 at 1. (A) has no extreme there, (C) has a minimum, (D) has $f''(1)=-2$.

@w3d4-2-14
Let $f(x)=x^{3}-27x$, $x\in\mathbb{R}$. At $x=-3$, the function $f$ has
(A) a local maximum, not a global one
(B) a global maximum on $\mathbb{R}$
(C) a local minimum, not a global one
(D) no local or global extreme value
= A
> $f''(-3)=-18<0$: a local maximum with $f(-3)=54$. $f(7)=154>54$: not global.

@w3d4-2-15
Let $f(x)=4x-x^{4}$, $x\in\mathbb{R}$. At $x=1$, the function $f$ has
(A) a local maximum, not a global one
(B) a local minimum
(C) no extreme value
(D) a global maximum on $\mathbb{R}$
= D
> $f'=4-4x^{3}$ is positive before 1 and negative after it: $f$ rises to 1, then falls, so $f(1)=3$ is the largest value.

@w3d4-2-16
The global maximum value of $f(x)=x^{3}-12x$ on the closed interval $[-3,5]$ is ______.
= 65
> Compare the critical points and the ends: $f(-2)=16$, $f(2)=-16$, $f(-3)=9$, $f(5)=125-60=65$. The highest is at the end $x=5$.

@w3d4-2-17
Let $f(x)=3x^{2}-x^{3}$, $x\in\mathbb{R}$. Which of the following statements is/are correct?
(A) $f$ has a local minimum at $x=0$
(B) The local maximum value of $f$ is $4$
(C) $f$ has a global maximum at $x=2$
(D) $f$ has no global minimum on $\mathbb{R}$
= ABD
> $f'=3x(2-x)$, $f''=6-6x$: local minimum at 0, local maximum at 2 with $f(2)=4$. A cubic runs to $+\infty$ and $-\infty$, so nothing is global.

@w3d4-3-2
A strictly convex $f$ has $f(-2)=f(4)=7$. Which value can $f(1)$ take?
(a) $7$
(b) $9$
(c) $7.5$
(d) $4$
= d
> 1 is the midpoint of $-2$ and 4, and the chord there has the height 7. The curve lies strictly below it: $f(1)<7$.

@w3d4-3-3
$f''(x)>0$ for every $x\in\mathbb{R}$. How many solutions can $f'(x)=0$ have?
(a) zero or one
(b) exactly one
(c) at least one
(d) any number
= a
> $f'$ is strictly increasing, so it cannot be 0 twice. For $e^{x}$ it is never 0, for $x^{2}$ once.

@w3d4-3-4
Which function on $\mathbb{R}$ is convex but **not** strictly convex?
(a) $e^{x}+x$
(b) $|x-3|$
(c) $3x^{2}-x$
(d) $x^{4}+1$
= b
> For $x\ge3$ it is the line $x-3$, and the chords of a line lie on it. The other three are strictly convex.

@w3d4-3-5
$f''(x)>0$ for every $x\in\mathbb{R}$. Which are **always** true?
(a) $f$ has a global minimum
(b) between two points, the chord lies strictly above the graph
(c) $f$ has no local maximum
(d) $f'(x)>0$ for every $x$
= bc
> (b) is strict convexity. (c): a local maximum needs $f''\le0$. (a) fails for $e^{x}$, (d) for $x^{2}$ at $x<0$.

@w3d4-3-6
Let $f(x)=e^{x}-5x$, $x\in\mathbb{R}$. Which of the following statements is/are correct?
(A) The minimum value of $f$ is $5-5\ln5$
(B) The minimizer of $f$ is $x=5$
(C) $f$ has no global minimum
(D) $f$ has exactly one stationary point
= AD
> $f'=e^{x}-5=0$ only at $x=\ln5$ (D), and $f''>0$ makes it the global minimizer. $f(\ln5)=5-5\ln5$ (A).

@w3d4-3-7
Which function $f:\mathbb{R}\to\mathbb{R}$ has $f''(x)>0$ for every $x$ but **no** global minimum?
(A) $e^{-3x}-2$
(B) $x^{2}+6x$
(C) $e^{x}+e^{-x}$
(D) $x^{4}+3x^{2}$
= A
> $f''=9e^{-3x}>0$ and $f'=-3e^{-3x}$ is never 0; the values come close to $-2$ and never reach it. (B) has its minimum at $-3$, (C) and (D) at 0.

@w3d4-3-8
Let $f(x)=\dfrac1{x^{2}}$ on the domain $(0,\infty)$. Which of the following statements is/are correct?
(A) $f$ has a stationary point in $(0,\infty)$
(B) $f$ is convex on $(0,\infty)$
(C) $f''(x)>0$ for every $x>0$
(D) $f$ has a global minimum on $(0,\infty)$
= BC
> $f''=6/x^{4}>0$ on $(0,\infty)$, which is **one interval**, so $f$ is convex there. $f'=-2/x^{3}$ is never 0, and the values fall towards 0 without reaching it.

@w3d4-3-9
$f(x)=\dfrac1{x^{4}}$ has $f''(x)>0$ at every point of $D=\{x\in\mathbb{R}:x\ne0\}$. Which pair of points of $D$ shows that $D$ is not an interval, so that $f$ is not convex on $D$?
(A) $1$ and $2$
(B) $-3$ and $-1$
(C) $-2$ and $2$
(D) $0.5$ and $4$
= C
> The chord from $-2$ to $2$ passes over 0, which is not in $D$. The points between the other pairs are all in $D$.

@w3d4-3-10
Let $f(x)=4x+\dfrac9x$ on the domain $(0,\infty)$. The minimum value of $f$ is ______.
= 12
> $f'=4-9/x^{2}=0$ at $x=1.5$, and $f''=18/x^{3}>0$ on the interval, so it is the global minimizer: $f(1.5)=6+6=12$.

@w3d4-3-11
Let $f(x)=x+\dfrac4x$ on $D=\{x\in\mathbb{R}:x\ne0\}$. Which of the following statements is/are correct?
(A) $f$ has a local maximum at $x=-2$
(B) The local maximum value of $f$ is larger than its local minimum value
(C) $f$ has no global minimum on $D$
(D) $f$ has exactly one stationary point in $D$
= AC
> $f'=1-4/x^{2}=0$ at $\pm2$; $f''=8/x^{3}$ is negative at $-2$ (A) and positive at 2. The values are $f(-2)=-4$ and $f(2)=4$. $f\to-\infty$ as $x\to0^{-}$ (C).

@w3d4-3-12
Let $f(x)=x^{4}+3x^{2}-10x$, $x\in\mathbb{R}$. The minimum value of $f$ on $\mathbb{R}$ is ______.
= -6
> $f''=12x^{2}+6>0$, so there is at most one stationary point. $f'(1)=4+6-10=0$, and $f(1)=1+3-10=-6$.

@w3d4-4-2
Three fair dice are thrown. Which of these equal the probability that all three show an even number?
(a) $\tfrac18$
(b) $\tfrac3{2}$
(c) $\tfrac{27}{216}$
(d) $2^{-3}$
= acd
> $\left(\tfrac12\right)^{3}=\tfrac18=2^{-3}$, and $\tfrac{3^{3}}{6^{3}}=\tfrac{27}{216}=\tfrac18$. (b) multiplies by 3 instead of raising to a power.

@w3d4-4-3
Five fair coins are tossed. The probability that they do **not** all show the same face is
(a) $\tfrac{31}{32}$
(b) $\tfrac1{16}$
(c) $\tfrac{15}{16}$
(d) $\tfrac12$
= c
> "All the same" is HHHHH or TTTTT: $\tfrac2{32}=\tfrac1{16}$. So $1-\tfrac1{16}=\tfrac{15}{16}$. (a) forgets one of the two cases.

@w3d4-4-4
Each item is defective with probability 0.2, independently of the others. The smallest number $m$ of items to inspect so that the probability of finding at least one defective item is at least 0.95 is ______.
= 14
> $0.8^{m}\le0.05$. Check: $0.8^{13}\approx0.0550$, $0.8^{14}\approx0.0440$. So $m=14$.

@w3d4-4-5
A system has 3 parts in **parallel**: it works if at least one part works. The parts work independently, each with probability 0.6. The probability that the system works is
(A) 0.216
(B) 0.936
(C) 0.064
(D) 0.600
= B
> It fails only if all three fail: $0.4^{3}=0.064$. So $1-0.064=0.936$. (A) is "all three work".

@w3d4-4-6
Two fair dice are thrown, and $E$ is the event that at least one die shows 5 or 6. Which of the following statements is/are correct?
(A) $P(E)=\tfrac13+\tfrac13$
(B) $P(E^{c})=\tfrac49$
(C) $P(E)=\tfrac49$
(D) $P(E)=\tfrac{20}{36}$
= BD
> $E^{c}$ = both show 1 to 4: $\tfrac{4\cdot4}{36}=\tfrac49$ (B). $P(E)=\tfrac59=\tfrac{20}{36}$ (D). (A) counts the overlap twice.

@w3d4-4-7
Seven fair coins are tossed. The probability that at least one coin shows a head **and** at least one coin shows a tail is
(A) $1-2^{-6}$
(B) $2^{-6}$
(C) $1-2^{-7}$
(D) $1-2^{-8}$
= A
> It fails for all heads or all tails: $2\cdot2^{-7}=2^{-6}$. (C) forgets one of the two cases.

@w3d4-4-8
Four fair dice are thrown. The probability that the four dice do **not** all show the same number is
(A) $\tfrac{1295}{1296}$
(B) $\tfrac1{216}$
(C) $\tfrac56$
(D) $\tfrac{215}{216}$
= D
> "All the same" has six cases, each $\tfrac1{1296}$: $\tfrac6{1296}=\tfrac1{216}$. (A) counts only one of the six.

@w3d4-4-9
Three fair dice are thrown. The probability that at least one die shows a 6 **and** at least one die shows a 1, to two decimal places, is ______.
= 0.14(0.135to0.145)
> $P(\text{no }6)=P(\text{no }1)=\tfrac{125}{216}$ and $P(\text{neither})=\tfrac{64}{216}$. $P(\text{fails})=\tfrac{125+125-64}{216}=\tfrac{186}{216}$, so $P=\tfrac{30}{216}\approx0.14$.

@w3d4-4-10
$n$ fair dice are thrown, and $E$ is the event that the dice do **not** all show the same number. Which of the following statements is/are correct?
(A) $P(E^{c})=6\cdot6^{-n}$
(B) $P(E)=1-6^{-n}$
(C) $P(E)=1-6^{1-n}$
(D) For $n=1$, $P(E)=1$
= AC
> $E^{c}$ has six cases, each $6^{-n}$: $6\cdot6^{-n}=6^{1-n}$ (A), so (C). (B) counts one case. For $n=1$, $P(E)=1-1=0$.

@w2-repair-1-0
What is printed?
```python
def f(x, acc=[]):
    acc.append(x)
    return acc
p = f(4)
q = f(5)
r = f(6, [])
print(p, q is p, r)
```
(A) `[4] False [6]`
(B) `[4, 5] True [6]`
(C) `[4] True [6]`
(D) `[4, 5] True [4, 5, 6]`
= B
> `p` and `q` are both the one default list, which holds 4 and then 5. The third call brings its own list.

@w2-repair-1-1
What is printed?
```python
a = [1]; b = a
b = b + [2]
a += [3]
b.append(4)
print(a, b)
```
(A) `[1, 3, 4] [1, 3, 4]`
(B) `[1, 2, 3, 4] [1, 2, 3, 4]`
(C) `[1, 3] [1, 2, 4]`
(D) `[1, 3] [1, 2, 3, 4]`
= C
> `b = b + [2]` makes a new list for `b`. After it the two names never meet again: `a += [3]` changes the old list, `b.append(4)` the new one.

@w2-repair-1-2
What is printed?
```python
a = [[1], [2], [3]]
b = a[:]
b[0] = [9]
a[2].append(4)
b.append([5])
print(a, b)
```
(A) `[[1], [2], [3, 4]] [[9], [2], [3], [5]]`
(B) `[[9], [2], [3, 4]] [[9], [2], [3, 4], [5]]`
(C) `[[1], [2], [3, 4], [5]] [[9], [2], [3, 4], [5]]`
(D) `[[1], [2], [3, 4]] [[9], [2], [3, 4], [5]]`
= D
> The slice is a new outer list with the same inner lists. `b[0] = [9]` and `b.append([5])` change only `b`; `a[2].append(4)` changes the shared `[3]`.

@w2-repair-1-3
What is printed?
```python
def g(x, lst=None):
    if lst is None:
        lst = []
    lst.append(x)
    return lst
a = []
r = g(1, a)
s = g(2)
print(a, s, r is a)
```
(A) `[1] [2] True`
(B) `[] [2] False`
(C) `[1, 2] [1, 2] True`
(D) `[1] [1, 2] True`
= A
> `lst is None` asks for None, not for "empty", so the empty list `a` is kept and gets the 1. `g(2)` starts a fresh list. This is the safe form of `lst or []`.

@w2-repair-2-0
In A* search, frontier node $P$ has $g(P)=9$ and $h(P)=4$. New paths then reach $P$ with costs 7 and 8, in that order. The only path from $P$ to a goal is $P\to X(3)\to G(2)$. What are $f(P)$ after both arrivals and the largest admissible value of $h(P)$?
(A) $12,\ 5$
(B) $11,\ 5$
(C) $11,\ 4$
(D) $13,\ 5$
= B
> 7 is better than 9: $g=7$. 8 is worse than 7 and is ignored. $f=7+4=11$ and $h^{*}(P)=3+2=5$.

@w2-repair-2-1
A tree has root $S$ with $S\to A,B,C$; $B\to D$; $C\to E$; $E\to G$ (children left to right; $G$ is the only goal). Iterative deepening runs with $\ell=0,1,2,3$, testing for the goal when a node is removed. The total number of node removals until $G$ is removed is ______.
= 18
> $\ell=0$: 1. $\ell=1$: $S,A,B,C$ (4). $\ell=2$: $S,A,B,D,C,E$ (6). $\ell=3$: $S,A,B,D,C,E,G$ (7). Total 18.

@w2-repair-2-2
In a uniform tree with branching factor $b$, maximum depth $m$ and shallowest goal depth $d$, the worst-case **space** complexities of breadth-first search and depth-limited search (limit $\ell$) are respectively
(A) $O(b^{d}),\ O(b\ell)$
(B) $O(bd),\ O(b\ell)$
(C) $O(b^{d}),\ O(b^{\ell})$
(D) $O(bm),\ O(\ell)$
= A
> Breadth-first search holds a whole level: $b^{d}$ nodes. Depth-limited search holds one path of length $\ell$ with the siblings on it.

@w2-repair-2-3
In a complete binary tree, the only goal is the **last** node (rightmost) at depth 2. Iterative deepening tests for the goal on removal. The total number of node removals, the goal included, is ______.
= 11
> $\ell=0$: 1. $\ell=1$: 3. $\ell=2$: all 7 nodes, the goal last. Total $1+3+7=11$.

@w2-repair-3-0
Which statement is logically equivalent to "If the lamp is on, then the switch and the fuse are good"?
(A) If the switch and the fuse are good, the lamp is on.
(B) If the lamp is not on, the switch or the fuse is not good.
(C) If the switch or the fuse is not good, the lamp is not on.
(D) If the switch is good, the lamp is on.
= C
> Contrapositive: $\neg(s\wedge f)\to\neg l$, and $\neg(s\wedge f)$ is "the switch or the fuse is not good". (A) is the converse, (B) the inverse.

@w2-repair-3-1
The logical negation of "Some book in the box is damaged" is
(A) Some book in the box is not damaged.
(B) Every book in the box is damaged.
(C) Some damaged book is not in the box.
(D) No book in the box is damaged.
= D
> $\neg\exists x(B(x)\wedge D(x))\equiv\forall x(B(x)\to\neg D(x))$: no book in the box is damaged.

@w2-repair-3-2
Over the domain $\mathbb{Z}$, which of the following statements are true?
(A) $\exists y\,\forall x\,(x+y=x)$
(B) $\forall x\,\exists y\,(x\cdot y=1)$
(C) $\exists y\,\forall x\,(y>x)$
(D) $\forall x\,\exists y\,(y=2x)$
= AD
> (A): $y=0$ works for every $x$. (D): $y$ may depend on $x$. (B) fails for $x=2$. (C): no integer is above all integers.

@w2-repair-3-3
$\neg\,\exists x\,\big(P(x)\wedge Q(x)\big)$ is equivalent to
(A) $\exists x\,\big(\neg P(x)\vee\neg Q(x)\big)$
(B) $\forall x\,\big(P(x)\to\neg Q(x)\big)$
(C) $\forall x\,\big(\neg P(x)\wedge\neg Q(x)\big)$
(D) $\exists x\,\big(P(x)\to\neg Q(x)\big)$
= B
> $\neg\exists=\forall\neg$, and $\neg(P\wedge Q)\equiv\neg P\vee\neg Q\equiv P\to\neg Q$.

@w2-repair-4-0
For $u=(5,0,3)$ and $v=(3,4,-1)$, the $(L_1,L_2,L_\infty)$ norms of $u-v$ are
(A) $(10,36,4)$
(B) $(2,6,4)$
(C) $(10,6,4)$
(D) $(6,10,4)$
= C
> $u-v=(2,-4,4)$: $2+4+4=10$, $\sqrt{4+16+16}=6$, $\max=4$. (A) forgets the square root, (B) the absolute values.

@w2-repair-4-1
The angle, in degrees, between $u=(1,1,0)$ and $v=(1,0,1)$ is ______.
= 60
> $u\cdot v=1$ and both lengths are $\sqrt2$, so $\cos\theta=\tfrac12$.

@w2-repair-4-2
Class $+1$ has the points $(0,0)$ and $(8,4)$; class $-1$ has $(4,5)$ and $(8,1)$. Where do the two segments cross, and what are the convex weights $(\theta_1,\theta_2)$ on $(0,0)$ and $(8,4)$?
(A) $(6,3)$; $(\tfrac34,\tfrac14)$
(B) $(4,2)$; $(\tfrac12,\tfrac12)$
(C) The segments do not cross
(D) $(6,3)$; $(\tfrac14,\tfrac34)$
= D
> $y=\tfrac x2$ and $x+y=9$ meet at $(6,3)$. $(6,3)=\theta_2(8,4)$ gives $\theta_2=\tfrac34$ and $\theta_1=\tfrac14$. (A) swaps the weights.

@w2-repair-4-3
Class means are $\mu_1=(1,5)$ and $\mu_2=(9,5)$. Under nearest-mean ($L_2$) classification, what is the decision boundary and which class gets $(4.5,40)$?
(A) $x_1=5$; Class 1
(B) $x_1=5$; Class 2
(C) $x_2=5$; Class 2
(D) $x_1+x_2=10$; Class 2
= A
> The perpendicular bisector of the two means is $x_1=5$. The point has $x_1=4.5<5$: nearer $\mu_1$. The large $x_2$ does not matter.

@w2-repair-4-4
Which of the following statements is **FALSE**?
(A) There is $M\in\mathbb{R}^{3\times3}$ and $p$ such that $Mx=p$ has infinitely many solutions
(B) There is $M\in\mathbb{R}^{4\times2}$ and $p$ such that $Mx=p$ has no solution
(C) There is $M\in\mathbb{R}^{2\times2}$ and $p,q$ such that $Mx=p$ has a unique solution and $Mx=q$ has infinitely many
(D) There is $M\in\mathbb{R}^{2\times4}$ such that $Mx=p$ has infinitely many solutions for every $p$
= C
> A unique solution means no free variable, and that depends only on $M$, not on the right side. So $Mx=q$ cannot have infinitely many. (A): rank 2. (B): four equations, two unknowns. (D): rank 2.

@w2-repair-5-0
Abundant : Scarce :: Rigid : ______
(A) Stiff
(B) Flexible
(C) Heavy
(D) Firm
= B
> Abundant is the opposite of scarce; rigid is the opposite of flexible. (A) and (D) are synonyms.

@w2-repair-5-1
Arrogant : Humble :: Expand : ______
(A) Contract
(B) Stretch
(C) Grow
(D) Explain
= A
> Opposites: expand against contract. (B) and (C) are near-synonyms; (D) only looks similar.

@w2-repair-5-2
For events $A,B,C$, which expression equals "at most one of $A,B,C$ occurs"?
(A) $A^{c}\cap B^{c}\cap C^{c}$
(B) $A^{c}\cup B^{c}\cup C^{c}$
(C) $(A\cup B\cup C)\cap(A\cap B\cap C)^{c}$
(D) $\big((A\cap B)\cup(B\cap C)\cup(C\cap A)\big)^{c}$
= D
> "At most one" is the complement of "at least two". (A) is "none", (B) "not all three", (C) "one or two".

@w2-repair-5-3
$A,B,C$ are independent events, each with probability $0.2$. The probability that at least two of them occur, to three decimal places, is ______.
= 0.104(0.103to0.105)
> Exactly two: $3\cdot0.2^{2}\cdot0.8=0.096$; all three: $0.008$. Total 0.104.

@w2-repair-5-4
A ball is dropped from 8 m and rebounds to $\tfrac34$ of its previous height each time. The total distance, in metres, that it travels before coming to rest is ______.
= 56
> $8+2\cdot\dfrac{6}{1-3/4}=8+48=56$.

@w2-repair-5-5
$1+\tfrac25+\tfrac4{25}+\tfrac8{125}+\dots=$
(A) $\tfrac75$
(B) $\tfrac52$
(C) $\tfrac53$
(D) $2$
= C
> $\dfrac{1}{1-2/5}=\dfrac53$.

@w2-repair-5-6
Five numbers have mean 12; three of them are 7, 10 and 20. If the other two differ by 5, the smaller of the two is ______.
= 9
> Sum 60; the three add to 37; the other two add to 23 and differ by 5: 14 and 9.

@w2-repair-5-7
The mean of 10 numbers is 21. When one number, 3, is removed, the mean of the other 9 is
(A) 18
(B) 21
(C) 22
(D) 23
= D
> $(210-3)/9=207/9=23$.

@w2-repair-5-8
How many 3-digit **even** numbers with distinct digits can be formed from $\{0,1,2,3,4\}$?
= 30
> Last digit 0: $4\cdot3=12$. Last digit 2 or 4: first digit 3 ways, middle 3 ways: 9 each. $12+18=30$.

@w2-repair-5-9
How many 3-digit numbers with distinct digits from $\{2,3,4,5,6\}$ are divisible by 3?
(A) 24
(B) 12
(C) 60
(D) 36
= A
> The digit sum is a multiple of 3 for {2,3,4}, {3,4,5}, {2,4,6} and {4,5,6}. Each gives $3!=6$ numbers: 24.

@spaced-2-0
Four fair dice are thrown. The probability that at least one shows a 6 is
(A) $\tfrac{625}{1296}$
(B) $\tfrac46$
(C) $\tfrac{671}{1296}$
(D) $\tfrac12$
= C
> $1-\left(\tfrac56\right)^{4}=1-\tfrac{625}{1296}=\tfrac{671}{1296}$. (B) adds the parts.

@spaced-2-1
$\displaystyle\lim_{x\to0}\Big(3+x\cos\frac1x\Big)=$ ______.
= 3
> $-|x|\le x\cos\tfrac1x\le|x|$, so the second part tends to 0.

@spaced-2-2
$r(name, skill)$ holds (P, x), (P, y), (P, z), (Q, x), (Q, z), (R, y), (R, x), (T, z), (T, x), and $s(skill)$ holds x and z. The number of tuples in $r\div s$ is ______.
= 3
> P, Q and T have both x and z. R has no z.

@spaced-2-3
$f(x)=x^{3}$ for $x\le1$ and $f(x)=ax+b$ for $x>1$. If $f$ is differentiable at 1, then $b=$ ______.
= -2
> Slope: $a=3$. Value: $a+b=1$, so $b=-2$.

@spaced-2-4
$Q$ is a $2\times2$ matrix whose columns are orthonormal, and $x=(3,4)$. The length of $Qx$ is
(A) 7
(B) not the same for every such $Q$
(C) 25
(D) 5
= D
> $\|Qx\|^{2}=x^{T}Q^{T}Qx=x^{T}x=25$, so the length stays 5.

@spaced-2-5
$f$ is twice differentiable with $f'(c)=0$ and $f''(c)=-2$. What is certain at $c$?
(A) a global maximum
(B) a local maximum
(C) no extreme value
(D) a local minimum
= B
> $f''(c)<0$: the Second Derivative Test gives a local maximum. It says nothing about the whole domain.

@spaced-2-6
An attribute has mean 60 and standard deviation 8. The z-score of the value 50 is ______.
= -1.25
> $(50-60)/8=-1.25$: below the mean, so negative.

@spaced-2-7
$S_1=\{x\in\mathbb{R}^{3}:x^{T}x\le20\}$ and $S_2$ is a subspace of $\mathbb{R}^{3}$ of dimension two. The area of $S_1\cap S_2$, divided by $\pi$, is ______.
= 20
> The disk has the full radius $r=\sqrt{20}$, and the area is $\pi r^{2}=20\pi$.

@spaced-2-8
Two entity sets are joined by a **one-to-many** relationship set with no attributes of its own, and every attribute is single-valued. The minimum number of tables needed is
(A) 1
(B) 2
(C) 3
(D) 4
= B
> The many side takes the key of the one side as a foreign key, so the relationship needs no table of its own.

@spaced-2-9
The largest number of comparisons that binary search makes on a sorted array of 300 entries is ______.
= 9
> $\lfloor\lg300\rfloor+1=8+1=9$.

@spaced-2-10
$s(E, C)$ has the foreign key $E$ referencing the primary key $A$ of $r(A, B)$. Which operations can **never** violate the foreign key constraint?
(A) Inserting a row into $s$
(B) Deleting a row from $s$
(C) Inserting a row into $r$
(D) Deleting a row from $r$
= BC
> $\Pi_E(s)\subseteq\Pi_A(r)$ stays true when the left side shrinks or the right side grows.

@spaced-2-11
$f''(x)<0$ for every $x\in\mathbb{R}$. Which statement is always true?
(A) $f$ has at most one local maximum
(B) $f$ has a global maximum
(C) $f$ is bounded above
(D) $f'(x)=0$ for exactly one $x$
= A
> $f'$ is strictly decreasing, so it is 0 at most once. (B) and (D) fail for $-e^{x}$, (C) for $-e^{-x}-x$.

@spaced-2-12
Which expression checks that **no** name in relation $P$ appears in relation $R$?
(A) $\Pi_{name}(P)\setminus\Pi_{name}(R)=\phi$
(B) $\Pi_{name}(R)\setminus\Pi_{name}(P)=\phi$
(C) $\Pi_{name}(P)\cup\Pi_{name}(R)=\phi$
(D) $\Pi_{name}(P)\cap\Pi_{name}(R)=\phi$
= D
> "No name in both" is an empty intersection. (A) says that every name of $P$ is in $R$.

@spaced-2-13
For a relation $r(A, B, C)$, which expression is **not** valid?
(A) $\Pi_{A,B}(\sigma_{C=2}(r))$
(B) $\sigma_{A=1}(\Pi_{A,B}(r))$
(C) $\sigma_{C=2}(\Pi_{A,B}(r))$
(D) $\Pi_{B}(\Pi_{A,B}(r))$
= C
> After $\Pi_{A,B}$ there is no column $C$ to test.

@spaced-2-14
$f$ and $g$ are differentiable at $c$. Which of these need **not** be differentiable at $c$?
(A) $f/g$
(B) $f^{2}$
(C) $f\cdot g$
(D) $f-g$
= A
> The quotient needs $g(c)\ne0$, which is not given: $1/x$ at 0.

@spaced-2-15
$R(A, B)$ has 5 rows and $S(C)$ has 6 rows. The number of rows in $R\bowtie S$ is ______.
= 30
> No shared column: the Cartesian product, $5\times6=30$.

@spaced-3-0
An A* frontier holds $X$ ($g=3$, $h=5$), $Y$ ($g=1$, $h=6$) and $Z$ ($g=5$, $h=4$). Which node is removed first?
(A) $Z$
(B) $X$
(C) a tie between $X$ and $Z$
(D) $Y$
= D
> $f(X)=8$, $f(Y)=7$, $f(Z)=9$.

@spaced-3-1
The projection of $b=(4,2)$ onto the line through $a=(3,1)$ is $p=(p_1,p_2)$. Then $p_2=$ ______.
= 1.4
> $p=\dfrac{a\cdot b}{a\cdot a}a=\dfrac{14}{10}(3,1)=(4.2,1.4)$.

@spaced-3-2
A disease affects 2% of people. A test is positive for 95% of the sick and for 5% of the healthy. The probability that a person who tests positive is sick, to two decimal places, is ______.
= 0.28(0.275to0.285)
> $\dfrac{0.02\cdot0.95}{0.02\cdot0.95+0.98\cdot0.05}=\dfrac{0.019}{0.068}\approx0.28$.

@spaced-3-3
The entropy, in bits, of a variable with four values of probability $\tfrac14$ each is
(A) 2
(B) 1
(C) 4
(D) 0.25
= A
> $4\cdot\tfrac14\cdot\log_24=2$.

@spaced-3-4
Which of the following is a tautology?
(A) $p\to(p\wedge q)$
(B) $(p\wedge q)\to p$
(C) $(p\vee q)\to q$
(D) $p\wedge\neg q$
= B
> If $p\wedge q$ is true, $p$ is true. (A) and (C) fail at $p$ true, $q$ false; (D) fails when $p$ is false.

@spaced-3-5
$\displaystyle\lim_{x\to9}\frac{x-9}{\sqrt x-3}=$ ______.
= 6
> $x-9=(\sqrt x-3)(\sqrt x+3)$, so the limit is $\sqrt9+3=6$.

@spaced-3-6
Training points: $(0,0)$ red, $(5,0)$ blue, $(0,4)$ green. With 1-nearest neighbour ($L_2$), the point $(3,1)$ is classified as
(A) red
(B) green
(C) blue
(D) a tie
= C
> Distances: $\sqrt{10}$ to red, $\sqrt5$ to blue, $\sqrt{18}$ to green.

@spaced-3-7
The median of 12, 4, 9, 15, 7, 4, 10 is ______.
= 9
> Sorted: 4, 4, 7, 9, 10, 12, 15. The middle one of seven is the fourth.
