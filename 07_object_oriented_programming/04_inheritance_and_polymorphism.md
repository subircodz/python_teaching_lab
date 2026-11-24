# Inheritance and Polymorphism

## Learning objectives

By the end of this lesson, a learner should be able to:

- Explain inheritance in simple words.
- Create a child class from a parent class.
- Reuse a method from the parent class.
- Override a method in a child class.
- Recognise a simple example of polymorphism.

## 1. What is inheritance?

Inheritance allows one class to use and extend features from another class.

For example, different kinds of vehicles may share common features. A car and a bike are both vehicles, but they can also have their own behaviour.

The class being inherited from is often called the **parent class** or **base class**. The class that inherits is called the **child class** or **derived class**.

## 2. A simple example

```python
class Animal:
    def eat(self):
        print("This animal is eating.")


class Dog(Animal):
    pass


dog = Dog()
dog.eat()
```

Output:

```text
This animal is eating.
```

The `Dog` class inherits the `eat()` method from `Animal`.

## 3. A child class can have its own method

```python
class Animal:
    def eat(self):
        print("This animal is eating.")


class Dog(Animal):
    def bark(self):
        print("Woof!")


dog = Dog()
dog.eat()
dog.bark()
```

Output:

```text
This animal is eating.
Woof!
```

The dog can use the inherited `eat()` method and its own `bark()` method.

## 4. What is method overriding?

A child class can provide its own version of a method that already exists in the parent class. This is called **method overriding**.

```python
class Animal:
    def sound(self):
        print("The animal makes a sound.")


class Dog(Animal):
    def sound(self):
        print("Woof!")


dog = Dog()
dog.sound()
```

Output:

```text
Woof!
```

Python uses the method defined in `Dog` for this object.

## 5. What is polymorphism?

Polymorphism means that different objects can respond to the same method call in different ways.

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

Output:

```text
Woof!
Meow!
```

The loop calls `sound()` on each object. The result depends on the kind of object.

This example shows polymorphism without inheritance. In Python, different object types can support the same method name.

## 6. When is inheritance useful?

Inheritance can be useful when classes share common behaviour and the relationship makes sense. It should not be used just to avoid writing a few repeated lines. Sometimes two separate classes or a helper function are simpler.

## Comparison

| Term | Meaning |
|---|---|
| Inheritance | A class reuses or extends another class |
| Parent class | The class being inherited from |
| Child class | The class that inherits |
| Method overriding | A child class provides its own version of an inherited method |
| Polymorphism | Different objects respond to the same operation in different ways |

## Practice exercises

### Exercise 1: Inherit a method

Create a `Vehicle` class with a `start()` method. Create a `Car` class that inherits from `Vehicle`. Create a car object and call `start()`.

**Expected behaviour:** The car should be able to use the inherited `start()` method.

### Exercise 2: Add a child method

Extend the previous exercise by adding a `honk()` method to `Car`.

**Expected behaviour:** The car object should be able to call both `start()` and `honk()`.

### Exercise 3: Override a method

Create a parent class `Animal` with a `sound()` method. Create a child class `Cat` that overrides `sound()`.

**Expected behaviour:** Calling `sound()` on a cat object should display `Meow!`.

### Exercise 4: Polymorphism

Create `Dog` and `Cat` classes. Both should have a `sound()` method with different output. Put one object of each class in a list and call `sound()` in a loop.

**Expected behaviour:** The loop should display `Woof!` and `Meow!`.

## Teaching notes

Teach inheritance first using the parent and child relationship. Teach overriding only after the learner can use an inherited method. Keep polymorphism practical: the same method call can produce different behaviour depending on the object. Do not introduce multiple inheritance or complex class hierarchies here.
