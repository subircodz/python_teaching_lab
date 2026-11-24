# Classes and Objects

## Learning objectives

By the end of this lesson, a learner should be able to:

- Explain what a class is.
- Explain what an object is.
- Create a simple class.
- Create more than one object from the same class.

## 1. Start with a familiar example

Think about mobile phones. Many phones have common features:

- A brand
- A model
- A colour

But each phone is a separate phone. One may be Samsung and another may be Apple.

In Python, we can describe the common structure using a **class** and create individual **objects** from it.

## 2. What is a class?

A class is a description that tells Python what kind of objects we want to create.

```python
class MobilePhone:
    pass
```

The keyword `class` is used to define a class. The name usually starts with a capital letter. `pass` means there is no code inside the class yet.

## 3. What is an object?

An object is an individual instance created from a class.

```python
class MobilePhone:
    pass


phone_one = MobilePhone()
phone_two = MobilePhone()

print(phone_one)
print(phone_two)
```

Both objects were created from the same class, but they are separate objects.

The printed memory addresses may look different each time. Do not ask learners to memorise them.

## 4. Class and object comparison

| Class | Object |
|---|---|
| Describes a type of thing | One individual thing |
| `MobilePhone` | `phone_one` |
| Used to create objects | Created from a class |

A class is not the phone itself. It describes the kind of phone object Python can create.

## 5. A class can be used to create many objects

```python
class Student:
    pass


student_one = Student()
student_two = Student()
student_three = Student()
```

All three objects belong to the `Student` class.

## Practice exercises

### Exercise 1: Create a class

Create an empty class named `Car` using `pass`.

**Expected result:** The program should run without an error.

### Exercise 2: Create objects

Using your `Car` class, create two objects named `car_one` and `car_two`.

**Expected result:** Both variables should refer to separate objects created from the `Car` class.

### Exercise 3: Create a book class

Create a class named `Book`. Create three objects from it.

**Expected result:** The three objects should all be instances of `Book`.

### Exercise 4: Identify class and object

Given this code, identify the class and the two objects:

```python
class Dog:
    pass


dog_one = Dog()
dog_two = Dog()
```

**Expected result:** `Dog` is the class. `dog_one` and `dog_two` are objects.

## Teaching notes

Do not begin with a long definition. Use a familiar real-world category and individual examples. Make sure the learner understands that the class is the description and each object is a separate instance before moving to attributes.
