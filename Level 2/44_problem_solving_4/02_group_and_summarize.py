import pandas as pd

data = pd.DataFrame({
    "class": ["A", "A", "B", "B", "B"],
    "marks": [80, None, 70, 75, 85],
})
print("Missing values:")
print(data.isna().sum())
# For this practice task, remove rows with missing marks.
cleaned = data.dropna(subset=["marks"])
print("\nAverage by class:")
print(cleaned.groupby("class")["marks"].mean())
