import tkinter

# Create the main application window
window = tkinter.Tk()
window.title("Label Example")
window.geometry("500x300")

# Create a Label widget inside the main window
label = tkinter.Label(window, text="Hello World")

# Place the Label inside the window
label.pack()

# Start the event loop
window.mainloop()
