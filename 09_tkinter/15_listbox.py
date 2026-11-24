import tkinter
def show_selection():
    selected = items_listbox.curselection()
    if selected:
        item = items_listbox.get(selected[0])
        result_label.config(text=f"Selected: {item}")
    else:
        result_label.config(text="No item selected")
window = tkinter.Tk()
window.title("Listbox Example")
window.geometry("350x300")
items_listbox = tkinter.Listbox(window, height=5)
items_listbox.pack(pady=10)
for item in ["Apple", "Banana", "Mango", "Orange"]:
    items_listbox.insert(tkinter.END, item)
tkinter.Button(window, text="Show Selection", command=show_selection).pack(pady=5)
result_label = tkinter.Label(window, text="Choose an item")
result_label.pack(pady=5)
window.mainloop()
