"""Calculate population and sample standard deviation."""

import statistics

measurements = [2, 4, 4, 4, 5, 5, 7, 9]

population_sd = statistics.pstdev(measurements)
sample_sd = statistics.stdev(measurements)

print(f"Population standard deviation: {population_sd:.2f}")
print(f"Sample standard deviation: {sample_sd:.2f}")
