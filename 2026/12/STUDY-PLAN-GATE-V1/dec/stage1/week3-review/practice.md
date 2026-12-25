# Week 3 cumulative practice paper

100 MCQ (OMR, four options, one right). Sets 1–4: 18 per Week 3 day, weighted to the readings the day reviews flagged. Set 5: 18 on the Week 2 practice-paper misses. Set 6: 10 spaced items from Weeks 1–3. Rules: create_practice.md.

## S1 · Day 1 — What must always hold (Q1–18)

1. [MCQ] An E-R diagram has two strong entity sets $E_1(\underline{a_1},a_2)$ and $E_2(\underline{b_1},b_2)$ and a relationship set $R$ that is **many-to-one** from $E_1$ to $E_2$ (each $E_1$ entity is related to at most one $E_2$ entity), with total participation of $E_1$. $R$ has no attributes and every attribute is single-valued. The minimum number of tables needed to represent the diagram in 3NF is
   (A) 1
   (B) 2
   (C) 3
   (D) 4
   Answer: B
   Solution: The many side $E_1$ takes $b_1$ as a foreign key, so $R$ needs no table of its own: $E_1(a_1,a_2,b_1)$ and $E_2(b_1,b_2)$. Total participation only makes $b_1$ NOT NULL. **2** tables.
2. [MCQ] Strong entity sets $E_1$, $E_2$, $E_3$; a **many-to-many** relationship set between $E_1$ and $E_2$; a relationship set that is **one-to-many** from $E_2$ to $E_3$ (each $E_3$ entity has at most one $E_2$ entity); and $E_1$ has one **multivalued** attribute. No relationship set has attributes. The minimum number of tables in 3NF is
   (A) 3
   (B) 4
   (C) 5
   (D) 6
   Answer: C
   Solution: One table per entity set (3); the many-to-many relationship gets its own table (1); the one-to-many one is a foreign key in $E_3$ (0); the multivalued attribute gets a table of (key of $E_1$, value) (1). Total **5**. (Silberschatz §2.9, reduction to tables.)
3. [MCQ] A weak entity set $W$ with discriminator $d$ and another attribute $w$ is identified by the strong entity set $S(\underline{s},t)$. The primary key of the table for $W$ is
   (A) $d$
   (B) $s$
   (C) $\{s,d,w\}$
   (D) $\{s,d\}$
   Answer: D
   Solution: A weak entity is identified by its owner's key together with its discriminator: $\{s,d\}$. $d$ alone repeats across owners; $w$ is not needed. (Silberschatz §2.6.)
4. [MCQ] $R(A,B,C)$ has the functional dependencies $A\to B$ and $B\to C$, and no others except those they imply. Which statement is correct?
   (A) $R$ is in BCNF
   (B) $R$ is in 3NF
   (C) $R$ is not in 2NF
   (D) $R$ is in 2NF but not in 3NF
   Answer: D
   Solution: The key is $A$. A one-attribute key allows no partial dependency, so 2NF holds. $B\to C$ has $B$ not a superkey and $C$ not part of a key: a transitive dependency, so 3NF fails (and BCNF too).
5. [MCQ] A **ternary** relationship set $R$ connects the strong entity sets $A$, $B$ and $C$; it is many-to-many-to-many and has one descriptive attribute $r$. All attributes are single-valued. The minimum number of tables is
   (A) 1
   (B) 3
   (C) 4
   (D) 5
   Answer: C
   Solution: Three entity tables, plus one table for $R$ holding the three keys and $r$: **4**. A many-to-many-to-many relationship cannot be folded into any one entity table.
6. [MCQ] The entity set $Employee$ has the key $eid$, a composite attribute $name$ (with $first$ and $last$), a multivalued attribute $phone$ and a derived attribute $age$ (from a stored date of birth that is not in the diagram). Which reduction to tables is correct?
   (A) One table $(eid, first, last, phone, age)$
   (B) Two tables $(eid, first, last)$ and $(eid, phone)$
   (C) Two tables $(eid, name, age)$ and $(eid, phone)$
   (D) Three tables $(eid, first)$, $(eid, last)$ and $(eid, phone)$
   Answer: B
   Solution: A composite attribute is flattened into its parts; a multivalued attribute gets its own table with the key; a derived attribute is not stored. (Silberschatz §2.9.)
7. [MCQ] $Defender(name,\dots)$, $Forward(name,\dots)$ and $Team(name,\dots)$ are relations. Which expression checks that every name in $Team$ appears in $Defender$ but **not** in $Forward$? ($\phi$ is the empty set.)
   (A) $\Pi_{name}(Team)\setminus(\Pi_{name}(Defender)\cup\Pi_{name}(Forward))=\phi$
   (B) $\Pi_{name}(Team)\setminus(\Pi_{name}(Defender)\cap\Pi_{name}(Forward))=\phi$
   (C) $(\Pi_{name}(Defender)\setminus\Pi_{name}(Forward))\setminus\Pi_{name}(Team)=\phi$
   (D) $\Pi_{name}(Team)\setminus(\Pi_{name}(Defender)\setminus\Pi_{name}(Forward))=\phi$
   Answer: D
   Solution: "In $D$ but not in $F$" is the set $D\setminus F$, and $T\subseteq X\iff T\setminus X=\phi$. (C) tests the reverse inclusion.
8. [MCQ] With the same three relations, which expression checks that **no** name of $Team$ appears in both $Defender$ and $Forward$?
   (A) $\Pi_{name}(Team)\setminus(\Pi_{name}(Defender)\cap\Pi_{name}(Forward))=\phi$
   (B) $\Pi_{name}(Team)\cap\Pi_{name}(Defender)\cap\Pi_{name}(Forward)=\phi$
   (C) $(\Pi_{name}(Defender)\cup\Pi_{name}(Forward))\setminus\Pi_{name}(Team)=\phi$
   (D) $\Pi_{name}(Team)\setminus(\Pi_{name}(Defender)\cup\Pi_{name}(Forward))=\phi$
   Answer: B
   Solution: "No name in all three" means the triple intersection is empty. (A) says the opposite: every team name is in both lists.
9. [MCQ] $T$, $D$ and $F$ are the name sets of $Team$, $Defender$ and $Forward$, with $T\setminus(D\cup F)=\phi$, $|T|=10$, $|T\cap D|=6$ and $|T\cap F|=7$. The number of names in $T\cap D\cap F$ is
   (A) 3
   (B) 0
   (C) 4
   (D) 13
   Answer: A
   Solution: $T\subseteq D\cup F$, so $T=(T\cap D)\cup(T\cap F)$ and $10=6+7-|T\cap D\cap F|$, giving **3**.
