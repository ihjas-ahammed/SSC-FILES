# Zoom in until only the first power is left

## Previous-year question

Evaluate the following limit:

$\displaystyle\lim_{x\to0}\frac{\ln\left((x^2+1)\cos x\right)}{x^2}=$ ______ .

## Reading

### What 0/0 does not tell

A limit asks where a value goes when $x$ comes close to a point. If you can simply put the point in, do it. For $\frac{x^2+3}{x+1}$ at $x\to0$ the limit is $\frac31=3$.

The **0/0 form** is ==a quotient whose top and bottom both go to 0.== It does not tell you the limit: $\frac{5x}{x}$, $\frac{x^2}{x}$ and $\frac{x}{x^3}$ all have this form, and their limits at 0 are 5, 0 and "none".

![Two ramps run down to the same point.](assets/term-cues/zero-over-zero.jpg)

> [check 1]
> Which quotient has the 0/0 form at $x\to0$?
> (a) $\frac{x}{\cos x}$  (b) $\frac{1-\cos x}{x^2}$  (c) $\frac{x+1}{x^2}$  (d) $\frac{\cos x}{x+2}$

> [twin 1]
> Which quotient has the 0/0 form at $x\to1$?
> (a) $\frac{x+1}{x}$  (b) $\frac{\ln x}{x+1}$  (c) $\frac{\ln x}{x-1}$  (d) $\frac{x}{x-1}$
> Answer: **(c)** $\ln1=0$ and $1-1=0$.

The **slope rule** (L'Hôpital's rule) helps with this form: ==replace the top by its derivative and the bottom by its derivative, each on its own, and take the limit again.== Do not use the quotient rule here.

![Two ramps; only their steepness is compared.](assets/term-cues/slope-rule.jpg)

> [check 2]
> What is $\displaystyle\lim_{x\to0}\frac{\sin5x}{x}$?
> (a) 5  (b) 1  (c) 0  (d) $\frac15$

> [twin 2]
> What is $\displaystyle\lim_{x\to0}\frac{e^{3x}-1}{x}$?
> (a) 1  (b) 0  (c) $\frac13$  (d) 3
> Answer: **(d)** $\frac{3e^{3x}}{1}\to3$.

If the new quotient has the 0/0 form again, a **second round** ==uses the slope rule once more on the new top and the new bottom.== For $\frac{1-\cos x}{x^2}$ the first round gives $\frac{\sin x}{2x}$, the second one $\frac{\cos x}{2}\to\frac12$.

![A loop that is walked twice.](assets/term-cues/second-round.jpg)

> [check 3]
> What is $\displaystyle\lim_{x\to0}\frac{1-\cos3x}{x^2}$?
> (a) 3  (b) $\frac32$  (c) 9  (d) $\frac92$

> [twin 3]
> What is $\displaystyle\lim_{x\to0}\frac{1-\cos4x}{x^2}$?
> (a) 4  (b) 8  (c) 16  (d) 2
> Answer: **(b)** Two rounds: $\frac{4\sin4x}{2x}$, then $\frac{16\cos4x}{2}\to8$.

> [check 4]
> What is $\displaystyle\lim_{x\to0}\frac{x^2+3}{x+1}$?
> (a) 0  (b) 1  (c) 3  (d) There is no limit

> [twin 4]
> What is $\displaystyle\lim_{x\to0}\frac{\cos x}{x+2}$?
> (a) $\frac12$  (b) 0  (c) 1  (d) There is no limit
> Answer: **(a)** The bottom goes to 2, so just put 0 in. The slope rule would give the wrong value 0.

### Split the logarithm, then use small models

A logarithm of a product looks hard. **Splitting the logarithm** ==turns a product inside into a sum outside: $\ln(ab)=\ln a+\ln b$.== In the same way $\ln\frac ab=\ln a-\ln b$ and $\ln a^k=k\ln a$. Then each part is a small problem of its own.

![One plank is sawn into two pieces.](assets/term-cues/splitting-the-logarithm.jpg)

> [check 5]
> Which expression equals $\ln\left((1+x)^2\cos x\right)$ near $x=0$?
> (a) $2\ln(1+x)+\ln(\cos x)$  (b) $2\ln(1+x)\cdot\ln(\cos x)$  (c) $\ln(1+x)^2-\ln(\cos x)$  (d) $\ln(1+x)+2\ln(\cos x)$

> [twin 5]
> Which expression equals $\ln\frac{1+x^2}{\cos x}$ near $x=0$?
> (a) $\frac{\ln(1+x^2)}{\ln(\cos x)}$  (b) $\ln(1+x^2)+\ln(\cos x)$  (c) $2\ln(1+x)-\ln(\cos x)$  (d) $\ln(1+x^2)-\ln(\cos x)$
> Answer: **(d)** The logarithm of a quotient is a difference.

