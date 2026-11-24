import tkinter

window = tkinter.Tk()
window.title("Text Widget")
window.geometry("450x300")

instruction = tkinter.Label(window, text="Write a short note:")
instruction.pack(pady=5)

note_box = tkinter.Text(window, width=40, height=8)
note_box.pack(padx=10, pady=10)

window.mainloop()
