"""Find the median of an odd-sized and even-sized dataset."""

import statistics

odd_dataset = [7, 2, 9, 4, 5]
even_dataset = [7, 2, 9, 4, 5, 10]

print(f"Odd dataset median: {statistics.median(odd_dataset)}")
print(f"Even dataset median: {statistics.median(even_dataset)}")
