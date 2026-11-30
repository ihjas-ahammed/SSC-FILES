# Day 2 · Programming, Data Structures & Algorithms · GATE DA 2025 Q.23

## Previous-year question

Consider the following Python declarations of two lists.

```python
A=[1,2,3]
B=[4,5,6]
```

Which one of the following statements results in `A= [1, 2, 3, 4, 5, 6]`?

- (A) `A.extend(B)`
- (B) `A.append(B)`
- (C) `A.update(B)`
- (D) `A.insert(B)`

## Reading

### Objects, names, and assignment

In Python, an **object** is a value the program can work with. An **identifier** is a name such as `p`. Assignment `p = [0]` binds the name `p` to the list object on the right. A second assignment `q = p` binds `q` to that same object. The two names are **aliases**, so edits to the one list are visible through either name.

A **list literal** writes the elements in square brackets, separated by commas. An element’s **index** is its position, with the first position numbered zero. A **method** is an operation called on an object. In `items.append(value)`, `items` is the list and `value` is the argument supplied to the method.

### List order and mutability

A list instance stores a sequence of objects. The elements of a list may be arbitrary objects, including another list. Lists are array-based sequences and are zero-indexed, thus a list of length $n$ has elements indexed from $0$ to $n-1$ inclusive.

A list is mutable. A method that changes the contents of the list changes the existing object. A different name referring to that same object sees the updated contents.

### Iterables and loops

An **iterable** is an object that produces an **iterator**, which supplies the object’s elements one at a time. A list is iterable and supplies its elements in list order. A `for` loop processes the elements in that order, executing the lines indented under the loop once for each element.

### One object or several elements

| Call | Effect on `items` |
| --- | --- |
| `items.append(value)` | Adds one object at the end. A list passed as `value` occupies one element. |
| `items.extend(other)` | Adds each element of an iterable at the end, in iteration order. |
| `items.insert(i, value)` | Inserts one object before index `i`. |

These operations mutate the list **in place**, meaning that the existing list changes while its identity is preserved. The `list` class has no `update` method. A **function** is a named operation that can take an input. It can return a new list by handing that value back to the code that called it, leaving the input list unchanged.

Python provides a method named `extend` that is used to add all elements of one list to the end of a second list. With distinct lists, a call to `data.extend(other)` produces the same list contents as the following loop.

```python
for element in other:
    data.append(element)
```

![Four list cells a, b, c, d with the new c and d grouped](assets/list-extension.png)

**Example.** Starting with `['a', 'b']`, appending `['c', 'd']` produces `['a', 'b', ['c', 'd']]`. Extending with the same two-letter list instead produces `['a', 'b', 'c', 'd']`. Both methods change the original list in place.

## Practice

- Start with `x = [10]` and `y = [20, 30]`. On separate fresh copies, predict the list and its length after `x.append(y)` and after `x.extend(y)`.
- Start with `letters = ['a', 'c']`. Choose an index and a value for `insert` that put `'b'` between the two existing elements.
- Write a short Python function that reverses a list of integers. Show the difference between changing the original list and returning a new list.
- If `q = p` and `p = [0]` had already been set, what does `q` refer to after `p.append(1)`? Repeat for `p.extend([1, 2])`.
