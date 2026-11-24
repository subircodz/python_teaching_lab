# Modules and Imports

## Learning goal

Understand what a module is and how to reuse code from another Python file.

## 1. What is a module?

A module is a Python file that contains code such as variables and functions.

For example, a file named `math_tools.py` can contain useful functions. Another Python file can import those functions instead of writing the same code again.

A module helps us organise code and reuse it.

## 2. Importing a built-in module

Python includes modules that provide ready-made features.

Example using the `random` module:

```python
import random

number = random.randint(1, 10)
print(number)
```

- `import random` makes the module available.
- `random.randint(1, 10)` calls the `randint` function from that module.
- The function returns a random integer from 1 to 10, including both ends.

Another example:

```python
import math

print(math.sqrt(25))
```

Output:

```text
5.0
```

## 3. Importing a specific function

You can import a function directly from a module.

```python
from math import sqrt

print(sqrt(36))
```

Output:

```text
6.0
```

For beginners, `import module_name` is often easier to understand because the code shows where the function comes from.

## 4. Creating your own module

Create two files in the same folder.

File 1: `math_tools.py`

```python
def add(first, second):
    return first + second


def multiply(first, second):
    return first * second
```

File 2: `main.py`

```python
import math_tools

answer = math_tools.add(10, 5)
print(answer)

product = math_tools.multiply(4, 3)
print(product)
```

Output:

```text
15
12
```

Python can find `math_tools.py` because it is in the same folder as `main.py` in this example.

Folder structure:

```text
my_program/
    main.py
    math_tools.py
```

Run `main.py`. Do not run `math_tools.py` to see the output because that file only defines the functions.

## 5. Importing a function from your module

You can also write:

```python
from math_tools import add

print(add(8, 2))
```

This imports only the `add` function into the current file's namespace.

## 6. Common import mistakes

- The module file is not in a location Python can find.
- The file name in the import statement is spelled incorrectly.
- The file has an unexpected extension, such as `math_tools.py.txt`.
- A local file has the same name as a standard Python module, which can cause an import conflict.

For this lesson, keep both files in the same folder and use simple file names.

## Exercises

### Exercise 1: Use random

Write a program that imports the `random` module and prints a random integer from 1 to 6.

Expected behaviour: each run prints one whole number from 1 through 6.

### Exercise 2: Use math

Import the `math` module and print:

- The square root of 81.
- The value of pi.

Expected output begins with:

```text
9.0
3.141592653589793
```

### Exercise 3: Create a module

Create two files in the same folder.

In `message_tools.py`, define a function named `welcome` that accepts a person's name and returns:

```text
Welcome, Mina!
```

when the name is `Mina`.

In `main.py`, import the module, call the function with the name `Mina`, and print the returned message.

Expected output:

```text
Welcome, Mina!
```

### Exercise 4: Reuse two functions

Create a file named `number_tools.py` with two functions:

- `square(number)` returns the number multiplied by itself.
- `is_even(number)` returns `True` when the number is even and `False` otherwise.

Import the module in `main.py` and test both functions with the number 6.

Expected output:

```text
36
True
```

## Teaching notes

- A module is simply a Python file that can be imported.
- Make sure learners save both files in the same folder before running the importing file.
- The import uses the file name without the `.py` extension.
- Explain the difference between defining a function in a module and calling that function from another file.
- Do not introduce packages or complex project layouts in this beginner lesson.
