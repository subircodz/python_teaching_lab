import pandas as pd

def performance_label(mark):
    return "Strong" if mark >= 80 else "Developing"

students = pd.DataFrame({
    "name": ["Asha", "Ravi", "Mina", "Tara"],
    "class": ["A", "A", "B", "B"],
    "marks": [88, 72, 91, 76],
})
students["performance"] = students["marks"].apply(performance_label)
print(students)
print("\nClass averages:")
print(students.groupby("class")["marks"].mean())
