# Lesson 15: Working with a Listbox

## Goal

Lesson 15: Working with a Listbox in a small runnable example.

## Why does this code exist?

A Listbox displays multiple items and allows the user to select from them. It is useful when the available choices should be visible together.

## The code

~~~python
import tkinter
def show_selection():
    selected = items_listbox.curselection()
    if selected:
        item = items_listbox.get(selected[0])
        result_label.config(text=f"Selected: {item}")
    else:
        result_label.config(text="No item selected")
window = tkinter.Tk()
window.title("Listbox Example")
window.geometry("350x300")
items_listbox = tkinter.Listbox(window, height=5)
items_listbox.pack(pady=10)
for item in ["Apple", "Banana", "Mango", "Orange"]:
    items_listbox.insert(tkinter.END, item)
tkinter.Button(window, text="Show Selection", command=show_selection).pack(pady=5)
result_label = tkinter.Label(window, text="Choose an item")
result_label.pack(pady=5)
window.mainloop()
~~~

## Understand the important parts

- Listbox(window) creates the list area.
- `insert(tkinter.END, item)` adds an item at the end.
- `curselection()` returns the selected row indexes.
- `get(selected[0])` reads the first selected item.
- The if check prevents reading an item when nothing is selected.

## Run it

~~~bash
python3 09_tkinter/15_listbox.py
~~~

## Expected result

Choose a fruit and click Show Selection. The Label displays the selected fruit. If nothing is selected, it displays No item selected.

## Small change task

Add Grapes to the list and change the Listbox height to 3.

## Check your understanding

1. What does insert(END, item) do?
2. What does curselection() return?
3. Why do we check if selected first?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
