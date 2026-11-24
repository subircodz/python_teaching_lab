# Mini Project: Calculator

## Learning objectives

Build a basic calculator using:

- User input
- Number conversion
- Conditions
- Arithmetic operators
- Functions as an extension

## Project brief

Create a calculator that asks the user for two numbers and an operation. It should support addition, subtraction, multiplication, and division.

## Requirements

1. Ask the user for the first number.
2. Ask the user for the second number.
3. Ask which operation they want: `+`, `-`, `*`, or `/`.
4. Calculate the result for the selected operation.
5. Display a clear result.
6. Display a useful message if the user enters an unsupported operator.
7. Do not attempt division when the second number is zero.

## Plan before coding

Pseudocode:

```text
START
    Ask for first number
    Ask for second number
    Ask for operator

    IF operator is +
        Add the numbers
    ELSE IF operator is -
        Subtract the second number from the first
    ELSE IF operator is *
        Multiply the numbers
    ELSE IF operator is /
        IF second number is zero
            Display division by zero message
        ELSE
            Divide the first number by the second
    ELSE
        Display invalid operator message

    Display result when a valid calculation is completed
END
```

## Starter code

```python
first = float(input("Enter first number: "))
second = float(input("Enter second number: "))
operator = input("Choose an operator (+, -, *, /): ")

# TODO: Check the operator.
# TODO: Perform the correct calculation.
# TODO: Check for division by zero.
# TODO: Display the result or an error message.
```

## Example runs

Addition:

```text
Enter first number: 10
Enter second number: 5
Choose an operator (+, -, *, /): +
Result: 15.0
```

Division by zero:

```text
Enter first number: 10
Enter second number: 0
Choose an operator (+, -, *, /): /
Cannot divide by zero.
```

Unsupported operator:

```text
Enter first number: 10
Enter second number: 5
Choose an operator (+, -, *, /): %
Invalid operator.
```

## Test checklist

- [ ] Addition of 10 and 5 gives 15.
- [ ] Subtraction of 10 and 5 gives 5.
- [ ] Multiplication of 10 and 5 gives 50.
- [ ] Division of 10 by 5 gives 2.
- [ ] Division by zero displays a message instead of attempting the division.
- [ ] An unsupported operator displays an error message.

## Extensions

1. Put each calculation in a separate function.
2. Keep the calculator running until the user chooses to exit.
3. Allow the user to perform another calculation without restarting the program.
4. Handle non-numeric input using `try` and `except`.

## Teaching notes

Do not add a loop, functions, and exception handling in the first version. Get the four operations and division-by-zero check working first. Then use extensions to introduce better structure.
