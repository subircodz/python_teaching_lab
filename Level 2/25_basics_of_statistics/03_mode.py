"""Find the most frequently occurring value in a dataset."""

import statistics

visits_per_day = [2, 3, 2, 4, 5, 2, 3]

most_common = statistics.mode(visits_per_day)
all_modes = statistics.multimode(visits_per_day)

print(f"Visits: {visits_per_day}")
print(f"Mode: {most_common}")
print(f"All modes: {all_modes}")
