# Probability of rolling an even number on a fair six-sided die.
outcomes = [1, 2, 3, 4, 5, 6]
favourable = [value for value in outcomes if value % 2 == 0]
probability = len(favourable) / len(outcomes)

print("Favourable outcomes:", favourable)
print("Probability:", probability)
