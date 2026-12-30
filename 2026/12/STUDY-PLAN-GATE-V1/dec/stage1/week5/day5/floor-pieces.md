# The floor cuts a line into unit pieces

## Previous-year question

For $x\in\mathbb R$, the floor function is denoted by $f(x)=\lfloor x\rfloor$ and defined as follows

$$\lfloor x\rfloor=k,\quad k\le x<k+1,$$

where $k$ is an integer. Let $Y=\lfloor X\rfloor$, where $X$ is an exponentially distributed random variable with mean $\frac1{\ln10}$, where $\ln$ denotes natural logarithm. For any positive integer $\ell$, one can write the probability of the event $Y=\ell$ as follows

$$P(Y=\ell)=q^{\ell}(1-q)$$

The value of $q$ is

- (A) 0.1
- (B) 0.01
- (C) 0.5
- (D) 0.434

## Reading

### Go down to the next whole number

The **floor function** $\lfloor x\rfloor$ gives ==the largest whole number that is not above $x$.== So $\lfloor2.7\rfloor=2$ and $\lfloor5\rfloor=5$. For negative numbers it also goes down: $\lfloor-1.3\rfloor=-2$.

![A ball above a step; an arrow goes down to the step.](assets/term-cues/floor-function.jpg)

> [check 1]
> What is $\lfloor-2.4\rfloor$?
> (a) −2  (b) −3  (c) 2  (d) −4

> [twin 1]
> What is $\lfloor-0.5\rfloor$?
> (a) 0  (b) −2  (c) −1  (d) 1
> Answer: **(c)** The floor goes down, and the next whole number below −0.5 is −1.

A **unit piece** is ==all $x$ with the same floor: $\lfloor x\rfloor=k$ means $k\le x<k+1$.== The left end belongs to the piece, the right end belongs to the next one. So the floor cuts the whole line into pieces of length 1.

![A bar cut into five equal pieces.](assets/term-cues/unit-piece.jpg)

> [check 2]
> For which $x$ is $\lfloor x\rfloor=4$?
> (a) $3<x\le4$  (b) $4<x\le5$  (c) $4\le x\le5$  (d) $4\le x<5$

> [twin 2]
> For which $x$ is $\lfloor x\rfloor=-2$?
> (a) $-2\le x<-1$  (b) $-3<x\le-2$  (c) $-3\le x<-2$  (d) $-2<x\le-1$
> Answer: **(a)** The piece starts at −2 and goes up to −1, and −1 itself is not in it.

At every whole number there is a **jump**: ==from the left the limit is $k-1$, but the value at $k$ is $k$.== The two one-sided limits differ, so $\lfloor x\rfloor$ is not continuous there. Between two whole numbers it is constant and continuous.

![Two steps; an arrow goes up between them.](assets/term-cues/jump.jpg)

> [check 3]
> What is $\lim_{x\to3^-}\lfloor x\rfloor$?
> (a) 2  (b) 3  (c) 4  (d) 0

> [twin 3]
> What is $\lim_{x\to5^+}\lfloor x\rfloor$?
> (a) 4  (b) 5  (c) 6  (d) 0
> Answer: **(b)** Just to the right of 5, for example at 5.01, the floor is 5.

> [check 4]
> At which point is $\lfloor x\rfloor$ continuous?
> (a) $x=0$  (b) $x=-1$  (c) $x=2.5$  (d) $x=7$

> [twin 4]
> At which point is $\lfloor x\rfloor$ not continuous?
> (a) $x=0.5$  (b) $x=-1.5$  (c) $x=3.9$  (d) $x=-2$
> Answer: **(d)** Only at whole numbers there is a jump, and −2 is a whole number.

### The chance of one piece

A **probability density** is ==a curve $f(x)\ge0$ whose area over a piece is the probability of that piece.== The exponential one is $f(x)=\lambda e^{-\lambda x}$ for $x\ge0$ and 0 for $x<0$.

![A curve with one strip below it.](assets/term-cues/probability-density.jpg)

The **rate** $\lambda$ says ==how fast the curve falls; the mean is $\frac1\lambda$.== A large rate means a small mean.

![Two falling curves, one of them steep.](assets/term-cues/rate.jpg)

> [check 5]
> An exponential variable has mean 4. What is its rate?
> (a) $\frac14$  (b) $4$  (c) $e^{-4}$  (d) $\frac12$

> [twin 5]
> An exponential variable has rate 5. What is its mean?
> (a) $5$  (b) $e^{-5}$  (c) $\frac15$  (d) $25$
> Answer: **(c)** The mean is one divided by the rate.

The **tail** is ==the probability of being at least $a$: $P(X\ge a)=\int_a^\infty\lambda e^{-\lambda x}\,dx=e^{-\lambda a}$.== At $a=0$ it is 1.

