# Errors, Exceptions, Modules, and Files

## Purpose

This phase teaches learners how to understand common program errors, handle expected problems, organise code into separate Python files, and save information for later use.

The goal is not to hide every error. Learners should understand what went wrong, read useful parts of an error message, and choose a suitable way to handle a problem.

## Lessons

1. [Understanding errors and tracebacks](01_understanding_errors_and_tracebacks.md)
2. [Handling exceptions with try and except](02_handling_exceptions.md)
3. [Modules and imports](03_modules_and_imports.md)
4. [Reading and writing files](04_reading_and_writing_files.md)
5. [Mini project: Notes manager](05_notes_manager_project.md)
6. [Instructor solutions](instructor_solutions.md)

## Suggested teaching order

Start with small programs that produce familiar errors. Ask learners to read the error message before changing the code. Then show how `try` and `except` can handle an expected problem without making the program stop unexpectedly.

Introduce modules by moving a small function into another Python file. Teach file handling only after learners understand strings and basic input and output.

For each lesson:

1. Explain the purpose in simple language.
2. Run a short example.
3. Ask learners to predict what will happen.
4. Change one thing and run it again.
5. Discuss common mistakes.
6. Let learners complete the exercises before showing instructor solutions.

## Completion standard

A learner should be able to:

- Tell the difference between a syntax error and an exception that occurs while a program runs.
- Find the useful information in a traceback.
- Handle a common exception using a specific `except` block.
- Import and use a function from another Python file.
- Open, read, and write a text file.
- Use a `with` statement to manage a file.
- Build a small program that saves and reads information.

## Important teaching points

- An error message is useful information. Read it before changing code.
- Do not use a broad `except:` block to hide problems.
- A module is a Python file that can be imported into another Python file.
- The file path is interpreted relative to the program's current working directory when a relative path is used.
- Opening a file with mode `"w"` replaces its existing contents. Mode `"a"` adds content at the end.
- A `with open(...)` block closes the file automatically when the block finishes.

## Scope

This is a beginner introduction. Advanced exception design, custom exceptions, packages, virtual environments, binary files, and complex file paths can be taught later if the course requires them.
