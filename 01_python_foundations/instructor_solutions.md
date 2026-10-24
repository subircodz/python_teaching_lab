# Instructor Solutions: Python Foundations

Use these solutions to check learner work after they have attempted the exercises. There can be other correct approaches. Ask learners to explain their choices rather than requiring their code to match these examples character for character.

## Exercise 1: Personal introduction

~~~python
name = input("What is your name? ")
hobby = input("What is your favourite hobby? ")

print("Hello", name + "!")
print("You enjoy", hobby + ".")
~~~

## Exercise 2: Age next year

~~~python
age = int(input("How old are you? "))
next_year_age = age + 1

print("Next year, you will be", next_year_age)
~~~

## Exercise 3: Rectangle calculator

~~~python
length = float(input("Enter the length: "))
width = float(input("Enter the width: "))

area = length * width
perimeter = 2 * (length + width)

print("Area:", area)
print("Perimeter:", perimeter)
~~~

For length 5 and width 3, the area is 15.0 and the perimeter is 16.0. Using int() instead of float() is also acceptable if the exercise only allows whole-number measurements.

## Exercise 4: Shopping total

~~~python
price = float(input("Price of one item: "))
quantity = int(input("Quantity: "))

total = price * quantity
print("Total cost:", total)
~~~

For introductory practice, this is sufficient. If the course requires reliable financial calculations, teach decimal.Decimal in a separate lesson rather than implying that binary floating-point is exact for every decimal.

## Exercise 5: Time conversion

~~~python
total_minutes = int(input("Enter total minutes: "))

hours = total_minutes // 60
remaining_minutes = total_minutes % 60

print(hours, "hour(s) and", remaining_minutes, "minute(s)")
~~~

For 135 minutes, this displays 2 hours and 15 minutes.

## Exercise 6: Fix the beginner program

One clear solution:

~~~python
name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("Hello " + name)
print("Next year you will be", age + 1)
~~~

The important correction is converting the age input to an integer before adding one. The last print() accepts multiple arguments, so it can display text and a number without manually concatenating them.

## Exercise 7: Predict, then run

Expected output:

~~~text
16
36
3
2
gogogo
46
~~~

Explanation:
- Multiplication happens before addition in 10 + 2 * 3.
- Parentheses make the addition happen first in (10 + 2) * 3.
- 17 // 5 gives the number of whole groups of five.
- 17 % 5 gives the remainder.
- Multiplying a string by 3 repeats the string three times.
- Adding two strings joins them, so "4" + "6" produces "46", not the number 10.

## Exercise 8: Mini receipt

~~~python
item_name = input("Item name: ")
unit_price = float(input("Unit price: "))
quantity = int(input("Quantity: "))

total_price = unit_price * quantity

print()
print("----- RECEIPT -----")
print("Item:", item_name)
print("Quantity:", quantity)
print("Unit price:", unit_price)
print("Total:", total_price)
~~~

Possible extension:

~~~python
delivery_fee = float(input("Delivery fee: "))
final_total = total_price + delivery_fee
print("Final total:", final_total)
~~~

## Debugging exercise from Lesson 4

Original code:

~~~python
student name = input("Name: ")
score = input("Score: ")
print("Welcome " student name)
print(score + 5)
~~~

One corrected version:

~~~python
student_name = input("Name: ")
score = int(input("Score: "))

print("Welcome", student_name)
print(score + 5)
~~~

Issues:
- Variable names cannot contain spaces, so use student_name.
- The print() call needs valid arguments separated by a comma or joined with a valid string operation.
- input() returns a string, so convert score before adding 5.

## Important instructor note

A learner may produce a correct solution that differs from these examples. Review whether it meets the task requirements, runs correctly, uses suitable types, and can be explained by the learner.
