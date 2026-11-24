import pandas as pd

marks = pd.Series([78, 85, 92], index=["Asha", "Ravi", "Mina"])
print(marks)
print("Index:", list(marks.index))
print("Values:", marks.tolist())
