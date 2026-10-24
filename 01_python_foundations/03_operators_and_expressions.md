# Lesson 3: Operators and Expressions

## Learning goals

A learner should be able to recognize the basic arithmetic operators, predict the result of simple arithmetic expressions, explain the difference between /, //, and %, use parentheses to make the order of calculation clear, and recognize that operator behaviour can depend on data type.

## 1. What is an operator?

An operator tells Python to perform an operation. An expression combines values, variables, and operators to produce a result.

~~~python
total = 4 + 6
print(total)
~~~

Here, + is the operator and 4 + 6 is an expression. Python evaluates the expression and assigns its result to total.

## 2. Arithmetic operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| + | Addition, or string concatenation | 7 + 3 | 10 |
| - | Subtraction | 7 - 3 | 4 |
| * | Multiplication | 7 * 3 | 21 |
| / | Division | 8 / 2 | 4.0 |
| // | Floor division | 17 // 5 | 3 |
| % | Remainder | 17 % 5 | 2 |
| ** | Exponentiation | 2 ** 4 | 16 |

Python's / operator returns a floating-point result, even when the answer is a whole number. For positive numbers, // gives the floor of the division result. With negative numbers, floor division rounds down toward negative infinity, so it is not always the same as simply removing the decimal part.

## 3. Understanding floor division and remainder

Imagine sharing 17 stickers equally among 5 students.

- Each student gets 3 whole stickers.
- 2 stickers remain.

That matches:

~~~python
print(17 // 5)  # 3
print(17 % 5)   # 2
~~~

This is a useful way to explain the two operators. The remainder operator is also often used to check whether a number is divisible by another number. For example, number % 2 is 0 when an integer is even.

## 4. Order of operations

Python follows operator precedence rules. Multiplication and division are evaluated before addition and subtraction, unless parentheses change the order.

~~~python
print(2 + 3 * 4)
print((2 + 3) * 4)
~~~

Output:

~~~text
14
20
~~~

Use parentheses when they make the intended calculation easier to read, even when they are not strictly required.

## 5. Variables in expressions

~~~python
price = 40
quantity = 3
total = price * quantity

print("Total:", total)
~~~

Output: Total: 120.

A good follow-up is to ask the learner how to calculate the total after adding a fixed delivery fee:

~~~python
delivery_fee = 25
final_total = total + delivery_fee
print("Final total:", final_total)
~~~

## 6. The same operator can behave differently with different types

~~~python
print(5 + 3)
print("5" + "3")
print("ha" * 3)
~~~

Output:

~~~text
8
53
hahaha
~~~

The operator and the types of its operands together determine the behaviour. Not every combination is valid:

~~~python
print("5" + 3)
~~~

This raises a TypeError. Convert the values to compatible types based on the intended operation.

## 7. Floating-point precision

Some decimal values cannot be represented exactly in binary floating-point format.

~~~python
print(0.1 + 0.2)
~~~

The output is commonly shown as:

~~~text
0.30000000000000004
~~~

This is not random behaviour. It is a consequence of how floating-point numbers are represented. For beginner lessons, explain that floats are useful for many calculations but can have tiny precision differences. Do not teach learners to compare arbitrary floating-point results as if every decimal were exact. If money calculations become part of the course, introduce decimal.Decimal separately.

## 8. How to teach operators

Use prediction, execution, and explanation:

1. Show a short expression.
2. Ask the learner to predict the output.
3. Run the code.
4. If the result differs, trace the expression together.
5. Ask the learner to change one number and predict again.

Avoid presenting the full precedence table before a beginner needs it. Start with a few operators, then introduce the less familiar ones through concrete examples.

## Quick check

Predict the three outputs in order:

~~~python
print(17 // 5)
print(17 % 5)
print(2 ** 4)
~~~

Then explain in your own words why the first two results are different.
