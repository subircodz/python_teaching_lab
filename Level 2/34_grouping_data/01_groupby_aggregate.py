import pandas as pd

students = pd.DataFrame({
    "class": ["A", "A", "B", "B", "B"],
    "marks": [80, 90, 70, 75, 85],
})
print(students.groupby("class")["marks"].mean())
print(students.groupby("class")["marks"].agg(["count", "min", "max", "mean"]))
