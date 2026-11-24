import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "class": ["A", "A", "B", "B", "B", "C", "C"],
    "marks": [80, 90, 70, 75, 85, 60, 80],
})
sns.barplot(data=data, x="class", y="marks", errorbar=None)
plt.title("Average Marks by Class")
plt.xlabel("Class")
plt.ylabel("Average marks")
plt.tight_layout()
plt.show()
