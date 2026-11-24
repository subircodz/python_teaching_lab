# Scope and Reusable Logic

## Teaching goal

A learner should understand local variables at a basic level and practise breaking a small program into functions with clear responsibilities.

## 1. The mental model

A variable created inside a function normally belongs to that function. It is available while that function is running, but code outside the function cannot use that local variable directly.

This is called local scope.

## 2. Local variables

```python
def show_message():
    message = "Hello from inside the function"
    print(message)

show_message()
```

The variable `message` is created inside `show_message()`. It is a local variable.

Trying to use it outside the function causes a `NameError`:

```python
def show_message():
    message = "Hello"

show_message()
# print(message)  # NameError: message is not defined here
```

## 3. Variables in different functions

Two functions can use the same local variable name. Each function has its own local variable.

```python
def first():
    message = "First function"
    print(message)

def second():
    message = "Second function"
    print(message)

first()
second()
```

Output:

```text
First function
Second function
```

The two local variables do not overwrite each other.

## 4. Passing information between functions

Prefer passing values through parameters and returning results rather than relying on variables hidden inside another function.

```python
def calculate_area(length, width):
    area = length * width
    return area

def show_area(value):
    print("Area:", value)

result = calculate_area(5, 4)
show_area(result)
```

Output:

```text
Area: 20
```

The first function calculates and returns a result. The second function displays the result. Each function has one clear task.

## 5. Global variables: a beginner introduction

A variable created outside functions is often called a global variable. Functions can read a global variable, but changing global values from inside functions can make a program harder to understand.

```python
school_name = "Green Valley School"

def show_school():
    print(school_name)

show_school()
```

Output:

```text
Green Valley School
```

For beginner programs, prefer parameters and return values when information needs to move between functions. Avoid teaching `global` as the normal way to share data.

## 6. Break a task into smaller functions

Suppose a program needs to calculate the total cost of some notebooks and display it.

A single function can do the whole job, but separate functions can make the tasks clearer.

```python
def calculate_total(price, quantity):
    return price * quantity

def display_total(total):
    print("Total cost:", total)

amount = calculate_total(30, 4)
display_total(amount)
```

Output:

```text
Total cost: 120
```

The functions have separate responsibilities:

- `calculate_total()` performs the calculation.
- `display_total()` displays the result.

A good function name tells the reader what task the function performs.

## 7. Common beginner mistakes

- Trying to use a local variable outside its function.
- Assuming two functions share their local variables.
- Using global variables for every value.
- Making one function do too many unrelated tasks.
- Choosing names such as `x1()` or `do_it()` that do not explain the task.
- Printing a result inside a calculation function when the result needs to be reused.

## 8. Practice exercises

### Exercise 1: Local variable

Create a function named `show_age`. Inside it, create a variable named `age` with value 14 and print it.

Expected output:

```text
14
```

Explain why the local variable cannot be used directly outside the function.

### Exercise 2: Two functions

Create a function named `get_double` that receives a number and returns double its value. Create another function named `show_result` that receives a value and prints it.

Call both functions so that the program displays double of 9.

Expected output:

```text
18
```

### Exercise 3: Rectangle program

Write two functions:

- `calculate_area(length, width)` returns the area.
- `calculate_perimeter(length, width)` returns the perimeter.

Call both functions using length 8 and width 3. Print both returned values.

Expected output:

```text
Area: 24
Perimeter: 22
```

### Exercise 4: Split a task

A program needs to ask for a student's name, create a greeting, and display it.

Write separate functions for:

- Creating the greeting from a name and returning it.
- Displaying the greeting.

Expected behaviour: when the user enters `Mina`, the program displays `Hello, Mina!`.

### Exercise 5: Trace local scope

Predict what happens when this code runs:

```python
def first():
    score = 50
    print(score)

def second():
    score = 80
    print(score)

first()
second()
```

Expected output:

```text
50
80
```

Explain why the second function does not change the local variable in the first function.

## Teaching notes

Use a simple diagram on the board with one box for each function. Show the parameter entering the function and the returned value leaving it.

Teach local scope through examples before introducing global variables. Keep the practical rule simple: pass needed information in, return useful results out.

## Quick check

The learner is ready to finish this phase when they can explain local variables, pass values between functions, return results, and divide a small task into functions with clear responsibilities.
