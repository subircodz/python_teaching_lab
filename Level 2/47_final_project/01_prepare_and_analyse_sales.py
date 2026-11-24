import pandas as pd

sales = pd.DataFrame({
    "day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "category": ["Food", "Books", "Food", "Tech", "Books", "Tech", "Food"],
    "units": [12, 5, None, 4, 7, 3, 15],
    "revenue": [1200, 750, 980, 4000, 1050, 3000, 1500],
})
print("Initial data:")
print(sales)
print("\nMissing values:")
print(sales.isna().sum())
median_units = sales["units"].median()
sales["units"] = sales["units"].fillna(median_units)
sales["revenue_per_unit"] = sales["revenue"] / sales["units"]
print("\nCleaned data:")
print(sales.round(2).to_string(index=False))
print("\nRevenue by category:")
print(sales.groupby("category")["revenue"].sum())
