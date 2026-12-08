import streamlit as st

st.title("Жеке ақпарат парағы")
st.write("Өз мәліметтеріңізді енгізіңіз")

name = st.text_input("Аты-жөніңіз")
group = st.text_input("Оқу тобыңыз")
speciality = st.text_input("Мамандығыңыз")

if st.button("Көрсету"):
    st.write(f"Аты-жөні: {name}")
    st.write(f"Оқу тобы: {group}")
    st.write(f"Мамандығы: {speciality}")
