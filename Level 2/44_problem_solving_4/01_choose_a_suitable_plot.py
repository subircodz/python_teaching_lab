import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "class": ["A", "A", "B", "B", "B", "C"],
    "study_hours": [1, 2, 3, 4, 5, 2],
    "marks": [45, 55, 65, 72, 85, 60],
})
# Question: how are marks distributed?
sns.histplot(data=data, x="marks", bins=5)
plt.title("Distribution of Marks")
plt.tight_layout()
plt.show()
# Change the chart to answer: how are study hours related to marks?
