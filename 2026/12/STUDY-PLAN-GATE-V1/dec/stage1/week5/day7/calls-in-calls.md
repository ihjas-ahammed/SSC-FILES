# Count every call

## Previous-year question

A recursive function in Python is given.

```text
def mystery(n):
    if n <= 0:
        return 1
    else:
        return mystery(n-1) + mystery(n-2)
```

Now, consider the following function call: `mystery(4)`

Assume that a typical runtime stack is used to manage function calls. Each function call is pushed onto the stack and removed only after it finishes execution.

Which of the following options denotes the total number of function calls (i.e., the total number of stack activations), including the initial call, to compute `mystery(4)`?

- (A) 5
- (B) 9
- (C) 15
- (D) 17

## Reading

### One call starts the next

A **function call** ==starts one run of a function with its own input.== The caller waits until this run is finished.

![A telephone and a machine; an arrow goes to the machine.](assets/term-cues/function-call.jpg)

The **return value** is ==what a finished call hands back to its caller, which then goes on with it.==

![A machine box and one ball that comes out of it.](assets/term-cues/return-value.jpg)

**Recursion** means: ==a function calls itself, so one run contains further runs of the same function.== This reading uses three such functions:

```text
def r(n):
    if n <= 0:
        return 0
    return 1 + r(n-3)

def p(n):
    if n == 0:
        return 1
    return p(n-1) + p(n-1)

def q(n):
    if n <= 1:
        return 1
    return q(n-1) + q(n-2)
```

![Four boxes, one inside the other.](assets/term-cues/recursion.jpg)

> [check 1]
> What does `r(7)` return?
> (a) 2  (b) 3  (c) 7  (d) 4

> [twin 1]
> What does `r(6)` return?
> (a) 3  (b) 6  (c) 2  (d) 1
> Answer: **(c)** $1+1+0$ for the inputs 6, 3 and 0.

> [check 2]
> What does `p(3)` return?
> (a) 3  (b) 6  (c) 9  (d) 8

> [twin 2]
> What does `q(4)` return?
> (a) 5  (b) 4  (c) 3  (d) 8
> Answer: **(a)** The values from 0 on are 1, 1, 2, 3, 5.

The **base case** is ==an input for which the function returns at once, without a new call.== For `p` it is only 0, for `q` it is 1 and everything below.

![Steps that go down to a solid floor.](assets/term-cues/base-case.jpg)

> [check 3]
> In `q` the test `n <= 1` is changed to `n == 1`. Which call still comes to an end?
> (a) `q(2)`  (b) `q(3)`  (c) `q(1)`  (d) `q(0)`

> [twin 3]
> In `r` the test `n <= 0` is changed to `n == 0`. Which call still comes to an end?
> (a) `r(4)`  (b) `r(9)`  (c) `r(5)`  (d) `r(-3)`
> Answer: **(b)** 9, 6, 3, 0. The others never hit 0 exactly.

> [check 4]
> How many calls does `r(10)` make, with the first one?
> (a) 5  (b) 4  (c) 10  (d) 3

> [twin 4]
> How many calls does `r(12)` make, with the first one?
> (a) 4  (b) 12  (c) 6  (d) 5
> Answer: **(d)** The inputs 12, 9, 6, 3 and 0.

### Open calls lie on a stack

The **runtime stack** is ==the pile of all calls that have begun and are not finished.== A new call goes on top. Only the top one can finish and leave.

![A pile of trays on a table.](assets/term-cues/runtime-stack.jpg)

The **stack depth** is ==the largest number of calls that are open at the same moment.== It is the longest way down, not the number of all calls.

![A pile of four trays and an arrow as high as the pile.](assets/term-cues/stack-depth.jpg)

> [check 5]
> How many calls are open at most at the same time during `p(3)`?
> (a) 3  (b) 4  (c) 8  (d) 7

> [twin 5]
> How many calls are open at most at the same time during `q(5)`?
> (a) 6  (b) 8  (c) 5  (d) 4
> Answer: **(c)** The longest way down is 5, 4, 3, 2, 1.

> [check 6]
> When does the call `p(2)` leave the stack?
> (a) After both calls `p(1)` inside it  (b) Before its first `p(1)`  (c) Between its two calls `p(1)`  (d) Together with the very first call

> [twin 6]
> During `q(3)`, the call `q(0)` is on top of the stack. Which calls lie below it?
> (a) only `q(3)`  (b) `q(3)`, `q(2)` and `q(1)`  (c) `q(2)` and `q(1)`  (d) `q(3)` and `q(2)`
> Answer: **(d)** `q(1)` has already finished when `q(0)` begins.

The **call tree** ==shows every call as a point and joins it to the calls that it starts.==

![A tree of balls: one at the top, two below, four below them.](assets/term-cues/call-tree.jpg)

![One point at the top, two below it, and four below these.](assets/teach-tree.jpg)

> [check 7]
> Python works out the left part of a sum first. Which call finishes first during `q(4)`?
> (a) `q(2)`  (b) `q(0)`  (c) `q(1)`  (d) `q(3)`

