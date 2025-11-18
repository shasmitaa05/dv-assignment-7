import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Project Title and Setup
st.title("COVID-19 Data Visualization Dashboard")

# 2. Data Loading Function
@st.cache_data
def load_data():
    """Loads and preprocesses the COVID-19 dataset."""
    url = "https://raw.githubusercontent.com/datasets/covid-19/main/data/countries-aggregated.csv"
    df = pd.read_csv(url)
    df['Date'] = pd.to_datetime(df['Date'])
    return df

df = load_data()

# --- SIDEBAR FILTERS (Original) ---
st.sidebar.header("Filter Options")
country = st.sidebar.selectbox("Select Country", df['Country'].unique())
metric = st.sidebar.radio("Select Metric", ['Confirmed', 'Recovered', 'Deaths'])

# Apply Filter (Original)
filtered_df = df[df['Country'] == country]

# --- Visualization 1: Line Plot (Original) ---
st.header(f"Case Trends in {country}")
fig = px.line(
    filtered_df, 
    x='Date', 
    y=metric, 
    title=f"{metric} Cases in {country}"
)
st.plotly_chart(fig, use_container_width=True)


# --- Section: Data Summary (Required Task Element) ---
st.subheader("Latest Case Summary")

# Get the latest data point for metric summary
latest_data = filtered_df.iloc[-1] if not filtered_df.empty else pd.Series({'Confirmed': 0, 'Recovered': 0, 'Deaths': 0})

# Display metrics in three columns using st.metric()
col_conf, col_rec, col_dea = st.columns(3)

with col_conf:
    st.metric(
        label="Confirmed Cases",
        value=f"{latest_data['Confirmed']:,.0f}",
        delta="N/A" # Simplified delta for student context
    )

with col_rec:
    st.metric(
        label="Recovered Cases",
        value=f"{latest_data['Recovered']:,.0f}"
    )

with col_dea:
    st.metric(
        label="Death Cases",
        value=f"{latest_data['Deaths']:,.0f}"
    )


# --- Visualization 2: Bar Chart (Required Task Element) ---
st.subheader("Comparison of Case Types (Latest Data)")

# Create a small DataFrame for the bar chart
bar_data = pd.DataFrame({
    'Case Type': ['Confirmed', 'Recovered', 'Deaths'],
    'Count': [latest_data['Confirmed'], latest_data['Recovered'], latest_data['Deaths']]
})

# Bar chart (Visualization Type 2)
fig_bar = px.bar(
    bar_data,
    x='Case Type',
    y='Count',
    color='Case Type',
    title="Latest Total Cases Distribution"
)
st.plotly_chart(fig_bar, use_container_width=True)


# --- Raw Data Section (Original) ---
if st.checkbox("Show Raw Data"):
    st.write(filtered_df)