import pandas as pd

students = pd.DataFrame({
    "name": ["Asha", "Ravi", None, "Mina"],
    "marks": [80, None, 75, 90],
})
print(students.isna())
print("Missing by column:")
print(students.isna().sum())
