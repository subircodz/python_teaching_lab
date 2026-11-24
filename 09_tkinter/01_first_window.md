# Lesson 01: Your First Tkinter Window

## Goal

Create a basic desktop application window and understand the minimum structure needed to keep it open.

By the end of this lesson, you should be able to explain what `Tk()`, `title()`, `geometry()`, and `mainloop()` do.

## Why does this code exist?

A GUI application needs a window where its visual elements can appear. Before adding buttons, text fields, or menus, we need to create that main window.

Tkinter is Python's standard interface to the Tcl/Tk GUI toolkit. It gives Python code a way to create and control desktop windows and widgets.

The file [01_first_window.py](01_first_window.py) is the smallest starting example for our Tkinter work.

## The code

~~~python
import tkinter

# Create the main application window
window = tkinter.Tk()

# Set the window title
window.title("My First GUI Application")

# Set the window size: 500 pixels wide and 300 pixels high
window.geometry("500x300")

# Start the event loop and keep the window running
window.mainloop()
~~~

## Understand each part

### 1. Import Tkinter

~~~python
import tkinter
~~~

This makes the Tkinter module available in this Python file. We need to import it before using names such as `tkinter.Tk()`.

### 2. Create the main window

~~~python
window = tkinter.Tk()
~~~

- `tkinter.Tk()` creates the main application window.
- `window` is a variable that refers to the window object.
- The equals sign stores the object returned by `Tk()` in that variable.

We use `window` later to change the window's settings and add widgets to it.

### 3. Set the title

~~~python
window.title("My First GUI Application")
~~~

The `title()` method sets the text shown in the window's title bar. The text inside quotation marks is the title we want.

### 4. Set the size

~~~python
window.geometry("500x300")
~~~

The size is written as a string in the form `"widthxheight"`.

In this example:

- Width is 500 pixels.
- Height is 300 pixels.
- The `x` between the numbers is a lowercase letter, not a multiplication sign.

### 5. Start the event loop

~~~python
window.mainloop()
~~~

A GUI application must stay active so it can respond to events. Events include mouse clicks, keyboard input, and requests to close the window.

`mainloop()` starts Tkinter's event loop. It waits for events and lets Tkinter process them. The loop normally ends when the application window is closed.

Without this call, the Python script reaches its end and the GUI does not remain running.

## Mental model

Think of the program in this order:

1. Import the tool we need.
2. Create the main window.
3. Set the window's properties.
4. Start the event loop so the application can respond to the user.

The event loop is not a button or a widget. It is the part that keeps the GUI application responsive.

## Run it

From the repository root:

~~~bash
python3 09_tkinter/01_first_window.py
~~~

## Expected result

A desktop window should appear with:

- Title: `My First GUI Application`
- Width: approximately 500 pixels
- Height: approximately 300 pixels

The window should remain open until you close it.

## Common mistakes

- **Using `tkinter.TK()`:** Python names are case-sensitive. The correct class name is `Tk`, with a capital T and lowercase k.
- **Forgetting the import:** Python will not know what `tkinter` refers to.
- **Writing the geometry as `500, 300`:** Tkinter expects a string such as `"500x300"`.
- **Leaving out `mainloop()`:** The script will not start the normal GUI event loop.

## Check your understanding

1. Why do we import Tkinter?
2. What does `tkinter.Tk()` create?
3. What does the variable `window` allow us to do?
4. Which number in `"500x300"` represents the height?
5. Why does a GUI program need `mainloop()`?

## Small change task

Make a copy of the example and change the title to `Tkinter Practice` and the size to `600x400`.

Run it and confirm that the title and dimensions change.

## Completion check

You are ready to continue when you can create this window without copying the file and explain the purpose of all five code lines in your own words.
