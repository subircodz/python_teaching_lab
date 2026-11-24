import tkinter

def show_name():
    name = name_entry.get()
    result_label.config(text=f"Hello, {name}!")

window = tkinter.Tk()
window.title("Read User Input")
window.geometry("400x250")

prompt_label = tkinter.Label(window, text="Enter your name:")
prompt_label.pack(pady=5)

name_entry = tkinter.Entry(window)
name_entry.pack(pady=5)

show_button = tkinter.Button(
    window,
    text="Show Greeting",
    command=show_name
)
show_button.pack(pady=10)

result_label = tkinter.Label(window, text="")
result_label.pack(pady=5)

window.mainloop()
