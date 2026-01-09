import streamlit as st
import pandas as pd

st.title("Enter your name")
name = st.text_input("Name:")

if name:
    st.write(f"Hello, {name}!")

# creating a slider widget
st.title("Select your age")
age = st.slider("Age:", 0, 100, 25)
st.write(f"You are {age} years old.")


# creating a selectbox widget
st.title("Select your favorite color")
color = st.selectbox("Favorite Color:", ["Red", "Green", "Blue", "Yellow", "Black", "White"])
if color:
    st.write(f"Your favorite color is {color}.")

# csv file uploader
st.title("Upload a CSV file")
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.subheader("Data Preview")
    st.dataframe(df.head())