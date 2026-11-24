# Organize analysis into reusable functions

## Why this example exists

Show a maintainable structure for a project that has grown beyond a few lines.

## Concept

Each function has one clear responsibility. The main block controls the order of work. Returning a DataFrame makes the result available to later steps.

## How to run

```bash
python 02_reusable_analysis_functions.py
```

## Expected result

The program prints total revenue for each category and opens a labelled bar chart.

## Try a small change

Add a function that returns the category with the highest revenue. Call it from the main block.

## Check your understanding

Why is it useful for summarize_sales() to return a DataFrame instead of printing it directly?
