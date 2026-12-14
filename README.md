# Personal Finance Dashboard

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A personal finance dashboard built with Python and Streamlit. It imports bank transactions, categorizes them using keyword rules, and presents income, spending, and net balance insights through interactive Plotly charts.

## Quick Documentation

- [Quick start](docs/QUICKSTART.md)
- [Transaction CSV format](docs/DATA_FORMAT.md)

## Screenshots

### Dashboard overview

![Dashboard overview](docs/imgs/dashboard-overview.png)

### Spending analysis

![Spending analysis](docs/imgs/spending-analysis.png)

## Features

- Filter transactions by month
- View total income, total spending, and average monthly spending
- Compare income and spending by month
- Analyze spending by category with an interactive pie chart
- Track monthly net balance over time
- Categorize transactions automatically using configurable keyword rules
- Exclude savings transfers from spending totals

## Technology Stack

- [Python](https://www.python.org/)
- [Streamlit](https://streamlit.io/) for the web interface
- [Pandas](https://pandas.pydata.org/) for data processing
- [Plotly](https://plotly.com/python/) for interactive charts

## Project Structure

```text
financial-dashboard/
├── app.py                  # Streamlit application
├── analysis.py             # Monthly and category summaries
├── categorize.py           # Transaction categorization and data loading
├── data/
│   └── bank_transactions.csv
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/AbdelilahBKM/FINANCIAL-DASHBOARD.git
cd financial-dashboard
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install streamlit pandas plotly
```

## Run the Dashboard

From the project root, run:

```bash
streamlit run app.py
```

Then open the local URL displayed by Streamlit in your browser.

## Data Format

The application reads `data/bank_transactions.csv`. The CSV file should use this format:

| Date | Description | Amount | Balance |
|---|---|---:|---:|
| 2025-01-28 | SALARY ACME CORP | 2450.00 | 3914.58 |
| 2025-01-28 | CARREFOUR MARKET | -68.84 | 3845.74 |

- `Date`: transaction date
- `Description`: merchant or transaction name
- `Amount`: positive for income and negative for spending
- `Balance`: balance after the transaction

## Transaction Categorization

Transaction descriptions are matched against keywords in `categorize.py`. The categories include Housing, Groceries, Restaurants, Transport, Subscriptions, Shopping, Health, Leisure, Travel, Education, Savings, Car, and Other.

To add or change categories, update the `RULES` dictionary:

```python
RULES = {
    "Groceries": ["CARREFOUR", "LIDL", "ALDI"],
    "Transport": ["UBER TRIP", "SHELL", "METRO"],
}
```

## How It Works

1. `categorize.py` loads the CSV and adds a category and month to each transaction.
2. `analysis.py` separates income from spending and calculates monthly summaries.
3. `app.py` filters the selected period and renders KPI cards and Plotly charts.

## License

This project is open source and licensed under the [MIT License](LICENSE).
