# Lesson 3: Operators and Expressions

## Learning goals

By the end of this lesson, a learner should be able to:

- Recognize common arithmetic, comparison, logical, and assignment operators.
- Predict the result of simple expressions.
- Explain the difference between `/`, `//`, and `%`.
- Use parentheses to make the order of calculation clear.
- Recognize that operator behaviour can depend on data type.
- Explain code examples in plain language.

## 1. What is an operator?

An operator tells Python to perform an operation. An expression combines values, variables, and operators to produce a result.

~~~python
total = 4 + 6  # Add 4 and 6, then store the result in the variable total.
print(total)   # Display the value stored in total: 10.
~~~

Here, `+` is the operator and `4 + 6` is an expression. Python evaluates the expression and assigns its result to `total`.

## 2. Arithmetic operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | Addition, or string concatenation | `7 + 3` | `10` |
| `-` | Subtraction | `7 - 3` | `4` |
| `*` | Multiplication | `7 * 3` | `21` |
| `/` | Division | `8 / 2` | `4.0` |
| `//` | Floor division | `17 // 5` | `3` |
| `%` | Remainder | `17 % 5` | `2` |
| `**` | Exponentiation, or power | `2 ** 4` | `16` |

~~~python
print(7 + 3)   # Add 7 and 3: 10.
print(7 - 3)   # Subtract 3 from 7: 4.
print(7 * 3)   # Multiply 7 by 3: 21.
print(8 / 2)   # Divide 8 by 2: 4.0, a float.
print(17 // 5) # Keep the floor of 17 divided by 5: 3.
print(17 % 5)  # Show the remainder after 17 is divided by 5: 2.
print(2 ** 4)  # Calculate 2 to the power of 4: 16.
~~~

Python's `/` operator returns a floating-point result, even when the answer is a whole number. For positive numbers, `//` gives the floor of the division result. With negative numbers, floor division rounds down toward negative infinity, so it is not always the same as simply removing the decimal part.

## 3. Understanding floor division and remainder

Imagine sharing 17 stickers equally among 5 students.

- Each student gets 3 whole stickers.
- 2 stickers remain.

~~~python
print(17 // 5)  # The number of whole stickers each student gets: 3.
print(17 % 5)   # The number of stickers left over: 2.
~~~

This is a useful way to explain the two operators. The remainder operator is also often used to check whether a number is divisible by another number.

~~~python
print(8 % 2)  # 8 divides evenly by 2, so the remainder is 0.
print(9 % 2)  # 9 leaves a remainder of 1 when divided by 2.
~~~

A common pattern is `number % 2 == 0`, which is true when an integer is even.

## 4. Order of operations and parentheses

Python follows operator precedence rules. Multiplication and division are evaluated before addition and subtraction, unless parentheses change the order.

~~~python
print(2 + 3 * 4)    # Multiplication first: 2 + 12, so the result is 14.
print((2 + 3) * 4)  # Parentheses first: 5 * 4, so the result is 20.
~~~

Output:

~~~text
14
20
~~~

A simplified arithmetic precedence guide:

1. Parentheses: `()`
2. Exponentiation: `**`
3. Multiplication, division, floor division, and remainder: `*`, `/`, `//`, `%`
4. Addition and subtraction: `+`, `-`

Operators at the same level usually evaluate from left to right. Exponentiation is a notable exception because it associates from right to left.

~~~python
print(10 - 2 * 3)  # Multiply first: 10 - 6 = 4.
print((10 - 2) * 3)  # Parentheses first: 8 * 3 = 24.
print(2 ** 3 ** 2)  # Evaluate 3 ** 2 first: 2 ** 9 = 512.
~~~

Use parentheses when they make the intended calculation easier to read, even when they are not strictly required.

## 5. Variables in expressions

~~~python
price = 40       # The price of one item is 40.
quantity = 3     # We want to buy 3 items.
total = price * quantity  # Multiply price by quantity: 120.

print("Total:", total)  # Display the label and the calculated total.
~~~

Output:

~~~text
Total: 120
~~~

Add a delivery fee:

~~~python
delivery_fee = 25  # Store the fixed delivery fee.
final_total = total + delivery_fee  # Add delivery to the item total.
print("Final total:", final_total)  # Display the final amount: 145.
~~~

## 6. Comparison operators

Comparison operators compare values and produce a Boolean result: `True` or `False`.

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `==` | Equal to | `5 == 5` | `True` |
| `!=` | Not equal to | `5 != 3` | `True` |
| `>` | Greater than | `8 > 5` | `True` |
| `<` | Less than | `2 < 1` | `False` |
| `>=` | Greater than or equal to | `5 >= 5` | `True` |
| `<=` | Less than or equal to | `4 <= 3` | `False` |

~~~python
age = 20  # Store a person's age.

print(age == 20)  # Check whether age equals 20: True.
print(age != 18)  # Check whether age differs from 18: True.
print(age > 18)   # Check whether age is greater than 18: True.
print(age < 18)   # Check whether age is below 18: False.
print(age >= 20)  # Check whether age is at least 20: True.
print(age <= 16)  # Check whether age is at most 16: False.
~~~

Remember the difference between `=` and `==`:

~~~python
score = 10       # One equals sign assigns 10 to score.
print(score == 10)  # Two equals signs check whether score equals 10: True.
~~~

## 7. Logical operators

Logical operators combine or reverse Boolean conditions.

| Operator | Meaning |
|---|---|
| `and` | True only when both conditions are true |
| `or` | True when at least one condition is true |
| `not` | Reverses a Boolean result |

~~~python
age = 22  # Store the age we want to check.

# Both comparisons must be true for the whole expression to be true.
print(age >= 18 and age <= 60)  # True: 22 is at least 18 and at most 60.

# Only one condition needs to be true for 'or' to return True.
print(age < 18 or age > 60)  # False: 22 is neither under 18 nor over 60.

# 'not' reverses the result of the comparison.
print(not (age >= 18))  # False: age >= 18 is True, and not True is False.
~~~

## 8. Assignment operators

Assignment operators update a variable using its current value.

| Operator | Example | Equivalent idea |
|---|---|---|
| `+=` | `score += 5` | Add 5 to score and store the new value |
| `-=` | `score -= 3` | Subtract 3 from score and store the new value |
| `*=` | `score *= 2` | Multiply score by 2 and store the new value |
| `/=` | `score /= 2` | Divide score by 2 and store the new value |
| `//=` | `score //= 2` | Floor-divide score by 2 and store the new value |
| `%=` | `score %= 3` | Store the remainder after division by 3 |
| `**=` | `score **= 2` | Square score and store the new value |

~~~python
score = 10  # Start with a score of 10.
score += 5  # Add 5: score is now 15.
score *= 2  # Multiply the updated score by 2: score is now 30.

print(score)  # Display the latest value: 30.
~~~

Each assignment updates the variable immediately. The next line uses the updated value.

~~~python
total = 20   # Start at 20.
total -= 4   # 20 - 4 = 16, so total becomes 16.
total //= 3  # 16 // 3 = 5, so total becomes 5.
total **= 2  # 5 ** 2 = 25, so total becomes 25.

print(total)  # Display the final value: 25.
~~~

## 9. The same operator can behave differently with different types

~~~python
print(5 + 3)       # Add two numbers: 8.
print("5" + "3")   # Join two strings together: 53.
print("ha" * 3)    # Repeat the string three times: hahaha.
~~~

Output:

~~~text
8
53
hahaha
~~~

The operator and the types of its operands together determine the behaviour. Not every combination is valid:

~~~python
print("5" + 3)  # This raises TypeError because a string and integer cannot be added directly.
~~~

Convert the values to compatible types based on the intended operation:

~~~python
print(int("5") + 3)  # Convert "5" to integer 5, then add 3: 8.
~~~

## 10. Floating-point precision

Some decimal values cannot be represented exactly in binary floating-point format.

~~~python
print(0.1 + 0.2)  # The result may display as 0.30000000000000004.
~~~

This is not random behaviour. It is a consequence of how floating-point numbers are represented. Floats are useful for many calculations but can have tiny precision differences. Do not compare arbitrary floating-point results as if every decimal were exact. If money calculations become part of the course, introduce `decimal.Decimal` separately.

## 11. Common beginner mistakes

~~~python
x = 5        # Assignment: store 5 in x.
print(x == 5)  # Comparison: check whether x equals 5.

print(2 + 3 * 4)  # Multiplication happens first, so this prints 14, not 20.

# print("5" + 2)  # Uncomment to see TypeError: these types cannot be added directly.
print(int("5") + 2)  # Convert the string first, then add: 7.
~~~

## 12. How to teach operators

Use prediction, execution, and explanation:

1. Show a short expression and ask the learner to predict the output.
2. Run the code and compare the actual output with the prediction.
3. If the result differs, trace the expression one operation at a time.
4. Ask the learner to change one number and predict again.
5. Invite the learner to explain why the result occurs in their own words.

Comments should explain the purpose or reasoning behind a line, not merely repeat the code. For example, `score += 5  # Add five points to the current score.` is more useful to a beginner than `score += 5  # Add 5.`

Avoid presenting every operator at once to a beginner. Start with arithmetic and concrete examples, then introduce comparisons and logical operators before using them in conditions.

## Quick check

Predict the three outputs in order:

~~~python
print(17 // 5)  # How many whole groups of 5 fit into 17?
print(17 % 5)   # How many remain after making those whole groups?
print(2 ** 4)   # What is 2 multiplied by itself four times?
~~~

Then explain in your own words why the first two results are different.
