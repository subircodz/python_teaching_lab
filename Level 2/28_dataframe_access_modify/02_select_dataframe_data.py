import pandas as pd

students = pd.DataFrame(
    {"name": ["Asha", "Ravi", "Mina"], "marks": [78, 85, 92]},
    index=["S01", "S02", "S03"],
)
print("Marks column:")
print(students["marks"])
print("Label-based row:")
print(students.loc["S02"])
print("First row by position:")
print(students.iloc[0])
