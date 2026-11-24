# Lesson 05: Making a Button Perform an Action

## Goal

Connect a Button to a function using the `command` option.

## Why does this code exist?

A button becomes useful when clicking it causes something to happen. Tkinter uses a callback function for this. A callback is a function that Tkinter runs later when the user performs an action.

## The code

~~~python
import tkinter

def show_message():
    print("The button was clicked!")

window = tkinter.Tk()
window.title("Button Command")
window.geometry("400x250")

button = tkinter.Button(
    window,
    text="Click Me",
    command=show_message
)
button.pack(pady=20)

window.mainloop()
~~~

## Understand the important parts

- `show_message()` is defined first. Defining it does not run it.
- `command=show_message` gives Tkinter the function to run when the button is clicked.
- Do not write `command=show_message()`. Parentheses call the function immediately while the button is being created.
- `print()` writes to the terminal, not inside the GUI window.

## Run it

~~~bash
python3 09_tkinter/05_button_command.py
~~~

## Expected result

Clicking the button prints `The button was clicked!` in the terminal.

## Small change task

Change the function so it prints `Welcome to Tkinter!`.

## Check your understanding

1. What is a callback function?
2. Why do we write `command=show_message` without parentheses?
3. Where does the printed message appear?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
