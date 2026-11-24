# Drop or fill missing values

## Why this example exists

Show that different cleaning choices change the dataset in different ways.

## Concept

dropna() removes rows with missing values by default. fillna() replaces them. Neither choice is automatically correct; decide based on what the column means.

## How to run

```bash
python 02_drop_or_fill_missing.py
```

## Expected output

```text
Rows after dropna: 2
Mean used: 85.0
   name  marks
0  Asha   80.0
1  Ravi   85.0
2  Mina   90.0
```

## Try a small change

Create another copy and fill the missing mark with 0. Compare the result.

## Check your understanding

Why might filling a missing mark with zero be misleading?
