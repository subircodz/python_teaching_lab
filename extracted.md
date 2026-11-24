# Extracted Curriculum Reference

This file preserves the curriculum information and instructional content collected so far for Tkinter and Python Level 2. It is a working reference for creating the teaching materials in this repository.

## How to read this document

The information is grouped by confidence level:

- **Verified lesson title:** The lesson title was captured from the curriculum list. This does not mean the full lesson content was inspected.
- **Lesson-plan summary:** The main topics and examples were extracted from the available lesson plan.
- **Partial slide inspection:** Only some slides or visible parts of the presentation were inspected.
- **Not yet inspected:** Only the lesson title is known.

Do not treat a lesson title as proof that its detailed content has been extracted. Any new examples created for teaching should be written as original examples and tested independently.

---

# Part A: Tkinter and GUI curriculum

## A1. Level 1 GUI lesson titles

The following lesson titles were captured for the GUI section of Python Level 1.

| Lesson | Title | Main area | Inspection status |
|---:|---|---|---|
| 25 | Creating and using buttons in tkinter | Button widget | Title captured |
| 26 | Working with Labels in tkinter | Label widget | Title captured |
| 27 | Creating and managing Entry widgets | Entry widget | Title captured |
| 28 | Exploring Listbox in Tkinter | Listbox | Title captured |
| 29 | Creating and Configuring Canvas | Canvas | Title captured |
| 30 | Working with Radio Buttons in Tkinter | Radio buttons | Title captured |
| 31 | Working with Checkbuttons in Tkinter | Checkbuttons | Title captured |
| 32 | Creating and Managing Frames in Tkinter | Frames | Title captured |
| 33 | Introduction to GUI programming | GUI fundamentals | Title captured |
| 34 | Creating and Configuring Themed Tkinter Widgets | Themed widgets | 36-slide presentation opened; first 3 slides reviewed |
| 35 | Basic widgets | Basic widgets | Title captured |
| 36 | Basic widgets - 2 | Basic widgets | Title captured |
| 37 | Mini project - 5 | GUI project | Title captured |
| 38 | Advanced widgets | Advanced widgets | Title captured |
| 39 | Pop up dialog boxes | Dialog boxes | Title captured |
| 40 | Organisational widgets | Widget organization | Title captured |
| 41 | Handling user events using event driven programming | Events and callbacks | Title captured |
| 42 | Tkinter canvas | Canvas | Title captured |

### A2. GUI concepts identified from the Level 1 titles

The lesson titles indicate that learners should become familiar with:

- Tkinter windows and basic GUI structure.
- Labels for displaying text.
- Buttons for triggering actions.
- Entry widgets for accepting text input.
- Listbox for displaying and selecting items.
- Canvas for drawing shapes and other visual elements.
- Radio buttons for selecting one option from a group.
- Checkbuttons for independent on/off choices.
- Frames for grouping and organizing widgets.
- Themed Tkinter widgets.
- Basic and advanced widgets.
- Pop-up dialog boxes.
- Event-driven programming and handling user events.
- GUI mini projects.

The titles alone do not establish the exact order, code examples, or depth used in each original lesson.

### A3. Suggested teaching sequence for the Tkinter folder

This is a practical learning sequence based on the concepts identified. It is a teaching plan, not a claim that the original lessons followed this exact order.

1. GUI basics, Tkinter, and the main window.
2. The event loop and `mainloop()`.
3. Displaying text with `Label`.
4. Changing Label text and appearance.
5. Creating a `Button`.
6. Understanding the `command` option.
7. Creating an `Entry` widget.
8. Reading input with `get()`.
9. Updating a Label with user input.
10. Callback functions and event-driven programming.
11. Difference between passing a function and calling it immediately.
12. Using `bind()` to handle events.
13. Layout managers: `pack()`, `grid()`, and `place()`.
14. Organizing widgets with `Frame`.
15. Listbox and selection.
16. Radio buttons and Checkbuttons.
17. Text widget and multi-line text.
18. Message boxes and pop-up dialogs.
19. Menus and other organizational widgets.
20. Themed widgets and basic styling.
21. Canvas drawing and updating.
22. Basic input validation and error messages.
23. Combining widgets into small applications.
24. GUI projects that combine functions, classes, collections, and data structures.

### A4. Existing Tkinter learning structure

