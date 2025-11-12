import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("Simple Data Analyzer")

# 1. Upload CSV
file = st.file_uploader("Upload a CSV file", type=["csv"])
if file:
    data = pd.read_csv(file)

    # 2. Preview data
    st.subheader("Data Preview")
    st.dataframe(data.head())

    # 3. Clean data
    st.subheader("Data Cleaning")
    missing_summary = data.isnull().sum()
    st.write("Missing Values per Column:", missing_summary)

    # Option to fill missing values with mean
    numeric_cols = data.select_dtypes(include='number').columns
    if st.button("Fill Missing Numeric Values with Mean"):
        for col in numeric_cols:
            data[col] = data[col].fillna(data[col].mean())
        st.write("Missing values filled!")

    # 4. Shape data
    st.subheader("Data Shaping")
    all_cols = data.columns.tolist()
    selected_cols = st.multiselect("Select columns to keep", all_cols, default=all_cols)
    shaped_data = data[selected_cols]
    st.dataframe(shaped_data.head())

    # 5. Analyze data
    st.subheader("Data Analysis")
    st.write(shaped_data.describe())

    # 6. Visualize data
    st.subheader("Data Visualization")
    numeric_cols = shaped_data.select_dtypes(include='number').columns
    if numeric_cols.any():
        col_to_plot = st.selectbox("Select column to plot histogram", numeric_cols)
        fig, ax = plt.subplots()
        sns.histplot(shaped_data[col_to_plot], bins=10, kde=True, ax=ax)
        st.pyplot(fig)
