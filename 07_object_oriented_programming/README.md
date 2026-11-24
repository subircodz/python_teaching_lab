# Object-Oriented Programming

## Purpose

This phase introduces the basic ideas of object-oriented programming (OOP). Learners create classes, make objects, store data in attributes, and define behaviour with methods.

The focus is on understanding and using simple classes. Advanced topics such as decorators, multiple inheritance, abstract classes, and special methods beyond `__init__` are outside this beginner phase.

## Lessons

1. [Classes and objects](01_classes_and_objects.md)
2. [Attributes, methods, and __init__](02_attributes_methods_and_init.md)
3. [Instance attributes and class attributes](03_instance_and_class_attributes.md)
4. [Inheritance and polymorphism](04_inheritance_and_polymorphism.md)
5. [Mini project: Student records](05_student_records_project.md)
6. [Instructor solutions](instructor_solutions.md)

## Suggested teaching order

Begin with a familiar example such as a student or a mobile phone. Explain that a class describes what its objects contain and what they can do. Create one object first, then create more objects to show that each object can hold its own data.

Teach `self` as the object currently using the method. Introduce `__init__` only after learners understand how an object is created. Explain class attributes separately from instance attributes, and use a simple example to show inheritance.

## Completion standard

A learner should be able to:

- Explain the difference between a class and an object.
- Create an object from a class.
- Add and read instance attributes.
- Define and call methods using `self`.
- Use `__init__` to set starting values.
- Recognise a simple class attribute.
- Explain basic inheritance and method overriding.
- Build a small program using more than one object.

## Important teaching points

- A class is a description or blueprint. An object is an individual instance made from that class.
- Each object normally has its own instance attributes.
- `self` refers to the current object. Python supplies it when an instance method is called through an object.
- `__init__` runs to initialise a newly created object.
- A class attribute belongs to the class and is shared through the class unless an instance provides its own attribute with the same name.
- Inheritance allows a new class to reuse and extend behaviour from another class. A child class can override a method.
