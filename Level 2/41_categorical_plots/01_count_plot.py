import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.DataFrame({"class": ["A", "A", "B", "B", "B", "C", "C"]})
sns.countplot(data=data, x="class")
plt.title("Number of Students in Each Class")
plt.xlabel("Class")
plt.ylabel("Number of students")
plt.tight_layout()
plt.show()
