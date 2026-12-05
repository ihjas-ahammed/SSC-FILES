# Tracing Python sets and loops

## Previous-year question

Consider the following Python code snippet.

```python
A={"this","that"}
B={"that","other"}
C={"other","this"}
while "other" in C:
    if "this" in A:
        A,B,C=A-B,B-C,C-A
    if "that" in B:
        A,B,C=C|A,A|B,B|C
```

When the above program is executed, at the end, which of the following sets contains "this"?

- (A) Only A
- (B) Only B
- (C) Only C
- (D) A, C

## Reading

### Set literals, membership, and operations

A **set** is an unordered collection of distinct elements. For example, `{"red", "blue", "red"}` contains each of the two strings once. A **string** is text in quotation marks. Use `set()` to create an empty set. An **expression** evaluates to a value. The expression `"red" in S` evaluates to `True` exactly when `S` contains that string.

- `A - B` is **difference**. Keep elements of `A` that are absent from `B`.
- `A | B` is **union**. Collect all elements belonging to either set, including those in both.

![The shaded left crescent contains the elements of A that are absent from B](assets/set-difference.jpg)

**Worked example.** With `A = {"red", "blue"}` and `B = {"blue", "green"}`, `A - B` is `{"red"}`, `B - A` is `{"green"}`, and the union holds all three strings. Both operators produce a result set. A name changes its binding when that result is assigned to it.

### Multiple assignment and independent checks

In an assignment such as `P, Q = Q, P`, Python evaluates the full right-hand side first. The old values of `Q` and `P` become the new values of `P` and `Q`. This ordering also applies to expressions such as `Q - P` on the right.

**Worked example.** Starting from `P = {1, 2}` and `Q = {2, 3}`, the assignment `P, Q = P - Q, P | Q` gives `P = {1}` and `Q = {1, 2, 3}`. The union uses the old `P`, so it still contains `2`.

An `if` statement tests a condition and executes its indented **body** only when the test is true. Two consecutive `if` statements at the same indent level are separate checks. The second sees any updates made in the first. An `elif` clause belongs to the same conditional chain and runs only after the preceding condition in that chain is false.

### Retest at the top of the loop

A `while` loop checks its condition before each pass through the indented body. Each pass is an **iteration**. When the condition is false, execution continues after the loop. During a trace, write the sets before each loop test and after each executed assignment.

```python
todo = {1, 2}
done = set()
while 1 in todo:
    if 2 in todo:
        todo, done = todo - {1}, done | {1}
    if 1 in done:
        done = done | {3}
```

Initially the loop test is true. The first `if` gives `todo = {2}` and `done = {1}`. The second sees the new `done` and adds `3`. The next loop test is false. There has been one iteration and the final `done` contains `1` and `3`.

## Practice

- Find `A - B`, `B - A`, and `A | B` when `A = {1, 4, 5}` and `B = {4, 6}`.
- Start with `S = {1, 2}` and `T = {2, 3}`. Trace `S, T = T - S, S | T`, then trace `S, T = T, S` using the new values.
- In the worked loop, replace the second `if` with `elif` at the same indentation level and trace the final sets.
- Change the loop condition in the worked example to `while 2 in todo:`. Does it finish? Explain which set membership keeps the condition true or makes it false.
