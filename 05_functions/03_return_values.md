# Return Values

## Teaching goal

A learner should understand the difference between displaying a result and returning a result, use the `return` statement, and store or reuse a returned value.

## 1. The mental model

A function can do a task and give a result back to the code that called it.

Think of a calculator. It receives two numbers, performs a calculation, and gives the answer back. The calling code can then display that answer, store it, or use it in another calculation.

## 2. Printing is not returning

Consider this function:

```python
def add(a, b):
    print(a + b)

result = add(4, 3)
print("Result:", result)
```

Output:

```text
7
Result: None
```

The function displays 7, but it does not send 7 back to the caller. Because the function has no return statement, Python returns `None` automatically.

## 3. Using return

Use `return` to send a value back to the caller.

```python
def add(a, b):
    return a + b

result = add(4, 3)
print(result)
```

Output:

```text
7
```

The returned value can be stored in a variable.

## 4. Reusing a returned value

A returned value can be used in another expression or passed to another function.

```python
def add(a, b):
    return a + b

total = add(10, 5)
final_total = total * 2

print(final_total)
```

Output:

```text
30
```

This is one reason returning values is useful. The function gives the result to the rest of the program instead of deciding how the result must be displayed.

## 5. Return ends the function

When Python reaches a `return` statement, the function ends immediately.

```python
def check_number(number):
    if number > 0:
        return "Positive"

    return "Zero or negative"

    print("This line will not run")
```

The final print statement cannot run because it appears after a return that is always reached on that path.

## 6. Returning different results

A function can return different values depending on a condition.

```python
def get_status(marks):
    if marks >= 40:
        return "Pass"
    else:
        return "Try again"

print(get_status(75))
print(get_status(25))
```

Output:

```text
Pass
Try again
```

## 7. A function can return more than one value

Python can return multiple values separated by commas. They are received together as a tuple.

```python
def get_min_max(numbers):
    return min(numbers), max(numbers)

smallest, largest = get_min_max([4, 8, 2, 9])

print(smallest)
print(largest)
```

Output:

```text
2
9
```

Treat this as an introduction. The main focus is returning one useful result.

## 8. Common beginner mistakes

- Using `print()` when the caller needs a result to reuse.
- Expecting a function without `return` to provide the value it printed.
- Forgetting to store or use the returned value.
- Writing code after `return` and expecting it to run.
- Confusing the word `return` with displaying text on the screen.

## 9. Practice exercises

### Exercise 1: Return a sum

Write a function named `add` that receives two numbers and returns their sum.

Call it with 12 and 8. Store the returned value and print it.

Expected output:

```text
20
```

### Exercise 2: Return a square

Write a function named `square` that receives a number and returns its square.

Call it with 6.

Expected output:

```text
36
```

### Exercise 3: Return a pass status

Write a function named `get_result` that receives marks. Return `Pass` if marks are 40 or more. Otherwise return `Fail`.

Call it with 65 and 32.

Expected output:

```text
Pass
Fail
```

### Exercise 4: Print or return?

Predict the values of `first_result` and `second_result`:

```python
def first():
    print("Hello")

def second():
    return "Hello"

first_result = first()
second_result = second()
```

Expected result: the first function displays `Hello` and returns `None`. The second function returns the string `Hello` and does not display it by itself.

### Exercise 5: Reuse a result

Write a function named `calculate_total` that receives `price` and `quantity`, then returns their product.

Call it with price 25 and quantity 4. Store the result and print it.

Expected output:

```text
100
```

## Teaching notes

Use two separate demonstrations with the same calculation: one function uses `print()`, and the other uses `return`. Ask what value the caller receives in each case.

Do not describe `return` as another way to print. It sends a value back to the calling code.

## Quick check

The learner is ready to continue when they can explain the difference between printing and returning, use a returned value in another statement, and explain why a function without an explicit return gives `None`.
