# Merge DataFrames using a key

## Why this example exists

Demonstrate merging where each table stores different details about the same records.

## Concept

merge() matches rows using a shared key. The key should identify the intended relationship; duplicate keys can create multiple output rows.

## How to run

```bash
python 02_merge_dataframes.py
```

## Expected output

```text
   student_id  name  score
0           1  Asha     80
1           2  Ravi     75
2           3  Mina     90
```

## Try a small change

Remove student_id 3 from marks and compare how inner and left joins behave.

## Check your understanding

Why is student_id a safer merge key than the student's name?
