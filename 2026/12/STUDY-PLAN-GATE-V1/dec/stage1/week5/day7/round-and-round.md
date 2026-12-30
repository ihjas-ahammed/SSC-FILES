# The matrix that only turns

## Previous-year question

Let $M=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}$ be a $2\times2$ matrix, where $\theta=\frac{2\pi}5$, and $I_2=\begin{pmatrix}1&0\\0&1\end{pmatrix}$.

Which of the following options is equal to $M^{2026}$?

- (A) $M^2$
- (B) $M$
- (C) $M^{-1}$
- (D) $I_2$

## Reading

### What the matrix does to an arrow

The **rotation matrix** $R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}$ ==turns every arrow by the angle $\theta$ and keeps its length.==

![A square and the same square turned a little.](assets/term-cues/rotation-matrix.jpg)

The **turning angle** $\theta$ is ==counted from the first direction against the clock; a negative angle turns with the clock.==

![Two arrows from one point; the wedge between them is filled.](assets/term-cues/turning-angle.jpg)

> [check 1]
> Where does $R(90^\circ)$ send the arrow $(1,0)$?
> (a) $(-1,0)$  (b) $(0,-1)$  (c) $(0,1)$  (d) $(1,1)$

> [twin 1]
> Where does $R(90^\circ)$ send the arrow $(0,1)$?
> (a) $(-1,0)$  (b) $(1,0)$  (c) $(0,-1)$  (d) $(1,1)$
> Answer: **(a)** From the top a quarter turn against the clock leads to the left.

The first column is the place where $(1,0)$ lands: $(\cos\theta,\sin\theta)$. The second column is a quarter turn further: $(-\sin\theta,\cos\theta)$.

> [check 2]
> A rotation matrix has the first column $(0.6,\,0.8)$. What is its second column?
> (a) $(0.8,\,0.6)$  (b) $(-0.8,\,0.6)$  (c) $(0.8,\,-0.6)$  (d) $(-0.6,\,0.8)$

> [twin 2]
> A rotation matrix has the first column $(0.8,\,-0.6)$. What is its second column?
> (a) $(-0.6,\,0.8)$  (b) $(-0.8,\,0.6)$  (c) $(0.6,\,-0.8)$  (d) $(0.6,\,0.8)$
> Answer: **(d)** From $(\cos\theta,\sin\theta)$ to $(-\sin\theta,\cos\theta)$, with $\sin\theta=-0.6$.

> [check 3]
> Which matrix is a rotation matrix?
> (a) $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$  (b) $\begin{pmatrix}0&1\\1&0\end{pmatrix}$  (c) $\begin{pmatrix}2&0\\0&2\end{pmatrix}$  (d) $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$

> [twin 3]
> Which matrix is a rotation matrix?
> (a) $\begin{pmatrix}-1&0\\0&1\end{pmatrix}$  (b) $\begin{pmatrix}-1&0\\0&-1\end{pmatrix}$  (c) $\begin{pmatrix}1&1\\0&1\end{pmatrix}$  (d) $\begin{pmatrix}1&-1\\1&1\end{pmatrix}$
> Answer: **(b)** It is $R(180^\circ)$. The last one also makes arrows longer.

> [check 4]
> What is $\det R(\theta)$?
> (a) 1  (b) 0  (c) $\cos2\theta$  (d) −1

> [twin 4]
> What is the sum of the two diagonal entries of $R(60^\circ)$?
> (a) 0  (b) $\sqrt3$  (c) 1  (d) 2
> Answer: **(c)** $2\cos60^\circ=1$.

### Turns add up

**Angles add** when one turn follows another: ==$R(\alpha)\,R(\beta)=R(\alpha+\beta)$.== The order does not matter here, although for most matrices it does.

![A fan of two wedges that make one larger wedge.](assets/term-cues/angles-add.jpg)

> [look] Why the angles add
> An arrow of length $r$ in the direction $\qa{\varphi}$ is $(r\cos\qa{\varphi},\ r\sin\qa{\varphi})$. Multiply by $R(\qb{\alpha})$. The upper entry is
> $$r\,(\cos\qb{\alpha}\cos\qa{\varphi}-\sin\qb{\alpha}\sin\qa{\varphi})=r\cos(\qa{\varphi}+\qb{\alpha}).$$
> The lower entry is
> $$r\,(\sin\qb{\alpha}\cos\qa{\varphi}+\cos\qb{\alpha}\sin\qa{\varphi})=r\sin(\qa{\varphi}+\qb{\alpha}).$$
> So the length stays, and the direction grows by $\qb{\alpha}$. A second turn adds its angle in the same way.
> <->
> ![An arrow in the direction phi, and the same arrow turned further by alpha.](assets/setup-turn.png)
> <#>
> The arrow at [[a:20°]] is turned by [[b:70°]]. Now it points to 90°, straight up: $(0,r)$.
>
> **Two turns:** add the angles. **No turn at all:** the angle 0.

