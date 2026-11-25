import tkinter

# Create the window
window = tkinter.Tk()
window.title("Pack Expand Demo")
window.geometry("500x300")

# Create 3 Labels
label1 = tkinter.Label(window, text="Label 1", bg="yellow")
label1.pack(side=tkinter.LEFT)
label2 = tkinter.Label(window, text="Label 2", bg="green")
label2.pack(side=tkinter.RIGHT)
label3 = tkinter.Label(window, text="Label 3", bg="red")
label3.pack(expand=True, fill=tkinter.BOTH)

window.mainloop()