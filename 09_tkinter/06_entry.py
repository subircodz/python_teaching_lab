import tkinter

window = tkinter.Tk()
window.title("Entry Example")
window.geometry("400x250")

name_entry = tkinter.Entry(window)
name_entry.pack(padx=20, pady=20)

window.mainloop()
