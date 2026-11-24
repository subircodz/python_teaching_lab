# Add calculated columns

## Why this example exists

Show how a DataFrame can gain useful information without processing rows manually.

## Concept

Assigning a Series or calculated expression to a new column creates that column. Vectorized arithmetic works across rows.

## How to run

```bash
python 01_add_columns.py
```

## Expected output

```text
   name  maths  science  total  average
0  Asha     80       85    165     82.5
1  Ravi     75       82    157     78.5
2  Mina     90       88    178     89.0
```

## Try a small change

Add a result column that contains 'Pass' when average is at least 40.

## Check your understanding

Why can one expression calculate the total for every row?
