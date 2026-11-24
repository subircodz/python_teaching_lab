import tkinter
from tkinter import messagebox
def open_about():
    messagebox.showinfo("About", "Tkinter Menu Demo")
window = tkinter.Tk()
window.title("Menu Example")
window.geometry("400x250")
menu_bar = tkinter.Menu(window)
file_menu = tkinter.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="About", command=open_about)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=window.destroy)
menu_bar.add_cascade(label="File", menu=file_menu)
window.config(menu=menu_bar)
window.mainloop()