The current `09_tkinter/README.md` describes a small-step learning sequence:

1. Your first Tkinter window.
2. Displaying text with a Label.
3. Changing a Label's text colour.
4. Button widget.
5. Entry widget and user input.
6. Reading input and displaying output.
7. Callback functions and event-driven programming.
8. Layout managers: `pack()`, `grid()`, and `place()`.
9. Widget configuration and basic validation.
10. Small GUI applications.

Existing lesson files:

- `01_first_window.py` and `01_first_window.md`
- `02_label.py` and `02_label.md`
- `03_label_text_color.py` and `03_label_text_color.md`

The learning rule already established in the repository is important: the Python file is the runnable demonstration, while the matching Markdown file explains why the code exists, what the important lines do, how to run it, and what result to expect.

### A5. Tkinter concepts already discussed and taught

**Creating the main window**

- Import Tkinter.
- Create the main application window with `Tk()`.
- Set a window title.
- Start the GUI event loop with `mainloop()`.

**Understanding `mainloop()`**

- `mainloop()` keeps the window active and waits for user events.
- It allows the application to respond to actions such as clicks and key presses.
- Without the event loop, the program does not keep the GUI running normally.

**Displaying text with Label**

- A Label displays text or an image in a window.
- A Label is created with a parent window or frame.
- The `text` option controls the displayed text.
- The widget must be placed in the window using a geometry manager such as `pack()`, `grid()`, or `place()`.

**Changing Label text colour**

- Label appearance can be configured with options such as `fg` and `bg`.
- `fg` controls the foreground, usually the text colour.
- `bg` controls the background colour.

**Small-step teaching requirement**

Each new widget or behaviour should be introduced in its own small lesson. Avoid putting the entire GUI application into one file before the learner understands the individual pieces.

### A6. GUI topics found in Python Level 2

The following Level 2 lessons include Tkinter or GUI application work.

| Lesson | Title | GUI content identified | Inspection status |
|---:|---|---|---|
| 02 | Revision of Tkinter | GUI revision and introduction | Partial slide inspection |
| 03 | Build GUI Application | `pack()`, `grid()`, and `place()` | Partial inspection; source boundary uncertain |
| 09 | Mini project-1 | Magical Sorting Game using Tkinter | Lesson-plan summary |
| 21 | Problem solving session-3 | Toy factory GUI and simple browser GUI | Lesson-plan summary |
| 22 | Mini Project-3 | Messaging app GUI | Lesson-plan summary |
| 23 | Assessment-2 | Ticket booking GUI and family tree Canvas | Lesson-plan summary |
| 24 | Major Project | Meal Planner GUI | Lesson-plan summary |

#### Lesson 02: Revision of Tkinter

- A 39-slide presentation was opened.
- Visible sections included a warm-up activity, homework discussion, recall test, concept test, in-class challenge, home task, and an introduction to Graphical User Interface (GUI).
- Tkinter was described as Python's standard GUI package and an object-oriented interface to the Tk GUI toolkit.
- Tk was described as cross-platform.
- Detailed code examples and explanations were not fully extracted because many slide elements were image-based.

#### Lesson 03: Build GUI Application

- The available extraction identified the geometry managers `pack()`, `grid()`, and `place()`.
- A section introducing `grid()` linked to a coding exercise.
- The viewer returned the same presentation URL as Lesson 02. The exact source mapping and lesson boundary need verification.
- Do not assume the complete lesson content is known.

#### Lesson 09: Mini Project 1 - Magical Sorting Game

**GUI concepts**

- Create a Tkinter window.
- Use Label, Entry, Button, and Canvas.
- Read values entered through the GUI.
- Display sorted results.
- Use a message box to show an input error when conversion fails.

**Python concepts combined with the GUI**

- Bubble sort, insertion sort, merge sort, and quick sort.
- Select a sorting algorithm based on the number of items.
- Use recursion to draw a visual pattern on a Tkinter Canvas.
- Generate random data and colours.

**Project outline**

A sorting game accepts numbers from the user and sorts them. The lesson also includes a recursive pattern made from coloured rectangles on a Canvas.

#### Lesson 21: Problem Solving Session 3

**Toy factory application**

- A `ToyFactory` and `ToyFactoryApp` example.
- Threading and queues for production and packaging.
- A Tkinter Listbox to display work or production status.

**Simple browser application**

