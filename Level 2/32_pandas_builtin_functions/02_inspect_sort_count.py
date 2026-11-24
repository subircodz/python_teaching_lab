import pandas as pd

students = pd.DataFrame({
    "name": ["Asha", "Ravi", "Mina", "Tara"],
    "grade": ["A", "B", "A", "C"],
    "marks": [88, 74, 91, 65],
})
print("Grade counts:")
print(students["grade"].value_counts().sort_index())
print("Sorted by marks:")
print(students.sort_values("marks", ascending=False).to_string(index=False))
