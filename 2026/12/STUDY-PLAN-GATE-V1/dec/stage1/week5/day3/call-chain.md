# Down to the stop, then back up

## Previous-year question

Consider the following Python code snippet.

```text
def f(a,b):
    if (a==0):
        return b
    if (a%2==1):
        return 2*f((a-1)/2,b)
    return b+f(a-1,b)

print(f(15,10))
```

The value printed by the code snippet is ______ . (Answer in integer)

## Reading

### A function that calls itself

A **recursive function** is ==a function that calls itself with another input, usually a smaller one.== Two of them are used in this topic:

```text
def g(n):
    if n == 0:
        return 3
    return 2 + g(n-1)

def h(n):
    if n == 0:
        return 1
    return 3 * h(n-1)
```

![A box that holds a smaller box, which holds a still smaller one.](assets/term-cues/recursive-function.jpg)

The **stopping case** is ==the input for which the function gives back a value without a new call.== For `g` and `h` it is $n=0$. Every chain of calls must reach it.

![A row of steps that ends at a solid block.](assets/term-cues/stopping-case.jpg)

> [check 1]
> What is `g(4)`?
> (a) 8  (b) 11  (c) 14  (d) 9

> [twin 1]
> What is `h(4)`?
> (a) 81  (b) 12  (c) 27  (d) 243
> Answer: **(a)** From the stop upwards: 1, 3, 9, 27, 81.

> [check 2]
> Which call never reaches the stopping case?
> (a) `g(0)`  (b) `g(7)`  (c) `g(1)`  (d) `g(-1)`

> [twin 2]
> `k(n)` gives back 1 for `n == 0`, otherwise it gives back `k(n-2)`. Which call never reaches the stopping case?
> (a) `k(4)`  (b) `k(6)`  (c) `k(5)`  (d) `k(8)`
> Answer: **(c)** 5, 3, 1, −1, −3, …: the 0 is jumped over.

The **call chain** is ==the list of inputs, from the first call down to the stopping case.== For `g(4)` it is 4, 3, 2, 1, 0: five calls.

![A chain of links that become smaller.](assets/term-cues/call-chain.jpg)

> [check 3]
> How many calls does `g(8)` make, the first call and the stopping case included?
> (a) 9  (b) 8  (c) 10  (d) 7

> [twin 3]
> How many calls does `h(6)` make, the first call and the stopping case included?
> (a) 6  (b) 5  (c) 8  (d) 7
> Answer: **(d)** The inputs 6, 5, 4, 3, 2, 1, 0.

The **waiting work** of a call is ==what it still has to do when the inner call comes back.== In `2 + g(n-1)` it is "add 2". Nothing is added on the way down. All the arithmetic is done on the way back up.

![A person holds a block and waits at a stair.](assets/term-cues/waiting-work.jpg)

> [check 4]
> `g(2)` waits for `g(1)`. What does `g(2)` do when the value comes back?
> (a) It gives the value back unchanged.  (b) It calls `g(0)`.  (c) It adds 2 to the value.  (d) It adds 3 to the value.

> [twin 4]
> `h(2)` waits for `h(1)`. What does `h(2)` do when the value comes back?
> (a) It multiplies the value by 2.  (b) It multiplies the value by 3.  (c) It adds 3 to the value.  (d) It calls `h(0)`.
> Answer: **(b)** The line is `return 3 * h(n-1)`, for every `n` above 0.

### Write the chain down, then fill it upwards

This function has two rules for its next call. `//` divides and drops the rest, `%` gives the rest.

```text
def m(a, b):
    if a == 0:
        return 0
    if a % 2 == 1:
        return b + m(a-1, b)
    return 2 * m(a//2, b)
```

The **halving call** ==goes from an even input to half of it, so a long chain becomes short.== An odd input first loses 1 and is even then.

![A long bar, then half of it, then a quarter.](assets/term-cues/halving-call.jpg)

A **trace table** ==has one line for each call: write the inputs downwards, then fill in the values from the last line upwards.==

![A board with lines; the values are filled from the bottom.](assets/term-cues/trace-table.jpg)

> [see] The trace table of m(5, 4)
> | input a | waiting work | value |
> | --- | --- | --- |
> | 5 | 4 + … | 20 |
> | 4 | 2 · … | 16 |
> | 2 | 2 · … | 8 |
> | 1 | 4 + … | 4 |
> | 0 | stop | 0 |
> <->
> **Down:** 5, 4, 2, 1, 0.
>
> **Up:** 0, then $4+0=4$, $2\cdot4=8$, $2\cdot8=16$, $4+16=20$.
>
> The first line is filled last. It is the answer.

