from pathlib import Path
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

DATA_FILE = Path(__file__).parent / "sales.csv"

def load_sample_data():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame({
        "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Laptop", "Mouse"],
        "Category": ["Electronics", "Accessories", "Accessories", "Electronics", "Electronics", "Accessories"],
        "Region": ["North", "South", "East", "West", "South", "North"],
        "Units": [5, 20, 15, 7, 3, 12],
        "Unit_Price": [55000, 500, 1200, 12000, 55000, 500],
    })

def show_sales_dashboard():
    st.header("📊 Sales Analysis Dashboard")
    st.write("Explore sales records, filter the data, and view key metrics.")

    uploaded = st.file_uploader("Upload a sales CSV file (optional)", type=["csv"])
    try:
        df = pd.read_csv(uploaded) if uploaded else load_sample_data()
    except Exception as exc:
        st.error(f"Could not read the CSV file: {exc}")
        return

    required = {"Product", "Category", "Region", "Units", "Unit_Price"}
    missing = required - set(df.columns)
    if missing:
        st.error("CSV is missing required columns: " + ", ".join(sorted(missing)))
        st.info("Required columns: Product, Category, Region, Units, Unit_Price")
        return

    df["Units"] = pd.to_numeric(df["Units"], errors="coerce").fillna(0)
    df["Unit_Price"] = pd.to_numeric(df["Unit_Price"], errors="coerce").fillna(0)
    df["Revenue"] = df["Units"] * df["Unit_Price"]

    st.subheader("Filters")
    c1, c2, c3 = st.columns(3)
    products = sorted(df["Product"].dropna().astype(str).unique())
    categories = sorted(df["Category"].dropna().astype(str).unique())
    regions = sorted(df["Region"].dropna().astype(str).unique())

    with c1:
        selected_products = st.multiselect("Product", products, default=products)
    with c2:
        selected_categories = st.multiselect("Category", categories, default=categories)
    with c3:
        selected_regions = st.multiselect("Region", regions, default=regions)

    filtered = df[
        df["Product"].astype(str).isin(selected_products)
        & df["Category"].astype(str).isin(selected_categories)
        & df["Region"].astype(str).isin(selected_regions)
    ]

    revenue = filtered["Revenue"].sum()
    units = filtered["Units"].sum()
    average = filtered["Revenue"].mean() if not filtered.empty else 0

    m1, m2, m3 = st.columns(3)
    m1.metric("Total Revenue", f"₹{revenue:,.2f}")
    m2.metric("Units Sold", f"{units:,.0f}")
    m3.metric("Average Revenue / Record", f"₹{average:,.2f}")

    st.subheader("Sales Records")
    st.dataframe(filtered, use_container_width=True)

    if filtered.empty:
        st.warning("No records match the selected filters.")
        return

    left, right = st.columns(2)
    with left:
        st.subheader("Product-wise Revenue")
        product_sales = filtered.groupby("Product")["Revenue"].sum()
        st.bar_chart(product_sales)
    with right:
        st.subheader("Category-wise Revenue")
        category_sales = filtered.groupby("Category")["Revenue"].sum()
        fig, ax = plt.subplots()
        ax.pie(category_sales.values, labels=category_sales.index, autopct="%1.1f%%")
        ax.set_title("Revenue by Category")
        st.pyplot(fig)
        plt.close(fig)
