# Tkinter Fundamentals

This directory contains small, separate lessons. Each Python file demonstrates one main idea. Its matching Markdown file explains why the code exists, how it works, how to run it, and what result to expect.

## Learning sequence

### Foundations
1. [Your first Tkinter window](01_first_window.md)
2. [Displaying text with a Label](02_label.md)
3. [Changing a Label's text colour](03_label_text_color.md)
4. [Creating a Button](04_button.md)
5. [Making a Button perform an action](05_button_command.md)
6. [Creating an Entry widget](06_entry.md)
7. [Reading input and displaying output](07_read_entry.md)
8. [Working with the Text widget](08_text_widget.md)
9. [Reading text from a Text widget](09_text_get.md)
10. [Handling a keyboard event with bind()](10_event_binding.md)

### Layout and organization
11. [Arranging widgets with pack()](11_pack_layout.md)
12. [Arranging widgets with grid()](12_grid_layout.md)
13. [Positioning widgets with place()](13_place_layout.md)
14. [Grouping widgets with Frame](14_frames.md)

### Common widgets and application features
15. [Working with a Listbox](15_listbox.md)
16. [Radio Buttons and Checkbuttons](16_choice_widgets.md)
17. [Pop-up dialog boxes](17_messagebox.md)
18. [Drawing with Canvas](18_canvas.md)
19. [Creating a Menu](19_menus.md)
20. [Themed widgets with ttk](20_ttk_widgets.md)

### Putting concepts together
21. [Mini project: Student Details Form](21_student_form.md)

## How to study
- Read one lesson at a time.
- Run its matching Python file.
- Change one small thing and run it again.
- Answer the check questions without looking at the explanation.
- Do not move on until you can explain the current concept in your own words.

## Run an example
~~~bash
python3 09_tkinter/01_first_window.py
~~~

## Environment
On Debian-based Linux systems, install Tkinter if it is missing with `sudo apt install python3-tk`. Test it with `python3 -m tkinter`.

## Important concepts
- **Widget:** A visual element such as a Label, Button, or Entry.
- **Parent:** The window or Frame that contains a widget.
- **Layout manager:** The system that places widgets inside their parent.
- **Callback:** A function Tkinter runs in response to an action.
- **Event:** Something that happens, such as a click or key press.
- **Event loop:** The process that keeps the application active and processes events.

Use one geometry manager per parent container. Do not mix `pack()` and `grid()` for widgets that share the same parent. These examples are teaching demonstrations, not production-ready applications.