> [check 5]
> What is `m(6, 5)`?
> (a) 11  (b) 25  (c) 35  (d) 30

> [twin 5]
> What is `m(9, 4)`?
> (a) 32  (b) 36  (c) 40  (d) 13
> Answer: **(b)** Inputs 9, 8, 4, 2, 1, 0. Upwards: 0, 4, 8, 16, 32, 36.

> [check 6]
> Which inputs `a` belong to the call chain of `m(6, 5)`?
> (a) 6, 5, 4, 3, 2, 1, 0  (b) 6, 3, 2, 1, 0  (c) 6, 3, 1, 0  (d) 6, 4, 2, 0

> [twin 6]
> Which inputs `a` belong to the call chain of `m(9, 4)`?
> (a) 9, 4, 2, 1, 0  (b) 9, 8, 7, 6, 5, 4, 3, 2, 1, 0  (c) 9, 8, 4, 2, 1, 0  (d) 9, 7, 5, 3, 1, 0
> Answer: **(c)** An odd input loses 1, an even one is halved.

The **call stack** ==holds all calls that have started and are not finished yet; the newest one is on top.== The chain grows until the stopping case, then the calls finish one after another, the newest one first.

![A stack of plates; the top one is coloured.](assets/term-cues/call-stack.jpg)

![A staircase down to a block and up again; at each step of the way up something is added.](assets/teach-down-up.jpg)

> [look] Down the chain, up with the values
> The inputs go down until the stopping case:
> $$\qa{5}\to\qa{4}\to\qa{2}\to\qa{1}\to\qa{0},\qquad m(\qa{0})=\qb{0}.$$
> The input 1 is odd, so $b=4$ is added:
> $$m(\qa{1})=4+\qb{0}=\qb{4}.$$
> The inputs 2 and 4 are even, so the value doubles twice:
> $$m(\qa{2})=\qb{8},\qquad m(\qa{4})=\qb{16}.$$
> The input 5 is odd, so 4 is added once more:
> $$m(\qa{5})=4+\qb{16}=\qb{20}.$$
> So the value of $m(5,4)$ is $\qb{20}$.
> <->
> ![Five boxes 5, 4, 2, 1, 0 with arrows down at the left and values at the arrows up at the right.](assets/setup-chain.png)
> <#>
> With $b=4$ and $a=$ [[a:5]] the value is [[b:20]], and $5\cdot4=20$.
>
> First the whole chain **down**, then the values **up**. Never calculate on the way down.

> [check 7]
> How many calls stand on the call stack when `m(6, 5)` has reached its stopping case?
> (a) 1  (b) 6  (c) 5  (d) 7

> [twin 7]
> How many calls stand on the call stack when `m(9, 4)` has reached its stopping case?
> (a) 6  (b) 5  (c) 10  (d) 1
> Answer: **(a)** The inputs 9, 8, 4, 2, 1, 0. No call is finished before the stopping case.

> [check 8 msq]
> Which statements about `m(12, b)` are true?
> (a) It makes 6 calls.  (b) It doubles 3 times.  (c) The stopping case gives back `b`.  (d) The result is $12b$.

> [twin 8]
> Which statements about `m(10, b)` are true?
> (a) It makes 5 calls.  (b) It adds `b` two times.  (c) The result is $10b$.  (d) The last call has the input `a` = 1.
> Answer: **(b), (c)** The inputs are 10, 5, 4, 2, 1, 0: six calls, and the last one has 0. The odd inputs 5 and 1 add `b`.

#### Check answers · A function that calls itself

1. **(b)** From the stop upwards: 3, 5, 7, 9, 11.
2. **(d)** −1, −2, −3, …: the inputs go away from 0.
3. **(a)** The inputs 8, 7, 6, 5, 4, 3, 2, 1, 0.
4. **(c)** The line is `return 2 + g(n-1)`, for every `n` above 0. The 3 belongs to the stopping case.

### Find out what it computes

A long chain is tiring by hand. Work out the values for 0, 1, 2, 3 and look for a rule. The **closed form** is ==a formula that gives the value of the function without any call.== For `g` it is $2n+3$, for `m` it is $a\cdot b$. Test it: it must fit the stopping case, and it must fit the step from one call to the next.

![A long stair and beside it a lift.](assets/term-cues/closed-form.jpg)

> [check 9]
> `p(0)` is 1, and for larger `n` the function gives back `p(n-1) + 2*n + 1`. What is its closed form?
> (a) $(n+1)^2$  (b) $n^2+1$  (c) $2n+1$  (d) $2^n$

