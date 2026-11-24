# Dictionaries

## Teaching goal

A student should understand dictionaries as collections of key-value pairs, create and read entries, add and update values, remove entries, check whether a key exists, and loop through a dictionary.

## 1. The mental model

A list stores values at numbered positions. A dictionary stores values using keys.

Think of a student record. Instead of remembering that the student's name is at index 0 and the age is at index 1, we can use meaningful labels.

```python
student = {
    "name": "Riya",
    "age": 14,
    "city": "Guwahati"
}

print(student["name"])
print(student["age"])
```

Output:

```text
Riya
14
```

Each dictionary entry has a key and a value:

```text
"name"  -> "Riya"
"age"   -> 14
"city"  -> "Guwahati"
```

A dictionary is useful when values need to be found using meaningful labels.

## 2. Creating a dictionary

Dictionaries use curly braces with key-value pairs. A colon separates each key from its value, and commas separate the pairs.

```python
person = {
    "name": "Aman",
    "age": 15,
    "is_student": True
}

print(person)
```

An empty dictionary can be created with either `{}` or `dict()`.

```python
student = {}
another_student = dict()
```

Important: `{}` creates an empty dictionary, not an empty set. We will compare these two collection types in the sets lesson.

## 3. Accessing values

Use the key inside square brackets to access its value.

```python
student = {"name": "Riya", "age": 14}

print(student["name"])  # Riya
print(student["age"])   # 14
```

If the key does not exist, square bracket access raises a `KeyError`.

The `get()` method is useful when a key may be missing.

```python
student = {"name": "Riya"}

print(student.get("name"))       # Riya
print(student.get("grade"))      # None
print(student.get("grade", "Not added"))  # Not added
```

Use square brackets when the key is expected to exist. Use `get()` when a missing key is a normal possibility and should not cause an error.

## 4. Adding and updating entries

Assigning a value to a new key adds an entry. Assigning to an existing key updates its value.

```python
student = {"name": "Riya", "age": 14}

student["city"] = "Guwahati"  # Add a new key
student["age"] = 15            # Update an existing key

print(student)
```

Output:

```text
{'name': 'Riya', 'age': 15, 'city': 'Guwahati'}
```

A dictionary cannot contain two separate entries with the same key. If the same key is assigned again, its value is replaced.

```python
scores = {"math": 80, "math": 95}
print(scores)  # {'math': 95}
```

## 5. Removing entries

Three useful methods are `pop()`, `del`, and `clear()`.

```python
student = {"name": "Riya", "age": 14, "city": "Guwahati"}

age = student.pop("age")
print(age)      # 14
print(student)  # {'name': 'Riya', 'city': 'Guwahati'}

del student["city"]
print(student)  # {'name': 'Riya'}

student.clear()
print(student)  # {}
```

- `pop(key)` removes the entry and returns its value.
- `del dictionary[key]` removes the entry. A missing key raises `KeyError`.
- `clear()` removes all entries.

If a key may not exist, `pop(key, default)` can avoid a `KeyError`.

```python
student = {"name": "Riya"}
removed = student.pop("age", "No age found")
print(removed)  # No age found
```

## 6. Checking whether a key exists

Use the `in` operator to check keys.

```python
student = {"name": "Riya", "age": 14}

print("name" in student)  # True
print("grade" in student) # False
```

For dictionaries, `in` checks keys, not values.

```python
print("Riya" in student.values())  # True
```

## 7. Looping through a dictionary

A simple loop visits the keys.

```python
student = {"name": "Riya", "age": 14, "city": "Guwahati"}

for key in student:
    print(key)
```

Use `values()` to loop through values.

```python
for value in student.values():
    print(value)
```

Use `items()` when both the key and value are needed.

```python
for key, value in student.items():
    print(key, ":", value)
```

## 8. Dictionary length and keys

`len()` returns the number of key-value pairs. The `keys()` method provides the dictionary's keys.

```python
student = {"name": "Riya", "age": 14, "city": "Guwahati"}

print(len(student))        # 3
print(list(student.keys()))  # ['name', 'age', 'city']
```

In modern Python, dictionaries preserve insertion order. For beginner exercises, focus on accessing entries by key rather than depending on their position.

## 9. Common beginner mistakes

- Using an index such as `student[0]` when the dictionary has no key `0`.
- Using a key that does not exist and getting a `KeyError`.
- Confusing keys with values.
- Thinking `in` checks values. It checks keys by default.
- Writing `{}` when an empty set was intended. `{}` creates a dictionary.
- Expecting duplicate keys to create separate entries. A later value replaces the earlier value.
- Confusing `pop()`, which returns the removed value, with `del`, which does not return it.

## 10. Practice exercises

### Exercise 1: Student details

Create a dictionary with these entries:

- name: "Mina"
- age: 13
- city: "Guwahati"

Print the student's name and age.

Expected behaviour: the program prints `Mina` and `13` on separate lines.

### Exercise 2: Add and update

Start with:

```python
book = {"title": "The Blue Umbrella", "author": "Ruskin Bond"}
```

Add a `year` key with value `1980`. Then update the author to `R. Bond`.

Expected behaviour: the final dictionary contains the title, updated author, and year.

### Exercise 3: Safe lookup

Given:

```python
student = {"name": "Mina", "age": 13}
```

Print the value for the key `grade`. If it is missing, display `Not available`.

Expected output:

```text
Not available
```

Use `get()`.

### Exercise 4: Check a key

Ask the user to enter a key name. Check whether that key exists in this dictionary:

```python
student = {"name": "Mina", "age": 13, "city": "Guwahati"}
```

Expected behaviour: print `Key found` when the key exists, otherwise print `Key not found`.

### Exercise 5: Loop through entries

Given:

```python
prices = {"pen": 10, "notebook": 50, "eraser": 5}
```

Print each item as a name followed by its price.

Expected output:

```text
pen : 10
notebook : 50
eraser : 5
```

### Exercise 6: Count items

Given a list:

```python
colours = ["red", "blue", "red", "green", "blue", "red"]
```

Build a dictionary that stores how many times each colour appears.

Expected dictionary content:

```python
{"red": 3, "blue": 2, "green": 1}
```

Do not use `list.count()`. Use a loop and dictionary updates.

### Exercise 7: Remove an entry

Given:

```python
account = {"username": "mina13", "email": "mina@example.com", "active": True}
```

Remove the `email` entry using `pop()`. Print the removed email and the remaining dictionary.

Expected behaviour: the email is printed separately and is no longer present in the dictionary.

## Teaching notes

Start by comparing a list of student details with a dictionary holding the same information. Ask which version makes it easier to find the student's age and why.

Trace key lookup carefully. Emphasize that a dictionary uses a key to find a value, not a numeric position. Demonstrate a missing key error, then show how `get()` handles an optional key.

For the counting exercise, build the dictionary one item at a time. Ask the student what should happen when a colour appears for the first time and what should happen when it appears again.

## Quick check

A student is ready to move on when they can create a dictionary, read a value by key, add and update entries, remove entries, check keys, loop through key-value pairs, and explain what happens when a key is missing.