A **small model** of a function is ==the first term of the function that is not 0 when $x$ is close to 0.== When you zoom in far enough, the function and its small model look the same.

![A big curve; a round lens shows a small straight piece of it.](assets/term-cues/small-model.jpg)

> [see] Small models at 0
> | function | small model |
> | --- | --- |
> | $\sin x$ | $x$ |
> | $e^x-1$ | $x$ |
> | $\ln(1+x)$ | $x$ |
> | $1-\cos x$ | $\frac{x^2}{2}$ |
> <->
> **Put another small thing in.** $\ln(1+x)$ has the model $x$, so $\ln(1+3x^2)$ has the model $3x^2$.
>
> **The cosine inside a logarithm.** $\cos x=1-(1-\cos x)$ is close to $1-\frac{x^2}{2}$, so $\ln(\cos x)$ has the model $-\frac{x^2}{2}$.

**Substitution** in a model means: ==put a small expression in the place of $x$, on both sides.== It works because the small expression goes to 0 too.

![One block is taken out of a frame and another one is put in.](assets/term-cues/substitution.jpg)

> [check 6]
> What is $\displaystyle\lim_{x\to0}\frac{\ln(1+4x^2)}{x^2}$?
> (a) 2  (b) 0  (c) 1  (d) 4

> [twin 6]
> What is $\displaystyle\lim_{x\to0}\frac{\ln(1-3x^2)}{x^2}$?
> (a) 3  (b) $-1$  (c) $-3$  (d) 0
> Answer: **(c)** $\ln(1-3x^2)$ has the small model $-3x^2$.

> [check 7]
> What is $\displaystyle\lim_{x\to0}\frac{\ln(\cos2x)}{x^2}$?
> (a) 2  (b) $-2$  (c) $-\frac12$  (d) $-4$

> [twin 7]
> What is $\displaystyle\lim_{x\to0}\frac{\ln(\cos3x)}{x^2}$?
> (a) $-\frac92$  (b) $-9$  (c) $-\frac32$  (d) $\frac92$
> Answer: **(a)** The model is $-\frac{(3x)^2}{2}=-\frac92x^2$.

![Two small pieces, one going up and one going down, are laid end to end.](assets/teach-add-pieces.jpg)

> [look] One logarithm, two pieces
> The logarithm of a product is a sum of logarithms:
> $$\ln\left((1+\qa{3x^2})\cos2x\right)=\ln(1+\qa{3x^2})+\ln(\cos2x).$$
> Near 0 each piece has a small model:
> $$\ln(1+\qa{3x^2})+\ln(\cos2x)\approx\qa{3x^2}-\qb{\tfrac{(2x)^2}{2}}.$$
> Add the numbers in front of $x^2$:
> $$\qa{3x^2}-\qb{2x^2}=\qc{1}\cdot x^2.$$
> So the logarithm divided by $x^2$ goes to $\qc{1}$.
> <->
> ![A curve through 0 with its parabola; near 0 the two lie on each other.](assets/setup-zoom.png)
> <#>
> At $x=0.1$ the logarithm is close to 0.0094, and $\frac{0.0094}{0.01}=0.94$, not far from [[c:1]].
>
> **Split** first, take the **small model** of each piece, then **add the numbers** in front of $x^2$.

> [check 8 msq]
> Which small models at $x\to0$ are right?
> (a) $\ln(1+x^2)$ has the model $x^2$.  (b) $1-\cos x$ has the model $x^2$.  (c) $\ln(\cos x)$ has the model $-\frac{x^2}{2}$.  (d) $\sin x$ has the model $x^2$.

> [twin 8]
> Which small models at $x\to0$ are right?
> (a) $e^{2x}-1$ has the model $2x$.  (b) $\ln(1-x)$ has the model $x$.  (c) $1-\cos x$ has the model $\frac x2$.  (d) $1-\cos2x$ has the model $2x^2$.
> Answer: **(a), (d)** $\ln(1-x)$ has the model $-x$, and $1-\cos x$ has the model $\frac{x^2}{2}$.

#### Check answers · What 0/0 does not tell

1. **(b)** $1-\cos0=0$ and $0^2=0$. In the others the top or the bottom does not go to 0.
2. **(a)** $\frac{5\cos5x}{1}\to5$.
3. **(d)** Two rounds: $\frac{3\sin3x}{2x}$, then $\frac{9\cos3x}{2}\to\frac92$.
4. **(c)** The bottom goes to 1, so just put 0 in: $\frac31$. The slope rule would give the wrong value 0.

### The smallest power wins

