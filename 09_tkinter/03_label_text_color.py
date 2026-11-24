import tkinter

# Create the main application window
window = tkinter.Tk()
window.title("Label Text Colour")
window.geometry("500x300")

# Create a Label with red text
label = tkinter.Label(window, text="Hello World", fg="red")

# Display the Label inside the window
label.pack()

# Start the event loop
window.mainloop()
