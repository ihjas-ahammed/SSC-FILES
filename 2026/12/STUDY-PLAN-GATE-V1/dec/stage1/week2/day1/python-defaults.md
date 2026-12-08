# Tracking a Python default list

## Previous-year question

Consider the given Python program.

~~~python
def append_to_lst(val, lst=[]):
    lst.append(val)
    return lst
print(append_to_lst(1))
print(append_to_lst(2))
print(append_to_lst(3, []))
~~~

Which of the following is the correct output of this program?

| Option | Line 1 | Line 2 | Line 3 |
| --- | --- | --- | --- |
| A | `[1]` | `[2]` | `[3]` |
| B | `[1]` | `[1, 2]` | `[3]` |
| C | `[1]` | `[2]` | `[1, 2, 3]` |
| D | `[1]` | `[1, 2]` | `[1, 3]` |

## Reading

### Give each list an identity

A name refers to an object. For example, `a = [8]` creates a list and assigns it to `a`. Then `b = a` makes `b` refer to that list. The two names are **aliases** for the same object.

![Two name arrows point to one list object.](assets/term-cues/aliases.png)

A list is **mutable**. You can change its contents while it remains the same object. The method `append` adds an item at the end. If `a` and `b` refer to the list `[8]`, then `b.append(9)` changes the list to `[8, 9]`. Both names still refer to that list.

![One list keeps its identity as an appended item enlarges it.](assets/term-cues/mutable.png)

A **parameter** is a name in a function definition. An **argument** is a value that the caller supplies. In `def double(x):`, `x` is a parameter. In the call `double(4)`, `4` is the argument.

![The definition highlights the parameter slot x; the supplied value moves into it.](assets/term-cues/parameter.png)
![A call passes the value 4 to the function's input slot.](assets/term-cues/argument.png)

When the caller supplies a list, the parameter refers to that same object. The function can change the list with `append`. If it assigns `[]` to the parameter instead, only the parameter refers to the new list. A `return` statement gives the caller a reference to the object that it returns.

A **default value** supplies the value for a parameter if the call omits its argument. Python evaluates the default expression when it executes the function definition. Each call that omits the argument uses the same stored object. If that object is a list, its changed contents can carry over to the next call.

![Two calls with an empty input slot both lead to the list stored by the function.](assets/term-cues/default-value.png)

### Trace three calls

Run the definition once. Then call `record(4)`, `record(5, [20])`, and `record(6)` in this order.

~~~python
def record(x, items=[10]):
    items.append(x)
    return items
~~~

![Three record calls after append. Calls one and three use the same purple default object, and call two uses its own orange supplied object.](assets/list-snapshots.jpg)

The first call changes the stored list to `[10, 4]`. The second call adds `5` to the supplied list `[20]`. The stored list still contains `[10, 4]`. The third call adds `6` to the stored list. If you save the first result and print it after the third call, it shows `[10, 4, 6]`. The saved name still refers to the stored list.

### Give every omitted call a fresh list

Use `None` to mark an omitted argument. The test `items is None` checks whether `items` refers to that object.

~~~python
def record(x, items=None):
    if items is None:
        items = []
    items.append(x)
    return items
~~~

![Two calls with no list argument create two separate list objects that contain 4 and 6, respectively.](assets/fresh-lists.png)

Each call that omits the argument now creates a list in the function body. If the caller supplies an empty list, the test is false. The function appends to that supplied list.

## Practice

1. Suppose `f(x, items=[10])` appends `x` and returns `items`. Trace the printed results of three calls in order, `f(2)`, `f(9, [0])`, and `f(7)`.
2. A function `f(x, items=None)` creates a new list if `items is None`. It then appends `x` and returns the list. What do `f(2)` and `f(7)` return in that order?
3. Suppose `f(x, items=[10])` appends `x` and returns `items`. Run `a=f(1)`, then `f(2)`. What does `print(a)` display?
4. Start each run with `a=[2,3]`. Set `b=a` in one run and `b=a[:]` in the other. What is `a` after `b.append(9)`? A full slice makes a new list.
5. In `f(x, items=None)`, create an empty list only if `items is None`, then append `x` to `items`. Run `a=[]` and `f(5, a)`. What does `print(a)` show?
