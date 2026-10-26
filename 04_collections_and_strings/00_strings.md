# Strings

## Teaching goal

A student should be able to read characters from a string using indexes, take slices, use common string operations, and explain that strings are immutable.

## 1. The mental model

A string is text. Python lets us work with the whole string or access individual characters.

```python
name = "Subir"
print(name)
print(name[0])
```

Output:

```text
Subir
S
```

## 2. Indexing starts at zero

Each character has an index, starting at `0`.

For `"PYTHON"`:

| Character | P | Y | T | H | O | N |
|---|---:|---:|---:|---:|---:|---:|
| Index | 0 | 1 | 2 | 3 | 4 | 5 |

```python
word = "PYTHON"

print(word[0])  # P
print(word[1])  # Y
print(word[5])  # N
```

Trying to access an index that does not exist raises an `IndexError`.

## 3. Negative indexing

Negative indexes count from the end. `-1` is the last character.

```python
word = "PYTHON"

print(word[-1])  # N
print(word[-2])  # O
```

## 4. Slicing

Slicing gets part of a string. The start index is included and the stop index is excluded.

```python
word = "PYTHON"

print(word[1:4])  # YTH
print(word[:3])   # PYT
print(word[2:])   # THON
```

A slice can also include a step:

```python
word = "PYTHON"

print(word[::2])   # PTO
print(word[::-1])  # NOHTYP
```

For `word[::-1]`, the step is `-1`, so Python reads the string backwards.

## 5. Common string operations

```python
first = "Hello"
second = "Python"

print(first + " " + second)  # Hello Python
print(first * 3)             # HelloHelloHello
print(len(second))           # 6
```

String methods return results. Some common examples:

```python
message = "  Hello Python  "

print(message.strip())        # removes surrounding whitespace
print(message.lower())        # lowercase
print(message.upper())        # uppercase
print(message.replace("Python", "world"))
```

Strings are immutable. Methods such as `upper()` do not change the original string in place. To keep a changed result, assign it:

```python
name = "subir"
name = name.capitalize()
print(name)  # Subir
```

## 6. Strings are immutable

This raises a `TypeError`:

```python
name = "Subir"
name[0] = "s"
```

You cannot replace a character at an index directly. You can create a new string instead:

```python
name = "Subir"
name = "s" + name[1:]
print(name)  # subir
```

## 7. Common beginner mistakes

- Using index `1` for the first character instead of `0`.
- Assuming the stop index in a slice is included.
- Accessing an index that is outside the string.
- Trying to modify a string character in place.
- Calling a string method without using its returned result when the changed value needs to be saved.

## 8. Practice exercises

1. Print the first and last characters of a word entered by the user.
2. Given `language = "Python"`, print `yth` using slicing.
3. Print a string in reverse.
4. Ask for a name and print it in uppercase.
5. Remove surrounding whitespace from `"  hello  "` and save the cleaned result.
6. Explain why `word[0] = "x"` fails when `word` is a string.

## Teaching notes

Show the indexes under a short word before explaining slicing. When a student gets a slice wrong, ask them to mark the start and stop indexes rather than memorising examples.

A useful comparison is that strings and lists both support indexing and slicing, but strings cannot be changed character by character in place.

## Quick check

A student is ready to move on when they can explain zero-based indexing, negative indexing, the excluded stop index, and string immutability.
