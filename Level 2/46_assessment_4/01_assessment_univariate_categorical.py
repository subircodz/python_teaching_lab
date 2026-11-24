import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "marks": [45, 55, 60, 65, 70, 72, 78, 85],
    "class": ["A", "A", "B", "B", "B", "C", "C", "C"],
})
fig, axes = plt.subplots(1, 2, figsize=(9, 4))
sns.histplot(data=data, x="marks", bins=4, ax=axes[0])
axes[0].set_title("Marks Distribution")
sns.countplot(data=data, x="class", ax=axes[1])
axes[1].set_title("Students by Class")
plt.tight_layout()
plt.show()
