# Understanding Errors and Tracebacks

## Learning goal

Understand why Python reports errors and learn how to find useful information in an error message.

## 1. What is an error?

An error happens when Python cannot run a program as written or cannot complete an operation.

For example:

```python
print("Hello"
```

This code is missing a closing parenthesis. Python cannot understand the statement correctly, so it reports a `SyntaxError`.

## 2. Syntax errors

A syntax error happens when code does not follow Python's writing rules.

Example:

```python
if 10 > 5
    print("Ten is greater")
```

The colon after the condition is missing.

Correct version:

```python
if 10 > 5:
    print("Ten is greater")
```

Python usually finds syntax errors before it starts running the program.

## 3. Exceptions during program execution

Sometimes the code is written correctly, but a problem occurs while the program is running. Python reports an exception.

Example:

```python
number = 10
result = number / 0
print(result)
```

The code is valid Python, but division by zero is not allowed. Python raises a `ZeroDivisionError`.

Another example:

```python
age = int("hello")
```

The string `"hello"` cannot be converted into an integer. Python raises a `ValueError`.

Common exceptions:

| Exception | A common reason |
|---|---|
| `NameError` | Using a variable name that has not been defined |
| `TypeError` | Using an operation with an unsuitable type |
| `ValueError` | A value has the right general type but cannot be used for the requested conversion or operation |
| `ZeroDivisionError` | Dividing a number by zero |
| `IndexError` | Accessing a list position that does not exist |
| `KeyError` | Accessing a dictionary key that does not exist |
| `FileNotFoundError` | Trying to open a file that cannot be found |

## 4. What is a traceback?

A traceback is Python's report of the path it followed before an exception happened. It usually shows file names, line numbers, and the exception type and message.

Example:

```text
Traceback (most recent call last):
  File "app.py", line 3, in <module>
    result = 10 / 0
ZeroDivisionError: division by zero
```

Read it like this:

1. Look at the final line first. It tells you the exception type and message.
2. Find the file name and line number.
3. Look at the code shown for that line.
4. Check the values and operations used on that line.
5. Make a correction, then run the program again.

The final line is often the quickest clue, but it is not always the whole explanation. In a longer program, read the traceback frames to understand how the program reached the failing line.

## 5. A simple debugging example

```python
price = 50
quantity = "3"

total = price * quantity
print(total)
```

This code does not raise an exception. Multiplying a string by an integer repeats the string, so the output is:

```text
33333333333333333333333333333333333333333333333333
```

The program runs, but it does not calculate a numeric total. This is a logic error.

Correct version:

```python
price = 50
quantity = "3"

total = price * int(quantity)
print(total)
```

Output:

```text
150
```

A program can run without an exception and still give the wrong result. Always compare the output with the expected behaviour.

## Exercises

### Exercise 1: Identify the problem

For each code sample, identify whether it has a syntax error, raises an exception during execution, or runs but may give an unexpected result.

A.

```python
print("Welcome"
```

B.

```python
number = 10
print(number / 0)
```

C.

```python
name = "Ravi"
print(age)
```

D.

```python
price = 20
quantity = "4"
print(price * quantity)
```

### Exercise 2: Read the traceback

Run this code:

```python
marks = [70, 80, 90]
print(marks[3])
```

Write down:

- The exception type.
- The line number where the error occurs.
- Why the error occurs.
- One way to correct the code.

### Exercise 3: Correct the code

The program should print the total price of three items.

```python
price = 25
quantity = "3"
total = price + quantity
print(total)
```

Change the code so that the output is:

```text
75
```

### Exercise 4: Predict before running

What exception do you expect from this code? Explain why.

```python
student = {"name": "Mina", "age": 12}
print(student["grade"])
```

## Teaching notes

- Let learners read the final line of a traceback before explaining it.
- Do not teach learners to guess an error from its colour or appearance in an editor. The error message and code are the evidence.
- Distinguish a program crash from a logic error. The repeated-string example is intentional because it runs successfully but does not do the intended calculation.
- Ask learners to change one thing at a time and run the program again.
