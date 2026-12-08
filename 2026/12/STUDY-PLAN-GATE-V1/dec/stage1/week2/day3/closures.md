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

A **mutable** object can change its state after Python creates it. A list is mutable. The method call `x.append(5)` adds `5` to the end of the list. The list stays the same object, so the change shows through every alias. If you assign a new value to one name, for example `y = [7]`, that name moves to a new object. This breaks the alias and does not change the old list.

![One basket gets a new ball and is still the same basket.](assets/term-cues/mutable.jpg)

### Each call gets its own namespace

A **namespace** manages all the identifiers that are currently defined in a given scope. Python keeps it as a dictionary that maps each name to its object.

![A board of hooks, each hook with a name tag and one object.](assets/term-cues/namespace.jpg)

Each time you call a function, Python creates a new record for that call. The record has a namespace for the names with **local scope**: the parameters and the names that the function body assigns. An assignment such as `x = 5` in a function body has no effect on an identifier `x` outside that call.

![Two separate rooms, each with its own shelf of labelled jars.](assets/term-cues/local-scope.jpg)

==Result.== A statement such as `x = []` in a function body runs again on each call. Each call makes a new empty list and puts it in the namespace of that call.

### Find a name: name resolution

**Name resolution** is the process that finds the object for an identifier. Python first searches the most locally enclosing scope for the name. If the name is not there, Python searches the next outer scope, and so on. The usual order is local, then enclosing function, then global, then built-in.

![Nested boxes; a magnifier looks in the inner box first, then the outer box.](assets/term-cues/name-resolution.jpg)

==Example.== In the program below, `inner` does not assign `x`. So Python does not find `x` in the local namespace of `inner`. It finds `x` in the namespace of the call of `outer` that contains this `inner`.

~~~python
x = 'global'
def outer():
    x = 'enclosing'
    def inner():
        return x
    return inner
print(outer()())
~~~

The program prints `enclosing`. Remove the line `x = 'enclosing'` and it prints `global`.

### Functions are objects too

A **first-class object** is an object that you can assign to an identifier, pass as a parameter or return from a function. Integers and lists are first-class objects. In Python, functions are also first-class objects. After `scream = print`, the name `scream` refers to the same function as `print`.

![A tool hangs on a hook with a name tag, and a second tag hangs on the same tool.](assets/term-cues/first-class-object.jpg)

A `def` statement creates a function object and assigns it to the function name in the current namespace. This is an assignment, like `x = []`.

### Nested functions and closures

A **nested function** is a function that a `def` statement defines inside the body of another function. The inner `def` runs each time the outer function runs. So each call of the outer function creates a new inner function object.

![A large box that contains a smaller box with its own small machine.](assets/term-cues/nested-function.jpg)

A **closure** is a function object that keeps access to the names of its enclosing call after that call has returned. When `outer` returns `inner`, the namespace of that call of `outer` stays alive, because `inner` still refers to its `x`.

![A small robot carries its own backpack out of the room where it was built.](assets/term-cues/closure.jpg)

In the exam program, `x.append(val)` changes the list but does not assign `x`. So `x` is not local to `inner`, and name resolution finds the enclosing `x`.

!!Check.!! The line `x = x + [val]` in `inner` assigns `x`. That makes `x` local to `inner`, and the right side then reads a local `x` that has no value yet. Python stops with an `UnboundLocalError`. The method `append` changes the list and does not assign the name.

### Worked example: two tallies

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

Trace the program in order.

1. `a = make_tally()` runs the body once. It makes list 1, `[]`, and a function `add` that refers to list 1. The name `a` refers to that function.
2. `b = make_tally()` runs the body again. It makes list 2, `[]`, and a new `add` that refers to list 2.
3. `a('x')` appends to list 1 and prints `['x']`.
4. `b('y')` appends to list 2 and prints `['y']`. List 1 does not change.
5. `a('z')` appends to list 1 again and prints `['x', 'z']`.

![Two closures a and b, each with an arrow to its own list.](assets/worked-tallies.png)

==What changes.== Move `marks = []` out of `make_tally` to the top level of the program. Then each `add` finds the one global list. All calls change the same list, and the program prints `['x']`, `['x', 'y']` and `['x', 'y', 'z']`. The place of the assignment decides whether the closures share a list.

![Robot a drops a ball into its own basket; the basket of robot b does not change.](assets/teach-own-basket.jpg)

Two names can still share one closure. After `c = a`, the names `c` and `a` are aliases for the same function. So `c('w')` changes list 1.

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