- A GUI browser with back and forward navigation.
- Browser history managed using stacks.

Other problem-solving topics in the lesson include deque and sets for a call centre, linked lists for playlists and maps, and combining OOP with data structures.

#### Lesson 22: Mini Project 3 - Messaging App

- Tkinter Label, Entry, Button, and Text widgets.
- Grid layout.
- `defaultdict` and `deque` for managing message queues.
- A messaging app with message input, send and receive handling, and separate sent and received displays.
- The lesson also includes a recursive binary tree drawing using turtle and character sorting by ASCII value.

#### Lesson 23: Assessment 2

**Ticket booking GUI**

- Label, Entry, Button, status display, and messagebox.
- Queue-based capacity management.
- Input validation.
- A ticket booking example with a capacity of 50.

**Family tree drawing**

- Tkinter Canvas.
- Draw names and relationships using text and lines.
- Organize GUI positions using dictionaries.

The lesson also includes random number generation and recursive binary search for a guessing game.

#### Lesson 24: Major Project - Meal Planner App

**GUI widgets**

- Label, Entry, Button, Text, and messagebox.

**Application behaviour**

- Add a meal using an Entry widget.
- Add a Plan Meal button.
- Add a Get Recommendation button.
- Display planned meals in a Text widget.
- Store meal information in a binary tree.
- Retrieve meal choices recursively.
- Recommend a random meal using `random.choice()`.
- Show feedback using message boxes.

Other topics in the lesson include checking balanced parentheses using a stack, counting unique values in a linked list, and drawing a binary tree using turtle.

### A7. Tkinter preparation checklist

The combined GUI curriculum requires practical understanding of more than widget names.

- Create the main window and explain the event loop.
- Create, configure, and arrange widgets.
- Read values from Entry and selection widgets.
- Update Label and Text widgets.
- Handle Button commands and user events.
- Explain callback functions and event-driven programming.
- Use `pack()`, `grid()`, and `place()` correctly.
- Group widgets with Frames.
- Use Listbox, Radiobutton, Checkbutton, Menu, and dialog widgets.
- Draw and update shapes, lines, and text on Canvas.
- Validate input and display useful error messages.
- Combine GUI code with functions, classes, collections, and data structures.
- Build complete small applications and explain their flow.

---

# Part B: Python Level 2 curriculum

## B1. Full lesson index

The Level 2 curriculum contains 48 lessons. The original lesson order is preserved below.

