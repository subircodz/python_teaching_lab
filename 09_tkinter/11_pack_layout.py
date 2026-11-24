import tkinter

window = tkinter.Tk()
window.title("Pack Layout")
window.geometry("450x300")

top_label = tkinter.Label(window, text="Top area", bg="lightblue")
top_label.pack(fill="x")

left_button = tkinter.Button(window, text="Left")
left_button.pack(side="left", padx=10, pady=10)

right_button = tkinter.Button(window, text="Right")
right_button.pack(side="right", padx=10, pady=10)

bottom_label = tkinter.Label(window, text="Bottom area", bg="lightgreen")
bottom_label.pack(side="bottom", fill="x")

window.mainloop()
