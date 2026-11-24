# Lesson 18: Drawing with Canvas

## Goal

Lesson 18: Drawing with Canvas in a small runnable example.

## Why does this code exist?

A Canvas is a drawing area. It can display lines, rectangles, ovals, text, and other visual items. It is useful for diagrams, simple games, and visual projects.

## The code

~~~python
import tkinter
window = tkinter.Tk()
window.title("Canvas Drawing")
window.geometry("450x350")
canvas = tkinter.Canvas(window, width=400, height=280, bg="white")
canvas.pack(padx=10, pady=10)
canvas.create_line(20, 20, 180, 20, fill="blue", width=3)
canvas.create_rectangle(30, 50, 150, 130, fill="lightblue")
canvas.create_oval(190, 50, 300, 130, fill="lightgreen")
canvas.create_text(200, 200, text="My Canvas", font=("Arial", 16))
window.mainloop()
~~~

## Understand the important parts

- Canvas width and height are measured in pixels.
- create_line() draws a line between two points.
- create_rectangle() uses the top-left and bottom-right coordinates.
- create_oval() draws an oval inside the given bounding rectangle.
- create_text() places text at a coordinate.
- Canvas coordinates start at the top-left corner.

## Run it

~~~bash
python3 09_tkinter/18_canvas.py
~~~

## Expected result

A white drawing area appears with a blue line, a light-blue rectangle, a light-green oval, and the words My Canvas.

## Small change task

Change the shape colours and add another rectangle.

## Check your understanding

1. Where is the Canvas coordinate origin?
2. Which method draws an oval?
3. What do the four coordinates of create_rectangle() describe?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
