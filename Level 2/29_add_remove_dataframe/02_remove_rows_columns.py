import pandas as pd

students = pd.DataFrame({
    "name": ["Asha", "Ravi", "Mina"],
    "age": [14, 15, 14],
    "marks": [80, 75, 90],
})
without_age = students.drop(columns=["age"])
without_ravi = students.drop(index=[1])
print("Without age:")
print(without_age)
print("Without index 1:")
print(without_ravi)
