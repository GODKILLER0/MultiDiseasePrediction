import streamlit as st
import pandas as pd
import numpy as np
#y=int(st.text_input('hello'))
y=50
x=y*y
st.write("i am student")
st.write(f"Square of {y} is :{x}")
table=pd.DataFrame({"col1":[1,2,3],"col2":[4,9,3]})
st.table(table)
st.dataframe(table)
def change():
    print("changed")
state=st.checkbox('check',value=True,on_change=change)
"""if state:
    st.write('check is correct')
else:
    pass"""
chart_data = pd.DataFrame(
     np.random.randn(20, 3),
     columns=['a', 'b', 'c'])
st.line_chart(chart_data)

map_data = pd.DataFrame(
    np.random.randn(1000, 2) / [50, 50] + [37.76, -122.4],
    columns=['lat', 'lon'])

st.map(map_data)

x = st.slider('x')  # 👈 this is a widget
st.write(x, 'squared is', x * x)
st.text_input("Your name", key="name")

# You can access the value at any point with:
st.session_state.name
df = pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
    })
