# Reading and Writing Files

## Learning goal

Learn how to save text in a file and read it later using Python.

## 1. Why use files?

Variables keep data while a program is running. When the program ends, those values are normally lost.

A file can store information so that it is available the next time the program runs.

Examples include:

- Saving a student's name and marks.
- Keeping a list of notes.
- Storing a simple activity log.
- Saving a program's settings.

## 2. Opening a file

Python uses the built-in `open()` function to open a file.

```python
file = open("notes.txt", "r")
```

The first argument is the file name. The second argument is the mode.

Common text file modes:

| Mode | Meaning |
|---|---|
| `"r"` | Read an existing file |
| `"w"` | Write to a file, replacing existing contents |
| `"a"` | Add content at the end of a file |

If a file does not exist, opening it in read mode normally raises `FileNotFoundError`. Write and append modes create the file if it does not exist.

## 3. Reading a file

Suppose `notes.txt` contains:

```text
Learn Python
Practise every day
Build small projects
```

Read the complete content:

```python
file = open("notes.txt", "r", encoding="utf-8")
content = file.read()
print(content)
file.close()
```

The `read()` method returns the file content as a string.

## 4. Use with to manage a file

A better way to open a file is with a `with` statement:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
```

When the indented block finishes, Python closes the file automatically. This also happens if an exception occurs inside the block.

For normal file work, prefer this pattern instead of remembering to call `close()` yourself.

## 5. Writing to a file

```python
with open("message.txt", "w", encoding="utf-8") as file:
    file.write("Hello from Python!")
```

This creates `message.txt` if it does not exist. If it already exists, its old content is replaced.

Important: mode `"w"` can erase existing content. Use it only when replacing the file is intended.

## 6. Adding content to a file

Use append mode to add content at the end:

```python
with open("message.txt", "a", encoding="utf-8") as file:
    file.write("\nKeep practising!")
```

This keeps the old content and adds the new text.

## 7. Reading lines

The `readlines()` method returns a list containing the lines in a file.

```python
with open("students.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

print(lines)
```

Each line usually includes its newline character, such as `"Mina\n"`.

You can also loop through a file one line at a time:

```python
with open("students.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

The `strip()` method removes spaces and newline characters from the beginning and end of the string.

## 8. Where is the file saved?

When you use a relative file name such as `"notes.txt"`, Python looks in or writes to the program's current working directory.

The current working directory is not always the same as the folder containing the Python file. This can depend on how the program is started or configured in an editor.

For beginner exercises, run the program from the folder where you want the text file to be created. If a file cannot be found, check the working directory and the file name.

## 9. Handling a missing file

```python
try:
    with open("notes.txt", "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("The notes file does not exist yet.")
```

The program now gives a useful message if the file is missing.

## Exercises

### Exercise 1: Create a file

Write a program that creates a file named `student.txt` and writes this line:

```text
My name is Mina.
```

Expected result: after the program runs, `student.txt` exists and contains exactly that sentence.

### Exercise 2: Read a file

Read `student.txt` and print its content.

Expected output:

```text
My name is Mina.
```

### Exercise 3: Append a line

Add this sentence to the end of `student.txt` without deleting the first sentence:

```text
I am learning Python.
```

Expected file content:

```text
My name is Mina.
I am learning Python.
```

### Exercise 4: Count lines

Create a text file named `tasks.txt` with three separate task lines. Write a program that reads the file and prints how many lines it contains.

Expected output for a file with three lines:

```text
Number of tasks: 3
```

### Exercise 5: Handle a missing file

Try to read a file named `missing.txt`. If it does not exist, display:

```text
File not found.
```

Use `try` and `except FileNotFoundError`.

## Teaching notes

- Explain that a file is stored data, while a variable normally exists only while the program is running.
- Demonstrate the difference between `"w"` and `"a"`. This is an important safety point because write mode replaces existing content.
- Use `encoding="utf-8"` in text examples.
- Keep the file name simple and tell learners which folder to run the program from.
- Use `with open(...)` as the standard pattern.
