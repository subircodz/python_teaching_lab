# Group and summarize data

## Why this example exists

Combine data inspection, missing-value handling, and groupby in a short problem-solving task.

## Concept

Read the data shape, inspect missing values, make a justified cleaning choice, and only then calculate group summaries.

## How to run

```bash
python 02_group_and_summarize.py
```

## Expected result

The missing-value count is 1. After dropping that row, class A average is 80.0 and class B average is 76.666667.

## Try a small change

Instead of dropping the row, fill the missing mark with the overall mean and compare the group averages.

## Check your understanding

Why should the cleaning decision be made before interpreting the grouped result?
