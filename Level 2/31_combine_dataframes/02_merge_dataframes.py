import pandas as pd

students = pd.DataFrame({"student_id": [1, 2, 3], "name": ["Asha", "Ravi", "Mina"]})
marks = pd.DataFrame({"student_id": [1, 2, 3], "score": [80, 75, 90]})
combined = pd.merge(students, marks, on="student_id", how="inner")
print(combined)
