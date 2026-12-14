import streamlit as st
import plotly.express as px
from categorize import load_data
from analysis import monthly_summary, spending_by_category

st.set_page_config(page_title="Finance Dashboard", layout="wide")
st.title("Personal Finance Dashboard")

df = load_data()

# Sidebar filter
months = sorted(df["Month"].unique())
start, end = st.sidebar.select_slider(
    "Period", options=months, value=(months[0], months[-1])
)
df = df[(df["Month"] >= start) & (df["Month"] <= end)]

monthly = monthly_summary(df)
cats = spending_by_category(df)

# KPIs
c1, c2, c3 = st.columns(3)
c1.metric("Total income", f"{monthly['Income'].sum():,.0f}")
c2.metric("Total spending", f"{monthly['Spending'].sum():,.0f}")
c3.metric("Avg monthly spending", f"{monthly['Spending'].mean():,.0f}")

# Charts
left, right = st.columns(2)
left.plotly_chart(
    px.pie(cats, names="Category", values="Spent", hole=0.4,
           title="Spending by category"),
    use_container_width=True,
)
right.plotly_chart(
    px.bar(monthly, x="Month", y=["Income", "Spending"], barmode="group",
           title="Income vs spending per month"),
    use_container_width=True,
)

st.plotly_chart(
    px.line(monthly, x="Month", y="Net", markers=True,
            title="Net balance change per month"),
    use_container_width=True,
)