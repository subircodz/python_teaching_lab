# Select DataFrame data

## Why this example exists

Separate selecting by labels from selecting by row position.

## Concept

Use df['column'] for a column, .loc for labels, and .iloc for integer positions.

## How to run

```bash
python 02_select_dataframe_data.py
```

## Expected output

```text
Marks column:
S01    78
S02    85
S03    92
Name: marks, dtype: int64
Label-based row:
name     Ravi
marks      85
Name: S02, dtype: object
First row by position:
name     Asha
marks      78
Name: S01
 dtype: object
```

## Try a small change

Select the marks column and the row labelled S03.

## Check your understanding

Why is .loc['S02'] different from .iloc[1]?
