# Inspect, count, and sort data

## Why this example exists

Practise selecting built-in methods based on the question being asked.

## Concept

info() reports structure and non-null counts. value_counts() counts category values. sort_values() returns rows ordered by a column.

## How to run

```bash
python 02_inspect_sort_count.py
```

## Expected output

```text
Grade counts:
grade
A    2
B    1
C    1
Name: count, dtype: int64
Sorted by marks:
name grade  marks
Mina     A     91
Asha     A     88
Ravi     B     74
Tara     C     65
```

## Try a small change

Sort by name in ascending order and count the unique grades.

## Check your understanding

How is value_counts() different from count()?