10. [MCQ] A function $u$ satisfies $1-\dfrac{x^{2}}{4}\le u(x)\le1+\dfrac{x^{2}}{2}$ for all $x\ne0$. Then $\displaystyle\lim_{x\to0}u(x)$ is
   (A) 0
   (B) $\tfrac14$
   (C) 1
   (D) it does not exist
   Answer: C
   Solution: Both bounds tend to 1 as $x\to0$, so $u(x)\to1$ by the Sandwich Theorem. (Thomas §2.2, Example 11.)
11. [MCQ] $f(x)=x^{2}\sin\dfrac1x$ for $x\ne0$ and $f(0)=0$. Then $f'(0)$
   (A) equals 0
   (B) equals 1
   (C) does not exist
   (D) equals $-1$
   Answer: A
   Solution: $\dfrac{f(h)-f(0)}{h}=h\sin\dfrac1h$, and $-|h|\le h\sin\dfrac1h\le|h|$, so the limit is **0** by squeezing.
12. [MCQ] $\displaystyle\lim_{x\to\infty}\frac{2x+\sin x}{x+\cos x}=$
   (A) 1
   (B) 2
   (C) 3
   (D) it does not exist
   Answer: B
   Solution: Divide by $x$: $\dfrac{2+\sin x/x}{1+\cos x/x}$; $|\sin x/x|\le1/x\to0$ and the same for $\cos x/x$, so the limit is $2/1=$ **2**.
13. [MCQ] $q_1=\tfrac1{\sqrt2}(1,1)$ and $q_2=\tfrac1{\sqrt2}(1,-1)$. The coordinates $(c_1,c_2)$ of $v=(3,1)$ in the basis $\{q_1,q_2\}$ are
   (A) $(2\sqrt2,\ \sqrt2)$
   (B) $(4,\ 2)$
   (C) $(\sqrt2,\ 2\sqrt2)$
   (D) $(2,\ 1)$
   Answer: A
   Solution: For an orthonormal basis $c_i=q_i\cdot v$: $c_1=\tfrac4{\sqrt2}=2\sqrt2$, $c_2=\tfrac2{\sqrt2}=\sqrt2$. (B) forgets the $\tfrac1{\sqrt2}$. (Strang §4.4.)
14. [MCQ] $Q$ is a $3\times3$ real matrix with orthonormal columns. Which statement is **not** always true?
   (A) $Q^{T}Q=I$
   (B) $QQ^{T}=I$
   (C) $\|Qx\|=\|x\|$ for every $x$
   (D) $Q=Q^{T}$
   Answer: D
   Solution: A square $Q$ with orthonormal columns has $Q^{-1}=Q^{T}$, so (A), (B) hold and lengths are kept. A rotation by $90^\circ$ in a plane is not symmetric.
15. [MCQ] $Q$ is a $4\times2$ real matrix with orthonormal columns. Which statement is correct?
   (A) $Q^{T}Q=I_2$ and $QQ^{T}=I_4$
   (B) $Q^{T}Q=I_2$ but $QQ^{T}\ne I_4$
   (C) $QQ^{T}=I_4$ but $Q^{T}Q\ne I_2$
   (D) $Q^{T}Q\ne I_2$ and $QQ^{T}\ne I_4$
   Answer: B
   Solution: $Q^{T}Q$ holds the dot products of the columns: $I_2$. $QQ^{T}$ is the projection onto the 2-dimensional column space, of rank 2, so it is not $I_4$.
16. [MCQ] $u=\tfrac13(1,2,2)$ and $v=\tfrac13(2,1,-2)$. Which $w$ makes $\{u,v,w\}$ an orthonormal basis of $\mathbb{R}^{3}$?
   (A) $\tfrac13(2,-2,1)$
   (B) $\tfrac13(2,2,1)$
   (C) $\tfrac13(1,-2,2)$
   (D) $\tfrac13(-2,2,2)$
   Answer: A
   Solution: $(1,2,2)\cdot(2,-2,1)=0$ and $(2,1,-2)\cdot(2,-2,1)=0$, length 1. (B) gives $u\cdot w=\tfrac89$, (C) $\tfrac19$, (D) $\tfrac69$.
17. [MCQ] $v_1,\dots,v_k$ are **nonzero** and mutually orthogonal vectors in $\mathbb{R}^{n}$. Which must be true?
   (A) $k=n$
   (B) $k\ge n$
   (C) $k\le n$
   (D) they span $\mathbb{R}^{n}$
   Answer: C
   Solution: Dot $c_1v_1+\dots+c_kv_k=0$ with $v_i$: $c_i\|v_i\|^{2}=0$, so $c_i=0$. They are independent, and at most $n$ vectors in $\mathbb{R}^{n}$ can be.
18. [MCQ] The plane $V$ has the orthonormal basis $q_1=(1,0,0)$, $q_2=(0,\tfrac35,\tfrac45)$. The projection of $b=(2,5,0)$ onto $V$ is
   (A) $(2,3,4)$
   (B) $(2,5,0)$
   (C) $(0,\tfrac95,\tfrac{12}5)$
   (D) $(2,\tfrac95,\tfrac{12}5)$
   Answer: D
   Solution: $p=(q_1\cdot b)q_1+(q_2\cdot b)q_2=2(1,0,0)+3(0,\tfrac35,\tfrac45)$. (Strang §4.4: with orthonormal columns $P=QQ^{T}$.)

## S2 · Day 2 — Do one step, then repeat (Q19–36)

19. [MCQ] The mean and standard deviation of *income* are ₹54,000 and ₹16,000. The z-score of ₹73,600 is
   (A) 0.716
   (B) 1.225
   (C) 1.552
   (D) 0.817
   Answer: B
   Solution: $(73600-54000)/16000=19600/16000=1.225$. (Han §3.5.2.)
20. [MCQ] The minimum and maximum of *income* are ₹12,000 and ₹98,000. The min-max normalized value of ₹73,600 on $[0,1]$ is closest to
   (A) 0.716
   (B) 0.627
   (C) 1.225
   (D) 0.736
   Answer: A
   Solution: $(73600-12000)/(98000-12000)=61600/86000\approx0.716$. (Han §3.5.2.)
21. [MCQ] The values of an attribute range from $-1000$ to $917$. After normalization by decimal scaling, 917 becomes
   (A) 0.917
   (B) 9.17
   (C) 0.0917
   (D) 0.00917
   Answer: C
   Solution: Every $|v/10^{j}|$ must be **below** 1; $j=3$ gives $-1000/1000=-1$, not below 1, so $j=4$ and $917\to0.0917$.
