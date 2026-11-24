# Lesson 17: Showing Pop-up Dialog Boxes

## Goal

Lesson 17: Showing Pop-up Dialog Boxes in a small runnable example.

## Why does this code exist?

Sometimes a message should appear in a separate dialog instead of taking space inside the main window. Tkinter's messagebox module provides ready-made pop-up dialogs.

## The code

~~~python
import tkinter
from tkinter import messagebox
def show_success():
    messagebox.showinfo("Saved", "Your details were saved.")
def show_warning():
    messagebox.showwarning("Warning", "Please check your details.")
window = tkinter.Tk()
window.title("Message Boxes")
window.geometry("350x200")
tkinter.Button(window, text="Show Success", command=show_success).pack(pady=10)
tkinter.Button(window, text="Show Warning", command=show_warning).pack(pady=10)
window.mainloop()
~~~

## Understand the important parts

- `from tkinter import messagebox` imports the dialog functions.
- `showinfo(title, message)` displays an information dialog.
- `showwarning(title, message)` displays a warning dialog.
- Other useful functions include showerror() and askyesno().

## Run it

~~~bash
python3 09_tkinter/17_messagebox.py
~~~

## Expected result

Each button opens a separate dialog with the title and message provided.

## Small change task

Add a third button that uses messagebox.showerror().

## Check your understanding

1. Why do we import messagebox separately?
2. What arguments does showinfo() accept?
3. Which dialog function can ask a Yes or No question?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
