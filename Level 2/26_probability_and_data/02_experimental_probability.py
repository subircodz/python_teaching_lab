import random

random.seed(7)
trials = 100
heads = 0
for _ in range(trials):
    if random.choice(["heads", "tails"]) == "heads":
        heads += 1

print("Heads:", heads)
print("Experimental probability:", heads / trials)
print("Theoretical probability:", 0.5)
