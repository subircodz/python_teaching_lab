import pandas as pd

students = pd.DataFrame({
    "name": ["Asha", "Ravi", "Mina", "Tara", "Neel"],
    "class": ["A", "A", "B", "B", "A"],
    "maths": [82, 67, 91, None, 76],
    "science": [88, 72, 86, 79, None],
})
# For this practice dataset only, use each subject's mean for missing marks.
for subject in ["maths", "science"]:
    students[subject] = students[subject].fillna(students[subject].mean())
students["total"] = students["maths"] + students["science"]
students["average"] = students["total"] / 2

def grade(average):
    if average >= 80:
        return "A"
    if average >= 60:
        return "B"
    return "C"

students["grade"] = students["average"].apply(grade)
print(students.round(1).to_string(index=False))
print("\nAverage by class:")
print(students.groupby("class")["average"].mean().round(1))