22. [MCQ] Han's variant of the z-score divides by the **mean absolute deviation** $s_A=\tfrac1n\sum|v_i-\bar A|$. For the values 2, 4, 6, 8, 10, the z-score of 10 with $s_A$ is closest to
   (A) 1.414
   (B) 1.265
   (C) 1.667
   (D) 2.000
   Answer: C
   Solution: Mean 6; absolute deviations 4, 2, 0, 2, 4, so $s_A=12/5=2.4$; $(10-6)/2.4\approx1.667$. (A) uses the standard deviation $\sqrt8$. (Han §3.5.2.)
23. [MCQ] $employee(person\text{-}name, street, city)$ and $works(person\text{-}name, company\text{-}name, salary)$; some employees may work for no company. Which expression gives the names of the employees who do **not** work for First Bank Corporation (FBC)?
   (A) $\Pi_{person\text{-}name}(\sigma_{company\text{-}name\ne\text{“FBC”}}(works))$
   (B) $\Pi_{person\text{-}name}(employee)-\Pi_{person\text{-}name}(\sigma_{company\text{-}name=\text{“FBC”}}(works))$
   (C) $\Pi_{person\text{-}name}(employee\bowtie\sigma_{company\text{-}name\ne\text{“FBC”}}(works))$
   (D) $\Pi_{person\text{-}name}(\sigma_{company\text{-}name=\text{“FBC”}}(employee\times works))$
   Answer: B
   Solution: "Not" needs a set difference from **all** employees. (A) and (C) miss the employees with no company. (Silberschatz Exercise 3.5(e).)
24. [MCQ] **employee**
   | pn | city |
   | --- | --- |
   | A | Pune |
   | B | Goa |
   | C | Pune |
   | D | Agra |
   **works**
   | pn | cname | salary |
   | --- | --- | --- |
   | A | FBC | 15 |
   | B | SBC | 9 |
   | C | FBC | 8 |
   | D | SBC | 20 |
   **company**
   | cname | city |
   | --- | --- |
   | FBC | Pune |
   | SBC | Agra |
   The number of tuples in $\Pi_{pn}\big(\sigma_{salary>10}(works)\bowtie employee\bowtie company\big)$ is
   (A) 2
   (B) 1
   (C) 3
   (D) 4
   Answer: A
   Solution: The select keeps A and D. The join with $employee$ adds their cities; the join with $company$ then tests $cname$ **and** $city$: A (FBC, Pune) ✓, D (SBC, Agra) ✓.
25. [MCQ] $R(P,Q)$ and $S(X)$ are relations, and $E=\{\langle u\rangle\mid\exists v\,(\langle u,v\rangle\in R\wedge\langle v\rangle\in S)\}$. Which expression is equivalent to $E$?
   (A) $\Pi_{P}(R\bowtie_{R.P=S.X}S)$
   (B) $\Pi_{Q}(R\bowtie_{R.Q=S.X}S)$
   (C) $\Pi_{P}(R\bowtie_{R.Q=S.X}S)$
   (D) $\Pi_{P}(R)-S$
   Answer: C
   Solution: $u$ is the $P$ value and $v$ the $Q$ value of a row of $R$; $v$ must be an $X$ value of $S$. Join on $R.Q=S.X$, keep $P$.
26. [MCQ] Which pair of expressions on $r(A,B)$ is **not** equivalent?
   (A) $\sigma_{A=1}(\sigma_{B=2}(r))$ and $\sigma_{A=1\wedge B=2}(r)$
   (B) $\sigma_{A=1}(\Pi_{A,B}(r))$ and $\Pi_{A,B}(\sigma_{A=1}(r))$
   (C) $\Pi_{A}(\Pi_{A,B}(r))$ and $\Pi_{A}(r)$
   (D) $\sigma_{A=1\vee B=2}(r)$ and $\sigma_{A=1}(r)\cap\sigma_{B=2}(r)$
   Answer: D
   Solution: $\vee$ matches a **union** of the two selections; the intersection is $\wedge$. The other pairs are standard equivalences.
27. [MCQ] $r(A,B)$ has 10 tuples and $s(B,C)$ has 6 tuples, and $B$ is the primary key of $s$. The largest possible number of tuples in $r\bowtie s$ is
   (A) 6
   (B) 16
   (C) 60
   (D) 10
   Answer: D
   Solution: Each tuple of $r$ matches at most one tuple of $s$ (key), so at most 10.
28. [MCQ] $f(x)=ax+b$ for $x<1$ and $f(x)=x^{2}+1$ for $x\ge1$. If $f$ is differentiable at $x=1$, then $b=$
   (A) 0
   (B) 2
   (C) 1
   (D) $-1$
   Answer: A
   Solution: Slope: $a=2$. Value: $a+b=2$, so $b=0$.
29. [MCQ] The set of points where $f(x)=|x-1|+|x+2|$ is **not** differentiable is
   (A) $\{1\}$
   (B) $\{-2,1\}$
   (C) $\{-1,2\}$
   (D) $\phi$
   Answer: B
   Solution: Each absolute value has a corner where its inside is 0; the other term is smooth there, so both corners survive.
30. [MCQ] Let $f(x)=x|x|$. Which statement is correct?
   (A) $f$ is not differentiable at 0
   (B) $f$ is differentiable everywhere and $f'$ is differentiable at 0
   (C) $f$ is differentiable everywhere but $f'$ is not differentiable at 0
   (D) $f$ is not continuous at 0
   Answer: C
   Solution: $f=x^{2}$ for $x\ge0$, $-x^{2}$ for $x<0$: slopes $0$ from both sides, so $f'(0)=0$ and $f'(x)=2|x|$, which has a corner at 0.
31. [MCQ] The set of points where $f(x)=\min\{x,x^{2}\}$ is **not** differentiable is
   (A) $\{0\}$
   (B) $\{1\}$
   (C) $\{0,1\}$
   (D) $\phi$
   Answer: C
   Solution: $x=x^{2}$ at 0 and 1. $f=x$ on $(-\infty,0]$, $x^{2}$ on $[0,1]$, $x$ on $[1,\infty)$. At 0 the slopes are 1 and 0; at 1 they are 2 and 1. Both are corners.
32. [MCQ] $g(x)=kx^{2}$ for $x\le2$ and $g(x)=3x+m$ for $x>2$. If $g$ is differentiable at 2, then $k\cdot m=$
   (A) $-\tfrac94$
   (B) $\tfrac94$
   (C) $-3$
   (D) $\tfrac34$
   Answer: A
   Solution: Slope $4k=3$, $k=\tfrac34$. Value $4k=6+m$, so $3=6+m$, $m=-3$. $k\cdot m=-\tfrac94$.