> [check 5]
> What is $R(20^\circ)\,R(50^\circ)$?
> (a) $R(1000^\circ)$  (b) $R(30^\circ)$  (c) $R(-30^\circ)$  (d) $R(70^\circ)$

> [twin 5]
> What is $R(80^\circ)\,R(-30^\circ)$?
> (a) $R(110^\circ)$  (b) $R(50^\circ)$  (c) $R(-50^\circ)$  (d) $R(-110^\circ)$
> Answer: **(b)** $80-30=50$.

The **matrix power** is ==the same turn again and again: $R(\theta)^n=R(n\theta)$.==

![Four arrows, each turned a little further than the one before.](assets/term-cues/matrix-power.jpg)

> [check 6]
> What is $R(30^\circ)^4$?
> (a) $R(34^\circ)$  (b) $R(120^\circ)$  (c) $4R(30^\circ)$  (d) $R(60^\circ)$

> [twin 6]
> What is $R(15^\circ)^6$?
> (a) $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$  (b) $\begin{pmatrix}-1&0\\0&-1\end{pmatrix}$  (c) $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$  (d) $\begin{pmatrix}6&0\\0&6\end{pmatrix}$
> Answer: **(a)** $6\cdot15^\circ=90^\circ$, a quarter turn.

A **full turn** ==changes nothing: $R(\theta+360^\circ)=R(\theta)$.== In radians a full turn is $2\pi$.

![A disc with an arrow all the way round.](assets/term-cues/full-turn.jpg)

The **identity matrix** $I$ is ==the turn by 0: it leaves every arrow where it is.== So a full turn is $I$ too.

![A board of nine tiles with a coloured diagonal.](assets/term-cues/identity-matrix.jpg)

> [check 7]
> Which matrix is equal to $R(400^\circ)$?
> (a) $R(4^\circ)$  (b) $R(-40^\circ)$  (c) $R(40^\circ)$  (d) $R(200^\circ)$

> [twin 7]
> Which matrix is equal to $R\!\left(\frac{9\pi}4\right)$?
> (a) $R\!\left(\frac{3\pi}4\right)$  (b) $R\!\left(\frac{5\pi}4\right)$  (c) $R(0)$  (d) $R\!\left(\frac\pi4\right)$
> Answer: **(d)** $\frac{9\pi}4=2\pi+\frac\pi4$.

> [check 8 msq]
> Which powers are equal to $I$?
> (a) $R(60^\circ)^6$  (b) $R(45^\circ)^4$  (c) $R(120^\circ)^3$  (d) $R(90^\circ)^6$

> [twin 8]
> Which powers are equal to $I$?
> (a) $R(90^\circ)^{10}$  (b) $R(180^\circ)^2$  (c) $R(30^\circ)^6$  (d) $R(45^\circ)^{16}$
> Answer: **(b), (d)** The angles are 360° and 720°. The other two stop half a turn too early.

#### Check answers · What the matrix does to an arrow

1. **(c)** The first column: $(\cos90^\circ,\sin90^\circ)$.
2. **(b)** From $(\cos\theta,\sin\theta)$ to $(-\sin\theta,\cos\theta)$.
3. **(d)** It is $R(-90^\circ)$. The first two are mirrors, and the third makes arrows longer.
4. **(a)** $\cos^2\theta+\sin^2\theta=1$.

### Leave out the full turns

The **turn order** $k$ is ==the smallest number of equal turns, at least one, that brings everything back: $R(\theta)^k=I$.== For $\theta=60^\circ$ it is 6.

![A round pie of six equal wedges.](assets/term-cues/turn-order.jpg)

![A disc with six arrows from its centre.](assets/teach-wheel.jpg)

