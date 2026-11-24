import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

sales = pd.DataFrame({
    "day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "category": ["Food", "Books", "Food", "Tech", "Books", "Tech", "Food"],
    "revenue": [1200, 750, 980, 4000, 1050, 3000, 1500],
})
fig, axes = plt.subplots(1, 2, figsize=(11, 4))
sns.barplot(data=sales, x="category", y="revenue", estimator=sum, errorbar=None, ax=axes[0])
axes[0].set_title("Total Revenue by Category")
sns.lineplot(data=sales, x="day", y="revenue", marker="o", ax=axes[1])
axes[1].set_title("Revenue Across the Week")
plt.tight_layout()
plt.show()
