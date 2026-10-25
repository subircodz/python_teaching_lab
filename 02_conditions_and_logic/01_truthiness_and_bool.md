# Truthiness in Python

## The main idea

An `if` statement checks whether its condition evaluates as true or false. The condition does not always have to be a Boolean value written as `True` or `False`.

Python can evaluate other values as **truthy** or **falsy**.

- **Truthy** means Python treats the value as true in a condition.
- **Falsy** means Python treats the value as false in a condition.

## A simple example

```python
if True:
    print("This will run!")

if False:
    print("This will not run!")
```

The first condition is true, so its indented block runs. The second condition is false, so its block is skipped.

## Values can be truthy or falsy

```python
if 10:
    print("This will run because 10 is truthy.")

if "":
    print("This will not run because an empty string is falsy.")

if "False":
    print("This will run because the string is not empty.")
```

The last example is a common source of confusion. `"False"` is text inside a string. It is not the Boolean value `False`. Since the string is non-empty, Python treats it as truthy.

Some common falsy values are:

- `False`
- `None`
- `0` and `0.0`
- `""`, an empty string
- `[]`, an empty list
- `{}`, an empty dictionary
- `()`, an empty tuple
- `set()`, an empty set

Most other values are truthy. For beginners, focus first on the difference between zero and non-zero numbers, and empty and non-empty strings.

## Checking truthiness with bool()

The built-in `bool()` function shows the Boolean interpretation of a value.

```python
print(bool(""))       # False: the string is empty
print(bool("False"))  # True: the string contains characters
print(bool(0))        # False: zero is falsy
print(bool(7))        # True: a non-zero number is truthy
```

## Understanding not

The `not` operator reverses the truth value of an expression.

```python
is_raining = False

if not is_raining:
    print("Let's go outside!")
```

Python evaluates `not is_raining` as `True`, because `is_raining` is `False`. The indented block therefore runs.

If `is_raining = True`, then `not is_raining` evaluates to `False`, so this block is skipped.

Notice that `not` does not change the original variable. It reverses the truth value of the expression being evaluated.

## Teaching explanation

A student-friendly way to explain this:

> An `if` statement asks Python whether a condition should count as true or false. Python can answer that question for Boolean values, numbers, strings, and other objects. An empty string counts as false, but a string containing the word `"False"` counts as true because it is not empty.

Show the examples first, then ask the student to predict the output before running them. If they confuse `"False"` with `False`, point out the quotation marks.

## Quick practice

Predict the output of each line before running the code.

```python
print(bool(""))
print(bool("False"))
print(bool(0))
print(bool(3))
```

Then explain in your own words why `"False"` is truthy while `False` is falsy.
