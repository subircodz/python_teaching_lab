# Lesson 08: Working with the Text Widget

## Goal

Create a multi-line text area for longer user input.

## Why does this code exist?

Entry is designed for a single line. When an application needs a paragraph or a note, the Text widget is more suitable.

## The code

~~~python
import tkinter

window = tkinter.Tk()
window.title("Text Widget")
window.geometry("450x300")

instruction = tkinter.Label(window, text="Write a short note:")
instruction.pack(pady=5)

note_box = tkinter.Text(window, width=40, height=8)
note_box.pack(padx=10, pady=10)

window.mainloop()
~~~

## Understand the important parts

- `tkinter.Text()` creates a multi-line text area.
- `width` and `height` control the approximate number of characters and lines shown, not a pixel measurement.
- `note_box.pack()` places the Text widget in the window.
- Pressing Enter inside the widget starts a new line.

## Run it

~~~bash
python3 09_tkinter/08_text_widget.py
~~~

## Expected result

A larger text area appears below the instruction. You can type multiple lines.

## Small change task

Change the Text widget height to 5 and width to 35.

## Check your understanding

1. When should we use Text instead of Entry?
2. What do width and height represent here?
3. How can a user move to a new line?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
