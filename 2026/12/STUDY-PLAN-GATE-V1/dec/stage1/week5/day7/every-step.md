# Take the derivative again and again

## Previous-year question

Let $f(x)=\dfrac{e^x-e^{-x}}{2}$, $x\in\mathbb R$. Let $f^{(k)}(a)$ denote the $k^{th}$ derivative of $f$ evaluated at $a$. What is the value of $f^{(10)}(0)$? (Note: ! denotes factorial)

- (A) 0
- (B) 1
- (C) $\frac1{10!}$
- (D) $\frac2{10!}$

## Reading

### One step after the other

The **exponential derivative** is easy: ==$e^x$ is its own derivative, and $(e^{ax})'=a\,e^{ax}$.== Each derivative only puts one more factor $a$ in front.

![Two equal rising curves and an arrow from the first to the second.](assets/term-cues/exponential-derivative.jpg)

> [check 1]
> $f(x)=3e^x$. What is $f'(0)$?
> (a) 0  (b) 1  (c) 3  (d) $e$

> [twin 1]
> $f(x)=5e^x$. What is $f'(0)$?
> (a) 1  (b) 0  (c) $5e$  (d) 5
> Answer: **(d)** $f'(x)=5e^x$, and $e^0=1$.

The **sign factor** of $e^{-x}$ is −1: ==every derivative of $e^{-x}$ turns the sign once.== After an even number of steps the sign is plus again.

![A coin, and the same coin turned over.](assets/term-cues/sign-factor.jpg)

> [check 2]
> $f(x)=e^{-x}$. What is the third derivative?
> (a) $-e^{-x}$  (b) $e^{-x}$  (c) $-3e^{-x}$  (d) $3e^{-x}$

> [twin 2]
> $f(x)=e^{-x}$. What is the fourth derivative?
> (a) $-e^{-x}$  (b) $e^{-x}$  (c) $-4e^{-x}$  (d) $4e^{-x}$
> Answer: **(b)** Four sign changes cancel.

The **nth derivative** $f^{(n)}$ is ==the result of taking the derivative $n$ times.== For $f(x)=e^{ax}$ it is $a^n e^{ax}$, so $f^{(n)}(0)=a^n$. For a sum, take the derivative of each part.

![Five steps going down, and a ball on the lowest one.](assets/term-cues/nth-derivative.jpg)

> [check 3]
> $f(x)=e^{2x}$. What is $f^{(5)}(0)$?
> (a) 10  (b) 32  (c) 25  (d) 2

> [twin 3]
> $f(x)=e^{-2x}$. What is $f^{(3)}(0)$?
> (a) 8  (b) −6  (c) −2  (d) −8
> Answer: **(d)** $(-2)^3=-8$.

> [check 4]
> $f(x)=e^{3x}-e^x$. What is $f^{(4)}(0)$?
> (a) 2  (b) 12  (c) 81  (d) 80

> [twin 4]
> $f(x)=e^{2x}+e^{-x}$. What is $f^{(3)}(0)$?
> (a) 7  (b) 9  (c) 8  (d) 5
> Answer: **(a)** $2^3+(-1)^3=8-1$.

### Two curves that change places

The **hyperbolic pair** is made of $e^x$ and $e^{-x}$: ==$\sinh x$ is half of their difference, $\cosh x$ is half of their sum.==

![Two curves that cross; one is the mirror image of the other.](assets/term-cues/hyperbolic-pair.jpg)

The **hyperbolic cosine** is ==$\cosh x=\frac{e^x+e^{-x}}2$, a curve like a hanging chain.== Its lowest point is at $x=0$.

![A chain between two posts; its lowest point is marked.](assets/term-cues/hyperbolic-cosine.jpg)

> [check 5]
> What is $\cosh0$?
> (a) 0  (b) $\frac12$  (c) 1  (d) 2

> [twin 5]
> What is $\cosh x+\sinh x$?
> (a) 1  (b) $e^x$  (c) $e^{-x}$  (d) $2e^x$
> Answer: **(b)** The two parts with $e^{-x}$ cancel, and the two halves of $e^x$ make one whole.

