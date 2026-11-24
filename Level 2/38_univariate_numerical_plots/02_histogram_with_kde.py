import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

marks = pd.DataFrame({"marks": [45, 52, 58, 61, 64, 67, 70, 72, 75, 78, 82, 88, 91]})
sns.histplot(data=marks, x="marks", bins=5, stat="density", kde=True)
plt.title("Marks: Histogram and KDE")
plt.xlabel("Marks")
plt.ylabel("Density")
plt.tight_layout()
plt.show()
