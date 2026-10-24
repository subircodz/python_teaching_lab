# Lesson 1: Running Python, Output, and Input

## Learning goals

A learner should be able to run a short Python program, use print() to display information, use input() to receive keyboard input, explain why input from input() is text by default, and make a simple interactive program.

## 1. What is a Python program?

A program is a set of instructions that a computer follows. Python is a programming language that lets us write those instructions in a readable form.

~~~python
print("Hello, world!")
~~~

Expected output:

~~~text
Hello, world!
~~~

Explain it simply: “We give Python an instruction. Here, the instruction is to display a message on the screen.”

Text inside quotes is a string. The parentheses contain the value passed to print().

## 2. Displaying values with print()

~~~python
print("Welcome!")
print(12)
print(4 + 3)
~~~

Output:

~~~text
Welcome!
12
7
~~~

print() can display text, numbers, and the result of an expression. Python evaluates 4 + 3 first, then displays 7.

We can display multiple values in one call:

~~~python
name = "Mira"
age = 12
print("Name:", name, "Age:", age)
~~~

Output:

~~~text
Name: Mira Age: 12
~~~

By default, print() separates multiple arguments with a space and ends with a newline.

## 3. Receiving input with input()

~~~python
name = input("What is your name? ")
print("Hello,", name)
~~~

If the user types Mira, the program displays:

~~~text
What is your name? Mira
Hello, Mira
~~~

The prompt inside input() is shown to the user. The text the user types is returned by input() and can be stored in a variable.

Important: input() returns a string, even when the user types digits.

## 4. Why two number inputs can join together

~~~python
first = input("First number: ")
second = input("Second number: ")
print(first + second)
~~~

If the user enters 5 and 3, the result is 53. That is because first contains the string "5" and second contains the string "3". For strings, + joins text together. This is called concatenation.

To add the numbers mathematically:

~~~python
first = int(input("First number: "))
second = int(input("Second number: "))
print(first + second)
~~~

With inputs 5 and 3, the result is 8. This example introduces type conversion. The next lesson explains it in more detail.

## 5. A useful first program

~~~python
name = input("Enter your name: ")
favourite_subject = input("What is your favourite subject? ")

print()
print("Nice to meet you,", name)
print("You enjoy", favourite_subject)
~~~

The empty print() creates a blank line. This is a small example of a program that takes input and gives output.

## Common beginner mistakes

- **Forgetting quotes around text:** print(Hello) makes Python look for a variable named Hello. Use print("Hello") to display the word.
- **Misspelling a function:** Print("Hi") is not the same as print("Hi"). Python names are case-sensitive.
- **Forgetting a closing quote or parenthesis:** Python reports a syntax error because the instruction is incomplete.
- **Expecting input to be numeric:** input() returns text. Convert it when arithmetic is needed.
- **Confusing the prompt with the answer:** The prompt is the message inside input(); the user supplies the response.

## How to respond when a learner is stuck

Instead of immediately fixing the code, ask them to inspect one thing at a time:

1. “What do you expect this line to do?”
2. “What value did you type?”
3. “Is that value currently text or a number?”
4. “Let's run it and compare the result with your prediction.”

Keep the focus on understanding the behaviour, not on making the learner feel bad for a mistake.

## Quick check

Predict the output before running this:

~~~python
city = input("City: ")
print("I live in", city)
~~~

Then change the program to ask for two pieces of information and display both.
