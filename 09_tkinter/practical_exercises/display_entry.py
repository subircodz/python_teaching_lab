import tkinter

def show_name():
    name = name_entry.get()
    result_label.config(text=name)
    result_label.pack()

window = tkinter.Tk()
window.title("Read Text")
window.geometry("500x500")

label = tkinter.Label(window, text="Enter your name:")
label.pack(pady=20)

name_entry = tkinter.Entry(window)
name_entry.pack(padx=20, pady=20)

button = tkinter.Button(
    window, 
    text="Show Name", 
    command=show_name
    )
button.pack(pady=20)

result_label = tkinter.Label(window, text="")

window.mainloop()