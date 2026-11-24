# Python Level 2: Sessions 01-12

These notes summarize the lesson plans inspected in CodeYoung Epicenter. They are instructor preparation notes, not copies of the Canva slides. Use them to plan explanations, demonstrations, student challenges, and homework.

## Session 01: Revision of Functions and OOP

**Slide count:** 14

**Main concepts**
- Function syntax, parameters, return values, modularity, and scope.
- Positional, keyword, default, and arbitrary arguments.
- Recursive functions using a base case and a recursive case.
- OOP basics: classes, objects, inheritance, polymorphism, and encapsulation.

**Examples found**
- A pizza-making sequence to explain functions.
- `add_numbers(a, b)` and a function that returns multiple values.
- `my_sum(a, b, c, d=40)` to illustrate argument types.
- `count_toys(box)` as a recursion example.
- Dog, Cat, and Animal classes to demonstrate methods and polymorphism.
- A Person class with a protected-style `_age` attribute and getter/setter methods.

**In-class challenges**
1. Write `is_valid_url(url)`.
2. Create an Animal and Cat class relationship with `describe()` and `drink_milk()` methods.

**Home tasks**
1. Cool Gadget: build a product and inventory program using OOP.
2. Task Organiser: create a to-do list with add, remove, view, and complete operations.

**Teaching preparation:** Review functions and OOP before Tkinter. The deck includes recursion as a revision concept.

## Session 02: Revision of Tkinter

**Canva URL:** https://www.canva.com/design/DAF-vtzQlzo/view

**Slide count:** 39

**Visible structure**
- Brain activation activity called Candy Match.
- Homework discussion.
- Recall test and concept test.
- In-class challenge and home task.
- Introduction to Graphical User Interface (GUI).

**Concept identified:** Tkinter is Python's standard GUI package and an object-oriented interface to the Tk GUI toolkit. Tk is cross-platform.

**Extraction limitation:** The presentation uses image-based slide elements. Detailed code examples and explanations were not fully readable in the extraction. The URL returned for Session 02 was also returned for Session 03, so the exact boundary between the two sessions needs verification.

## Session 03: Build GUI Application

**Canva URL returned by the viewer:** https://www.canva.com/design/DAF-vtzQlzo/view

**Content identified**
- Tkinter geometry managers: `pack()`, `grid()`, and `place()`.
- A section introducing the `grid()` method and linking to a CodeYoung sandbox exercise.
- GUI application building practice.

**Extraction limitation:** The viewer returned the same Canva URL as Session 02. The source link and full slide sequence need verification before treating this as a separate presentation.

## Session 04: Recursion

**Canva URL:** https://www.canva.com/design/DAF_BugK_6c/v4IwgwT9rP7yIQIFwCyj_Q/view

**Slide count:** 9

**Main concepts**
- Recursion as a function calling itself.
- Base case and recursive case.
- Call stack and stack memory.
- Benefits and risks of recursion.
- Direct recursion, including tail, head, tree, and nested forms.
- Indirect or mutual recursion.

**Examples found**
- Recursive factorial and its call stack.
- Mutual recursion using two functions.
- Tower of Hanoi.
- Fibonacci sequence.
- A chocolate exchange problem using recursive calls.

**In-class challenges**
1. Create a recursive factorial function that formats the result.
2. Solve Tower of Hanoi by printing the moves.

**Home tasks**
1. Print Fibonacci terms.
2. Solve a recursive chocolate exchange problem.

## Session 05: Searching Algorithms

**Slide count:** 11

**Main concepts**
- What an algorithm is.
- Linear search: checks items one by one, works on unsorted data, and has O(n) time complexity.
- Binary search: repeatedly halves a sorted search range and has O(log n) time complexity.
- Why binary search requires sorted input.

**Examples found**
- Linear search using `enumerate()`.
- Iterative binary search using low, high, and middle indexes.
- A function that finds and removes a matching item.
- Searching a sorted topic list.
- Finding a student's roll number by name.
- A comparison experiment between linear and binary search.

**In-class challenges**
1. Implement binary search and remove the matching item.
2. Build a topic manager that can add, search, and display topics.

**Home tasks**
1. Find a student's roll number by searching their name.
2. Compare the number of comparisons made by linear and binary search.

## Session 06: Sorting Algorithms

**Slide count:** 9

**Main concepts**
- Sorting and why it is useful.
- Bubble sort: repeatedly compares adjacent values and swaps them.
- Selection sort: selects the smallest remaining value for the next position.
- Quick sort: partitions values around a pivot and sorts the partitions recursively.

**Complexity points in the lesson**
- Bubble sort and selection sort: O(n squared) time.
- Quick sort: average O(n log n), worst case O(n squared).

**Examples found**
- Bubble sort on a list of numbers.
- Selection sort with iteration output.
- Quick sort using a pivot and list comprehensions.
- A comparison of bubble sort and selection sort operation counts.

**In-class challenges**
1. Find the lowest and highest height and calculate the range.
2. Sort player names and assign chest numbers based on their positions.

**Home tasks**
1. Compare comparisons and swaps in bubble sort and selection sort.
2. Write a sorting function that returns a sorted list.

