import pandas as pd

data = pd.DataFrame({
    "department": ["Support", "Sales", "Support", "Sales", "Tech", "Tech"],
    "hours": [6, 7, 5, 8, 9, 7],
    "tickets": [18, 12, 15, 14, 22, 20],
})
print(data.head())
print("\nShape:", data.shape)
print("\nData types:")
print(data.dtypes)
print("\nSummary:")
print(data.describe())
