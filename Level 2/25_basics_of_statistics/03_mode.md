# 03. Mode

## Goal

Identify the value that appears most often in a dataset.

## Why this code exists

The mode is the most frequently occurring value.

Example:

```text
Values: 2, 3, 2, 4, 5, 2, 3
2 appears three times.
3 appears two times.
4 and 5 appear once.
Mode: 2
```

A dataset can have more than one mode if multiple values share the highest frequency.

## Important part

- `statistics.mode()` returns a mode.
- `statistics.multimode()` returns a list containing all modes.
- If every value occurs equally often, every value is a mode.

## Run

```bash
python "Level 2/25_basics_of_statistics/03_mode.py"
```

## Expected result

```text
Visits: [2, 3, 2, 4, 5, 2, 3]
Mode: 2
All modes: [2]
```

## Try it

Change the data to `[1, 1, 2, 2, 3]`.

Expected modes: `[1, 2]`.

## Check your understanding

Can a dataset have two modes? What must be true for that to happen?
