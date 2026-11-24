# Group and aggregate data

## Why this example exists

Show how to answer group-level questions without manually filtering every category.

## Concept

groupby() splits rows into groups. An aggregation such as mean() or sum() calculates a summary for each group.

## How to run

```bash
python 01_groupby_aggregate.py
```

## Expected output

```text
class
A    85.0
B    76.666667
Name: marks, dtype: float64
       count  min  max       mean
class
A          2   80   90  85.000000
B          3   70   85  76.666667
```

## Try a small change

Group by class and calculate the total marks for each class.

## Check your understanding

What does each row in the grouped result represent?
