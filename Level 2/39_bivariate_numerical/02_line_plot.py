import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "day": [1, 2, 3, 4, 5, 6],
    "temperature": [28, 29, 31, 30, 32, 33],
})
sns.lineplot(data=data, x="day", y="temperature", marker="o")
plt.title("Temperature Across Six Days")
plt.xlabel("Day")
plt.ylabel("Temperature (C)")
plt.tight_layout()
plt.show()
