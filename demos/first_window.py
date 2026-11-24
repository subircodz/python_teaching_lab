
import tkinter

# Create the main window
window = tkinter.Tk()

# Set the window title
window.title("My First GUI Application")

# Set the window dimensions
window.geometry("500x500")

# Create a label
# label is a widget
label = tkinter.Label(window, text="I am learning Python GUI", fg="green", bg="white")

# Display the label
label.pack()


# Keep the application running
window.mainloop()
