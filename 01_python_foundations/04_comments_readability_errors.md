# Lesson 4: Comments, Readable Code, and Common Errors

## Learning goals

A learner should be able to write a single-line comment, use meaningful variable names and consistent formatting, recognize common syntax errors, read a basic error message without panicking, and debug a small program systematically.

## 1. Comments

A comment is text in source code intended for people reading the program. Python ignores the comment when executing the code.

~~~python
# Store the student's score
score = 85

# Display the score
print(score)
~~~

A single-line comment begins with #. Use comments to explain the purpose or reasoning when it is not obvious from the code. Avoid adding a comment that merely repeats every line.

Less helpful:

~~~python
# Set score to 85
score = 85
~~~

This is not wrong, but it may add little value because the code is already clear. A comment explaining why a special rule is used can be more useful.

## 2. Readable code

Compare these examples:

~~~python
x=5
y=3
z=x*y
print(z)
~~~

And:

~~~python
price = 5
quantity = 3
total_price = price * quantity

print(total_price)
~~~

Both work, but the second makes the purpose of each value clearer.

Good habits:

- Choose variable names that explain what a value represents.
- Use lowercase words separated by underscores, such as total_price.
- Put spaces around binary operators: total = price * quantity.
- Keep indentation consistent.
- Split a long task into small steps when it improves clarity.
- Use comments for intent or reasoning, not to narrate every obvious line.

Python does not require spaces around = for assignment, but the conventional style is name = value.

## 3. Syntax errors

A syntax error means Python cannot parse the code as written.

Missing closing parenthesis:

~~~python
print("Hello"
~~~

Correct version:

~~~python
print("Hello")
~~~

Missing closing quote:

~~~python
print("Hello)
~~~

Correct version:

~~~python
print("Hello")
~~~

Incorrect spelling or capitalization:

~~~python
Print("Hello")
~~~

Correct version:

~~~python
print("Hello")
~~~

Python is case-sensitive, so Print and print are different names.

## 4. Syntax errors versus runtime errors

These terms describe different kinds of problems:

- **Syntax error:** Python cannot understand the structure of the code.
- **Runtime error:** the program starts running but encounters a problem during execution, such as trying to convert "hello" to an integer.
- **Logic error:** the program runs, but it does not do what the programmer intended.

Examples:

Syntax error:

~~~python
if True
    print("Hi")
~~~

Runtime error:

~~~python
age = int("twelve")
~~~

Logic error:

~~~python
length = 5
width = 3
area = length + width
print(area)
~~~

The last program runs, but the area formula should multiply length by width. The correct expression is length * width.

At this stage, the point is to help learners identify which kind of problem they are seeing, not memorize every possible exception.

## 5. A simple debugging routine

When a program fails or produces the wrong result:

1. Read the last line of the error message first, then inspect the line number and traceback context.
2. Find the line Python points to. The actual cause can sometimes be on the line just before it.
3. Check spelling, capitalization, quotes, parentheses, and indentation.
4. Check the type and value of the variables involved.
5. Run the smallest relevant part of the program again.
6. Change one thing at a time so you know which change helped.

Do not tell a learner that an error means they are bad at programming. Errors are feedback about the current code. The skill is learning to investigate them.

## 6. How to guide a learner without taking over

Try prompts such as:

- “What were you expecting the program to do?”
- “What does the error message tell us?”
- “Which line should we inspect first?”
- “What type of value is stored in this variable?”
- “Can we test one small change?”

Give enough help to keep the learner moving, but let them make the correction whenever possible.

## 7. Practice example: input and type conversion

A common beginner mistake is forgetting that input() returns a string.

~~~python
name = input("Enter your name: ")
age = input("Enter your age: ")

print("Hello", name)

# Try to calculate the age next year.
next_age = age + 1

print("Next year you will be", next_age)
~~~

Here, age is a string because it came from input(). The expression age + 1 therefore raises a TypeError because Python cannot add a string and an integer.

One fix is to convert the input to an integer immediately:

~~~python
age = int(input("Enter your age: "))
~~~

For teaching beginners, it can also be useful to show the conversion as two separate steps first:

~~~python
age = input("Enter your age: ")
print(type(age))

age = int(age)
next_age = age + 1
~~~

This makes the change in type visible and reinforces the pattern: input, string, conversion, calculation.

## Quick check

Find and fix the problems in this program:

~~~python
student name = input("Name: ")
score = input("Score: ")
print("Welcome " student name)
print(score + 5)
~~~

There is more than one issue. Identify them before checking the instructor solutions.
