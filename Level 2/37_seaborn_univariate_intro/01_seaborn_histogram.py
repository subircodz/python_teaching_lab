import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

marks = pd.DataFrame({"marks": [45, 52, 58, 61, 64, 67, 70, 72, 75, 78, 82, 88, 91]})
sns.histplot(data=marks, x="marks", bins=5)
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Number of students")
plt.tight_layout()
plt.show()
