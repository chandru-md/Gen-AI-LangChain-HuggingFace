import streamlit as st
import numpy as np
import pandas as pd

## Title of the application

st.title("Hello Streamlit")

## Display a simple text

st.write("Streamlit is a open-source framework")

## create a dataframe

df = pd.DataFrame(
    {
        "first_column":[10,20,30,40,50],
        "second-column":[100,200,300,400,500]
    }
)

## Display the DataFrame

st.write("Here is the DataFrame")
st.write(df)

## create a line chart