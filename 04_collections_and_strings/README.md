# Strings and Collections

This phase introduces common ways to store and work with text and groups of values.

## Lessons

1. [Strings](00_strings.md)
2. [Lists](01_lists.md)
3. [Tuples](02_tuples.md)
4. [Dictionaries](03_dictionaries.md)
5. [Sets](04_sets.md)

Exercise answers are kept separate in [instructor solutions](instructor_solutions.md).

## Teaching approach

Start with a small example, trace what Python does, and ask the student to predict output before running it. Keep the differences between these collection types concrete:

- Strings store text and are immutable.
- Lists store an ordered collection and can be changed. They allow duplicate values.
- Tuples store an ordered collection and are immutable.
- Dictionaries store key-value pairs. Keys are unique and are used to look up values.
- Sets store unique values and do not support indexing.

Teach dictionaries before sets so students can compare how curly braces are used. Point out that `{}` creates an empty dictionary, while `set()` creates an empty set.

For sets, do not make students depend on display order. Set iteration and printed order are not guaranteed.