> [see] Angle and order
> | angle | angle | order |
> | --- | --- | --- |
> | $180^\circ$ | $\pi$ | 2 |
> | $120^\circ$ | $\frac{2\pi}3$ | 3 |
> | $90^\circ$ | $\frac\pi2$ | 4 |
> | $60^\circ$ | $\frac\pi3$ | 6 |
> | $45^\circ$ | $\frac\pi4$ | 8 |
> <->
> **Angle times order** is a full turn in every row.
>
> **Not always one turn:** for 80° nine steps are needed, and they go round twice.

> [check 9]
> What is the order of $R(30^\circ)$?
> (a) 6  (b) 12  (c) 30  (d) 3

> [twin 9]
> What is the order of $R(40^\circ)$?
> (a) 40  (b) 8  (c) 9  (d) 18
> Answer: **(c)** $9\cdot40^\circ=360^\circ$.

The **remainder** $r$ is ==what is left of $n$ after all full rounds of $k$ steps: $R^n=R^r$.== With $k=6$: $R^{20}=R^{3\cdot6+2}=R^2$.

![Three full egg boxes and two single balls.](assets/term-cues/remainder.jpg)

> [check 10]
> $R=R(90^\circ)$. What is $R^{103}$?
> (a) $R$  (b) $I$  (c) $R^2$  (d) $R^3$

> [twin 10]
> $R=R(120^\circ)$. What is $R^{50}$?
> (a) $R^2$  (b) $R$  (c) $I$  (d) $-I$
> Answer: **(a)** $50=16\cdot3+2$.

The **inverse turn** ==goes the same way back: $R(\theta)^{-1}=R(-\theta)$.== It is also the last step before a full round: $R^{-1}=R^{k-1}$.

![Two arrows round a disc in opposite directions.](assets/term-cues/inverse-turn.jpg)

> [check 11]
> $R=R(60^\circ)$. Which power is equal to $R^{-1}$?
> (a) $R^3$  (b) $R^6$  (c) $R^5$  (d) $R^2$

> [twin 11]
> $R=R(120^\circ)$. Which matrix is equal to $R^{-1}$?
> (a) $R(60^\circ)$  (b) $R(240^\circ)$  (c) $R(120^\circ)$  (d) $R(300^\circ)$
> Answer: **(b)** $-120^\circ+360^\circ=240^\circ$.

The **transpose turn** says: ==the transpose of a rotation matrix is its inverse, $R^T=R^{-1}$.== Only the two entries with $\sin\theta$ change places, and this turns the sign of the angle.

![A board of four tiles; two of them change places.](assets/term-cues/transpose-turn.jpg)

> [check 12]
> Which matrix is equal to $R(40^\circ)^T$?
> (a) $R(320^\circ)$  (b) $R(140^\circ)$  (c) $R(40^\circ)$  (d) $R(50^\circ)$

> [twin 12]
> What is $R(70^\circ)^T\,R(100^\circ)$?
> (a) $R(170^\circ)$  (b) $R(-30^\circ)$  (c) $I$  (d) $R(30^\circ)$
> Answer: **(d)** $-70+100=30$.

> [check 13]
> What is the order of $R(80^\circ)$?
> (a) 4  (b) 9  (c) 18  (d) 80

> [twin 13]
> What is the order of $R(135^\circ)$?
> (a) 3  (b) 4  (c) 8  (d) 135
> Answer: **(c)** $135k$ must be a multiple of 360, and $8\cdot135=3\cdot360$.

> [graph] wheel The same turn, n times

#### Check answers · Turns add up

5. **(d)** $20+50=70$.
6. **(b)** $4\cdot30=120$.
7. **(c)** $400=360+40$.
8. **(a), (c)** Both make 360°. $R(45^\circ)^4$ is half a turn, and $R(90^\circ)^6$ is one and a half turns.

## Practice

1. [MCQ] $M=\begin{pmatrix}\frac12&-\frac{\sqrt3}2\\ \frac{\sqrt3}2&\frac12\end{pmatrix}$. Which matrix is equal to $M^{100}$?
   (A) $M$
   (B) $-M$
   (C) $M^{-1}$
   (D) $I$
   Answer: B
   Hint: Read the angle from the first column and find the order. Then only the remainder counts.
   Solution: **Angle.** $\cos\theta=\frac12$ and $\sin\theta=\frac{\sqrt3}2$: $\theta=60^\circ$, so the order is 6. **Remainder.** $100=16\cdot6+4$:
   $$M^{100}=M^4=M^3\cdot M.$$
   **Half a turn.** $M^3=R(180^\circ)=-I$, so $M^4=-M$. Answer **(B)**.
