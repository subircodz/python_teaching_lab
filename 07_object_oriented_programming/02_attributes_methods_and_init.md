# Attributes, Methods, and __init__

## Learning objectives

By the end of this lesson, a learner should be able to:

- Store information in an object's attributes.
- Define a method inside a class.
- Explain the purpose of `self`.
- Use `__init__` to give an object starting values.

## 1. Attributes store information

An object can store information about itself. This information is called an **attribute**.

We can add attributes to an object:

```python
class Student:
    pass


student_one = Student()
student_one.name = "Asha"
student_one.age = 12

print(student_one.name)
print(student_one.age)
```

Output:

```text
Asha
12
```

This works, but it is better to define the expected starting information in the class.

## 2. What is __init__?

The `__init__` method runs when a new object is initialised. It is commonly used to set the object's starting attributes.

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age


student_one = Student("Asha", 12)
student_two = Student("Rahul", 13)

print(student_one.name)
print(student_two.name)
```

Output:

```text
Asha
Rahul
```

When we create `Student("Asha", 12)`, Python passes those values to `__init__` so the new object can be initialised.

## 3. What is self?

In an instance method, `self` refers to the current object.

For example:

```python
self.name = name
```

This means: store the value received in `name` as an attribute named `name` on this object.

When we write:

```python
student_one = Student("Asha", 12)
student_two = Student("Rahul", 13)
```

each object gets its own `name` and `age`.

You write `self` as the first parameter in an instance method. When you call the method through an object, Python supplies that object automatically.

## 4. What is a method?

A method is a function defined inside a class. It describes an action that an object can perform.

```python
class Student:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print("My name is", self.name)


student_one = Student("Asha")
student_one.introduce()
```

Output:

```text
My name is Asha
```

Notice that we call `student_one.introduce()`. We do not pass `self` ourselves.

## 5. A method can receive more information

```python
class Student:
    def __init__(self, name):
        self.name = name

    def greet(self, other_person):
        print("Hello", other_person, "I am", self.name)


student_one = Student("Asha")
student_one.greet("Riya")
```

Output:

```text
Hello Riya I am Asha
```

Here, `self` refers to `student_one`, and `other_person` receives the value "Riya".

## 6. Attributes and methods

| Term | Meaning | Example |
|---|---|---|
| Attribute | Information stored on an object | `self.name` |
| Method | An action defined inside a class | `introduce()` |
| `self` | The current object | `self.name` |
| `__init__` | Initialises a new object | `def __init__(...)` |

## Common mistakes

- Forgetting `self` as the first parameter of an instance method.
- Writing `name = name` instead of `self.name = name`.
- Calling an instance method without using an object.
- Passing `self` manually when calling a method through an object.
- Spelling `__init__` incorrectly. It has two underscores on each side of `init`.

## Practice exercises

### Exercise 1: Student attributes

Create a `Student` class with an `__init__` method that accepts `name` and `age`. Create one student and print both attributes.

**Expected behaviour:** Creating `Student("Mina", 11)` should allow the program to print `Mina` and `11`.

### Exercise 2: Rectangle method

Create a `Rectangle` class that accepts `length` and `width`. Add an `area()` method that returns the area.

**Expected behaviour:** A rectangle with length 5 and width 3 should return 15.

### Exercise 3: Greeting method

Create a `Person` class that accepts a name. Add a `greet()` method that prints a greeting using that name.

**Expected behaviour:** Calling `greet()` for a person named "Arun" should include "Arun" in the greeting.

### Exercise 4: Two separate objects

Create two `Student` objects with different names. Print each name.

**Expected behaviour:** The first object should keep its own name and the second object should keep its own name.

### Exercise 5: Method with a parameter

Create a `Dog` class with a name attribute and a `bark(times)` method. The method should print "Woof!" the requested number of times.

**Expected behaviour:** Calling `bark(3)` should print three lines containing `Woof!`.

## Teaching notes

Spend time explaining `self.name = name`. The name on the left is an attribute stored on the object. The name on the right is the parameter value. This distinction is more important than memorising the syntax.