![A falling curve; the part to the right is coloured.](assets/term-cues/tail.jpg)

> [check 6]
> $X$ is exponential with rate 2. What is $P(X\ge3)$?
> (a) $e^{-3}$  (b) $1-e^{-6}$  (c) $2e^{-6}$  (d) $e^{-6}$

> [twin 6]
> $X$ is exponential with rate 3. What is $P(X<2)$?
> (a) $e^{-6}$  (b) $1-e^{-6}$  (c) $1-e^{-2}$  (d) $3e^{-6}$
> Answer: **(b)** The tail from 2 is $e^{-3\cdot2}$, and the rest is on the left.

The **piece probability** is ==$P(\lfloor X\rfloor=k)=P(k\le X<k+1)$: the tail from $k$ minus the tail from $k+1$.==

![Falling bars; the second bar is coloured.](assets/term-cues/piece-probability.jpg)

![A falling curve; below it five bars that get lower.](assets/teach-curve-to-bars.jpg)

> [look] From the curve to one piece
> Let $X$ be exponential with the rate $\qb{\lambda}$, and let $\qa{k}\ge0$ be a whole number. The floor of $X$ is $\qa{k}$ exactly when $X$ lies in the piece from $\qa{k}$ to $\qa{k}+1$. The area over this piece is a difference of two tails:
> $$P(\lfloor X\rfloor=\qa{k})=e^{-\qb{\lambda}\qa{k}}-e^{-\qb{\lambda}(\qa{k}+1)}.$$
> The second tail is the first one times $e^{-\qb{\lambda}}$. Call this factor $\qc{r}$ and take out the common part:
> $$P(\lfloor X\rfloor=\qa{k})=e^{-\qb{\lambda}\qa{k}}\,(1-\qc{r})=\qc{r}^{\,\qa{k}}\,(1-\qc{r}).$$
> <->
> ![A falling curve over the pieces from 0 to 6; the area from 3 to 4 is coloured.](assets/setup-piece.png)
> <#>
> Rate [[b:0.5]], piece [[a:3]]: the factor is $\qc{r}=e^{-0.5}=0.6065$, and $e^{-1.5}-e^{-2}=0.2231-0.1353=0.0878$. The short form gives the same: $0.2231\cdot(1-0.6065)=0.0878$.
>
> One **number** [[c:r]] is enough for all pieces. It depends only on the **rate**.

> [check 7]
> $X$ is exponential with rate 1. What is $P(\lfloor X\rfloor=2)$?
> (a) $e^{-2}$  (b) $e^{-2}-e^{-3}$  (c) $e^{-3}$  (d) $1-e^{-2}$

> [twin 7]
> $X$ is exponential with rate 2. What is $P(\lfloor X\rfloor=1)$?
> (a) $e^{-2}-e^{-4}$  (b) $e^{-1}-e^{-2}$  (c) $e^{-2}$  (d) $1-e^{-2}$
> Answer: **(a)** The piece goes from 1 to 2. The tails are $e^{-2\cdot1}$ and $e^{-2\cdot2}$.

> [check 8 msq]
> $X$ is exponential with rate 1, and $Y=\lfloor X\rfloor$. Which statements are true?
> (a) $P(Y=0)=1-e^{-1}$  (b) $P(Y=1)=P(1\le X<2)$  (c) $P(Y=1)>P(Y=0)$  (d) $P(Y=1)=P(X=1)$

> [twin 8]
> $X$ is exponential with rate 1, and $Y=\lfloor X\rfloor$. Which statements are true?
> (a) $P(Y\ge2)=P(X\ge2)$  (b) $P(Y\ge2)=P(X\ge3)$  (c) $P(Y=2)=0$  (d) $P(Y\le1)=P(X<2)$
> Answer: **(a), (d)** The floor is at least 2 exactly when $X$ is at least 2, and at most 1 exactly when $X$ is below 2.

#### Check answers · Go down to the next whole number

1. **(b)** The floor goes down, and the next whole number below −2.4 is −3.
2. **(d)** The left end 4 belongs to the piece, the right end 5 does not.
3. **(a)** Just to the left of 3, for example at 2.99, the floor is 2.
4. **(c)** Between two whole numbers the floor is constant. At 0, −1 and 7 there is a jump.

### The same factor again and again

> [see] Pieces for three rates
> | piece $k$ | $r=\frac12$ | $r=\frac13$ | $r=\frac14$ |
> | --- | --- | --- | --- |
> | 0 | $\frac12$ | $\frac23$ | $\frac34$ |
> | 1 | $\frac14$ | $\frac29$ | $\frac3{16}$ |
> | 2 | $\frac18$ | $\frac2{27}$ | $\frac3{64}$ |
> <->
> **Top row:** $1-r$.
>
> **One row down:** multiply by $r$.
>
> **A column together:** all pieces add to 1.