1b. [MCQ] $M=\frac1{\sqrt2}\begin{pmatrix}1&-1\\1&1\end{pmatrix}$. Which matrix is equal to $M^{100}$?
   (A) $I$
   (B) $M$
   (C) $-I$
   (D) $M^{-1}$
   Answer: C
   Solution: **Angle.** Both entries of the first column are $\frac1{\sqrt2}$: $\theta=45^\circ$, order 8. **Remainder.** $100=12\cdot8+4$. **Half a turn.** $M^4=R(180^\circ)=-I$. Answer **(C)**.
2. [NAT] The smallest whole number $n\ge1$ with $R(50^\circ)^n=I$ is ______ .
   Answer: 36
   Hint: The total angle must be a whole number of full turns. Cancel the common factor of 50 and 360.
   Solution: **Condition.** $50n=360m$ with a whole number $m$. **Cancel 10.** $5n=36m$. **Smallest $n$.** 5 and 36 have no common factor, so $n$ must be a multiple of 36:
   $$n=\mathbf{36},\quad\text{with }m=5\text{ full turns}.$$
2b. [NAT] The smallest whole number $n\ge1$ with $R(100^\circ)^n=I$ is ______ .
   Answer: 18
   Solution: **Condition.** $100n=360m$. **Cancel 20.** $5n=18m$. **Smallest $n$.** $\mathbf{18}$, with 5 full turns.
3. [MSQ] $M=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. Which statements are correct?
   (A) $M^2=-I$
   (B) $M^{50}=I$
   (C) $M^T=M^3$
   (D) $M^{-1}=-M$
   Answer: A, C, D
   Hint: Find the angle. Write every matrix in the statements as a turn and compare the angles.
   Solution: **Angle.** $M=R(90^\circ)$, order 4. **(A)** $M^2=R(180^\circ)=-I$: right. **(B)** $50=12\cdot4+2$, so $M^{50}=M^2=-I$: wrong. **(C)** $M^T=M^{-1}=M^3$: right. **(D)** $-M=M^2\cdot M=M^3=M^{-1}$: right. Answer **(A), (C), (D)**.
3b. [MSQ] $M=R(120^\circ)$. Which statements are correct?
   (A) $M^T=M$
   (B) $M^{30}=I$
   (C) $M+M^2=I$
   (D) $M^{-1}=M^2$
   Answer: B, D
   Solution: **Order.** $3\cdot120^\circ=360^\circ$: 3. **(A)** $M^T=M^{-1}=M^2$, not $M$: wrong. **(B)** 30 is a multiple of 3: right. **(C)** The entry at the upper left of $M+M^2$ is $-\frac12-\frac12=-1$: wrong. **(D)** Right. Answer **(B), (D)**.
4. [NAT] $M=R(60^\circ)$ and $S=I+M+M^2+\dots+M^{20}$. The entry of $S$ in row 1, column 1 is ______ .
   Answer: 1
   Hint: What is the sum of all turns of one full round? Then count how many matrices are left over.
   Solution: **One full round is 0.** The six arrows of a full round point in six even directions and cancel:
   $$I+M+M^2+M^3+M^4+M^5=0.$$
   ![Six equal arrows, one after the other, close to a six-sided figure and end where they began.](assets/sol-hexagon.png)
   **Left over.** There are 21 matrices, and $21=3\cdot6+3$, so $S=I+M+M^2$. **Entry.** $\cos0^\circ+\cos60^\circ+\cos120^\circ=1+\frac12-\frac12=\mathbf{1}$.
4b. [NAT] $M=R(90^\circ)$ and $S=I+M+M^2+\dots+M^9$. The entry of $S$ in row 1, column 2 is ______ .
   Answer: -1
   Solution: **One full round is 0.** $I+M+M^2+M^3=0$. **Left over.** There are 10 matrices, and $10=2\cdot4+2$, so $S=I+M$. **Entry.** $0+(-1)=\mathbf{-1}$.

#### Check answers · Leave out the full turns

9. **(b)** $12\cdot30^\circ=360^\circ$.
10. **(d)** $103=25\cdot4+3$.
11. **(c)** One step before the full round of 6.
12. **(a)** $-40^\circ+360^\circ=320^\circ$.
13. **(b)** $80k$ must be a multiple of 360, and $9\cdot80=2\cdot360$.
