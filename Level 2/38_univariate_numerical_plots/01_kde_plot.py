import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

marks = pd.DataFrame({"marks": [45, 52, 58, 61, 64, 67, 70, 72, 75, 78, 82, 88, 91]})
sns.kdeplot(data=marks, x="marks", fill=True)
plt.title("Estimated Distribution of Marks")
plt.xlabel("Marks")
plt.ylabel("Density")
plt.tight_layout()
plt.show()
