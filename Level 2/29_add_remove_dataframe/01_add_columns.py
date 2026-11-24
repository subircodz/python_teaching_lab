import pandas as pd

students = pd.DataFrame({
    "name": ["Asha", "Ravi", "Mina"],
    "maths": [80, 75, 90],
    "science": [85, 82, 88],
})
students["total"] = students["maths"] + students["science"]
students["average"] = students["total"] / 2
print(students)
