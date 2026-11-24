# Tracing, Testing, and Debugging

## Learning objectives

By the end of this lesson, a learner should be able to:

- Trace a short program one line at a time.
- Predict the output before running code.
- Use test inputs to check program behaviour.
- Recognise common beginner errors.
- Use error messages and print statements to investigate a problem.

## 1. What is tracing?

Tracing means following a program step by step to understand how its values change.

Example:

```python
total = 0

for number in range(1, 4):
    total = total + number

print(total)
```

Trace the value of `total`:

| Loop value | Calculation | New total |
|---:|---|---:|
| 1 | 0 + 1 | 1 |
| 2 | 1 + 2 | 3 |
| 3 | 3 + 3 | 6 |

Output:

```text
6
```

The important habit is to follow the code in execution order instead of guessing.

## 2. Predict before running

Read this code and predict its output:

```python
score = 5
score = score + 2
score = score * 2

print(score)
```

The value changes from 5 to 7, then from 7 to 14. The output is 14.

## 3. What is testing?

Testing means checking whether a program behaves as expected for different inputs.

Suppose a program should say whether a number is positive, negative, or zero.

Useful test cases:

| Input | Expected result |
|---:|---|
| 8 | Positive |
| -3 | Negative |
| 0 | Zero |

Testing only with 8 is not enough. The zero and negative cases also matter.

## 4. What is debugging?

Debugging is the process of finding and fixing problems in a program.

Common beginner errors:

- **Syntax error:** Python cannot understand the code structure.
- **NameError:** A name is used before it has been defined, or its spelling is wrong.
- **TypeError:** An operation is used with an unsuitable type.
- **ValueError:** A value has the right general type of input but cannot be converted as requested, such as converting "hello" to an integer.
- **Logic error:** The program runs, but the result is wrong.

Example of a logic error:

```python
length = 5
width = 3

area = length + width
print(area)
```

This code runs, but it uses addition instead of multiplication. The correct area calculation is:

```python
area = length * width
```

## 5. A simple debugging method

1. Read the error message carefully.
2. Find the line mentioned in the traceback.
3. Check the names, values, and types used on that line.
4. Use a small print statement if you need to inspect a value.
5. Change one thing at a time.
6. Run the program again with the same test input.
7. Test other inputs to make sure the fix did not create another problem.

## Practice exercises

### Exercise 1: Predict the output

Without running the code, write the final output.

```python
value = 10
value = value - 4
value = value * 3
print(value)
```

**Expected result:** The output is 18.

### Exercise 2: Trace a loop

Trace the value of `count` and predict the output.

```python
count = 0

for number in range(1, 5):
    count = count + 1

print(count)
```

**Expected result:** The output is 4.

### Exercise 3: Find the logic error

The program should calculate the average of two numbers.

```python
first = 10
second = 20

average = first + second / 2
print(average)
```

**Expected result:** The correct average is 15. Explain why the original expression gives a different result and correct it using parentheses.

### Exercise 4: Test a condition

A program should display "Eligible" when age is 18 or above.

**Expected test cases:**

- 17 should display "Not eligible".
- 18 should display "Eligible".
- 25 should display "Eligible".

Write the condition and test all three values.

### Exercise 5: Investigate an error

Run this code and identify the error:

```python
age = input("Enter your age: ")
next_year = age + 1
print(next_year)
```

**Expected result:** It raises a TypeError because `input()` returns a string. Convert the input to an integer before adding 1.

## Teaching notes

Do not treat every error as a failure. Ask the learner what Python was trying to do and what value or type it received. For logic errors, the program may run normally, so compare the actual output with the expected result.
