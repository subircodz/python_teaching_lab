# Lesson 12: Arranging Widgets with grid()

## Goal

Lesson 12: Arranging Widgets with grid() in a small runnable example.

## Why does this code exist?

grid() is useful for form-like layouts. It places widgets into cells identified by row and column numbers.

## The code

~~~python
import tkinter
window = tkinter.Tk()
window.title("Grid Layout")
window.geometry("350x200")
tkinter.Label(window, text="Name:").grid(row=0, column=0, padx=10, pady=10, sticky="e")
tkinter.Entry(window).grid(row=0, column=1, padx=10, pady=10)
tkinter.Label(window, text="Email:").grid(row=1, column=0, padx=10, pady=10, sticky="e")
tkinter.Entry(window).grid(row=1, column=1, padx=10, pady=10)
window.mainloop()
~~~

## Understand the important parts

- Grid indexes start at zero.
- `row=0, column=0` is the first row and first column.
- `padx` and `pady` add spacing.
- `sticky="e"` aligns a widget to the right side of its cell.
- Do not use pack() and grid() for widgets that share the same parent.

## Run it

~~~bash
python3 09_tkinter/12_grid_layout.py
~~~

## Expected result

Name and Email labels appear in the first column, with Entry fields beside them.

## Small change task

Add a Password label and Entry in row 2.

## Check your understanding

1. How are grid indexes counted?
2. What does sticky="e" mean?
3. Why should pack() and grid() not be mixed in one parent?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
