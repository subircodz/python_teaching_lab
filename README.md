# Python Teaching Lab

A practical collection of Python teaching resources, coding demonstrations, exercises, and small projects for beginner-friendly programming instruction, with a dedicated focus on Tkinter GUI development.

## Purpose

The repository supports the preparation and delivery of clear, practical Python lessons for young learners. It prioritizes live coding, guided practice, problem-solving, debugging, and building working programs over classroom note-writing.

The materials are being organized around the practical requirements of teaching with CodeYoung. The assigned syllabus, student level, and lesson format will determine the final teaching sequence and depth.

## Teaching approach

- Use clear, simple language suited to the learner's current level.
- Explain what a concept does, why it matters, and where it is useful.
- Introduce concepts through small examples and relatable problems.
- Demonstrate code execution and encourage learners to predict results.
- Give learners meaningful opportunities to write, run, test, and debug code.
- Use exercises with clear requirements and expected behaviour.
- Address common mistakes and explain how to investigate them.
- Build understanding through practical tasks and small projects.
- Keep instructor solutions separate from student exercises.
- Avoid activities centred on copying long notes. Prioritize coding and active practice.
- Do not use em dashes anywhere in this learning track.

## Repository structure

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
├── Level 2/
│   └── README.md
├── lesson_plans/
├── exercises/
│   ├── student/
│   └── instructor_solutions/
├── instructor_notes/
├── demos/
└── projects/
```

Each active learning phase should contain useful reference notes, tested demonstrations, practice tasks, and instructor solutions as appropriate. Avoid filler files, but do not leave a phase empty when it is part of the current preparation plan. Until the official syllabus arrives, foundational resources are provisional and should be adjusted to match the assigned course.

## Instructional workflow

A topic can be prepared using this sequence:

1. Define the learning objective and the expected learner level.
2. Explain the concept in plain language.
3. Demonstrate a small, working example.
4. Walk through the code and observe its behaviour.
5. Identify likely mistakes and demonstrate basic debugging.
6. Provide a focused coding exercise with clear requirements.
7. Review the result against the expected behaviour.
8. Extend the task into a small practical challenge when appropriate.
9. Check that the concept can be explained clearly and demonstrated independently.

A topic is ready for instruction when the example runs reliably, the explanation is clear, common errors can be diagnosed, and the exercise has a well-defined expected result.

## Tkinter focus

Tkinter is a required area of preparation and has its own dedicated directory. The planned scope includes:

- What Tkinter is and when a graphical interface is useful
- Creating a window and understanding `mainloop()`
- Labels, buttons, entry fields, and text widgets
- Reading user input and displaying output
- Callback functions and event-driven programming
- Passing a function as a callback versus calling it immediately
- The `command` option and `bind()`
- Layout management with `pack()`, `grid()`, and `place()`
- Widget configuration and basic input validation
- Handling errors and debugging common GUI issues
- Building small applications such as a greeting app, age calculator, calculator, quiz, and student form
- Explaining Tkinter concepts in a way that is accessible to beginners

Technical reference: [Python Tkinter documentation](https://docs.python.org/3/library/tkinter.html).

## Curriculum alignment

The roadmap is provisional until the assigned syllabus and onboarding requirements are confirmed. Those requirements take priority over the suggested sequence in this repository. The scope and order should be updated to match the course, learner experience, lesson duration, and teaching platform.

The repository is focused on Python teaching and Tkinter preparation. It is separate from the Python engineering and Python backend engineering learning tracks.

## Getting started

1. Review `ROADMAP.md` to understand the planned topic sequence.
2. Review `TODO.md` to identify current preparation priorities.
3. Confirm the Python environment and verify that Tkinter runs correctly.
4. Prepare and test demonstrations before using them in a lesson.
5. Create exercises with clear instructions and expected behaviour.
6. Update the roadmap as the assigned curriculum and teaching requirements become available.

## References

- [Python documentation](https://docs.python.org/3/)
- [Tkinter documentation](https://docs.python.org/3/library/tkinter.html)
- [CodeYoung](https://www.codeyoung.com/)
