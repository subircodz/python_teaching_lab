import pandas as pd

students = pd.DataFrame({
    "name": ["Asha", "Ravi", "Mina", "Tara", "Neel"],
    "class": ["A", "A", "B", "B", "A"],
    "maths": [82, 67, 91, None, 76],
    "science": [88, 72, 86, 79, None],
})
print(students.head())
print("\nShape:", students.shape)
print("\nData types:")
print(students.dtypes)
print("\nMissing values:")
print(students.isna().sum())
