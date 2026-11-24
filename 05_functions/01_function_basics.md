# Function Basics

## Teaching goal

A learner should be able to explain what a function is, define a function using `def`, call it, and understand why functions help avoid repeated code.

## 1. The mental model

A function is a named group of instructions that performs a task.

Think about a school bell. The action of ringing the bell is one task. Instead of explaining every step each time, we can give that task a name and use the name when we need it.

In Python, we define a function once and call it whenever we want its instructions to run.

## 2. Defining a function

Use the `def` keyword, followed by the function name and parentheses. The function body is indented.

```python
def greet():
    print("Hello!")
```

This defines the function. It does not run the body yet.

## 3. Calling a function

Write the function name followed by parentheses to call it.

```python
def greet():
    print("Hello!")

greet()
```

Output:

```text
Hello!
```

The call tells Python to execute the instructions inside the function.

## 4. A function can be called more than once

```python
def greet():
    print("Welcome to Python!")

greet()
greet()
greet()
```

Output:

```text
Welcome to Python!
Welcome to Python!
Welcome to Python!
```

The function definition is written once, but the function is called three times.

## 5. Why use functions?

Without a function, the same instructions may need to be repeated:

```python
print("Welcome!")
print("Let's learn Python.")

print("Welcome!")
print("Let's learn Python.")
```

With a function:

```python
def show_welcome():
    print("Welcome!")
    print("Let's learn Python.")

show_welcome()
show_welcome()
```

Functions make repeated tasks easier to manage. If the instructions need to change, we can update the function in one place.

## 6. Function execution order

Python runs instructions from top to bottom. When it reaches a function call, it runs that function's body, then continues after the call.

```python
def say_hello():
    print("Hello")

print("Start")
say_hello()
print("Finish")
```

Output:

```text
Start
Hello
Finish
```

## 7. Common beginner mistakes

- Defining a function but never calling it.
- Forgetting the parentheses when calling a function.
- Forgetting the colon after the function header.
- Not indenting the function body.
- Writing the function call before the definition has been executed.
- Expecting the function body to run when Python reads the `def` line.

## 8. Practice exercises

### Exercise 1: First function

Create a function named `say_hello` that prints `Hello, student!`. Call it once.

Expected output:

```text
Hello, student!
```

### Exercise 2: Repeat a task

Create a function named `show_message` that prints two lines:

```text
Keep practising.
Small steps matter.
```

Call the function three times.

Expected behaviour: both lines appear three times.

### Exercise 3: Predict the output

Without running the code first, write the output:

```python
def first():
    print("A")

def second():
    print("B")

print("Start")
second()
first()
print("End")
```

Expected output:

```text
Start
B
A
End
```

### Exercise 4: Function or normal instruction?

Explain the difference between these two lines:

```python
def greet():
    print("Hello")

greet()
```

Expected explanation: the first line defines the function. The second line calls it and runs its body.

## Teaching notes

Ask the learner to predict whether a message will appear after the function is defined but before it is called. Then run the code to check the prediction.

Keep the first examples free from parameters and return values. The only goal here is to understand definition and calling.

## Quick check

The learner is ready to continue when they can define a function, call it, explain why the body does not run at definition time, and trace the order of function calls.
