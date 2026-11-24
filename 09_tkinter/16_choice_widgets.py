import tkinter
def show_choices():
    result_label.config(
        text=f"Language: {language_var.get()} | Updates: {updates_var.get()}"
    )
window = tkinter.Tk()
window.title("Choice Widgets")
window.geometry("400x300")
language_var = tkinter.StringVar(value="Python")
tkinter.Label(window, text="Choose a language:").pack(pady=5)
tkinter.Radiobutton(window, text="Python", variable=language_var, value="Python").pack()
tkinter.Radiobutton(window, text="Java", variable=language_var, value="Java").pack()
updates_var = tkinter.IntVar(value=0)
tkinter.Checkbutton(window, text="Send me updates", variable=updates_var).pack(pady=10)
tkinter.Button(window, text="Show Choices", command=show_choices).pack()
result_label = tkinter.Label(window, text="")
result_label.pack(pady=10)
window.mainloop()