> [twin 9]
> `q(0)` is 0, and for larger `n` the function gives back `q(n-1) + n`. What is its closed form?
> (a) $n^2$  (b) $2n$  (c) $2^n-1$  (d) $\frac{n(n+1)}{2}$
> Answer: **(d)** The values are 0, 1, 3, 6, 10: the sum $1+2+\dots+n$.

If a function calls itself twice, the calls form a **call tree**: ==every call is a node, and the calls that it makes stand below it.== The number of nodes is the number of calls, and it can grow very fast.

![A tree in which every branch splits into two.](assets/term-cues/call-tree.jpg)

> [graph] calls How many calls are made

> [check 10]
> `t(n)` gives back 1 for `n <= 1`, otherwise `t(n-1) + t(n-2)`. How many calls does `t(4)` make in all?
> (a) 5  (b) 4  (c) 8  (d) 9

> [twin 10]
> `t(n)` gives back 1 for `n <= 1`, otherwise `t(n-1) + t(n-2)`. How many calls does `t(5)` make in all?
> (a) 15  (b) 8  (c) 9  (d) 11
> Answer: **(a)** One call for `t(5)`, 9 for `t(4)` and 5 for `t(3)`.

> [check 11]
> `d(n)` gives back 1 for `n == 0`, otherwise `d(n-1) + d(n-1)`. How many calls does `d(3)` make in all?
> (a) 8  (b) 15  (c) 7  (d) 4

> [twin 11]
> `d(n)` gives back 1 for `n == 0`, otherwise `d(n-1) + d(n-1)`. How many calls does `d(4)` make in all?
> (a) 16  (b) 5  (c) 31  (d) 15
> Answer: **(c)** $1+2+4+8+16=31$. The value of `d(4)` is 16.

> [check 12]
> `s(0)` is 0, and for larger `n` the function gives back `1 + s(n//2)`. What is `s(20)`?
> (a) 5  (b) 10  (c) 4  (d) 20

> [twin 12]
> `s(0)` is 0, and for larger `n` the function gives back `1 + s(n//2)`. What is `s(40)`?
> (a) 5  (b) 20  (c) 7  (d) 6
> Answer: **(d)** The inputs are 40, 20, 10, 5, 2, 1, 0. Six of them add 1.

In Python 3 there are two divisions. **Whole-number division** ==`//` gives a whole number and drops the rest, while `/` always gives a decimal number.== So `7/2` is 3.5 and `6/2` is 3.0. The number 3.0 is equal to 3, and tests such as `3.0 % 2 == 1` work.

![Seven balls are shared by two; one ball is left over.](assets/term-cues/whole-number-division.jpg)

> [check 13]
> In `s` somebody writes `n/2` in place of `n//2` and calls `s(4)`. What goes wrong?
> (a) Python cannot divide 4 by 2.  (b) The result is 0.  (c) After 1 come 0.5, 0.25 and so on: the 0 is not reached in time.  (d) Nothing, the result is the same.

> [twin 13]
> What is `(a-1)/2` for `a = 7` in Python 3?
> (a) 3.5  (b) 3.0  (c) An error  (d) 4
> Answer: **(b)** $6/2$ is a whole value, but `/` writes it as the decimal number 3.0.

```python
# the calls and the values of m; change a and b
def m(a, b, depth=0):
    print("  " * depth + "down", a)
    if a == 0:
        value = 0
    elif a % 2 == 1:
        value = b + m(a - 1, b, depth + 1)
    else:
        value = 2 * m(a // 2, b, depth + 1)
    print("  " * depth + "up  ", a, "value", value)
    return value

m(5, 4)
```

#### Check answers · Write the chain down, then fill it upwards

5. **(d)** Inputs 6, 3, 2, 1, 0. Upwards: 0, 5, 10, 15, 30.
6. **(b)** An even input is halved, an odd one loses 1: 6 → 3 → 2 → 1 → 0.
7. **(c)** The inputs 6, 3, 2, 1, 0. No call is finished before the stopping case.
8. **(a), (b), (d)** The inputs are 12, 6, 3, 2, 1, 0. The even ones 12, 6 and 2 double. The stopping case gives back 0.

## Practice

1. [NAT] The value of `r(11, 2)` is ______ .

   `r(a, b)` gives back `b` if `a == 0`; it gives back `3*r((a-1)//2, b)` if `a` is odd; otherwise it gives back `b + r(a-1, b)`.

   Answer: 72
   Hint: Write the chain of inputs down to 0 first. Then work the values back up.
   Solution: **Down.** 11, 5, 2, 1, 0. **Up.** $r(0)=2$, $r(1)=3\cdot2=6$, $r(2)=2+6=8$, $r(5)=3\cdot8=24$, $r(11)=3\cdot24=\mathbf{72}$.
   ![The inputs of the calls down and the values up.](assets/sol-chain.png)
