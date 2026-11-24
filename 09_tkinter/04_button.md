# Lesson 04: Creating a Button

## Goal

Create a Button widget and display it in the main window.

## Why does this code exist?

A Label displays information. A Button gives the user something to click. This first example is visual only. We will connect it to an action in the next lesson.

## The code

~~~python
import tkinter

window = tkinter.Tk()
window.title("Button Example")
window.geometry("400x250")

button = tkinter.Button(window, text="Click Me")
button.pack(pady=20)

window.mainloop()
~~~

## Understand the important parts

- `tkinter.Button(window, text="Click Me")` creates the Button.
- `window` is its parent.
- `text` sets the words shown on the button.
- `pack()` places the widget in its parent. Creating a widget and displaying it are separate steps.

## Run it

~~~bash
python3 09_tkinter/04_button.py
~~~

## Expected result

A window titled Button Example appears with a button labelled Click Me. Clicking it does not perform an action yet.

## Small change task

Change the button text to Start.

## Check your understanding

1. What is a Button used for?
2. What does the parent argument mean?
3. Why do we call pack()?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
