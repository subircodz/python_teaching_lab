# Python Teaching Lab

A practical preparation workspace for teaching Python at CodeYoung.

## Purpose

This repository helps me prepare to teach school students, including learners who may be new to programming. The focus is on accurate Python knowledge, simple explanations, classroom demonstrations, exercises, debugging, and small projects.

Tkinter is a required part of this track because it came up during the teaching interview.

This repository is separate from `python_engineering` and `python-backend-engineering`. Do not merge their roadmaps into this project.

## Current status

I expect to join CodeYoung on 28 October 2026. The exact course, student ages, and prior experience have not yet been confirmed. Until the assigned syllabus or onboarding materials are available, the roadmap is provisional.

## Learning principles

- Use simple, natural Indian English.
- Explain a concept before asking questions.
- Use small examples and relatable explanations.
- Explain what a concept does, why it is useful, when to use it, and common mistakes.
- Ask one retrieval or design question at a time.
- Let me attempt exercises before showing solutions, unless I ask for help.
- Correct mistakes directly and explain why.
- Keep instructor notes separate from student-facing materials when needed.
- Give every exercise a clear task, constraints, and expected behaviour.
- Preserve original code submissions. Put reviewed or improved versions in separate files.
- Do not use em dashes anywhere in this learning track.

## Repository map

```text
python_teaching_lab/
├── README.md
├── ROADMAP.md
├── TODO.md
├── 01_python_foundations/
├── 02_conditions_and_logic/
├── 03_loops/
├── 04_collections_and_strings/
├── 05_functions/
├── 06_problem_solving_and_projects/
├── 07_object_oriented_programming/
├── 08_errors_modules_and_files/
├── 09_tkinter/
├── 10_teaching_practice/
├── lesson_plans/
├── exercises/
│   ├── student/
│   └── instructor_solutions/
├── instructor_notes/
├── demos/
└── projects/
```

Folders are created with `.gitkeep` files until there is useful material to put in them. Add files only when they support the actual curriculum or a clear preparation need.

## Learning workflow

For each topic:

1. Identify the learning objective and likely student level.
2. Explain the concept in plain language.
3. Show a small example and explain it.
4. Point out common mistakes.
5. Attempt an exercise.
6. Review the result against the expected behaviour.
7. Practise explaining the concept to a student.
8. Save useful notes, exercises, or demonstrations.
9. Update the roadmap and TODO list when appropriate.

A topic is ready for teaching when I can explain it simply, demonstrate it, predict its behaviour, identify common errors, solve a basic problem independently, and help a learner who is stuck.

## Tkinter scope

Tkinter is mandatory. The planned scope includes:

- GUI basics and Tkinter's role in Python
- Creating a window and understanding `mainloop()`
- Labels, buttons, entry fields, and text widgets
- Reading input and displaying results
- Callback functions and event-driven programming
- Passing a function as a callback versus calling it immediately
- `command` and `bind()`
- Layouts with `pack()`, `grid()`, and `place()`
- Widget configuration, validation, and basic error handling
- Debugging common GUI problems
- Small applications such as a greeting app, age calculator, calculator, quiz, and student form
- Interview questions and beginner-friendly explanations

Use the official Python documentation as the technical reference: https://docs.python.org/3/library/tkinter.html

## Curriculum rule

The actual CodeYoung syllabus and onboarding material take priority over this provisional plan. Once they are available, compare the assigned topics with this repository, then adjust the order and scope. Do not assume that every student is a beginner or that every listed topic is part of the assigned course.

## First steps

1. Obtain the assigned course outline, student level, lesson format, and teaching platform details.
2. Check the local Python version and confirm that Tkinter can run in the environment.
3. Refresh Python fundamentals in the order listed in `ROADMAP.md`.
4. Prepare a small set of clear demonstrations and exercises.
5. Study Tkinter basics and practise explaining callbacks and the event loop.
6. Update `TODO.md` as requirements become known.

## References

- Python documentation: https://docs.python.org/3/
- Tkinter documentation: https://docs.python.org/3/library/tkinter.html
- CodeYoung website: https://www.codeyoung.com/