The probabilities of the pieces have a **constant ratio**: ==each one is the one before times $r=e^{-\lambda}$.== So it does not matter at which piece you start.

![Four squares, each half as high as the one before.](assets/term-cues/constant-ratio.jpg)

The **log undo** makes $r$ simple: ==$e^{\ln a}=a$, so $e^{-\ln a}=\frac1a$.== A rate such as $\ln7$ looks unusual, but it gives a plain fraction.

![An arrow to the right and an arrow back.](assets/term-cues/log-undo.jpg)

> [graph] floor Density and piece probability

> [check 9]
> The rate is $\lambda=\ln3$. What is $e^{-\lambda}$?
> (a) $-3$  (b) $-\frac13$  (c) $\frac13$  (d) $3$

> [twin 9]
> The rate is $\lambda=2\ln3$. What is $e^{-\lambda}$?
> (a) $\frac16$  (b) $\frac13$  (c) $-9$  (d) $\frac19$
> Answer: **(d)** $2\ln3=\ln9$, so $e^{-\ln9}=\frac19$.

> [check 10]
> $Y=\lfloor X\rfloor$, and $X$ has rate $\lambda$. What is $\frac{P(Y=4)}{P(Y=3)}$?
> (a) $e^{-4\lambda}$  (b) $\frac43$  (c) $1-e^{-\lambda}$  (d) $e^{-\lambda}$

> [twin 10]
> $Y=\lfloor X\rfloor$, and $X$ has rate $\lambda$. What is $\frac{P(Y=5)}{P(Y=3)}$?
> (a) $e^{-2\lambda}$  (b) $e^{-\lambda}$  (c) $e^{-5\lambda}$  (d) $\frac53$
> Answer: **(a)** Two pieces further means the factor $e^{-\lambda}$ twice.

> [check 11]
> $P(Y=k)=\left(\frac12\right)^k\cdot\frac12$ for $k=0,1,2,\dots$ What is $P(Y\ge3)$?
> (a) $\frac18$  (b) $\frac1{16}$  (c) $\frac38$  (d) $\frac78$

> [twin 11]
> $P(Y=k)=\left(\frac13\right)^k\cdot\frac23$ for $k=0,1,2,\dots$ What is $P(Y\ge2)$?
> (a) $\frac2{27}$  (b) $\frac13$  (c) $\frac19$  (d) $\frac89$
> Answer: **(c)** Take away the pieces 0 and 1: $1-\frac23-\frac29=\frac19$. This is $r^2$.

> [check 12]
> $X$ has the rate $\ln5$, and $Y=\lfloor X\rfloor$. What is $P(Y=0)$?
> (a) $\frac15$  (b) $\frac1{25}$  (c) $\frac45$  (d) $1$

> [twin 12]
> $X$ has the rate $\ln4$, and $Y=\lfloor X\rfloor$. What is $P(Y=1)$?
> (a) $\frac14$  (b) $\frac3{16}$  (c) $\frac1{16}$  (d) $\frac34$
> Answer: **(b)** $r=\frac14$, so $r(1-r)=\frac14\cdot\frac34$.

> [check 13]
> $Y=\lfloor X\rfloor$, and $P(Y=1)$ is half of $P(Y=0)$. What is the rate of $X$?
> (a) $\frac12$  (b) $\ln2$  (c) $2$  (d) $\frac1{\ln2}$

> [twin 13]
> $Y=\lfloor X\rfloor$, and $P(Y=0)=\frac23$. What is the rate of $X$?
> (a) $\frac23$  (b) $\ln2$  (c) $\ln\frac32$  (d) $\ln3$
> Answer: **(d)** $1-r=\frac23$, so $r=\frac13=e^{-\ln3}$.

#### Check answers · The chance of one piece

5. **(a)** The rate is one divided by the mean.
6. **(d)** The tail is $e^{-\lambda a}=e^{-2\cdot3}$.
7. **(b)** The piece goes from 2 to 3: the tail from 2 minus the tail from 3.
8. **(a), (b)** The pieces get less and less probable, so (c) is false. A single point has the area 0, so $P(X=1)=0$ and (d) is false.

## Practice

1. [NAT] $X$ is exponential with mean $\frac1{\ln8}$, and $Y=\lfloor X\rfloor$. Then $P(Y=1)$ is ______ . (Round off to three decimal places)
   Answer: 0.109
   Hint: First find the rate from the mean, then the factor from one piece to the next.
   Solution: **Rate.** One divided by the mean: $\lambda=\ln8$. **Factor.** $r=e^{-\ln8}=\frac18$. **Piece 1.** The tail from 1 minus the tail from 2:
   $$P(Y=1)=r\,(1-r)=\tfrac18\cdot\tfrac78=\tfrac7{64}=\mathbf{0.109}.$$
