import tkinter

window = tkinter.Tk()
window.title("Combined Pack Demo")
window.geometry("600x400")

# Create labels
label1 = tkinter.Label(
    window,
    text="Label1",
    bg="yellow",
    fg="black"
)
label1.pack(side=tkinter.LEFT,
            fill=tkinter.BOTH,
            padx=10,
            pady=10,
            ipadx=20)

label2 = tkinter.Label(
    window,
    text="Label2",
    bg="green"
)
label2.pack(side=tkinter.TOP, 
            anchor=tkinter.E,
            ipadx=20,
            ipady=10)

label3 = tkinter.Label(
    window,
    text="Label3",
    bg="blue"
)
label3.pack(side=tkinter.BOTTOM,
            expand=True,
            ipadx=20,
            ipady=10)

window.mainloop()