> [twin 7]
> Which call finishes as the third one during `q(3)`?
> (a) `q(1)`  (b) `q(2)`  (c) `q(0)`  (d) `q(3)`
> Answer: **(b)** First `q(1)`, then `q(0)`; both belong to `q(2)`, which finishes next.

A **leaf call** is ==a call at the end of a branch: a base case, which starts nothing new.==

![A branch with a leaf at each of its two ends.](assets/term-cues/leaf-call.jpg)

> [look] Leaves tell the number of calls
> Every call is either a leaf or an inner call that starts exactly two new calls. Let there be $\qa{L}$ leaves and $\qb{K}$ inner calls:
> $$\text{all calls}=\qa{L}+\qb{K}.$$
> Now count by the caller. Each call except the first one was started by an inner call:
> $$\text{all calls}=1+2\qb{K}.$$
> The two counts are equal, so $\qa{L}+\qb{K}=1+2\qb{K}$. This gives $\qb{K}=\qa{L}-1$ and
> $$\text{all calls}=2\qa{L}-1.$$
> <->
> ![A tree with four leaves and three inner points: seven points in all.](assets/setup-leaves.png)
> <#>
> `p(2)` has [[a:4]] leaves and [[b:3]] inner calls: 7 calls, and $2\cdot4-1=7$.
>
> **Only when every inner call starts two.** Three new calls each would give another rule.

> [check 8 msq]
> Which statements about `q(3)` are correct?
> (a) It makes 5 calls  (b) 5 calls are open at the same time  (c) `q(1)` is called twice  (d) 3 calls are leaves

> [twin 8]
> Which statements about `p(2)` are correct?
> (a) It makes 7 calls  (b) `p(0)` is called twice  (c) At most 3 calls are open at once  (d) It returns 7
> Answer: **(a), (c)** `p(0)` is called four times, and the value is 4.

#### Check answers · One call starts the next

1. **(b)** $1+1+1+0$ for the inputs 7, 4, 1 and −2.
2. **(d)** Each step doubles the value: 1, 2, 4, 8.
3. **(c)** `q(2)` needs `q(0)`, and from 0 on the input goes down for ever.
4. **(a)** The inputs 10, 7, 4, 1 and −2.

### Count without a drawing

The **call count** $C(n)$ is ==one for the call itself plus the counts of all calls that it starts.== For `q`: $C(n)=1+C(n-1)+C(n-2)$, and $C=1$ for a base case. Start at the base cases and fill a table upwards.

![A box with one ball and two smaller boxes inside.](assets/term-cues/call-count.jpg)

> [see] The table for `q`
> | $n$ | 0 | 1 | 2 | 3 | 4 |
> | --- | --- | --- | --- | --- | --- |
> | value | 1 | 1 | 2 | 3 | 5 |
> | calls | 1 | 1 | 3 | 5 | 9 |
> <->
> **Value:** the two before it, added.
>
> **Calls:** the two before it, added, and one more. Do not forget this one.

> [check 9]
> How many calls does `p(4)` make?
> (a) 16  (b) 8  (c) 32  (d) 31

> [twin 9]
> How many calls does `p(5)` make?
> (a) 32  (b) 63  (c) 64  (d) 31
> Answer: **(b)** $1+2\cdot31$.

```text
def t(n):
    if n <= 0:
        return 1
    return t(n-1) + t(n-1) + t(n-1)
```

> [check 10]
> How many calls does `t(2)` make?
> (a) 13  (b) 9  (c) 7  (d) 12

> [twin 10]
> How many calls does `t(3)` make?
> (a) 27  (b) 39  (c) 13  (d) 40
> Answer: **(d)** $1+3\cdot13$.

> [check 11]
> In a call tree every inner call starts exactly two calls. There are 12 leaves. How many calls are there?
> (a) 24  (b) 25  (c) 23  (d) 11

> [twin 11]
> In a call tree every inner call starts exactly two calls. There are 41 calls. How many of them are leaves?
> (a) 21  (b) 20  (c) 40  (d) 82
> Answer: **(a)** $2L-1=41$.

A **repeated call** is ==a call with an input that was worked out before.== If each value is stored the first time, every input is worked out only once.

![A tree of five balls; two of them look the same.](assets/term-cues/repeated-call.jpg)

> [check 12]
> How often is `q(2)` called during `q(4)`?
> (a) 1  (b) 2  (c) 3  (d) 5

> [twin 12]
> How often is `q(1)` called during `q(4)`?
> (a) 2  (b) 1  (c) 3  (d) 5
> Answer: **(c)** Once under each of the two calls `q(2)`, and once directly under `q(3)`.

> [check 13]
> The values of `q` are stored, so no input is worked out twice. For how many inputs does `q(6)` work out a value?
> (a) 7  (b) 6  (c) 13  (d) 25

> [twin 13]
> The values of `p` are stored, so no input is worked out twice. For how many inputs does `p(9)` work out a value?
> (a) 9  (b) 10  (c) 512  (d) 18
> Answer: **(b)** The inputs 9, 8, …, 0.

> [graph] calls Calls and depth

#### Check answers · Open calls lie on a stack

