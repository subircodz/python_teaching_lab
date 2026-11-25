import tkinter

window = tkinter.Tk()
window.title("Pack Versions")
window.geometry("500x300")

button1 = tkinter.Button(window, text="Button1", bg="red")
button1.pack(expand=True)

button2 = tkinter.Button(window, text="Button2", bg="yellow")
button2.pack(ipadx=40)

button3 = tkinter.Button(window, text="Button3", bg="green")
button3.pack(expand=True, ipadx=20, fill=tkinter.X)

window.mainloop()