# Lesson 03: Changing a Label's Text Colour

## Goal

Change the colour of the text displayed by a Label.

For this lesson, we will learn only one new option: `fg`.

## Why does this code exist?

In Lesson 02, our Label displayed text using Tkinter's default appearance. Labels can be customised so that important text is easier to notice.

The `fg` option controls the foreground colour. For a Label, foreground means the text colour.

For example, `fg="red"` makes the Label's text red.

## The code

~~~python
import tkinter

# Create the main application window
window = tkinter.Tk()
window.title("Label Text Colour")
window.geometry("500x300")

# Create a Label with red text
label = tkinter.Label(window, text="Hello World", fg="red")

# Display the Label inside the window
label.pack()

# Start the event loop
window.mainloop()
~~~

## Understand the new part

~~~python
label = tkinter.Label(window, text="Hello World", fg="red")
~~~

We already know most of this line:

- `tkinter.Label()` creates a Label widget.
- `window` is the parent window.
- `text="Hello World"` sets the text to display.
- `fg="red"` sets the text colour to red.

Here, `fg` is an option passed to the Label when we create it. The value `"red"` is a colour name understood by Tkinter.

You can try other common colour names, such as `"blue"`, `"green"`, or `"purple"`.

## Run it

From the repository root:

~~~bash
python3 09_tkinter/03_label_text_color.py
~~~

## Expected result

A window titled `Label Text Colour` should appear. Inside it, the words `Hello World` should be displayed in red.

## Common mistakes

- **Using `fg` on the window:** In this example, `fg` is an option of the Label, so it belongs inside `tkinter.Label(...)`.
- **Forgetting quotation marks:** Write `fg="red"`, not `fg=red`. The colour name is a string.
- **Removing `pack()`:** The Label will be created but will not be placed in the window.

## Check your understanding

1. What does `fg` control in a Label?
2. In `fg="red"`, why is `red` inside quotation marks?
3. Where should we write the `fg` option: inside `tkinter.Tk()` or inside `tkinter.Label()`?

## Small change task

Change the text colour from red to blue. Run the program and check the result.

## Completion check

You are ready to continue when you can explain what `fg` does and change the Label's text colour without copying the example.
