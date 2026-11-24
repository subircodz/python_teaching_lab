import pandas as pd

marks = pd.Series([72, 85, 90, 68, 85])
print("Count:", marks.count())
print("Mean:", marks.mean())
print("Median:", marks.median())
print("Minimum:", marks.min())
print("Maximum:", marks.max())
print("Total:", marks.sum())
