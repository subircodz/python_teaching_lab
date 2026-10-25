# Conditions and Logic in Python

## 1. Why do we need conditions?

Programs often need to make decisions. For example, a program may check whether a student passed an exam, whether someone is old enough to join a course, or whether a password is correct.

Python uses `if`, `elif`, and `else` to choose which code to run.

## 2. The if statement

```python
marks = 65

if marks >= 40:
    print("You passed!")
```

Python checks whether `marks >= 40` is true. Since 65 is greater than or equal to 40, the indented line runs.

Remember:
- Put a colon (`:`) after the condition.
- Indent the code that belongs to the `if` block.
- If the condition is false, Python skips that block.

## 3. Using else

Use `else` when you want to run one block if the condition is true and another block if it is false.

```python
marks = 30

if marks >= 40:
    print("You passed!")
else:
    print("You failed.")
```

Because 30 is less than 40, Python runs the `else` block.

## 4. Using elif

Use `elif` when you need to check another condition if the earlier condition was false.

```python
marks = 85

if marks >= 80:
    print("Excellent!")
elif marks >= 40:
    print("You passed!")
else:
    print("You failed.")
```

Output:

```text
Excellent!
```

Python checks the branches from top to bottom and runs only the first branch whose condition is true. The remaining branches are skipped.

**Order matters.** For example, if you check `marks >= 40` before `marks >= 80`, a score of 85 will match the first condition and print `"You passed!"`. Python will not continue to the more specific condition.

## 5. Comparison operators

Comparison operators compare values. Their result is a Boolean value: `True` or `False`.

| Operator | Meaning | Example |
| --- | --- | --- |
| `==` | Equal to | `5 == 5` gives `True` |
| `!=` | Not equal to | `5 != 3` gives `True` |
| `>` | Greater than | `7 > 4` gives `True` |
| `<` | Less than | `2 < 1` gives `False` |
| `>=` | Greater than or equal to | `5 >= 5` gives `True` |
| `<=` | Less than or equal to | `3 <= 2` gives `False` |

Example:

```python
age = 16

print(age >= 18)  # False
print(age < 18)   # True
```

## 6. Logical operators: and, or, not

Logical operators let you combine conditions or reverse a condition.

### and

Both conditions must be true for the whole expression to be true.

```python
age = 15
has_permission = True

if age >= 12 and has_permission:
    print("You can join the course.")
```

Both conditions are true, so the message is printed. If either condition is false, the combined condition is false.

### or

At least one condition must be true.

```python
has_membership = False
has_invitation = True

if has_membership or has_invitation:
    print("You can enter.")
```

The message prints because `has_invitation` is true, even though `has_membership` is false.

### not

The `not` operator reverses the truth value of an expression.

```python
is_raining = False

if not is_raining:
    print("Let's go outside!")
```

Since `is_raining` is `False`, `not is_raining` evaluates to `True`, so the message prints. If `is_raining` were `True`, this block would be skipped.

The `not` operator does not change the original variable. It reverses the truth value of the expression being evaluated.

## 7. Combining conditions

You can combine comparisons and logical operators in one condition.

```python
temperature = 32
is_raining = False

if temperature > 30 and not is_raining:
    print("It's hot and dry. Let's go outside!")
else:
    print("Let's check the weather before going out.")
```

The first message prints only if the temperature is above 30 and it is not raining.

## 8. Common beginner mistakes

### Mistake 1: Forgetting the colon

Incorrect:

```python
if age >= 18
    print("Adult")
```

Correct:

```python
if age >= 18:
    print("Adult")
```

### Mistake 2: Incorrect indentation

The statements that belong to an `if`, `elif`, or `else` block must be indented consistently.

```python
if age >= 18:
    print("Adult")
    print("Eligible for this age-restricted service.")
```

### Mistake 3: Confusing = and ==

- `=` assigns a value to a variable.
- `==` compares two values.

```python
age = 18          # Assign 18 to age
print(age == 18)  # Compare age with 18; prints True
```

### Mistake 4: Confusing == and is

The `==` operator checks whether two values are equal. The `is` operator checks whether two references point to the exact same object.

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)  # True: the lists have equal contents
print(a is b)  # False: they are separate list objects
print(a is c)  # True: c refers to the same object as a
```

For beginners, think of `==` as asking, "Do these have the same value?" and `is` as asking, "Are these the very same object?"

A common and useful place to use `is` is when checking for `None`:

```python
result = None

if result is None:
    print("No result available.")
```

Use `is None` for this check. Do not use `is` as a general replacement for `==`.

### Mistake 5: Forgetting that elif stops at the first match

Python does not run every matching branch. It runs the first true branch and skips the rest.

### Mistake 6: Assuming words inside strings are Boolean values

`"False"` is a non-empty string, not the Boolean value `False`. Python treats the non-empty string as truthy. See [Truthiness and bool](01_truthiness_and_bool.md) for more examples.

## 9. A simple decision-making program

```python
age = int(input("Enter your age: "))
has_permission = input("Do you have parental permission? (yes/no): ")

if age >= 12 and has_permission == "yes":
    print("You can join the course.")
else:
    print("You cannot join the course yet.")
```

This program uses input conversion, comparison, a logical operator, and an `if/else` decision in one example. It expects the permission answer to be entered as lowercase `yes` or `no`.

## 10. Practice

Predict the output before running each example.

### Practice A: if and elif

```python
marks = 65

if marks >= 80:
    print("Excellent")
elif marks >= 40:
    print("Passed")
else:
    print("Failed")
```

### Practice B: logical operators

```python
print(5 > 3 and 10 < 7)
print(5 > 3 or 10 < 7)
print(not (4 == 4))
```

### Practice C: understand the condition

```python
age = 10
has_permission = True

if age >= 12 and has_permission:
    print("Allowed")
else:
    print("Not allowed")
```

Explain why the program prints its result.

## Teaching tip

Have the student predict the result before running the code. Ask them to explain which condition Python checks and why a particular block runs. If they get confused, trace the condition using actual values rather than immediately giving them the answer.
