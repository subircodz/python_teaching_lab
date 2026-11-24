import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "class": ["A", "A", "B", "B", "C", "C"],
    "study_hours": [1, 2, 3, 4, 2, 5],
    "marks": [45, 55, 65, 75, 60, 88],
})
fig, axes = plt.subplots(1, 2, figsize=(9, 4))
sns.scatterplot(data=data, x="study_hours", y="marks", hue="class", ax=axes[0])
axes[0].set_title("Study Hours and Marks")
sns.barplot(data=data, x="class", y="marks", errorbar=None, ax=axes[1])
axes[1].set_title("Mean Marks by Class")
plt.tight_layout()
plt.show()
