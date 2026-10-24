# Lesson 2: Variables, Data Types, and Type Conversion

## Learning goals

A learner should be able to store and reuse values with variables, recognize int, float, str, and bool, check a value's type with type(), convert compatible values using int(), float(), and str(), and explain common type-related errors.

## 1. Variables store values

~~~python
name = "Aarav"
age = 13
height = 1.52
~~~

A variable is a name that refers to a value. The = symbol assigns the value on the right to the name on the left. It does not mean “is equal to” in the mathematical comparison sense.

~~~python
score = 10
print(score)

score = 15
print(score)
~~~

Output:

~~~text
10
15
~~~

The second assignment updates the value associated with score.

### Naming variables

Good names describe what the value represents:

~~~python
student_name = "Aarav"
total_marks = 86
~~~

Python variable names can contain letters, digits, and underscores, but cannot start with a digit. Names are case-sensitive, so score and Score are different names. Use readable names such as total_price rather than vague names such as x, unless a short name makes sense for a small example.

## 2. Four common data types

| Type | Meaning | Example |
|---|---|---|
| int | Whole number | age = 13 |
| float | Number with a decimal component | height = 1.52 |
| str | Text | name = "Aarav" |
| bool | Truth value | is_ready = True |

Boolean values are written as True and False, with capital first letters.

Check a value's type:

~~~python
print(type(13))
print(type(1.52))
print(type("Aarav"))
print(type(True))
~~~

Output:

~~~text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
~~~

When teaching, explain the type by what the value represents and how Python treats it. A number written inside quotes is text:

~~~python
print(type(25))
print(type("25"))
~~~

The first is an integer. The second is a string.

## 3. Type conversion

Conversion changes a value from one type to another when the conversion is valid.

~~~python
age_text = "13"
age_number = int(age_text)
print(age_number + 1)
~~~

Output: 14.

Common conversions:

~~~python
print(int("25"))       # 25
print(float("2.5"))    # 2.5
print(str(25))         # "25"
print(float(7))        # 7.0
print(int(2.9))        # 2
~~~

Important details:

- int("25") works because the string represents an integer.
- float("2.5") works because the string represents a floating-point number.
- str(25) turns the number into text.
- int(2.9) truncates the fractional part and produces 2. It does not round to the nearest integer.
- int("2.5") raises ValueError, because the string is not written as an integer literal. Use float("2.5") if a decimal number is expected.

## 4. Converting user input

Because input() returns a string, convert the result before doing numeric calculations.

~~~python
price = float(input("Enter the price: "))
discount = float(input("Enter the discount amount: "))
final_price = price - discount

print("Final price:", final_price)
~~~

This is suitable for a simple demonstration. Real money calculations may need decimal arithmetic to avoid floating-point representation surprises. That detail can be introduced later if the course requires it.

## 5. Common type errors

### String plus string

~~~python
print("5" + "3")
~~~

Output: 53. Python concatenates the strings.

### Integer plus integer

~~~python
print(5 + 3)
~~~

Output: 8. Python adds the numbers.

### String plus integer

~~~python
age = input("Age: ")
print(age + 1)
~~~

This raises a TypeError, because Python does not automatically add text and an integer.

Fix:

~~~python
age = int(input("Age: "))
print(age + 1)
~~~

### Invalid conversion

~~~python
number = int("hello")
~~~

This raises a ValueError, because hello cannot be converted to an integer.

A beginner-friendly distinction:

- **TypeError:** an operation is being used with an unsuitable type.
- **ValueError:** the type is acceptable for the operation, but the value is unsuitable.

This is a useful first approximation. More nuanced cases can be taught when learners are ready.

## 6. Teaching prompts

Ask learners to predict each result before running it:

~~~python
print("7" + "2")
print(7 + 2)
print(int("7") + int("2"))
print(float("7.5") + 2)
~~~

If a learner gets an answer wrong, ask what type each value has before explaining the result. This encourages them to reason about the program rather than memorize outputs.

## Quick check

A learner writes:

~~~python
quantity = input("How many notebooks? ")
print(quantity * 2)
~~~

Ask what happens if they type 4, and why. Then show a corrected version that treats the input as a number.
