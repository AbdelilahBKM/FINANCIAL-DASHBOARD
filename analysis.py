import pandas as pd

def _expenses(df: pd.DataFrame) -> pd.DataFrame:
    """Real spending only: negative amounts, excluding transfers to savings."""
    exp = df[(df["Amount"] < 0) & (df["Category"] != "Savings")].copy()
    exp["Spent"] = -exp["Amount"]
    return exp

def monthly_summary(df: pd.DataFrame) -> pd.DataFrame:
    income = df[df["Amount"] > 0].groupby("Month")["Amount"].sum()
    spending = _expenses(df).groupby("Month")["Spent"].sum()
    out = pd.DataFrame({"Income": income, "Spending": spending}).fillna(0)
    out["Net"] = out["Income"] - out["Spending"]
    return out.reset_index()

def spending_by_category(df: pd.DataFrame) -> pd.DataFrame:
    return (
        _expenses(df)
        .groupby("Category")["Spent"].sum()
        .sort_values(ascending=False)
        .reset_index()
    )