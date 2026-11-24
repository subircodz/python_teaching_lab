# Mini Project: Student Records

## Learning objectives

Build a small student records program using:

- Classes and objects
- `__init__`
- Instance attributes
- Methods
- A list of objects
- Optional functions and input as extensions

## Project brief

Create a program that stores details for two students and displays each student's information and result.

## Requirements

Create a `Student` class with:

- `name`
- `roll_number`
- `marks`

Add these methods:

- `display_details()`: display the student's name, roll number, and marks.
- `has_passed()`: return `True` when marks are 40 or above. Otherwise return `False`.

Then:

1. Create two student objects with different details.
2. Store both objects in a list.
3. Use a loop to display each student's details.
4. Display whether each student has passed.

## Starter code

```python
class Student:
    def __init__(self, name, roll_number, marks):
        # TODO: Store the three values as instance attributes.
        pass

    def display_details(self):
        # TODO: Display the student's details.
        pass

    def has_passed(self):
        # TODO: Return True if marks are 40 or above.
        pass


student_one = Student("Asha", 101, 75)
student_two = Student("Rahul", 102, 32)

students = [student_one, student_two]

for student in students:
    # TODO: Display details and pass/fail status.
    pass
```

## Example output

```text
Name: Asha
Roll number: 101
Marks: 75
Result: Pass

Name: Rahul
Roll number: 102
Marks: 32
Result: Fail
```

## Test checklist

- [ ] Each object stores its own name.
- [ ] Each object stores its own roll number.
- [ ] Each object stores its own marks.
- [ ] `display_details()` displays the correct object details.
- [ ] `has_passed()` returns `True` for 40 and above.
- [ ] `has_passed()` returns `False` below 40.
- [ ] The loop processes both objects.

## Extensions

1. Ask the user to enter student details.
2. Add a method that returns a grade based on marks.
3. Add more students to the list.
4. Calculate and display the average marks.
5. Add a class attribute for the school name.

## Teaching notes

The main goal is to show why objects are useful: each student object keeps related data and behaviour together. Start with the two fixed objects before asking learners to collect input or add more features.