33. [MCQ] The largest number of comparisons binary search makes on a sorted array of 63 entries is
   (A) 5
   (B) 7
   (C) 63
   (D) 6
   Answer: D
   Solution: $\lfloor\lg63\rfloor+1=5+1=6$.
34. [MCQ] Which recurrence has the solution $T(n)=\Theta(n)$?
   (A) $T(n)=T(n/2)+1$
   (B) $T(n)=2T(n/2)+n$
   (C) $T(n)=T(n-1)+n$
   (D) $T(n)=T(n/2)+n$
   Answer: D
   Solution: $n+\tfrac n2+\tfrac n4+\dots\le2n$. (A) $\Theta(\log n)$, (B) $\Theta(n\log n)$, (C) $\Theta(n^{2})$. (Cormen §2.3, §4.)
35. [MCQ] Binary search with $mid=\lfloor(lo+hi)/2\rfloor$ runs on a sorted array $A[1..16]$ for a value **larger** than every entry. The number of comparisons with array entries is
   (A) 4
   (B) 5
   (C) 16
   (D) 8
   Answer: B
   Solution: mid 8, 12, 14, 15, 16, then $lo=17>hi$: **5** $=\lfloor\lg16\rfloor+1$.
36. [MCQ] $F(n)=F(\lfloor n/2\rfloor)+1$ with $F(1)=1$. Then $F(100)=$
   (A) 7
   (B) 6
   (C) 50
   (D) 8
   Answer: A
   Solution: $100\to50\to25\to12\to6\to3\to1$: six halvings, so $F(100)=1+6=7=\lfloor\lg100\rfloor+1$.

## S3 · Day 3 — Always, for every row and every pair (Q37–54)

37. [MCQ] The table $T(A,C)$ has the primary key $A$, and $C$ is a foreign key referencing $A$ with **on delete cascade**. Its rows are (1, 3), (2, 1), (3, 4), (4, 4), (5, 2), (6, 5). When (1, 3) is deleted, the number of **other** rows deleted is
   (A) 2
   (B) 4
   (C) 3
   (D) 5
   Answer: C
   Solution: $A=1$ is referenced by (2, 1); $A=2$ by (5, 2); $A=5$ by (6, 5); $A=6$ by nothing. Three rows.
38. [MCQ] $S(B, A)$ has the foreign key $A$ referencing the primary key of $R(A)$, with **on delete cascade**. Which operation can the DBMS **reject** because of this constraint?
   (A) Deleting a row from $R$
   (B) Deleting a row from $S$
   (C) Inserting a row with a new key into $R$
   (D) Inserting a row into $S$
   Answer: D
   Solution: A deletion from $R$ cascades instead of failing. An insert into $S$ whose $A$ is not in $R$ is rejected.
39. [MCQ] $s(E,\dots)$ has the foreign key $E$ referencing the primary key $A$ of $r(A,\dots)$ (same domain). Which expression is empty **exactly** when the constraint holds?
   (A) $\Pi_{A}(r)-\Pi_{E}(s)$
   (B) $\Pi_{E}(s)-\Pi_{A}(r)$
   (C) $\Pi_{E}(s)\cap\Pi_{A}(r)$
   (D) $\Pi_{A}(r)\cup\Pi_{E}(s)$
   Answer: B
   Solution: The constraint is $\Pi_E(s)\subseteq\Pi_A(r)$, i.e. no referencing value outside the keys.
40. [MCQ] $Emp(\underline{eid}, mgr)$, where $mgr$ references $eid$ of the same table (no cascade), holds (1, 1), (2, 1), (3, 1), (4, 2), (5, 4). Which single deletion is allowed?
   (A) the row of 1
   (B) the row of 2
   (C) the row of 4
   (D) the row of 5
   Answer: D
   Solution: 1 manages 1, 2, 3; 2 manages 4; 4 manages 5. Nobody has 5 as manager.
41. [MCQ] **Enrolled**
   | student | course |
   | --- | --- |
   | Anu | DB |
   | Anu | OS |
   | Anu | ML |
   | Bala | DB |
   | Bala | ML |
   | Cyril | OS |
   | Cyril | DB |
   | Cyril | ML |
   | Dina | DB |
   **Course**
   | course |
   | --- |
   | DB |
   | OS |
   | ML |
   The number of tuples in $Enrolled\div Course$ is
   (A) 1
   (B) 2
   (C) 3
   (D) 4
   Answer: B
   Solution: Checklist {DB, OS, ML}: Anu ✓✓✓, Bala ✓✗✓, Cyril ✓✓✓, Dina ✓✗✗. **2**.
42. [MCQ] In $r\div s=\Pi_{R-S}(r)-\Pi_{R-S}\big((\Pi_{R-S}(r)\times s)-r\big)$, what does $\Pi_{R-S}\big((\Pi_{R-S}(r)\times s)-r\big)$ compute?
   (A) the candidates that have every value of $s$
   (B) the values of $s$ that no candidate has
   (C) the candidates that miss at least one value of $s$
   (D) the tuples of $r$ that are not in $s$
   Answer: C
   Solution: $\Pi_{R-S}(r)\times s$ lists every needed pair; minus $r$ leaves the missing pairs; projecting gives who misses something. Removing them leaves the quotient.
43. [MCQ] $depositor(cname, acc)$, $account(acc, bname)$, $branch(bname, bcity)$. Which expression finds the customers with an account at **every** branch in Brooklyn?
   (A) $\Pi_{cname,bname}(depositor\bowtie account)\div\Pi_{bname}(\sigma_{bcity=\text{“Brooklyn”}}(branch))$
   (B) $\Pi_{cname}(depositor\bowtie account\bowtie\sigma_{bcity=\text{“Brooklyn”}}(branch))$
   (C) $\Pi_{bname}(\sigma_{bcity=\text{“Brooklyn”}}(branch))\div\Pi_{cname,bname}(depositor\bowtie account)$
   (D) $\Pi_{cname,bname}(depositor\bowtie account)-\Pi_{bname}(\sigma_{bcity=\text{“Brooklyn”}}(branch))$
   Answer: A
   Solution: Dividend: who has an account where; divisor: the Brooklyn checklist. (B) gives "at least one" Brooklyn branch; (C) is the wrong way round; (D) is not union compatible. (Silberschatz §3.2.3.)