A **derivative cycle** is ==a list of derivatives that begins again after a fixed number of steps.== For the hyperbolic pair it has two steps, for $\sin x$ four: $\cos x$, $-\sin x$, $-\cos x$, and then $\sin x$ again.

![Two houses in one closed loop of two arrows.](assets/term-cues/derivative-cycle.jpg)

![Two stations and two arrows, one there and one back.](assets/teach-loop.jpg)

> [look] Why the pair changes places
> Write one of the two as two halves:
> $$\cosh x=\tfrac12\qa{e^x}+\tfrac12\qb{e^{-x}}.$$
> The derivative keeps the first half and turns the sign of the second half:
> $$(\cosh x)'=\tfrac12\qa{e^x}-\tfrac12\qb{e^{-x}}=\sinh x.$$
> One more step turns the sign of the second half back:
> $$(\cosh x)''=\tfrac12\qa{e^x}+\tfrac12\qb{e^{-x}}=\cosh x.$$
> <->
> ![A strip of steps: the first half always has a plus sign, the second half has plus, minus, plus, minus.](assets/setup-signs.png)
> <#>
> At $x=1$: $\frac12\cdot\qa{2.72}+\frac12\cdot\qb{0.37}=1.54$, and the slope there is $\frac12\cdot\qa{2.72}-\frac12\cdot\qb{0.37}=1.18$.
>
> **Odd number of steps:** the other curve. **Even number of steps:** the same curve.

> [check 6]
> What is the third derivative of $\cosh x$?
> (a) $\cosh x$  (b) $-\sinh x$  (c) $-\cosh x$  (d) $\sinh x$

> [twin 6]
> What is the sixth derivative of $\cosh x$?
> (a) $\cosh x$  (b) $-\sinh x$  (c) $-\cosh x$  (d) $\sinh x$
> Answer: **(a)** Six steps are three full cycles of two.

> [check 7]
> What is the fifth derivative of $\sin x$?
> (a) $\cos x$  (b) $\sin x$  (c) $-\cos x$  (d) $-\sin x$

> [twin 7]
> What is the sixth derivative of $\cos x$?
> (a) $\cos x$  (b) $\sin x$  (c) $-\cos x$  (d) $-\sin x$
> Answer: **(c)** Four steps change nothing, and two more steps turn the sign.

> [check 8 msq]
> $f(x)=\cosh x$. Which statements are correct?
> (a) $f''(x)=f(x)$  (b) $f^{(4)}(0)=1$  (c) $f^{(4)}(0)=4$  (d) $f^{(3)}(x)=f(x)$

> [twin 8]
> $g(x)=\sin x$. Which statements are correct?
> (a) $g^{(4)}(x)=g(x)$  (b) $g^{(2)}(x)=g(x)$  (c) $g^{(3)}(0)=1$  (d) $g^{(8)}(x)=g(x)$
> Answer: **(a), (d)** The cycle has four steps. $g^{(2)}=-g$, and $g^{(3)}(0)=-\cos0=-1$.

#### Check answers · One step after the other

1. **(c)** $f'(x)=3e^x$, and $e^0=1$.
2. **(a)** Three sign changes leave a minus.
3. **(b)** $2^5=32$.
4. **(d)** $3^4-1^4=81-1$.

### Read the value at zero

An **even function** has ==$f(-x)=f(x)$: the left side is the mirror image of the right side.==

![A valley with a mirror line in its middle.](assets/term-cues/even-function.jpg)

An **odd function** has ==$f(-x)=-f(x)$, and this forces $f(0)=0$.== The derivative of an even function is odd, and the derivative of an odd function is even.

![An S-shaped curve through one dot in the centre.](assets/term-cues/odd-function.jpg)

> [check 9]
> Which function is odd?
> (a) $x^2$  (b) $x^3+x$  (c) $\cosh x$  (d) $x+1$

> [twin 9]
> Which function is even?
> (a) $x^3$  (b) $\sin x$  (c) $x\sin x$  (d) $e^x$
> Answer: **(c)** Two sign changes cancel: $(-x)\sin(-x)=x\sin x$.

