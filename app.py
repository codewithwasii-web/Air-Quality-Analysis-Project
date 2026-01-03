import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
import sys
import os
sys.path.append("src")

st.set_page_config(
    page_title="Air Quality Dashboard",
    layout="wide"
)

st.title("🌍 Air Quality Analysis Dashboard")
st.markdown("---")

# Create sample data if needed
def create_sample_data():
    dates = pd.date_range(start="2023-01-01", periods=100, freq="H")
    data = {
        "DateTime": dates,
        "CO(GT)": np.random.lognormal(1.5, 0.5, 100),
        "NO2(GT)": np.random.lognormal(2.5, 0.3, 100),
        "T": np.random.normal(20, 5, 100),
        "RH": np.random.normal(50, 15, 100),
        "AQI_Composite": np.random.normal(50, 15, 100)
    }
    return pd.DataFrame(data)

try:
    # Try to load processed data
    if os.path.exists("data\processed\air_quality_processed.csv"):
        df = pd.read_csv("data\processed\air_quality_processed.csv")
        if "DateTime" in df.columns:
            df["DateTime"] = pd.to_datetime(df["DateTime"])
    else:
        df = create_sample_data()
        st.info("Using sample data. Run main.py first for full analysis.")
except:
    df = create_sample_data()
    st.info("Using sample data.")

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio("Select Page", ["Overview", "Data", "Visualizations", "Analysis"])

if page == "Overview":
    st.header("Project Overview")
    st.write("""
    This dashboard analyzes air quality data with:
    - Data exploration
    - Interactive visualizations
    - Statistical analysis
    - Machine learning models
    """)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Samples", len(df))
    with col2:
        st.metric("Features", len(df.columns))
    with col3:
        st.metric("Data Type", "Synthetic" if "sample" in st.session_state else "Processed")

elif page == "Data":
    st.header("Data Explorer")
    st.dataframe(df.head(20), use_container_width=True)
    
    st.subheader("Statistics")
    st.dataframe(df.describe(), use_container_width=True)

elif page == "Visualizations":
    st.header("Interactive Visualizations")
    
    chart_type = st.selectbox("Select Chart Type", ["Line Chart", "Histogram", "Scatter Plot"])
    
    if chart_type == "Line Chart":
        if "DateTime" in df.columns:
            cols = st.multiselect("Select columns", df.select_dtypes(include=[np.number]).columns.tolist())
            if cols:
                fig = px.line(df, x="DateTime", y=cols, title="Time Series")
                st.plotly_chart(fig, use_container_width=True)
    
    elif chart_type == "Histogram":
        col = st.selectbox("Select column", df.select_dtypes(include=[np.number]).columns.tolist())
        if col:
            fig = px.histogram(df, x=col, title=f"Distribution of {col}")
            st.plotly_chart(fig, use_container_width=True)
    
    elif chart_type == "Scatter Plot":
        col1 = st.selectbox("X-axis", df.select_dtypes(include=[np.number]).columns.tolist())
        col2 = st.selectbox("Y-axis", df.select_dtypes(include=[np.number]).columns.tolist())
        if col1 and col2:
            fig = px.scatter(df, x=col1, y=col2, title=f"{col1} vs {col2}")
            st.plotly_chart(fig, use_container_width=True)

elif page == "Analysis":
    st.header("Statistical Analysis")
    
    if st.button("Run Analysis"):
        st.subheader("Correlation Matrix")
        corr = df.select_dtypes(include=[np.number]).corr()
        fig = px.imshow(corr, text_auto=True, title="Correlation Matrix")
        st.plotly_chart(fig, use_container_width=True)
        
        st.subheader("Top Correlations")
        corr_unstacked = corr.unstack().sort_values(ascending=False)
        top_corr = corr_unstacked[corr_unstacked < 0.999].head(10)
        st.write(top_corr)

st.markdown("---")
st.caption("Air Quality Analysis Project | Data Science Pipeline")
