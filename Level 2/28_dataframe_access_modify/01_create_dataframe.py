import pandas as pd

students = pd.DataFrame({
    "name": ["Asha", "Ravi", "Mina"],
    "age": [14, 15, 14],
    "marks": [78, 85, 92],
})
print(students)
print("Shape:", students.shape)
print("Columns:", students.columns.tolist())
