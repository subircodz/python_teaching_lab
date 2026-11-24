# Apply a custom function to a Series

## Why this example exists

Connect a function already understood in Python with a pandas data column.

## Concept

Series.apply() calls the supplied function for each value and returns the transformed Series. For simple built-in calculations, prefer vectorized pandas operations when possible.

## How to run

```bash
python 02_apply_custom_function.py
```

## Expected output

```text
   name  marks grade
0  Asha     88     A
1  Ravi     72     B
2  Mina     55     C
```

## Try a small change

Add a function that labels a mark as 'High' for 75 or above and 'Regular' otherwise.

## Check your understanding

What does apply() pass to calculate_grade in this example?
