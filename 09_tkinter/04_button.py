import tkinter

window = tkinter.Tk()
window.title("Button Example")
window.geometry("400x250")

button = tkinter.Button(window, text="Click Me")
button.pack(pady=20)

window.mainloop()
