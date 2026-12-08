# Tracking a Python default list

> GATE Week 2 reading retained as a format example for the FYUG notes.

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

A name refers to an object. If `a=[8]` and `b=a`, both names refer to the same list. They are **aliases**, two names for the same object.

![Two name arrows point to one list object.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/aliases.png)

A list is **mutable**. Its contents can change while it remains the same object. If `a` and `b` refer to one list, `b.append(9)` changes that list from `[8]` to `[8, 9]` through either name.

![One list keeps its identity as an appended item enlarges it.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/mutable.png)

A **parameter** is a name in the function definition. An **argument** is the value supplied at a call. In `def double(x):`, `x` is a parameter. In the call `double(4)`, `4` is the argument.

![The definition highlights the parameter slot x; the supplied value moves into it.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/parameter.png)
![A call passes the value 4 to the function's input slot.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/argument.png)

Python evaluates a parameter's **default value** when it executes the definition. Each call that omits that argument uses the stored value, so a default list can carry mutations from one omitted call to the next.

![Two calls with an empty input slot both lead to the list stored by the function.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/term-cues/default-value.png)

### Trace three calls

~~~python
def record(x, items=[10]):
    items.append(x)
    return items
~~~

![Three record calls after append. Calls one and three use the same purple default object, and call two uses its own orange supplied object.](../../../../STUDY-PLAN-GATE-V1/dec/stage1/week2/day1/assets/list-snapshots.jpg)

The second call leaves the default at `[10, 4]`. If you save the first return value and print it after the third call, you see `[10, 4, 6]` because it still refers to the default list.

### Give every omitted call a fresh list

~~~python
def record(x, items=None):
    if items is None:
        items = []
    items.append(x)
    return items
~~~

Now each omitted call creates a list in the body. If the caller supplies an existing empty list, that list is used since it is a different object from `None`.

## Practice

1. Suppose `f(x, items=[10])` appends `x` and returns `items`. Trace the printed results of three calls in order, `f(2)`, `f(9, [0])`, and `f(7)`.
2. In `f(x, items=None)`, replace `None` with a fresh list, append `x`, and return the list. What do `f(2)` and then `f(7)` return?
3. Suppose `f(x, items=[10])` appends `x` and returns `items`. Run `a=f(1)`, then `f(2)`. What does `print(a)` display?
4. Start each run with `a=[2,3]`. Set `b=a` in one run and `b=a[:]` in the other. What is `a` after `b.append(9)`? A full slice makes a new list.
5. In `f(x, items=None)`, create an empty list only if `items is None`, then append `x` to `items`. Run `a=[]` and `f(5, a)`. What does `print(a)` show?
