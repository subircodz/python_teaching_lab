import pandas as pd

students = pd.DataFrame({"name": ["Asha", "Ravi", "Mina"], "marks": [80, None, 90]})
removed = students.dropna()
mean_mark = students["marks"].mean()
filled = students.copy()
filled["marks"] = filled["marks"].fillna(mean_mark)
print("Rows after dropna:", len(removed))
print("Mean used:", mean_mark)
print(filled)
