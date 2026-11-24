# Lesson 07: Reading Input and Displaying Output

## Goal

Read text from an Entry widget and update a Label when the user clicks a button.

## Why does this code exist?

An input field is useful only when the program can read what the user typed. This example connects Entry for input, a Button callback to process it, and Label for output.

## The code

~~~python
import tkinter

def show_name():
    name = name_entry.get()
    result_label.config(text=f"Hello, {name}!")

window = tkinter.Tk()
window.title("Read User Input")
window.geometry("400x250")

prompt_label = tkinter.Label(window, text="Enter your name:")
prompt_label.pack(pady=5)

name_entry = tkinter.Entry(window)
name_entry.pack(pady=5)

show_button = tkinter.Button(
    window,
    text="Show Greeting",
    command=show_name
)
show_button.pack(pady=10)

result_label = tkinter.Label(window, text="")
result_label.pack(pady=5)

window.mainloop()
~~~

## Understand the important parts

- `name_entry.get()` reads the current text from the Entry. It returns a string.
- `show_name()` runs only after the button is clicked because it is connected through `command`.
- `result_label.config(text=...)` changes the Label's text after the window has been created.
- The widgets are created before `mainloop()` starts. The callback runs later in response to a click.

## Run it

~~~bash
python3 09_tkinter/07_read_entry.py
~~~

## Expected result

Type `Riya` and click Show Greeting. The result Label changes to `Hello, Riya!`.

## Small change task

Change the greeting to `Nice to meet you, <name>`. Also test the program with an empty Entry.

## Check your understanding

1. What does `get()` return?
2. When does `show_name()` run?
3. What does `config()` change?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
