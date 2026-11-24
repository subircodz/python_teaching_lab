import tkinter

def show_message():
    print("The button was clicked!")

window = tkinter.Tk()
window.title("Button Command")
window.geometry("400x250")

button = tkinter.Button(
    window,
    text="Click Me",
    command=show_message
)
button.pack(pady=20)

window.mainloop()
