# Instructor Solutions: Loops

These are instructor reference solutions. Students should work from the exercises in the lesson files rather than seeing these answers first.

## For loop exercises

### Exercise 1: Counting

```python
for number in range(1, 11):
    print(number)
```

### Exercise 2: Even numbers

```python
for number in range(2, 21, 2):
    print(number)
```

### Exercise 3: String iteration

```python
word = input("Enter a word: ")

for character in word:
    print(character)
```

### Exercise 4: Sum

```python
total = 0

for number in range(1, 101):
    total += number

print(total)
```

### Exercise 5: Count matches

```python
numbers = [2, 5, 2, 8, 2, 10]
count = 0

for number in numbers:
    if number == 2:
        count += 1

print(count)
```

### Exercise 6: Stop early

```python
numbers = [3, 8, 4, 7, 9, 2]

for number in numbers:
    if number == 7:
        break
    print(number)
```

If the teaching goal is specifically to demonstrate that the value was found, an alternative is:

```python
numbers = [3, 8, 4, 7, 9, 2]

for number in numbers:
    if number == 7:
        print("Found it!")
        break
```

### Exercise 7: Skip values

```python
for number in range(1, 11):
    if number == 5:
        continue
    print(number)
```

## While loop exercises

### Exercise 1: Countdown

```python
number = 10

while number >= 1:
    print(number)
    number -= 1
```

### Exercise 2: Keep asking

```python
password = ""

while password != "python123":
    password = input("Enter the password: ")

print("Correct password!")
```

### Exercise 3: Sum until zero

```python
total = 0

number = int(input("Enter a number (0 to stop): "))

while number != 0:
    total += number
    number = int(input("Enter a number (0 to stop): "))

print("Total:", total)
```

A useful teaching extension is to ask how the repeated input could be structured so that the first input is not written separately.

### Exercise 4: Guessing game

```python
target = 7
guess = 0

while guess != target:
    guess = int(input("Guess the number: "))

print("Correct!")
```

### Exercise 5: Skip a value

```python
number = 0

while number < 10:
    number += 1

    if number == 5:
        continue

    print(number)
```

Notice that the increment happens before `continue`. This prevents the loop from getting stuck when `number` reaches 5.

### Exercise 6: Menu loop

```python
choice = -1

while choice != 0:
    print("1. Say hello")
    print("2. Show a message")
    print("0. Exit")

    choice = int(input("Choose an option: "))

    if choice == 1:
        print("Hello!")
    elif choice == 2:
        print("Python is fun!")
    elif choice == 0:
        print("Goodbye!")
    else:
        print("Invalid option")
```

## Teaching follow-ups

When reviewing a solution, do not only ask whether the output is correct. Ask the student to explain:

- What value does the loop variable have on the first iteration?
- What makes the loop continue?
- What makes it stop?
- Where is the counter or accumulator changed?
- What would happen if that line were removed?
- Could the same task be written with the other loop type?

The aim is to check whether the student understands the execution flow rather than whether they memorised a pattern.
