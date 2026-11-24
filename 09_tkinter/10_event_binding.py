import tkinter

def handle_enter_key(event):
    result_label.config(text="You pressed Enter!")

window = tkinter.Tk()
window.title("Keyboard Event")
window.geometry("400x250")

instruction = tkinter.Label(
    window,
    text="Click the window and press Enter"
)
instruction.pack(pady=15)

result_label = tkinter.Label(window, text="")
result_label.pack(pady=10)

window.bind("<Return>", handle_enter_key)

window.mainloop()