1b. [NAT] $X$ is exponential with mean $\frac1{\ln5}$, and $Y=\lfloor X\rfloor$. Then $P(Y=2)$ is ______ . (Round off to three decimal places)
   Answer: 0.032
   Solution: **Rate.** $\lambda=\ln5$. **Factor.** $r=\frac15$. **Piece 2.** $\frac1{25}\cdot\frac45=\frac4{125}=\mathbf{0.032}$.
2. [NAT] The value of $\int_0^4\lfloor x\rfloor\,dx$ is ______ .
   Answer: 6
   Hint: The floor is constant between two whole numbers. Cut the integral at the whole numbers.
   Solution: **Cut.** At 1, 2 and 3. **Pieces.** On each piece the area is a rectangle of the width 1, and its height is the floor.
   ![Four steps from 0 to 4; the rectangles below them have the areas 0, 1, 2 and 3.](assets/sol-steps.png)
   **Sum.** Add the four rectangles:
   $$0+1+2+3=\mathbf{6}.$$
2b. [NAT] The value of $\int_{-2}^{4}\lfloor x\rfloor\,dx$ is ______ .
   Answer: 3
   Solution: **Cut.** At every whole number. **Pieces.** The values are −2, −1, 0, 1, 2 and 3, each over the length 1. **Sum.** The −2 and the −1 cancel 2 and 1, and 0 adds nothing: $\mathbf{3}$.
3. [MCQ] $X$ is exponential with rate $\ln3$. What is the probability that $\lfloor X\rfloor$ is even?
   (A) $\frac12$
   (B) $\frac23$
   (C) $\frac34$
   (D) $\frac14$
   Answer: C
   Hint: Compare each odd piece with the even piece before it. All pieces together give 1.
   Solution: **Factor.** $r=e^{-\ln3}=\frac13$. **Pairs of pieces.** The pieces 1, 3, 5, … are the pieces 0, 2, 4, … times $\frac13$. So the odd pieces have together $\frac13$ of the probability $E$ of the even pieces. **All pieces.** Even and odd together give 1:
   $$E+\tfrac13E=1,\qquad E=\tfrac34.$$
   Answer **(C)**.
3b. [MCQ] $X$ is exponential with rate $\ln2$. What is the probability that $\lfloor X\rfloor$ is odd?
   (A) $\frac13$
   (B) $\frac12$
   (C) $\frac23$
   (D) $\frac14$
   Answer: A
   Solution: **Factor.** $r=e^{-\ln2}=\frac12$. **Pairs of pieces.** The odd pieces have together $\frac12$ of the probability $E$ of the even pieces. **All pieces.** $E+\frac12E=1$, so $E=\frac23$, and the odd pieces have the rest: $\frac13$. Answer **(A)**.
4. [MSQ] Let $f(x)=x-\lfloor x\rfloor$ for real $x$. Which statements are correct?
   (A) $f(x+1)=f(x)$ for every $x$
   (B) $0\le f(x)<1$ for every $x$
   (C) $f$ is continuous at $x=2$
   (D) $f(-0.25)=0.25$
   Answer: A, B
   Hint: $f(x)$ is the distance from $x$ to the left end of its piece. Test each statement inside a piece and at a whole number.
   Solution: **(A)** Both parts grow by 1: right. **(B)** $f$ is the distance to the left end of the piece: right. **(C)** From the left the limit is 1, but $f(2)=0$: wrong. **(D)** $-0.25-(-1)=0.75$: wrong. Answer **(A), (B)**.
4b. [MSQ] Let $g(x)=\lfloor x\rfloor+\lfloor-x\rfloor$ for real $x$. Which statements are correct?
   (A) $g(3)=0$
   (B) $g(2.5)=-1$
   (C) $g$ is continuous at $x=0$
   (D) $\lim_{x\to0}g(x)=-1$
   Answer: A, B, D
   Solution: **(A)** $3+(-3)=0$: right. **(B)** $2+(-3)=-1$: right. **(D)** Close to 0, but not at 0, $g$ is always $-1$: right. **(C)** $g(0)=0$ is not this limit: wrong. Answer **(A), (B), (D)**.

#### Check answers · The same factor again and again

9. **(c)** $e^{\ln3}=3$, and the minus sign turns it into $\frac13$.
10. **(d)** One piece further means one more factor $e^{-\lambda}$.
11. **(a)** Take away the pieces 0, 1 and 2: $1-\frac12-\frac14-\frac18=\frac18$. This is $r^3$.
12. **(c)** $r=\frac15$, and $1-r=\frac45$.
13. **(b)** The ratio is $e^{-\lambda}=\frac12$, so $\lambda=\ln2$.
