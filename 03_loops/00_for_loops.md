# For Loops

## Teaching goal

A student should understand a `for` loop as a way to repeat a block of code by taking values one at a time from an iterable.

The goal is not to memorise syntax. The student should be able to explain what happens during each iteration.

## 1. The mental model

A loop is useful when the same operation needs to happen repeatedly.

Instead of writing:

```python
print("Hello")
print("Hello")
print("Hello")
```

we can tell Python to repeat the block:

```python
for i in range(3):
    print("Hello")
```

The important idea is:

> Take the next value, put it into the loop variable, run the indented block, then move to the next value.

## 2. Basic syntax

```python
for item in sequence:
    # repeated code
```

Example:

```python
for number in range(5):
    print(number)
```

Output:

```text
0
1
2
3
4
```

`number` is just a variable. It receives one value at a time. The name could be `i`, `number`, `item`, or another meaningful name.

## 3. `range()`

`range()` is commonly used when we want a sequence of numbers.

```python
range(5)        # 0, 1, 2, 3, 4
range(2, 6)     # 2, 3, 4, 5
range(1, 10, 2) # 1, 3, 5, 7, 9
```

The stop value is excluded.

A useful way to teach this is:

> Start here, stop before here, optionally move by this step.

Examples:

```python
for n in range(1, 6):
    print(n)
```

prints 1 through 5.

```python
for n in range(10, 0, -2):
    print(n)
```

prints 10, 8, 6, 4, 2.

## 4. The loop variable changes each iteration

```python
for number in range(3):
    print("Current number:", number)
```

Python effectively goes through these values:

```text
number = 0
number = 1
number = 2
```

The loop variable is not special. It is simply assigned the next value before the body runs.

## 5. Iterating over strings

A `for` loop does not only work with numbers.

```python
name = "Subir"

for character in name:
    print(character)
```

Each iteration receives the next character.

This introduces the broader idea that `for` loops can iterate over collections and other iterable objects.

## 6. Iterating over lists

```python
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)
```

The loop variable receives each list element in order.

This is often more useful and readable than manually using indexes when the index is not needed.

## 7. When the index is actually needed

If we need both the position and the value, `enumerate()` is a good tool:

```python
fruits = ["apple", "banana", "mango"]

for index, fruit in enumerate(fruits):
    print(index, fruit)
```

Output:

```text
0 apple
1 banana
2 mango
```

This can be introduced after basic loops, not at the beginning.

## 8. `break`

`break` stops the loop immediately.

```python
for number in range(1, 10):
    if number == 5:
        break
    print(number)
```

Output:

```text
1
2
3
4
```

The `break` statement is useful when we have found what we need or otherwise want to stop early.

## 9. `continue`

`continue` skips the rest of the current iteration and moves to the next one.

```python
for number in range(1, 6):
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

A useful distinction:

- `break` means stop the loop.
- `continue` means skip this iteration.

## 10. Counters and accumulators

Loops become much more useful when we keep track of something.

### Counter

```python
count = 0

for number in range(1, 6):
    count += 1

print(count)
```

The counter records how many times something happened.

### Accumulator

```python
total = 0

for number in range(1, 6):
    total += number

print(total)
```

The accumulator keeps a running result.

This distinction is worth teaching clearly:

> A counter usually counts occurrences. An accumulator usually builds a result.

## 11. Nested `for` loops

A loop can contain another loop.

```python
for row in range(3):
    for column in range(2):
        print(row, column)
```

The inner loop completes all its iterations for each iteration of the outer loop.

For beginner students, start with simple examples such as rows and columns rather than complicated patterns.

## 12. Common beginner mistakes

### Forgetting the colon

```python
for number in range(5)
    print(number)
```

The colon is required.

### Incorrect indentation

```python
for number in range(5):
print(number)
```

The loop body must be indented.

### Expecting the stop value from `range()`

```python
for number in range(5):
    print(number)
```

This prints 0 through 4, not 5.

### Accidentally creating an infinite-looking workload

Be careful with large ranges or nested loops. Explain that the program may be doing exactly what we asked, even when the result is surprising.

### Changing the wrong variable

Students sometimes confuse the loop variable with a separate counter or accumulator. Encourage meaningful names when the role is not obvious.

## 13. `for` loop versus `while` loop

Use a `for` loop when you naturally have a sequence or collection to iterate over, or when you know the iteration range.

Use a `while` loop when repetition should continue while a condition remains true.

Example idea:

```python
for number in range(5):
    print(number)
```

means roughly:

> Repeat for these five values.

A `while` loop is more like:

> Keep repeating while this condition is true.

Teach `while` separately before asking students to choose between the two.

## 14. Practice

### Exercise 1: Counting

Print the numbers from 1 to 10 using a `for` loop.

### Exercise 2: Even numbers

Print the even numbers from 2 to 20.

### Exercise 3: String iteration

Ask the user for a word and print each character on a separate line.

### Exercise 4: Sum

Calculate the sum of the numbers from 1 to 100.

### Exercise 5: Count matches

Given:

```python
numbers = [2, 5, 2, 8, 2, 10]
```

Count how many times `2` appears without using `list.count()`.

### Exercise 6: Stop early

Search this list for `7` and stop as soon as you find it:

```python
numbers = [3, 8, 4, 7, 9, 2]
```

Use `break`.

### Exercise 7: Skip values

Print numbers from 1 to 10 but skip 5. Use `continue`.

## 15. Teaching notes

### Explain before showing syntax

Start with repetition:

> "What would you do if you needed to run the same code 100 times?"

Then introduce the loop as a way of expressing that repetition.

### Make execution visible

For a first example, use `print(number)` rather than hiding the loop variable. Students can see the variable changing.

### Ask prediction questions

Useful questions include:

- "What will the first value of `number` be?"
- "How many times will this block run?"
- "What is the last value?"
- "What happens when `number == 5`?"
- "Does `break` skip one iteration or stop the loop?"

These questions are more useful than asking students to memorise definitions.

### Watch for the biggest misconception

Students often think `range(5)` means "numbers 1 to 5". Reinforce that the stop value is excluded.

### Connect to prior knowledge

Students already know `if`. Show that `if` makes a decision once when execution reaches it, while a loop can make the same decision repeatedly as it processes values.

## Quick check

A student is ready to move on when they can explain:

1. What a `for` loop does.
2. What the loop variable represents.
3. Why `range(5)` gives five iterations.
4. The difference between `break` and `continue`.
5. The difference between a counter and an accumulator.
6. Why a `for` loop is often natural for processing a list or string.