| Lesson | Lesson title | Main area | Current extraction status |
|---:|---|---|---|
| 01 | Revision of Functions and OOPs | Python revision | Lesson-plan notes available |
| 02 | Revision of Tkinter | GUI | Partial inspection |
| 03 | Build GUI Application | GUI | Partial inspection; source boundary uncertain |
| 04 | Recursion | Algorithms | Lesson-plan notes available |
| 05 | Searching Algorithms | Algorithms | Lesson-plan notes available |
| 06 | Sorting Algorithms | Algorithms | Lesson-plan notes available |
| 07 | More on Sorting Algorithms | Algorithms | Lesson-plan notes available |
| 08 | Problem solving session-1 | Problem solving | Lesson-plan notes available |
| 09 | Mini project-1 | GUI and project | Lesson-plan notes available |
| 10 | Assessment-1 | Assessment | Lesson-plan notes available |
| 11 | Data structure-Stacks | Data structures | Lesson-plan notes available |
| 12 | Data structure-Queues | Data structures | Lesson-plan notes available |
| 13 | Data structure-Linked List | Data structures | Lesson-plan notes available |
| 14 | Data structure- More on Linked List | Data structures | Lesson-plan notes available |
| 15 | Problem solving session-2 | Problem solving | Lesson-plan notes available |
| 16 | Mini project-2 | Project | Lesson-plan notes available |
| 17 | Divide and Conqure | Algorithms | Lesson-plan notes available |
| 18 | More on Divide and Conqure | Algorithms | Lesson-plan notes available |
| 19 | Binary Trees | Data structures | Lesson-plan notes available |
| 20 | More on Binary Trees | Data structures | Lesson-plan notes available |
| 21 | Problem solving session-3 | GUI and problem solving | Lesson-plan notes available |
| 22 | Mini Project-3 | GUI and project | Lesson-plan notes available |
| 23 | Assessment-2 | GUI and assessment | Lesson-plan notes available |
| 24 | Major Project | GUI and project | Lesson-plan notes available |
| 25 | Basics of Statistics | Statistics | Partial slide inspection |
| 26 | Probability and Dealing with Data | Statistics | Title captured; slides not inspected |
| 27 | Accessing and Modifying Data in series | Data analysis | Title captured; slides not inspected |
| 28 | Accessing and Modifying Data in Dataframe | Data analysis | Title captured; slides not inspected |
| 29 | Adding and removing rows and columns | Data analysis | Title captured; slides not inspected |
| 30 | Dealing with Missing Data | Data analysis | Title captured; slides not inspected |
| 31 | Combining Data frames | Data analysis | Title captured; slides not inspected |
| 32 | Special In -built Functions | Data analysis | Title captured; slides not inspected |
| 33 | Custom Functions | Data analysis | Title captured; slides not inspected |
| 34 | Grouping Data | Data analysis | Title captured; slides not inspected |
| 35 | Mini- Project-4 | Project | Title captured; slides not inspected |
| 36 | Assessment-3 | Assessment | Title captured; slides not inspected |
| 37 | Introduction to Seaborn and Univariate plots | Data visualization | Title captured; slides not inspected |
| 38 | More on Univariate plots of Numerical Data | Data visualization | Title captured; slides not inspected |
| 39 | Bivariate plots of Numerical Data | Data visualization | Title captured; slides not inspected |
| 40 | More on Bivariate plots of Numerical Data | Data visualization | Title captured; slides not inspected |
| 41 | Plots for Categorical Data | Data visualization | Title captured; slides not inspected |
| 42 | More on Plots for Categorical Data | Data visualization | Title captured; slides not inspected |
| 43 | Exploring more on Plots for Categorical Data | Data visualization | Title captured; slides not inspected |
| 44 | Problem solving session-4 | Problem solving | Title captured; slides not inspected |
| 45 | Mini Project-5 | Project | Title captured; slides not inspected |
| 46 | Assessment-4 | Assessment | Title captured; slides not inspected |
| 47 | Final Project | Project | Title captured; slides not inspected |
| 48 | Enhancing Final Project | Project | Title captured; slides not inspected |

## B2. Lesson-plan summaries: Lessons 01-12

### Lesson 01: Revision of Functions and OOPs

- Review functions and object-oriented programming.
- The lesson includes classes and objects, attributes, methods, and working with objects.
- The available notes mention a gadget/product example with methods such as `describe()` and `drink_milk()`.
- Recursion is also referenced as a revision concept.
- The original lesson includes practice tasks involving a gadget inventory and a task organiser.

### Lesson 02: Revision of Tkinter

See Part A, section A6. The presentation was only partially inspected.

### Lesson 03: Build GUI Application

See Part A, section A6. The geometry managers `pack()`, `grid()`, and `place()` were identified, but the source boundary with Lesson 02 remains uncertain.

### Lesson 04: Recursion

**Main concepts**

- A recursive function calls itself.
- Base case and recursive case.
- Call stack and stack memory.
- Benefits and risks of recursion.
- Direct recursion, including tail, head, tree, and nested forms.
- Indirect or mutual recursion.

**Examples identified**

- Recursive factorial and its call stack.
- Mutual recursion using two functions.
- Tower of Hanoi.
- Fibonacci sequence.
- A chocolate exchange problem using recursive calls.

**Practice identified**

- Create a recursive factorial function.
- Print the moves for Tower of Hanoi.
- Generate Fibonacci terms.
- Solve a recursive exchange problem.

### Lesson 05: Searching Algorithms

**Main concepts**

- What an algorithm is.
- Linear search checks items one by one, works on unsorted data, and has O(n) time complexity.
- Binary search repeatedly halves a sorted search range and has O(log n) time complexity.
- Binary search requires sorted input.

**Examples identified**

- Linear search using `enumerate()`.
- Iterative binary search using low, high, and middle indexes.
- Find and remove a matching item.
- Search a sorted topic list.
- Find a student's roll number by name.
- Compare the number of operations in linear and binary search.

### Lesson 06: Sorting Algorithms

**Main concepts**

- Sorting and why it is useful.
- Bubble sort compares adjacent values and swaps them when needed.
- Selection sort selects the smallest remaining value for the next position.
- Quick sort partitions values around a pivot and sorts the partitions recursively.

