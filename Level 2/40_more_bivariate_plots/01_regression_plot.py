import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "study_hours": [1, 2, 2, 3, 4, 4, 5, 6],
    "marks": [45, 50, 55, 58, 65, 70, 78, 85],
})
sns.regplot(data=data, x="study_hours", y="marks")
plt.title("Study Hours and Marks with Trend Line")
plt.xlabel("Study hours")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()
