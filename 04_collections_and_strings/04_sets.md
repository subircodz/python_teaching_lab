# Sets

## Teaching goal

A student should understand sets as collections of unique values, create sets, add and remove items, check membership, loop through a set, and use basic set operations to compare groups.

## 1. The mental model

A set is a collection that keeps only one copy of each value.

Imagine a list of students who joined a coding club. A student may appear more than once in the raw list, but the club member collection should contain each student only once.

```python
members = {"Riya", "Aman", "Riya", "Mina"}

print(members)
print(len(members))
```

The set contains only three unique names. The order shown when printing a set is not guaranteed.

Sets are useful when you need to remove duplicates or check whether an item is present.

## 2. Creating a set

Sets are commonly written with curly braces.

```python
colours = {"red", "blue", "green"}
numbers = {10, 20, 30}
```

A set can also be created from a list. Duplicate values are removed.

```python
numbers = [1, 2, 2, 3, 3, 3]
unique_numbers = set(numbers)

print(unique_numbers)
print(len(unique_numbers))  # 3
```

Important: use `set()` to create an empty set.

```python
empty_set = set()
empty_dictionary = {}

print(type(empty_set))        # <class 'set'>
print(type(empty_dictionary))  # <class 'dict'>
```

An empty pair of curly braces `{}` creates a dictionary, not a set.

## 3. Sets contain unique values

Adding the same value more than once does not create another copy.

```python
scores = {10, 20, 30}
scores.add(20)

print(len(scores))  # 3
```

The values in a set must be hashable. For beginner use, strings, integers, floats, and booleans are common set elements. A list cannot be added to a set because a list is mutable and unhashable.

```python
items = {1, 2, 3}
# items.add([4, 5])  # TypeError
```

## 4. Adding items

Use `add()` to add one item. Use `update()` to add items from an iterable such as a list or another set.

```python
colours = {"red", "blue"}

colours.add("green")
colours.update(["yellow", "black"])

print(colours)
```

The set changes in place. These methods do not return a new set.

## 5. Removing items

`remove()` and `discard()` both remove an item, but they behave differently when the item is missing.

```python
colours = {"red", "blue", "green"}

colours.remove("blue")
colours.discard("yellow")

print(colours)
```

- `remove(value)` raises a `KeyError` if the value is not present.
- `discard(value)` does nothing if the value is not present.
- `pop()` removes and returns an arbitrary item. Do not expect it to remove the first or last item.
- `clear()` removes all items.

Use `discard()` when the item may not be present and that is not an error.

## 6. Checking membership and looping

Use `in` to check whether a value exists in a set.

```python
colours = {"red", "blue", "green"}

print("blue" in colours)  # True
print("pink" in colours)  # False
```

A `for` loop visits each item. Do not depend on the order.

```python
for colour in colours:
    print(colour)
```

## 7. Set operations

Set operations compare groups of values. Use small examples and draw two overlapping circles if the student needs a visual explanation.

Start with these two sets:

```python
A = {"red", "blue", "green"}
B = {"blue", "yellow"}
```

### Union: all values from both sets

The union combines both sets and keeps each value once.

```python
print(A | B)
print(A.union(B))
```

Expected content: `{"red", "blue", "green", "yellow"}`. The display order may differ.

### Intersection: values found in both sets

```python
print(A & B)
print(A.intersection(B))
```

Expected content: `{"blue"}`.

### Difference: values in the first set but not the second

```python
print(A - B)
print(B - A)
```

Expected content for `A - B`: `{"red", "green"}`.

Expected content for `B - A`: `{"yellow"}`.

The order matters for difference.

### Symmetric difference: values in either set, but not both

```python
print(A ^ B)
print(A.symmetric_difference(B))
```

Expected content: `{"red", "green", "yellow"}`.

## 8. Sets compared with lists

A list keeps order and allows duplicates. A set keeps unique values and does not provide indexing.

```python
items_list = ["pen", "book", "pen"]
items_set = {"pen", "book", "pen"}

print(items_list)  # ['pen', 'book', 'pen']
print(len(items_list))  # 3

print(items_set)  # contains 'pen' and 'book'
print(len(items_set))  # 2
```

This will fail because sets do not support positions:

```python
# print(items_set[0])  # TypeError
```

Use a list when order and duplicates matter. Use a set when uniqueness and membership checks matter.

## 9. Common beginner mistakes

- Expecting a set to keep values in the order they were entered.
- Trying to access a set with an index, such as `items[0]`.
- Expecting duplicate values to be stored more than once.
- Using `{}` to create an empty set. It creates a dictionary.
- Assuming `remove()` and `discard()` behave the same when an item is missing.
- Expecting `pop()` to remove a predictable first or last item.
- Trying to add a list to a set.

## 10. Practice exercises

### Exercise 1: Remove duplicates

Given:

```python
numbers = [1, 2, 2, 3, 4, 4, 4, 5]
```

Convert the list to a set and print the number of unique values.

Expected behaviour: the set contains the values 1, 2, 3, 4, and 5, and its length is 5. Do not expect a particular print order.

### Exercise 2: Add and remove

Create a set containing `"apple"`, `"banana"`, and `"mango"`. Add `"orange"`, then remove `"banana"`.

Expected content: `{"apple", "mango", "orange"}`. The display order may differ.

### Exercise 3: Safe removal

Create a set containing `10`, `20`, and `30`. Use `discard()` to remove `40`.

Expected behaviour: the program does not raise an error and the set remains unchanged.

### Exercise 4: Membership check

Ask the user to enter a colour. Check whether it is in this set:

```python
available_colours = {"red", "blue", "green"}
```

Expected behaviour: print `Available` if the colour exists, otherwise print `Not available`.

### Exercise 5: Find common students

Two groups joined different workshops:

```python
python_group = {"Aman", "Riya", "Mina", "Kabir"}
robotics_group = {"Mina", "Kabir", "Tara"}
```

Find the students who joined both workshops.

Expected content: `{"Mina", "Kabir"}`.

### Exercise 6: Find all participants

Using the same two groups, find everyone who joined at least one workshop.

Expected content: `{"Aman", "Riya", "Mina", "Kabir", "Tara"}`.

### Exercise 7: Compare two groups

Using the same two groups, find students who joined the Python workshop but not the robotics workshop.

Expected content: `{"Aman", "Riya"}`.

### Exercise 8: Unique words

Given:

```python
words = ["python", "java", "python", "html", "java", "python"]
```

Create a set of unique words and print how many different words are present.

Expected behaviour: the set contains `python`, `java`, and `html`, and its length is 3.

## Teaching notes

Begin with repeated values in a list and ask why a set could be useful. Show that duplicates disappear when a list is converted to a set.

Be explicit that a set is not a sorted list. Its display order is not guaranteed, and it does not support indexing. Avoid exercises that expect a particular printed order.

For set operations, use the same two small sets throughout the explanation. Ask the student to identify which values belong in the result before running the code.

## Quick check

A student is ready to move on when they can create a set, explain uniqueness, add and remove values, check membership, loop without relying on order, and distinguish union, intersection, difference, and symmetric difference.
