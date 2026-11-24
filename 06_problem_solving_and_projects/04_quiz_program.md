# Mini Project: Quiz Program

## Learning objectives

Build a small quiz using:

- Variables
- Strings and user input
- Conditions
- A score counter
- Lists or dictionaries as an extension
- Functions as an extension

## Project brief

Create a quiz with three questions. The program should ask each question, check the answer, update the score, and display the final score.

## Requirements

1. Start the score at zero.
2. Ask the three questions shown below.
3. Compare each answer with the correct answer.
4. Accept answers without treating uppercase and lowercase letters as different.
5. Add one point for each correct answer.
6. Display whether each answer is correct.
7. Display the final score out of 3.

## Questions and answer key

Keep this answer key in the instructor material when giving the exercise to a learner.

| Question | Correct answer |
|---|---|
| Which keyword is used to define a function in Python? | def |
| Which data type stores True or False? | bool |
| Which loop is commonly used to repeat while a condition is true? | while |

## Starter code

```python
score = 0

answer = input("1. Which keyword is used to define a function? ")

# TODO: Check the answer without case sensitivity.
# TODO: Add one point if it is correct.

answer = input("2. Which data type stores True or False? ")

# TODO: Check the answer and update the score.

answer = input("3. Which loop repeats while a condition is true? ")

# TODO: Check the answer and update the score.

print("Your score:", score, "out of 3")
```

## Example run

```text
1. Which keyword is used to define a function? DEF
Correct!
2. Which data type stores True or False? boolean
Incorrect. The expected answer is bool.
3. Which loop repeats while a condition is true? while
Correct!
Your score: 2 out of 3
```

## Test checklist

- [ ] Three questions are displayed.
- [ ] Correct answers increase the score.
- [ ] Incorrect answers do not increase the score.
- [ ] Uppercase and lowercase versions of an answer are accepted.
- [ ] The final score is between 0 and 3.

## Extensions

1. Store questions and answers in a list or dictionary.
2. Use a loop to ask questions instead of repeating similar code.
3. Create a function that checks an answer.
4. Display a message based on the final score.
5. Add more questions.

## Teaching notes

The purpose is to practise combining concepts, not to introduce a complicated quiz framework. First solve it with three separate input sections. Then discuss how a collection and a loop could reduce repeated code.
