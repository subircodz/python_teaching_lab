# Instructor Solutions: Strings, Lists, Tuples, Dictionaries, and Sets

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

## Dictionaries

### Exercise 1

```python
student = {
    "name": "Mina",
    "age": 13,
    "city": "Guwahati"
}

print(student["name"])
print(student["age"])
```

Output:

```text
Mina
13
```

### Exercise 2

```python
book = {"title": "The Blue Umbrella", "author": "Ruskin Bond"}
book["year"] = 1980
book["author"] = "R. Bond"

print(book)
```

The dictionary contains the title, updated author, and year.

### Exercise 3

```python
student = {"name": "Mina", "age": 13}
print(student.get("grade", "Not available"))
```

Output: `Not available`.

### Exercise 4

```python
student = {"name": "Mina", "age": 13, "city": "Guwahati"}
key = input("Enter a key: ")

if key in student:
    print("Key found")
else:
    print("Key not found")
```

### Exercise 5

```python
prices = {"pen": 10, "notebook": 50, "eraser": 5}

for name, price in prices.items():
    print(name, ":", price)
```

Output:

```text
pen : 10
notebook : 50
eraser : 5
```

### Exercise 6

```python
colours = ["red", "blue", "red", "green", "blue", "red"]
counts = {}

for colour in colours:
    if colour in counts:
        counts[colour] += 1
    else:
        counts[colour] = 1

print(counts)
```

Expected dictionary content: `{"red": 3, "blue": 2, "green": 1}`.

The printed order follows the first time each key was inserted.

### Exercise 7

```python
account = {
    "username": "mina13",
    "email": "mina@example.com",
    "active": True
}

removed_email = account.pop("email")
print(removed_email)
print(account)
```

The email is printed, and the remaining dictionary contains the username and active entries.

## Sets

### Exercise 1

```python
numbers = [1, 2, 2, 3, 4, 4, 4, 5]
unique_numbers = set(numbers)

print(unique_numbers)
print(len(unique_numbers))
```

The set contains five unique values. Its display order may differ.

### Exercise 2

```python
fruits = {"apple", "banana", "mango"}
fruits.add("orange")
fruits.remove("banana")

print(fruits)
```

Expected content: `{"apple", "mango", "orange"}`. The display order may differ.

### Exercise 3

```python
numbers = {10, 20, 30}
numbers.discard(40)
print(numbers)
```

The set remains `{10, 20, 30}`. No error is raised.

### Exercise 4

```python
available_colours = {"red", "blue", "green"}
colour = input("Enter a colour: ")

if colour in available_colours:
    print("Available")
else:
    print("Not available")
```

### Exercise 5

```python
python_group = {"Aman", "Riya", "Mina", "Kabir"}
robotics_group = {"Mina", "Kabir", "Tara"}

common_students = python_group & robotics_group
print(common_students)
```

Expected content: `{"Mina", "Kabir"}`.

### Exercise 6

```python
python_group = {"Aman", "Riya", "Mina", "Kabir"}
robotics_group = {"Mina", "Kabir", "Tara"}

all_participants = python_group | robotics_group
print(all_participants)
```

Expected content: `{"Aman", "Riya", "Mina", "Kabir", "Tara"}`.

### Exercise 7

```python
python_group = {"Aman", "Riya", "Mina", "Kabir"}
robotics_group = {"Mina", "Kabir", "Tara"}

python_only = python_group - robotics_group
print(python_only)
```

Expected content: `{"Aman", "Riya"}`.

### Exercise 8

```python
words = ["python", "java", "python", "html", "java", "python"]
unique_words = set(words)

print(unique_words)
print(len(unique_words))
```

The set contains three values: `python`, `java`, and `html`. Its length is `3`.
