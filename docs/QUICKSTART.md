# Quick Start

## 1. Prepare the project

Open a terminal in the project folder, then create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install the required packages:

```bash
pip install streamlit pandas plotly
```

## 2. Start the dashboard

```bash
streamlit run app.py
```

Streamlit prints a local URL, usually `http://localhost:8501`. Open it in your browser.

## 3. Explore the dashboard

- Use the **Period** slider in the sidebar to choose a date range.
- Review income, spending, and average monthly spending in the KPI cards.
- Hover over charts for transaction totals and other details.
- Use the spending category pie chart to identify major expense areas.
- Use the net balance line chart to track monthly performance.

## 4. Use your own transactions

Replace `data/bank_transactions.csv` with a file using these columns:

```csv
Date,Description,Amount,Balance
2025-01-28,SALARY ACME CORP,2450.00,3914.58
2025-01-28,CARREFOUR MARKET,-68.84,3845.74
```

- `Date`: transaction date
- `Description`: merchant or transaction text
- `Amount`: positive for income, negative for spending
- `Balance`: balance after the transaction

Restart Streamlit after changing the CSV file.

## Common Problems

**`No module named streamlit`**  
Activate `.venv` and run `pip install streamlit pandas plotly`.

**The dashboard cannot find the CSV**  
Run the app from the project root and keep the file at `data/bank_transactions.csv`.

**Transactions are categorized as `Other`**  
Add matching keywords to the `RULES` dictionary in `categorize.py`.

**The dashboard does not refresh**  
Save the CSV or Python file, then click **Always rerun** in Streamlit or press **R** in the browser.
