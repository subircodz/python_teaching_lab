import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "class": ["A"] * 5 + ["B"] * 5,
    "marks": [65, 70, 75, 80, 95, 45, 60, 70, 75, 85],
})
sns.boxplot(data=data, x="class", y="marks")
plt.title("Marks Distribution by Class")
plt.xlabel("Class")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()
