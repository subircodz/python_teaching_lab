# Python Foundations: Practice Exercises

These exercises are intended for guided coding practice after the matching lesson. Ask learners to run their code and test more than one input, rather than only writing a solution that looks correct.

Do not show the instructor solutions until the learner has made a genuine attempt.

## Exercise 1: Personal introduction

Write a program that asks for a learner's name and favourite hobby, then prints a friendly message using both answers.

Requirements:
- Use input() twice.
- Store each answer in a clearly named variable.
- Use print() to display the result.

Test: Try two different names and hobbies.

## Exercise 2: Age next year

Ask the user for their age and display how old they will be next year.

Requirements:
- Convert the input to an integer.
- Add one to the age.
- Display a complete sentence.

Test: Try ages 10 and 15.

## Exercise 3: Rectangle calculator

Ask for a rectangle's length and width. Display its area and perimeter.

Formulas:
- Area = length × width
- Perimeter = 2 × (length + width)

Requirements:
- Convert the measurements to numbers.
- Use meaningful variable names.
- Display both answers with labels.

Test: Use length 5 and width 3. The area should be 15 and perimeter should be 16.

## Exercise 4: Shopping total

Ask for the price of one item and the quantity purchased. Calculate and display the total cost.

Requirements:
- Use a numeric type appropriate for the price and quantity.
- Use multiplication for the total.
- Include a label in the output.

Test: Price 19.99, quantity 3. The total should be approximately 59.97.

## Exercise 5: Time conversion

Ask the user for a total number of minutes. Display how many whole hours and remaining minutes that represents.

Hint: Use floor division and remainder.

Test: For 135 minutes, the answer should be 2 hours and 15 minutes.

## Exercise 6: Fix the beginner program

The following program contains multiple errors:

~~~python
name = input("Enter your name: ")
age = input("Enter your age: ")
print("Hello " + name)
print("Next year you will be " + age + 1)
~~~

Fix it so the final line displays the user's age next year.

Requirements:
- Keep the program interactive.
- Convert the age to a suitable numeric type.
- Avoid adding a number directly to a string.

## Exercise 7: Predict, then run

Without running the program first, write down the output of each line. Then run it to check.

~~~python
print(10 + 2 * 3)
print((10 + 2) * 3)
print(17 // 5)
print(17 % 5)
print("go" * 3)
print("4" + "6")
~~~

Explain any result that surprised you.

## Exercise 8: Make a mini receipt

Create a program that asks for:
- The name of an item
- Its price
- The quantity purchased

Display a small receipt containing the item, quantity, unit price, and total price.

Extension: Ask for a fixed delivery fee and show the final amount after adding it.

## Instructor review guide

A solution is ready for review when it runs without syntax errors, uses suitable data types for calculations, has understandable variable names and output, and the learner can explain the main steps. The learner should test at least two sets of inputs where applicable.

If the result is incorrect, ask the learner to trace the values rather than replacing their whole program with a finished solution.
