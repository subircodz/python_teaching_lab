import pandas as pd

marks = pd.Series([78, 85, 92], index=["Asha", "Ravi", "Mina"])
print("By label:", marks.loc["Ravi"])
print("By position:", marks.iloc[0])
print("Two labels:")
print(marks.loc[["Asha", "Mina"]])
