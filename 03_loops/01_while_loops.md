# While Loops

## Teaching goal

A student should understand a `while` loop as repetition controlled by a condition.

The key mental model is:

> Check the condition. If it is true, run the body. Then check the condition again. Keep going until the condition becomes false.

## 1. Basic syntax

```python
while condition:
    # repeated code
```

Example:

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

Output:

```text
1
2
3
4
5
```

The condition is checked before every iteration.

## 2. The execution flow

For the example above:

```text
count = 1
↓
Is count <= 5? Yes
↓
print count
↓
count becomes 2
↓
Check condition again
↓
...
↓
count becomes 6
↓
Is count <= 5? No
↓
Stop the loop
```

This is the most important mental model for beginners.

## 3. Why the variable must change

Consider:

```python
count = 1

while count <= 5:
    print(count)
```

`count` never changes, so the condition stays true and the loop does not naturally end.

The fix is to update the control variable:

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

A good teaching phrase is:

> If your `while` condition depends on a variable, make sure something inside the loop can eventually make that condition false.

## 4. `while` versus `for`

A `for` loop is natural when iterating over a known sequence or range:

```python
for number in range(1, 6):
    print(number)
```

A `while` loop is natural when we want to continue based on a condition:

```python
password = ""

while password != "python123":
    password = input("Enter the password: ")

print("Access granted")
```

The number of attempts is not fixed in the code. The loop continues until the condition becomes false.

Do not teach `for` and `while` as strict rules such as "`for` is for numbers and `while` is for conditions." A `for` loop can iterate over strings and lists, and a `while` loop can be used for many kinds of repetition. Teach the mental difference instead.

## 5. User-controlled repetition

`while` loops are useful when the user decides when to stop.

Example:

```python
choice = "yes"

while choice == "yes":
    print("Running the program...")
    choice = input("Continue? yes/no: ")
```

The loop continues while the condition remains true.

## 6. `break` in a `while` loop

`break` immediately stops the loop.

```python
while True:
    command = input("Enter 'quit' to stop: ")

    if command == "quit":
        break

    print("You entered:", command)
```

`while True` creates a loop whose condition is always true, so there must be another way to stop it. Here, `break` provides that exit.

This pattern is useful, but beginners should first understand ordinary condition-controlled loops so that `while True` does not feel magical.

## 7. `continue` in a `while` loop

`continue` skips the rest of the current iteration and returns to the condition check.

```python
number = 0

while number < 5:
    number += 1

    if number == 3:
        continue

    print(number)
```

Output:

```text
1
2
4
5
```

In a `while` loop, be especially careful that the control variable is updated before `continue` when necessary. Otherwise, `continue` can accidentally prevent the condition from ever becoming false.

## 8. Counters and accumulators

The same patterns used with `for` loops work with `while` loops.

Counter:

```python
count = 0

while count < 5:
    count += 1

print(count)
```

Accumulator:

```python
number = 1
total = 0

while number <= 5:
    total += number
    number += 1

print(total)
```

Notice that a `while` loop often requires us to manage the control variable ourselves.

## 9. Nested `while` loops

A `while` loop can contain another `while` loop, but beginners should only use nested loops after they are comfortable tracing one loop.

Example:

```python
row = 1

while row <= 3:
    column = 1

    while column <= 2:
        print(row, column)
        column += 1

    row += 1
```

The inner loop completes before the outer loop moves to its next iteration.

## 10. Common beginner mistakes

### Forgetting to update the control variable

```python
count = 1

while count <= 5:
    print(count)
```

This does not naturally terminate because `count` never changes.

### Updating in the wrong place

Be careful when `continue` is used. If the update happens after `continue`, that update may never run for a particular iteration.

### Using the wrong condition

Small changes such as `<` versus `<=` can change whether the final value is included.

### Accidentally creating an infinite loop

An infinite loop is not automatically a Python error. The program may simply be following instructions that never make the condition false.

## 11. Practical example: number guessing

A simple guessing game is a good way to demonstrate condition-controlled repetition:

```python
target = 7
guess = 0

while guess != target:
    guess = int(input("Guess the number: "))

print("Correct!")
```

The loop continues because the guess is not yet equal to the target.

Later, this can be extended with hints such as "too high" and "too low".

## 12. Practice

### Exercise 1: Countdown

Print numbers from 10 down to 1 using a `while` loop.

### Exercise 2: Keep asking

Keep asking the user for a password until they enter the correct password.

### Exercise 3: Sum until zero

Keep asking the user for numbers and add them to a total. Stop when the user enters `0`.

### Exercise 4: Guessing game

Create a number guessing game where the user keeps guessing until they find the target number.

### Exercise 5: Skip a value

Print numbers from 1 to 10 but skip 5 using `continue`.

### Exercise 6: Menu loop

Create a simple menu that repeatedly asks the user to choose an option until they choose `0` to exit.

## 13. Teaching notes

### Start with a real condition

A simple example such as:

```python
while count <= 5:
```

makes the control flow visible. Do not begin with `while True` unless there is a reason to introduce that pattern.

### Trace the loop manually

Ask the student:

> "What is the value of `count` before the first check?"

Then:

> "What happens inside the loop?"

Then:

> "What is `count` now, and what does the condition become?"

This makes the loop feel predictable rather than magical.

### Connect to `if`

The student already knows that `if` checks a condition once.

A useful explanation is:

> `if` asks the question once. `while` keeps asking the question after each iteration.

### Emphasise termination

Whenever a student writes a `while` loop, ask:

> "What will eventually make this condition false?"

That single question catches many beginner mistakes.

## Quick check

A student is ready to move on when they can explain:

1. When the condition of a `while` loop is checked.
2. Why the control variable usually needs to change.
3. How a `while` loop differs mentally from a `for` loop.
4. What causes an infinite loop.
5. What `break` does.
6. Why `continue` requires extra care in a `while` loop.
