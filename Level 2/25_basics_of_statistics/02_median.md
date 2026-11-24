# 02. Median

## Goal

Find the middle value after arranging the data in sorted order.

## Why this code exists

The median is the middle value of an ordered dataset.

There are two cases:

1. Odd number of observations: take the one middle value.
2. Even number of observations: calculate the average of the two middle values.

Example with an odd count:

```text
Values: 7, 2, 9, 4, 5
Sorted: 2, 4, 5, 7, 9
Median: 5
```

Example with an even count:

```text
Values: 7, 2, 9, 4, 5, 10
Sorted: 2, 4, 5, 7, 9, 10
Median: (5 + 7) / 2 = 6
```

## Important part

- `statistics.median()` calculates the median.
- The function handles sorting and the odd/even cases for us.
- The original list does not need to be sorted first.

## Run

```bash
python "Level 2/25_basics_of_statistics/02_median.py"
```

## Expected result

```text
Odd dataset median: 5
Even dataset median: 6.0
```

## Try it

Find the median of `[12, 3, 8, 5, 10]`.

Expected result: `8`.

## Check your understanding

Why do we sort the values before identifying the middle value?
