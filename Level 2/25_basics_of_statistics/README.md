# Session 25: Basics of Statistics

This folder introduces the statistical ideas identified in the partial inspection of Session 25. The source presentation has 50 slides, but only slides 2-10 were inspected. The remaining slide content is not claimed to be reproduced here.

The examples below are original teaching materials based on the concepts confirmed in the inspected slides and the named topics that the presentation was noted to continue with.

## Learning sequence

| File | Concept | Main idea |
|---|---|---|
| 01 | Mean | Add values and divide by the count |
| 02 | Median | Find the middle after sorting |
| 03 | Mode | Find the most frequent value |
| 04 | Probability | Measure the chance of an event |
| 05 | Variance | Measure squared spread from the mean |
| 06 | Standard deviation | Express spread in the original unit |

Each Python file has a matching Markdown explanation. Study one pair at a time.

## Run an example

From the repository root:

```bash
python "Level 2/25_basics_of_statistics/01_mean.py"
```

No third-party package is needed. These examples use Python's standard library.

## Important distinction

Population and sample variance are different calculations. The examples use explicit function names so the distinction is visible:

- `statistics.pvariance()`: population variance.
- `statistics.variance()`: sample variance.
- `statistics.pstdev()`: population standard deviation.
- `statistics.stdev()`: sample standard deviation.

Do not use these functions interchangeably.
