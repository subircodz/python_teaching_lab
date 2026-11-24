import pandas as pd

marks = pd.Series([80, 75, 90], index=["Asha", "Ravi", "Mina"])
print("Mina:", marks.loc["Mina"])
marks.loc["Ravi"] = 82

students = pd.DataFrame({
    "name": ["Asha", "Ravi", "Mina"],
    "maths": [80, 82, 90],
    "science": [85, 78, None],
})
students["total"] = students["maths"] + students["science"]
print(students)
print("\nMissing values:")
print(students.isna().sum())
