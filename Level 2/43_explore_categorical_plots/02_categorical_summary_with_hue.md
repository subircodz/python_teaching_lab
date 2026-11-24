# Compare numerical summaries with hue

## Why this example exists

Show a grouped comparison where the bar height is a numerical statistic, not a count.

## Concept

barplot() aggregates the numerical y variable for each x and hue combination. Here the default estimator is the mean.

## How to run

```bash
python 02_categorical_summary_with_hue.py
```

## Expected result

A grouped bar plot appears comparing mean marks for Red and Blue teams within each class.

## Try a small change

Add another mark for each class-team combination and observe how the mean changes.

## Check your understanding

What does each bar represent in this chart?