44. [MCQ] $r(A,B)$ has 12 tuples and $s(B)$ has 4 tuples. The largest possible number of tuples in $r\div s$ is
   (A) 3
   (B) 4
   (C) 8
   (D) 12
   Answer: A
   Solution: Each quotient tuple needs 4 tuples of $r$ (one per value of $s$), so at most $12/4=3$.
45. [MCQ] $r(A,B)$ is non-empty and $s(B)$ is **empty**. Then $r\div s$ equals
   (A) $\phi$
   (B) $r$
   (C) $\Pi_{A}(r)$
   (D) it is undefined
   Answer: C
   Solution: "For every $u$ in $s$" is vacuously true. By the formula, $\Pi_A(r)\times\phi=\phi$, so nothing is removed from $\Pi_A(r)$.
46. [MCQ] $Exam(student, paper)$ holds (Asha, P1), (Asha, P3), (Binu, P1), (Binu, P2), (Binu, P3), (Charu, P2), (Charu, P3), (Dev, P1), (Dev, P3), (Dev, P4). $Paper(paper, term)$ holds (P1, odd), (P2, even), (P3, odd), (P4, even). The number of tuples in $Exam\div\Pi_{paper}(\sigma_{term=\text{“odd”}}(Paper))$ is
   (A) 1
   (B) 2
   (C) 4
   (D) 3
   Answer: D
   Solution: Checklist {P1, P3}: Asha ✓✓, Binu ✓✓, Charu ✗✓, Dev ✓✓. Extra papers do not matter. **3**.
47. [MCQ] $f(x)=|x|$ and $g(x)=x^{2}$. Which of the following is **not** differentiable at $x=0$?
   (A) $f\circ g$
   (B) $g\circ f$
   (C) $f\cdot g$
   (D) $f+g$
   Answer: D
   Solution: $f\circ g=x^{2}$, $g\circ f=x^{2}$, $f\cdot g=|x|^{3}$ (slope 0 both sides). $f+g=|x|+x^{2}$ keeps the corner.
48. [MCQ] $u$ and $v$ are differentiable at 1, $u(1)=2$, $u'(1)=3$, $v(1)=-1$, $v'(1)=4$. The derivative of $u/v$ at 1 is
   (A) $-11$
   (B) $11$
   (C) $-5$
   (D) $5$
   Answer: A
   Solution: $\dfrac{u'v-uv'}{v^{2}}=\dfrac{3(-1)-2\cdot4}{1}=-11$.
49. [MCQ] | $x$ | $f(x)$ | $f'(x)$ | $g(x)$ | $g'(x)$ |
   | --- | --- | --- | --- | --- |
   | 1 | 4 | 7 | 2 | 5 |
   | 2 | 3 | −1 | 1 | 6 |
   The derivative of $f(g(x))$ at $x=1$ is
   (A) 35
   (B) $-5$
   (C) 5
   (D) $-6$
   Answer: B
   Solution: $f'(g(1))\,g'(1)=f'(2)\cdot5=-5$. (A) reads $f'$ at 1 instead of at $g(1)$.
50. [MCQ] $f$ is differentiable at 0 with $f(0)=0$, and $h(x)=f(x)\,|x|$. Then
   (A) $h$ is differentiable at 0 and $h'(0)=0$
   (B) $h$ is not differentiable at 0
   (C) $h'(0)=f'(0)$
   (D) $h$ is differentiable at 0 only if $f'(0)=0$
   Answer: A
   Solution: $\dfrac{h(x)-h(0)}{x}=\dfrac{f(x)-f(0)}{x}\cdot|x|\to f'(0)\cdot0=0$. A smooth factor that vanishes at the corner removes it.
51. [MCQ] The ball $x^{T}x\le25$ in $\mathbb{R}^{3}$ is cut by the plane $x_1+x_2+x_3=3\sqrt3$. The area of the cut is
   (A) $25\pi$
   (B) $16\pi$
   (C) $9\pi$
   (D) $4\pi$
   Answer: B
   Solution: Distance from 0: $3\sqrt3/\sqrt3=3$. Radius $\sqrt{25-9}=4$; area $16\pi$.
52. [MCQ] $V$ is a one-dimensional subspace of $\mathbb{R}^{3}$. The length of $\{x:x^{T}x\le16\}\cap V$ is
   (A) 4
   (B) 16
   (C) 8
   (D) $8\pi$
   Answer: C
   Solution: A line through the centre meets the ball of radius 4 in a diameter: 8.
53. [MCQ] Which is a basis of $X=\{x\in\mathbb{R}^{3}:x_1-x_2+2x_3=0\}$?
   (A) $\{(1,1,0),\ (-2,0,1)\}$
   (B) $\{(1,1,0),\ (2,2,0)\}$
   (C) $\{(1,-1,1),\ (0,2,1)\}$
   (D) $\{(1,1,0)\}$
   Answer: A
   Solution: $X$ is a plane: dimension 2. Both vectors of (A) satisfy the equation and are independent. (B) is dependent, (C) is not in $X$, (D) is too small. (CS 2007 Q.27 pattern.)
54. [MCQ] $S_1=\{x\in\mathbb{R}^{3}:x^{T}x\le9\}$ and $S_2$ is a subspace of $\mathbb{R}^{3}$ of dimension 3. The volume of $S_1\cap S_2$ is
   (A) $9\pi$
   (B) $27\pi$
   (C) $12\pi$
   (D) $36\pi$
   Answer: D
   Solution: $S_2=\mathbb{R}^{3}$, so the whole ball: $\tfrac43\pi\cdot27=36\pi$.

## S4 · Day 4 — What cannot happen (Q55–72)

55. [MCQ] $R(A,B,C)$ holds (1, x, p), (2, y, q), (3, x, q) and $S(B,C,D)$ holds (x, p, 7), (x, q, 8), (y, p, 9). The number of tuples in $R\bowtie S$ is
   (A) 2
   (B) 3
   (C) 4
   (D) 0
   Answer: A
   Solution: Match on $B$ **and** $C$: (x, p) and (x, q) match; (y, q) has no partner. Joining on $B$ alone would give 5.
56. [MCQ] With $R$ and $S$ of Q55, the number of tuples in $\Pi_{A}\big(\sigma_{D>7\ \vee\ C=q}(R\bowtie S)\big)$ is
   (A) 0
   (B) 2
   (C) 1
   (D) 3
   Answer: C
   Solution: $R\bowtie S$ = (1, x, p, 7), (3, x, q, 8). The first fails both parts; the second passes. One row, (3).
