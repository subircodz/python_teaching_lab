import tkinter

window = tkinter.Tk()
window.title("Anchor Demo")
window.geometry("500x300")

label = tkinter.Label(
    window,
    text="I am a Label",
    bg="yellow"
)

label.pack(side=tkinter.TOP, expand=True, anchor=tkinter.W, fill=tkinter.NONE)

window.mainloop()