Close to 0, $x^3$ is tiny beside $x^2$. The **leading term** at 0 is ==the term with the smallest power of $x$; the higher powers can be dropped.== For $5x^2-x^4$ it is $5x^2$.

![Three blocks: one big, one small, one like a grain.](assets/term-cues/leading-term.jpg)

> [graph] nearzero The quotient close to 0

> [check 9]
> What is $\displaystyle\lim_{x\to0}\frac{3x^2+x^3}{5x^2-x^4}$?
> (a) 0  (b) $-1$  (c) $\frac35$  (d) 3

> [twin 9]
> What is $\displaystyle\lim_{x\to0}\frac{2x+x^2}{7x+x^3}$?
> (a) 0  (b) $\frac27$  (c) 1  (d) 2
> Answer: **(b)** The leading terms are $2x$ and $7x$.

The **power comparison** ==puts the leading power of the top beside the leading power of the bottom.== Equal powers: the limit is the quotient of the numbers in front. A higher power at the top: the limit is 0. A higher power at the bottom: the quotient grows without bound.

![Two stacks of plates of equal height beside each other.](assets/term-cues/power-comparison.jpg)

Sometimes the first terms cancel. Then you need the **next term**: ==the term that is left after the first ones have cancelled.== For $x$ close to 0, $\sin x$ is close to $x-\frac{x^3}{6}$ and $e^x$ is close to $1+x+\frac{x^2}{2}$.

![Two equal blocks cancel; a smaller one is left.](assets/term-cues/next-term.jpg)

> [check 10]
> What is $\displaystyle\lim_{x\to0}\frac{x-\sin x}{x^3}$?
> (a) $\frac16$  (b) 0  (c) $\frac13$  (d) $-\frac16$

> [twin 10]
> What is $\displaystyle\lim_{x\to0}\frac{e^x-1-x}{x^2}$?
> (a) 0  (b) 1  (c) 2  (d) $\frac12$
> Answer: **(d)** After $1+x$ has cancelled, $\frac{x^2}{2}$ is left.

> [check 11]
> What is $\displaystyle\lim_{x\to0}\frac{\sin^2x}{x}$?
> (a) 1  (b) 2  (c) There is no limit  (d) 0

> [twin 11]
> What happens to $\frac{x}{1-\cos x}$ when $x$ comes to 0 from the right?
> (a) It grows without bound.  (b) It goes to 0.  (c) It goes to 2.  (d) It goes to 1.
> Answer: **(a)** The powers are $x$ over $\frac{x^2}{2}$, so the quotient behaves like $\frac2x$.

A power whose base goes to 1 and whose exponent grows without bound is hard to see. The **log trick** ==takes the logarithm of the power, finds that limit $L$, and gives back $e^L$.==

![A heavy block is lowered from a shelf to the bench and lifted again.](assets/term-cues/log-trick.jpg)

> [check 12]
> What is $\displaystyle\lim_{x\to0}(1+2x)^{1/x}$?
> (a) 1  (b) $e^2$  (c) 2  (d) $e^{1/2}$

> [twin 12]
> What is $\displaystyle\lim_{x\to0}(\cos x)^{1/x^2}$?
> (a) 1  (b) $e^{-1/2}$  (c) $e^{-1}$  (d) 0
> Answer: **(b)** The logarithm is $\frac{\ln(\cos x)}{x^2}\to-\frac12$.

> [check 13]
> For which $a$ is $\displaystyle\lim_{x\to0}\frac{\ln\left((1+ax^2)\cos2x\right)}{x^2}=5$?
> (a) 5  (b) 3  (c) 7  (d) 9

> [twin 13]
> For which $a$ is $\displaystyle\lim_{x\to0}\frac{\ln\left((1+ax^2)\cos x\right)}{x^2}=0$?
> (a) 0  (b) 1  (c) $\frac12$  (d) 2
> Answer: **(c)** The limit is $a-\frac12$.

#### Check answers · Split the logarithm, then use small models

5. **(a)** The product becomes a sum, and the power 2 comes to the front.
6. **(d)** $\ln(1+4x^2)$ has the small model $4x^2$.
7. **(b)** The model is $-\frac{(2x)^2}{2}=-2x^2$.
8. **(a), (c)** $1-\cos x$ has the model $\frac{x^2}{2}$, and $\sin x$ has the model $x$.

## Practice

1. [NAT] The value of $\displaystyle\lim_{x\to0}\frac{\ln\left((1+3x^2)\cos4x\right)}{x^2}$ is ______ .
   Answer: -5
   Hint: Split the logarithm of the product into two logarithms. Use the small model of each.
   Solution: **Split.** $\ln(1+3x^2)+\ln(\cos4x)$. **Small models.** $3x^2$ and $-\frac{(4x)^2}{2}=-8x^2$. **Add.** $3-8=\mathbf{-5}$.
