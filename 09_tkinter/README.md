# Tkinter Fundamentals

This directory contains small, separate lessons for learning Tkinter from the beginning. Each Python example demonstrates one main idea. The matching Markdown lesson explains why the code exists, what each important line does, how to run it, and what result to expect.

## Learning sequence

1. [Your first Tkinter window](01_first_window.md)
2. [Displaying text with a Label](02_label.md)
3. [Changing a Label's text colour](03_label_text_color.md)
4. Button widget
5. Entry widget and user input
6. Reading input and displaying output
7. Callback functions and event-driven programming
8. Layout managers: `pack()`, `grid()`, and `place()`
9. Widget configuration and basic validation
10. Small GUI applications

The sequence will grow as each concept is taught and tested.

## How to study

- Read one lesson at a time.
- Run its matching Python file.
- Change one small thing and run it again.
- Answer the check questions without looking at the explanation.
- Do not move to the next lesson until you can explain the current one in your own words.

## Run an example

From the repository root, run:

~~~bash
python3 09_tkinter/01_first_window.py
~~~

Use the matching filename for the lesson you want to run.

## Environment

Tkinter must be installed in the Python environment used to run the examples. On Debian-based Linux systems, if it is missing, install it with:

~~~bash
sudo apt install python3-tk
~~~

You can check the installation with:

~~~bash
python3 -m tkinter
~~~

A small test window should appear.

## Important learning rule

A Python file is the runnable demonstration, not the complete lesson. Use the matching Markdown file to understand the purpose and behaviour of the code. Do not treat copying a working example as proof that the concept is understood.
