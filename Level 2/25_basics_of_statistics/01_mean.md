# 01. Mean

## Goal

Understand the arithmetic mean and calculate it using Python.

## Why this code exists

The mean gives one value that represents the average of a group of numbers. It is calculated by adding all observations and dividing by the number of observations.

```text
Mean = Sum of values / Number of values
```

For the values 2, 3, 4, 5, 6:

```text
Mean = (2 + 3 + 4 + 5 + 6) / 5
     = 20 / 5
     = 4
```

## Code

See `01_mean.py`.

## Important part

- `statistics.mean(marks)` calculates the arithmetic mean.
- The list contains the observations.
- The function returns a number. It does not print the result automatically.

## Run

```bash
python "Level 2/25_basics_of_statistics/01_mean.py"
```

## Expected result

```text
Marks: [60, 70, 80, 90, 100]
Mean: 80
```

## Try it

Change the marks to `[10, 20, 30]`.

Expected mean: `20`.

## Check your understanding

If one very high value is added to a dataset, can the mean change? Explain why.
