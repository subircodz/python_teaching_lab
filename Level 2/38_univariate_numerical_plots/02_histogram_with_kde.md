# Histogram with KDE

## Why this example exists

Show two complementary views of the same numerical variable.

## Concept

stat='density' scales the histogram so it can be compared with a density curve. KDE is an estimate, while the histogram bins the observed values.

## How to run

```bash
python 02_histogram_with_kde.py
```

## Expected result

A histogram and a smooth KDE line appear on the same axes, both using density scaling.

## Try a small change

Change the number of bins and describe which features become easier or harder to see.

## Check your understanding

What does the histogram show that the KDE curve does not show directly?
