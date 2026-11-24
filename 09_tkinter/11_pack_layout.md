# Lesson 11: Arranging Widgets with pack()

## Goal

Use pack() options to control the position and available space of widgets.

## Why does this code exist?

Widgets need a layout manager to decide where they appear. pack() arranges widgets in relation to one another. It is useful for simple layouts and for stacking or placing items along a side.

## The code

~~~python
import tkinter

window = tkinter.Tk()
window.title("Pack Layout")
window.geometry("450x300")

top_label = tkinter.Label(window, text="Top area", bg="lightblue")
top_label.pack(fill="x")

left_button = tkinter.Button(window, text="Left")
left_button.pack(side="left", padx=10, pady=10)

right_button = tkinter.Button(window, text="Right")
right_button.pack(side="right", padx=10, pady=10)

bottom_label = tkinter.Label(window, text="Bottom area", bg="lightgreen")
bottom_label.pack(side="bottom", fill="x")

window.mainloop()
~~~

## Understand the important parts

- `side="left"` and `side="right"` place widgets along the chosen side.
- `side="bottom"` places a widget at the bottom of the remaining area.
- `fill="x"` lets a widget stretch horizontally.
- `padx` and `pady` add space outside the widget.
- The order in which widgets are packed affects the final layout.

## Run it

~~~bash
python3 09_tkinter/11_pack_layout.py
~~~

## Expected result

The window shows a blue Label across the top, buttons near the left and right sides, and a green Label at the bottom.

## Small change task

Add another Label and place it at the top with `fill="x"`.

## Check your understanding

1. What does side control in pack()?
2. What does fill="x" do?
3. What is the purpose of padx and pady?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
