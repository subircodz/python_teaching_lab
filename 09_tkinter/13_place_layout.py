import tkinter
window = tkinter.Tk()
window.title("Place Layout")
window.geometry("400x250")
tkinter.Label(window, text="Welcome", font=("Arial", 16)).place(x=140, y=30)
tkinter.Label(window, text="Name:").place(x=60, y=100)
tkinter.Entry(window).place(x=120, y=100)
tkinter.Button(window, text="Submit").place(x=160, y=160)
window.mainloop()
