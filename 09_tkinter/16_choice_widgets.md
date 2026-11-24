# Lesson 16: Radio Buttons and Checkbuttons

## Goal

Lesson 16: Radio Buttons and Checkbuttons in a small runnable example.

## Why does this code exist?

Some forms ask the user to choose exactly one option. Other forms ask whether a feature should be enabled. RadioButton and Checkbutton widgets handle these different situations.

## The code

~~~python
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
~~~

## Understand the important parts

- RadioButtons that share the same variable belong to one choice group.
- Their different value options identify the selected choice.
- StringVar stores a string value for the language choice.
- IntVar stores an integer. Here the Checkbutton uses 1 when selected and 0 when not selected.
- Use RadioButtons for mutually exclusive choices and Checkbuttons for independent choices.

## Run it

~~~bash
python3 09_tkinter/16_choice_widgets.py
~~~

## Expected result

Python or Java can be selected, but not both. The updates Checkbutton can be switched on or off. Show Choices displays both current values.

## Small change task

Add a third language option and a second Checkbutton for a newsletter.

## Check your understanding

1. Why do the RadioButtons share one StringVar?
2. What values does the Checkbutton's IntVar hold here?
3. When should we use Checkbutton instead of RadioButton?

## Completion check

Continue when you can run the example, make the small change, and explain the new concept without reading the notes.
