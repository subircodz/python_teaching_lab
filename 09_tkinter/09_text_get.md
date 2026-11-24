# Lesson 09: Reading Text from a Text Widget

## Goal

Read multi-line text and display its character count.

## Why does this code exist?

The Text widget uses index positions when reading its contents. Its get() method needs a starting index and an ending index.

## The code

~~~python
import tkinter

def count_characters():
    note = note_box.get("1.0", "end-1c")
    result_label.config(text=f"Characters: {len(note)}")

window = tkinter.Tk()
window.title("Read Text")
window.geometry("450x350")

note_box = tkinter.Text(window, width=40, height=8)
note_box.pack(padx=10, pady=10)

count_button = tkinter.Button(
    window,
    text="Count Characters",
    command=count_characters
)
count_button.pack()

result_label = tkinter.Label(window, text="")
result_label.pack(pady=5)

window.mainloop()
~~~

## Understand the important parts

- `get("1.0", "end-1c")` reads from line 1, character 0, up to the final user-entered character.
- Tkinter Text widgets keep a final newline, so `end-1c` excludes that extra newline.
- `len(note)` counts the characters in the string returned by get().
- The callback updates the result Label after the button is clicked.

## Run it

~~~bash
python3 09_tkinter/09_text_get.py
~~~

## Expected result

Type a few lines and click Count Characters. The Label displays the number of characters entered.

## Small change task

Change the program to count words. Hint: use `len(note.split())`.

## Check your understanding

1. Why does Text get() need two index values?
2. What does 1.0 mean?
3. Why is end-1c used instead of just end?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
