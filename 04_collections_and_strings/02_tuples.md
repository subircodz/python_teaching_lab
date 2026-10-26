# Tuples

## Teaching goal

A student should recognise tuple syntax, access tuple elements, understand immutability, and know when a tuple may be useful instead of a list.

## 1. The mental model

A tuple is an ordered collection, similar to a list, but it cannot be changed in place.

```python
coordinates = (10, 20)

print(coordinates[0])  # 10
print(coordinates[1])  # 20
```

Lists use square brackets; tuples are commonly written with parentheses.

```python
numbers = [10, 20, 30]  # list
point = (10, 20)        # tuple
```

Both lists and tuples support indexing, slicing, and `len()`.

## 2. Tuples are immutable

You cannot assign to an individual tuple index.

```python
point = (10, 20)
point[0] = 99  # TypeError
```

If you need to change the data, you can create a new tuple and assign it to the variable.

```python
point = (10, 20)
point = (99, point[1])

print(point)  # (99, 20)
```

This does not modify the original tuple. It reassigns the variable to a new tuple.

## 3. The single-element tuple gotcha

The comma is what makes a one-element tuple.

```python
single_value = (5)
single_item_tuple = (5,)

print(type(single_value))      # <class 'int'>
print(type(single_item_tuple)) # <class 'tuple'>
```

Parentheses alone do not make `(5)` a tuple. The trailing comma matters.

## 4. Packing and unpacking

A tuple can group values, and unpacking can assign its elements to variables.

```python
point = (10, 20)
x, y = point

print(x)  # 10
print(y)  # 20
```

The number of variables normally needs to match the number of values being unpacked.

## 5. When to use a tuple

A tuple can be a good fit for a fixed group of related values, such as coordinates or an RGB colour.

```python
point = (12, 8)
rgb_colour = (255, 128, 0)
```

Use a list when you expect to add, remove, or replace elements. Use a tuple when the collection is intended to remain fixed. This is a useful rule of thumb, not a rule that every program must follow.

## 6. Common beginner mistakes

- Assuming parentheses alone always create a tuple.
- Trying to modify an element in a tuple.
- Thinking that assigning a new tuple to a variable changes the old tuple.
- Confusing the mutability of a collection with whether its variable name can be reassigned.

## 7. Practice exercises

1. Create a tuple containing a city and its country, then print each element.
2. Create a one-element tuple containing the number `7`.
3. Predict the types of `(7)` and `(7,)`.
4. Unpack `(4, 9)` into variables `x` and `y`.
5. Explain whether a list or tuple is a better fit for a collection of scores that will keep receiving new scores, and why.

## Teaching notes

Compare a list and a tuple with the same values, then demonstrate that indexing works for both but item assignment only works for the list.

Avoid telling students that tuples are always better or always faster. The useful beginner distinction is whether the collection needs to be mutable.

## Quick check

A student is ready to move on when they can recognise tuple syntax, access its elements, explain immutability, and write a one-element tuple correctly.
