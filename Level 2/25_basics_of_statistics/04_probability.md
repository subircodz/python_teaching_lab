# 04. Probability

## Goal

Understand probability as a measure of how likely an event is.

## Why this code exists

For equally likely outcomes:

```text
Probability = Favourable outcomes / Total possible outcomes
```

A fair six-sided die has six possible outcomes: 1, 2, 3, 4, 5, and 6.

Only one outcome gives a four, so:

```text
P(rolling a four) = 1 / 6
                 = 0.1666...
                 = 16.67% approximately
```

## Important part

- `favourable_outcomes` counts outcomes that match the event.
- `total_outcomes` counts all possible outcomes.
- This calculation assumes all six sides are equally likely.
- Probability is between 0 and 1, inclusive.

## Run

```bash
python "Level 2/25_basics_of_statistics/04_probability.py"
```

## Expected result

```text
Probability: 0.16666666666666666
Percentage: 16.67%
```

## Try it

Calculate the probability of rolling an even number on a fair six-sided die.

Expected result: `3 / 6 = 0.5`, or `50%`.

## Check your understanding

Would this calculation be valid for a die that is not fair? Explain the assumption.
