# Remove rows and columns

## Why this example exists

Demonstrate explicit row and column removal and show that drop returns a new DataFrame by default.

## Concept

Use drop(columns=[...]) for columns and drop(index=[...]) for rows. Reassign the result to keep the change.

## How to run

```bash
python 02_remove_rows_columns.py
```

## Expected output

```text
Without age:
   name  marks
0  Asha     80
1  Ravi     75
2  Mina     90
Without index 1:
   name  age  marks
0  Asha   14     80
2  Mina   14     90
```

## Try a small change

Remove the marks column and the row at index 2.

## Check your understanding

Why does the original DataFrame still contain the age column?
