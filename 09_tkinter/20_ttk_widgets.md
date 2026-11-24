# Lesson 20: Using Themed Tkinter Widgets

## Goal

Lesson 20: Using Themed Tkinter Widgets in a small runnable example.

## Why does this code exist?

Tkinter includes a themed widget set called ttk. These widgets use the platform's theme more closely and provide a different appearance from classic Tkinter widgets.

## The code

~~~python
import tkinter
from tkinter import ttk
window = tkinter.Tk()
window.title("Themed Widgets")
window.geometry("400x250")
ttk.Label(window, text="Choose a subject:").pack(pady=10)
subject_box = ttk.Combobox(
    window,
    values=["Python", "Mathematics", "Science"],
    state="readonly"
)
subject_box.pack(pady=5)
subject_box.current(0)
ttk.Button(window, text="Submit").pack(pady=10)
window.mainloop()
~~~

## Understand the important parts

- `from tkinter import ttk` imports the themed widget set.
- ttk.Label and ttk.Button are themed versions of common widgets.
- ttk.Combobox provides a drop-down list.
- `state="readonly"` allows selection without typing a new value.
- `current(0)` selects the first item.

## Run it

~~~bash
python3 09_tkinter/20_ttk_widgets.py
~~~

## Expected result

A themed Label, drop-down list, and themed Submit button appear. The first subject is selected initially.

## Small change task

Add History to the Combobox values. Try changing the state option and observe the difference.

## Check your understanding

1. What does ttk provide?
2. What does state="readonly" do?
3. What does current(0) select?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
