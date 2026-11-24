import tkinter


def key_pressed(event):
    print("Enter key pressed!")
    print("Key Symbol: ", event.keysym)

window = tkinter.Tk()
window.title("Keyboard Event")
window.geometry("500x300")

window.bind("<Return>", key_pressed)

window.mainloop()