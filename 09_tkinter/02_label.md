# Lesson 02: Displaying Text with a Label

## Goal

Create a Label widget and make it visible inside the main application window.

By the end of this lesson, you should understand:

- What a widget is.
- Why a Label is useful.
- Why creating a widget and displaying it are two separate steps.
- What `pack()` does at a basic level.

## Why does this code exist?

Our first window was empty. A GUI needs visual elements to show information or let the user interact with the application.

Tkinter calls these visual elements **widgets**. A Label is a widget used to display text or an image. For now, we will use it to display a simple message.

The file [02_label.py](02_label.py) builds on the first window example by adding one Label.

## The code

~~~python
import tkinter

# Create the main application window
window = tkinter.Tk()
window.title("Label Example")
window.geometry("500x300")

# Create a Label widget inside the main window
label = tkinter.Label(window, text="Hello World")

# Place the Label inside the window
label.pack()

# Start the event loop
window.mainloop()
~~~

## Understand each part

### 1. Create the window

~~~python
window = tkinter.Tk()
window.title("Label Example")
window.geometry("500x300")
~~~

These lines are familiar from Lesson 01. We need a parent window before we can put a Label inside it.

### 2. Create the Label

~~~python
label = tkinter.Label(window, text="Hello World")
~~~

Break this statement into parts:

- `tkinter.Label()` creates a Label widget.
- `window` is the parent of the Label. It tells Tkinter which window should contain this widget.
- `text="Hello World"` sets the text that the Label should display.
- `label` is the variable that refers to the newly created Label.

A parent is the container that holds another widget. Here, the main window is the Label's parent.

### 3. Display the Label with pack()

~~~python
label.pack()
~~~

Creating a widget does not automatically decide where it should appear. Tkinter needs a layout manager to arrange the widget inside its parent.

`pack()` is one of Tkinter's layout managers. It places the widget in the parent window. At this stage, you only need to know that it makes the Label appear.

We will study layout managers properly in a later lesson.

### 4. Start the event loop

~~~python
window.mainloop()
~~~

This starts the event loop, just as it did in Lesson 01. The application stays active and can respond to events.

## Important difference: create versus display

These are two separate actions:

~~~python
label = tkinter.Label(window, text="Hello World")
label.pack()
~~~

The first line creates the Label object. The second line asks the layout manager to place it in the window.

If you remove `label.pack()`, the Label is created in Python, but it is not placed in the window, so you will not see it.

## Run it

From the repository root:

~~~bash
python3 09_tkinter/02_label.py
~~~

## Expected result

A window titled `Label Example` should appear. It should show the text:

~~~text
Hello World
~~~

The text will appear near the top area of the window using the default `pack()` layout.

## Common mistakes

- **Forgetting the parent:** `tkinter.Label(window, ...)` needs the parent window as its first argument in this example.
- **Creating the Label but not calling a layout manager:** The Label will not be visible.
- **Calling `pack` on the wrong variable:** Call `label.pack()` on the Label object you created.
- **Putting `mainloop()` before creating the Label:** The event loop should start after the widgets have been created and arranged.

## Check your understanding

1. What is a widget?
2. What kind of information can a Label display?
3. In `tkinter.Label(window, text="Hello World")`, what does `window` represent?
4. Why do we need `label.pack()`?
5. What is the difference between creating a Label and displaying it?

## Small change task

Change the Label text from `Hello World` to `I am learning Tkinter`.

Run the program and check that the new message appears.

## Completion check

You are ready to continue when you can create a window, add a Label, display it with `pack()`, and explain why the Label needs both a parent and a layout manager.
