import streamlit as st

st.title("Температураны түрлендіру")
st.write("Цельсийді Фаренгейтке айналдыру")

celsius = st.number_input("Температураны Цельсий бойынша енгізіңіз", value=0.0)

if st.button("Түрлендіру"):
    fahrenheit = celsius * 9 / 5 + 32
    st.success(f"{celsius} °C = {fahrenheit} °F")
