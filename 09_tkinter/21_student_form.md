# Lesson 21: Mini Project - Student Details Form

## Goal

Lesson 21: Mini Project - Student Details Form in a small runnable example.

## Why does this code exist?

Individual widgets are useful, but real applications combine them. This form practises arranging related fields, reading input, checking required values, and displaying a result.

## The code

~~~python
import tkinter
from tkinter import messagebox

def submit_form():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    if not name or not email:
        messagebox.showwarning("Missing Details", "Please enter both name and email.")
        return
    result_label.config(text=f"Submitted: {name} ({email})")

window = tkinter.Tk()
window.title("Student Form")
window.geometry("420x260")

form_frame = tkinter.Frame(window, padx=15, pady=15)
form_frame.pack()

tkinter.Label(form_frame, text="Name:").grid(row=0, column=0, padx=5, pady=8, sticky="e")
name_entry = tkinter.Entry(form_frame, width=25)
name_entry.grid(row=0, column=1, padx=5, pady=8)

tkinter.Label(form_frame, text="Email:").grid(row=1, column=0, padx=5, pady=8, sticky="e")
email_entry = tkinter.Entry(form_frame, width=25)
email_entry.grid(row=1, column=1, padx=5, pady=8)

tkinter.Button(window, text="Submit", command=submit_form).pack(pady=5)
result_label = tkinter.Label(window, text="")
result_label.pack(pady=5)
window.mainloop()
~~~

## Understand the important parts

- The Frame groups the form fields.
- grid() aligns Labels and Entry widgets in two columns inside the Frame.
- strip() removes spaces from the start and end of entered text.
- The if condition checks whether either required field is empty.
- return stops the callback after showing a warning.
- If both fields contain text, the result Label is updated.
- This is basic required-field checking, not full email validation.

## Run it

~~~bash
python3 09_tkinter/21_student_form.py
~~~

## Expected result

Submit with empty fields and a warning appears. Enter a name and email, then submit. The result Label displays the details.

## Small change task

Add a Phone field and make it required. Update the validation condition and result message.

## Check your understanding

1. Why are the form fields inside a Frame?
2. What does strip() do?
3. Why does the callback use return after showing the warning?
4. Is checking for an empty email the same as validating an email address?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
