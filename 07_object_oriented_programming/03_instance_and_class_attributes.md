# Instance Attributes and Class Attributes

## Learning objectives

By the end of this lesson, a learner should be able to:

- Explain what an instance attribute is.
- Explain what a class attribute is.
- Identify the difference between the two.
- Read an attribute from an object or from its class.

## 1. Instance attributes

An instance attribute belongs to an individual object. Different objects can store different values.

```python
class Student:
    def __init__(self, name):
        self.name = name


student_one = Student("Asha")
student_two = Student("Rahul")

print(student_one.name)
print(student_two.name)
```

Output:

```text
Asha
Rahul
```

Each object has its own `name` attribute.

## 2. Class attributes

A class attribute is defined directly inside the class, outside its methods. It is available through the class and through its objects.

```python
class Student:
    school = "Green Valley School"

    def __init__(self, name):
        self.name = name


student_one = Student("Asha")
student_two = Student("Rahul")

print(Student.school)
print(student_one.school)
print(student_two.school)
```

Output:

```text
Green Valley School
Green Valley School
Green Valley School
```

Both objects can access the same class attribute.

## 3. Compare the two

```python
class Student:
    school = "Green Valley School"

    def __init__(self, name):
        self.name = name


student_one = Student("Asha")
student_two = Student("Rahul")

student_one.school = "City School"

print(student_one.school)
print(student_two.school)
print(Student.school)
```

Output:

```text
City School
Green Valley School
Green Valley School
```

Why? The assignment `student_one.school = "City School"` creates an instance attribute on `student_one`. It does not change the class attribute.

## 4. When should we use each?

Use instance attributes for information that can be different for each object, such as a student's name or age.

Use class attributes for information that is common to the class, such as a school name shared by all students in a simple example.

Be careful with lists and dictionaries as class attributes. A mutable class attribute can be shared and changed by many objects. For beginner programs, use instance attributes for lists that each object should own.

## Comparison

| Instance attribute | Class attribute |
|---|---|
| Belongs to an individual object | Belongs to the class |
| Usually set using `self.name` | Defined directly in the class body |
| Can differ between objects | Shared unless an instance has its own attribute with the same name |
| Example: student name | Example: school name |

## Practice exercises

### Exercise 1: Identify attributes

In the code below, identify the class attribute and the instance attribute.

```python
class Car:
    wheels = 4

    def __init__(self, colour):
        self.colour = colour
```

**Expected result:** `wheels` is a class attribute. `colour` is an instance attribute.

### Exercise 2: Add a class attribute

Create a `Book` class with a class attribute named `category` set to `"Education"`. Create two objects and print the category through both objects.

**Expected behaviour:** Both objects should display `Education`.

### Exercise 3: Different instance values

Create two `Car` objects with different colours.

**Expected behaviour:** Printing each object's colour should show its own colour.

### Exercise 4: Predict the output

Predict the output before running this code:

```python
class Player:
    game = "Chess"

    def __init__(self, name):
        self.name = name


player_one = Player("Ravi")
player_two = Player("Mina")

player_one.game = "Football"

print(player_one.game)
print(player_two.game)
print(Player.game)
```

**Expected result:**

```text
Football
Chess
Chess
```

### Exercise 5: Choose the right attribute

A `School` class has a school name shared by all students. Each student has a different name and roll number. Decide which values should be class attributes and which should be instance attributes.

**Expected result:** The school name can be a class attribute in this example. Student name and roll number should be instance attributes.

## Teaching notes

Use the example where one object gets its own `school` value to show that assigning through an object does not change the class attribute. Avoid saying that class attributes are always copied into every object. Attribute lookup can find the class attribute when the object does not have an instance attribute with that name.
