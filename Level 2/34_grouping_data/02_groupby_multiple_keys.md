# Group by multiple columns

## Why this example exists

Demonstrate a second level of grouping for questions involving two categories.

## Concept

Pass a list of column names to groupby(). Each unique combination becomes a group.

## How to run

```bash
python 02_groupby_multiple_keys.py
```

## Expected output

```text
city      product
Delhi     Book        7
          Pen         8
Guwahati  Book        5
          Pen        14
Name: units, dtype: int64
```

## Try a small change

Calculate the average units for each city and product combination.

## Check your understanding

Why does grouping by two columns create more specific groups?
