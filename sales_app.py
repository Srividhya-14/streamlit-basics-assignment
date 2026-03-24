import streamlit as st
import pandas as pd

# Title & description
st.title("Vidhya Sales Dashboard")
st.subheader("One Stop solulu for all your sales data visualization needs")

# dataset
data = {
    "Product": ["Noodles", "Turtleneck", "MBP", "Watch", "Skirts"],
    "Category": ["Food", "Clothing", "Electronics", "Electronics", "Clothing"],
    "Sales": [50000, 2000, 30000, 4000, 15000]
}

df = pd.DataFrame(data)

# Sidebar filter
category = st.sidebar.selectbox("Select Category", df["Category"].unique())

# Filter data
filtered_df = df[df["Category"] == category]

# Display table
st.dataframe(filtered_df)

# Line chart
st.line_chart(filtered_df["Sales"])