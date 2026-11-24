# Parameters and Arguments

## Teaching goal

A learner should understand how a function receives information, distinguish parameters from arguments, and use positional, keyword, and default arguments in simple functions.

## 1. The mental model

A function can perform a task using information supplied when it is called.

For example, a greeting function should not always greet the same person. We can allow the caller to provide a name.

## 2. Parameters

A parameter is a variable written in the function definition. It receives a value when the function is called.

```python
def greet(name):
    print("Hello,", name)

greet("Riya")
greet("Aman")
```

Output:

```text
Hello, Riya
Hello, Aman
```

Here, `name` is the parameter.

## 3. Arguments

An argument is the actual value supplied in a function call.

In this call:

```python
greet("Riya")
```

- `name` is the parameter.
- `"Riya"` is the argument.

A simple way to remember it: parameter is in the definition; argument is in the call.

## 4. More than one parameter

A function can receive more than one piece of information.

```python
def show_student(name, age):
    print("Name:", name)
    print("Age:", age)

show_student("Mina", 13)
```

Output:

```text
Name: Mina
Age: 13
```

For positional arguments, the order matters. The first argument is assigned to the first parameter, and the second argument to the second parameter.

## 5. Positional arguments

Values are matched to parameters by their position.

```python
def introduce(name, city):
    print(name, "lives in", city)

introduce("Kabir", "Guwahati")
```

Output:

```text
Kabir lives in Guwahati
```

If the values are supplied in the wrong order, Python still assigns them by position. The program may run but produce the wrong meaning.

## 6. Keyword arguments

A keyword argument names the parameter during the call.

```python
def introduce(name, city):
    print(name, "lives in", city)

introduce(city="Guwahati", name="Kabir")
```

Output:

```text
Kabir lives in Guwahati
```

Keyword arguments make calls easier to read. Their order does not matter when each value is clearly assigned by its parameter name.

## 7. Default parameter values

A parameter can have a default value. Python uses it when the caller does not provide an argument for that parameter.

```python
def greet(name, message="Welcome"):
    print(message, name)

greet("Riya")
greet("Aman", "Good morning")
```

Output:

```text
Welcome Riya
Good morning Aman
```

A parameter with a default value is optional in the function call.

Parameters without default values must come before parameters with default values in a normal function definition.

```python
def greet(name, message="Welcome"):
    print(message, name)
```

## 8. Common beginner mistakes

- Confusing a parameter in the definition with an argument in the call.
- Supplying fewer arguments than required.
- Supplying arguments in the wrong order when using positional arguments.
- Misspelling a parameter name in a keyword argument.
- Placing a required parameter after a default parameter.
- Assuming a default value is used even when the caller supplies a different value.

## 9. Practice exercises

### Exercise 1: Personal greeting

Write a function named `greet` with one parameter named `name`. It should print `Hello` followed by the name.

Call it with the names `Mina` and `Aman`.

Expected output:

```text
Hello Mina
Hello Aman
```

### Exercise 2: Add two numbers

Write a function named `show_sum` that receives two numbers and prints their sum.

Call it with 8 and 5.

Expected output:

```text
13
```

### Exercise 3: Student details

Write a function named `show_student` with parameters `name` and `age`. Print both values.

Call it using keyword arguments, with age supplied before name.

Expected output:

```text
Name: Riya
Age: 14
```

### Exercise 4: Default message

Write a function named `send_message` with parameters `name` and `message`. Give `message` the default value `Keep learning`.

Call it once with only a name and once with a different message.

Expected behaviour: the first call uses the default message. The second call uses the supplied message.

### Exercise 5: Predict parameter values

Predict the output before running this code:

```python
def display(item, quantity=1):
    print(item, quantity)

display("Pen")
display("Book", 3)
display(quantity=2, item="Pencil")
```

Expected output:

```text
Pen 1
Book 3
Pencil 2
```

## Teaching notes

Use the words parameter and argument consistently. Point to the definition when saying parameter and to the call when saying argument.

Demonstrate a wrong positional order and ask the learner why the output is unexpected. Then show how keyword arguments make the call clearer.

## Quick check

The learner is ready to continue when they can define parameters, pass arguments, explain positional and keyword calls, and use a default value.
