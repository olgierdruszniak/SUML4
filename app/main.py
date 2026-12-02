import streamlit as st
from app.predict import predict

st.title("Iris Prediction")

a = st.number_input("Sepal length", value=5.1)
b = st.number_input("Sepal width", value=3.5)
c = st.number_input("Petal length", value=1.4)
d = st.number_input("Petal width", value=0.2)

if st.button("Predict"):
    result = predict([a, b, c, d])
    st.write(["setosa", "versicolor", "virginica"][result])