> [see] Derivatives at 0
> | $n$ | 0 | 1 | 2 | 3 | 4 |
> | --- | --- | --- | --- | --- | --- |
> | $e^x$ | 1 | 1 | 1 | 1 | 1 |
> | $\cosh x$ | 1 | 0 | 1 | 0 | 1 |
> | $\cos x$ | 1 | 0 | −1 | 0 | 1 |
> <->
> **Even functions** have a 0 at every odd step.
>
> **The row repeats:** after 1, 2 or 4 steps it begins again.

> [check 10]
> $f$ is even, and all its derivatives exist. Which value is surely 0?
> (a) $f(0)$  (b) $f^{(2)}(0)$  (c) $f^{(3)}(0)$  (d) $f^{(4)}(0)$

> [twin 10]
> $f$ is odd, and all its derivatives exist. Which value is surely 0?
> (a) $f^{(1)}(0)$  (b) $f^{(3)}(0)$  (c) $f(1)$  (d) $f^{(2)}(0)$
> Answer: **(d)** Two steps lead from odd to even and back to odd.

> [graph] slopes A curve and its derivative

A **power series** writes a function as ==$f(x)=c_0+c_1x+c_2x^2+c_3x^3+\dots$== For $e^x$ the coefficients are $c_n=\frac1{n!}$.

![Four blocks in a row, each smaller than the one before.](assets/term-cues/power-series.jpg)

The **factorial undo** says: ==$f^{(n)}(0)=n!\,c_n$.== After $n$ derivatives the term $c_nx^n$ has become the number $n!\,c_n$. Smaller powers are gone, and larger ones still have an $x$.

![A stack of plates; a hook lifts the top one off.](assets/term-cues/factorial-undo.jpg)

> [check 11]
> $f(x)=1+2x+5x^2+\dots$ What is $f^{(2)}(0)$?
> (a) 10  (b) 5  (c) 2  (d) 20

> [twin 11]
> $f(x)=x+4x^3+\dots$ What is $f^{(3)}(0)$?
> (a) 4  (b) 24  (c) 12  (d) 64
> Answer: **(b)** $3!\cdot4=24$.

> [check 12]
> $f(x)=x\,e^x$. What is $f^{(3)}(0)$?
> (a) $\frac12$  (b) 1  (c) 6  (d) 3

> [twin 12]
> $f(x)=x^2e^x$. What is $f^{(4)}(0)$?
> (a) 12  (b) $\frac12$  (c) 24  (d) 4
> Answer: **(a)** The coefficient of $x^4$ is $\frac1{2!}$, and $4!\cdot\frac12=12$.

> [check 13]
> $f(x)=e^{x^2}$. What is $f^{(4)}(0)$?
> (a) 4  (b) 12  (c) $\frac12$  (d) 0

> [twin 13]
> $f(x)=\frac1{1-x}=1+x+x^2+\dots$ What is $f^{(5)}(0)$?
> (a) 1  (b) 5  (c) 120  (d) 24
> Answer: **(c)** Every coefficient is 1, so it is $5!$.

#### Check answers · Two curves that change places

5. **(c)** $\frac{1+1}2=1$.
6. **(d)** An odd number of steps gives the other curve. There is never a minus.
7. **(a)** Four steps change nothing, and one more step gives $\cos x$.
8. **(a), (b)** Two steps are a full cycle, so $f^{(4)}(0)=\cosh0=1$, and $f^{(3)}=\sinh x$.

## Practice

1. [MCQ] $f(x)=\dfrac{e^{3x}+e^{-3x}}2$. What is $f^{(4)}(0)$?
   (A) 0
   (B) 3
   (C) 12
   (D) 81
   Answer: D
   Hint: Take the derivative of each half alone. Each step puts one factor in front; count the signs.
   Solution: **First half.** Four steps give the factor $3^4=81$. **Second half.** Four steps give $(-3)^4=81$. **At 0.** Both exponentials are 1:
   $$f^{(4)}(0)=\frac{81+81}2=81.$$
   Answer **(D)**.
1b. [MCQ] $f(x)=\dfrac{e^{2x}-e^{-2x}}2$. What is $f^{(5)}(0)$?
   (A) 0
   (B) 32
   (C) 10
   (D) 16
   Answer: B
   Solution: **First half.** $2^5=32$. **Second half.** $-(-2)^5=32$. **At 0.** $\frac{32+32}2=32$. Answer **(B)**.
