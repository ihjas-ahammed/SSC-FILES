# Each call of outer makes its own list

## Previous-year question

Consider the given Python program.

~~~python
def outer():
    x = []
    def inner(val):
        x.append(val)
        return x
    return inner
f1 = outer()
f2 = outer()
print(f1(10))    # Line P
print(f1(20))    # Line Q
print(f2(30))    # Line R
print(f1(40))    # Line S
~~~

Which of the following options is/are correct?

- (A) `f1` and `f2` share the same list `x`
- (B) Output of `Line Q` is `[10, 20]`
- (C) Output of `Line R` is `[10, 20, 30]`
- (D) Output of `Line S` is `[10, 20, 40]`

## Reading

### Names, objects and aliases

An assignment such as `x = []` creates a list object and makes the identifier `x` refer to it. A name is not the object. A name is a label that points to an object.

You make an **alias** when you assign a second identifier to an existing object. After `y = x`, the names `x` and `y` are aliases for the same list. Either name gives access to that object.

![Two name tags on strings tied to one box.](assets/term-cues/alias.jpg)

> [check 1]
> Run `x = []`, then `y = x`, then `y.append(1)`. What is `x` now?
> (a) `[]`  (b) `[1]`  (c) an error  (d) `[[1]]`

A **mutable** object can change its state after Python creates it. A list is mutable. The method call `x.append(5)` adds `5` to the end of the list. The list stays the same object, so the change shows through every alias. If you assign a new value to one name, for example `y = [7]`, that name moves to a new object. This breaks the alias and does not change the old list.

![One basket gets a new ball and is still the same basket.](assets/term-cues/mutable.jpg)

> [check 2]
> Run `x = [1]`, then `y = x`, then `y = [7]`. What is `x` now?
> (a) `[1]`  (b) `[7]`  (c) `[1, 7]`  (d) an error

### Each call gets its own namespace

A **namespace** manages all the identifiers that are currently defined in a given scope. Python keeps it as a dictionary: a table that maps each key, here a name, to a value, here the object of that name.

![A board of hooks, each hook with a name tag and one object.](assets/term-cues/namespace.jpg)

> [check 3]
> After `a = 3` and `b = 'hi'`, what does the namespace map the name `b` to?
> (a) the name `a`  (b) the object `'hi'`  (c) the number 3  (d) nothing

Each time you call a function, Python creates a new record for that call. The record has a namespace for the names with **local scope**: the parameters and the names that the function body assigns. An assignment such as `x = 5` in a function body has no effect on an identifier `x` outside that call.

![Two separate rooms, each with its own shelf of labelled jars.](assets/term-cues/local-scope.jpg)

> [check 4]
> What does this program print?
>
> ~~~python
> v = 1
> def f():
>     v = 5
> f()
> print(v)
> ~~~
>
> (a) `1`  (b) `5`  (c) `None`  (d) an error

==Result.== A statement such as `x = []` in a function body runs again on each call. Each call makes a new empty list and puts it in the namespace of that call.

### Find a name: name resolution

**Name resolution** is the process that finds the object for an identifier. Python first searches the most locally enclosing scope for the name. If the name is not there, Python searches the next outer scope, and so on. The usual order is local, then enclosing function, then global, then built-in.

![Nested boxes; a magnifier looks in the inner box first, then the outer box.](assets/term-cues/name-resolution.jpg)

> [check 5]
> What does this program print?
>
> ~~~python
> x = 'global'
> def outer():
>     x = 'enclosing'
>     def inner():
>         return x
>     return inner
> print(outer()())
> ~~~
>
> (a) `global`  (b) `enclosing`  (c) an error  (d) `None`

> [check 6]
> Remove the line `x = 'enclosing'`. What does the program print now?
> (a) `global`  (b) `enclosing`  (c) an error  (d) nothing

### Functions are objects too

A **first-class object** is an object that you can assign to an identifier, pass as a parameter or return from a function. Integers and lists are first-class objects. In Python, functions are also first-class objects. After `scream = print`, the name `scream` refers to the same function as `print`.

![A tool hangs on a hook with a name tag, and a second tag hangs on the same tool.](assets/term-cues/first-class-object.jpg)

> [check 7]
> Run `scream = print`, then `scream('hi')`. What happens?
> (a) an error: `scream` is not a function  (b) it prints `hi`  (c) it prints `scream`  (d) nothing

A `def` statement creates a function object and assigns it to the function name in the current namespace. This is an assignment, like `x = []`.

### Nested functions and closures

A **nested function** is a function that a `def` statement defines inside the body of another function. The inner `def` runs each time the outer function runs. So each call of the outer function creates a new inner function object.

![A large box that contains a smaller box with its own small machine.](assets/term-cues/nested-function.jpg)

> [check 8]
> You call the exam function `outer` three times. How many `inner` function objects exist?
> (a) 1  (b) 2  (c) 3  (d) 0

A **closure** is a function object that keeps access to the names of its enclosing call after that call has returned. When `outer` returns `inner`, the namespace of that call of `outer` stays alive, because `inner` still refers to its `x`.

![A small robot carries its own backpack out of the room where it was built.](assets/term-cues/closure.jpg)

