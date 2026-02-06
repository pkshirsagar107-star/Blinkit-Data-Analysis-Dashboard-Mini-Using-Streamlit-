import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Project title
st.title(f":orange[📊 Blinkit Mini Data Analysis]")

# Read source data
df = pd.read_csv("blinkit_data.csv")

#Subheader & data table
st.subheader(f":red[Blinkit Dataset]")
st.dataframe(df, height=150, width=800)

# Sidebar filters
st.sidebar.header(f":green[Blinkit Filters]")

# Create city, category & chart list 
city_list = ["All"] + df["City"].unique().tolist()
category_list = ["All"] + df["Category"].unique().tolist()
chart_options = ["None", "Line Chart", "Bar Chart", "Pie Chart"]

# Streamlit selectbox
selected_city = st.sidebar.selectbox("Select City", city_list)
selected_category = st.sidebar.selectbox("Select Category", category_list)
selected_chart = st.sidebar.radio(f":green[Select Chart]", chart_options)

# Filter logic
filtered_df = df.copy()
if selected_city != "All":
    filtered_df = filtered_df[filtered_df["City"] == selected_city]
if selected_category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == selected_category]

# KPI Metrics
st.subheader(f":red[🛍️ Key Metrics]")
col1, col2, col3, col4 = st.columns(4)
col1.metric(f":blue[Total Orders]", len(filtered_df["OrderID"].unique()))
col2.metric(f":blue[Total Revenue]", f"₹ {filtered_df['Revenue'].sum():,.0f}")
col3.metric(f":blue[Total Quantity Sold]", filtered_df["Qty"].sum())
col4.metric(f":blue[Avg Delivery Time]", f"{filtered_df['DeliveryTime(min)'].mean():.1f} min")

# Chart Logic 
revenue_by_city = filtered_df.groupby("City")["Revenue"].sum().reset_index()
revenue_by_cat = filtered_df.groupby("Category")["Revenue"].sum().reset_index()
if selected_chart == "Line Chart":
    st.markdown("### Revenue by City")
    st.line_chart(revenue_by_city.set_index("City"))
elif selected_chart == "Bar Chart":
    st.markdown("### Revenue by Category")
    st.bar_chart(revenue_by_cat.set_index("Category"))
elif selected_chart == "Pie Chart":
    st.markdown("### Revenue Distribution (Category)")
    # Streamlit's native pie chart is best handled via Matplotlib
    fig, ax = plt.subplots()
    ax.pie(revenue_by_cat["Revenue"], labels=revenue_by_cat["Category"], autopct='%1.1f%%')
    st.pyplot(fig)
elif selected_chart == "None":
    st.error("Select a chart from the sidebar to display visualization.")