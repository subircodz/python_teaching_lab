import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "class": ["A", "A", "A", "A", "B", "B", "B", "B"],
    "team": ["Red", "Blue", "Red", "Blue", "Red", "Blue", "Red", "Blue"],
    "marks": [80, 75, 90, 85, 70, 78, 82, 88],
})
sns.barplot(data=data, x="class", y="marks", hue="team", errorbar=None)
plt.title("Average Marks by Class and Team")
plt.xlabel("Class")
plt.ylabel("Average marks")
plt.tight_layout()
plt.show()
