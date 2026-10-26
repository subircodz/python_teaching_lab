# Lists

## Teaching goal

A student should understand lists as ordered, mutable collections, be able to access and update elements, use common list methods, and trace changes to a list.

## 1. The mental model

A variable can hold one value, while a list can group multiple values together.

```python
fruit = "apple"
fruits = ["apple", "banana", "mango"]
```

Lists use square brackets `[]`. Their elements have positions called indexes, starting at zero.

```python
fruits = ["apple", "banana", "mango"]

print(fruits[0])  # apple
print(fruits[1])  # banana
print(len(fruits))  # 3
```

A list can contain different types, although a list is often easiest to understand when its values serve a related purpose.

```python
student = ["Riya", 14, 85.5, True]
```

## 2. Updating a list

Lists are mutable, which means you can change their elements.

```python
fruits = ["apple", "banana", "mango"]
fruits[0] = "orange"

print(fruits)  # ['orange', 'banana', 'mango']
```

Unlike strings, a list element can be replaced by assigning to its index.

## 3. Adding elements

`append(value)` adds one element to the end.

```python
numbers = [10, 20, 30]
numbers.append(40)

print(numbers)  # [10, 20, 30, 40]
```

`insert(index, value)` inserts an element at a specified position.

```python
numbers = [10, 30]
numbers.insert(1, 20)

print(numbers)  # [10, 20, 30]
```

Important: these methods modify the existing list. They do not return the updated list.

```python
numbers = [1, 2]
result = numbers.append(3)

print(numbers)  # [1, 2, 3]
print(result)   # None
```

## 4. Removing elements: `remove()` versus `pop()`

`remove(value)` removes the first matching value.

```python
items = [10, 20, 30, 20]
items.remove(20)

print(items)  # [10, 30, 20]
```

`pop()` removes and returns an element. Without an index, it removes the last element. With an index, it removes the element at that position.

```python
items = [10, 20, 30]
removed = items.pop()

print(items)    # [10, 20]
print(removed)  # 30
```

If the value passed to `remove()` is not present, Python raises a `ValueError`. Calling `pop()` on an empty list raises an `IndexError`.

## 5. Other useful operations

```python
numbers = [3, 1, 2]

print(len(numbers))  # 3
print(2 in numbers)  # True

numbers.sort()
print(numbers)      # [1, 2, 3]

numbers.reverse()
print(numbers)      # [3, 2, 1]
```

`sort()` and `reverse()` modify the list in place. Do not assume they return a sorted or reversed list.

## 6. Looping through a list

Use a `for` loop when you want to process each element.

```python
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)
```

If you need both the index and the value, use `enumerate()`:

```python
for index, fruit in enumerate(fruits):
    print(index, fruit)
```

Introduce this after students understand basic list iteration.

## 7. Lists and strings compared

Both support indexing, slicing, and `len()`. The key difference is mutability:

```python
word = "cat"
# word[0] = "b"  # TypeError

letters = ["c", "a", "t"]
letters[0] = "b"

print(letters)  # ['b', 'a', 't']
```

## 8. Common beginner mistakes

- Forgetting that indexes start at zero.
- Trying to access an index that is outside the list.
- Confusing `remove(value)` with `pop(index)`.
- Expecting `append()`, `sort()`, or `reverse()` to return the modified list.
- Accidentally changing a list when the intention was to keep the original unchanged.

## 9. Practice exercises

1. Create a list of five favourite foods and print the first and last items.
2. Replace the second item in a list with a new value.
3. Append a value, then insert another value at index `1`.
4. Given `[10, 20, 30, 20]`, remove the first `20` and print the result.
5. Use `pop()` to remove the last item and print both the remaining list and the removed item.
6. Count how many times `2` occurs in `[2, 5, 2, 8, 2, 10]` using a loop, without using `list.count()`.
7. Explain why `result = numbers.append(4)` makes `result` equal to `None`.

## Teaching notes

Trace each operation in order. Ask students to write down the list after each line, especially when multiple elements have the same value.

Make sure they understand the distinction between a method that changes an object and a method that returns a result. This is a useful idea well beyond lists.

## Quick check

A student is ready to move on when they can index, update, append, insert, remove, pop, iterate over a list, and explain that lists are mutable.
