import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "class": ["A", "A", "A", "B", "B", "B", "B"],
    "team": ["Red", "Blue", "Red", "Red", "Blue", "Blue", "Red"],
})
sns.countplot(data=data, x="class", hue="team")
plt.title("Student Counts by Class and Team")
plt.xlabel("Class")
plt.ylabel("Student count")
plt.tight_layout()
plt.show()