57. [MCQ] The column $D$ of $T$ holds the four values 8, NULL, 3, 6. The number of tuples in $\sigma_{D>5\ \vee\ D\le5}(T)$ is
   (A) 4
   (B) 3
   (C) 2
   (D) 0
   Answer: B
   Solution: For the NULL row both comparisons are *unknown*, and unknown ∨ unknown is unknown: dropped. The other three pass.
58. [MCQ] Let $f(x)=x^{2}(x-2)^{2}$. The local maximum **value** of $f$ is
   (A) 1
   (B) 0
   (C) 2
   (D) 16
   Answer: A
   Solution: $f\ge0$ with minima at 0 and 2 (value 0); between them the local maximum is at $x=1$ ($f'=4x(x-1)(x-2)$), value $1\cdot1=1$.
59. [MCQ] The global minimum value of $f(x)=x^{3}-3x^{2}-9x+5$ on $[-2,4]$ is
   (A) $-15$
   (B) 3
   (C) $-22$
   (D) 10
   Answer: C
   Solution: $f'=3(x-3)(x+1)$. Compare $f(-2)=3$, $f(-1)=10$, $f(3)=-22$, $f(4)=-15$: the lowest is $-22$.
60. [MCQ] Let $f(x)=xe^{-x}$, $x\in\mathbb{R}$. Which statement is correct?
   (A) $f$ has a global maximum at $x=1$ and no global minimum
   (B) $f$ has a local maximum at $x=1$ that is not global
   (C) $f$ has a global minimum at $x=1$
   (D) $f$ has no extreme value
   Answer: A
   Solution: $f'=(1-x)e^{-x}$: rising before 1, falling after, so $f(1)=1/e$ is the largest value. $f\to-\infty$ as $x\to-\infty$: no minimum.
61. [MCQ] Let $f(x)=2x^{3}-3x^{2}-12x$. The local minimum **value** of $f$ is
   (A) 2
   (B) $-20$
   (C) 7
   (D) $-1$
   Answer: B
   Solution: $f'=6(x-2)(x+1)$; $f''=12x-6$: minimum at the **point** 2, value $16-12-24=-20$; maximum at $-1$, value 7.
62. [MCQ] $f$ is twice differentiable, $f'(1)=0$, $f''(1)=3$, and $f(x)\to-\infty$ as $x\to-\infty$. Which statement must be true?
   (A) $f$ has a global minimum at 1
   (B) $f$ has a local maximum at 1
   (C) $f$ has a local minimum at 1, and no global minimum
   (D) $f$ has no extreme value at 1
   Answer: C
   Solution: The Second Derivative Test gives a local minimum. Values below any bound exist far to the left, so no value is lowest.
63. [MCQ] Let $f(x)=x^{4}-4x^{3}$. Which statement is correct?
   (A) $f$ has a local maximum at $x=0$
   (B) $f$ has local minima at $x=0$ and $x=3$
   (C) $f$ has a local minimum at $x=0$ only
   (D) $f$ has exactly one local extreme, a global minimum at $x=3$
   Answer: D
   Solution: $f'=4x^{2}(x-3)$: negative on both sides of 0 (no extreme there), negative before 3 and positive after. $f(3)=-27$ is the global minimum.
64. [MCQ] Let $f(x)=e^{x}+e^{-2x}$, $x\in\mathbb{R}$. The number of local minima of $f$ is
   (A) 0
   (B) 1
   (C) 2
   (D) infinitely many
   Answer: B
   Solution: $f''=e^{x}+4e^{-2x}>0$, so at most one; $f'=e^{x}-2e^{-2x}=0$ at $x=\tfrac13\ln2$. Exactly one.
65. [MCQ] Which function on $\mathbb{R}$ has $f''>0$ everywhere but **no** stationary point?
   (A) $x^{2}+x$
   (B) $\cosh x$
   (C) $x^{4}+x^{2}$
   (D) $e^{x}+x$
   Answer: D
   Solution: $f'=e^{x}+1>0$ is never 0. (A) at $-\tfrac12$, (B) and (C) at 0.
66. [MCQ] $f$ is strictly convex on $\mathbb{R}$ with $f(0)=f(4)=5$. Which value can $f(2)$ take?
   (A) 5
   (B) 6
   (C) 3
   (D) 7
   Answer: C
   Solution: 2 is the midpoint; the chord there has height 5, and a strictly convex curve lies strictly below its chord: $f(2)<5$.
67. [MCQ] Which function on $\mathbb{R}$ is convex but **not** strictly convex?
   (A) $|x|$
   (B) $x^{2}$
   (C) $e^{x}$
   (D) $x^{4}$
   Answer: A
   Solution: On $[0,\infty)$, $|x|=x$ is a line: its chords lie on the graph. The other three are strictly convex.
68. [MCQ] The function $f(x)=\ln x$ on $(0,\infty)$ is
   (A) convex
   (B) strictly concave
   (C) neither convex nor concave
   (D) strictly convex
   Answer: B
   Solution: $f''=-1/x^{2}<0$ on an interval: strictly concave (Boyd §3.1.4, applied to $-f$).
69. [MCQ] $f''(x)>0$ for all $x\in\mathbb{R}$, with $f'(-1)=-2$ and $f'(3)=5$. Which statement is correct?
   (A) $f$ has exactly one stationary point, in $(-1,3)$, and it is the global minimizer
   (B) $f$ has two stationary points
   (C) $f$ has no minimum
   (D) $f$ has a local maximum in $(-1,3)$
   Answer: A
   Solution: $f'$ is continuous and goes from $-2$ to 5, so it is 0 somewhere between; strictly increasing, so only once. Strict convexity makes it the unique global minimizer.
70. [MCQ] A fair coin is tossed 6 times. The probability of at least one head is
   (A) $\tfrac1{64}$
   (B) $\tfrac6{64}$
   (C) $\tfrac{63}{64}$
   (D) $\tfrac12$
   Answer: C
   Solution: $1-\left(\tfrac12\right)^{6}=\tfrac{63}{64}$.
71. [MCQ] Three independent events have probabilities 0.2, 0.3 and 0.5. The probability that at least one occurs is
   (A) 1.0
   (B) 0.72
   (C) 0.03
   (D) 0.28
   Answer: B
   Solution: None occurs with $0.8\cdot0.7\cdot0.5=0.28$; so $1-0.28=0.72$. (A) adds the parts.
72. [MCQ] Four fair dice are thrown. The probability that **at least two** show the same number is
   (A) $\tfrac5{18}$
   (B) $\tfrac16$
   (C) $1-\left(\tfrac56\right)^{4}$
   (D) $\tfrac{13}{18}$
   Answer: D
   Solution: The complement is "all different": $\tfrac{6\cdot5\cdot4\cdot3}{6^{4}}=\tfrac{360}{1296}=\tfrac5{18}$. So $1-\tfrac5{18}=\tfrac{13}{18}$.

## S5 · Week 2 repair (Q73–90)

73. [MCQ] What is printed?
   ```python
   def add(x, bag=[]):
       bag += [x]
       return bag
   a = add(1)
   b = add(2)
   print(a, b, a is b)
   ```
   (A) `[1] [2] False`
   (B) `[1] [1, 2] False`
   (C) `[1, 2] [2] False`
   (D) `[1, 2] [1, 2] True`
   Answer: D
   Solution: Both calls use the one default list, and `+=` mutates it: after the second call it is `[1, 2]`, and `a` and `b` are that same object.
74. [MCQ] What is printed?
   ```python
   x = [1, 2, 3]
   y = x
   x = x[::-1]
   y.append(4)
   print(x, y)
   ```
   (A) `[3, 2, 1] [1, 2, 3, 4]`
   (B) `[4, 3, 2, 1] [1, 2, 3, 4]`
   (C) `[3, 2, 1, 4] [3, 2, 1, 4]`
   (D) `[3, 2, 1] [3, 2, 1, 4]`
   Answer: A
   Solution: The slice makes a new list for `x`; `y` keeps the original, which gets the 4.
75. [MCQ] What is printed?
   ```python
   m = [[0] * 2] * 2
   m[0][0] = 5
   n = [[0] * 2 for _ in range(2)]
   n[0][0] = 5
   print(m, n)
   ```
   (A) `[[5, 0], [0, 0]] [[5, 0], [0, 0]]`
   (B) `[[5, 0], [5, 0]] [[5, 0], [5, 0]]`
   (C) `[[5, 0], [5, 0]] [[5, 0], [0, 0]]`
   (D) `[[5, 5], [0, 0]] [[5, 0], [0, 0]]`
   Answer: C
   Solution: `* 2` on the outer list repeats a reference to **one** inner list; the comprehension builds two lists.
76. [MCQ] What is printed?
   ```python
   def f(lst):
       lst.append(1)
       lst = [9]
       lst.append(2)
       return lst
   a = [0]
   b = f(a)
   print(a, b)
   ```
   (A) `[0] [9, 2]`
   (B) `[0, 1] [9, 2]`
   (C) `[9, 2] [9, 2]`
   (D) `[0, 1, 2] [9, 2]`
   Answer: B
   Solution: The first append mutates the caller's list; `lst = [9]` rebinds only the local name.
77. [MCQ] A* has $P$ on the frontier with $g(P)=7$, $h(P)=3$; a new path then reaches $P$ with cost 6. From $P$ the goal can be reached by $P\to G$ (cost 4) or $P\to X\to G$ (costs 2 and 1). What are $f(P)$ after the update and the largest admissible $h(P)$?
   (A) $9,\ 3$
   (B) $10,\ 4$
   (C) $9,\ 4$
   (D) $10,\ 3$
   Answer: A
   Solution: The cheaper $g=6$ replaces 7: $f=6+3=9$. $h^{*}(P)=\min(4,3)=3$.
78. [MCQ] Iterative deepening runs on a complete tree with branching factor 3, testing for the goal on removal. The only goal is the **leftmost** node at depth 2. The total number of node removals, the goal included, is
   (A) 13
   (B) 8
   (C) 5
   (D) 9
   Answer: B
   Solution: $\ell=0$: 1. $\ell=1$: 4. $\ell=2$: root, first child, its first child (goal): 3. Total 8.
79. [MCQ] For a uniform tree with branching factor $b$ and shallowest goal depth $d$, which statement about iterative deepening search is correct?
   (A) It needs $O(b^{d})$ space
   (B) It is complete but not optimal when every step costs 1
   (C) Its time is $O(b^{d})$ and its space is $O(bd)$
   (D) Depth-limited search with $\ell<d$ is also complete
   Answer: C
   Solution: The repeated shallow levels add only a constant factor to $b^{d}$; one path with siblings is kept. With unit costs IDS is optimal; a limit below $d$ never sees the goal.
80. [MCQ] The negation of "If a student studies, then the student passes or gets a grace mark" (about one student) is
   (A) If a student does not study, the student neither passes nor gets a grace mark
   (B) The student studies, does not pass and gets no grace mark
   (C) The student does not study but passes
   (D) If the student passes, the student studied
   Answer: B
   Solution: $\neg(s\to(p\vee g))\equiv s\wedge\neg p\wedge\neg g$. A negated implication is an "and", not another "if".
81. [MCQ] $\neg\,\exists x\,\forall y\,P(x,y)$ is equivalent to
   (A) $\exists x\,\forall y\,\neg P(x,y)$
   (B) $\forall x\,\forall y\,\neg P(x,y)$
   (C) $\forall x\,\exists y\,\neg P(x,y)$
   (D) $\exists y\,\forall x\,\neg P(x,y)$
   Answer: C
   Solution: Push $\neg$ inward, flipping each quantifier: $\forall x\,\neg\forall y\,P=\forall x\,\exists y\,\neg P$.
82. [MCQ] Over the domain $\{1,2,3,\dots\}$, which statement is true?
   (A) $\forall x\,\exists y\,(y<x)$
   (B) $\exists x\,\forall y\,(x\le y)$
   (C) $\forall x\,\exists y\,(x=2y)$
   (D) $\exists y\,\forall x\,(x<y)$
   Answer: B
   Solution: $x=1$ is at most every $y$. (A) fails at $x=1$, (C) at odd $x$, (D) for $x=y$.
83. [MCQ] For $u=(2,-1,-2)$ and $v=(0,1,-1)$, the $(L_1,L_2,L_\infty)$ norms of $u-v$ are
   (A) $(5,3,2)$
   (B) $(5,9,2)$
   (C) $(3,5,2)$
   (D) $(5,\sqrt5,2)$
   Answer: A
   Solution: $u-v=(2,-2,-1)$: $2+2+1=5$, $\sqrt{4+4+1}=3$, $\max=2$.
84. [MCQ] The angle between $(1,0,1,0)$ and $(1,1,1,1)$ is
   (A) $30^\circ$
   (B) $60^\circ$
   (C) $45^\circ$
   (D) $90^\circ$
   Answer: C
   Solution: $\cos\theta=\dfrac{2}{\sqrt2\cdot2}=\dfrac1{\sqrt2}$.
85. [MCQ] Which of these subsets of $\mathbb{R}^{2}$ are subspaces? I. $\{(x,y):x=2y\}$ II. $\{(x,y):x+y=1\}$ III. $\{(x,y):x^{2}=y^{2}\}$ IV. $\{(x,y):xy\ge0\}$
   (A) I only
   (B) I and III
   (C) I and IV
   (D) I, III and IV
   Answer: A
   Solution: II misses 0. III is two lines: $(1,1)+(1,-1)=(2,0)$ leaves it. IV is two quadrants: $(2,1)+(-1,-2)=(1,-1)$ leaves it.
86. [MCQ] Class means are $\mu_1=(0,0)$ and $\mu_2=(4,2)$. Under nearest-mean ($L_2$) classification, what is the boundary and which class gets $(3,0)$?
   (A) $2x+y=5$; Class 1
   (B) $x+2y=5$; Class 2
   (C) $2x+y=5$; Class 2
   (D) $2x+y=10$; Class 1
   Answer: C
   Solution: The perpendicular bisector passes through the midpoint $(2,1)$ with normal $(4,2)$: $2x+y=5$. At $(3,0)$, $6>5$: the $\mu_2$ side (distances 3 and $\sqrt5$).
87. [MCQ] $A$ is a $5\times3$ real matrix of rank 3. For $b\in\mathbb{R}^{5}$, the system $Ax=b$ has
   (A) a unique solution for every $b$
   (B) either no solution or exactly one
   (C) infinitely many solutions for some $b$
   (D) no solution for every $b$
   Answer: B
   Solution: Rank 3 = number of unknowns: no free variable, so never infinitely many. The column space is only 3-dimensional in $\mathbb{R}^{5}$, so some $b$ have none.
88. [MCQ] Verbose : Concise :: Timid : ______
   (A) Shy
   (B) Quiet
   (C) Fearful
   (D) Bold
   Answer: D
   Solution: The first pair are opposites; the opposite of timid is bold. The others are near-synonyms.
89. [MCQ] Which expression equals "exactly two of $A$, $B$, $C$ occur"?
   (A) $(A\cap B)\cup(B\cap C)\cup(C\cap A)$
   (B) $A\cap B\cap C$
   (C) $(A\cup B\cup C)\setminus(A\cap B\cap C)$
   (D) $(A\cap B\cap C^{c})\cup(A\cap B^{c}\cap C)\cup(A^{c}\cap B\cap C)$
   Answer: D
   Solution: Each term is one pair without the third. (A) is "at least two"; (C) is "one or two".
90. [MCQ] How many 4-digit **even** numbers with distinct digits can be formed from $\{0,1,2,3,4,5\}$?
   (A) 156
   (B) 180
   (C) 120
   (D) 144
   Answer: A
   Solution: Last digit 0: $5\cdot4\cdot3=60$. Last digit 2 or 4: first digit from the 4 non-zero others, then $4\cdot3$: $48$ each. $60+96=156$.

## S6 · Spaced practice (Q91–100)

91. [MCQ] $P(A)=0.3$, $P(B\mid A)=0.6$ and $P(B\mid A^{c})=0.2$. Then $P(A\mid B)$ is
   (A) 0.18
   (B) 0.5625
   (C) 0.6
   (D) 0.32
   Answer: B
   Solution: $P(B)=0.18+0.14=0.32$; $P(A\mid B)=0.18/0.32=0.5625$.
92. [MCQ] $P$ is the projection matrix onto the line through $a=(1,2)$ in $\mathbb{R}^{2}$. The rank and the trace of $P$ are
   (A) rank 2, trace 5
   (B) rank 1, trace 5
   (C) rank 1, trace 1
   (D) rank 2, trace 1
   Answer: C
   Solution: $P=\dfrac{aa^{T}}{a^{T}a}=\tfrac15\begin{bmatrix}1&2\\2&4\end{bmatrix}$: rank 1, trace $\tfrac55=1$.
93. [MCQ] $\displaystyle\lim_{x\to0}\frac{1-\cos x}{x^{2}}=$
   (A) $\tfrac12$
   (B) 0
   (C) 1
   (D) 2
   Answer: A
   Solution: $1-\cos x=2\sin^{2}\tfrac x2$, so the limit is $2\cdot\tfrac14=\tfrac12$.
94. [MCQ] For the data 2, 3, 3, 5, 7, 10, which order is correct?
   (A) mean < median < mode
   (B) mode < median < mean
   (C) median < mode < mean
   (D) all three are equal
   Answer: B
   Solution: Mode 3, median $(3+5)/2=4$, mean $30/6=5$.
95. [MCQ] The entropy, in bits, of the outcome of a fair 8-sided die is
   (A) 8
   (B) 2
   (C) 1
   (D) 3
   Answer: D
   Solution: $\log_2 8=3$.
96. [MCQ] $\neg(p\to q)$ is equivalent to
   (A) $\neg p\to\neg q$
   (B) $\neg p\vee q$
   (C) $p\wedge\neg q$
   (D) $q\to p$
   Answer: C
   Solution: $p\to q\equiv\neg p\vee q$; De Morgan gives $p\wedge\neg q$.
97. [MCQ] A heuristic $h$ is **admissible** when, for every node $n$,
   (A) $h(n)\ge h^{*}(n)$
   (B) $h(n)=0$ only at a goal
   (C) $h(n)\le c(n,n')+h(n')$ for every successor $n'$
   (D) $h(n)\le h^{*}(n)$
   Answer: D
   Solution: Admissible = never overestimates the true remaining cost. (C) is consistency.
98. [MCQ] Training points: $(0,0)$ red, $(1,0)$ red, $(0,3)$ blue, $(3,3)$ blue, $(2,1)$ blue. With 3-nearest neighbours ($L_2$), the point $(1,1)$ is classified as
   (A) red
   (B) blue
   (C) a tie
   (D) it cannot be decided
   Answer: A
   Solution: Distances: $(1,0)$ 1, $(2,1)$ 1, $(0,0)$ $\sqrt2$, $(0,3)$ $\sqrt5$, $(3,3)$ $\sqrt8$. The three nearest are red, blue, red.
99. [MCQ] The rank of $\begin{bmatrix}1&2&3\\2&4&6\\1&0&1\end{bmatrix}$ is
   (A) 1
   (B) 3
   (C) 2
   (D) 0
   Answer: C
   Solution: Row 2 is twice row 1; rows 1 and 3 are independent.
100. [MCQ] A fair coin is tossed 4 times. The probability of exactly 2 heads is
   (A) $\tfrac14$
   (B) $\tfrac38$
   (C) $\tfrac12$
   (D) $\tfrac5{16}$
   Answer: B
   Solution: $\binom42/2^{4}=6/16=\tfrac38$.
