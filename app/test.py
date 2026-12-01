import pandas as pd
import streamlit as st

st.title("Test - Marchés Publics")
st.write("Environnement OK")
df = pd.DataFrame({"col1": [1,2,3], "col2": [4,5,6]})
st.dataframe(df)
