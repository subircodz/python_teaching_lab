# Lesson 06: Creating an Entry Widget

## Goal

Create a single-line text field where the user can type.

## Why does this code exist?

A Label displays information, while an Entry widget accepts a short piece of text from the user. This lesson introduces the input field without reading its value yet.

## The code

~~~python
import tkinter

window = tkinter.Tk()
window.title("Entry Example")
window.geometry("400x250")

name_entry = tkinter.Entry(window)
name_entry.pack(padx=20, pady=20)

window.mainloop()
~~~

## Understand the important parts

- `tkinter.Entry(window)` creates a single-line input widget.
- `window` is the parent that contains the Entry.
- `name_entry` stores a reference to the widget so we can use it later.
- `name_entry.pack()` places the input field in the window.

## Run it

~~~bash
python3 09_tkinter/06_entry.py
~~~

## Expected result

A window appears with an empty text field. You can click inside it and type text.

## Small change task

Add a Label above the Entry with the text `Enter your name:`.

## Check your understanding

1. Which widget accepts single-line text input?
2. What does `name_entry` refer to?
3. Why do we need a layout manager?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
