import tkinter

window = tkinter.Tk()
window.title("Entry Example")
window.geometry("500x300")

label = tkinter.Label(window, text="Enter your name:")
label.pack()

name_entry = tkinter.Entry(window)
name_entry.pack(padx=20, pady=20)

window.mainloop()
