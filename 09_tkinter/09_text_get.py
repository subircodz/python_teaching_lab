import tkinter

def count_characters():
    note = note_box.get("1.0", "end-1c")
    result_label.config(text=f"Characters: {len(note)}")

window = tkinter.Tk()
window.title("Read Text")
window.geometry("450x350")

note_box = tkinter.Text(window, width=40, height=8)
note_box.pack(padx=10, pady=10)

count_button = tkinter.Button(
    window,
    text="Count Characters",
    command=count_characters
)
count_button.pack()

result_label = tkinter.Label(window, text="")
result_label.pack(pady=5)

window.mainloop()
