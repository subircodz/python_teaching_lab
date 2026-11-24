# 06. Standard Deviation

## Goal

Understand standard deviation and its relationship with variance.

## Why this code exists

Standard deviation is the square root of variance.

Variance uses squared units. Standard deviation returns to the original unit of the observations, which makes it easier to interpret as a measure of spread.

For example, if the observations are measured in marks, standard deviation is also expressed in marks.

## Population and sample functions

- `statistics.pstdev(data)` calculates population standard deviation.
- `statistics.stdev(data)` calculates sample standard deviation.

Use the population function for a complete population and the sample function for a sample.

## Run

```bash
python "Level 2/25_basics_of_statistics/06_standard_deviation.py"
```

## Expected result

```text
Population standard deviation: 2.00
Sample standard deviation: 2.14
```

## Try it

Use `[5, 5, 5, 5]`.

Expected population standard deviation: `0.0`.

## Check your understanding

If variance is 9, what is the standard deviation?

Expected answer: `3`, because the square root of 9 is 3.
