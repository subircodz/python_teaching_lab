# 05. Variance

## Goal

Understand variance as a measure of how spread out values are around their mean.

## Why this code exists

Two datasets can have the same mean but different levels of spread.

Variance measures the average squared distance from the mean for a population. For a sample, the calculation uses a different denominator.

A useful mental model:

1. Calculate the mean.
2. Find how far each value is from the mean.
3. Square each difference.
4. Average those squared differences.

Squaring prevents positive and negative differences from cancelling each other.

## Population and sample variance

These functions are not interchangeable:

- `statistics.pvariance(data)` calculates population variance.
- `statistics.variance(data)` calculates sample variance.

Population variance divides by the number of observations. Sample variance divides by one less than the number of observations.

Use population variance when the data represents the complete population being studied. Use sample variance when the data is a sample used to estimate a larger population.

## Run

```bash
python "Level 2/25_basics_of_statistics/05_variance.py"
```

## Expected result

```text
Measurements: [2, 4, 4, 4, 5, 5, 7, 9]
Population variance: 4
Sample variance: 4.571428571428571
```

## Try it

Use `[5, 5, 5, 5]`.

Expected population variance: `0`. Every value is exactly equal to the mean.

## Check your understanding

Why is the variance zero when all observations have the same value?
