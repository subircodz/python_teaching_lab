"""Compare population variance and sample variance."""

import statistics

measurements = [2, 4, 4, 4, 5, 5, 7, 9]

population_variance = statistics.pvariance(measurements)
sample_variance = statistics.variance(measurements)

print(f"Measurements: {measurements}")
print(f"Population variance: {population_variance}")
print(f"Sample variance: {sample_variance}")
