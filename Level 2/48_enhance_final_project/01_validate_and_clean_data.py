import pandas as pd

sales = pd.DataFrame({
    "category": ["Food", "Books", "Tech"],
    "revenue": [1200, "750", -50],
})
required = {"category", "revenue"}
missing_columns = required - set(sales.columns)
if missing_columns:
    raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

sales["revenue"] = pd.to_numeric(sales["revenue"], errors="coerce")
if sales["revenue"].isna().any():
    raise ValueError("Revenue contains missing or non-numeric values")
if (sales["revenue"] < 0).any():
    raise ValueError("Revenue cannot be negative")

print(sales)
