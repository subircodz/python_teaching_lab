# Handling Exceptions with try and except

## Learning goal

Learn how to handle expected problems so a program can respond clearly instead of stopping with an unhandled exception.

## 1. Why handle exceptions?

Consider this program:

```python
age = int(input("Enter your age: "))
print("Next year you will be", age + 1)
```

If the user enters `hello`, Python raises a `ValueError`. The program stops before printing the result.

We can handle this expected input problem.

## 2. The try and except structure

```python
try:
    age = int(input("Enter your age: "))
    print("Next year you will be", age + 1)
except ValueError:
    print("Please enter a whole number.")
```

- Python first runs the statements inside `try`.
- If a `ValueError` happens, Python skips the remaining statements in that `try` block and runs the matching `except` block.
- If no matching exception happens, the `except` block is skipped.

The program can now give a helpful message when the input is not a valid integer.

## 3. Handle the specific exception

Prefer catching the exception you expect.

Good:

```python
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("That was not a valid whole number.")
```

Avoid using a bare `except:` just to make errors disappear:

```python
try:
    number = int(input("Enter a number: "))
except:
    print("Something went wrong.")
```

A bare `except:` can catch problems that the program did not intend to handle. It can also hide bugs. Use a specific exception when you know what problem you are handling.

## 4. Handling more than one exception

A calculator may need to handle invalid number input and division by zero.

```python
try:
    first = float(input("Enter first number: "))
    second = float(input("Enter second number: "))
    result = first / second
    print("Result:", result)
except ValueError:
    print("Please enter valid numbers.")
except ZeroDivisionError:
    print("The second number cannot be zero.")
```

Each `except` block handles a different type of problem.

## 5. The else block

An `else` block runs only when no exception was raised inside the `try` block.

```python
try:
    number = int(input("Enter a whole number: "))
except ValueError:
    print("Invalid number.")
else:
    print("You entered:", number)
```

Use `else` for code that should run only when the `try` block succeeds.

## 6. The finally block

A `finally` block runs whether an exception happened or not.

```python
try:
    number = int(input("Enter a whole number: "))
    print(number)
except ValueError:
    print("Invalid number.")
finally:
    print("Program finished.")
```

For this beginner phase, understand the purpose of `finally`. File handling will introduce a `with` statement, which is usually the simpler way to make sure a file is closed.

## 7. A complete input example

```python
try:
    age = int(input("Enter your age: "))

    if age < 0:
        print("Age cannot be negative.")
    else:
        print("Your age is", age)

except ValueError:
    print("Please enter your age using digits.")
```

Notice that `ValueError` handles text that cannot be converted to an integer. The negative age check is a separate condition because a negative integer is valid input for `int()`, even though it is not a valid age for this program.

## Exercises

### Exercise 1: Safe integer input

Write a program that asks the user to enter a whole number.

- If the input is valid, print the number multiplied by 2.
- If the input is invalid, print `Please enter a valid whole number.`
- Use `try` and `except ValueError`.

Expected behaviour:

| Input | Expected output |
|---|---|
| `5` | `10` |
| `hello` | `Please enter a valid whole number.` |

### Exercise 2: Division program

Ask the user for two numbers and divide the first by the second.

Handle these cases separately:

- Invalid number input.
- Division by zero.

Expected behaviour:

- Input `10` and `2` produces `5.0`.
- Input `10` and `0` displays a clear division-by-zero message.
- Input `ten` and `2` displays a clear invalid-number message.

### Exercise 3: Understand else and finally

Run this program twice. First enter a valid whole number, then run it again and enter text.

```python
try:
    value = int(input("Enter a whole number: "))
except ValueError:
    print("Invalid input.")
else:
    print("Accepted:", value)
finally:
    print("Input check finished.")
```

Write down which messages appear in each run and explain why.

### Exercise 4: Fix the exception handling

This program catches every kind of problem without explaining what it expects.

```python
try:
    number = int(input("Enter a whole number: "))
    print(100 / number)
except:
    print("Error")
```

Rewrite it with separate handling for invalid number input and division by zero.

## Teaching notes

- An exception handler should respond to a known problem, not hide every possible bug.
- The statements that may raise the expected exception should be inside the `try` block.
- Explain that a negative number is not the same as invalid text. Both need different checks.
- Avoid teaching repeated input loops until learners understand the basic `try` and `except` structure.
