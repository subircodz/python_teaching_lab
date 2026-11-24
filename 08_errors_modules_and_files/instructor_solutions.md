# Instructor Solutions: Errors, Exceptions, Modules, and Files

These solutions are for instructor reference. Learners should attempt each exercise before seeing complete code. Some exercises have more than one correct solution.

## Lesson 01: Understanding Errors and Tracebacks

### Exercise 1: Identify the problem

A. Syntax error. The closing parenthesis is missing.

B. Raises `ZeroDivisionError` during execution.

C. Raises `NameError` because `age` has not been defined.

D. Runs, but repeats the string four times instead of calculating a numeric total. Convert the quantity to an integer if a numeric total is intended.

### Exercise 2: Read the traceback

The exception is `IndexError`. The list has three items, with valid indexes 0, 1, and 2. Index 3 does not exist.

One correction is:

```python
marks = [70, 80, 90]
print(marks[2])
```

Output:

```text
90
```

### Exercise 3: Correct the code

```python
price = 25
quantity = "3"
total = price * int(quantity)
print(total)
```

Output:

```text
75
```

### Exercise 4: Predict before running

The code raises `KeyError` because the dictionary has no key named `"grade"`.

One safe alternative is:

```python
student = {"name": "Mina", "age": 12}
print(student.get("grade", "Grade not available"))
```

Output:

```text
Grade not available
```

## Lesson 02: Handling Exceptions

### Exercise 1: Safe integer input

```python
try:
    number = int(input("Enter a whole number: "))
    print(number * 2)
except ValueError:
    print("Please enter a valid whole number.")
```

### Exercise 2: Division program

```python
try:
    first = float(input("Enter first number: "))
    second = float(input("Enter second number: "))
    result = first / second
except ValueError:
    print("Please enter valid numbers.")
except ZeroDivisionError:
    print("The second number cannot be zero.")
else:
    print(result)
```

### Exercise 3: Understand else and finally

With valid input, the `try` block succeeds. The `else` block runs, followed by the `finally` block.

Example input and output:

```text
Enter a whole number: 7
Accepted: 7
Input check finished.
```

With invalid input, the `except` block runs. The `else` block is skipped, and the `finally` block still runs.

Example input and output:

```text
Enter a whole number: hello
Invalid input.
Input check finished.
```

### Exercise 4: Fix the exception handling

```python
try:
    number = int(input("Enter a whole number: "))
    result = 100 / number
except ValueError:
    print("Please enter a valid whole number.")
except ZeroDivisionError:
    print("The number cannot be zero.")
else:
    print(result)
```

## Lesson 03: Modules and Imports

### Exercise 1: Use random

```python
import random

number = random.randint(1, 6)
print(number)
```

### Exercise 2: Use math

```python
import math

print(math.sqrt(81))
print(math.pi)
```

### Exercise 3: Create a module

File: `message_tools.py`

```python
def welcome(name):
    return f"Welcome, {name}!"
```

File: `main.py`

```python
import message_tools

message = message_tools.welcome("Mina")
print(message)
```

Output:

```text
Welcome, Mina!
```

### Exercise 4: Reuse two functions

File: `number_tools.py`

```python
def square(number):
    return number * number


def is_even(number):
    return number % 2 == 0
```

File: `main.py`

```python
import number_tools

print(number_tools.square(6))
print(number_tools.is_even(6))
```

Output:

```text
36
True
```

## Lesson 04: Reading and Writing Files

### Exercise 1: Create a file

```python
with open("student.txt", "w", encoding="utf-8") as file:
    file.write("My name is Mina.")
```

### Exercise 2: Read a file

```python
with open("student.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
```

### Exercise 3: Append a line

```python
with open("student.txt", "a", encoding="utf-8") as file:
    file.write("\nI am learning Python.")
```

### Exercise 4: Count lines

```python
with open("tasks.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

print("Number of tasks:", len(lines))
```

### Exercise 5: Handle a missing file

```python
try:
    with open("missing.txt", "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found.")
```

## Project 05: Notes Manager

One possible solution:

```python
FILE_NAME = "notes.txt"


def add_note():
    note = input("Enter your note: ")

    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(note + "\n")

    print("Note saved.")


def view_notes():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            notes = file.read()

        if notes.strip():
            print("\nYour notes:")
            print(notes, end="")
        else:
            print("There are no notes yet.")

    except FileNotFoundError:
        print("No notes found. Add a note first.")


def main():
    while True:
        print("\n1. Add a note")
        print("2. View notes")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_note()
        elif choice == "2":
            view_notes()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
```

### Project solution notes

- Append mode keeps earlier notes when a new note is added.
- The first attempt to view notes may raise `FileNotFoundError` because the file has not been created yet.
- The `except FileNotFoundError` block gives the user a helpful message.
- The loop keeps showing the menu until the user selects option 3.
- The `if __name__ == "__main__":` guard makes the menu start when this file is run directly. It prevents the menu from starting just because another Python file imports this module.

## Instructor review checklist

- [ ] Check that learners can identify a syntax error and an exception.
- [ ] Ask learners to explain the final line of a traceback.
- [ ] Check that exception handlers catch specific expected problems.
- [ ] Run the two-file module example from `main.py`.
- [ ] Test reading, writing, and appending to text files.
- [ ] Confirm learners understand that `"w"` replaces existing file content.
- [ ] Run the Notes Manager project through every test case.
