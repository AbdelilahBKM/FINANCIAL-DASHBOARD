# Transaction Data Format

The dashboard loads transactions from:

```text
data/bank_transactions.csv
```

## CSV Columns

| Column | Description | Example |
|---|---|---|
| `Date` | Transaction date | `2025-01-28` |
| `Description` | Merchant or transaction text | `SALARY ACME CORP` |
| `Amount` | Income or spending amount | `2450.00` or `-68.84` |
| `Balance` | Account balance after the transaction | `3914.58` |

## Example

```csv
Date,Description,Amount,Balance
2025-01-01,RENT APARTMENT,-850.00,2350.00
2025-01-28,SALARY ACME CORP,2450.00,3914.58
2025-01-28,CARREFOUR MARKET,-68.84,3845.74
```

## Amount Rules

- Use a positive amount for income.
- Use a negative amount for expenses.
- Transactions categorized as `Savings` are not counted as spending.
- Invalid or missing amounts may prevent the data from loading correctly.

## Category Rules

The application matches uppercase transaction descriptions against keyword lists in `categorize.py`.

```python
"Groceries": ["CARREFOUR", "LIDL", "ALDI"],
"Transport": ["UBER TRIP", "SHELL", "METRO"],
```

If no keyword matches, the category becomes `Other`. Restart or rerun the app after changing categorization rules.

## Replacing the Dataset

1. Create a CSV with the required columns.
2. Replace `data/bank_transactions.csv`.
3. Keep the file encoded as UTF-8.
4. Use ISO dates in `YYYY-MM-DD` format.
5. Restart Streamlit or enable reruns.
