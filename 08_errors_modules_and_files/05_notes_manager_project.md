# Mini Project: Notes Manager

## Project goal

Build a small command-line program that lets a user save notes in a text file and read the saved notes later.

This project combines:

- Variables and strings.
- Conditions and loops.
- Functions.
- File reading and writing.
- Basic exception handling.

## Requirements

Create a program that displays this menu:

```text
1. Add a note
2. View notes
3. Exit
```

The program must:

1. Keep showing the menu until the user chooses Exit.
2. Ask the user to enter a note when they choose option 1.
3. Add the note to a file named `notes.txt`.
4. Show all saved notes when they choose option 2.
5. Display a helpful message if the notes file does not exist yet.
6. Display a message when the user chooses option 3.
7. Display a clear message if the user enters an invalid menu option.

## Suggested structure

Before coding, plan the program using these functions:

- `add_note()`: asks for a note and appends it to the file.
- `view_notes()`: reads and displays the saved notes.
- `main()`: displays the menu and handles the user's choice.

You may use additional functions if they make the program easier to understand.

## File behaviour

Use append mode when adding a note. Do not use write mode for each new note because it would replace the previous notes.

Use a `with open(...)` statement for reading and writing.

## Test checklist

Run the program and check each case:

- [ ] The menu appears when the program starts.
- [ ] Adding a note creates `notes.txt` if it does not exist.
- [ ] Adding a second note keeps the first note.
- [ ] Viewing notes displays every saved note.
- [ ] Viewing notes before adding any note displays a helpful message.
- [ ] An invalid menu option displays a message and the menu appears again.
- [ ] Choosing Exit ends the program.

## Expected example session

The exact menu formatting may differ, but the behaviour should be similar:

```text
1. Add a note
2. View notes
3. Exit
Choose an option: 1
Enter your note: Practise Python functions

Note saved.

1. Add a note
2. View notes
3. Exit
Choose an option: 1
Enter your note: Learn file handling

Note saved.

1. Add a note
2. View notes
3. Exit
Choose an option: 2

Your notes:
Practise Python functions
Learn file handling

1. Add a note
2. View notes
3. Exit
Choose an option: 3
Goodbye!
```

## Optional extensions

After the basic version works:

1. Add an option to count the saved notes.
2. Add a date or time before each note.
3. Add an option to clear all notes, with a confirmation before replacing the file.
4. Move the note-related functions into a separate module named `note_tools.py` and import them into `main.py`.

## Completion standard

The project is complete when all required test cases pass and the learner can explain:

- Why append mode is used when adding a note.
- Why a missing file can happen when viewing notes for the first time.
- How the program handles that missing file.
- How the menu repeats until the user chooses Exit.
