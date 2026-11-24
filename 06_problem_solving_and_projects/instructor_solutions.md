# Instructor Solutions: Problem Solving and Mini Projects

These solutions are for instructor reference. Let learners attempt the exercises before showing complete code.

## Lesson 01: Understanding and Planning

### Exercise 1: Age next year

```python
age = int(input("Enter your age: "))
print("Next year you will be:", age + 1)
```

### Exercise 2: Even or odd

```python
number = int(input("Enter a whole number: "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

### Exercise 3: Shopping total

```python
quantity = 4
price = 10
total = quantity * price
print(total)
```

### Exercise 4: Largest of two numbers

```python
first = int(input("Enter first number: "))
second = int(input("Enter second number: "))

if first > second:
    print(first)
elif second > first:
    print(second)
else:
    print("Both numbers are equal")
```

### Exercise 5: Plan a login check

One possible pseudocode answer:

```text
Set the correct password
Ask the user to enter a password
If the entered password matches the correct password
    Display "Login successful"
Otherwise
    Display "Incorrect password"
```

## Lesson 02: Tracing, Testing, and Debugging

### Exercise 1

Output:

```text
18
```

### Exercise 2

The loop runs four times. The value of `count` becomes 1, 2, 3, and 4. Output:

```text
4
```

### Exercise 3

Division happens before addition in the original expression. Use parentheses:

```python
first = 10
second = 20

average = (first + second) / 2
print(average)
```

Output:

```text
15.0
```

### Exercise 4

```python
age = int(input("Enter age: "))

if age >= 18:
    print("Eligible")
else:
    print("Not eligible")
```

### Exercise 5

```python
age = int(input("Enter your age: "))
next_year = age + 1
print(next_year)
```

The original code raises a TypeError because `input()` returns a string.

## Project 03: Number Guessing Game

```python
secret_number = 7
attempts = 0

while True:
    guess = int(input("Guess the number: "))
    attempts += 1

    if guess < secret_number:
        print("Too low")
    elif guess > secret_number:
        print("Too high")
    else:
        print(f"Correct! You guessed it in {attempts} attempts.")
        break
```

### Random number extension

```python
import random

secret_number = random.randint(1, 20)
```

Replace the fixed secret number with this generated value. The rest of the basic game can remain the same.

## Project 04: Quiz Program

```python
score = 0

answer = input("1. Which keyword is used to define a function? ")
if answer.strip().lower() == "def":
    print("Correct!")
    score += 1
else:
    print("Incorrect. The expected answer is def.")

answer = input("2. Which data type stores True or False? ")
if answer.strip().lower() == "bool":
    print("Correct!")
    score += 1
else:
    print("Incorrect. The expected answer is bool.")

answer = input("3. Which loop repeats while a condition is true? ")
if answer.strip().lower() == "while":
    print("Correct!")
    score += 1
else:
    print("Incorrect. The expected answer is while.")

print("Your score:", score, "out of 3")
```

## Project 05: Calculator

```python
first = float(input("Enter first number: "))
second = float(input("Enter second number: "))
operator = input("Choose an operator (+, -, *, /): ")

if operator == "+":
    result = first + second
elif operator == "-":
    result = first - second
elif operator == "*":
    result = first * second
elif operator == "/":
    if second == 0:
        print("Cannot divide by zero.")
    else:
        result = first / second
else:
    print("Invalid operator.")

if operator in ("+", "-", "*") or (operator == "/" and second != 0):
    print("Result:", result)
```

## Instructor review checklist

- Check that the learner can explain the program requirements before coding.
- Ask for a plan or pseudocode before showing the solution.
- Test each project against every item in its test checklist.
- Ask the learner to explain why division by zero needs a separate check.
- Encourage small changes and retesting rather than rewriting the entire program.
