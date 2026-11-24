# Instructor Solutions: Object-Oriented Programming

These solutions are for instructor reference. Give learners time to attempt each exercise before showing complete code.

## Lesson 01: Classes and Objects

### Exercise 1

```python
class Car:
    pass
```

### Exercise 2

```python
class Car:
    pass


car_one = Car()
car_two = Car()
```

### Exercise 3

```python
class Book:
    pass


book_one = Book()
book_two = Book()
book_three = Book()
```

### Exercise 4

`Dog` is the class. `dog_one` and `dog_two` are separate objects created from that class.

## Lesson 02: Attributes, Methods, and __init__

### Exercise 1

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age


student = Student("Mina", 11)

print(student.name)
print(student.age)
```

Output:

```text
Mina
11
```

### Exercise 2

```python
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


rectangle = Rectangle(5, 3)
print(rectangle.area())
```

Output: `15`.

### Exercise 3

```python
class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print("Hello, I am", self.name)


person = Person("Arun")
person.greet()
```

### Exercise 4

```python
class Student:
    def __init__(self, name):
        self.name = name


student_one = Student("Asha")
student_two = Student("Rahul")

print(student_one.name)
print(student_two.name)
```

### Exercise 5

```python
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self, times):
        for _ in range(times):
            print("Woof!")


dog = Dog("Buddy")
dog.bark(3)
```

## Lesson 03: Instance and Class Attributes

### Exercise 1

`wheels` is a class attribute. `colour` is an instance attribute.

### Exercise 2

```python
class Book:
    category = "Education"


book_one = Book()
book_two = Book()

print(book_one.category)
print(book_two.category)
```

### Exercise 3

```python
class Car:
    def __init__(self, colour):
        self.colour = colour


car_one = Car("Red")
car_two = Car("Blue")

print(car_one.colour)
print(car_two.colour)
```

### Exercise 4

Output:

```text
Football
Chess
Chess
```

The assignment creates an instance attribute on `player_one`. The class attribute remains unchanged.

### Exercise 5

The school name can be a class attribute in this example. Each student's name and roll number should be instance attributes.

## Lesson 04: Inheritance and Polymorphism

### Exercise 1

```python
class Vehicle:
    def start(self):
        print("Vehicle started")


class Car(Vehicle):
    pass


car = Car()
car.start()
```

### Exercise 2

```python
class Vehicle:
    def start(self):
        print("Vehicle started")


class Car(Vehicle):
    def honk(self):
        print("Beep beep!")


car = Car()
car.start()
car.honk()
```

### Exercise 3

```python
class Animal:
    def sound(self):
        print("Animal sound")


class Cat(Animal):
    def sound(self):
        print("Meow!")


cat = Cat()
cat.sound()
```

### Exercise 4

```python
class Dog:
    def sound(self):
        print("Woof!")


class Cat:
    def sound(self):
        print("Meow!")


animals = [Dog(), Cat()]

for animal in animals:
    animal.sound()
```

## Project 05: Student Records

```python
class Student:
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def display_details(self):
        print("Name:", self.name)
        print("Roll number:", self.roll_number)
        print("Marks:", self.marks)

    def has_passed(self):
        return self.marks >= 40


student_one = Student("Asha", 101, 75)
student_two = Student("Rahul", 102, 32)

students = [student_one, student_two]

for student in students:
    student.display_details()

    if student.has_passed():
        print("Result: Pass")
    else:
        print("Result: Fail")

    print()
```

## Instructor review checklist

- Ask the learner to identify the class and objects in each example.
- Check that the learner can explain what `self` refers to.
- Ask why `self.name` is used instead of only `name`.
- Check that two objects can store different instance attribute values.
- Ask the learner to explain which method is inherited and which is overridden.
- Run the student records project and test marks of 39, 40, and 41.
- Do not mark the topic as fully verified until all examples and solutions have been run.
