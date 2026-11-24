import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "study_hours": [1, 2, 2, 3, 4, 4, 5, 6],
    "attendance": [60, 65, 70, 72, 80, 82, 90, 95],
    "marks": [45, 50, 55, 58, 65, 70, 78, 85],
})
sns.pairplot(data)
plt.show()
