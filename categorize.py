import pandas as pd

RULES = {
    "Income": ["SALARY", "FREELANCE"],
    "Housing": ["RENT", "EDF"],
    "Groceries": ["CARREFOUR", "LIDL", "ALDI", "MONOPRIX", "BIOCOOP"],
    "Restaurants": ["MCDONALDS", "PIZZA HUT", "STARBUCKS", "UBER EATS",
                    "BISTRO", "SUSHI", "KFC", "DELIVEROO"],
    "Transport": ["UBER TRIP", "SHELL", "TOTAL", "METRO", "SNCF", "BOLT"],
    "Subscriptions": ["NETFLIX", "SPOTIFY", "GYM", "ORANGE", "PHONE"],
    "Shopping": ["AMAZON", "ZARA", "H&M", "FNAC", "DECATHLON", "IKEA", "APPLE"],
    "Health": ["PHARMACIE", "DR ", "OPTIC"],
    "Leisure": ["CINEMA", "STEAM", "CONCERT", "BOWLING"],
    "Travel": ["BOOKING", "RYANAIR"],
    "Education": ["UNIVERSITY"],
    "Savings": ["SAVINGS"],
    "Car": ["GARAGE"],
}

def categorize(description: str) -> str:
    desc = description.upper()
    for category, keywords in RULES.items():
        if any(k in desc for k in keywords):
            return category
    return "Other"

def load_data(path="data/bank_transactions.csv") -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["Date"])
    df["Category"] = df["Description"].apply(categorize)
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    return df

if __name__ == "__main__":
    df = load_data()
    print(df.head(10))
    print("\nUncategorized:", (df["Category"] == "Other").sum())
    print("\nSpending by category:")
    print(df[df["Amount"] < 0].groupby("Category")["Amount"].sum().sort_values())