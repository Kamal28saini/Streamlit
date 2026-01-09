import streamlit as st
import pandas as pd
import numpy as np

# Set the title of the app
st.title("Simple Data Analysis App")

# display a simple text
st.write("Welcome to the Simple Data Analysis App!")

# creat a simple data frame
data = pd.DataFrame({
    'A': np.random.randn(100),
    'B': np.random.randn(100),
    'C': np.random.randn(100)
})

# display the data frame
st.subheader("Randomly Generated Data")
st.dataframe(data)

# create a simple line chart
st.subheader("Line Chart of All Columns")
st.line_chart(data)