1b. [NAT] The value of $\displaystyle\lim_{x\to0}\frac{\ln\left((1+5x^2)\cos2x\right)}{x^2}$ is ______ .
   Answer: 3
   Solution: **Split.** $\ln(1+5x^2)+\ln(\cos2x)$. **Small models.** $5x^2$ and $-\frac{(2x)^2}{2}=-2x^2$. **Add.** $5-2=\mathbf{3}$.
2. [NAT] The value of $\displaystyle\lim_{x\to0}\frac{e^{x^2}-\cos x}{x^2}$ is ______ .
   Answer: 1.5
   Hint: Put -1 and +1 between the two terms. Each part has a small model.
   Solution: **Put 1 between.** $e^{x^2}-\cos x=(e^{x^2}-1)+(1-\cos x)$. **Small models.** $x^2$ and $\frac{x^2}{2}$. **Add.** $1+\frac12=\mathbf{1.5}$.
2b. [NAT] The value of $\displaystyle\lim_{x\to0}\frac{e^{2x^2}-\cos2x}{x^2}$ is ______ .
   Answer: 4
   Solution: **Put 1 between.** $e^{2x^2}-\cos2x=(e^{2x^2}-1)+(1-\cos2x)$. **Small models.** $2x^2$ and $\frac{(2x)^2}{2}=2x^2$. **Add.** $2+2=\mathbf{4}$.
3. [MSQ] Let $q(x)=\frac{\ln(1+x^2)}{1-\cos x}$ for $x$ close to 0, $x\ne0$. Which of the following statements is/are correct?
   (A) $q$ has the 0/0 form at $x\to0$
   (B) $q(x)\to2$ when $x\to0$
   (C) $q(x)\to\frac12$ when $x\to0$
   (D) After one round of the slope rule the new quotient has the 0/0 form again
   Answer: A, B, D
   Hint: Check the form first. Then replace each part by its small model, and apply the slope rule once by hand.
   Solution: **(A)** $\ln1=0$ and $1-\cos0=0$: true. **(B)** The small models give $\frac{x^2}{x^2/2}=2$: true. **(C)** false. **(D)** The new quotient is $\frac{2x/(1+x^2)}{\sin x}$, and both parts go to 0: true. Answer **(A), (B), (D)**.
   ![The quotient settles at the height 2 near 0.](assets/sol-ratio.png)
3b. [MSQ] Let $q(x)=\frac{x-\sin x}{x(1-\cos x)}$ for $x$ close to 0, $x\ne0$. Which of the following statements is/are correct?
   (A) $q(x)\to\frac13$ when $x\to0$
   (B) $q(x)\to0$ when $x\to0$
   (C) The top and the bottom both start with a multiple of $x^3$
   (D) $q(x)\to\frac16$ when $x\to0$
   Answer: A, C
   Solution: **Leading terms.** Top: $\frac{x^3}{6}$. Bottom: $x\cdot\frac{x^2}{2}=\frac{x^3}{2}$. **(C)** true. **Quotient.** $\frac16:\frac12=\frac13$, so (A) is true, (B) and (D) are false. Answer **(A), (C)**.
4. [MCQ] What is $\displaystyle\lim_{x\to0}(1+x^2)^{1/(1-\cos x)}$?
   (A) 1
   (B) $e$
   (C) $e^{1/2}$
   (D) $e^2$
   Answer: D
   Hint: Take the logarithm of the power. Find its limit, then go back with the exponential.
   Solution: **Logarithm.** $\frac{\ln(1+x^2)}{1-\cos x}$. **Small models.** $\frac{x^2}{x^2/2}=2$. **Back.** $e^2$. Answer **(D)**.
4b. [MCQ] What is $\displaystyle\lim_{x\to0}(\cos x)^{1/\ln(1+x^2)}$?
   (A) $e^{-1/2}$
   (B) $e^{-2}$
   (C) $e^{1/2}$
   (D) 1
   Answer: A
   Solution: **Logarithm.** $\frac{\ln(\cos x)}{\ln(1+x^2)}$. **Small models.** $\frac{-x^2/2}{x^2}=-\frac12$. **Back.** $e^{-1/2}$. Answer **(A)**.

#### Check answers · The smallest power wins

9. **(c)** The leading terms are $3x^2$ and $5x^2$.
10. **(a)** After $x$ has cancelled, $\frac{x^3}{6}$ is left.
11. **(d)** The top has the leading term $x^2$, the bottom $x$. The higher power stands at the top.
12. **(b)** The logarithm is $\frac{\ln(1+2x)}{x}\to2$.
13. **(c)** The limit is $a-2$, so $a=7$.
