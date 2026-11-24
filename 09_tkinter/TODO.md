# Tkinter Learning TODO

Last updated: 2026-11-24

Repository: `python_teaching_lab/09_tkinter`

This file is the progress tracker for the Tkinter lessons. The lesson order follows `README.md`. Update the checkboxes as lessons are completed.

## Learning rules

- Follow the lesson sequence in `README.md`.
- Learn one concept at a time. Do not skip ahead.
- For each lesson: understand the purpose, study the concept, write and run the matching Python file, make a small change, and answer the understanding checks.
- Keep code and explanation artifacts separate.
- Do not mark a lesson complete until the learner can explain the main idea and complete the practical task.
- Use simple explanations and small focused exercises. Do not introduce unrelated advanced topics.

## Progress summary

**Completed: Lessons 01–05**

**Next lesson: Lesson 06 - Creating an Entry widget**

### Completed lessons

- [x] **01 - Your first Tkinter window**
  - Covered `import tkinter`, `tkinter.Tk()`, the window variable, `title()`, `geometry()`, and `mainloop()`.
  - Understood that `mainloop()` keeps the GUI event loop running and processes events such as clicks and keyboard input.

- [x] **02 - Displaying text with a Label**
  - Created a Label with `tkinter.Label(window, text="...")`.
  - Understood the parent argument and the difference between creating a widget and arranging it with `pack()`.

- [x] **03 - Changing a Label's text colour**
  - Covered `fg` for foreground/text colour and `bg` for background colour.

- [x] **04 - Creating a Button**
  - Created a Button with `tkinter.Button(window, text="...")`.
  - Used `pack()` to arrange it inside the parent window.

- [x] **05 - Making a Button perform an action**
  - Defined a Python callback function and connected it using `command=function_name`.
  - Understood the difference between passing a function reference (`say_hello`) and calling the function immediately (`say_hello()`).
  - Confirmed that `print()` writes to the terminal, not inside the GUI.
  - Practised creating a Label inside a callback to display a message in the window.
  - Code review caught and corrected the missing `text=` keyword in the Label constructor.
  - **Practical follow-up:** Run the corrected `05_button_command_gui.py` locally and confirm the GUI Label appears when the button is clicked. The earlier terminal callback was run successfully.

## Remaining lesson checklist

### Foundations

- [ ] **06 - Creating an Entry widget**
- [ ] **07 - Reading input and displaying output**
- [ ] **08 - Working with the Text widget**
- [ ] **09 - Reading text from a Text widget**
- [ ] **10 - Handling a keyboard event with bind()**

### Layout and organization

- [ ] **11 - Arranging widgets with pack()**
- [ ] **12 - Arranging widgets with grid()**
- [ ] **13 - Positioning widgets with place()**
- [ ] **14 - Grouping widgets with Frame**

### Common widgets and features

- [ ] **15 - Listbox**
- [ ] **16 - Radio Buttons and Checkbuttons**
- [ ] **17 - Pop-up dialog boxes**
- [ ] **18 - Canvas**
- [ ] **19 - Menu**
- [ ] **20 - Themed widgets with ttk**

### Integration

- [ ] **21 - Mini project: Student Details Form**

## Resume point

Start with **Lesson 06: Creating an Entry widget**.

Do not reteach Lessons 01–05 unless a later exercise reveals a specific gap. Begin Lesson 06 with the purpose of an Entry widget, then create and display one. Continue with the repository lesson artifact and its small practice task.

## Notes for future progress updates

When a lesson is completed:
1. Tick its checkbox in the relevant section.
2. Add a short note about the concepts actually covered.
3. Record any practical task that still needs local verification under the completed lesson.
4. Update the **Next lesson** and **Resume point** sections.
