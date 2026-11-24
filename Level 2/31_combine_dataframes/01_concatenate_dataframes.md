# Concatenate DataFrames

## Why this example exists

Show how to combine similar tables that contain the same columns.

## Concept

pd.concat() combines objects along an axis. With axis=0, rows are stacked. ignore_index=True creates a fresh row index.

## How to run

```bash
python 01_concatenate_dataframes.py
```

## Expected output

```text
   name  marks
0  Asha     80
1  Ravi     75
2  Mina     90
3  Tara     88
```

## Try a small change

Add a third DataFrame and concatenate all three.

## Check your understanding

What does ignore_index=True change?