> [check 9]
> In the exam program, `outer()` has returned before `f1(10)` runs. Can `f1` still reach its `x`?
> (a) yes, the closure keeps that call's names alive  (b) no, the names were deleted  (c) only if `x` is global

In the exam program, `x.append(val)` changes the list but does not assign `x`. So `x` is not local to `inner`, and name resolution finds the enclosing `x`.

!!Watch out.!! The line `x = x + [val]` in `inner` assigns `x`. That makes `x` local to `inner`, and the right side then reads a local `x` that has no value yet. Python stops with an `UnboundLocalError`. The method `append` changes the list and does not assign the name.

==Form 1: the list is made inside each call.== If `x = []` is in the body of the outer function, each call makes its own list. Two closures from two calls have two separate lists.

![Two robots, each tied to its own basket.](assets/term-cues/own-list.jpg)

> [check 10]
> Use the exam `outer`. Run `m = outer()`, `n = outer()`, `m(7)`. What does `n(8)` return?
> (a) `[8]`  (b) `[7, 8]`  (c) `[7]`  (d) `[]`

==Form 2: one list at the top level.== If the list is made once, outside the outer function, every closure finds that one global list. All closures share it.

![Two robots, both tied to one shared basket on a shelf.](assets/term-cues/shared-list.jpg)

> [check 11]
> Put `x = []` at the top level and remove it from `outer`. Run `m = outer()`, `n = outer()`, `m(7)`. What does `n(8)` return?
> (a) `[8]`  (b) `[7, 8]`  (c) `[7]`  (d) `[]`

### Try it: two tallies

![A workshop makes two robots; each robot carries its own basket.](assets/teach-factory.jpg)

~~~python
def make_tally():
    marks = []
    def add(m):
        marks.append(m)
        return marks
    return add
a = make_tally()
b = make_tally()
print(a('x'))
print(b('y'))
print(a('z'))
~~~

> [check 12]
> How many list objects does the program make?
> (a) 1  (b) 2  (c) 3  (d) 0

> [check 13]
> What does `print(b('y'))` show?
> (a) `['y']`  (b) `['x', 'y']`  (c) `['y', 'x']`  (d) `[]`

> [check 14]
> What does the last line, `print(a('z'))`, show?
> (a) `['z']`  (b) `['x', 'z']`  (c) `['x', 'y', 'z']`  (d) `['y', 'z']`

![Robot a drops a ball into its own basket; the basket of robot b does not change.](assets/teach-own-basket.jpg)

> [check 15]
> Move `marks = []` out of `make_tally` to the top level. What does the last line show now?
> (a) `['z']`  (b) `['x', 'z']`  (c) `['x', 'y', 'z']`  (d) `['y', 'z']`

> [check 16]
> Back to the original program. After `c = a`, which list does `c('w')` change?
> (a) the list of `a`  (b) the list of `b`  (c) a new list  (d) no list

## Check answers

1. **(b)** `x` and `y` are aliases for one list, and `append` changes that list.
2. **(a)** `y = [7]` moves `y` to a new list. The old list does not change.
3. **(b)** A namespace maps each name to its object.
4. **(a)** `v = 5` makes a local `v` in the call of `f`. The global `v` stays 1.
5. **(b)** `inner` does not assign `x`, so Python looks in the enclosing call of `outer` and finds `'enclosing'`.
6. **(a)** Python finds no `x` in the enclosing call, so it goes on to the global scope.
7. **(b)** `scream` and `print` name the same function object.
8. **(c)** Each call of `outer` runs the inner `def` again.
9. **(a)** That is what makes `f1` a closure.
10. **(a)** `n` has its own new list, so `n(8)` gives `[8]`.
11. **(b)** Both closures find the one global list.
12. **(b)** `make_tally` runs twice, and each run makes one list.
13. **(a)** `b` has list 2, which was empty.
14. **(b)** `a` appends to list 1 again. List 1 already held `'x'`.

    ![Two closures a and b, each with an arrow to its own list.](assets/worked-tallies.png)

15. **(c)** All calls now change the same global list. The three lines print `['x']`, `['x', 'y']` and `['x', 'y', 'z']`. The place of the assignment decides whether the closures share a list.
16. **(a)** `c` and `a` are aliases for the same function, so `c('w')` changes list 1.

## Practice

1. Trace this program and write the four printed lines.

   ~~~python
   def counter():
       hits = []
       def press(k):
           hits.append(k)
           return len(hits)
       return press
   p = counter()
   q = counter()
   print(p('a'))
   print(p('b'))
   print(q('c'))
   print(p('d'))
   ~~~

2. Trace this program and write the two printed lines. Do `u` and `w` share a list?

   ~~~python
   log = []
   def make():
       def put(v):
           log.append(v)
           return log
       return put
   u = make()
   w = make()
   print(u(1))
   print(w(2))
   ~~~

3. Use the exam definition of `outer`: `x = []` in the body of `outer`, and `inner(val)` appends `val` to `x` and returns `x`. Run `f1 = outer()`, then `f3 = f1`, then `print(f3(5))` and `print(f1(6))`. Write the two printed lines and explain why.
4. Use the exam definition of `outer` again. Run `g = outer()` and `h = outer()`, then `print(g(1))`, `print(h(2))`, `print(h(3))` and `print(g(4))`. Write the four printed lines. How many list objects does the program make?
