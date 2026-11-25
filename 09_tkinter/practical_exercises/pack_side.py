import tkinter

window = tkinter.Tk()
window.title("Pack Side Demo")
window.geometry("500x300")

label1 = tkinter.Label(window, text="I am Label 1", bg="yellow")
label1.pack(side=tkinter.LEFT, fill=tkinter.Y)
label2 = tkinter.Label(window, text="I am Label 2")
label2.pack(side=tkinter.RIGHT)
label3 = tkinter.Label(window, text="I am Label 3")
label3.pack(side=tkinter.BOTTOM)

window.mainloop()