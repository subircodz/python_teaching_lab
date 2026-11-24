import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

marks = pd.DataFrame({"marks": [45, 52, 58, 61, 64, 67, 70, 72, 75, 78, 82, 88, 98]})
sns.boxplot(data=marks, x="marks")
plt.title("Spread of Student Marks")
plt.xlabel("Marks")
plt.tight_layout()
plt.show()
