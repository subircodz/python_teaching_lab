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
