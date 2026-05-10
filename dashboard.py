import streamlit as st
import pandas as pd
import plotly.express as px

# Sample AWS cost data
data = {
    "Day": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    "Cost": [5, 7, 4, 9, 6]
}

# Create dataframe
df = pd.DataFrame(data)

# Configure page
st.set_page_config(
    page_title="AWS Cost Dashboard",
    page_icon="💰",
    layout="wide"
)

# Title
st.title("AWS Cost Optimization Dashboard")

# Metric card
st.metric(
    label="Total Weekly Cost",
    value=f"${df['Cost'].sum()}"
)

# Plot graph
fig = px.line(
    df,
    x="Day",
    y="Cost",
    title="AWS Weekly Cost Trend",
    markers=True
)

# Display graph
st.plotly_chart(fig, use_container_width=True)