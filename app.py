import streamlit as st
import pandas as pd

st.set_page_config(page_title="NFHS Dashboard", layout="wide")

st.title("National Family Health Survey Dashboard")

# Load data
df = pd.read_excel("All India National Family Health Survey4.xlsx")

# Sidebar filters
st.sidebar.header("Filters")

states = st.sidebar.multiselect(
    "Select State/UT",
    options=df["India/States/UTs"].unique(),
    default=df["India/States/UTs"].unique()[:5]
)

surveys = st.sidebar.multiselect(
    "Select Survey",
    options=df["Survey"].unique(),
    default=df["Survey"].unique()
)

areas = st.sidebar.multiselect(
    "Select Area",
    options=df["Area"].unique(),
    default=df["Area"].unique()
)

# Filter data
filtered_df = df[
    (df["India/States/UTs"].isin(states)) &
    (df["Survey"].isin(surveys)) &
    (df["Area"].isin(areas))
]

# Indicator selection
indicator_columns = df.columns[3:]
indicator = st.selectbox("Select Indicator", indicator_columns)

st.subheader("Filtered Data")
st.dataframe(filtered_df[
    ["India/States/UTs", "Survey", "Area", indicator]
])

# Chart
st.subheader("Chart")
chart_df = filtered_df[
    ["India/States/UTs", indicator]
].dropna()

chart_df = chart_df.set_index("India/States/UTs")
st.bar_chart(chart_df)
