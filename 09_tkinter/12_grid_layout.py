import tkinter
window = tkinter.Tk()
window.title("Grid Layout")
window.geometry("350x200")
tkinter.Label(window, text="Name:").grid(row=0, column=0, padx=10, pady=10, sticky="e")
tkinter.Entry(window).grid(row=0, column=1, padx=10, pady=10)
tkinter.Label(window, text="Email:").grid(row=1, column=0, padx=10, pady=10, sticky="e")
tkinter.Entry(window).grid(row=1, column=1, padx=10, pady=10)
window.mainloop()
