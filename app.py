import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("Sales & Revenue Analysis Dashboard")

df = pd.read_csv("sales_data.csv")

st.sidebar.header("Filters")

region = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category))
]

df["Revenue"] = df["Quantity"] * df["Unit_Price"]

total_revenue = df["Revenue"].sum()
total_orders = df["Order_ID"].count()
products_sold = df["Quantity"].sum()

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("Total Orders", total_orders)
col3.metric("Products Sold", products_sold)

st.markdown("---")

st.subheader("Sales Data")
st.dataframe(df)

st.subheader("Revenue Trend")

df["Date"] = pd.to_datetime(df["Date"])
daily_sales = df.groupby("Date")["Revenue"].sum().reset_index()

fig1 = px.line(
    daily_sales,
    x="Date",
    y="Revenue",
    title="Revenue Trend Over Time"
)

st.plotly_chart(fig1, use_container_width=True)

st.subheader("Top Products by Revenue")

product_sales = df.groupby("Product")["Revenue"].sum().reset_index()
product_sales = product_sales.sort_values(by="Revenue", ascending=False)

fig2 = px.bar(
    product_sales,
    x="Product",
    y="Revenue",
    title="Top Products by Revenue"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Revenue by Category")

category_sales = df.groupby("Category")["Revenue"].sum().reset_index()

fig3 = px.pie(
    category_sales,
    names="Category",
    values="Revenue",
    title="Revenue by Category"
)

st.plotly_chart(fig3, use_container_width=True)

st.subheader("Revenue by Region")

region_sales = df.groupby("Region")["Revenue"].sum().reset_index()

fig4 = px.bar(
    region_sales,
    x="Region",
    y="Revenue",
    title="Revenue by Region"
)

st.plotly_chart(fig4, use_container_width=True)