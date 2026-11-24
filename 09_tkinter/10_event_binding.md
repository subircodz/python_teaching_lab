# Lesson 10: Handling a Keyboard Event with bind()

## Goal

Use bind() to respond to a keyboard event.

## Why does this code exist?

Button command handles a button's main action. Sometimes we need to respond to other events, such as a key press or a mouse click. Tkinter's bind() method connects an event to a handler function.

## The code

~~~python
import tkinter

def handle_enter_key(event):
    result_label.config(text="You pressed Enter!")

window = tkinter.Tk()
window.title("Keyboard Event")
window.geometry("400x250")

instruction = tkinter.Label(
    window,
    text="Click the window and press Enter"
)
instruction.pack(pady=15)

result_label = tkinter.Label(window, text="")
result_label.pack(pady=10)

window.bind("<Return>", handle_enter_key)

window.mainloop()
~~~

## Understand the important parts

- `window.bind("<Return>", handle_enter_key)` tells Tkinter to call the handler when Enter is pressed while the window has focus.
- `<Return>` is Tkinter's event pattern for the Enter key.
- The handler receives an event object. That is why `handle_enter_key` has an `event` parameter.
- A function connected with bind() receives an event argument. A simple Button command callback does not receive that event argument.

## Run it

~~~bash
python3 09_tkinter/10_event_binding.py
~~~

## Expected result

Click the window and press Enter. The result Label changes to You pressed Enter!.

## Small change task

Bind the Escape key using `<Escape>` and make it display `Escape was pressed`.

## Check your understanding

1. What does bind() connect?
2. Why does the handler accept an event parameter?
3. How is a bind() handler different from a Button command callback?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
