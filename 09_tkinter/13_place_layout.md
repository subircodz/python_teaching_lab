# Lesson 13: Positioning Widgets with place()

## Goal

Lesson 13: Positioning Widgets with place() in a small runnable example.

## Why does this code exist?

place() positions widgets using coordinates or relative positions. It is useful for fixed layouts, but it does not automatically rearrange widgets when the window changes size.

## The code

~~~python
import tkinter
window = tkinter.Tk()
window.title("Place Layout")
window.geometry("400x250")
tkinter.Label(window, text="Welcome", font=("Arial", 16)).place(x=140, y=30)
tkinter.Label(window, text="Name:").place(x=60, y=100)
tkinter.Entry(window).place(x=120, y=100)
tkinter.Button(window, text="Submit").place(x=160, y=160)
window.mainloop()
~~~

## Understand the important parts

- x is the horizontal position from the left side of the parent.
- y is the vertical position from the top of the parent.
- place() can also use relx and rely, which are fractions of the parent's size.
- Fixed positions may look wrong when the window is resized.

## Run it

~~~bash
python3 09_tkinter/13_place_layout.py
~~~

## Expected result

The widgets appear at the coordinates given in the code.

## Small change task

Move the Submit button to x=150, y=180.

## Check your understanding

1. From which corner are x and y measured?
2. What is one disadvantage of fixed coordinates?
3. What is the difference between x and relx?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
