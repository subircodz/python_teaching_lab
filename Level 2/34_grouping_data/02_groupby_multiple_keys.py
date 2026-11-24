import pandas as pd

sales = pd.DataFrame({
    "city": ["Guwahati", "Guwahati", "Delhi", "Delhi", "Guwahati"],
    "product": ["Pen", "Book", "Pen", "Book", "Pen"],
    "units": [10, 5, 8, 7, 4],
})
summary = sales.groupby(["city", "product"])["units"].sum()
print(summary)
