import pandas as pd

def calculate_grade(mark):
    if mark >= 80:
        return "A"
    if mark >= 60:
        return "B"
    return "C"

students = pd.DataFrame({"name": ["Asha", "Ravi", "Mina"], "marks": [88, 72, 55]})
students["grade"] = students["marks"].apply(calculate_grade)
print(students)
