import tkinter


def show_feedback():
    feedback = text_box.get("1.0", "end-1c")
    print(feedback)

window = tkinter.Tk()
window.title("Display Text")
window.geometry("500x400")

label = tkinter.Label(window, text="Enter your feedback")
label.pack(pady=20)

text_box = tkinter.Text(window, height=5, width=40)
text_box.pack(pady=5)

button = tkinter.Button(window, text="Show Feedback", command=show_feedback)
button.pack(pady=5)

window.mainloop()