## Session 07: More on Sorting Algorithms

**Slide count:** 11

**Main concepts**
- Insertion sort: grows a sorted portion by inserting each new value in its correct position.
- Merge sort: divides data into smaller parts, sorts them, and merges the results.
- Insertion sort is suitable for small or nearly sorted data.
- Merge sort has O(n log n) time complexity and uses extra memory.

**Examples found**
- Insertion sort using `[85, 12, 59, 45, 72, 51]`.
- Merge sort using a list containing repeated values.

**In-class challenges**
1. Sort a jumbled list using insertion sort and show a playful visualization.
2. Sort a themed list using merge sort.

**Home tasks**
1. Sort contact tuples alphabetically by name using insertion sort.
2. Modify insertion sort to sort in descending order.

## Session 08: Problem Solving Session 1

**Slide count:** 8

**Main concepts**
- Generating permutations recursively.
- Recursive bubble sort.
- Quicksort for sorting tuples by a selected value.
- A guessing game using random numbers and user input.
- Recursive pattern printing.
- Recursive sum of digits.

**Examples found**
- Generate all permutations of the letters in OLIVIA.
- Implement bubble sort using recursion.
- Sort name and age tuples.
- Build a number guessing game with higher/lower hints.
- Print an upside-down pyramid recursively.
- Calculate the sum of digits recursively.

**In-class challenges**
1. Generate and count all permutations of OLIVIA.
2. Implement bubble sort recursively.
3. Combine tuple sorting with a number guessing game.

**Home tasks**
1. Print an upside-down pyramid using recursion.
2. Find the sum of digits of a non-negative integer using recursion.

## Session 09: Mini Project 1

**Slide count:** 7

**Project:** Magical Sorting Game.

**GUI concepts**
- Build a Tkinter window.
- Use labels, entry fields, buttons, and Canvas.
- Read values from the GUI and show the sorted result.
- Display an input error using a message box when conversion fails.

**Python concepts**
- Bubble sort, insertion sort, merge sort, and quick sort.
- Select a sorting algorithm based on the number of items.
- Use recursion to draw a visual pattern on a Tkinter Canvas.
- Generate random data and colors.

**Examples found**
- A SortGame Tkinter application where the learner enters numbers and sorts them.
- A driver that selects insertion, merge, or quick sort based on the item count.
- A recursive pattern made from colored rectangles on a Canvas.

**Home tasks**
1. Sort artifacts using a selected algorithm based on the number of artifacts.
2. Generate a different recursive visual pattern on a Tkinter Canvas each time the program runs.

**Teaching priority:** This is a major GUI lesson. It combines Tkinter widgets, Canvas drawing, input validation, algorithms, and recursion.

## Session 10: Assessment 1

**Slide count:** 5

**Main concepts**
- Split a list into two random groups.
- Use Python's random module.
- Use list slicing.
- Sort student records by name or marks using bubble sort or selection sort.
- Use recursion in a custom shuffle approach.

**Assessment task**
- Soccer teams: take player names, shuffle them, and print Team A and Team B.

**Home tasks**
1. Sort student records by name and marks.
2. Divide friends into two basketball teams.

## Session 11: Data Structures - Stacks

**Slide count:** 12

**Main concepts**
- Stack follows LIFO: Last In, First Out.
- Push adds an item to the top.
- Pop removes the top item.
- Peek views the top item without removing it.
- Stacks are useful for reversing, backtracking, and history tracking.
- A stack does not support efficient random access.

**Operations listed**
- push, pop, peek, count, change, display, isEmpty, and isFull.

**Examples found**
- A stack of plates.
- A Stack class with add, remove, and peek methods.
- Stock span calculation using a stack of indexes.
- Reversing a stack using helper stacks.

**In-class challenges**
1. Create a stack to track study topics.
2. Calculate the stock span for each day from historical prices.

**Home tasks**
1. Track record-high stock prices.
2. Reverse a stack using two temporary stacks.

## Session 12: Data Structures - Queues

**Slide count:** 13

**Main concepts**
- Queue follows FIFO: First In, First Out.
- Enqueue adds an item at the rear.
- Dequeue removes an item from the front.
- Peek views the front item.
- Check whether a queue is empty or full.
- Implement queues with a list, `collections.deque`, or `queue.Queue`.

**Examples found**
- A list-based Queue class.
- A queue using list append and pop at index zero.
- A queue using deque append and popleft.
- A thread-safe queue using `queue.Queue`.
- Assignment queue and class monitor examples.
- Carousel simulation.
- Reversing a queue using a stack.

**In-class challenges**
1. Manage a queue of assignments.
2. Record students entering and leaving a classroom in order.

**Home tasks**
1. Simulate children waiting for a carousel.
2. Reverse a queue using a stack.

## Extraction status

- Sessions 01 and 04-12 have detailed lesson-plan notes.
- Sessions 02 and 03 have partial GUI content only. Their returned Canva URL is the same and needs verification.
- Sessions 01-12 are lesson-plan summaries, not complete slide-by-slide reproductions.