5. **(b)** `p(3)`, `p(2)`, `p(1)` and `p(0)`.
6. **(a)** It needs both values before it can add them.
7. **(c)** The way down on the left side is 4, 3, 2, 1, and `q(1)` is a base case.
8. **(a), (c), (d)** The calls are 3, 2, 1, 0, 1. At most three are open at once: 3, 2, 1.

## Practice

1. [NAT] Look at this function:

   `def w(n): return 2 if n <= 0 else w(n-2) + w(n-3)`

   The total number of calls for `w(6)`, with the first one, is ______ .
   Answer: 13
   Hint: Do not draw the tree. Write the count for small inputs first and go up to 6.
   Solution: **Base cases.** Every input up to 0 needs 1 call. **Rule.** $C(n)=1+C(n-2)+C(n-3)$. **Fill the table.**
   ![A table of the counts for n from 0 to 6: 1, 3, 3, 5, 7, 9, 13; the last one is made from the counts for 4 and 3.](assets/sol-table.png)
   $$C(6)=1+C(4)+C(3)=1+7+5=\mathbf{13}.$$
1b. [NAT] Look at this function:

   `def w(n): return 2 if n <= 0 else w(n-2) + w(n-3)`

   The total number of calls for `w(7)`, with the first one, is ______ .
   Answer: 17
   Solution: **Table.** For 1 to 5 the counts are 3, 3, 5, 7, 9. **Next.** $C(7)=1+C(5)+C(4)=1+9+7=\mathbf{17}$.
2. [MCQ] For the function `w` of problem 1: how many calls are open at most at the same time during `w(9)`?
   (A) 6
   (B) 5
   (C) 9
   (D) 29
   Answer: A
   Hint: Only one path from the top to a leaf is open at any moment. Which path is the longest?
   Solution: **Longest path.** The smaller step makes the longer way: 9, 7, 5, 3, 1, −1. **Count.** These are 6 calls. **Compare.** The number of all calls is much larger, but the finished ones have left the stack. Answer **(A)**.
2b. [MCQ] For the function `w` of problem 1: how many calls are open at most at the same time during `w(12)`?
   (A) 5
   (B) 6
   (C) 12
   (D) 7
   Answer: D
   Solution: **Longest path.** 12, 10, 8, 6, 4, 2, 0: 7 calls. Answer **(D)**.
3. [NAT] A function prints one star between its two calls:

   `def z(n):`
   `if n > 0: z(n-1); print("*"); z(n-1)`

   The number of stars printed by `z(5)` is ______ .
   Answer: 31
   Hint: Which calls print a star, and which do not? Count them level by level.
   Solution: **Who prints.** Every call with $n>0$ prints exactly one star. **Level by level.** There is 1 call with 5, there are 2 with 4, 4 with 3, 8 with 2, and 16 with 1. **Sum.**
   $$1+2+4+8+16=\mathbf{31}.$$
3b. [NAT] A function prints a star before and after its two calls:

   `def y(n):`
   `if n > 0: print("*"); y(n-1); y(n-1); print("*")`

   The number of stars printed by `y(4)` is ______ .
   Answer: 30
   Solution: **Who prints.** Every call with $n>0$ prints two stars. **Level by level.** $1+2+4+8=15$ such calls. **Stars.** $2\cdot15=\mathbf{30}$.
4. [MSQ] Take the function `q` of the reading. Which statements are correct?
   (A) During `q(10)` more than 100 calls are open at the same time
   (B) For every $n\ge0$ the number of calls is $2\,q(n)-1$
   (C) `q(10)` makes more than 100 calls
   (D) `q(10)` returns 55
   Answer: B, C
   Hint: What does each leaf add to the value? This joins the value to the number of leaves.
   Solution: **Leaves.** Each leaf returns 1, and inner calls only add. So the value $q(n)$ is the number of leaves. **(B)** All calls are $2L-1=2\,q(n)-1$: right. **Values.** 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, so $q(10)=89$. **(C)** $2\cdot89-1=177$: right. **(D)** 55 belongs to 9: wrong. **(A)** The longest path is 10, 9, …, 1, only 10 calls: wrong. Answer **(B), (C)**.
4b. [MSQ] Take the function `p` of the reading. Which statements are correct?
   (A) `p(6)` makes 64 calls
   (B) `p(6)` returns 64
   (C) With `return 2 * p(n-1)` in the last line, `p(6)` makes 7 calls
   (D) During `p(6)` at most 7 calls are open at once
   Answer: B, C, D
   Solution: **(A)** 64 is the number of leaves. All calls are $2\cdot64-1=127$: wrong. **(B)** Each leaf returns 1: right. **(C)** Now each call starts only one: 6, 5, …, 0, right. **(D)** The longest path is 6, 5, …, 0: right. Answer **(B), (C), (D)**.

#### Check answers · Count without a drawing

9. **(d)** The counts are 1, 3, 7, 15, 31.
10. **(a)** $1+3\cdot4$, because `t(1)` makes 4 calls.
11. **(c)** $2\cdot12-1$.
12. **(b)** Once from `q(4)` itself and once from `q(3)`.
13. **(a)** The inputs 6, 5, …, 0.
