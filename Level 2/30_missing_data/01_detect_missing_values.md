# Detect missing values

## Why this example exists

Teach learners to inspect data before deciding how to clean it.

## Concept

isna() marks missing values. Summing the Boolean results counts missing values in each column.

## How to run

```bash
python 01_detect_missing_values.py
```

## Expected output

```text
    name  marks
0  False  False
1  False   True
2   True  False
3  False  False
Missing by column:
name     1
marks    1
dtype: int64
```

## Try a small change

Add a missing age value and count missing values again.

## Check your understanding

Why does sum() count True values as 1?
