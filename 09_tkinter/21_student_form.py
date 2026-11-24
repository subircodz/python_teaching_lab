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