**Complexity points in the lesson**

- Bubble sort and selection sort: O(n squared) time.
- Quick sort: average O(n log n), worst case O(n squared).

**Examples identified**

- Bubble sort on a list of numbers.
- Selection sort with iteration output.
- Quick sort using a pivot and list comprehensions.
- Compare bubble sort and selection sort operation counts.

### Lesson 07: More on Sorting Algorithms

**Main concepts**

- Insertion sort grows a sorted portion by inserting each new value in its correct position.
- Merge sort divides data into smaller parts, sorts them, and merges them.
- Insertion sort is suitable for small or nearly sorted data.
- Merge sort has O(n log n) time complexity and uses extra memory.

**Examples identified**

- Insertion sort using the list `[85, 12, 59, 45, 72, 51]`.
- Merge sort using a list containing repeated values.
- Sort contact tuples alphabetically.
- Modify insertion sort to sort in descending order.

### Lesson 08: Problem Solving Session 1

**Main concepts and examples**

- Generate permutations recursively.
- Implement bubble sort recursively.
- Sort tuples by a selected value using quick sort.
- Build a number guessing game with higher/lower hints.
- Print a pattern recursively.
- Calculate the sum of digits recursively.

**Specific examples identified**

- Generate permutations of the letters in OLIVIA.
- Sort name and age tuples.
- Print an upside-down pyramid recursively.
- Find the sum of digits of a non-negative integer.

### Lesson 09: Mini Project 1 - Magical Sorting Game

See Part A, section A6. This project combines sorting algorithms, recursion, Tkinter widgets, Canvas drawing, random data, and input error handling.

### Lesson 10: Assessment 1

**Main concepts**

- Split a list into two random groups.
- Use Python's `random` module.
- Use list slicing.
- Sort student records by name or marks using bubble sort or selection sort.
- Use recursion in a custom shuffle approach.

**Assessment task**

- Take player names, shuffle them, and print Team A and Team B.

### Lesson 11: Data Structures - Stacks

**Main concepts**

- Stack follows LIFO: Last In, First Out.
- Push adds an item to the top.
- Pop removes the top item.
- Peek views the top item without removing it.
- Stacks are useful for reversing, backtracking, and history tracking.
- A stack does not support efficient random access.

**Operations identified**

- push, pop, peek, count, change, display, isEmpty, and isFull.

**Examples identified**

- A stack of plates.
- A Stack class with add, remove, and peek methods.
- Stock span calculation using a stack of indexes.
- Reverse a stack using helper stacks.

### Lesson 12: Data Structures - Queues

**Main concepts**

- Queue follows FIFO: First In, First Out.
- Enqueue adds an item at the rear.
- Dequeue removes an item from the front.
- Peek views the front item.
- Check whether a queue is empty or full.
- Implement queues with a list, `collections.deque`, or `queue.Queue`.

**Examples identified**

- A list-based Queue class.
- A queue using list append and pop at index zero.
- A queue using `deque.append()` and `deque.popleft()`.
- A thread-safe queue using `queue.Queue`.
- Assignment queue and classroom monitor examples.
- Carousel simulation.
- Reverse a queue using a stack.

## B3. Lesson-plan summaries: Lessons 13-24

### Lesson 13: Data Structures - Linked Lists

- A linked list is made of nodes.
- Each node stores data and a reference to the next node.
- Understand head and tail.
- Traverse a linked list.
- Insert and delete nodes at the beginning, middle, and end.
- Examples include Node and LinkedList classes, train passenger management, a treasure hunt, a toys tracker, and fruit basket search.

### Lesson 14: More on Linked Lists

- Singly linked lists.
- Doubly linked lists.
- Circular singly and doubly linked lists.
- Forward and backward traversal.
- Append, prepend, search, delete, reverse, sort, and indexed insertion/removal.
- Examples include DoublyLinkedList, CircularLinkedList, a train route, and a to-do list built using nodes.

### Lesson 15: Problem Solving Session 2

- Queue operations and capacity limits.
- Stack operations.
- Browser history using back and forward stacks.
- Doubly linked list navigation.
- Implement a stack using two queues.
- Count occurrences in a linked list.
- Examples include an ice cream queue, browser simulator, treasure hunt navigation, and StackUsingQueues.

