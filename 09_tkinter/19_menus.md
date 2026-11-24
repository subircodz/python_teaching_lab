# Lesson 19: Creating a Menu

## Goal

Lesson 19: Creating a Menu in a small runnable example.

## Why does this code exist?

Menus organize application actions in a familiar place. A menu bar can contain menus such as File, Edit, and Help. Each menu item can be connected to a callback.

## The code

~~~python
import tkinter
from tkinter import messagebox
def open_about():
    messagebox.showinfo("About", "Tkinter Menu Demo")
window = tkinter.Tk()
window.title("Menu Example")
window.geometry("400x250")
menu_bar = tkinter.Menu(window)
file_menu = tkinter.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="About", command=open_about)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=window.destroy)
menu_bar.add_cascade(label="File", menu=file_menu)
window.config(menu=menu_bar)
window.mainloop()
~~~

## Understand the important parts

- Menu(window) creates the menu bar.
- Menu(menu_bar, tearoff=0) creates a menu attached to the menu bar.
- add_command() adds a clickable item and connects it to a callback.
- add_separator() adds a visual divider.
- add_cascade() attaches a submenu to the menu bar.
- window.config(menu=menu_bar) displays the menu bar.

## Run it

~~~bash
python3 09_tkinter/19_menus.py
~~~

## Expected result

The window displays a File menu. About opens an information dialog, and Exit closes the application.

## Small change task

Add a Help menu with an About item.

## Check your understanding

1. What is a menu bar used for?
2. What does add_command() do?
3. Why call window.config(menu=menu_bar)?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
