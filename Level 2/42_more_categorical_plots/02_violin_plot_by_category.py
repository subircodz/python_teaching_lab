import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "class": ["A"] * 6 + ["B"] * 6,
    "marks": [55, 60, 65, 70, 75, 80, 45, 60, 68, 72, 78, 90],
})
sns.violinplot(data=data, x="class", y="marks", inner="quart")
plt.title("Marks Distribution by Class")
plt.xlabel("Class")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()
