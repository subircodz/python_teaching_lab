# Select Series values

## Why this example exists

Keep label-based and position-based selection separate.

## Concept

Use .loc for index labels and .iloc for integer positions. A label that looks numeric is still a label.

## How to run

```bash
python 02_select_series_values.py
```

## Expected output

```text
By label: 85
By position: 78
Two labels:
Asha    78
Mina    92
dtype: int64
```

## Try a small change

Select Mina by label and the second item by position.

## Check your understanding

Which accessor should be used when the requirement names an index label?
