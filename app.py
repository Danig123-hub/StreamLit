import streamlit as st
from src.my_library import saludar, sumar

st.title("Mi aplicación Streamlit")

nombre = st.text_input("Ingrese su nombre")

if st.button("Saludar"):
    saludo = saludar(nombre)
    st.write(saludo)

st.subheader("Suma de números")

num1 = st.number_input("Ingrese el primer número", value=0)
num2 = st.number_input("Ingrese el segundo número", value=0)

if st.button("Sumar"):
    resultado = sumar(num1, num2)
    st.write(f"El resultado es: {resultado}")