### Lesson 16: Mini Project 2

Combine queues, stacks, and linked lists in a simulation. Model real-world objects with classes and use data structures to track different stages.

Projects identified:

- Playground simulation: queue for waiting, stack for the slide, linked list for completed slides.
- Magical Zoo: linked list of creatures, queue for the parade, stack for wizard actions.
- Whimsical Garden: doubly linked list for locations, queue and stack for gate interactions.

### Lesson 17: Divide and Conquer

- Divide a problem into smaller parts.
- Solve the smaller parts.
- Combine the results.
- Apply the approach to merge sort, quick sort, and binary search.
- Examples include iterative and recursive binary search, a creature library search, a binary search game, a sorted dictionary, and a sorted plant list.

### Lesson 18: More on Divide and Conquer

- Merge sort and merging sorted lists.
- Quick sort and partitioning around a pivot.
- Pivot selection strategies.
- Apply divide and conquer to different sorting tasks.
- Examples include functional and in-place quick sort, sorting animals by size, test scores, book titles, and heights.

### Lesson 19: Binary Trees

- Tree terminology: root, parent, child, sibling, leaf, and subtree.
- Tree level and height.
- Binary, ternary, and N-ary trees.
- Complete, perfect, balanced, and degenerate trees.
- Calculate tree height recursively.
- Examples include recipe folders, store categories, hobby categories, and recursive tree height calculation.

### Lesson 20: More on Binary Trees

- Binary Search Tree (BST).
- Insert, search, and delete nodes.
- Delete leaf nodes, nodes with one child, and nodes with two children.
- Pre-order traversal.
- Use trees for lookup and organizing data.
- Examples include a BST class, bookstore categories, a data organization tree, and a dictionary of words and meanings.

### Lesson 21: Problem Solving Session 3

- Queues and threading with a producer/consumer example.
- Sets and deque for managing a call centre.
- Linked lists for playlists and maps.
- Stacks for backpacks and browser history.
- Combine OOP with data structures.
- Tkinter GUI examples include a toy factory with a Listbox and a simple browser with back/forward navigation.

### Lesson 22: Mini Project 3

- Tkinter Label, Entry, Button, Text, and grid layout.
- Use `defaultdict` and `deque` to manage message queues.
- Draw a recursive binary tree with turtle.
- Sort characters by ASCII value.
- Main project: messaging app GUI with message input, send/receive handling, and separate sent and received displays.

### Lesson 23: Assessment 2

- Tkinter Label, Entry, Button, Canvas, and messagebox.
- Queue-based capacity management.
- Input validation.
- Random number generation and recursive binary search.
- Draw family relationships using Canvas lines and text.
- Organize GUI positions with dictionaries.
- Main assessment: ticket booking GUI with a capacity of 50, validation, status display, and messagebox alerts.

### Lesson 24: Major Project

**Meal Planner App**

- Tkinter Label, Entry, Button, Text, and messagebox.
- Add a meal using an Entry widget.
- Add a Plan Meal button.
- Add a Get Recommendation button.
- Display planned meals in a Text widget.
- Store meals in a binary tree.
- Retrieve meal choices recursively.
- Recommend a random meal using `random.choice()`.
- Show feedback using message boxes.

Other lesson topics include a stack-based balanced-parentheses checker, counting unique values in a linked list, and drawing a binary tree using turtle.

## B4. Lesson 25: Basics of Statistics - partial slide extraction

**Important status:** The presentation contains 50 slides. Only slides 2-10 were inspected in the available extraction. The lesson is not fully extracted.

### Slide 2: Brain activation exercise

- Activity called "Let Us Play Logic Balls".
- A logic puzzle involving coloured balls in tubes containing numbers.
- Used as a cognitive warm-up.

### Slides 3-7

- Slide 3 was a homework discussion placeholder.
- Slide 4 showed a lesson structure map with Introduction, Recall Test, Concept Test, and In Class Challenge.
- Slide 5 was a recall test placeholder.
- Slide 6 was a celebration slide.
- Slide 7 repeated the lesson overview sections.
- No substantive statistical teaching content was extracted from these slides.

### Slide 8: Basic statistics concepts

The slide introduced these concepts:

- **Mean:** Average of a set of numbers.
- **Median:** Middle value when values are ordered.
- **Mode:** Most frequent value.
- **Probability:** Likelihood of an event.
- **Variance:** A measure of how spread out values are.
- **Standard deviation:** Square root of the variance.

