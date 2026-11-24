import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


def prepare_sales(data: pd.DataFrame) -> pd.DataFrame:
    required = {"category", "revenue"}
    if not required.issubset(data.columns):
        raise ValueError("Dataset must contain category and revenue columns")
    cleaned = data.dropna(subset=["category", "revenue"]).copy()
    cleaned["revenue"] = pd.to_numeric(cleaned["revenue"], errors="raise")
    return cleaned


def summarize_sales(data: pd.DataFrame) -> pd.DataFrame:
    return data.groupby("category", as_index=False)["revenue"].sum()


def plot_summary(summary: pd.DataFrame) -> None:
    sns.barplot(data=summary, x="category", y="revenue", errorbar=None)
    plt.title("Total Revenue by Category")
    plt.xlabel("Category")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    raw_sales = pd.DataFrame({
        "category": ["Food", "Books", "Food", "Tech"],
        "revenue": [1200, 750, 980, 4000],
    })
    clean_sales = prepare_sales(raw_sales)
    summary = summarize_sales(clean_sales)
    print(summary)
    plot_summary(summary)
