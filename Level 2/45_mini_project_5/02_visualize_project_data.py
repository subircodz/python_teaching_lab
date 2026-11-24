import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "department": ["Support", "Sales", "Support", "Sales", "Tech", "Tech"],
    "hours": [6, 7, 5, 8, 9, 7],
    "tickets": [18, 12, 15, 14, 22, 20],
})
fig, axes = plt.subplots(1, 3, figsize=(13, 4))
sns.histplot(data=data, x="hours", bins=5, ax=axes[0])
axes[0].set_title("Hours Distribution")
sns.scatterplot(data=data, x="hours", y="tickets", ax=axes[1])
axes[1].set_title("Hours and Tickets")
sns.barplot(data=data, x="department", y="tickets", errorbar=None, ax=axes[2])
axes[2].set_title("Average Tickets by Department")
plt.tight_layout()
plt.show()