### Slide 9: Mean

- Mean is the average.
- Add all observations and divide by the total number of observations.
- Symbol: x-bar.
- Formula:

  `Mean = (Sum of all observations) / (Total number of observations)`

  `x̄ = (x₁ + x₂ + ... + xₙ) / n = Σxᵢ / n`

- Worked example: mean of 2, 3, 4, 5, 6 is 20 / 5 = 4.

### Slide 10: Python `statistics.mean()`

Method 1:

```python
import statistics

statistics.mean([2, 3, 4, 5, 6])
```

Method 2:

```python
from statistics import mean

mean([2, 3, 4, 5, 6])
```

- Input: an iterable of numeric values, such as a list or tuple.
- Return: arithmetic mean.
- A missing required argument raises TypeError.
- Invalid or incompatible values may raise TypeError.

### Remaining Lesson 25 slides

Slides 11-50 have not yet been inspected. The presentation was noted to continue with Median, Mode, Probability, Variance, and Standard Deviation, but the detailed slide content, examples, and code have not been extracted. Treat those topics as a continuation indicated by the partial extraction, not as fully documented slide content.

## B5. Lessons 26-48: known scope, detailed content not yet inspected

The following titles are known, but their lesson slides have not yet been inspected.

### Statistics and data analysis

- Lesson 26: Probability and Dealing with Data
- Lesson 27: Accessing and Modifying Data in series
- Lesson 28: Accessing and Modifying Data in Dataframe
- Lesson 29: Adding and removing rows and columns
- Lesson 30: Dealing with Missing Data
- Lesson 31: Combining Data frames
- Lesson 32: Special In -built Functions
- Lesson 33: Custom Functions
- Lesson 34: Grouping Data

### Project and assessment

- Lesson 35: Mini- Project-4
- Lesson 36: Assessment-3

### Data visualization

- Lesson 37: Introduction to Seaborn and Univariate plots
- Lesson 38: More on Univariate plots of Numerical Data
- Lesson 39: Bivariate plots of Numerical Data
- Lesson 40: More on Bivariate plots of Numerical Data
- Lesson 41: Plots for Categorical Data
- Lesson 42: More on Plots for Categorical Data
- Lesson 43: Exploring more on Plots for Categorical Data

### Problem solving, projects, and assessment

- Lesson 44: Problem solving session-4
- Lesson 45: Mini Project-5
- Lesson 46: Assessment-4
- Lesson 47: Final Project
- Lesson 48: Enhancing Final Project

Only the lesson titles and broad subject areas are known for Lessons 26-48. Specific libraries, functions, datasets, chart types, exercises, and project requirements must be verified or designed as new teaching material. Do not describe them as extracted slide content until inspected.

---

# Part C: Working rules for creating the teaching materials

1. Keep the original lesson order where it matters for curriculum alignment.
2. Use the extracted information as a reference, not as a reason to copy slide wording.
3. Separate verified lesson-plan content from newly designed explanations and examples.
4. Use simple language and small examples suitable for beginners.
5. Introduce one main concept at a time.
6. Keep Python examples short and runnable.
7. Pair each code file with a Markdown explanation describing why the code exists, what it demonstrates, how to run it, and the expected result.
8. State exercise requirements and expected behaviour clearly.
9. Include common mistakes where they are useful for teaching.
10. Combine concepts into projects only after the individual building blocks have been introduced.
11. Do not include homework-only or administrative slides as teaching content.
12. Do not use em dashes in repository artifacts.
13. Verify code by running it before treating an example as ready to teach.
14. Update the relevant README and progress notes as each section is completed.

## Current extraction boundary

- Tkinter Level 1: lesson titles 25-42 captured; detailed slide inspection is limited. Lesson 34 had only its first three slides reviewed.
- Tkinter Level 2: GUI content summarized for Lessons 02, 03, 09, 21, 22, 23, and 24. Lessons 02 and 03 have an uncertain presentation boundary.
- Python Level 2 Lessons 01-24: lesson-plan summaries are available in the repository notes.
- Python Level 2 Lesson 25: only slides 2-10 inspected; the remaining slides are not extracted.
- Python Level 2 Lessons 26-48: lesson titles captured; detailed slides not inspected.
