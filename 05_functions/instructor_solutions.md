# Instructor Solutions: Functions

These solutions are for instructor reference. Encourage learners to attempt each exercise before showing a solution.

## 01. Function basics

### Exercise 1

```python
def say_hello():
    print("Hello, student!")

say_hello()
```

### Exercise 2

```python
def show_message():
    print("Keep practising.")
    print("Small steps matter.")

show_message()
show_message()
show_message()
```

### Exercise 3

Output:

```text
Start
B
A
End
```

### Exercise 4

The `def` statement defines the function. The call `greet()` runs its body.

## 02. Parameters and arguments

### Exercise 1

```python
def greet(name):
    print("Hello", name)

greet("Mina")
greet("Aman")
```

### Exercise 2

```python
def show_sum(first, second):
    print(first + second)

show_sum(8, 5)
```

Output: `13`.

### Exercise 3

```python
def show_student(name, age):
    print("Name:", name)
    print("Age:", age)

show_student(age=14, name="Riya")
```

### Exercise 4

```python
def send_message(name, message="Keep learning"):
    print(message, name)

send_message("Mina")
send_message("Aman", "Well done")
```

### Exercise 5

Output:

```text
Pen 1
Book 3
Pencil 2
```

## 03. Return values

### Exercise 1

```python
def add(first, second):
    return first + second

answer = add(12, 8)
print(answer)
```

### Exercise 2

```python
def square(number):
    return number * number

print(square(6))
```

### Exercise 3

```python
def get_result(marks):
    if marks >= 40:
        return "Pass"
    return "Fail"

print(get_result(65))
print(get_result(32))
```

### Exercise 4

The first function prints `Hello` and returns `None`. Therefore, `first_result` is `None`. The second function returns the string `Hello`, so `second_result` contains that string. Assigning the returned string does not print it.

### Exercise 5

```python
def calculate_total(price, quantity):
    return price * quantity

total = calculate_total(25, 4)
print(total)
```

Output: `100`.

## 04. Scope and reusable logic

### Exercise 1

```python
def show_age():
    age = 14
    print(age)

show_age()
```

The variable `age` is local to `show_age()`. It cannot be accessed directly outside the function.

### Exercise 2

```python
def get_double(number):
    return number * 2

def show_result(value):
    print(value)

answer = get_double(9)
show_result(answer)
```

Output: `18`.

### Exercise 3

```python
def calculate_area(length, width):
    return length * width

def calculate_perimeter(length, width):
    return 2 * (length + width)

area = calculate_area(8, 3)
perimeter = calculate_perimeter(8, 3)

print("Area:", area)
print("Perimeter:", perimeter)
```

Output:

```text
Area: 24
Perimeter: 22
```

### Exercise 4

```python
def create_greeting(name):
    return f"Hello, {name}!"

def display_greeting(message):
    print(message)

student_name = input("Enter the student's name: ")
greeting = create_greeting(student_name)
display_greeting(greeting)
```

For input `Mina`, output:

```text
Hello, Mina!
```

### Exercise 5

Output:

```text
50
80
```

Each function creates its own local variable named `score`. The variables belong to separate function calls and do not overwrite each other.
