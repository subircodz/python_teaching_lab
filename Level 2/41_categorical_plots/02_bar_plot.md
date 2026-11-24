# Bar plot

## Why this example exists

Contrast category counts with numerical summaries such as average marks.

## Concept

barplot() estimates an aggregate, mean by default, for each category. It is not a row count. Make the y-axis meaning explicit.

## How to run

```bash
python 02_bar_plot.py
```

## Expected result

A bar plot appears showing mean marks for each class: A = 85, B approximately 76.7, and C = 70.

## Try a small change

Change the aggregation to median using the estimator argument from statistics.median.

## Check your understanding

How is the meaning of a barplot different from a countplot?
