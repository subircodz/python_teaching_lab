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
