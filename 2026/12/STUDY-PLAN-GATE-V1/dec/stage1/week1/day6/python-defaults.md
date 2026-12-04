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

A name refers to an object. If `a=[8]` and `b=a`, both names refer to the same list. They are aliases. A list is **mutable**, so `b.append(9)` changes that object's contents to `[8, 9]` and `a` sees the change too.

A **parameter** is a name in the function definition. An **argument** is the value supplied at a call. Python evaluates a parameter's default expression when it executes the definition. Each call that omits that argument uses the resulting default object.

### Trace three calls

~~~python
def record(x, items=[10]):
    items.append(x)
    return items
~~~

![Three record calls after append. Calls one and three use the same purple default object, and call two uses its own orange supplied object.](assets/list-snapshots.jpg)

The second call receives a separate list and leaves the default at `[10, 4]`. The third call adds to that saved content. If you assign the first return value to a name and print it after the third call, you see `[10, 4, 6]`. The name still refers to the same object.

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

1. With the first definition, trace `record(2)`, `record(9, [0])`, and `record(7)` in a fresh run.
2. Repeat with the second definition. Compare the two omitted calls.
3. Start fresh with the first definition. Trace `a=record(1)`, then `record(2)`, then `print(a)`.
4. Given `a=[2,3]`, compare `b=a` with `b=a[:]` in separate runs followed by `b.append(9)`. Here a full slice makes a new list.
5. Using the second definition, execute `a=[]` and `record(5,a)`. What does `print(a)` show?
