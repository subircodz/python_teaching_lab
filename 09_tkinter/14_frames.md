# Lesson 14: Grouping Widgets with Frame

## Goal

Lesson 14: Grouping Widgets with Frame in a small runnable example.

## Why does this code exist?

As an application grows, arranging every widget directly inside the main window becomes difficult. A Frame is a container that can hold and organize other widgets.

## The code

~~~python
import tkinter
window = tkinter.Tk()
window.title("Frames")
window.geometry("400x250")
top_frame = tkinter.Frame(window, bg="lightblue", padx=10, pady=10)
top_frame.pack(fill="x", padx=10, pady=10)
tkinter.Label(top_frame, text="Name:").pack(side="left")
tkinter.Entry(top_frame).pack(side="left", padx=10)
bottom_frame = tkinter.Frame(window, bg="lightyellow", padx=10, pady=10)
bottom_frame.pack(fill="x", padx=10, pady=10)
tkinter.Button(bottom_frame, text="Save").pack()
window.mainloop()
~~~

## Understand the important parts

- A Frame is created with its parent window.
- The Name Label and Entry use top_frame as their parent.
- The Save button uses bottom_frame as its parent.
- A Frame is arranged inside its parent, and its own widgets are arranged inside the Frame.
- Different Frames can use different geometry managers because they are different parents.

## Run it

~~~bash
python3 09_tkinter/14_frames.py
~~~

## Expected result

The window shows two coloured sections. The top section contains the Name field, and the bottom section contains the Save button.

## Small change task

Add an Email Entry inside top_frame.

## Check your understanding

1. What is a Frame used for?
2. Which parent should be passed to a widget inside top_frame?
3. Can different Frames use different layout managers?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
