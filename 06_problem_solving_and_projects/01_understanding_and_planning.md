# Understanding and Planning a Problem

## Learning objectives

By the end of this lesson, a learner should be able to:

- Read a problem and identify what it is asking.
- Identify the information a program needs.
- Identify what the program should display or return.
- Split a task into smaller steps.
- Write simple pseudocode before coding.

## 1. Think before writing code

When a problem is given, do not start typing Python immediately.

First answer three questions:

1. What information do I have?
2. What do I need to calculate or decide?
3. What should the program show at the end?

This gives us a clear direction.

## 2. Example: Calculate the total price

**Problem:** A shop sells notebooks for ₹40 each. Ask the customer how many notebooks they want and calculate the total price.

Before coding:

- Input: number of notebooks.
- Processing: number of notebooks multiplied by 40.
- Output: total price.

Pseudocode:

```text
START
    Ask how many notebooks the customer wants
    Multiply the quantity by 40
    Display the total price
END
```

Python example:

```python
price = 40
quantity = int(input("How many notebooks do you want? "))

total = price * quantity

print("Total price:", total)
```

Example run:

```text
How many notebooks do you want? 3
Total price: 120
```

## 3. Split a larger task into smaller parts

Consider a program that checks whether a student has passed.

Instead of thinking about the entire program at once, split it:

1. Ask for the student's marks.
2. Check whether the marks are at least 40.
3. Display "Pass" if the condition is true.
4. Otherwise, display "Fail".

Python example:

```python
marks = int(input("Enter marks: "))

if marks >= 40:
    print("Pass")
else:
    print("Fail")
```

## 4. When should we use functions?

When a task has separate responsibilities, functions can help organise the code. For example, one function can calculate a total and another can display a result.

Do not create a function for every single line. Use a function when it gives a task a clear name or makes code easier to reuse.

## 5. Common planning mistakes

- Starting to code before understanding the requirement.
- Forgetting to identify what type of input is needed.
- Mixing up the input, calculation, and output.
- Trying to solve every part at the same time.
- Ignoring what should happen for unusual inputs.

## Practice exercises

### Exercise 1: Age next year

Write the steps in plain language or pseudocode for a program that asks for a person's age and displays their age next year.

**Expected behaviour:** If the input is 15, the program should display 16.

### Exercise 2: Even or odd

Plan a program that asks for a whole number and reports whether it is even or odd.

**Expected behaviour:** 8 should produce "Even"; 7 should produce "Odd".

### Exercise 3: Shopping total

A customer buys 4 pens. Each pen costs ₹10. Write pseudocode to calculate and display the total.

**Expected behaviour:** The total should be 40.

### Exercise 4: Largest of two numbers

Write the steps for a program that asks for two numbers and displays the larger number. Also decide what should happen if both numbers are equal.

**Expected behaviour:** Inputs 12 and 9 should display 12. Equal inputs should be reported as equal.

### Exercise 5: Plan a login check

Write pseudocode for a simple program that asks for a password and checks it against a fixed password chosen in the program.

**Expected behaviour:** A matching password should display "Login successful". Any other input should display "Incorrect password".

## Teaching notes

Ask the learner to explain the input, processing, and output before writing code. Accept clear plain-language steps; pseudocode does not need to follow one strict format. For the largest-number exercise, make sure the learner handles equal values rather than only comparing which value is greater.
