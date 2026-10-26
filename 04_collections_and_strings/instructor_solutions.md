# Instructor Solutions: Strings, Lists, and Tuples

Keep these answers separate from the student-facing lessons.

## Strings

### Exercise 1

```python
word = input("Enter a word: ")
print(word[0])
print(word[-1])
```

This assumes the user enters a non-empty word. For a more robust program, check that the input is not empty before indexing.

### Exercise 2

```python
language = "Python"
print(language[1:4])  # yth
```

### Exercise 3

```python
word = input("Enter a word: ")
print(word[::-1])
```

### Exercise 4

```python
name = input("Enter your name: ")
print(name.upper())
```

### Exercise 5

```python
message = "  hello  "
cleaned = message.strip()
print(cleaned)
```

### Exercise 6

Strings are immutable, so an individual character cannot be replaced by assigning to an index. A new string must be created instead.

## Lists

### Exercise 1

```python
foods = ["rice", "pasta", "pizza", "dosa", "noodles"]
print(foods[0])
print(foods[-1])
```

Other valid lists are fine.

### Exercise 2

```python
items = ["a", "b", "c"]
items[1] = "new"
print(items)
```

### Exercise 3

```python
numbers = [10, 30]
numbers.append(40)
numbers.insert(1, 20)
print(numbers)
```

Output: `[10, 20, 30, 40]`.

### Exercise 4

```python
items = [10, 20, 30, 20]
items.remove(20)
print(items)
```

Output: `[10, 30, 20]`.

### Exercise 5

```python
items = [10, 20, 30]
removed = items.pop()
print(items)
print(removed)
```

Output is `[10, 20]`, followed by `30`.

### Exercise 6

```python
numbers = [2, 5, 2, 8, 2, 10]
count = 0

for number in numbers:
    if number == 2:
        count += 1

print(count)
```

Output: `3`.

### Exercise 7

`append()` changes the list in place and returns `None`. It does not return the modified list.

## Tuples

### Exercise 1

```python
location = ("Delhi", "India")
print(location[0])
print(location[1])
```

Any suitable city and country are fine.

### Exercise 2

```python
single_item = (7,)
print(type(single_item))
```

### Exercise 3

`(7)` is an integer because parentheses group the expression. `(7,)` is a tuple because it contains the tuple-making comma.

### Exercise 4

```python
x, y = (4, 9)
print(x)
print(y)
```

### Exercise 5

A list is usually the better fit if new scores will be added, because lists are mutable. A tuple is more suitable when the collection is intended to stay fixed.
