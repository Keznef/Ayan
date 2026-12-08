import streamlit as st
from datetime import date

st.title("Жас есептегіш")
st.write("Туған жылыңызды енгізіп, жасыңызды біліңіз")

birth_year = st.number_input("Туған жылыңызды енгізіңіз", value=2005)

if st.button("Есептеу"):
    current_year = date.today().year
    age = current_year - birth_year
    st.success(f"Сіз шамамен {age} жастасыз")