1b. [NAT] The value of `r(9, 1)` is ______ .

   `r(a, b)` gives back `b` if `a == 0`; it gives back `3*r((a-1)//2, b)` if `a` is odd; otherwise it gives back `b + r(a-1, b)`.

   Answer: 30
   Solution: **Down.** 9, 4, 3, 1, 0. **Up.** $r(0)=1$, $r(1)=3$, $r(3)=9$, $r(4)=1+9=10$, $r(9)=3\cdot10=\mathbf{30}$.
2. [NAT] `m(a, b)` gives back 0 if `a == 0`, `b + m(a-1, b)` if `a` is odd, and `2*m(a//2, b)` otherwise. The number of calls that `m(100, 7)` makes, the first call included, is ______ .
   Answer: 10
   Hint: Write only the first input of each call, down to 0, and count them.
   Solution: **Inputs.** 100, 50, 25, 24, 12, 6, 3, 2, 1, 0. **Count.** $\mathbf{10}$.
2b. [NAT] `m(a, b)` gives back 0 if `a == 0`, `b + m(a-1, b)` if `a` is odd, and `2*m(a//2, b)` otherwise. The number of calls that `m(75, 7)` makes, the first call included, is ______ .
   Answer: 11
   Solution: **Inputs.** 75, 74, 37, 36, 18, 9, 8, 4, 2, 1, 0. **Count.** $\mathbf{11}$.
3. [MSQ] `w(s)` gives back `""` if the string `s` is empty, otherwise `w(s[1:]) + s[0]`. (`s[1:]` is the string without its first letter.) Which of the following statements is/are correct?
   (A) `w("abc")` gives back `"cba"`
   (B) `w("abc")` makes 4 calls, the first one included
   (C) `w(w(s))` is equal to `s` for every string `s`
   (D) `w(s)` is equal to `s` for every string `s`
   Answer: A, B, C
   Hint: Work out what w does to a two-letter string. Then count one call for every input.
   Solution: **What it computes.** The first letter goes to the end each time, so the string is reversed. **(A)** true. **(B)** The inputs are "abc", "bc", "c" and "": true. **(C)** Reversed twice is the old string: true. **(D)** false for "abc". Answer **(A), (B), (C)**.
3b. [MSQ] `v(s)` gives back `True` if the string `s` has fewer than 2 letters, otherwise `s[0] == s[-1] and v(s[1:-1])`. (`s[1:-1]` is the string without its first and last letter; `and` does not look at its right side when the left side is false.) Which of the following statements is/are correct?
   (A) `v("abba")` gives back `True`
   (B) `v("abca")` makes 2 calls, the first one included
   (C) `v("")` gives back `False`
   (D) `v("abcde")` makes 3 calls, the first one included
   Answer: A, B
   Solution: **What it computes.** It tests whether the string reads the same from both sides. **(A)** true. **(B)** "abca", then "bc", where b and c differ: 2 calls, true. **(C)** The empty string is a stopping case with `True`: false. **(D)** a and e differ at once: 1 call, false. Answer **(A), (B)**.
4. [MCQ] `z(n)` gives back `n` if `n < 3`, otherwise `z(n-1) + z(n-3)`. What is `z(6)`?
   (A) 5
   (B) 8
   (C) 7
   (D) 13
   Answer: C
   Hint: Start with z(0), z(1) and z(2), and build each next value from earlier ones.
   Solution: **Upwards.** $z(0)=0$, $z(1)=1$, $z(2)=2$, $z(3)=2+0=2$, $z(4)=2+1=3$, $z(5)=3+2=5$, $z(6)=5+2=7$. Answer **(C)**.
4b. [MCQ] `z(n)` gives back `n` if `n < 3`, otherwise `z(n-1) + z(n-3)`. What is `z(7)`?
   (A) 8
   (B) 10
   (C) 7
   (D) 12
   Answer: B
   Solution: **Upwards.** $z(3)=2$, $z(4)=3$, $z(5)=5$, $z(6)=5+2=7$, $z(7)=7+z(4)=7+3=10$. Answer **(B)**.

#### Check answers · Find out what it computes

9. **(a)** The values are 1, 4, 9, 16. The step fits: $n^2+2n+1=(n+1)^2$.
10. **(d)** One call for `t(4)`, 5 for `t(3)` and 3 for `t(2)`.
11. **(b)** $1+2+4+8=15$. The value of `d(3)` is 8.
12. **(a)** The inputs are 20, 10, 5, 2, 1, 0. Five of them add 1.
13. **(c)** The input becomes smaller and smaller but the chain is far too long, and Python stops with an error.