2. [NAT] $f(x)=x^2\cosh x$. The value of $f^{(6)}(0)$ is ______ .
   Answer: 30
   Hint: Six derivatives of a product are long. Use the power series of the second factor and undo a factorial.
   Solution: **Series.** $\cosh x$ has only even powers: $1+\frac{x^2}{2!}+\frac{x^4}{4!}+\dots$ **Multiply by $x^2$.** The term with $x^6$ comes from $\frac{x^4}{4!}$.
   ![The powers of the series of cosh x, each moved up by two places; the term with x to the 6 is marked.](assets/sol-shift.png)
   **Undo.** Its coefficient is $\frac1{4!}$:
   $$f^{(6)}(0)=\frac{6!}{4!}=6\cdot5=\mathbf{30}.$$
2b. [NAT] $f(x)=x\sin x$. The value of $f^{(4)}(0)$ is ______ .
   Answer: -4
   Solution: **Series.** $\sin x=x-\frac{x^3}{3!}+\dots$ **Multiply by $x$.** The coefficient of $x^4$ is $-\frac1{3!}$. **Undo.** $4!\cdot\left(-\frac1{3!}\right)=\mathbf{-4}$.
3. [NAT] $f(x)=3\sin x+2\cosh x+e^{-x}$. The value of $f^{(11)}(0)$ is ______ .
   Answer: -4
   Hint: Each part has its own cycle. Find for each one how many steps are left after the full cycles.
   Solution: **Part 1.** The cycle of $\sin x$ has 4 steps, and $11=2\cdot4+3$. The third derivative is $-\cos x$, so this part gives $-3$. **Part 2.** The cycle has 2 steps, and 11 is odd: $2\sinh0=0$. **Part 3.** Eleven sign changes: $-1$. **Sum.**
   $$-3+0-1=\mathbf{-4}.$$
3b. [NAT] $f(x)=3\sin x+2\cosh x+e^{-x}$. The value of $f^{(12)}(0)$ is ______ .
   Answer: 3
   Solution: **Part 1.** Twelve steps are three full cycles: $3\sin0=0$. **Part 2.** An even number of steps: $2\cosh0=2$. **Part 3.** Twelve sign changes: $+1$. **Sum.** $\mathbf{3}$.
4. [MSQ] A function has $f''(x)=f(x)$ for every $x$, with $f(0)=1$ and $f'(0)=0$. Which statements are correct?
   (A) $f^{(8)}(0)=1$
   (B) $f^{(9)}(0)=1$
   (C) $f(x)=e^x$
   (D) $f$ is an even function
   Answer: A, D
   Hint: The equation says that two steps change nothing. Write down the derivatives at 0, one after the other.
   Solution: **Values at 0.** Two steps change nothing, so they are $1,0,1,0,\dots$ **(A)** Step 8 is even: 1, right. **(B)** Step 9 is odd: 0, wrong. **(C)** For $e^x$ the first derivative at 0 is 1, not 0: wrong. **(D)** The function is $\cosh x$, and it is even: right. Answer **(A), (D)**.
4b. [MSQ] A function has $f''(x)=-f(x)$ for every $x$, with $f(0)=0$ and $f'(0)=2$. Which statements are correct?
   (A) $f^{(4)}(x)=f(x)$
   (B) $f^{(3)}(0)=-2$
   (C) $f^{(5)}(0)=0$
   (D) $f$ is an even function
   Answer: A, B
   Solution: **Values at 0.** Two steps turn the sign: $0,2,0,-2,0,2,\dots$ **(A)** Two sign changes cancel: right. **(B)** Right. **(C)** Step 5 gives 2: wrong. **(D)** The function is $2\sin x$, and it is odd: wrong. Answer **(A), (B)**.

#### Check answers · Read the value at zero

9. **(b)** Both powers are odd.
10. **(c)** Three steps lead from even to odd, and an odd function is 0 at 0.
11. **(a)** $2!\cdot5=10$.
12. **(d)** The coefficient of $x^3$ is $\frac1{2!}$, and $3!\cdot\frac12=3$.
13. **(b)** $e^{x^2}=1+x^2+\frac{x^4}2+\dots$, and $4!\cdot\frac12=12$.
