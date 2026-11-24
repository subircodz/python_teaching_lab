# Validate and clean project data

## Why this example exists

Make the final project more reliable when data is incomplete or has unexpected values.

## Concept

Validate assumptions early. This example checks required columns, converts numeric data safely, identifies missing values, and rejects negative revenue. Validation rules should match the real dataset.

## How to run

```bash
python 01_validate_and_clean_data.py
```

## Expected result

The script raises ValueError because one revenue value is negative. Remove or correct that row to see the valid table printed.

## Try a small change

Change the string '750' to a non-numeric word and observe the validation error.

## Check your understanding

Why is it better to reject invalid data than silently replace it with an arbitrary number?
